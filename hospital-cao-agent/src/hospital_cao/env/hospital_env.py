# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------

"""Emergency-department resource-allocation MDP (v0.2). Gymnasium-style API, no dependency on it.

Decision structure
------------------
One tick = HospitalConfig.tick_minutes (default 15). Within a tick the agent may make
several decisions:
  action k in [0, K)  -> start treating the patient in visible slot k
  action K            -> end turn: advance time by one tick
Starting a patient does not advance time. Invalid starts (empty slot, not enough
staff slots/beds) are ignored and cost a small penalty. Reward is paid when time advances.

Stochastic dynamics (no deterministic timers)
---------------------------------------------
* Waiting patients escalate one ESI level with a per-tick probability (a hazard);
  an ESI-1 patient who "escalates" dies.
* Treatment time is lognormal. A completed treatment succeeds with probability
  p_treatment_success[level]; on failure an ESI-1 patient dies and everyone else
  re-queues one level sicker.
* Arrivals are Poisson with a daily cycle, optionally plus an SIR-driven outbreak whose
  R0 and starting prevalence are redrawn every episode.
"""
import math

import numpy as np

from .config import HospitalConfig, N_LEVELS
from .patient import Patient
from .rewards import get_reward_fn

_LEVEL_TAG = ("E1", "E2", "E3", "E4", "E5")


class HospitalEnv:
    def __init__(self, config: HospitalConfig = None, seed: int = None,
                 record_history: bool = False):
        self.cfg = c = config or HospitalConfig()
        self.K = c.queue_view
        self.n_actions = self.K + 1
        self.obs_dim = 8 + 3 * self.K + 4 * N_LEVELS
        self.reward_fn = get_reward_fn(c.objective)
        self.rng = np.random.default_rng(seed)
        self.record_history = record_history
        self.history = []
        self.capacity = (c.n_doctors * c.doctor_slots_each,
                         c.n_nurses * c.nurse_slots_each, c.n_beds)
        self.esc_p = [1.0 - math.exp(-c.tick_hours / h) for h in c.escalation_mean_hours]
        self.sir = None

    # ------------------------------------------------------------------ API
    def reset(self, seed: int = None):
        if seed is not None:
            self.rng = np.random.default_rng(seed)
        self.t = 0
        self.queue = []
        self.in_treatment = []
        self.free = list(self.capacity)
        self._next_id = 0
        self._decisions = 0
        self._tick_events = self._new_events()
        self.history = []
        self.stats = {
            "arrived": 0, "arrived_ili": 0, "discharged": [0] * N_LEVELS, "failures": 0,
            "deaths": 0, "escalations": 0, "started": 0, "wait_sum": 0,
            "wait_sum_lvl": [0] * N_LEVELS, "started_lvl": [0] * N_LEVELS,
            "treat_ticks_lvl": [0] * N_LEVELS,
            "doc_busy": 0.0, "nurse_busy": 0.0, "bed_busy": 0.0, "queue_sum": 0, "ticks": 0,
        }
        self._init_sir()
        self._arrivals()
        return self._obs(), self._info()

    def step(self, action: int):
        action = int(action)
        self._decisions += 1
        force_advance = self._decisions >= self.cfg.max_decisions_per_tick

        if action != self.K and not force_advance:
            mask = self.action_mask()
            if not (0 <= action < self.K) or not mask[action]:
                return self._obs(), -self.cfg.invalid_action_penalty, False, False, self._info(invalid=True)
            self._start_treatment(self._view()[action])
            return self._obs(), 0.0, False, False, self._info()

        reward = self._advance()
        terminated = self.t >= self.cfg.horizon
        return self._obs(), reward, terminated, False, self._info()

    # -------------------------------------------------------- observations
    def _view(self):
        """The K actionable waiting patients, in slot order."""
        if self.cfg.queue_order == "acuity":
            ordered = sorted(self.queue, key=lambda p: (p.level, -p.wait, p.pid))
            return ordered[: self.K]
        return self.queue[: self.K]

    def action_mask(self):
        mask = np.zeros(self.n_actions, dtype=bool)
        for k, p in enumerate(self._view()):
            mask[k] = self._can_start(p)
        mask[self.K] = True
        return mask

    def visible_queue(self):
        return self._view()

    def sir_signal(self):
        """Infectious fraction of the catchment, in percent, capped at 1.0 (i.e. >=1%)."""
        if self.sir is None:
            return 0.0
        return min(100.0 * self.sir["I"] / self.cfg.sir_population, 1.0)

    def _obs(self):
        c = self.cfg
        o = np.zeros(self.obs_dim, dtype=np.float32)
        for i in range(3):
            o[i] = self.free[i] / self.capacity[i]
        o[3] = self.t / c.horizon
        hour = (self.t * c.tick_minutes / 60.0) % 24
        o[4] = (math.sin(2 * math.pi * hour / 24) + 1) / 2
        o[5] = (math.cos(2 * math.pi * hour / 24) + 1) / 2
        o[6] = min(len(self.queue), 50) / 50.0
        o[7] = self.sir_signal()
        for k, p in enumerate(self._view()):
            base = 8 + 3 * k
            o[base] = 1.0                                       # slot occupied
            o[base + 1] = (N_LEVELS - 1 - p.level) / (N_LEVELS - 1)   # sickness: 1 = ESI-1
            o[base + 2] = min(p.wait * c.tick_hours, 12.0) / 12.0     # hours waited, capped

        # Global queue summaries prevent the agent from seeing only the first K
        # patients while the reward/dynamics depend on everyone in the queue.
        queue_counts = [0] * N_LEVELS
        queue_max_wait = [0] * N_LEVELS
        for p in self.queue:
            queue_counts[p.level] += 1
            queue_max_wait[p.level] = max(queue_max_wait[p.level], p.wait)
        base = 8 + 3 * self.K
        for level in range(N_LEVELS):
            o[base + level] = min(queue_counts[level], 20) / 20.0
            o[base + N_LEVELS + level] = min(queue_max_wait[level] * c.tick_hours, 12.0) / 12.0

        # Treatment occupancy and remaining workload are also part of the state:
        # resources alone do not reveal when currently treated patients will finish.
        treatment_counts = [0] * N_LEVELS
        treatment_work = [0] * N_LEVELS
        for p in self.in_treatment:
            treatment_counts[p.level] += 1
            treatment_work[p.level] += p.remaining
        for level in range(N_LEVELS):
            o[base + 2 * N_LEVELS + level] = min(treatment_counts[level], 10) / 10.0
            o[base + 3 * N_LEVELS + level] = min(treatment_work[level], 100) / 100.0
        return o

    def _info(self, invalid=False):
        return {"action_mask": self.action_mask(), "t": self.t,
                "queue_len": len(self.queue), "invalid": invalid}

    def tabular_state(self, max_count: int = 2):
        """Small hashable state for tabular Q-learning: free (doctor slots, nurse slots,
        beds) plus waiting counts per ESI level, each capped at max_count."""
        counts = [0] * N_LEVELS
        for p in self.queue:
            counts[p.level] += 1
        return (*self.free, *(min(n, max_count) for n in counts))

    def render_text(self):
        c = self.cfg
        waiting = " ".join(f"{_LEVEL_TAG[p.level]}:{p.wait * c.tick_hours:.1f}h" for p in self.queue[:24])
        more = f" (+{len(self.queue) - 24} more)" if len(self.queue) > 24 else ""
        treating = " ".join(f"{_LEVEL_TAG[p.level]}:{p.remaining}" for p in self.in_treatment[:24])
        sir = f"  infectious={self.sir['I']}" if self.sir else ""
        return (f"t={self.t:>3} ({self.t * c.tick_hours:5.1f}h)  free docslots {self.free[0]}/{self.capacity[0]} "
                f"nurseslots {self.free[1]}/{self.capacity[1]} beds {self.free[2]}/{self.capacity[2]}{sir}\n"
                f"  waiting[{len(self.queue)}]: {waiting}{more}\n"
                f"  in care[{len(self.in_treatment)}]: {treating}")

    # ------------------------------------------------------------ dynamics
    @staticmethod
    def _new_events():
        return {"started": [], "discharged": [], "failed": [], "deaths": [], "escalated": []}

    def _can_start(self, p):
        req = self.cfg.requirements[p.level]
        if not all(f >= r for f, r in zip(self.free, req)):
            return False
        if p.level >= 2:                      # ESI 3-5 must leave the critical reserve untouched
            rd, rn = self.cfg.critical_reserve
            return self.free[0] - req[0] >= rd and self.free[1] - req[1] >= rn
        return True

    def _start_treatment(self, p):
        c = self.cfg
        req = c.requirements[p.level]
        for i in range(3):
            self.free[i] -= req[i]
        p.held = tuple(req)
        mean = c.mean_treatment_minutes[p.level]
        mu = math.log(mean) - c.treatment_sigma ** 2 / 2          # so the mean equals `mean`
        minutes = self.rng.lognormal(mu, c.treatment_sigma)
        p.remaining = max(1, int(round(minutes / c.tick_minutes)))
        p.start_t = self.t
        self.queue.remove(p)
        self.in_treatment.append(p)
        st = self.stats
        st["started"] += 1
        st["wait_sum"] += p.wait
        st["wait_sum_lvl"][p.level] += p.wait
        st["started_lvl"][p.level] += 1
        st["treat_ticks_lvl"][p.level] += p.remaining
        self._tick_events["started"].append(p)

    def _advance(self):
        c, ev, st = self.cfg, self._tick_events, self.stats
        st["doc_busy"] += (self.capacity[0] - self.free[0]) / self.capacity[0]
        st["nurse_busy"] += (self.capacity[1] - self.free[1]) / self.capacity[1]
        st["bed_busy"] += (self.capacity[2] - self.free[2]) / self.capacity[2]
        st["queue_sum"] += len(self.queue)
        st["ticks"] += 1

        # waiting patients: each may escalate (ESI-1: die) with a per-tick probability
        for p in list(self.queue):
            p.wait += 1
            if self.rng.random() < self.esc_p[p.level]:
                if p.level == 0:
                    self.queue.remove(p)
                    ev["deaths"].append(p)
                    st["deaths"] += 1
                else:
                    p.level -= 1
                    ev["escalated"].append(p)
                    st["escalations"] += 1

        # treatments progress; completions succeed or fail at random
        for p in list(self.in_treatment):
            p.remaining -= 1
            if p.remaining > 0:
                continue
            for i in range(3):
                self.free[i] += p.held[i]
            self.in_treatment.remove(p)
            if self.rng.random() < c.p_treatment_success[p.level]:
                ev["discharged"].append(p)
                st["discharged"][p.level] += 1
            else:
                ev["failed"].append(p)
                st["failures"] += 1
                if p.level == 0:
                    ev["deaths"].append(p)
                    st["deaths"] += 1
                else:
                    p.level -= 1                   # needs re-treatment, now sicker
                    p.wait = 0
                    p.queued_t = self.t + 1
                    p.failures += 1
                    self.queue.append(p)

        self.t += 1
        self._arrivals()
        reward = float(self.reward_fn(self, ev))
        if self.record_history:
            counts = [0] * N_LEVELS
            for p in self.queue:
                counts[p.level] += 1
            rec = {"t": self.t, "reward": reward, "queue_len": len(self.queue),
                   "doctors_busy_frac": 1 - self.free[0] / self.capacity[0],
                   "nurses_busy_frac": 1 - self.free[1] / self.capacity[1],
                   "beds_busy_frac": 1 - self.free[2] / self.capacity[2],
                   "started": len(ev["started"]), "discharged": len(ev["discharged"]),
                   "failed": len(ev["failed"]), "deaths": len(ev["deaths"]),
                   "escalated": len(ev["escalated"]),
                   "infectious": self.sir["I"] if self.sir else 0}
            for i, n in enumerate(counts):
                rec[f"queue_esi{i + 1}"] = n
            self.history.append(rec)
        self._tick_events = self._new_events()
        self._decisions = 0
        return reward

    # ------------------------------------------------------------- arrivals
    def _init_sir(self):
        c = self.cfg
        self.sir = None
        if not c.sir_enabled:
            return
        r0 = c.sir_r0
        if c.sir_r0_sd > 0:
            r0 = float(np.clip(self.rng.normal(c.sir_r0, c.sir_r0_sd), 0.8, 3.0))
        i0 = max(1, int(self.rng.lognormal(math.log(c.sir_initial_infectious), 0.5)))
        n = c.sir_population
        rec = int(c.sir_initial_immune_frac * n)
        gamma = 1.0 / c.sir_infectious_days
        self.sir = {"S": max(n - i0 - rec, 0), "I": i0, "R": rec,
                    "beta": r0 * gamma, "gamma": gamma, "r0": r0}

    def _sir_step(self):
        """One chain-binomial SIR step; returns the number of new infections."""
        s, c = self.sir, self.cfg
        dt = c.tick_minutes / 1440.0
        foi = s["beta"] * s["I"] / c.sir_population
        new_inf = int(self.rng.binomial(s["S"], 1.0 - math.exp(-foi * dt)))
        new_rec = int(self.rng.binomial(s["I"], 1.0 - math.exp(-s["gamma"] * dt)))
        s["S"] -= new_inf
        s["I"] += new_inf - new_rec
        s["R"] += new_rec
        return new_inf

    def _add_patient(self, level, ili):
        self.queue.append(Patient(self._next_id, level, self.t, self.t, ili=ili))
        self._next_id += 1
        self.stats["arrived"] += 1
        self.stats["arrived_ili"] += int(ili)

    def _arrivals(self):
        c = self.cfg
        hour = (self.t * c.tick_minutes / 60.0) % 24
        lam = c.arrival_rate * c.tick_hours * (1 + c.diurnal_amplitude * math.sin(2 * math.pi * (hour - 8) / 24))
        for _ in range(int(self.rng.poisson(max(lam, 0.0)))):
            self._add_patient(int(self.rng.choice(N_LEVELS, p=c.esi_probs)), False)
        if self.sir is not None:
            n_ili = int(self.rng.binomial(self._sir_step(), c.sir_ed_presentation_prob))
            for _ in range(n_ili):
                self._add_patient(int(self.rng.choice(N_LEVELS, p=c.sir_esi_probs)), True)

    # ------------------------------------------------------------- metrics
    def summary(self):
        s, h = self.stats, self.cfg.tick_hours
        ticks = max(s["ticks"], 1)
        return {
            "arrived": s["arrived"],
            "ili_share": s["arrived_ili"] / max(s["arrived"], 1),
            "treated": sum(s["discharged"]),
            "treatment_failures": s["failures"],
            "deaths": s["deaths"],
            "escalations": s["escalations"],
            "mean_wait_hours": h * s["wait_sum"] / max(s["started"], 1),
            "doctor_util": s["doc_busy"] / ticks,
            "nurse_util": s["nurse_busy"] / ticks,
            "bed_util": s["bed_busy"] / ticks,
            "mean_queue": s["queue_sum"] / ticks,
        }

    def level_report(self):
        """Per-ESI-level mean wait (hours) and mean treatment time (minutes) this episode."""
        s, c = self.stats, self.cfg
        out = []
        for i in range(N_LEVELS):
            n = max(s["started_lvl"][i], 1)
            out.append({"esi": i + 1, "started": s["started_lvl"][i],
                        "mean_wait_h": c.tick_hours * s["wait_sum_lvl"][i] / n,
                        "mean_treat_min": c.tick_minutes * s["treat_ticks_lvl"][i] / n})
        return out

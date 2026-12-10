# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------

import math
from pathlib import Path

import numpy as np

from hospital_cao.env import HospitalEnv, HospitalConfig, load_config
from hospital_cao.baselines import ALL_BASELINES

CONFIG_DIR = Path(__file__).resolve().parents[1] / "configs"


def play(env, policy, seed=0):
    env.reset(seed=seed)
    done, total = False, 0.0
    while not done:
        _, r, done, _, _ = env.step(policy.act(env))
        total += r
    return total


def test_resources_conserved_and_nonnegative():
    env = HospitalEnv(HospitalConfig(horizon_hours=24), seed=0)
    env.reset()
    pol = ALL_BASELINES["random"](seed=1)
    done = False
    while not done:
        _, _, done, _, _ = env.step(pol.act(env))
        held = [sum(p.held[i] for p in env.in_treatment) for i in range(3)]
        assert all(f >= 0 for f in env.free)
        assert [f + h for f, h in zip(env.free, held)] == list(env.capacity)


def test_patients_accounted_for():
    env = HospitalEnv(load_config(CONFIG_DIR / "large_ed.yaml", horizon_hours=24))
    for name in ("fifo", "acuity_strict"):
        play(env, ALL_BASELINES[name]())
        s = env.stats
        in_system = len(env.queue) + len(env.in_treatment)
        # every arrival ends as: successfully treated, dead, or still in the system
        assert s["arrived"] == sum(s["discharged"]) + s["deaths"] + in_system


def test_seeded_runs_reproducible_with_sir():
    cfg = load_config(CONFIG_DIR / "large_ed.yaml", horizon_hours=24)
    a = play(HospitalEnv(cfg), ALL_BASELINES["fifo"](), seed=7)
    b = play(HospitalEnv(cfg), ALL_BASELINES["fifo"](), seed=7)
    assert a == b


def test_different_seeds_give_different_outcomes():
    cfg = HospitalConfig(horizon_hours=24)
    rets = {round(play(HospitalEnv(cfg), ALL_BASELINES["fifo"](), seed=s), 3) for s in range(5)}
    assert len(rets) > 1


def test_escalation_is_probabilistic_not_a_timer():
    # Same starting patients waiting; escalation times must vary across seeds.
    cfg = HospitalConfig(arrival_rate=0.0, diurnal_amplitude=0.0)
    first_escalation = []
    for seed in range(12):
        env = HospitalEnv(cfg)
        env.reset(seed=seed)
        env._add_patient(4, False)                       # one ESI-5 patient, never treated
        for _ in range(200):
            env.step(env.K)
            if env.queue[0].level < 4:
                first_escalation.append(env.t)
                break
    assert len(set(first_escalation)) > 3


def test_hazard_matches_configured_mean_time():
    cfg = HospitalConfig(arrival_rate=0.0, diurnal_amplitude=0.0, escalation_mean_hours=(1.0, 2.0, 5.0, 8.0, 2.0))
    times = []
    for seed in range(300):
        env = HospitalEnv(cfg)
        env.reset(seed=seed)
        env._add_patient(4, False)
        while env.queue and env.queue[0].level == 4:
            env.step(env.K)
        times.append(env.t * cfg.tick_hours)
    assert abs(np.mean(times) - 2.0) < 0.35                # exponential waiting with mean 2h


def test_treatment_can_fail_and_failed_patients_requeue_sicker():
    cfg = HospitalConfig(arrival_rate=0.0, diurnal_amplitude=0.0,
                         p_treatment_success=(0.5, 0.5, 0.5, 0.5, 0.5))
    failures = requeued = 0
    for seed in range(40):
        env = HospitalEnv(cfg)
        env.reset(seed=seed)
        env._add_patient(2, False)                       # ESI-3
        env.step(0)                                      # start treatment
        before = env.stats["failures"]
        for _ in range(60):
            env.step(env.K)
            if env.stats["failures"] > before:
                failures += 1
                requeued += int(any(p.level == 1 and p.failures == 1 for p in env.queue))
                break
    assert failures > 5 and requeued == failures


def test_perfect_success_and_no_escalation_has_no_failures():
    cfg = HospitalConfig(horizon_hours=24, p_treatment_success=(1.0,) * 5)
    env = HospitalEnv(cfg)
    play(env, ALL_BASELINES["acuity_strict"]())
    assert env.stats["failures"] == 0


def test_esi1_failure_is_fatal():
    cfg = HospitalConfig(arrival_rate=0.0, diurnal_amplitude=0.0, p_treatment_success=(0.01, 0.9, 0.9, 0.9, 0.9),
                         escalation_mean_hours=(1e6, 1e6, 1e6, 1e6, 1e6))
    env = HospitalEnv(cfg)
    env.reset(seed=0)
    env._add_patient(0, False)
    env.step(0)
    for _ in range(80):
        env.step(env.K)
    assert env.stats["deaths"] == 1 and not env.queue and not env.in_treatment


def test_invalid_action_does_not_advance_time():
    env = HospitalEnv(HospitalConfig())
    env.reset(seed=0)
    t0 = env.t
    _, r, _, _, info = env.step(env.K - 1 if not env.action_mask()[env.K - 1] else 0)
    assert env.t == t0


def test_idle_loop_is_forced_forward():
    env = HospitalEnv(HospitalConfig(max_decisions_per_tick=5))
    env.reset(seed=0)
    for _ in range(5):
        env.step(env.K - 1)
    assert env.t >= 1


def test_obs_shape_and_range():
    env = HospitalEnv(load_config(CONFIG_DIR / "large_ed.yaml"))
    obs, info = env.reset(seed=0)
    assert obs.shape == (env.obs_dim,)
    done = False
    pol = ALL_BASELINES["fifo"]()
    while not done:
        obs, _, done, _, info = env.step(pol.act(env))
        assert obs.min() >= 0.0 and obs.max() <= 1.0 + 1e-6
    assert info["action_mask"].shape == (env.n_actions,)


def test_all_yaml_configs_load_and_run():
    for f in sorted(CONFIG_DIR.glob("*.yaml")):
        env = HospitalEnv(load_config(f, horizon_hours=6))
        env.reset(seed=0)
        env.step(env.K)
    for f in sorted((CONFIG_DIR / "objectives").glob("*.yaml")):
        load_config(CONFIG_DIR / "small_hospital.yaml", f)


def test_config_merge_and_override_order():
    cfg = load_config(CONFIG_DIR / "large_ed.yaml", CONFIG_DIR / "objectives" / "fairness.yaml", arrival_rate=4.0)
    assert cfg.objective == "fairness" and cfg.arrival_rate == 4.0 and cfg.n_doctors == 5 and cfg.sir_enabled


def test_bad_config_rejected():
    for bad in ({"esi_probs": (0.5, 0.5, 0.5, 0.5, 0.5)}, {"queue_order": "random"}, {"n_beds": 0},
                {"mean_treatment_minutes": (1.0, 2.0)}, {"p_treatment_success": (1.1, 1, 1, 1, 1)},
                {"n_doctors": 1, "doctor_slots_each": 2}):    # ESI-1 needs 3 doctor slots
        try:
            HospitalConfig().with_overrides(**bad)
        except ValueError:
            continue
        raise AssertionError(f"accepted bad config {bad}")


def test_acuity_order_puts_sickest_first():
    env = HospitalEnv(HospitalConfig(queue_order="acuity", arrival_rate=8.0))
    env.reset(seed=3)
    for _ in range(8):
        env.step(env.K)
    keys = [(p.level, -p.wait) for p in env.visible_queue()]
    assert keys == sorted(keys)


def test_history_recorded_per_tick():
    env = HospitalEnv(HospitalConfig(horizon_hours=6), record_history=True)
    play(env, ALL_BASELINES["fifo"]())
    assert len(env.history) == env.cfg.horizon
    assert sum(h["deaths"] for h in env.history) == env.stats["deaths"]


def test_tabular_state_is_hashable_and_bounded():
    env = HospitalEnv(load_config(CONFIG_DIR / "tiny.yaml"))
    env.reset(seed=0)
    seen, done = set(), False
    pol = ALL_BASELINES["acuity_first"]()
    while not done:
        s = env.tabular_state()
        seen.add(s)
        assert all(v >= 0 for v in s) and all(c <= 2 for c in s[3:])
        _, _, done, _, _ = env.step(pol.act(env))
    assert len(seen) > 1


def test_every_objective_runs_and_returns_finite():
    for obj in ("risk_weighted", "throughput", "fairness"):
        r = play(HospitalEnv(HospitalConfig(objective=obj, horizon_hours=12)), ALL_BASELINES["fifo"]())
        assert math.isfinite(r)


def test_sir_conserves_population_and_varies_by_seed():
    cfg = load_config(CONFIG_DIR / "large_ed.yaml", horizon_hours=24)
    r0s = set()
    for seed in range(6):
        env = HospitalEnv(cfg)
        play(env, ALL_BASELINES["fifo"](), seed=seed)
        s = env.sir
        assert s["S"] + s["I"] + s["R"] == cfg.sir_population
        r0s.add(round(s["r0"], 4))
    assert len(r0s) > 1                                   # R0 redrawn each episode


def test_sir_disabled_means_no_outbreak_patients():
    env = HospitalEnv(HospitalConfig(horizon_hours=12))
    play(env, ALL_BASELINES["fifo"]())
    assert env.stats["arrived_ili"] == 0 and env.sir is None


def test_observation_includes_global_queue_and_in_treatment_summaries():
    cfg = HospitalConfig(arrival_rate=0.0, diurnal_amplitude=0.0, queue_view=1,
                         horizon_hours=6)
    env = HospitalEnv(cfg)
    env.reset(seed=10)
    # Put two different-acuity patients in the queue; only one is visible.
    env._add_patient(0, False)
    env._add_patient(4, False)
    before = env._obs()
    assert env.obs_dim == 8 + 3 * cfg.queue_view + 4 * 5
    # Queue summary count features are the first five global features after visible slots.
    summary = 8 + 3 * cfg.queue_view
    assert before[summary] > 0 and before[summary + 4] > 0
    # Start the visible critical patient; treatment occupancy/workload must be observable.
    env.step(0)
    after = env._obs()
    treatment_counts = summary + 2 * 5
    treatment_work = summary + 3 * 5
    assert after[treatment_counts] > 0
    assert after[treatment_work] > 0
    assert after.shape == (env.obs_dim,)
    assert after.min() >= 0.0 and after.max() <= 1.0 + 1e-6


# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.# 
# ---------------------------------------------------------------------------

"""Environment configuration (v0.2: ESI-5 levels, stochastic dynamics, SIR outbreaks).

Per-level tuples are indexed 0..4 = ESI 1..5 (0 = sickest).
See docs/parameter_sources.md for where every number comes from, and whether it is
literature-grounded or an assumption we vary in sensitivity analysis.

Load from YAML and merge:
    cfg = load_config("configs/large_ed.yaml", "configs/objectives/fairness.yaml", arrival_rate=6.0)
"""
from dataclasses import dataclass, fields, replace
from pathlib import Path
from typing import Tuple

import yaml

N_LEVELS = 5
ESI_NAMES = ("ESI-1 resuscitation", "ESI-2 emergent", "ESI-3 urgent",
             "ESI-4 less urgent", "ESI-5 non-urgent")
QUEUE_ORDERS = ("arrival", "acuity")


@dataclass
class HospitalConfig:
    # --- time ---
    tick_minutes: int = 15
    horizon_hours: int = 72

    # --- capacity (staff provide concurrent "slots": one physician can cover several
    #     patients at once, one nurse a few) ---
    n_doctors: int = 5
    n_nurses: int = 8
    n_beds: int = 30                     # treatment spaces
    doctor_slots_each: int = 3           # concurrent patients per physician (assumption)
    nurse_slots_each: int = 4            # concurrent patients per nurse (assumption)

    # --- baseline (non-infectious) arrivals ---
    arrival_rate: float = 5.5            # patients per hour, before the daily cycle
    diurnal_amplitude: float = 0.35      # +/- fraction swing; peak mid-afternoon
    esi_probs: Tuple[float, ...] = (0.018, 0.078, 0.363, 0.419, 0.122)   # NHAMCS-based

    # --- per-ESI-level clinical parameters ---
    # slots needed to START treatment: (doctor slots, nurse slots, beds)
    requirements: Tuple[Tuple[int, int, int], ...] = (
        (3, 4, 1), (2, 4, 1), (1, 2, 1), (1, 2, 0), (1, 1, 0))
    # mean treatment time in minutes (lognormal); interpolated from published LOS endpoints
    mean_treatment_minutes: Tuple[float, ...] = (180.0, 150.0, 120.0, 90.0, 60.0)
    treatment_sigma: float = 0.5         # lognormal shape (assumption)
    # probability a completed treatment succeeds (assumption)
    p_treatment_success: Tuple[float, ...] = (0.90, 0.95, 0.97, 0.99, 0.995)
    # mean hours a patient waits before escalating one level (ESI-1: before dying).
    # Becomes a per-tick hazard p = 1 - exp(-tick_hours / mean_hours) (assumption)
    escalation_mean_hours: Tuple[float, ...] = (1.0, 4.0, 12.0, 24.0, 48.0)

    # Staff slots (doctor, nurse) held back for ESI 1-2 patients only, modelling a standing
    # resuscitation team. ESI 3-5 may start only if this reserve stays free afterwards.
    critical_reserve: Tuple[int, int] = (0, 0)

    # --- SIR outbreak layer (adds infectious-illness arrivals on top of baseline) ---
    sir_enabled: bool = False
    sir_population: int = 150_000        # catchment population
    sir_r0: float = 1.28                 # median seasonal-influenza R (Biggerstaff 2014)
    sir_r0_sd: float = 0.10              # per-episode randomisation of R0 (0 = fixed)
    sir_infectious_days: float = 3.0     # mean infectious period
    sir_initial_infectious: int = 600    # median initial infectious count (randomised)
    sir_initial_immune_frac: float = 0.0
    sir_ed_presentation_prob: float = 0.05   # P(new infection presents to ED) (calibrated, see docs)
    sir_esi_probs: Tuple[float, ...] = (0.01, 0.05, 0.34, 0.45, 0.15)

    # --- interface ---
    queue_view: int = 12                 # K actionable waiting patients
    queue_order: str = "arrival"         # "arrival" (oldest first) | "acuity" (sickest first)
    max_decisions_per_tick: int = 30
    invalid_action_penalty: float = 0.01

    # --- objective ---
    objective: str = "risk_weighted"     # risk_weighted | throughput | fairness

    # ------------------------------------------------------------ derived
    @property
    def tick_hours(self) -> float:
        return self.tick_minutes / 60.0

    @property
    def horizon(self) -> int:
        return int(self.horizon_hours * 60 // self.tick_minutes)

    def __post_init__(self):
        for name in ("esi_probs", "requirements", "mean_treatment_minutes",
                     "p_treatment_success", "escalation_mean_hours", "sir_esi_probs"):
            if len(getattr(self, name)) != N_LEVELS:
                raise ValueError(f"{name} must have {N_LEVELS} entries (ESI 1-5)")
        for name in ("esi_probs", "sir_esi_probs"):
            if abs(sum(getattr(self, name)) - 1.0) > 1e-6:
                raise ValueError(f"{name} must sum to 1")
        if any(len(r) != 3 for r in self.requirements):
            raise ValueError("each requirement must be (doctor slots, nurse slots, beds)")
        if not all(0 < p <= 1 for p in self.p_treatment_success):
            raise ValueError("p_treatment_success entries must be in (0, 1]")
        if any(h <= 0 for h in self.escalation_mean_hours) or any(m <= 0 for m in self.mean_treatment_minutes):
            raise ValueError("durations must be positive")
        if self.queue_order not in QUEUE_ORDERS:
            raise ValueError(f"queue_order must be one of {QUEUE_ORDERS}")
        if self.queue_view < 1 or self.horizon < 1 or self.tick_minutes < 1:
            raise ValueError("queue_view, horizon and tick_minutes must be >= 1")
        if len(self.critical_reserve) != 2 or min(self.critical_reserve) < 0:
            raise ValueError("critical_reserve must be (doctor slots, nurse slots), both >= 0")
        if min(self.n_doctors, self.n_nurses, self.n_beds) < 1:
            raise ValueError("need at least one doctor, nurse and bed")
        caps = (self.n_doctors * self.doctor_slots_each, self.n_nurses * self.nurse_slots_each, self.n_beds)
        for lvl, req in enumerate(self.requirements):
            if any(r > c for r, c in zip(req, caps)):
                raise ValueError(f"ESI {lvl + 1} needs more resources than the hospital has")
            if lvl >= 2 and (req[0] + self.critical_reserve[0] > caps[0] or req[1] + self.critical_reserve[1] > caps[1]):
                raise ValueError(f"critical_reserve leaves no room to ever treat ESI {lvl + 1}")

    def with_overrides(self, **kw):
        return replace(self, **_tuplify(kw))

    def to_dict(self):
        return {f.name: getattr(self, f.name) for f in fields(self)}


def _tuplify(x):
    if isinstance(x, dict):
        return {k: _tuplify(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return tuple(_tuplify(v) for v in x)
    return x


def load_config(*paths, **overrides) -> HospitalConfig:
    """Merge YAML files left-to-right (later files win), then apply overrides."""
    merged = {}
    for p in paths:
        with open(Path(p)) as f:
            merged.update(yaml.safe_load(f) or {})
    merged.update(overrides)
    unknown = set(merged) - {f.name for f in fields(HospitalConfig)}
    if unknown:
        raise ValueError(f"Unknown config keys: {sorted(unknown)}")
    return HospitalConfig(**_tuplify(merged))


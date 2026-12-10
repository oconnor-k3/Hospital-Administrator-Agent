"""Does the ranking of policies survive changes to our ASSUMED parameters?

Perturbs each assumption up and down and re-ranks the policies on the risk_weighted
objective. If the ranking is stable, conclusions do not hinge on our invented numbers.
Re-run with a trained agent added once one exists.

    python scripts/sensitivity.py --config configs/large_ed.yaml --episodes 6
"""
import argparse
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import numpy as np
from hospital_cao.env import load_config
from hospital_cao.baselines import ALL_BASELINES
from hospital_cao.evaluation.evaluate import evaluate
from hospital_cao.utils.logging import save_rows_csv

ap = argparse.ArgumentParser()
ap.add_argument("--config", nargs="*", default=[str(ROOT / "configs/large_ed.yaml")])
ap.add_argument("--episodes", type=int, default=6)
args = ap.parse_args()
base = load_config(*args.config)

def scale(t, f):
    return tuple(x * f for x in t)

def failure_scale(f):
    return tuple(max(min(1 - (1 - p) * f, 1.0), 0.01) for p in base.p_treatment_success)

scenarios = {"baseline": base}
for f in (0.5, 2.0):
    scenarios[f"escalation time x{f}"] = base.with_overrides(escalation_mean_hours=scale(base.escalation_mean_hours, f))
    scenarios[f"treatment time x{f}"] = base.with_overrides(mean_treatment_minutes=scale(base.mean_treatment_minutes, f))
    scenarios[f"failure rate x{f}"] = base.with_overrides(p_treatment_success=failure_scale(f))
for f in (0.85, 1.15):
    scenarios[f"arrival rate x{f}"] = base.with_overrides(arrival_rate=base.arrival_rate * f)

rows, ranks = [], {n: [] for n in ALL_BASELINES}
print(f"{'scenario':<24}" + "".join(f"{n:>16}" for n in ALL_BASELINES) + "   best")
for name, cfg in scenarios.items():
    ret = {n: evaluate(cfg, cls(seed=1), n_episodes=args.episodes)["return"] for n, cls in ALL_BASELINES.items()}
    order = sorted(ret, key=ret.get, reverse=True)
    for r, n in enumerate(order, 1):
        ranks[n].append(r)
    print(f"{name:<24}" + "".join(f"{ret[n]:>16.0f}" for n in ALL_BASELINES) + f"   {order[0]}")
    rows.append({"scenario": name, **{n: round(v, 1) for n, v in ret.items()}, "best": order[0]})
print("\nmean rank across scenarios (1 = best):")
for n in ALL_BASELINES:
    print(f"  {n:<16}{np.mean(ranks[n]):.2f}   (best rank {min(ranks[n])}, worst {max(ranks[n])})")
save_rows_csv(rows, ROOT / "results" / "logs" / "sensitivity_baselines.csv")

# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.# 
# ---------------------------------------------------------------------------

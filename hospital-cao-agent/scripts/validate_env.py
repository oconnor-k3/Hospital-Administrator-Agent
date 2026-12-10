"""Sanity checks that the simulator reproduces known stylised facts (face validity).

    python scripts/validate_env.py [--config configs/large_ed.yaml]

1. Load curve: waiting time should rise sharply as utilisation approaches 100% (queueing theory).
2. Priority works: under an acuity-based policy, sicker patients should wait less.
3. Length of stay by ESI level vs published national medians (about 200 min for ESI-1 down to
   about 80 min for ESI-5; Theiling et al. 2020).
4. SIR outbreak layer: influenza-like share of arrivals vs the published ~8% of ED visits
   (AHRQ HCUP Statistical Brief 269) and epidemic growth rates.
"""
import argparse
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import numpy as np
from hospital_cao.env import HospitalConfig, HospitalEnv, load_config
from hospital_cao.baselines import ALL_BASELINES
from hospital_cao.evaluation.evaluate import run_episode

ap = argparse.ArgumentParser()
ap.add_argument("--config", nargs="*", default=[str(ROOT / "configs/large_ed.yaml")])
ap.add_argument("--episodes", type=int, default=8)
args = ap.parse_args()
base = load_config(*args.config)

def run(cfg, policy_name, n):
    rows, lv = [], []
    for s in range(n):
        env = HospitalEnv(cfg)
        pol = ALL_BASELINES[policy_name](seed=s)
        rows.append(run_episode(env, pol, s)); lv.append(env.level_report())
    return rows, lv

print("1) LOAD CURVE (FIFO, no outbreak layer): wait should blow up near saturation")
print(f"{'arrivals/hr':>12}{'doc util':>10}{'nurse util':>12}{'mean wait (h)':>15}{'deaths':>9}")
for mult in (0.5, 0.75, 1.0, 1.25, 1.5):
    cfg = base.with_overrides(sir_enabled=False, arrival_rate=base.arrival_rate * mult)
    rows, _ = run(cfg, "fifo", args.episodes)
    m = lambda k: float(np.mean([r[k] for r in rows]))
    print(f"{cfg.arrival_rate:>12.2f}{m('doctor_util'):>10.2f}{m('nurse_util'):>12.2f}{m('mean_wait_hours'):>15.2f}{m('deaths'):>9.1f}")

print("\n2) PRIORITY (acuity_strict, no outbreak): mean wait by ESI level")
cfg = base.with_overrides(sir_enabled=False)
_, lv = run(cfg, "acuity_strict", args.episodes)
print(f"{'ESI':>4}{'wait (h)':>10}{'treat (min)':>13}{'LOS (min)':>11}{'published LOS (min)':>22}")
pub = ["~200", "-", "-", "-", "~80"]
for i in range(5):
    w = np.mean([l[i]["mean_wait_h"] for l in lv]); t = np.mean([l[i]["mean_treat_min"] for l in lv])
    print(f"{i+1:>4}{w:>10.2f}{t:>13.0f}{w*60+t:>11.0f}{pub[i]:>22}")

print("\n3) OUTBREAK LAYER: influenza-like share of arrivals and epidemic size over the episode")
cfg = base.with_overrides(sir_enabled=True)
shares, peaks, r0s = [], [], []
for s in range(30):
    env = HospitalEnv(cfg); env.reset(seed=s)
    r0s.append(env.sir["r0"]); i0 = env.sir["I"]
    done = False
    pol = ALL_BASELINES["fifo"]()
    while not done:
        _, _, done, _, _ = env.step(pol.act(env))
    shares.append(env.summary()["ili_share"]); peaks.append(env.sir["I"] / i0)
print(f"ILI share of arrivals: mean {np.mean(shares):.1%}  (range {min(shares):.1%}-{max(shares):.1%}); published ~8% of ED visits")
print(f"R0 drawn per episode: mean {np.mean(r0s):.2f} (range {min(r0s):.2f}-{max(r0s):.2f}); infectious count ratio end/start: median {np.median(peaks):.2f}")

# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.# 
# ---------------------------------------------------------------------------

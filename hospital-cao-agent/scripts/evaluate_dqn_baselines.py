# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------

"""Evaluate a saved DQN checkpoint against all five heuristic baselines.

Run from the repository root:
python3 scripts/evaluate_dqn_baselines.py \
  --config configs/overloaded_acuity.yaml \
  --model results/models/dqn_overloaded_pilot.pt.best \
  --episodes 200 --seed-start 10000 \
  --output results/logs/dqn_overloaded_all_baselines.csv
"""
from __future__ import annotations
import argparse
import csv
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hospital_cao.agents.dqn import DQNAgent
from hospital_cao.baselines import ALL_BASELINES
from hospital_cao.env import HospitalEnv, load_config

METRICS = ("return", "treated", "deaths", "escalations", "treatment_failures", "mean_wait_hours", "doctor_util", "mean_queue")


def run_dqn(cfg, agent, seed):
    env = HospitalEnv(cfg)
    obs, info = env.reset(seed=seed)
    done = False
    total = 0.0
    while not done:
        action = agent.act(obs, info["action_mask"], explore=False)
        obs, reward, terminated, truncated, info = env.step(action)
        total += float(reward)
        done = bool(terminated or truncated)
    row = env.summary()
    row["return"] = total
    return row


def run_baseline(cfg, policy_cls, seed):
    env = HospitalEnv(cfg)
    env.reset(seed=seed)
    policy = policy_cls(seed=seed)
    done = False
    total = 0.0
    while not done:
        _, reward, terminated, truncated, _ = env.step(policy.act(env))
        total += float(reward)
        done = bool(terminated or truncated)
    row = env.summary()
    row["return"] = total
    return row


def paired_ci(diffs, samples, seed):
    rng = np.random.default_rng(seed)
    draws = rng.choice(diffs, size=(samples, len(diffs)), replace=True).mean(axis=1)
    return np.percentile(draws, [2.5, 97.5])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", default="configs/tiny.yaml")
    ap.add_argument("--model", default="results/models/dqn_tiny.pt")
    ap.add_argument("--episodes", type=int, default=200)
    ap.add_argument("--seed-start", type=int, default=10000)
    ap.add_argument("--bootstrap-samples", type=int, default=20000)
    ap.add_argument("--output", default="results/logs/dqn_all_baselines.csv")
    args = ap.parse_args()
    if args.episodes < 2 or args.bootstrap_samples < 1000:
        ap.error("Use at least 2 episodes and 1000 bootstrap samples")

    cfg = load_config(ROOT / args.config)
    if cfg.queue_order != "acuity":
        ap.error("Evaluation requires queue_order: acuity")

    first_env = HospitalEnv(cfg)
    agent = DQNAgent(first_env.obs_dim, first_env.n_actions, seed=0, device="cpu")
    model_path = ROOT / args.model
    if not model_path.exists():
        ap.error(f"DQN checkpoint not found: {model_path}")
    agent.load_weights(model_path)

    seeds = list(range(args.seed_start, args.seed_start + args.episodes))
    results = {"dqn": []}
    for name in ALL_BASELINES:
        results[name] = []

    for i, seed in enumerate(seeds, 1):
        results["dqn"].append(run_dqn(cfg, agent, seed))
        for name, policy_cls in ALL_BASELINES.items():
            results[name].append(run_baseline(cfg, policy_cls, seed))
        if i % 10 == 0 or i == len(seeds):
            print(f"Evaluated {i}/{len(seeds)} matched scenarios")

    out = ROOT / args.output
    out.parent.mkdir(parents=True, exist_ok=True)
    fields = ["seed", "policy"] + list(METRICS)
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for policy, rows in results.items():
            for seed, row in zip(seeds, rows):
                writer.writerow({"seed": seed, "policy": policy, **{m: row.get(m, "") for m in METRICS}})

    print("\nHELD-OUT DQN VS FIVE HEURISTIC BASELINES")
    print(f"Seeds: {seeds[0]}–{seeds[-1]} ({len(seeds)} matched scenarios)")
    print(f"{'Policy':<18}{'Mean return':>14}{'Deaths':>12}{'Treated':>12}{'Wait (h)':>12}{'DQN diff 95% CI':>30}")
    dqn_returns = np.asarray([r["return"] for r in results["dqn"]], dtype=float)
    for idx, (name, rows) in enumerate(results.items()):
        vals = {m: float(np.mean([r[m] for r in rows])) for m in METRICS}
        if name == "dqn":
            ci_text = "—"
        else:
            diffs = dqn_returns - np.asarray([r["return"] for r in rows], dtype=float)
            lo, hi = paired_ci(diffs, args.bootstrap_samples, 20261209 + idx)
            ci_text = f"[{lo:.2f}, {hi:.2f}]"
        print(f"{name:<18}{vals['return']:>14.2f}{vals['deaths']:>12.2f}{vals['treated']:>12.2f}{vals['mean_wait_hours']:>12.2f}{ci_text:>30}")
        if name != "dqn":
            if lo > 0:
                print(f"  Evidence favors DQN over {name} on paired reward.")
            elif hi < 0:
                print(f"  Evidence favors {name} over DQN on paired reward.")
            else:
                print(f"  No conclusive reward difference vs {name} (CI includes zero).")
    print(f"\nPer-seed results saved to: {out}")


if __name__ == "__main__":
    main()

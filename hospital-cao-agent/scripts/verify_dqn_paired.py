# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------

"""Paired held-out verification of a saved DQN checkpoint vs Acuity Strict.

Run from repository root:
python3 scripts/verify_dqn_paired.py --model results/models/dqn_tiny.pt --seed-start 1623 --episodes 100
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


def run_baseline(cfg, policy, seed):
    env = HospitalEnv(cfg)
    env.reset(seed=seed)
    done = False
    total = 0.0
    while not done:
        _, reward, terminated, truncated, _ = env.step(policy.act(env))
        total += float(reward)
        done = bool(terminated or truncated)
    row = env.summary()
    row["return"] = total
    return row


def avg(rows, key):
    return float(np.mean([r[key] for r in rows]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/tiny.yaml")
    ap.add_argument("--model", default="results/models/dqn_tiny.pt")
    ap.add_argument("--episodes", type=int, default=100)
    ap.add_argument("--seed-start", type=int, default=1623)
    ap.add_argument("--bootstrap-samples", type=int, default=20000)
    ap.add_argument("--output", default="results/logs/dqn_paired_verification.csv")
    args = ap.parse_args()
    if args.episodes < 2 or args.bootstrap_samples < 1000:
        ap.error("Use at least 2 episodes and 1000 bootstrap samples")

    cfg = load_config(ROOT / args.config)
    if cfg.queue_order != "acuity":
        ap.error("Verification requires queue_order: acuity")
    first_env = HospitalEnv(cfg)
    agent = DQNAgent(first_env.obs_dim, first_env.n_actions, seed=0, device="cpu")
    model_path = ROOT / args.model
    if not model_path.exists():
        ap.error(f"DQN checkpoint not found: {model_path}")
    agent.load_weights(model_path)

    seeds = list(range(args.seed_start, args.seed_start + args.episodes))
    dqn_rows, strict_rows = [], []
    strict_cls = ALL_BASELINES["acuity_strict"]
    strict_policy = strict_cls(seed=0)
    for i, seed in enumerate(seeds, 1):
        dqn_rows.append(run_dqn(cfg, agent, seed))
        strict_rows.append(run_baseline(cfg, strict_policy, seed))
        if i % 10 == 0 or i == len(seeds):
            print(f"Evaluated {i}/{len(seeds)} paired seeds")

    dqn_returns = np.asarray([r["return"] for r in dqn_rows], dtype=float)
    strict_returns = np.asarray([r["return"] for r in strict_rows], dtype=float)
    diffs = dqn_returns - strict_returns
    rng = np.random.default_rng(20261209)
    # Paired bootstrap: resample seed-level differences, preserving the pairing.
    samples = rng.choice(diffs, size=(args.bootstrap_samples, len(diffs)), replace=True).mean(axis=1)
    ci_low, ci_high = np.percentile(samples, [2.5, 97.5])
    wins = int(np.sum(diffs > 1e-9))
    ties = int(np.sum(np.abs(diffs) <= 1e-9))
    losses = int(np.sum(diffs < -1e-9))

    out = ROOT / args.output
    out.parent.mkdir(parents=True, exist_ok=True)
    fields = ["seed", "dqn_return", "acuity_strict_return", "paired_difference",
              "dqn_deaths", "strict_deaths", "dqn_treated", "strict_treated",
              "dqn_wait_hours", "strict_wait_hours"]
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for seed, dr, sr, diff in zip(seeds, dqn_rows, strict_rows, diffs):
            writer.writerow({
                "seed": seed, "dqn_return": dr["return"],
                "acuity_strict_return": sr["return"], "paired_difference": diff,
                "dqn_deaths": dr["deaths"], "strict_deaths": sr["deaths"],
                "dqn_treated": dr["treated"], "strict_treated": sr["treated"],
                "dqn_wait_hours": dr["mean_wait_hours"],
                "strict_wait_hours": sr["mean_wait_hours"],
            })

    print("\nPAIRED HELD-OUT VERIFICATION")
    print(f"Seeds: {seeds[0]}–{seeds[-1]} ({len(seeds)} matched scenarios)")
    print(f"DQN mean return:          {dqn_returns.mean():.3f}")
    print(f"Acuity Strict mean return:{strict_returns.mean():.3f}")
    print(f"Mean paired difference:   {diffs.mean():.3f} (DQN - Acuity Strict)")
    print(f"95% paired bootstrap CI:  [{ci_low:.3f}, {ci_high:.3f}]")
    print(f"DQN wins / ties / losses: {wins} / {ties} / {losses}")
    print(f"DQN deaths / episode:     {avg(dqn_rows, 'deaths'):.3f}")
    print(f"Strict deaths / episode:  {avg(strict_rows, 'deaths'):.3f}")
    print(f"DQN treated / episode:    {avg(dqn_rows, 'treated'):.3f}")
    print(f"Strict treated / episode: {avg(strict_rows, 'treated'):.3f}")
    print(f"DQN wait (hours):         {avg(dqn_rows, 'mean_wait_hours'):.3f}")
    print(f"Strict wait (hours):      {avg(strict_rows, 'mean_wait_hours'):.3f}")
    if ci_low > 0:
        print("Interpretation: CI is entirely above zero; evidence favors DQN on these paired seeds.")
    elif ci_high < 0:
        print("Interpretation: CI is entirely below zero; evidence favors Acuity Strict on these paired seeds.")
    else:
        print("Interpretation: CI includes zero; this test does not establish a reward advantage.")
    print(f"Per-seed results saved to: {out}")


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------

"""Train tabular Q-learning and compare it with all five baselines.

Run from the repository root:
    python scripts/train_q_learning.py --episodes 3000 --eval-episodes 100
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hospital_cao.agents import QLearningAgent
from hospital_cao.baselines import ALL_BASELINES
from hospital_cao.env import HospitalEnv, load_config


METRICS = (
    "return", "treated", "deaths", "escalations", "treatment_failures",
    "mean_wait_hours", "doctor_util", "mean_queue",
)


def play_training_episode(env, agent, seed):
    env.reset(seed=seed)
    done = False
    total_return = 0.0

    while not done:
        state = agent.state(env)
        action = agent.act(env, explore=True)
        _, reward, terminated, truncated, info = env.step(action)
        done = bool(terminated or truncated)

        next_state = agent.state(env)
        agent.update(
            state, action, reward, next_state,
            info["action_mask"], done,
        )
        total_return += float(reward)

    agent.end_episode()
    result = env.summary()
    result["return"] = total_return
    return result


def play_greedy_episode(env, agent, seed):
    env.reset(seed=seed)
    done = False
    total_return = 0.0

    while not done:
        action = agent.act(env, explore=False)
        _, reward, terminated, truncated, _ = env.step(action)
        done = bool(terminated or truncated)
        total_return += float(reward)

    result = env.summary()
    result["return"] = total_return
    return result


def mean(rows, key):
    return sum(float(row[key]) for row in rows) / len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default="configs/tiny.yaml")
    parser.add_argument("--episodes", type=int, default=3000)
    parser.add_argument("--eval-episodes", type=int, default=100)
    parser.add_argument("--seed", type=int, default=123)
    parser.add_argument("--alpha", type=float, default=0.15)
    parser.add_argument("--gamma", type=float, default=0.95)
    parser.add_argument("--epsilon", type=float, default=1.0)
    parser.add_argument("--epsilon-min", type=float, default=0.05)
    parser.add_argument("--epsilon-decay", type=float, default=0.995)
    parser.add_argument("--max-count", type=int, default=2)
    parser.add_argument("--objective", choices=("risk_weighted", "throughput", "fairness"),
                        default=None, help="override objective; train a separate table per objective")
    parser.add_argument("--model", default="results/models/q_learning_tiny.json")
    parser.add_argument("--training-log", default="results/logs/q_learning_training.csv")
    parser.add_argument("--comparison-log", default="results/logs/q_learning_comparison.csv")
    args = parser.parse_args()

    if args.episodes < 1 or args.eval_episodes < 1:
        parser.error("--episodes and --eval-episodes must be positive")

    cfg = load_config(ROOT / args.config)
    if args.objective:
        cfg = cfg.with_overrides(objective=args.objective)
    if cfg.queue_order != "acuity":
        parser.error("Use a config with queue_order: acuity for stable patient-slot meaning.")

    train_env = HospitalEnv(cfg)
    agent = QLearningAgent(
        train_env.n_actions, alpha=args.alpha, gamma=args.gamma,
        epsilon=args.epsilon, epsilon_min=args.epsilon_min,
        epsilon_decay=args.epsilon_decay, max_count=args.max_count, seed=args.seed,
    )

    train_rows = []
    progress_every = max(1, args.episodes // 10)
    for episode in range(args.episodes):
        metrics = play_training_episode(train_env, agent, args.seed + episode)
        train_rows.append({
            "episode": episode + 1,
            "epsilon_after_episode": agent.epsilon,
            **{key: metrics[key] for key in METRICS},
        })
        if (episode + 1) % progress_every == 0:
            recent = train_rows[-min(100, len(train_rows)):]
            print(
                f"Training {episode + 1}/{args.episodes} | "
                f"epsilon={agent.epsilon:.3f} | "
                f"recent mean return={mean(recent, 'return'):.3f}"
            )

    model_path = ROOT / args.model
    agent.save(model_path)
    training_path = ROOT / args.training_log
    training_path.parent.mkdir(parents=True, exist_ok=True)
    with training_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(train_rows[0]))
        writer.writeheader()
        writer.writerows(train_rows)

    # Held-out seeds: never used for Q-learning updates.
    eval_seeds = [args.seed + args.episodes + i for i in range(args.eval_episodes)]
    eval_env = HospitalEnv(cfg)
    q_rows = [play_greedy_episode(eval_env, agent, seed) for seed in eval_seeds]

    comparison_rows = []
    for key in METRICS:
        comparison_rows.append({
            "policy": "q_learning",
            "objective": cfg.objective,
            "metric": key,
            "mean": mean(q_rows, key),
        })

    # Same held-out episode seeds for every baseline, making comparisons paired.
    for name, policy_class in ALL_BASELINES.items():
        baseline_rows = []
        policy = policy_class(seed=args.seed)
        env = HospitalEnv(cfg)
        for seed in eval_seeds:
            env.reset(seed=seed)
            done = False
            total_return = 0.0
            while not done:
                _, reward, terminated, truncated, _ = env.step(policy.act(env))
                done = bool(terminated or truncated)
                total_return += float(reward)
            row = env.summary()
            row["return"] = total_return
            baseline_rows.append(row)
        for key in METRICS:
            comparison_rows.append({
                "policy": name,
                "objective": cfg.objective,
                "metric": key,
                "mean": mean(baseline_rows, key),
            })

    comparison_path = ROOT / args.comparison_log
    comparison_path.parent.mkdir(parents=True, exist_ok=True)
    with comparison_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["policy", "objective", "metric", "mean"])
        writer.writeheader()
        writer.writerows(comparison_rows)

    print(f"\nEvaluation on {args.eval_episodes} held-out seeds | objective={cfg.objective}")
    print(f"{'policy':<16}" + "".join(f"{m:>20}" for m in METRICS))
    grouped = {"q_learning": q_rows}
    # Reconstruct grouped summaries from the comparison rows for display.
    for name in ["random", "fifo", "acuity_first", "acuity_strict", "shortest_first"]:
        grouped[name] = [
            {row["metric"]: row["mean"] for row in comparison_rows if row["policy"] == name}
        ]
    for name, rows in grouped.items():
        vals = {m: (mean(rows, m) if name == "q_learning" else rows[0][m]) for m in METRICS}
        print(f"{name:<16}" + "".join(f"{vals[m]:>20.3f}" for m in METRICS))

    print(f"\nSaved Q-table: {model_path}")
    print(f"Saved training log: {training_path}")
    print(f"Saved comparison: {comparison_path}")


if __name__ == "__main__":
    main()

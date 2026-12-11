# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------

"""Train prioritized Double DQN and compare it with heuristic baselines.

Example:
python3 scripts/train_dqn.py --config configs/large_ed_acuity.yaml --episodes 500
"""

import argparse
import csv
import random
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hospital_cao.agents.dqn import DQNAgent
from hospital_cao.agents.q_learning import QLearningAgent
from hospital_cao.baselines import ALL_BASELINES
from hospital_cao.env import HospitalEnv, load_config


METRICS = (
    "return",
    "treated",
    "deaths",
    "escalations",
    "treatment_failures",
    "mean_wait_hours",
    "doctor_util",
    "mean_queue",
)


def run_episode(env, agent, seed, train=False):
    obs, info = env.reset(seed=seed)
    done = False
    total_reward = 0.0
    episode_losses = []

    while not done:
        action_mask = info["action_mask"]
        action = agent.act(obs, action_mask, explore=train)
        next_obs, reward, terminated, truncated, next_info = env.step(action)
        done = bool(terminated or truncated)

        if train:
            # Patient-start decisions can happen without advancing simulation time.
            # Discount only when the hospital clock advances.
            elapsed_discount = agent.gamma if next_info["t"] > info["t"] else 1.0
            agent.remember(
                obs,
                action,
                reward,
                next_obs,
                next_info["action_mask"],
                done,
                discount=elapsed_discount,
            )
            loss = agent.learn()
            if loss is not None:
                episode_losses.append(loss)

        obs, info = next_obs, next_info
        total_reward += float(reward)

    if train:
        agent.end_episode()

    result = env.summary()
    result["return"] = total_reward
    result["mean_loss"] = (
        float(np.mean(episode_losses)) if episode_losses else float("nan")
    )
    return result


def mean(rows, key):
    return float(np.mean([row[key] for row in rows]))


def evaluate_baseline(policy_class, cfg, seeds, policy_seed):
    rows = []
    policy = policy_class(seed=policy_seed)

    for seed in seeds:
        env = HospitalEnv(cfg)
        env.reset(seed=seed)
        done = False
        total_reward = 0.0

        while not done:
            _, reward, terminated, truncated, _ = env.step(policy.act(env))
            done = bool(terminated or truncated)
            total_reward += float(reward)

        row = env.summary()
        row["return"] = total_reward
        rows.append(row)

    return rows


def write_rows(path, rows):
    path = ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/tiny.yaml")
    parser.add_argument("--episodes", type=int, default=1500)
    parser.add_argument("--eval-episodes", type=int, default=100)
    parser.add_argument("--seed", type=int, default=123)
    parser.add_argument(
        "--eval-seed-start",
        type=int,
        default=1623,
        help="First held-out test seed; keep fixed when comparing training durations.",
    )
    parser.add_argument(
        "--objective",
        choices=("risk_weighted", "throughput", "fairness"),
        default=None,
    )
    parser.add_argument("--model", default="results/models/dqn_tiny.pt")
    parser.add_argument("--training-log", default="results/logs/dqn_training.csv")
    parser.add_argument("--comparison-log", default="results/logs/dqn_comparison.csv")
    parser.add_argument("--device", default=None)
    parser.add_argument("--learning-rate", type=float, default=3e-4)
    parser.add_argument("--epsilon-decay", type=float, default=0.9995)
    parser.add_argument("--validation-episodes", type=int, default=200)
    parser.add_argument("--validation-seed-start", type=int, default=1123)
    parser.add_argument("--eval-interval", type=int, default=500)

    args = parser.parse_args()

    if min(
        args.episodes,
        args.eval_episodes,
        args.validation_episodes,
        args.eval_interval,
    ) < 1:
        parser.error("episode counts and evaluation interval must be positive")

    random.seed(args.seed)
    np.random.seed(args.seed)

    config_path = ROOT / args.config
    cfg = load_config(config_path)
    if args.objective:
        cfg = cfg.with_overrides(objective=args.objective)

    if cfg.queue_order != "acuity":
        parser.error(
            "Use a config with queue_order: acuity for stable patient-slot meaning."
        )

    env = HospitalEnv(cfg)
    agent = DQNAgent(
        env.obs_dim,
        env.n_actions,
        seed=args.seed,
        device=args.device,
        learning_rate=args.learning_rate,
        epsilon_decay=args.epsilon_decay,
    )

    training_rows = []
    validation_rows = []
    log_interval = max(1, args.episodes // 10)
    validation_seeds = [
        args.validation_seed_start + i for i in range(args.validation_episodes)
    ]
    best_validation_return = -float("inf")
    best_model_path = ROOT / (args.model + ".best")

    print(f"Training DQN on config: {args.config}")
    print(f"Objective: {cfg.objective}")
    print(f"Episodes: {args.episodes}")

    for episode in range(args.episodes):
        result = run_episode(env, agent, args.seed + episode, train=True)
        training_rows.append(
            {
                "episode": episode + 1,
                "epsilon": agent.epsilon,
                "mean_loss": result["mean_loss"],
                **{key: result[key] for key in METRICS},
            }
        )

        if (episode + 1) % log_interval == 0:
            recent = training_rows[-min(100, len(training_rows)):]
            recent_losses = [
                row["mean_loss"]
                for row in recent
                if np.isfinite(row["mean_loss"])
            ]
            loss_text = (
                f" | mean loss={np.mean(recent_losses):.4f}"
                if recent_losses
                else " | mean loss=n/a"
            )
            print(
                f"Training {episode + 1}/{args.episodes}"
                f" | epsilon={agent.epsilon:.3f}"
                f" | recent return={mean(recent, 'return'):.3f}"
                f"{loss_text}"
            )

        should_validate = (
            (episode + 1) % args.eval_interval == 0
            or episode + 1 == args.episodes
        )
        if should_validate:
            validation = [
                run_episode(HospitalEnv(cfg), agent, seed, train=False)
                for seed in validation_seeds
            ]
            validation_return = mean(validation, "return")
            validation_rows.append(
                {
                    "episode": episode + 1,
                    "validation_mean_return": validation_return,
                    "validation_mean_deaths": mean(validation, "deaths"),
                    "validation_mean_treated": mean(validation, "treated"),
                    "validation_mean_wait_hours": mean(
                        validation, "mean_wait_hours"
                    ),
                }
            )
            print(
                f"Validation at episode {episode + 1}: "
                f"mean return={validation_return:.3f} "
                f"(best={max(best_validation_return, validation_return):.3f})"
            )

            if validation_return > best_validation_return:
                best_validation_return = validation_return
                agent.save(best_model_path)

    # Restore the best checkpoint selected using validation seeds.
    model_path = ROOT / args.model
    agent.load_weights(best_model_path)
    agent.save(model_path)
    print(f"Saved best DQN model to: {model_path}")

    validation_log_path = args.training_log + ".validation.csv"
    write_rows(validation_log_path, validation_rows)
    write_rows(args.training_log, training_rows)

    # Final evaluation uses held-out seeds not used for training or validation.
    test_seeds = [args.eval_seed_start + i for i in range(args.eval_episodes)]
    dqn_rows = [
        run_episode(HospitalEnv(cfg), agent, seed, train=False)
        for seed in test_seeds
    ]
    all_rows = {"dqn": dqn_rows}

    for name, policy_class in ALL_BASELINES.items():
        print(f"Evaluating baseline: {name}")
        all_rows[name] = evaluate_baseline(
            policy_class, cfg, test_seeds, args.eval_seed_start  # same Random baseline in every run
        )

    # The saved Q-learning checkpoint was trained for the Tiny environment only.
    q_path = ROOT / "results/models/q_learning_tiny.json"
    if q_path.exists() and Path(args.config).name == "tiny.yaml":
        q_agent = QLearningAgent.load(q_path, seed=args.seed)
        if q_agent.n_actions == env.n_actions:
            q_rows = []
            for seed in test_seeds:
                q_env = HospitalEnv(cfg)
                q_env.reset(seed=seed)
                done = False
                total_reward = 0.0
                while not done:
                    _, reward, terminated, truncated, _ = q_env.step(
                        q_agent.act(q_env, explore=False)
                    )
                    done = bool(terminated or truncated)
                    total_reward += float(reward)
                row = q_env.summary()
                row["return"] = total_reward
                q_rows.append(row)
            all_rows["q_learning_existing_checkpoint"] = q_rows
        else:
            print("Skipping Tiny Q-learning checkpoint: action-space mismatch.")
    else:
        print("Skipping Tiny Q-learning checkpoint: this is not the Tiny config.")

    comparison_rows = []
    for policy_name, rows in all_rows.items():
        for seed, row in zip(test_seeds, rows):
            comparison_rows.append({"policy": policy_name, "seed": seed, **row})

    write_rows(args.comparison_log, comparison_rows)

    print("\nHELD-OUT EVALUATION: mean results across policies")
    print("Policy                         Return    Treated    Deaths    Mean wait")
    print("-" * 76)
    for policy_name, rows in all_rows.items():
        print(
            f"{policy_name:30s}"
            f" {mean(rows, 'return'):8.3f}"
            f" {mean(rows, 'treated'):10.3f}"
            f" {mean(rows, 'deaths'):9.3f}"
            f" {mean(rows, 'mean_wait_hours'):11.3f}"
        )

    print(f"\nTraining log: {ROOT / args.training_log}")
    print(f"Validation log: {ROOT / validation_log_path}")
    print(f"Comparison log: {ROOT / args.comparison_log}")


if __name__ == "__main__":
    main()

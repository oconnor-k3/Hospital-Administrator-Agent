# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------
"""Re-score already-trained models on a larger test set (default 500 scenarios). No training.

Every saved model in results/runs/models (DQN *.pt, Q-learning q_/q2_/qd_ *.json) and all five
baselines are replayed on the same test seeds, 50000-50499 by default. The first 100 of those
are the original test seeds, so this extends the original test set rather than replacing it,
and the script checks that its first 100 results reproduce the original files exactly.

Run from the repository root (conda env active):
    python scripts/evaluate_500.py                       # everything, 6 processes
    python scripts/evaluate_500.py --objectives risk_weighted --jobs 4
    python scripts/evaluate_500.py --episodes 5          # quick smoke test (writes to results/test5)

Writes per-seed results to <out>/logs/ in the same format as the training runs, then runs
scripts/analyze_runs.py on <out> (report in <out>/analysis/report.md).
"""
from __future__ import annotations

import argparse
import csv
import re
import subprocess
import sys
import time
from multiprocessing import get_context
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

CONFIGS = ["tiny", "small_hospital_acuity", "overloaded_acuity", "large_ed_acuity", "large_ed_surge_acuity"]
OBJECTIVES = ["risk_weighted", "throughput", "fairness"]
METRICS = ("return", "treated", "deaths", "escalations", "treatment_failures",
           "mean_wait_hours", "doctor_util", "mean_queue")
MODEL_RE = re.compile(r"^(?P<agent>dqn|q2|qd|q)_(?P<config>%s)_(?P<objective>%s)_s(?P<seed>\d+)\.(?P<ext>pt|json)$"
                      % ("|".join(sorted(CONFIGS, key=len, reverse=True)), "|".join(OBJECTIVES)))


def find_models(models_dir, configs, objectives, agents):
    found = {}
    for p in sorted(Path(models_dir).iterdir()):
        m = MODEL_RE.match(p.name)          # ".best" copies do not match; the saved model IS the best
        if m and m["config"] in configs and m["objective"] in objectives and m["agent"] in agents:
            found.setdefault((m["config"], m["objective"]), []).append((m["agent"], int(m["seed"]), p))
    return found


def play(cfg, seed, choose):
    """One test episode; choose(env, obs, info) returns an action."""
    from hospital_cao.env import HospitalEnv
    env = HospitalEnv(cfg)
    obs, info = env.reset(seed=seed)
    done, total = False, 0.0
    while not done:
        obs, reward, terminated, truncated, info = env.step(choose(env, obs, info))
        total += float(reward)
        done = bool(terminated or truncated)
    row = env.summary()
    row["return"] = total
    return row


def evaluate_task(task):
    """Baselines + every model for one (config, objective). Runs in its own process."""
    config, objective, models, seeds, out_logs = task
    from hospital_cao.baselines import ALL_BASELINES
    from hospital_cao.env import load_config
    cfg = load_config(ROOT / "configs" / f"{config}.yaml").with_overrides(objective=objective)
    t0 = time.time()

    # Baselines exactly as the training scripts ran them: one policy object seeded with the
    # first test seed, a fresh environment per test seed.
    baseline_rows = {}
    for name, cls in ALL_BASELINES.items():
        policy = cls(seed=seeds[0])
        baseline_rows[name] = [play(cfg, s, lambda env, o, i, p=policy: p.act(env)) for s in seeds]

    written = []
    for agent, train_seed, path in models:
        if agent == "dqn":
            import torch
            torch.set_num_threads(1)
            from hospital_cao.agents.dqn import DQNAgent
            from hospital_cao.env import HospitalEnv
            probe = HospitalEnv(cfg)
            model = DQNAgent(probe.obs_dim, probe.n_actions, seed=0, device="cpu")
            model.load_weights(path)
            choose = lambda env, o, i, m=model: m.act(o, i["action_mask"], explore=False)
            policy_name = "dqn"
            out = out_logs / f"dqn_{config}_{objective}_s{train_seed}_comparison.csv"
        else:
            from hospital_cao.agents import QLearningAgent
            model = QLearningAgent.load(path, seed=train_seed)
            choose = lambda env, o, i, m=model: m.act(env, explore=False)
            policy_name = "q_learning"
            out = out_logs / f"{agent}_{config}_{objective}_s{train_seed}_comparison.csv.per_seed.csv"
        rows = [{"policy": policy_name, "seed": s, **{k: r[k] for k in METRICS}}
                for s, r in zip(seeds, (play(cfg, s, choose) for s in seeds))]
        for name, brs in baseline_rows.items():
            rows += [{"policy": name, "seed": s, **{k: r[k] for k in METRICS}} for s, r in zip(seeds, brs)]
        with out.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["policy", "seed", *METRICS])
            w.writeheader()
            w.writerows(rows)
        written.append(out)
    return config, objective, written, time.time() - t0


def check_against_original(written, runs_logs, n_original):
    """The first n_original seeds must reproduce the original training-run test files exactly."""
    ok, bad, missing = 0, [], 0
    for out in written:
        orig = runs_logs / out.name
        if not orig.exists():
            missing += 1
            continue
        old = {(r["policy"], int(r["seed"])): r for r in csv.DictReader(open(orig, encoding="utf-8"))
               if r["policy"] != "q_learning_existing_checkpoint"}
        new = [r for r in csv.DictReader(open(out, encoding="utf-8"))]
        mism = 0
        for r in new:
            key = (r["policy"], int(r["seed"]))
            if key in old and any(float(r[m]) != float(old[key][m]) for m in METRICS):
                mism += 1
        compared = sum(1 for r in new if (r["policy"], int(r["seed"])) in old)
        if mism or compared == 0:
            bad.append(f"{out.name}: {mism} mismatching of {compared} overlapping rows")
        else:
            ok += 1
    return ok, bad, missing


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", default="results/runs", help="folder with models/ and logs/ from training")
    ap.add_argument("--out", default=None, help="output folder (default results/test<episodes>)")
    ap.add_argument("--episodes", type=int, default=500)
    ap.add_argument("--seed-start", type=int, default=50000, help="first test seed (original test set start)")
    ap.add_argument("--configs", nargs="+", default=CONFIGS, choices=CONFIGS)
    ap.add_argument("--objectives", nargs="+", default=OBJECTIVES, choices=OBJECTIVES)
    ap.add_argument("--agents", nargs="+", default=["dqn", "q", "q2", "qd"], choices=["dqn", "q", "q2", "qd"])
    ap.add_argument("--jobs", type=int, default=6)
    args = ap.parse_args()

    runs = ROOT / args.runs
    out = ROOT / (args.out or f"results/test{args.episodes}")
    (out / "logs").mkdir(parents=True, exist_ok=True)
    seeds = list(range(args.seed_start, args.seed_start + args.episodes))
    found = find_models(runs / "models", args.configs, args.objectives, args.agents)
    if not found:
        raise SystemExit(f"No models found in {runs / 'models'} for that selection")
    # biggest tasks first so the parallel slots stay busy
    order = sorted(found, key=lambda k: (-CONFIGS.index(k[0]), OBJECTIVES.index(k[1])))
    tasks = [(c, o, found[(c, o)], seeds, out / "logs") for c, o in order]
    n_models = sum(len(v) for v in found.values())
    print(f"Evaluating {n_models} models + 5 baselines on {len(seeds)} test seeds "
          f"({seeds[0]}-{seeds[-1]}) in {len(tasks)} situations, {args.jobs} at a time. Started {time.ctime()}",
          flush=True)

    written = []
    with get_context("spawn").Pool(args.jobs) as pool:
        for config, objective, files, secs in pool.imap_unordered(evaluate_task, tasks):
            written += files
            print(f"  done in {secs / 60:4.1f} min: {config} / {objective} ({len(files)} models)", flush=True)

    ok, bad, missing = check_against_original(written, runs / "logs", min(100, len(seeds)))
    print(f"\nReproduction check (first test seeds vs the original runs): {ok} files identical"
          + (f", {missing} with no original to compare" if missing else ""))
    for b in bad:
        print("  MISMATCH:", b)
    with (out / "reproduction_check.txt").open("w", encoding="utf-8") as f:
        f.write(f"{ok} files identical on the overlapping seeds; {missing} without an original\n")
        f.writelines(f"MISMATCH: {b}\n" for b in bad)

    print(f"Finished {time.ctime()}. Running the analysis...", flush=True)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "analyze_runs.py"), "--runs", str(out),
                    "--expected-seeds", "0"], check=False)
    if bad:
        sys.exit(1)


if __name__ == "__main__":
    main()

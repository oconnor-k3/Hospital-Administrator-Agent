# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------
"""Summarise Q-learning and DQN runs: validation curves, test results vs baselines, flags.

Run from the repository root after the experiment grid (or the pilot):
    python scripts/analyze_runs.py                     # analyses results/runs
    python scripts/analyze_runs.py --runs results/pilot

Writes to <runs>/analysis/:
    report.md               readable summary with flags (start here)
    run_summary.csv         one row per trained model: checkpoints, best/final validation, test score
    vs_baselines.csv        each model vs each baseline on the same test seeds (paired)
    method_vs_method.csv    each pair of methods (DQN, Q-learning variants) on the same test seeds (paired)
    validation_curves.png   validation return over training, one panel per config x reward
    test_vs_best_baseline.png  each model's test return minus the best baseline's, +/- 2 SE

Notes on the statistics:
  * Test comparisons are paired: every policy is run on the same held-out seeds, so we
    take per-seed differences and report mean +/- standard error (SE) of those differences.
    "better"/"worse" means the difference is more than 2 SE from zero; otherwise "tie".
  * The SE only covers variation across test scenarios for ONE trained model. Variation
    between training seeds is only visible when N_SEEDS > 1 (see the seed-agreement flag).
  * Validation is used to choose the checkpoint, so the best validation score is
    optimistic; "selection gap" = best validation - test return measures that optimism.
"""
from __future__ import annotations

import argparse
import csv
import math
import re
import statistics as st
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIGS = ["tiny", "small_hospital_acuity", "overloaded_acuity", "large_ed_acuity", "large_ed_surge_acuity"]
CONFIG_LABEL = {"tiny": "Tiny", "small_hospital_acuity": "Small hospital", "overloaded_acuity": "Overloaded",
                "large_ed_acuity": "Large ED", "large_ed_surge_acuity": "Large ED + surge"}
OBJECTIVES = ["risk_weighted", "throughput", "fairness"]
# File prefixes: q = original Q-learning, q2 = Q-learning v2 (bucketed state + per-tick discount),
# qd = ablation (original state + per-tick discount only).
AGENTS = {"dqn": "DQN", "q": "Q-learning", "q2": "Q-learning v2", "qd": "Q-learning (tick discount only)"}
AGENT_POLICY = {"dqn": "dqn", "q": "q_learning", "q2": "q_learning", "qd": "q_learning"}
PAIRS = [("dqn", "q"), ("dqn", "q2"), ("dqn", "qd"), ("q2", "q"), ("qd", "q"), ("q2", "qd")]
BASELINES = ["random", "fifo", "acuity_first", "acuity_strict", "shortest_first"]
METRICS = ["return", "deaths", "treated", "mean_wait_hours"]
COLOR = {"dqn": "#257de0", "q": "#f47230", "q2": "#00b894", "qd": "#f2a600"}   # categorical slots 1-4
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
VALIDATION_SEEDS = 100   # seeds per validation checkpoint (set by --validation-seeds)

NAME_RE = re.compile(
    r"^(?P<agent>dqn|q2|qd|q)_(?P<config>%s)(?:_(?P<objective>%s))?(?:_s(?P<seed>\d+))?$"
    % ("|".join(sorted(CONFIGS, key=len, reverse=True)), "|".join(OBJECTIVES)))


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# Config files were renamed on 10 Dec 2026 (the "_dqn" suffix meant "acuity-ordered queue",
# and both methods use them). Old result-file names are still recognised.
OLD_CONFIG_NAMES = [("large_ed_surge_dqn", "large_ed_surge_acuity"), ("large_ed_dqn", "large_ed_acuity"),
                    ("overloaded_dqn", "overloaded_acuity"), ("small_hospital_dqn", "small_hospital_acuity")]


def parse_name(stem):
    for old, new in OLD_CONFIG_NAMES:
        stem = stem.replace(old, new)
    m = NAME_RE.match(stem)
    if not m:
        return None
    return (m["agent"], m["config"], m["objective"] or "risk_weighted", int(m["seed"] or 1))


def discover(runs_dir):
    """Map (agent, config, objective, seed) -> dict of file paths."""
    runs = defaultdict(dict)
    for p in runs_dir.rglob("*.csv"):
        if "analysis" in p.parts:
            continue
        name = p.name
        for suffix, kind in [("_training.csv.validation.csv", "validation"),
                             ("_training.csv", "training"),
                             ("_comparison.csv.per_seed.csv", "per_seed"),
                             ("_comparison.csv", "comparison")]:
            if name.endswith(suffix):
                key = parse_name(name[: -len(suffix)])
                if key:
                    runs[key][kind] = p
                break
    return runs


def per_seed_results(files, agent):
    """policy -> {seed: row} from the per-seed test file of one run."""
    path = files.get("comparison") if agent == "dqn" else files.get("per_seed")
    if not path:
        return None
    out = defaultdict(dict)
    for r in read_csv(path):
        if "seed" not in r:          # an old averages-only file
            return None
        if r["policy"] == "q_learning_existing_checkpoint":
            continue                 # stale Tiny checkpoint that train_dqn.py adds
        out[r["policy"]][int(r["seed"])] = {m: float(r[m]) for m in METRICS}
    return out


def paired(a, b, metric="return"):
    seeds = sorted(set(a) & set(b))
    d = [a[s][metric] - b[s][metric] for s in seeds]
    if len(d) < 2:
        return None
    mean = st.mean(d)
    se = st.stdev(d) / math.sqrt(len(d))
    wins = sum(x > 0 for x in d)
    verdict = "tie" if se == 0 and mean == 0 else ("better" if mean > 2 * se else "worse" if mean < -2 * se else "tie")
    return {"n": len(d), "diff": mean, "se": se, "z": mean / se if se else float("inf"),
            "wins": wins, "verdict": verdict}


def mean_of(rows, metric):
    return st.mean(r[metric] for r in rows.values())


def analyse(runs_dir):
    runs = discover(runs_dir)
    summary, vs_rows, qd_rows, flags = [], [], [], []
    tests = {}

    for key in sorted(runs, key=lambda k: (CONFIGS.index(k[1]), OBJECTIVES.index(k[2]), k[0], k[3])):
        agent, config, objective, seed = key
        files = runs[key]
        row = {"agent": AGENTS[agent], "config": config, "objective": objective, "seed": seed}
        label = f"{AGENTS[agent]} · {CONFIG_LABEL[config]} · {objective} · seed {seed}"

        if "training" in files:
            tr = read_csv(files["training"])
            row["episodes"] = int(tr[-1]["episode"])
            eps_col = "epsilon" if "epsilon" in tr[-1] else "epsilon_after_episode"
            row["final_epsilon"] = round(float(tr[-1][eps_col]), 4)
        val = read_csv(files["validation"]) if "validation" in files else []
        if not val and "training" in files:   # test-only folders (evaluate_500.py) have no training logs
            flags.append(("Missing", label, "no validation log (run failed, still running, or validation disabled)"))
        res = per_seed_results(files, agent)
        me = res.get(AGENT_POLICY[agent]) if res else None
        if val:
            # Noise of one validation average: estimated from the per-seed spread of this
            # model's test returns (validation and test seeds come from the same distribution).
            noise = st.stdev(r["return"] for r in me.values()) / math.sqrt(VALIDATION_SEEDS) if me else 0.0
            v = [float(r["validation_mean_return"]) for r in val]
            ep = [int(r["episode"]) for r in val]
            b = max(range(len(v)), key=v.__getitem__)
            span = max(v) - min(v)
            run_best, collapses = -float("inf"), 0
            for x in v:
                if run_best - x > max(0.5 * span, 4 * noise) and span > 0:
                    collapses += 1
                run_best = max(run_best, x)
            row.update(checkpoints=len(v), first_val=v[0], best_val=v[b], best_episode=ep[b],
                       final_val=v[-1], collapses=collapses, validation_noise_se=noise)
            total = row.get("episodes", ep[-1])
            third = max(1, len(v) // 3)
            # Robust to one-off collapses: the late checkpoints (median of the last third) must
            # beat the best checkpoint seen before them, by more than twice the noise.
            late, earlier_best = st.median(v[-third:]), max(v[:-third])
            if ep[b] >= 0.8 * total and len(v) >= 6 and late - earlier_best > 2 * noise:
                flags.append(("Still improving", label,
                              f"best checkpoint at episode {ep[b]} of {total}; the last third of checkpoints "
                              f"beats every earlier one by {late - earlier_best:,.1f}; more episodes may help"))
            if collapses:
                flags.append(("Unstable", label,
                              f"{collapses} checkpoint(s) dropped far below the best so far "
                              f"(more than half the curve's range and 4x the validation noise); "
                              "keeping the best checkpoint protects the result"))
        if not me:
            flags.append(("Missing", label, "no per-seed test results"))
            summary.append(row)
            continue
        tests[key] = res
        R = [r["return"] for r in me.values()]
        row.update(test_seeds=len(R), test_return=st.mean(R), test_se=st.stdev(R) / math.sqrt(len(R)),
                   test_deaths=mean_of(me, "deaths"), test_treated=mean_of(me, "treated"),
                   test_wait_h=mean_of(me, "mean_wait_hours"))
        if "best_val" in row:
            row["selection_gap"] = row["best_val"] - row["test_return"]
            sd = st.stdev(R)
            if row["selection_gap"] > 2 * sd * math.sqrt(2 / len(R)):
                flags.append(("Selection gap", label,
                              f"best validation {row['best_val']:.1f} vs test {row['test_return']:.1f}; "
                              "the chosen checkpoint looked better than it is"))

        best_b = max((b for b in BASELINES if b in res), key=lambda b: mean_of(res[b], "return"))
        row["best_baseline"] = best_b
        for b in BASELINES:
            if b not in res:
                continue
            p = paired(me, res[b])
            vs = {"agent": AGENTS[agent], "config": config, "objective": objective, "seed": seed,
                  "baseline": b, "is_best_baseline": b == best_b, **p}
            for m in METRICS[1:]:
                vs[f"agent_{m}"] = mean_of(me, m)
                vs[f"baseline_{m}"] = mean_of(res[b], m)
            vs_rows.append(vs)
            if b == best_b:
                row.update(vs_best_diff=p["diff"], vs_best_se=p["se"], vs_best_verdict=p["verdict"])
                if p["verdict"] == "tie":
                    flags.append(("Close call", label,
                                  f"ties best baseline {b} ({p['diff']:+.1f} +/- {p['se']:.1f}); "
                                  "worth a second training seed before claiming a result"))
        summary.append(row)

    # Method vs method, paired on the shared test seeds.
    for (agent, config, objective, seed), res in tests.items():
        for first, second in PAIRS:
            if agent != first:
                continue
            other = tests.get((second, config, objective, seed))
            if not other:
                continue
            p = paired(res[AGENT_POLICY[first]], other[AGENT_POLICY[second]])
            qd_rows.append({"first": AGENTS[first], "second": AGENTS[second], "config": config,
                            "objective": objective, "seed": seed, **p})

    # Agreement across training seeds (only when there is more than one).
    verdicts = defaultdict(set)
    for r in summary:
        if "vs_best_verdict" in r:
            verdicts[(r["agent"], r["config"], r["objective"])].add(r["vs_best_verdict"])
    for (a, c, o), vset in verdicts.items():
        if len(vset) > 1:
            flags.append(("Seeds disagree", f"{a} · {CONFIG_LABEL[c]} · {o}",
                          f"training seeds give different verdicts vs the best baseline: {sorted(vset)}"))
    return runs, summary, vs_rows, qd_rows, flags, tests


def write_csv(path, rows):
    if not rows:
        return
    keys = []
    for r in rows:
        keys += [k for k in r if k not in keys]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


def fmt(x, nd=1):
    return "" if x is None or x == "" else (f"{x:,.{nd}f}" if isinstance(x, float) else str(x))


def plot_validation(runs, summary, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    cells = sorted({(k[1], k[2]) for k in runs}, key=lambda c: (CONFIGS.index(c[0]), OBJECTIVES.index(c[1])))
    rows_c = [c for c in CONFIGS if any(x[0] == c for x in cells)]
    cols_o = [o for o in OBJECTIVES if any(x[1] == o for x in cells)]
    fig, axes = plt.subplots(len(rows_c), len(cols_o), figsize=(4.2 * len(cols_o), 2.8 * len(rows_c)),
                             squeeze=False)
    best_base = {(r["config"], r["objective"]): (r["best_baseline"], r.get("test_return") - r.get("vs_best_diff", 0))
                 for r in summary if "best_baseline" in r and "vs_best_diff" in r}
    for i, c in enumerate(rows_c):
        for j, o in enumerate(cols_o):
            ax = axes[i][j]
            for s in ax.spines.values():
                s.set_color(GRID)
            ax.tick_params(colors=INK2, labelsize=8)
            ax.grid(axis="y", color=GRID, linewidth=0.8)
            ax.set_axisbelow(True)
            drawn = False
            for (agent, cc, oo, seed), files in sorted(runs.items()):
                if (cc, oo) != (c, o) or "validation" not in files:
                    continue
                val = read_csv(files["validation"])
                ep = [int(r["episode"]) for r in val]
                v = [float(r["validation_mean_return"]) for r in val]
                total = ep[-1]
                x = [100 * e / total for e in ep]
                ls = "-" if seed == 1 else "--"
                ax.plot(x, v, color=COLOR[agent], linewidth=2, linestyle=ls,
                        marker="o", markersize=3.5, label=f"{AGENTS[agent]}" + (f" seed {seed}" if seed > 1 else ""))
                b = max(range(len(v)), key=v.__getitem__)
                ax.plot([x[b]], [v[b]], marker="o", markersize=8, color=COLOR[agent],
                        markeredgecolor="white", markeredgewidth=2, zorder=5)
                drawn = True
            if (c, o) in best_base:
                name, val_b = best_base[(c, o)]
                ax.axhline(val_b, color=INK2, linestyle=":", linewidth=1.5)
                ax.annotate(f"best baseline: {name} (test)", xy=(0, val_b), xycoords=("axes fraction", "data"),
                            xytext=(3, -3), textcoords="offset points", ha="left", va="top",
                            fontsize=7, color=INK2)
            if not drawn:
                ax.text(0.5, 0.5, "no run", transform=ax.transAxes, ha="center", color=INK2)
            if i == 0:
                ax.set_title(o.replace("_", "-"), fontsize=10, color=INK)
            if j == 0:
                ax.set_ylabel(f"{CONFIG_LABEL[c]}\nvalidation return", fontsize=9, color=INK)
            if i == len(rows_c) - 1:
                ax.set_xlabel("training progress (% of episodes)", fontsize=8, color=INK2)
    handles, labels = [], []
    for ax in axes.flat:
        for h, l in zip(*ax.get_legend_handles_labels()):
            if l not in labels:
                handles.append(h); labels.append(l)
    fig.suptitle("Validation return at each checkpoint\n(large dot = checkpoint kept)", y=0.995, fontsize=11, color=INK)
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.955), ncol=len(labels),
               frameon=False, fontsize=9)
    fig.text(0.5, -0.005, "Validation uses 100 seeds; the dotted reference line is the best baseline on the separate test seeds.",
             ha="center", fontsize=8, color=INK2)
    fig.tight_layout(rect=(0, 0.02, 1, 0.93))
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_test(summary, path):
    """One small panel per situation, each with its own x scale (rewards differ in scale)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    rows = [r for r in summary if "vs_best_diff" in r]
    cells = sorted({(r["config"], r["objective"]) for r in rows},
                   key=lambda c: (CONFIGS.index(c[0]), OBJECTIVES.index(c[1])))
    if not cells:
        return
    inv = {v: k for k, v in AGENTS.items()}
    order = [AGENTS[k] for k in AGENTS if any(r["agent"] == AGENTS[k] for r in rows)]
    fig, axes = plt.subplots(len(cells), 1, figsize=(6.5, (0.45 + 0.35 * len(order)) * len(cells) + 1.3),
                             squeeze=False)
    for ax, (c, o) in zip(axes[:, 0], cells):
        mine = [r for r in rows if (r["config"], r["objective"]) == (c, o)]
        lo = min([0.0] + [r["vs_best_diff"] - 2 * r["vs_best_se"] for r in mine])
        hi = max([0.0] + [r["vs_best_diff"] + 2 * r["vs_best_se"] for r in mine])
        pad = 0.08 * (hi - lo or 1)
        for r in mine:
            y = order.index(r["agent"]) + 0.12 * (r["seed"] - 1)
            col = COLOR[inv[r["agent"]]]
            ax.errorbar(r["vs_best_diff"], y, xerr=2 * r["vs_best_se"], fmt="o", color=col, markersize=7,
                        elinewidth=2, capsize=0, markeredgecolor="white", markeredgewidth=1.5)
            ax.annotate(f"{r['vs_best_diff']:+,.0f}  ({r['vs_best_verdict']})", (r["vs_best_diff"], y),
                        xytext=(0, 7), textcoords="offset points", ha="center", fontsize=7, color=INK2)
        ax.axvline(0, color=INK2, linewidth=1)
        ax.set_xlim(lo - pad, hi + pad)
        ax.set_ylim(len(order) - 0.4, -0.75)
        ax.set_yticks(range(len(order)))
        ax.set_yticklabels(order, fontsize=8, color=INK)
        best = mine[0]["best_baseline"]
        ax.set_title(f"{CONFIG_LABEL[c]} · {o.replace('_', '-')}   (best baseline: {best})",
                     fontsize=8.5, color=INK, loc="left")
        ax.grid(axis="x", color=GRID, linewidth=0.8)
        ax.set_axisbelow(True)
        for sp in ax.spines.values():
            sp.set_color(GRID)
        ax.tick_params(colors=INK2, labelsize=7.5)
    axes[-1, 0].set_xlabel("test return minus best baseline (same 100 test seeds); bar = ±2 SE", fontsize=8, color=INK2)
    fig.suptitle("Learned policy vs the best baseline in each situation\n"
                 "right of the line = learned policy scores higher; each panel has its own scale",
                 fontsize=10, color=INK, y=0.995)
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def write_report(path, runs_dir, runs, summary, vs_rows, qd_rows, flags, expected_seeds):
    try:
        shown = runs_dir.relative_to(ROOT)
    except ValueError:
        shown = runs_dir
    L = ["<!--", "-" * 75, "Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this "
         "project, as well as debugging syntax issues if the code broke.", "-" * 75, "-->", "",
         f"# Run analysis: `{shown}`", ""]
    present = {k[0] for k in runs}
    expected = {(a, c, o, s) for a in AGENTS if a in present for c in CONFIGS for o in OBJECTIVES for s in range(1, expected_seeds + 1)}
    found = {(r[0], r[1], r[2], r[3]) for r in runs}
    done = {(r_["agent"], r_["config"], r_["objective"], r_["seed"]) for r_ in summary if "test_return" in r_}
    L.append(f"Models with test results: **{len(done)}**. ")
    if expected_seeds:
        missing = sorted(expected - found, key=lambda k: (k[0], CONFIGS.index(k[1]), OBJECTIVES.index(k[2]), k[3]))
        L.append(f"Expected for the full grid: {len(expected)}; with no files at all: {len(missing)}.")
        if missing:
            L += ["", "Runs with no output files (failed before writing, or not run yet):", ""]
            L += [f"- {AGENTS[a]} · {CONFIG_LABEL[c]} · {o} · seed {s}" for a, c, o, s in missing]
    timing = runs_dir / "timing.txt"
    if timing.exists():
        failed = [l.strip() for l in timing.read_text(encoding="utf-8").splitlines() if l.startswith("FAILED")]
        if failed:
            L += ["", f"**{len(failed)} run(s) reported FAILED in `timing.txt`** (see `stdout/` for the error):", ""]
            L += [f"- {l}" for l in failed]
    L += ["", "Figures: `validation_curves.png`, `test_vs_best_baseline.png`. Data: `run_summary.csv`, "
          "`vs_baselines.csv`, `method_vs_method.csv`.", ""]

    L += ["## Flags", ""]
    if flags:
        L += ["| Flag | Run | Detail |", "|---|---|---|"]
        order = ["Missing", "Seeds disagree", "Close call", "Still improving", "Selection gap", "Unstable"]
        for f in sorted(flags, key=lambda f: order.index(f[0])):
            L.append(f"| {f[0]} | {f[1]} | {f[2]} |")
    else:
        L.append("None.")

    L += ["", "## Each model vs the best baseline (test seeds)", "",
          "Difference = model minus best baseline, mean ± SE over the paired test seeds; "
          "**better/worse** = more than 2 SE from zero.", "",
          "| Config | Reward | Model | Seed | Test return | Best baseline | Difference | Verdict | Deaths | Treated | Wait (h) |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in summary:
        if "test_return" not in r:
            continue
        L.append(f"| {CONFIG_LABEL[r['config']]} | {r['objective']} | {r['agent']} | {r['seed']} | "
                 f"{fmt(r['test_return'])} | {r.get('best_baseline', '')} | "
                 f"{fmt(r.get('vs_best_diff'))} ± {fmt(r.get('vs_best_se'))} | {r.get('vs_best_verdict', '')} | "
                 f"{fmt(r['test_deaths'], 2)} | {fmt(r['test_treated'])} | {fmt(r['test_wait_h'], 2)} |")

    L += ["", "## Training and checkpoint selection", "",
          "| Config | Reward | Model | Seed | Episodes | Final ε | Best checkpoint (episode) | Best val. | Final val. | Collapses | Selection gap |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in summary:
        if "best_val" not in r:
            continue
        L.append(f"| {CONFIG_LABEL[r['config']]} | {r['objective']} | {r['agent']} | {r['seed']} | "
                 f"{r.get('episodes', '')} | {r.get('final_epsilon', '')} | {r['best_episode']} | "
                 f"{fmt(r['best_val'])} | {fmt(r['final_val'])} | {r['collapses']} | {fmt(r.get('selection_gap'))} |")

    groups = defaultdict(list)
    for r in summary:
        if "vs_best_diff" in r:
            groups[(r["agent"], r["config"], r["objective"])].append(r)
    multi = {k: sorted(v, key=lambda r: r["seed"]) for k, v in groups.items() if len(v) > 1}
    if multi:
        L += ["", "## Across training seeds", "",
              "Same settings and test seeds; only the training seed differs. If the seeds' differences "
              "vs the best baseline are far apart compared with their ± SE, results depend on the training run.", "",
              "| Config | Reward | Model | Best baseline | Each seed: difference (verdict) | Mean difference | Seed spread |",
              "|---|---|---|---|---|---|---|"]
        for (a_, c, o), rs in sorted(multi.items(), key=lambda kv: (CONFIGS.index(kv[0][1]), OBJECTIVES.index(kv[0][2]), kv[0][0])):
            each = "; ".join(f"s{r['seed']}: {r['vs_best_diff']:+,.1f} ± {r['vs_best_se']:,.1f} ({r['vs_best_verdict']})" for r in rs)
            d = [r["vs_best_diff"] for r in rs]
            L.append(f"| {CONFIG_LABEL[c]} | {o} | {a_} | {rs[0]['best_baseline']} | {each} | "
                     f"{st.mean(d):+,.1f} | {max(d) - min(d):,.1f} |")

    if qd_rows:
        L += ["", "## Method vs method (same test seeds)", "",
              "Difference = first minus second; verdict is for the first method.", ""]
        for pair in dict.fromkeys((r["first"], r["second"]) for r in qd_rows):
            L += [f"### {pair[0]} vs {pair[1]}", "",
                  "| Config | Reward | Seed | Difference | Verdict | First wins |", "|---|---|---|---|---|---|"]
            for r in qd_rows:
                if (r["first"], r["second"]) == pair:
                    L.append(f"| {CONFIG_LABEL[r['config']]} | {r['objective']} | {r['seed']} | "
                             f"{fmt(r['diff'])} ± {fmt(r['se'])} | {r['verdict']} | {r['wins']}/{r['n']} |")
            L.append("")

    L += ["", "## Each model vs every baseline", "",
          "| Config | Reward | Model | Seed | Baseline | Difference | Verdict | Model deaths | Baseline deaths |",
          "|---|---|---|---|---|---|---|---|---|"]
    for r in vs_rows:
        L.append(f"| {CONFIG_LABEL[r['config']]} | {r['objective']} | {r['agent']} | {r['seed']} | {r['baseline']} | "
                 f"{fmt(r['diff'])} ± {fmt(r['se'])} | {r['verdict']} | {fmt(r['agent_deaths'], 2)} | "
                 f"{fmt(r['baseline_deaths'], 2)} |")
    L += ["", "Notes: the SE covers test-scenario variation for one trained model, not variation between "
          "training seeds. Rewards differ in scale, so compare within a reward, not across rewards."]
    Path(path).write_text("\n".join(L) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", default="results/runs", help="folder holding the run logs")
    ap.add_argument("--expected-seeds", type=int, default=None,
                    help="training seeds expected per run, for the missing-run check (default: 1 for results/runs)")
    ap.add_argument("--validation-seeds", type=int, default=100,
                    help="validation episodes per checkpoint used in training (for the noise estimate)")
    args = ap.parse_args()
    global VALIDATION_SEEDS
    VALIDATION_SEEDS = args.validation_seeds
    runs_dir = (ROOT / args.runs) if not Path(args.runs).is_absolute() else Path(args.runs)
    out = runs_dir / "analysis"
    out.mkdir(parents=True, exist_ok=True)
    runs, summary, vs_rows, qd_rows, flags, _ = analyse(runs_dir)
    if not runs:
        raise SystemExit(f"No run logs found under {runs_dir}")
    expected = args.expected_seeds if args.expected_seeds is not None else (1 if runs_dir.name == "runs" else 0)
    write_csv(out / "run_summary.csv", summary)
    write_csv(out / "vs_baselines.csv", vs_rows)
    write_csv(out / "method_vs_method.csv", qd_rows)
    if any("validation" in f for f in runs.values()):
        plot_validation(runs, summary, out / "validation_curves.png")
    plot_test(summary, out / "test_vs_best_baseline.png")
    write_report(out / "report.md", runs_dir, runs, summary, vs_rows, qd_rows, flags, expected)
    print(f"Analysed {len(runs)} runs; {len(flags)} flag(s). See {out / 'report.md'}")


if __name__ == "__main__":
    main()

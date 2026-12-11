# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------
"""Two compact figures for the executive summary, from the 500-scenario evaluation.

    python scripts/make_summary_figures.py            # reads results/test500/analysis, writes results/summary_figures

Figure 1: every learned policy vs the best heuristic in each of the 15 settings, on one scale
          (difference in standard errors, so settings with different rewards are comparable).
Figure 2: deaths per 72-hour shift under heavy load (risk-weighted reward): DQN vs the best heuristic.
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "results/test500/analysis"
OUT = ROOT / "results/summary_figures"
CONFIGS = ["tiny", "small_hospital_acuity", "overloaded_acuity", "large_ed_acuity", "large_ed_surge_acuity"]
LABEL = {"tiny": "Tiny", "small_hospital_acuity": "Small hospital", "overloaded_acuity": "Overloaded",
         "large_ed_acuity": "Large ED", "large_ed_surge_acuity": "Large ED + surge"}
OBJ = {"risk_weighted": "risk-weighted", "throughput": "throughput", "fairness": "fairness"}
HEUR = {"acuity_strict": "Acuity Strict", "acuity_first": "Acuity First", "fifo": "FIFO",
        "shortest_first": "Shortest First", "random": "Random"}
BLUE, BLUE_LIGHT, ORANGE, AQUA, GREY = "#257de0", "#84b9f3", "#f47230", "#00b894", "#9a9a9a"
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"


def style(ax):
    for s in ax.spines.values():
        s.set_color(GRID)
    ax.tick_params(colors=INK2, labelsize=8)
    ax.set_axisbelow(True)


def figure1(summary):
    cells = [(c, o) for c in CONFIGS for o in OBJ]
    methods = [("DQN", BLUE, "o", -0.22), ("Q-learning v2", AQUA, "s", 0.0), ("Q-learning", ORANGE, "^", 0.22)]
    lo = -12
    fig, ax = plt.subplots(figsize=(6.5, 5.4))
    ax.axvspan(-2, 2, color="#efefef", zorder=0, label="statistically tied (within ±2 SE)")
    ax.axvline(0, color=INK2, linewidth=1)
    for name, col, mk, dy in methods:
        for i, (c, o) in enumerate(cells):
            r = summary.get((name, c, o))
            if not r:
                continue
            z = float(r["vs_best_diff"]) / float(r["vs_best_se"])
            x = max(z, lo)
            ax.plot(x, i + dy, marker=mk, color=col, markersize=6.5, markeredgecolor="white",
                    markeredgewidth=1, linestyle="none", label=name if i == 0 else None, zorder=3)
            if z < lo:
                ax.annotate(f"{z:.0f}", (x, i + dy), xytext=(-6, 0), textcoords="offset points",
                            ha="right", va="center", fontsize=6.5, color=INK2)
    ax.set_yticks(range(len(cells)))
    ax.set_yticklabels([f"{LABEL[c]} · {OBJ[o]}  (best: {HEUR[summary[('DQN', c, o)]['best_baseline']]})"
                        for c, o in cells], fontsize=7.5, color=INK)
    for k in range(3, len(cells), 3):
        ax.axhline(k - 0.5, color=GRID, linewidth=0.8)
    ax.set_ylim(len(cells) - 0.5, -0.6)
    ax.set_xlim(lo - 2.6, 4)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_xlabel("difference from the best heuristic, in standard errors\n"
                  "(left = worse; points below −12 are clipped and labelled with their value)", fontsize=8, color=INK2)
    h, l = ax.get_legend_handles_labels()
    order = [l.index(x) for x in ["DQN", "Q-learning v2", "Q-learning", "statistically tied (within ±2 SE)"]]
    ax.legend([h[i] for i in order], [l[i] for i in order], loc="lower left", frameon=False, fontsize=7.5,
              ncol=4, bbox_to_anchor=(-0.02, 1.0), handletextpad=0.3, columnspacing=1.0)
    ax.set_title("Learned policies vs the best heuristic in each setting\n(500 held-out test shifts, paired)",
                 fontsize=10, color=INK, pad=22)
    style(ax)
    fig.tight_layout()
    fig.savefig(OUT / "fig1_vs_best_heuristic.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def figure2(summary, vs):
    heavy = ["overloaded_acuity", "large_ed_acuity", "large_ed_surge_acuity"]
    bars = []   # per setting: (label, value, colour, hatch)
    verdict = {}
    for c in heavy:
        best = next(r for r in vs if r["agent"] == "DQN" and r["config"] == c and r["objective"] == "risk_weighted"
                    and r["seed"] == "1" and r["is_best_baseline"] == "True")
        row = [(HEUR[best["baseline"]], float(best["baseline_deaths"]), GREY, None)]
        vds = []
        for seed, col in (("1", BLUE), ("2", BLUE_LIGHT)):
            r = next(x for x in vs if x["agent"] == "DQN" and x["config"] == c and x["objective"] == "risk_weighted"
                     and x["seed"] == seed and x["is_best_baseline"] == "True")
            row.append((f"DQN seed {seed}", float(r["agent_deaths"]), col, None))
            vds.append(r["verdict"])
        q2 = summary[("Q-learning v2", c, "risk_weighted")]
        row.append(("Q-learning v2", float(q2["test_deaths"]), AQUA, None))
        bars.append(row)
        verdict[c] = vds
    fig, ax = plt.subplots(figsize=(6.5, 3.3))
    width, gap = 0.19, 0.03
    for g, (c, row) in enumerate(zip(heavy, bars)):
        for j, (lab, val, col, _) in enumerate(row):
            x = g + (j - 1.5) * (width + gap)
            ax.bar(x, val, width, color=col, label=lab if (g == 0 and j > 0) else None, zorder=2)
            ax.text(x, val + 0.6, f"{val:.1f}", ha="center", va="bottom", fontsize=7, color=INK)
            if j == 0:
                ax.text(x, -1.2, lab, ha="center", va="top", fontsize=6.5, color=INK2, rotation=0)
    ax.bar(0, 0, color=GREY, label="best heuristic (named under its bar)")
    ax.set_xticks(range(len(heavy)))
    ax.set_xticklabels([f"{LABEL[c]}\n{verdict[c][0]} · {verdict[c][1]}" for c in heavy],
                       fontsize=8, color=INK)
    fig.text(0.01, -0.02, "Second line under each setting: DQN's return vs the best heuristic "
             "(seed 1 · seed 2); \"tie\" = within ±2 SE.", fontsize=7, color=INK2)
    ax.tick_params(axis="x", pad=14)
    ax.set_ylabel("deaths per 72-hour shift", fontsize=8, color=INK2)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_ylim(0, max(v for row in bars for _, v, _, _ in row) * 1.18)
    handles, labels = ax.get_legend_handles_labels()
    order = [labels.index(l) for l in ["best heuristic (named under its bar)", "DQN seed 1", "DQN seed 2", "Q-learning v2"]]
    ax.legend([handles[i] for i in order], [labels[i] for i in order], frameon=False, fontsize=7.5,
              ncol=4, loc="lower left", bbox_to_anchor=(0, 1.0))
    ax.set_title("Deaths under heavy load, risk-weighted reward (500 test shifts)", fontsize=10, color=INK, pad=20)
    style(ax)
    fig.tight_layout()
    fig.savefig(OUT / "fig2_heavy_load_deaths.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    summary = {}
    for r in csv.DictReader(open(SRC / "run_summary.csv", encoding="utf-8")):
        if r["seed"] == "1" and "vs_best_diff" in r and r["vs_best_diff"]:
            summary[(r["agent"], r["config"], r["objective"])] = r
    vs = list(csv.DictReader(open(SRC / "vs_baselines.csv", encoding="utf-8")))
    figure1(summary)
    figure2(summary, vs)
    print("Saved", OUT / "fig1_vs_best_heuristic.png", "and", OUT / "fig2_heavy_load_deaths.png")


if __name__ == "__main__":
    main()

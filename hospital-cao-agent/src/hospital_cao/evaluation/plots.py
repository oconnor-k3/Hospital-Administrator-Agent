# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.# 
# ---------------------------------------------------------------------------

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def plot_episode(history, config, path, title=""):
    """Queue by ESI level, resource utilisation, and cumulative outcomes over one episode."""
    t = [h["t"] * config.tick_hours for h in history]
    fig, ax = plt.subplots(4 if history[0]["infectious"] else 3, 1, figsize=(10, 10), sharex=True)
    colors = ["#7a1f1f", "#cc4444", "#e0b050", "#9bbf8f", "#6fa8a0"]
    ax[0].stackplot(t, *[[h[f"queue_esi{i}"] for h in history] for i in range(1, 6)],
                    labels=[f"ESI {i}" for i in range(1, 6)], colors=colors)
    ax[0].set_ylabel("patients waiting")
    ax[0].legend(loc="upper right", ncol=5, fontsize=8)

    ax[1].plot(t, [h["doctors_busy_frac"] for h in history], label="physician slots")
    ax[1].plot(t, [h["nurses_busy_frac"] for h in history], label="nurse slots")
    ax[1].plot(t, [h["beds_busy_frac"] for h in history], label="beds")
    ax[1].set_ylabel("utilisation")
    ax[1].set_ylim(0, 1.05)
    ax[1].legend(loc="lower right", fontsize=8)

    ax[2].plot(t, np.cumsum([h["deaths"] for h in history]), color="#cc4444", label="deaths")
    ax[2].plot(t, np.cumsum([h["escalated"] for h in history]), color="#e0b050", label="escalations")
    ax[2].plot(t, np.cumsum([h["failed"] for h in history]), color="#8844aa", label="treatment failures")
    ax[2].plot(t, np.cumsum([h["discharged"] for h in history]), color="#4477aa", label="successful discharges")
    ax[2].set_ylabel("cumulative")
    ax[2].legend(loc="upper left", fontsize=8)

    if history[0]["infectious"]:
        ax[3].plot(t, [h["infectious"] for h in history], color="#aa4488")
        ax[3].set_ylabel("infectious (SIR)")
    ax[-1].set_xlabel("hours")
    if title:
        fig.suptitle(title)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    plt.close(fig)


def plot_comparison(results, metrics, path, title=""):
    """results: {policy: {metric: (mean, std)}}. One bar panel per metric."""
    names = list(results)
    fig, axes = plt.subplots(1, len(metrics), figsize=(4.2 * len(metrics), 4))
    axes = np.atleast_1d(axes)
    for ax, m in zip(axes, metrics):
        means = [results[n][m][0] for n in names]
        stds = [results[n][m][1] for n in names]
        ax.bar(names, means, yerr=stds, capsize=3, color="#4477aa")
        ax.set_title(m)
        ax.tick_params(axis="x", rotation=30)
    if title:
        fig.suptitle(title)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    plt.close(fig)

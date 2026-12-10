# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------


"""Pluggable reward functions for hospital resource allocation."""

# Value of successful treatment by ESI level 1 through 5.
LEVEL_WEIGHT = (10.0, 6.0, 3.0, 1.5, 1.0)


def risk_weighted(env, ev):
    """Prioritise sickest patients and heavily penalise deaths."""
    r = sum(LEVEL_WEIGHT[p.level] for p in ev["discharged"])
    r -= 50.0 * len(ev["deaths"])
    r -= 2.0 * len(ev["failed"])
    r -= 0.1 * env.cfg.tick_hours * sum(
        LEVEL_WEIGHT[p.level] for p in env.queue
    )
    return r


def mortality_focused(env, ev):
    """Prioritise survival while retaining incentives for successful treatment."""
    r = sum(LEVEL_WEIGHT[p.level] for p in ev["discharged"])
    r -= 100.0 * len(ev["deaths"])
    r -= 2.0 * len(ev["failed"])
    r -= 0.1 * env.cfg.tick_hours * sum(
        LEVEL_WEIGHT[p.level] for p in env.queue
    )
    return r


def throughput(env, ev):
    """Maximise successfully treated patients."""
    return float(len(ev["discharged"]))


def fairness(env, ev):
    """Penalise long waits so nobody is left waiting indefinitely."""
    h = env.cfg.tick_hours
    r = 0.5 * len(ev["discharged"])
    r -= 0.002 * h * sum((p.wait * h) ** 2 for p in env.queue)
    r -= 5.0 * len(ev["deaths"])
    return r


REWARDS = {
    "risk_weighted": risk_weighted,
    "mortality_focused": mortality_focused,
    "throughput": throughput,
    "fairness": fairness,
}


def get_reward_fn(name):
    if name not in REWARDS:
        raise ValueError(
            f"Unknown objective '{name}'. Options: {list(REWARDS)}"
        )
    return REWARDS[name]

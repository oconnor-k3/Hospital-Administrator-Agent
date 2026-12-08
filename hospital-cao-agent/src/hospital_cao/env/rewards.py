"""Pluggable reward functions. Each takes (env, events); events holds the patients who
were started / discharged (successfully treated) / failed / died / escalated during the
tick that just elapsed. Swap objectives with HospitalConfig.objective."""

# Value of a successful treatment, and waiting-cost weight, by ESI level 1..5.
LEVEL_WEIGHT = (10.0, 6.0, 3.0, 1.5, 1.0)


def risk_weighted(env, ev):
    """Prioritise the sickest: value successes by acuity, heavily penalise deaths,
    penalise failed treatments, and charge a waiting cost that scales with acuity."""
    r = sum(LEVEL_WEIGHT[p.level] for p in ev["discharged"])
    r -= 50.0 * len(ev["deaths"])
    r -= 2.0 * len(ev["failed"])
    r -= 0.1 * env.cfg.tick_hours * sum(LEVEL_WEIGHT[p.level] for p in env.queue)
    return r


def throughput(env, ev):
    """Maximise successfully treated patients, ignoring who they are."""
    return float(len(ev["discharged"]))


def fairness(env, ev):
    """Penalise long waits superlinearly so nobody is left waiting indefinitely."""
    h = env.cfg.tick_hours
    r = 0.5 * len(ev["discharged"])
    r -= 0.002 * h * sum((p.wait * h) ** 2 for p in env.queue)
    r -= 5.0 * len(ev["deaths"])
    return r


REWARDS = {"risk_weighted": risk_weighted, "throughput": throughput, "fairness": fairness}


def get_reward_fn(name):
    if name not in REWARDS:
        raise ValueError(f"Unknown objective '{name}'. Options: {list(REWARDS)}")
    return REWARDS[name]

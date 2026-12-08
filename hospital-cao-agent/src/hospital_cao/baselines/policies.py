"""Hand-written heuristics the RL agent has to beat. They use patient attributes, not slot
position, so results do not depend on HospitalConfig.queue_order. Each returns an action
index; K (= env.K) means "end turn"."""


# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.# 
# ---------------------------------------------------------------------------

import numpy as np


class _Base:
    def __init__(self, seed=0):
        self.rng = np.random.default_rng(seed)

    def candidates(self, env):
        mask = env.action_mask()
        return [k for k in range(env.K) if mask[k]]

    def act(self, env):
        raise NotImplementedError


class RandomPolicy(_Base):
    """Uniformly random among valid starts and 'end turn'."""
    def act(self, env):
        return int(self.rng.choice(self.candidates(env) + [env.K]))


class FIFOPolicy(_Base):
    """First come, first served among patients who can start now."""
    def act(self, env):
        c = self.candidates(env)
        if not c:
            return env.K
        q = env.visible_queue()
        return min(c, key=lambda k: (q[k].queued_t, q[k].pid))


class AcuityFirstPolicy(_Base):
    """Sickest ESI level first, ties by longer wait. Greedy: if the sickest cannot start for
    lack of staff or beds, it starts the sickest patient who can, so critical patients can
    be starved by a stream of smaller ones."""
    def act(self, env):
        c = self.candidates(env)
        if not c:
            return env.K
        q = env.visible_queue()
        return min(c, key=lambda k: (q[k].level, -q[k].wait))


class AcuityStrictPolicy(_Base):
    """Standard ESI protocol with resource reservation: if the highest-priority visible
    patient cannot start yet, hold resources and wait rather than start someone lower."""
    def act(self, env):
        q = env.visible_queue()
        if not q:
            return env.K
        top = min(range(len(q)), key=lambda k: (q[k].level, -q[k].wait))
        return top if env.action_mask()[top] else env.K


class ShortestFirstPolicy(_Base):
    """Throughput-greedy benchmark: shortest expected treatment first (least sick first).
    Not clinically acceptable; it shows what pure throughput optimisation does."""
    def act(self, env):
        c = self.candidates(env)
        if not c:
            return env.K
        q = env.visible_queue()
        mean = env.cfg.mean_treatment_minutes
        return min(c, key=lambda k: (mean[q[k].level], -q[k].wait))

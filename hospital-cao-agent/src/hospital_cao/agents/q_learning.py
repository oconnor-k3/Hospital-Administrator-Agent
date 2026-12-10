# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------

"""Tabular Q-learning for the Hospital CAO emergency-department MDP."""
from __future__ import annotations

import json
import random
from pathlib import Path
from typing import Iterable


class QLearningAgent:
    """Q-learning with epsilon-greedy exploration and environment action masking.

    State: env.tabular_state(max_count=...).
    Actions: patient slots 0..K-1; action K advances the 15-minute tick.
    """

    def __init__(
        self,
        n_actions: int,
        *,
        alpha: float = 0.15,
        gamma: float = 0.95,
        epsilon: float = 1.0,
        epsilon_min: float = 0.05,
        epsilon_decay: float = 0.995,
        max_count: int = 2,
        seed: int | None = None,
    ):
        if n_actions < 2:
            raise ValueError("n_actions must include patient slots and end-turn")
        if not 0 < alpha <= 1:
            raise ValueError("alpha must be in (0, 1]")
        if not 0 <= gamma <= 1:
            raise ValueError("gamma must be in [0, 1]")
        if not 0 <= epsilon <= 1 or not 0 <= epsilon_min <= 1:
            raise ValueError("epsilon values must be in [0, 1]")
        if not 0 < epsilon_decay <= 1:
            raise ValueError("epsilon_decay must be in (0, 1]")
        if max_count < 1:
            raise ValueError("max_count must be positive")

        self.n_actions = int(n_actions)
        self.alpha = float(alpha)
        self.gamma = float(gamma)
        self.epsilon = float(epsilon)
        self.epsilon_min = float(epsilon_min)
        self.epsilon_decay = float(epsilon_decay)
        self.max_count = int(max_count)
        self.rng = random.Random(seed)
        self.q_table: dict[tuple[int, ...], list[float]] = {}

    def state(self, env) -> tuple[int, ...]:
        """Compact resource and ESI queue-count state."""
        return tuple(int(v) for v in env.tabular_state(max_count=self.max_count))

    def _values(self, state: tuple[int, ...]) -> list[float]:
        if state not in self.q_table:
            self.q_table[state] = [0.0] * self.n_actions
        return self.q_table[state]

    @staticmethod
    def _valid(mask: Iterable[bool]) -> list[int]:
        return [i for i, allowed in enumerate(mask) if bool(allowed)]

    def act(self, env, *, explore: bool = True) -> int:
        state = self.state(env)
        valid = self._valid(env.action_mask())
        if not valid:
            raise RuntimeError("No valid actions: environment action_mask() is empty")

        if explore and self.rng.random() < self.epsilon:
            return self.rng.choice(valid)

        values = self._values(state)
        highest = max(values[a] for a in valid)
        tied = [a for a in valid if values[a] == highest]
        # If the learned values are tied, do not waste a decision by ending the
        # turn while a feasible patient can be started.
        queue_size = getattr(env, "K", self.n_actions - 1)
        patient_ties = [a for a in tied if a < queue_size]
        if patient_ties:
            # Acuity-strict prior for exact Q-value ties. Learned values override
            # this prior whenever they distinguish the available actions.
            queue = env.visible_queue() if hasattr(env, "visible_queue") else []
            mask = env.action_mask() if hasattr(env, "action_mask") else []
            if len(queue) > 0 and len(mask) > 0 and bool(mask[0]) and 0 in tied:
                return 0
            end_turn = queue_size
            if len(mask) > end_turn and bool(mask[end_turn]) and end_turn in tied:
                return end_turn
            return min(patient_ties)
        return self.rng.choice(tied)

    def update(self, state, action, reward, next_state, next_mask, terminated) -> float:
        """One-step Bellman update; invalid next actions are excluded from max Q."""
        if not 0 <= int(action) < self.n_actions:
            raise ValueError("action is outside the action space")

        old_q = self._values(tuple(state))[int(action)]
        if terminated:
            best_next = 0.0
        else:
            valid_next = self._valid(next_mask)
            best_next = max(
                (self._values(tuple(next_state))[a] for a in valid_next),
                default=0.0,
            )

        target = float(reward) + self.gamma * best_next
        new_q = old_q + self.alpha * (target - old_q)
        self.q_table[tuple(state)][int(action)] = new_q
        return new_q

    def end_episode(self) -> None:
        self.epsilon = max(self.epsilon_min, self.epsilon * self.epsilon_decay)

    def save(self, path: str | Path) -> None:
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "n_actions": self.n_actions,
            "alpha": self.alpha,
            "gamma": self.gamma,
            "epsilon": self.epsilon,
            "epsilon_min": self.epsilon_min,
            "epsilon_decay": self.epsilon_decay,
            "max_count": self.max_count,
            "q_table": [
                {"state": list(s), "values": values}
                for s, values in self.q_table.items()
            ],
        }
        path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    @classmethod
    def load(cls, path: str | Path, *, seed: int | None = None) -> "QLearningAgent":
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        agent = cls(
            data["n_actions"], alpha=data["alpha"], gamma=data["gamma"],
            epsilon=data["epsilon"], epsilon_min=data["epsilon_min"],
            epsilon_decay=data["epsilon_decay"], max_count=data["max_count"],
            seed=seed,
        )
        agent.q_table = {
            tuple(int(x) for x in row["state"]): [float(x) for x in row["values"]]
            for row in data["q_table"]
        }
        return agent

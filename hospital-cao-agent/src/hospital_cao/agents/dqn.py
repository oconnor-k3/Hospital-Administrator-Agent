# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------

"""Double DQN with prioritized replay, target network, and action masking."""
from __future__ import annotations

import random
from collections import deque
from pathlib import Path

import numpy as np
import torch
from torch import nn


class QNetwork(nn.Module):
    def __init__(self, obs_dim: int, n_actions: int, hidden_dim: int = 128):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Linear(obs_dim, hidden_dim), nn.ReLU(),
            nn.Linear(hidden_dim, hidden_dim), nn.ReLU(),
            nn.Linear(hidden_dim, n_actions),
        )

    def forward(self, x):
        return self.layers(x)


class ReplayBuffer:
    """Proportional prioritized replay with normalized importance weights."""
    def __init__(self, capacity: int, seed: int | None = None,
                 alpha: float = 0.6, beta_start: float = 0.4,
                 beta_steps: int = 100_000, priority_epsilon: float = 1e-5):
        self.capacity = int(capacity)
        self.memory = deque(maxlen=self.capacity)
        self.priorities: list[float] = []
        self.rng = np.random.default_rng(seed)
        self.alpha = float(alpha)
        self.beta_start = float(beta_start)
        self.beta_steps = max(1, int(beta_steps))
        self.priority_epsilon = float(priority_epsilon)
        self.sample_steps = 0

    def add(self, state, action, reward, next_state, next_mask, terminated, discount):
        transition = (np.asarray(state, dtype=np.float32).copy(), int(action),
                      float(reward), np.asarray(next_state, dtype=np.float32).copy(),
                      np.asarray(next_mask, dtype=np.bool_).copy(), bool(terminated), float(discount))
        max_priority = max(self.priorities, default=1.0)
        if len(self.memory) == self.capacity:
            self.priorities.pop(0)
        self.memory.append(transition)
        self.priorities.append(max_priority)

    def sample(self, batch_size: int):
        priorities = np.asarray(self.priorities, dtype=np.float64)
        scaled = np.power(priorities, self.alpha)
        probs = scaled / scaled.sum()
        indices = self.rng.choice(len(self.memory), size=batch_size, replace=False, p=probs)
        rows = [self.memory[int(i)] for i in indices]
        self.sample_steps += 1
        beta = min(1.0, self.beta_start + (1.0 - self.beta_start) * self.sample_steps / self.beta_steps)
        weights = np.power(len(self.memory) * probs[indices], -beta)
        weights /= weights.max()
        states, actions, rewards, next_states, masks, dones, discounts = zip(*rows)
        return (np.stack(states), np.asarray(actions), np.asarray(rewards, dtype=np.float32),
                np.stack(next_states), np.stack(masks), np.asarray(dones, dtype=np.float32),
                indices.astype(np.int64), weights.astype(np.float32),
                np.asarray(discounts, dtype=np.float32))

    def update_priorities(self, indices, td_errors):
        for index, error in zip(indices, td_errors):
            self.priorities[int(index)] = float(abs(error)) + self.priority_epsilon

    def __len__(self):
        return len(self.memory)


class DQNAgent:
    """Double DQN, epsilon-greedy behavior, prioritized replay, masked Bellman targets."""
    def __init__(self, obs_dim: int, n_actions: int, *, hidden_dim: int = 128,
                 learning_rate: float = 3e-4, gamma: float = 0.99,
                 epsilon: float = 1.0, epsilon_min: float = 0.05,
                 epsilon_decay: float = 0.999, replay_capacity: int = 50_000,
                 batch_size: int = 64, target_update: int = 500,
                 learning_starts: int = 1_000, seed: int | None = None,
                 device: str | None = None, per_alpha: float = 0.6,
                 per_beta_start: float = 0.4, per_beta_steps: int = 100_000):
        if obs_dim < 1 or n_actions < 2:
            raise ValueError("obs_dim must be positive and n_actions must be at least 2")
        if not 0 <= gamma <= 1 or not 0 <= epsilon <= 1 or not 0 <= epsilon_min <= 1:
            raise ValueError("gamma and epsilon values must be in [0, 1]")
        if not 0 < epsilon_decay <= 1 or batch_size < 1 or target_update < 1:
            raise ValueError("invalid decay, batch_size, or target_update")
        self.obs_dim, self.n_actions = int(obs_dim), int(n_actions)
        self.gamma, self.epsilon = float(gamma), float(epsilon)
        self.epsilon_min, self.epsilon_decay = float(epsilon_min), float(epsilon_decay)
        self.batch_size, self.target_update = int(batch_size), int(target_update)
        self.learning_starts = int(learning_starts)
        self.device = torch.device(device or ("cuda" if torch.cuda.is_available() else "cpu"))
        self.rng = random.Random(seed)
        if seed is not None:
            torch.manual_seed(seed)
            np.random.seed(seed)
        self.online = QNetwork(obs_dim, n_actions, hidden_dim).to(self.device)
        self.target = QNetwork(obs_dim, n_actions, hidden_dim).to(self.device)
        self.target.load_state_dict(self.online.state_dict())
        self.target.eval()
        self.optimizer = torch.optim.Adam(self.online.parameters(), lr=learning_rate)
        self.replay = ReplayBuffer(replay_capacity, seed, alpha=per_alpha,
                                   beta_start=per_beta_start, beta_steps=per_beta_steps)
        self.steps = 0

    @staticmethod
    def _valid(mask):
        return [i for i, valid in enumerate(mask) if bool(valid)]

    def act(self, observation, action_mask, *, explore: bool = True) -> int:
        valid = self._valid(action_mask)
        if not valid:
            raise RuntimeError("No valid actions in action mask")
        if explore and self.rng.random() < self.epsilon:
            return self.rng.choice(valid)
        x = torch.as_tensor(np.asarray(observation, dtype=np.float32), device=self.device).unsqueeze(0)
        with torch.no_grad():
            values = self.online(x).squeeze(0).cpu().numpy()
        return max(valid, key=lambda a: float(values[a]))

    def remember(self, state, action, reward, next_state, next_mask, terminated, discount: float = 1.0):
        self.replay.add(state, action, reward, next_state, next_mask, terminated, discount)

    def learn(self):
        if len(self.replay) < max(self.batch_size, self.learning_starts):
            return None
        (states, actions, rewards, next_states, next_masks, dones,
         indices, importance_weights, discounts) = self.replay.sample(self.batch_size)
        states_t = torch.as_tensor(states, device=self.device)
        actions_t = torch.as_tensor(actions, dtype=torch.long, device=self.device)
        rewards_t = torch.as_tensor(rewards, device=self.device)
        next_states_t = torch.as_tensor(next_states, device=self.device)
        masks_t = torch.as_tensor(next_masks, dtype=torch.bool, device=self.device)
        dones_t = torch.as_tensor(dones, device=self.device)
        discounts_t = torch.as_tensor(discounts, device=self.device)
        weights_t = torch.as_tensor(importance_weights, device=self.device)

        current_q = self.online(states_t).gather(1, actions_t.unsqueeze(1)).squeeze(1)
        with torch.no_grad():
            # Double DQN: online network selects; target network evaluates.
            next_actions = self.online(next_states_t).masked_fill(~masks_t, -1e9).argmax(dim=1)
            next_q = self.target(next_states_t).gather(1, next_actions.unsqueeze(1)).squeeze(1)
            targets = rewards_t + discounts_t * (1.0 - dones_t) * next_q
        td_errors = targets - current_q
        per_item_loss = nn.functional.smooth_l1_loss(current_q, targets, reduction="none")
        loss = (weights_t * per_item_loss).mean()
        self.optimizer.zero_grad(set_to_none=True)
        loss.backward()
        nn.utils.clip_grad_norm_(self.online.parameters(), 10.0)
        self.optimizer.step()
        self.replay.update_priorities(indices, td_errors.detach().abs().cpu().numpy())
        self.steps += 1
        if self.steps % self.target_update == 0:
            self.target.load_state_dict(self.online.state_dict())
        return float(loss.item())

    def end_episode(self):
        self.epsilon = max(self.epsilon_min, self.epsilon * self.epsilon_decay)

    def save(self, path: str | Path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        torch.save({"obs_dim": self.obs_dim, "n_actions": self.n_actions,
                    "online": self.online.state_dict(), "target": self.target.state_dict(),
                    "epsilon": self.epsilon, "steps": self.steps}, path)

    def load_weights(self, path: str | Path):
        payload = torch.load(path, map_location=self.device, weights_only=True)
        if payload["obs_dim"] != self.obs_dim or payload["n_actions"] != self.n_actions:
            raise ValueError("checkpoint observation/action dimensions do not match environment")
        self.online.load_state_dict(payload["online"])
        self.target.load_state_dict(payload.get("target", payload["online"]))
        self.epsilon = float(payload.get("epsilon", self.epsilon))
        self.steps = int(payload.get("steps", 0))

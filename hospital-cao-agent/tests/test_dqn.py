# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------

import numpy as np
import pytest

torch = pytest.importorskip("torch")
from hospital_cao.agents.dqn import DQNAgent


def test_dqn_never_selects_masked_actions():
    agent = DQNAgent(4, 3, epsilon=1.0, seed=4, learning_starts=1, batch_size=1)
    obs = np.zeros(4, dtype=np.float32)
    mask = [False, True, True]
    assert all(agent.act(obs, mask, explore=True) in (1, 2) for _ in range(100))


def test_dqn_replay_and_learning_step_runs():
    agent = DQNAgent(4, 3, seed=3, learning_starts=1, batch_size=1, target_update=1)
    s = np.zeros(4, dtype=np.float32)
    ns = np.ones(4, dtype=np.float32)
    agent.remember(s, 1, 1.0, ns, [False, True, True], False)
    loss = agent.learn()
    assert loss is not None and np.isfinite(loss)


def test_dqn_greedy_action_respects_mask():
    agent = DQNAgent(4, 3, epsilon=0.0, seed=2)
    obs = np.zeros(4, dtype=np.float32)
    assert agent.act(obs, [False, True, False], explore=False) == 1


def test_replay_preserves_transition_discount():
    from hospital_cao.agents.dqn import ReplayBuffer
    replay = ReplayBuffer(10, seed=1)
    replay.add([0], 0, 0.0, [1], [True], False, 1.0)
    replay.add([1], 0, 1.0, [2], [True], False, 0.99)
    batch = replay.sample(2)
    assert sorted(batch[-1].tolist()) == pytest.approx([0.99, 1.0])


def test_prioritized_replay_updates_transition_priorities():
    from hospital_cao.agents.dqn import ReplayBuffer
    replay = ReplayBuffer(10, seed=7)
    for i in range(4):
        replay.add([i], 0, float(i), [i + 1], [True], False, 0.99)
    batch = replay.sample(3)
    indices = batch[6]
    before = [replay.priorities[int(i)] for i in indices]
    replay.update_priorities(indices, [10.0, 5.0, 1.0])
    after = [replay.priorities[int(i)] for i in indices]
    assert after != before
    assert all(p > 0 for p in after)
    assert batch[7].shape == (3,)

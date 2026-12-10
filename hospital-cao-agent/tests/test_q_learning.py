# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------

from hospital_cao.agents import QLearningAgent


class FakeEnv:
    def __init__(self):
        self.mask = [False, True, True]
    def tabular_state(self, max_count=2):
        return (2, 2, 1, 0, 1, 0, 0, 0)
    def action_mask(self):
        return self.mask


def test_agent_never_selects_masked_actions():
    env = FakeEnv()
    agent = QLearningAgent(3, epsilon=1.0, seed=7)
    assert all(agent.act(env) in (1, 2) for _ in range(100))


def test_greedy_action_chooses_highest_valid_q_value():
    env = FakeEnv()
    agent = QLearningAgent(3, epsilon=0.0, seed=1)
    state = agent.state(env)
    agent.q_table[state] = [100.0, 4.0, 8.0]
    assert agent.act(env, explore=False) == 2


def test_q_update_uses_only_valid_next_actions():
    agent = QLearningAgent(3, alpha=1.0, gamma=0.5, epsilon=0.0, seed=1)
    s, ns = (1,), (2,)
    agent.q_table[ns] = [100.0, 4.0, 8.0]
    agent.update(s, 1, 2.0, ns, [False, True, True], False)
    assert agent.q_table[s][1] == 6.0


def test_terminal_update_has_no_future_value():
    agent = QLearningAgent(2, alpha=1.0, gamma=0.9, epsilon=0.0)
    agent.update((1,), 0, 3.0, (2,), [True, True], True)
    assert agent.q_table[(1,)][0] == 3.0


def test_epsilon_decays_to_floor():
    agent = QLearningAgent(2, epsilon=1.0, epsilon_min=0.2, epsilon_decay=0.5)
    for _ in range(20):
        agent.end_episode()
    assert agent.epsilon == 0.2


def test_save_load_round_trip(tmp_path):
    agent = QLearningAgent(3, seed=2)
    agent.q_table[(1, 2, 3)] = [0.1, 0.2, 0.3]
    path = tmp_path / "q.json"
    agent.save(path)
    restored = QLearningAgent.load(path, seed=2)
    assert restored.q_table == agent.q_table

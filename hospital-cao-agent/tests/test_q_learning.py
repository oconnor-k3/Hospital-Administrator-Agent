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


# --------------------------------------------------------------- Q-learning v2
from types import SimpleNamespace

from hospital_cao.agents.q_learning import compact_state_v2


def _fake_v2_env(free, levels_and_waits, tick_minutes=15):
    queue = [SimpleNamespace(level=lvl, wait=w) for lvl, w in levels_and_waits]
    return SimpleNamespace(free=list(free), queue=queue, cfg=SimpleNamespace(tick_minutes=tick_minutes))


def test_v2_state_buckets_resources_counts_and_wait():
    # 7 ESI-4/5 patients -> bucket "6-10" (4); one ESI-1 waiting 3 ticks = 45 min -> "30-60" (code 3)
    env = _fake_v2_env((0, 5, 2), [(0, 3)] + [(3, 0)] * 4 + [(4, 1)] * 3)
    assert compact_state_v2(env) == (0, 3, 2, 1, 0, 0, 4, 3)


def test_v2_count_bucket_edges():
    def esi3_bucket(n):
        return compact_state_v2(_fake_v2_env((1, 1, 1), [(2, 0)] * n))[5]
    assert [esi3_bucket(n) for n in (0, 1, 2, 3, 5, 6, 10, 11, 250)] == [0, 1, 2, 3, 3, 4, 4, 5, 5]


def test_v2_wait_bucket_edges_and_only_esi_1_2_count():
    def wait_bucket(waits_ticks, level=1):
        return compact_state_v2(_fake_v2_env((1, 1, 1), [(level, w) for w in waits_ticks]))[-1]
    assert wait_bucket([]) == 0              # nobody waiting
    assert wait_bucket([0]) == 1             # < 15 min
    assert wait_bucket([1]) == 2             # 15-30 min
    assert wait_bucket([2, 3]) == 3          # 30-60 min (longest = 45)
    assert wait_bucket([4]) == 4             # 60+ min
    assert wait_bucket([40], level=2) == 0   # an ESI-3 patient does not count


def test_v1_is_default_and_unchanged():
    agent = QLearningAgent(3)
    assert agent.state_version == "v1" and agent.per_tick_discount is False
    assert agent.state(FakeEnv()) == (2, 2, 1, 0, 1, 0, 0, 0)


def test_v2_agent_uses_v2_state():
    agent = QLearningAgent(3, state_version="v2")
    env = _fake_v2_env((9, 9, 9), [(1, 5)])
    assert agent.state(env) == (3, 3, 3, 0, 1, 0, 0, 4)


def test_per_transition_discount_overrides_gamma():
    agent = QLearningAgent(3, alpha=1.0, gamma=0.5, epsilon=0.0)
    ns = (2,)
    agent.q_table[ns] = [10.0, 10.0, 10.0]
    agent.update((1,), 0, 1.0, ns, [True, True, True], False, discount=1.0)   # same tick
    assert agent.q_table[(1,)][0] == 11.0
    agent.update((3,), 0, 1.0, ns, [True, True, True], False)                  # default: gamma
    assert agent.q_table[(3,)][0] == 6.0


def test_v2_save_load_round_trip(tmp_path):
    agent = QLearningAgent(3, state_version="v2", per_tick_discount=True, gamma=0.99)
    agent.q_table[(1, 2, 3, 0, 1, 0, 0, 2)] = [0.1, 0.2, 0.3]
    path = tmp_path / "q2.json"
    agent.save(path)
    restored = QLearningAgent.load(path)
    assert restored.state_version == "v2" and restored.per_tick_discount is True
    assert restored.q_table == agent.q_table


def test_old_saved_tables_load_as_v1(tmp_path):
    import json
    path = tmp_path / "old.json"
    path.write_text(json.dumps({"n_actions": 3, "alpha": 0.1, "gamma": 0.95, "epsilon": 0.05,
                                "epsilon_min": 0.05, "epsilon_decay": 0.99, "max_count": 2,
                                "q_table": []}))
    restored = QLearningAgent.load(path)
    assert restored.state_version == "v1" and restored.per_tick_discount is False


def test_invalid_state_version_rejected():
    import pytest
    with pytest.raises(ValueError):
        QLearningAgent(3, state_version="v3")

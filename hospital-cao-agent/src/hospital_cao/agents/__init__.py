# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------

"""Learning agents for Hospital CAO."""
from .q_learning import QLearningAgent

try:
    from .dqn import DQNAgent
except ImportError:  # PyTorch is an optional dependency for DQN.
    DQNAgent = None

__all__ = ["QLearningAgent", "DQNAgent"]

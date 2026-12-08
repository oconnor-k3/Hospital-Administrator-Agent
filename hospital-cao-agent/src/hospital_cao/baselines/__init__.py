from .policies import (RandomPolicy, FIFOPolicy, AcuityFirstPolicy,
                       AcuityStrictPolicy, ShortestFirstPolicy)

ALL_BASELINES = {
    "random": RandomPolicy,
    "fifo": FIFOPolicy,
    "acuity_first": AcuityFirstPolicy,
    "acuity_strict": AcuityStrictPolicy,
    "shortest_first": ShortestFirstPolicy,
}

# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.# 
# ---------------------------------------------------------------------------

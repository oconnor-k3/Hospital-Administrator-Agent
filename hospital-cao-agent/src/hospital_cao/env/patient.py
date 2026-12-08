from dataclasses import dataclass
from typing import Optional, Tuple


@dataclass
class Patient:
    pid: int
    level: int                  # 0..4 = ESI 1..5 (0 = sickest)
    arrival_t: int
    queued_t: int               # tick the patient (re)joined the queue
    wait: int = 0               # ticks waited since (re)joining the queue
    remaining: int = 0          # ticks of treatment left
    start_t: Optional[int] = None
    held: Tuple[int, int, int] = (0, 0, 0)
    failures: int = 0           # failed treatments so far
    ili: bool = False           # arrived via the SIR outbreak layer


# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.# 
# ---------------------------------------------------------------------------

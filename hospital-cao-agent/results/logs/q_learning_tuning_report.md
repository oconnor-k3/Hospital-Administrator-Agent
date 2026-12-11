<!--
---------------------------------------------------------------------------
Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
---------------------------------------------------------------------------
-->

# Q-learning tuning experiments (December 2026)

## Goal
Tune tabular Q-learning against all five baseline policies using the same reward objective and the same held-out episode seeds. A model is selected using validation seeds; final evaluation uses separate seeds.

## Changes in this experimental branch
- Added tie-breaking that avoids ending a turn when feasible patient actions have equal Q-values.
- Tested a compact resource/ESI-count state against a patient-aware state.
- Added scripts for parameter tuning, checkpoint selection, and held-out comparison.
- Kept the risk-weighted, throughput, and fairness objectives separate.

## Key results

### Overloaded ED, risk-weighted objective
A 700-episode run selected episode 420 using 5 validation seeds. On its 20 test seeds:
- Q-learning: -610.01
- FIFO: -914.40
- Shortest First: -791.44

This looked promising, but a separate 50-seed evaluation of that saved policy gave:
- Q-learning: -1467.82
- FIFO: -984.38
- Shortest First: -740.08

Conclusion: the 20-seed result did not generalize and must not be presented as a robust win.

### Tiny ED, risk-weighted objective
A compact-state run with 10,000 training episodes, 50 validation episodes per checkpoint, and 50 separate test episodes produced:
- Q-learning: 4.72
- Acuity First: 8.93
- Acuity Strict: 4.79
- FIFO: -34.01
- Random: -50.00
- Shortest First: -56.21

A separate 100-seed evaluation of the selected checkpoint produced:
- Q-learning: 12.01
- Acuity First: 9.55
- Acuity Strict: 23.81
- FIFO: -3.93
- Random: -13.34
- Shortest First: -35.52

The policy beat some baselines but not the strongest baseline (Acuity Strict) consistently. The result is seed-sensitive.

### Other objectives
- Throughput objective: Q-learning averaged 203.07 treated patients versus 279.63 for Shortest First on 30 test seeds.
- Fairness objective: Q-learning averaged -909.35 versus 1.29 for Shortest First on 30 test seeds.

## Honest conclusion
These experiments do not establish that tabular Q-learning reliably beats the strongest baseline policy. The overloaded configuration is especially difficult for a tabular agent because its state space is large and the demand exceeds capacity. The tiny configuration is more learnable, but performance is still seed-sensitive. Do not claim a general win. Report the configuration, objective, seeds, and baseline comparison alongside any result.

## Reproduction
Run the test suite:
```bash
python -m pytest -q
```

Run the overloaded tuning experiment:
```bash
python scripts/tune_q_learning_final.py --episodes 700 --seed 14300 --alpha 0.10 --gamma 0.99 --decay 0.985 --val-n 5 --test-n 20 --interval 140 --objective risk_weighted
```

Run the tiny benchmark:
```bash
python scripts/tune_q_learning_tiny.py --episodes 10000 --seed 22300 --alpha 0.10 --gamma 0.95 --decay 0.9995 --val-n 50 --test-n 50 --interval 2000 --objective risk_weighted
```

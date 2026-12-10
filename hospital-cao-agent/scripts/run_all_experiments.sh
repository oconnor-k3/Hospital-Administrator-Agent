#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------
# Train Q-learning and DQN on every config x objective, each evaluated against
# all five baselines on the SAME held-out test seeds (50000..50099).
#
# Usage (from the repo root, venv active):
#   bash scripts/run_all_experiments.sh            # full run
#   QL_EPISODES=50 DQN_EPISODES=50 bash scripts/run_all_experiments.sh   # quick timing test
#   JOBS=3 bash scripts/run_all_experiments.sh     # run 3 trainings in parallel
set -euo pipefail
cd "$(dirname "$0")/.."

CONFIGS="tiny small_hospital_dqn overloaded_dqn large_ed_dqn large_ed_surge_dqn"
OBJECTIVES="risk_weighted throughput fairness"
QL_EPISODES="${QL_EPISODES:-5000}"
DQN_EPISODES="${DQN_EPISODES:-2000}"
EVAL_EPISODES="${EVAL_EPISODES:-100}"
TEST_START=50000          # shared held-out test seeds for Q-learning, DQN and baselines
DQN_TRAIN_SEED=200000     # DQN training seeds 200000+ never overlap validation (1123+) or test
JOBS="${JOBS:-1}"
OUT=results/runs; mkdir -p "$OUT"/models "$OUT"/logs "$OUT"/stdout

# Epsilon reaches 0.05 after ~60% of training (both scripts decay once per episode).
decay() { python3 -c "print(round(0.05 ** (1 / (0.6 * $1)), 6))"; }
QL_DECAY=$(decay "$QL_EPISODES"); DQN_DECAY=$(decay "$DQN_EPISODES")
QL_SEED=$((TEST_START - QL_EPISODES))   # Q-learning tests on seed+episodes.. = TEST_START..

CMDS="$OUT/commands.txt"; : > "$CMDS"
for c in $CONFIGS; do for o in $OBJECTIVES; do
  n="${c}_${o}"
  echo "python scripts/train_q_learning.py --config configs/$c.yaml --objective $o --episodes $QL_EPISODES --eval-episodes $EVAL_EPISODES --seed $QL_SEED --epsilon-decay $QL_DECAY --model $OUT/models/q_$n.json --training-log $OUT/logs/q_${n}_training.csv --comparison-log $OUT/logs/q_${n}_comparison.csv > $OUT/stdout/q_$n.txt 2>&1" >> "$CMDS"
  echo "python scripts/train_dqn.py --config configs/$c.yaml --objective $o --episodes $DQN_EPISODES --eval-episodes $EVAL_EPISODES --seed $DQN_TRAIN_SEED --eval-seed-start $TEST_START --epsilon-decay $DQN_DECAY --model $OUT/models/dqn_$n.pt --training-log $OUT/logs/dqn_${n}_training.csv --comparison-log $OUT/logs/dqn_${n}_comparison.csv > $OUT/stdout/dqn_$n.txt 2>&1" >> "$CMDS"
done; done

export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1   # keeps parallel jobs from fighting over cores
echo "$(wc -l < "$CMDS") runs, $JOBS at a time. Progress: ls $OUT/stdout ; tail $OUT/stdout/<run>.txt"
date
tr '\n' '\0' < "$CMDS" | xargs -0 -P "$JOBS" -I{} bash -c '{} && echo "done: {}" | cut -c1-120 || echo "FAILED: {}" | cut -c1-120'
date

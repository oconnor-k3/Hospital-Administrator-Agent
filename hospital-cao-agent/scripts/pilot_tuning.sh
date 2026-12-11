#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------
# Pilot run (~1.5 h) to choose training lengths before the overnight run.
# Trains on three configs with long budgets and frequent validation, so the
# validation curves show where learning levels off. Uses the risk-weighted reward.
#
# Usage (repo root, venv active):  caffeinate -is bash scripts/pilot_tuning.sh
set -euo pipefail
cd "$(dirname "$0")/.."
OUT=results/pilot; mkdir -p "$OUT"
JOBS="${JOBS:-4}"
TEST_START=50000
decay() { python3 -c "print(round(0.05 ** (1 / (0.6 * $1)), 6))"; }

CMDS="$OUT/commands.txt"; : > "$CMDS"
TIMING="$OUT/timing.txt"; JOBDIR="$OUT/jobs"; mkdir -p "$JOBDIR"; rm -f "$JOBDIR"/*.sh 2>/dev/null || true
for spec in tiny:50000 overloaded_acuity:20000 large_ed_surge_acuity:20000; do
  c=${spec%%:*}; n=${spec##*:}
  echo "python scripts/train_q_learning.py --config configs/$c.yaml --objective risk_weighted --episodes $n --eval-episodes 100 --seed 300000 --eval-seed-start $TEST_START --validation-episodes 100 --eval-interval $((n/20)) --epsilon-decay $(decay $n) --model $OUT/q_$c.json --training-log $OUT/q_${c}_training.csv --comparison-log $OUT/q_${c}_comparison.csv > $OUT/q_$c.txt 2>&1" >> "$CMDS"
done
for c in overloaded_acuity large_ed_surge_acuity tiny; do
  n=2000
  echo "python scripts/train_dqn.py --config configs/$c.yaml --objective risk_weighted --episodes $n --eval-episodes 100 --seed 200000 --eval-seed-start $TEST_START --validation-episodes 100 --eval-interval 250 --epsilon-decay $(decay $n) --model $OUT/dqn_$c.pt --training-log $OUT/dqn_${c}_training.csv --comparison-log $OUT/dqn_${c}_comparison.csv > $OUT/dqn_$c.txt 2>&1" >> "$CMDS"
done

# One small script per run (macOS xargs cannot pass long command lines).
i=0
while IFS= read -r cmd; do
  i=$((i + 1)); f=$(printf "%s/job_%02d.sh" "$JOBDIR" "$i")
  name=$(echo "$cmd" | sed -E 's/.*--model [^ ]*\/([^ /]*) .*/\1/')
  printf '%s\n' "# ---------------------------------------------------------------------------" "# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke." "# ---------------------------------------------------------------------------" "s=\$(date +%s)" "$cmd && r=done || r=FAILED" \
    "echo \"\$r in \$(( (\$(date +%s) - s) / 60 )) min: $name\" | tee -a $TIMING" > "$f"
done < "$CMDS"

export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1   # keeps parallel jobs from fighting over cores
echo "$i runs, $JOBS at a time. Started $(date)" | tee -a "$TIMING"
ls "$JOBDIR"/job_*.sh | xargs -n 1 -P "$JOBS" bash
echo "Finished $(date)" | tee -a "$TIMING"

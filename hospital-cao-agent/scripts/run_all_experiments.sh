#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------
# Train Q-learning and DQN on every config x objective, each evaluated against
# all five baselines on the SAME held-out test seeds (50000..50099).
#
# Usage (from the repo root, venv active):
#   bash scripts/run_all_experiments.sh            # full run
#   QL_EPISODES=40 QL_TINY_EPISODES=40 DQN_EPISODES=40 VAL_EPISODES=5 bash scripts/run_all_experiments.sh   # quick timing test
#   JOBS=3 bash scripts/run_all_experiments.sh     # run 3 trainings in parallel
set -euo pipefail
cd "$(dirname "$0")/.."

# Everything below can be overridden from the environment to run a subset, e.g.
#   CONFIGS="overloaded_acuity" OBJECTIVES="risk_weighted" AGENTS="dqn" SEEDS="2" bash scripts/run_all_experiments.sh
# (scripts/run_second_seed.sh does exactly this for the headline runs).
CONFIGS="${CONFIGS:-tiny small_hospital_acuity overloaded_acuity large_ed_acuity large_ed_surge_acuity}"
OBJECTIVES="${OBJECTIVES:-risk_weighted throughput fairness}"
AGENTS="${AGENTS:-dqn q}"                 # dqn, q, or both
# Training lengths chosen from the pilot (results/pilot): DQN levels off by ~1000-1750
# episodes; Q-learning is still improving slowly at 20000 on the larger configs.
QL_EPISODES="${QL_EPISODES:-40000}"
QL_TINY_EPISODES="${QL_TINY_EPISODES:-50000}"
DQN_EPISODES="${DQN_EPISODES:-3000}"
N_SEEDS="${N_SEEDS:-1}"               # independent training seeds per (algorithm, config, reward)
SEEDS="${SEEDS:-$(seq 1 "$N_SEEDS")}"  # which seed numbers to run (seed k -> files ending _s<k>)
RUN_TAG="${RUN_TAG:-}"                 # keeps a separate commands file per invocation
DRY_RUN="${DRY_RUN:-0}"                # 1 = write and print the commands, run nothing
QL_PREFIX="${QL_PREFIX:-q}"            # file prefix for Q-learning runs (q = original, q2 = v2, ...)
QL_EXTRA_ARGS="${QL_EXTRA_ARGS:-}"     # extra train_q_learning.py arguments, e.g. "--state v2 --per-tick-discount --gamma 0.99"
VAL_EPISODES="${VAL_EPISODES:-100}"   # validation seeds per checkpoint (best checkpoint is kept)
CHECKPOINTS=20                         # validation checkpoints per run
EVAL_EPISODES="${EVAL_EPISODES:-100}"
TEST_START=50000          # shared held-out test seeds for Q-learning, DQN and baselines
DQN_TRAIN_SEED=200000     # DQN training seeds 200000+ never overlap validation (1123+) or test
QL_TRAIN_SEED=300000      # Q-learning training seeds 300000+
JOBS="${JOBS:-1}"
OUT="${OUT:-results/runs}"; mkdir -p "$OUT"/models "$OUT"/logs "$OUT"/stdout

# Epsilon reaches 0.05 after ~60% of training (both scripts decay once per episode).
decay() { python3 -c "print(round(0.05 ** (1 / (0.6 * $1)), 6))"; }
DQN_DECAY=$(decay "$DQN_EPISODES")

CMDS="$OUT/commands${RUN_TAG:+_$RUN_TAG}.txt"; : > "$CMDS"
TIMING="$OUT/timing.txt"; JOBDIR="$OUT/jobs"; mkdir -p "$JOBDIR"; rm -f "$JOBDIR"/*.sh 2>/dev/null || true
# DQN jobs first (longest), so parallel slots stay busy until the end.
case " $AGENTS " in *" dqn "*) ;; *) SKIP_DQN=1 ;; esac
case " $AGENTS " in *" q "*) ;; *) SKIP_Q=1 ;; esac
[ -z "${SKIP_DQN:-}" ] && for k in $SEEDS; do for c in $CONFIGS; do for o in $OBJECTIVES; do
  n="${c}_${o}_s$k"; sd=$((DQN_TRAIN_SEED + (k - 1) * 10000))
  echo "python scripts/train_dqn.py --config configs/$c.yaml --objective $o --episodes $DQN_EPISODES --eval-episodes $EVAL_EPISODES --seed $sd --eval-seed-start $TEST_START --validation-episodes $VAL_EPISODES --eval-interval $((DQN_EPISODES / CHECKPOINTS)) --epsilon-decay $DQN_DECAY --model $OUT/models/dqn_$n.pt --training-log $OUT/logs/dqn_${n}_training.csv --comparison-log $OUT/logs/dqn_${n}_comparison.csv > $OUT/stdout/dqn_$n.txt 2>&1" >> "$CMDS"
done; done; done
[ -z "${SKIP_Q:-}" ] && for k in $SEEDS; do for c in $CONFIGS; do for o in $OBJECTIVES; do
  n="${c}_${o}_s$k"; sd=$((QL_TRAIN_SEED + (k - 1) * 100000))
  qn=$QL_EPISODES; [ "$c" = tiny ] && qn=$QL_TINY_EPISODES
  echo "python scripts/train_q_learning.py --config configs/$c.yaml --objective $o --episodes $qn --eval-episodes $EVAL_EPISODES --seed $sd --eval-seed-start $TEST_START --validation-episodes $VAL_EPISODES --eval-interval $((qn / CHECKPOINTS)) --epsilon-decay $(decay $qn) ${QL_EXTRA_ARGS:+$QL_EXTRA_ARGS }--model $OUT/models/${QL_PREFIX}_$n.json --training-log $OUT/logs/${QL_PREFIX}_${n}_training.csv --comparison-log $OUT/logs/${QL_PREFIX}_${n}_comparison.csv > $OUT/stdout/${QL_PREFIX}_$n.txt 2>&1" >> "$CMDS"
done; done; done

if [ "$DRY_RUN" = 1 ]; then
  echo "DRY RUN: $(wc -l < "$CMDS") commands written to $CMDS (nothing run):"; cut -c1-160 "$CMDS"; exit 0
fi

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

# Summary tables, figures and flags (also safe to re-run by hand at any time).
python scripts/analyze_runs.py --runs "$OUT" --expected-seeds "${EXPECTED_SEEDS:-$N_SEEDS}" || echo "analysis failed; run: python scripts/analyze_runs.py"

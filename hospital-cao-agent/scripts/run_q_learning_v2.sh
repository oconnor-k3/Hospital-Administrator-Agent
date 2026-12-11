#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------
# Q-learning v2 runs. The simulator, rewards, configs, DQN and baselines are unchanged;
# only Q-learning's state and discounting differ. Episodes, exploration schedule,
# validation and the 100 test seeds (50000-50099) are identical to the original runs.
#
#   v2       (files q2_*): bucketed state + longest ESI 1-2 wait, DQN-style discount
#                          (gamma 0.99, applied only when the 15-minute clock advances)
#   ablation (files qd_*): ORIGINAL state + the same DQN-style discount, to separate the
#                          effect of the discount from the effect of the state
#
# Usage (repo root, conda env active):
#   caffeinate -is bash scripts/run_q_learning_v2.sh all       # v2 + ablation, 30 runs (recommended)
#   caffeinate -is bash scripts/run_q_learning_v2.sh v2        # v2 only, 15 runs
#   caffeinate -is bash scripts/run_q_learning_v2.sh ablation  # ablation only, 15 runs
#   caffeinate -is bash scripts/run_q_learning_v2.sh pilot     # v2 on overloaded + surge only, into results/q2_pilot
#   DRY_RUN=1 bash scripts/run_q_learning_v2.sh all            # list the commands, run nothing
#   JOBS=6 ... (default 6)
set -euo pipefail
cd "$(dirname "$0")/.."
MODE="${1:-}"
V2_ARGS="--state v2 --per-tick-discount --gamma 0.99"
ABL_ARGS="--per-tick-discount --gamma 0.99"
export AGENTS=q SEEDS=1 EXPECTED_SEEDS=1 JOBS="${JOBS:-6}"
export CONFIGS="large_ed_surge_acuity large_ed_acuity overloaded_acuity small_hospital_acuity tiny"   # longest first
export OBJECTIVES="risk_weighted throughput fairness"

guard() {   # refuse to overwrite earlier results with the same prefix
  if ls "${OUT:-results/runs}/logs/${1}_"*_comparison.csv >/dev/null 2>&1; then
    echo "${OUT:-results/runs} already has ${1}_ results; move them aside first to re-run." >&2; exit 1
  fi
}
run() {     # prefix, extra args, tag
  [ "${DRY_RUN:-0}" = 1 ] || guard "$1"
  QL_PREFIX="$1" QL_EXTRA_ARGS="$2" RUN_TAG="$3" bash scripts/run_all_experiments.sh
}

case "$MODE" in
  v2)       run q2 "$V2_ARGS" q2 ;;
  ablation) run qd "$ABL_ARGS" qd ;;
  all)
    # One combined job list so all 30 runs share the parallel slots, then one analysis.
    if [ "${DRY_RUN:-0}" != 1 ]; then guard q2; guard qd; fi
    tmp=$(mktemp)
    DRY_RUN=1 QL_PREFIX=q2 QL_EXTRA_ARGS="$V2_ARGS" RUN_TAG=q2 bash scripts/run_all_experiments.sh >/dev/null
    DRY_RUN=1 QL_PREFIX=qd QL_EXTRA_ARGS="$ABL_ARGS" RUN_TAG=qd bash scripts/run_all_experiments.sh >/dev/null
    # interleave so the slowest runs of both variants start first
    paste -d '\n' results/runs/commands_q2.txt results/runs/commands_qd.txt > "$tmp"
    if [ "${DRY_RUN:-0}" = 1 ]; then
      echo "DRY RUN: $(wc -l < "$tmp") commands (nothing run):"; cut -c1-170 "$tmp"; rm -f "$tmp"; exit 0
    fi
    OUT=results/runs; TIMING="$OUT/timing.txt"; JOBDIR="$OUT/jobs"; mkdir -p "$JOBDIR"
    rm -f "$JOBDIR"/*.sh 2>/dev/null || true
    i=0
    while IFS= read -r cmd; do
      i=$((i + 1)); f=$(printf "%s/job_%02d.sh" "$JOBDIR" "$i")
      name=$(echo "$cmd" | sed -E 's/.*--model [^ ]*\/([^ /]*) .*/\1/')
      printf '%s\n' "# ---------------------------------------------------------------------------" "# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke." "# ---------------------------------------------------------------------------" "s=\$(date +%s)" "$cmd && r=done || r=FAILED" \
        "echo \"\$r in \$(( (\$(date +%s) - s) / 60 )) min: $name\" | tee -a $TIMING" > "$f"
    done < "$tmp"
    rm -f "$tmp"
    export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    echo "Q-learning v2 + ablation: $i runs, $JOBS at a time. Started $(date)" | tee -a "$TIMING"
    ls "$JOBDIR"/job_*.sh | xargs -n 1 -P "$JOBS" bash
    echo "Finished $(date)" | tee -a "$TIMING"
    python scripts/analyze_runs.py --runs "$OUT" --expected-seeds 1 || echo "analysis failed; run: python scripts/analyze_runs.py"
    ;;
  pilot)
    export OUT=results/q2_pilot CONFIGS="large_ed_surge_acuity overloaded_acuity" OBJECTIVES=risk_weighted EXPECTED_SEEDS=0
    run q2 "$V2_ARGS" q2_pilot ;;
  *) echo "usage: bash scripts/run_q_learning_v2.sh all|v2|ablation|pilot" >&2; exit 2 ;;
esac

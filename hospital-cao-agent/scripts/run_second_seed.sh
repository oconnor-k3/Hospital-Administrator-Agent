#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------
# Second training seed for the headline DQN results (risk-weighted reward):
# Large ED + surge, Large ED, Overloaded and Tiny. Everything else - episodes, exploration
# schedule, validation, test seeds 50000-50099 - is identical to the first run; only the
# training seed changes (DQN seed 2 trains on seeds 210000+, seed 1 used 200000+).
#
# Output goes into results/runs/ next to the first run, with names ending _s2, so the
# analysis compares the two seeds automatically ("Seeds disagree" flag).
#
# Usage (repo root, conda env active):
#   caffeinate -is bash scripts/run_second_seed.sh            # ~1.5-2 h, 4 runs in parallel
#   DRY_RUN=1 bash scripts/run_second_seed.sh                 # show the commands only
set -euo pipefail
cd "$(dirname "$0")/.."

export CONFIGS="large_ed_surge_acuity large_ed_acuity overloaded_acuity tiny"   # longest first
export OBJECTIVES="risk_weighted"
export AGENTS="dqn"
export SEEDS="2"
export RUN_TAG="seed2"
export EXPECTED_SEEDS=1          # the missing-run check covers the full seed-1 grid only
export JOBS="${JOBS:-4}"

for c in $CONFIGS; do
  if [ -e "results/runs/logs/dqn_${c}_risk_weighted_s2_comparison.csv" ]; then
    echo "results/runs already has seed-2 results for $c; move them aside first if you want to re-run." >&2
    exit 1
  fi
done

bash scripts/run_all_experiments.sh

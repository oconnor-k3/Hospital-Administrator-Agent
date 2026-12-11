<!--
---------------------------------------------------------------------------
Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
---------------------------------------------------------------------------
-->

# Full experiment grid output (`scripts/run_all_experiments.sh`)

This folder holds the final 30-run grid: 5 configs x 3 objectives x 2 agents.

- Configs: `tiny`, `small_hospital_acuity`, `overloaded_acuity`, `large_ed_acuity`, `large_ed_surge_acuity`
- Objectives: `risk_weighted`, `throughput`, `fairness`
- Agents: tabular Q-learning (`q_<config>_<objective>_s<k>`) and DQN (`dqn_<config>_<objective>_s<k>`), where `s<k>` is the training seed (1 unless `N_SEEDS` > 1)

Every run is compared against all five baselines on the same held-out test seeds (50000-50099).
Training seeds: DQN 200000+, Q-learning 300000+. Validation seeds: 1123+ (checkpoint selection only).

| Subfolder | Contents | In git? |
| --- | --- | --- |
| `models/` | `q_*.json` Q-tables and `dqn_*.pt` checkpoints (best validation checkpoint kept) | No (`.gitignore`) |
| `logs/` | `*_training.csv` per-episode training metrics; `*_comparison.csv` per-seed held-out results for the agent and every baseline | Yes |
| `stdout/` | console output of each run, for timing and errors | Yes |
| `analysis/` | `report.md` (start here), summary CSVs and figures from `scripts/analyze_runs.py`, run automatically at the end | Yes |
| `commands.txt` | the exact 30 commands the script ran (written by the script) | Yes |

Status: empty until `bash scripts/run_all_experiments.sh` is run. Run `scripts/pilot_tuning.sh` first to fix
the training lengths, then the full grid (e.g. `JOBS=4 caffeinate -is bash scripts/run_all_experiments.sh` on macOS).
Results in `results/logs/` from before this grid are pilot or single-config runs and should be labelled as such.

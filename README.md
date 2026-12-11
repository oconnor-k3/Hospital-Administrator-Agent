<!--
---------------------------------------------------------------------------
Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
---------------------------------------------------------------------------
-->

# Hospital CAO Agent

A simulated emergency department (ED) as a Markov decision process (MDP), with five heuristic
triage baselines and two reinforcement-learning agents (tabular Q-learning and a Double DQN).
The agent acts as a "chief administrative officer": at each moment it decides which waiting
patient to start treating, or to let the 15-minute clock advance.

See `docs/mdp_spec.md` for the full state, action, transition and reward definitions and
`docs/parameter_sources.md` for where the simulator's numbers come from. Results are simulation
results, not clinical recommendations.

## Setup
```bash
python -m venv .venv && source .venv/bin/activate      # or an existing conda environment
pip install numpy pyyaml matplotlib torch pytest
python -m pytest -q                                     # environment, Q-learning and DQN tests
```

## The MDP in brief
- **Time step:** 15 minutes. Episodes last 72 hours (288 ticks), or 24 hours on `tiny`.
- **Actions:** start the patient in visible queue slot `k` (does not advance time), or end the
  turn (advances one tick). `info["action_mask"]` marks the feasible actions.
- **Dynamics:** stochastic arrivals (with a time-of-day pattern), five ESI acuity levels,
  lognormal treatment times, treatments that can fail, and waiting patients who get sicker
  (an ESI-1 patient who deteriorates dies). The large-ED configs add a seasonal-flu (SIR) layer.
- **Rewards** (`src/hospital_cao/env/rewards.py`):
  - `risk_weighted` (main): value successful treatments by acuity, −50 per death, −2 per
    failed treatment, and a waiting cost that scales with acuity
  - `throughput`: +1 per successful treatment
  - `fairness`: waiting penalty that grows with the square of each patient's wait
  - `mortality_focused` is defined (−100 per death) but has not been used in any experiment

## Configurations
`configs/*.yaml` define the hospital; `configs/objectives/*.yaml` select the reward. The
learning experiments use the five **acuity-ordered** configs below. Queue slot 0 always
holds the sickest waiting patient, so a slot's meaning is stable for the agents.

| Config | Staff (doctors / nurses / beds) | Arrivals per hour | Flu layer | Visible slots |
|---|---|---|---|---|
| `tiny` | 2 / 2 / 3 | 1.8 | no | 3 |
| `small_hospital_acuity` | 3 / 4 / 12 | 3.0 | no | 10 |
| `overloaded_acuity` | 3 / 4 / 12 | 4.5 (demand exceeds capacity) | no | 10 |
| `large_ed_acuity` | 5 / 8 / 30 | 5.5 | yes | 15 |
| `large_ed_surge_acuity` | 5 / 8 / 30 | 5.5 | yes, larger outbreak | 15 |

The `*_acuity` files were called `*_dqn` until 10 Dec 2026. The suffix meant "acuity-ordered"
and both agents use them, so they were renamed along with every result file. The original
arrival-ordered configs (`small_hospital`, `large_ed`, and the `surge` and `overloaded` overlays)
are used by the baseline and sensitivity scripts. `qlearning_overloaded.yaml` belongs to an
earlier Q-learning experiment.

```python
from hospital_cao.env import HospitalEnv, load_config
cfg = load_config("configs/large_ed_acuity.yaml", "configs/objectives/fairness.yaml")
env = HospitalEnv(cfg)
obs, info = env.reset(seed=0)
obs, reward, terminated, truncated, info = env.step(action)
```

## Policies
- **Baselines** (`src/hospital_cao/baselines/`): `random`, `fifo`, `acuity_first`,
  `acuity_strict` (sickest first, holding resources for them), `shortest_first`
  (shortest expected treatment first; a throughput benchmark, not clinically acceptable).
- **Tabular Q-learning** (`src/hospital_cao/agents/q_learning.py`), in two versions:
  - **v1 (original):** state = exact free doctor slots, nurse slots and beds, plus waiting
    counts for each ESI level capped at 2; discount 0.95 on every decision.
  - **v2:** state = free resources bucketed 0/1/2/3+, waiting counts for ESI 1, 2, 3 and
    4–5 bucketed 0/1/2/3–5/6–10/11+, and the longest wait among ESI 1–2 patients (none,
    <15, 15–30, 30–60, 60+ min). Discount 0.99, applied only when the clock advances (as DQN).
    Select with `--state v2 --per-tick-discount --gamma 0.99`.
- **DQN** (`src/hospital_cao/agents/dqn.py`): Double DQN with prioritized replay, target
  network, Huber loss, gradient clipping and action masking. Two 128-unit hidden layers.
  It uses the simulator's numeric observation: free resources, episode progress, time of day,
  queue length and the outbreak signal; each visible slot's acuity and wait; and per ESI level
  the waiting count, longest wait, in-treatment count and remaining treatment workload.
  The discount is 0.99 per tick, with none between decisions inside the same tick.

## Experimental protocol
Every learned model and every baseline is scored on the **same test scenarios**, so all
comparisons are paired (per-scenario differences, mean ± standard error; "better" or
"worse" means more than 2 SE from zero).

| | Seeds | Use |
|---|---|---|
| Training | DQN 200000+ (second seed 210000+); Q-learning 300000+ | one new scenario per episode |
| Validation | 1123–1222 | 100 scenarios at each of 20 checkpoints; the best checkpoint is kept |
| Test | 50000–50099 | the reported results (extended to 50000–50499 by `evaluate_500.py`) |

Training length: DQN 3,000 episodes; Q-learning 40,000 (50,000 on `tiny`). Exploration
decays to 5% at 60% of training. Lengths were chosen with a pilot (`results/pilot/`).

## Running the experiments
All scripts run from the repository root. `caffeinate -is` keeps a Mac awake;
`JOBS` sets how many runs go in parallel; `DRY_RUN=1` lists commands without running them.

```bash
bash scripts/pilot_tuning.sh                   # pilot used to choose training lengths
JOBS=6 bash scripts/run_all_experiments.sh     # full grid: 5 configs x 3 rewards x {Q-learning, DQN}
bash scripts/run_second_seed.sh                # second DQN training seed, risk-weighted headline configs
bash scripts/run_q_learning_v2.sh all          # Q-learning v2 (q2_) + ablation (qd_: v1 state, new discount)
python scripts/evaluate_500.py                 # re-score every saved model on 500 test scenarios (no training)
python scripts/analyze_runs.py                 # (re)build the report for results/runs
```
Single runs: `scripts/train_dqn.py` and `scripts/train_q_learning.py` (see `--help`).
Demos: `scripts/demo_episode.py` (baselines, text trace and plot) and
`scripts/evaluate_dqn_baselines.py` (a saved DQN model vs the baselines).

## Results
- `results/test500/analysis/report.md`: **cite these numbers.** Every model vs every baseline
  and every other method on 500 test scenarios, results across training seeds, and flags.
- `results/runs/analysis/report.md`: the training side, with checkpoint selection, validation
  curves (`validation_curves.png`) and instability flags, plus the original 100-scenario results.
- File names: `<method>_<config>_<reward>_s<training seed>`, where method is `dqn`,
  `q` (Q-learning v1), `q2` (v2) or `qd` (ablation). Model files are not in git.

Headline findings (500 test scenarios, `results/test500/`; the first 100 reproduce the original
test results exactly). "Tie" means within 2 standard errors of the best heuristic.
- **No learned policy significantly beat the best heuristic in any setting.** Which heuristic is
  best changes with the setting (Acuity Strict, Acuity First, FIFO or Shortest First); DQN
  (first training seed) tied it in 9 of 15 settings and was worse in 6.
- **Overloaded, risk-weighted:** DQN tied Shortest First in both training seeds (+28 ± 34 and
  +12 ± 29) with **16–18% fewer deaths** (22.4 and 22.8 vs 27.2). This is the most robust result.
- **Large ED + surge, risk-weighted:** the two training seeds disagree: one ties Shortest First
  with 20% fewer deaths, the other is worse (−356 ± 73) with 8% fewer. Results here depend on
  the training run.
- **Large ED, risk-weighted:** DQN tied Acuity First in both seeds but did not reduce deaths.
- **Light load** (tiny, small hospital, risk-weighted): DQN tied the sickest-first heuristics in
  all three runs.
- DQN fell short on all three surge rewards and on throughput in the two small configs.
- **Q-learning v1** was worse than the best heuristic in all 15 settings; its capped state hid most
  of the queue in crowded settings. **v2** improved on v1 in 8 settings and was never worse, but
  was still below the best heuristic in all 15. The ablation (new discount, old state) was worse
  than v1 in 6 settings and better in 3, so v2's gain came from the state, not the discount.
  DQN beat v2 in 10 of 15 settings.
- With 100 test scenarios, several of these looked like ties or losses that 500 scenarios
  resolved the other way, so the 500-scenario report is the one to cite.

## Limitations
- Q-learning states are abstractions: they omit individual waiting times (v1), in-treatment
  timers, time of day and the outbreak state, so the problem is not fully Markov to the learner.
- Actions are queue slots, whose patient can change as the queue changes.
- DQN training is unstable (validation sometimes collapses and recovers). Keeping the best
  validation checkpoint protects the reported model but adds a small selection optimism,
  which is why results are reported on separate test seeds.
- Most settings use one training seed; only the four risk-weighted DQN settings have two,
  and on the surge setting those two disagree.

## Repository layout
```
configs/                      hospital, load and reward YAML files
src/hospital_cao/env/         simulator, config loading, patients, rewards
src/hospital_cao/agents/      Q-learning (v1, v2) and DQN
src/hospital_cao/baselines/   the five heuristic policies
src/hospital_cao/evaluation/  seeded evaluation, episode recording, plots
scripts/                      training, experiment runners, evaluation, analysis
tests/                        environment, Q-learning and DQN tests
docs/                         MDP specification, parameter sources
results/runs/                 full experiment grid (logs, analysis; models not in git)
results/pilot/                pilot used to choose training lengths
results/logs/, figures/       earlier baseline and exploratory runs
```

## History
The first Q-learning tuning experiments
(`results/logs/q_learning_tuning_report.md`) and the first DQN pilot runs on each config
(`results/logs/dqn_*`) are kept for reference.  

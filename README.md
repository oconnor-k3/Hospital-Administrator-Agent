<!--
---------------------------------------------------------------------------
Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
---------------------------------------------------------------------------
-->

# Hospital CAO Agent

**CS5100 Final Project: Vivek Bari, Kevin O'Connor**

A simulated emergency department (ED) modelled as a Markov decision process (MDP), with five
heuristic triage baselines and two reinforcement-learning agents (tabular Q-learning and a
Double DQN), all built from scratch. The agent acts as the hospital's "chief administrative
officer". At each decision it either starts treating one of the waiting patients or lets the
15-minute clock move forward.

Results come from a simulation and are not clinical recommendations.

**Contents:** [1. Problem overview](#1-problem-overview) ·
[2. Setting up the environment](#2-setting-up-the-environment) ·
[3. Running the code and reproducing results](#3-running-the-code-and-reproducing-results) ·
[4. Code organization](#4-code-organization) · [Results](#results) · [Limitations](#limitations)

---

## 1. Problem overview

Hospitals have a limited number of doctors, nurses and beds, and patients arrive at random with
very different levels of urgency. Deciding who is treated next is a sequential decision under
uncertainty: treating one patient now ties up resources that a sicker patient might need an
hour later. We model this as an MDP and ask whether a learned policy can beat the simple
triage rules hospitals already use.

- **Time step:** 15 minutes. Episodes last 72 hours (288 ticks), or 24 hours on `tiny`.
- **Actions:** start the patient in visible queue slot `k` (does not advance time), or end the
  turn (advances one tick). `info["action_mask"]` marks the feasible actions.
- **Dynamics:** patients arrive at random, with more arrivals at busier times of day. There
  are five ESI acuity levels, treatment times follow a lognormal distribution, and a treatment
  can fail. Waiting patients get sicker, and an ESI-1 patient who deteriorates dies. The
  large-ED configs add a seasonal-flu (SIR) layer.
- **Objectives** (`src/hospital_cao/env/rewards.py`):
  - `risk_weighted` (main): values each successful treatment by acuity, with −50 per death,
    −2 per failed treatment, and a waiting cost that grows with acuity
  - `throughput`: +1 per successful treatment
  - `fairness`: a waiting penalty that grows with the square of each patient's wait
  - `mortality_focused` is defined (−100 per death) but was not used in any experiment

The full state, action, transition and reward definitions are in
[`hospital-cao-agent/docs/mdp_spec.md`](hospital-cao-agent/docs/mdp_spec.md). Sources for the
simulator's numbers are in
[`hospital-cao-agent/docs/parameter_sources.md`](hospital-cao-agent/docs/parameter_sources.md).

### Policies compared
- **Baselines** (`src/hospital_cao/baselines/`):
  - `random`
  - `fifo`
  - `acuity_first`
  - `acuity_strict`: sickest first, holding resources back for them
  - `shortest_first`: shortest expected treatment first. This is a throughput benchmark and
    would not be acceptable clinically.
- **Tabular Q-learning** (`src/hospital_cao/agents/q_learning.py`), in two versions:
  - **v1 (original):**
    - State: the exact numbers of free doctor slots, nurse slots and beds, plus the number of
      waiting patients at each ESI level, capped at 2.
    - Discount: 0.95 on every decision.
  - **v2:**
    - State: free resources bucketed 0/1/2/3+.
    - Waiting counts for ESI 1, 2, 3 and 4–5, bucketed 0/1/2/3–5/6–10/11+.
    - The longest wait among ESI 1–2 patients: none, <15, 15–30, 30–60 or 60+ minutes.
    - Discount: 0.99, applied only when the clock advances (as in the DQN).
    - Select v2 with `--state v2 --per-tick-discount --gamma 0.99`.
- **DQN** (`src/hospital_cao/agents/dqn.py`): a Double DQN with two 128-unit hidden layers.
  - Training uses prioritized replay, a target network, Huber loss, gradient clipping and
    action masking.
  - The network sees the simulator's numeric observation:
    - free resources, episode progress, time of day, queue length and the outbreak signal
    - each visible slot's acuity and wait
    - for each ESI level, the waiting count, longest wait, in-treatment count and remaining
      treatment workload
  - The discount is 0.99 per tick. There is no discount between decisions inside the same tick.

### Configurations
`configs/*.yaml` define the hospital, and `configs/objectives/*.yaml` select the reward. The
learning experiments use the five **acuity-ordered** configs below. In these configs queue
slot 0 always holds the sickest waiting patient, so each slot keeps a stable meaning for the
agents.

| Config | Staff (doctors / nurses / beds) | Arrivals per hour | Flu layer | Visible slots |
|---|---|---|---|---|
| `tiny` | 2 / 2 / 3 | 1.8 | no | 3 |
| `small_hospital_acuity` | 3 / 4 / 12 | 3.0 | no | 10 |
| `overloaded_acuity` | 3 / 4 / 12 | 4.5 (demand exceeds capacity) | no | 10 |
| `large_ed_acuity` | 5 / 8 / 30 | 5.5 | yes | 15 |
| `large_ed_surge_acuity` | 5 / 8 / 30 | 5.5 | yes, larger outbreak | 15 |

The baseline and sensitivity scripts use the original arrival-ordered configs:
`small_hospital`, `large_ed`, and the `surge` and `overloaded` overlays.
`qlearning_overloaded.yaml` belongs to an earlier Q-learning experiment.

---

## 2. Setting up the environment

**You need:**
- Python 3 (tested with 3.13)
- git


```bash
# 1. Clone the repository and move into the project folder.
#    All the code is in hospital-cao-agent/, and every command below runs from there.
git clone https://github.com/oconnor-k3/Hospital-Administrator-Agent.git
cd Hospital-Administrator-Agent/hospital-cao-agent

# 2. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate           # Windows (PowerShell): .venv\Scripts\Activate.ps1

# 3. Install the dependencies
pip install -r requirements.txt

# 4. Check the install (42 tests, about 5 seconds)
python -m pytest -q
```

The packages are `numpy`, `pyyaml`, `matplotlib`, `torch` and `pytest`.

---

## 3. Running the code and reproducing results

All commands run from `hospital-cao-agent/` with the virtual environment active. Scripts write
their output into `results/` and overwrite earlier files that have the same name. Every
training script lists its options with `--help`.

### 3.1 Quick start (under a minute)

```bash
# Watch one simulated 24-hour shift under a baseline policy (text trace and plot)
python scripts/demo_episode.py --config configs/tiny.yaml --policy acuity_strict --seed 0
#   -> results/figures/episode_acuity_strict_seed0.png

# Compare the five baselines on a config
python scripts/run_baselines.py --config configs/tiny.yaml --episodes 20 --tag demo
#   -> results/logs/baselines_demo.csv and results/figures/baselines_demo_*.png

# Train a small DQN (about 10 seconds) and compare it to the baselines
python scripts/train_dqn.py --config configs/tiny.yaml --objective risk_weighted \
    --episodes 40 --eval-episodes 5 --validation-episodes 5 --eval-interval 20 \
    --model results/models/dqn_demo.pt

# Train a small Q-learning v2 agent (a few seconds)
python scripts/train_q_learning.py --config configs/tiny.yaml --objective risk_weighted \
    --episodes 200 --eval-episodes 5 --validation-episodes 5 --eval-interval 100 \
    --state v2 --per-tick-discount --gamma 0.99 --model results/models/q_demo.json

# Score a saved DQN model against every baseline, with confidence intervals
python scripts/evaluate_dqn_baselines.py --config configs/tiny.yaml \
    --model results/models/dqn_demo.pt --episodes 50
```

`--config` must be one of the `*_acuity` configs or `tiny`. The DQN script stops with an error
on an arrival-ordered config.

Using the simulator directly from Python (run with `PYTHONPATH=src`):

```python
from hospital_cao.env import HospitalEnv, load_config
cfg = load_config("configs/large_ed_acuity.yaml", "configs/objectives/fairness.yaml")
env = HospitalEnv(cfg)
obs, info = env.reset(seed=0)
action = 0                                  # start the patient in queue slot 0
obs, reward, terminated, truncated, info = env.step(action)
```

### 3.2 Full reproduction (several hours)

These commands produce every number in the report. Trained models are not stored in git, so
they have to be trained again first. The times below are from our runs on a laptop CPU with 6
runs in parallel (`JOBS=6`).

| Step | Command | Output | Time |
|---|---|---|---|
| 0. Pilot (optional; chose the training lengths) | `bash scripts/pilot_tuning.sh` | `results/pilot/` | |
| 1. Main grid: 5 configs × 3 rewards × {DQN, Q-learning v1} | `JOBS=6 bash scripts/run_all_experiments.sh` | `results/runs/` | ~4 h |
| 2. Second DQN training seed (risk-weighted) | `bash scripts/run_second_seed.sh` | `results/runs/` | ~1.25 h |
| 3. Q-learning v2 and ablation | `bash scripts/run_q_learning_v2.sh all` | `results/runs/` (`q2_`, `qd_`) | ~1.5 h |
| 4. Re-score every model on 500 test scenarios | `python scripts/evaluate_500.py` | `results/test500/` | |
| 5. Summary figures | `python scripts/make_summary_figures.py` | `results/summary_figures/` | seconds |

Notes on the full run:
- `JOBS` sets how many runs go in parallel.
- `DRY_RUN=1` prints the commands without running them.
- On macOS, put `caffeinate -is` in front of a command to keep the computer awake while it runs.
- Each runner script runs `scripts/analyze_runs.py` when it finishes. To rebuild the report
  yourself, run `python scripts/analyze_runs.py`.
- `evaluate_500.py` checks that its first 100 test scenarios match the original 100-scenario
  results exactly, and writes the outcome to `results/test500/reproduction_check.txt`.

### Experimental protocol
Every learned model and every baseline is scored on the **same test scenarios**, so all
comparisons are paired: we take per-scenario differences and report the mean ± standard error.
"Better" or "worse" means more than 2 standard errors from zero.

| | Seeds | Use |
|---|---|---|
| Training | DQN 200000+ (second seed 210000+); Q-learning 300000+ | one new scenario per episode |
| Validation | 1123–1222 | 100 scenarios at each of 20 checkpoints; the best checkpoint is kept |
| Test | 50000–50099 | original results; `evaluate_500.py` extends this to 50000–50499 |

Training length:
- DQN: 3,000 episodes
- Q-learning: 40,000 episodes (50,000 on `tiny`)

Exploration decays to 5% at 60% of training.

---

## 4. Code organization

```
Hospital-Administrator-Agent/
├── README.md                             this file
├── mdp_spec.md                           early MDP write-up
├── v0.1 of our MDP agent (no longer production code)/   first prototype, kept for history
└── hospital-cao-agent/                   ← the project; run everything from here
    ├── requirements.txt
    ├── configs/                          hospital and load settings (YAML)
    │   └── objectives/                   reward selection: risk_weighted, throughput, fairness
    ├── src/hospital_cao/
    │   ├── env/                          the simulator
    │   │   ├── hospital_env.py           HospitalEnv: reset/step, arrivals, treatment, deterioration
    │   │   ├── config.py                 HospitalConfig and load_config (merges YAML files)
    │   │   ├── patient.py                patient record
    │   │   └── rewards.py                the reward functions
    │   ├── agents/
    │   │   ├── q_learning.py             tabular Q-learning (v1 and v2 state encodings)
    │   │   └── dqn.py                    Double DQN with prioritized replay and action masking
    │   ├── baselines/policies.py         the five heuristic policies
    │   ├── evaluation/                   seeded evaluation, episode recording, plots
    │   └── utils/                        CSV logging, seeding
    ├── scripts/
    │   ├── train_dqn.py, train_q_learning.py      train one agent and compare it with the baselines
    │   ├── run_all_experiments.sh                 the full config × reward × agent grid
    │   ├── run_second_seed.sh, run_q_learning_v2.sh, pilot_tuning.sh   follow-up experiments
    │   ├── evaluate_500.py                        re-score saved models on 500 test scenarios
    │   ├── analyze_runs.py                        build report.md, CSV summaries and plots
    │   ├── make_summary_figures.py                figures for the project summary
    │   ├── demo_episode.py, run_baselines.py      demos and baseline comparisons
    │   ├── evaluate_dqn_baselines.py              one saved DQN against the baselines
    │   └── validate_env.py, sensitivity.py, ...   simulator checks and earlier exploratory scripts
    ├── tests/                            environment, Q-learning and DQN tests (pytest)
    ├── docs/                             MDP specification, parameter sources
    └── results/
        ├── test500/                      final 500-scenario results (cite these)
        ├── summary_figures/              figures used in the project summary
        └── logs/, figures/               earlier baseline and exploratory runs
```

Running the experiments creates `results/runs/`, `results/pilot/` and `results/models/`. Model
files (`*.pt`, `*.json`) are listed in `.gitignore` and are never committed.

Result files are named `<method>_<config>_<reward>_s<training seed>`, where the method is one of:
- `dqn`
- `q`: Q-learning v1
- `q2`: Q-learning v2
- `qd`: the ablation (v1 state with the v2 discount)



---

## AI disclosure
Claude (Anthropic) was asked to draft this README, including a summary of the key project
elements and of the data generated when the agents were evaluated against the baselines.  It was then edited substantially by the team.

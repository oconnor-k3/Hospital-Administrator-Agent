# Hospital CAO Agent (ED environment + baselines, v0.2)

Simulated hospital resource-allocation MDP for a reinforcement-learning agent. See `docs/mdp_spec.md` for state, action, transition, and reward definitions, baseline results, and known limitations.

---------------------------------------------------------------------------
Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this file, as well as debugging syntax issues if the code broke.#
---------------------------------------------------------------------------

## Setup
```
python -m venv .venv && source .venv/bin/activate
pip install numpy pyyaml matplotlib      # environment, configs, plots
pip install torch                        # required for DQN
```

## Run
```
python -m pytest -q                                                        # environment + agent tests
python scripts/run_baselines.py --config configs/large_ed.yaml --tag large_ed
python scripts/run_baselines.py --config configs/large_ed.yaml configs/surge.yaml --tag surge
python scripts/demo_episode.py --config configs/large_ed.yaml --policy acuity_strict
python scripts/validate_env.py                                         # does the simulator match published stylised facts?
python scripts/sensitivity.py --config configs/large_ed.yaml           # do conclusions survive changed assumptions?
```
Outputs go to `results/figures/` and `results/logs/`.

## Configs
`configs/*.yaml` define the hospital and load (`small_hospital`, `large_ed`, `surge`, `overloaded`, `tiny`); `configs/objectives/*.yaml` pick the reward. Merge any combination:
```python
from hospital_cao.env import HospitalEnv, load_config
cfg = load_config("configs/large_ed.yaml", "configs/objectives/fairness.yaml", arrival_rate=6.0)
env = HospitalEnv(cfg)
obs, info = env.reset(seed=0)
obs, reward, terminated, truncated, info = env.step(action)   # info["action_mask"] marks valid actions
```

## Layout
```
configs/                      hospital, load, and objective YAML files
src/hospital_cao/env/         environment, config loading, patients, reward functions
src/hospital_cao/baselines/   random, FIFO, acuity-first, acuity-strict, shortest-first
src/hospital_cao/evaluation/  seeded evaluation, episode recording, plots
src/hospital_cao/utils/       seeding, result saving
scripts/                      entry points
tests/                        environment invariants and config tests
docs/                         MDP specification, parameter sources and calibration history
results/                      generated figures and logs
```

## Next
Tabular Q-learning on `configs/tiny.yaml` (use `env.tabular_state()`), then DQN with action masking in `src/hospital_cao/agents/`. Train across randomised parameters (domain randomisation) and evaluate on held-out parameter draws; see the sensitivity findings in `docs/mdp_spec.md`.


## Tabular Q-learning (first RL agent)

The repository now includes a tabular Q-learning agent for the tiny ED configuration.
It is an initial learning baseline, not a clinically validated or guaranteed-optimal
policy.

### Train and compare

From the repository root, activate the project virtual environment and run:

```bash
python scripts/train_q_learning.py --episodes 3000 --eval-episodes 100
```

By default this trains for the `risk_weighted` objective. It then evaluates the greedy
learned policy and all five existing baselines on the same held-out episode seeds.
Outputs:

- `results/models/q_learning_tiny.json` — learned Q-table and hyperparameters
- `results/logs/q_learning_training.csv` — per-training-episode metrics
- `results/logs/q_learning_comparison.csv` — mean held-out metrics for Q-learning
  and all five baselines

To train a separate table for another reward objective:

```bash
python scripts/train_q_learning.py --objective fairness --episodes 3000
python scripts/train_q_learning.py --objective throughput --episodes 3000
```

The Q-table is objective-specific because the reward function changes what the agent
is learning to optimize. Do not compare tables trained under different objectives as
if they optimize the same goal.

### Q-learning design

- **State:** `env.tabular_state(max_count=2)`: free doctor slots, nurse slots, beds,
  and capped waiting-patient counts for ESI-1 through ESI-5.
- **Actions:** patient slots `0` through `K-1`, plus action `K` to advance the
  simulation by one 15-minute tick.
- **Action masking:** `env.action_mask()` restricts both exploration and greedy
  selection to feasible actions.
- **Update:** one-step Q-learning / Bellman update
  `Q(s,a) <- Q(s,a) + alpha * (r + gamma * max_a' Q(s',a') - Q(s,a))`.
  The next-state maximum is taken only over actions allowed by the next action mask.
  Terminal transitions do not bootstrap from a future state.
- **Exploration:** epsilon-greedy; epsilon decays after each training episode.
- **Evaluation:** greedy action selection, with no exploration, on held-out seeds.

### Important limitations to discuss

`tabular_state()` is deliberately compact. It does not encode every individual
patient's waiting time, all in-treatment patients' remaining treatment durations,
time-of-day, or the SIR state. The same aggregate state can therefore hide details
that affect future transitions. This is an approximate state representation and
does not make the full simulator perfectly Markov from the learner's perspective.
Also, the learned action is a queue slot, whose patient identity can change as the
queue changes. Treat this first implementation as a tabular prototype; report its
limitations and compare it empirically with the heuristic baselines.


## Q-learning tuning results

See [`results/logs/q_learning_tuning_report.md`](results/logs/q_learning_tuning_report.md) for parameter sweeps, validation/checkpoint methodology, held-out comparisons, and the limitations of the current tabular policy. The experiments did not demonstrate a reliable win over the strongest baseline; do not claim otherwise.


## Deep Q-Network (DQN)

The project includes a DQN implementation in `src/hospital_cao/agents/dqn.py`. It
uses the simulator's existing numerical observation (`env.reset()` / `env.step()`),
not the compact tabular state. The network has two 128-unit ReLU hidden layers and
outputs one Q-value per action. The agent uses epsilon-greedy exploration, a replay
buffer, a separate target network, Huber loss, gradient clipping, and action masking
for both behavior and Bellman targets. The simulator's `info["action_mask"]` is used
to prevent selecting unavailable patient slots.

Train DQN and evaluate it against the five heuristic baselines on shared held-out
seeds (and against the existing tiny risk-weighted Q-learning checkpoint when present):

```bash
python scripts/train_dqn.py --config configs/tiny.yaml --episodes 1500 --eval-episodes 100
```

Optional arguments include `--objective risk_weighted|throughput|fairness`, `--seed`,
`--device cpu`, and `--model`. Outputs are saved to `results/models/dqn_tiny.pt`,
`results/logs/dqn_training.csv`, and `results/logs/dqn_comparison.csv`. The evaluation
uses seeds not used during DQN training. Increase training episodes and evaluation
seeds for meaningful experiments; a short smoke test only verifies that the pipeline
runs and is not evidence that DQN is better.

DQN is not guaranteed to outperform tabular Q-learning or the heuristic policies.
The neural network, replay capacity, exploration schedule, and training budget need
tuning. The observation is the simulator's engineered fixed-length vector, and the
queue-slot action still depends on the current visible queue order. Treat results as
experimental simulation results, not clinical recommendations.

## DQN state and time-discount corrections

The DQN observation now supplements the visible patient slots with global ESI-level
waiting-queue counts, maximum wait by ESI, in-treatment counts by ESI, and remaining
treatment workload by ESI. This gives the policy information about patients outside
the visible action window and about occupied resources that will become available later.

The simulator permits multiple patient-start decisions without advancing simulation
time. DQN replay transitions therefore carry a per-transition discount: `1.0` for a
same-time decision and `gamma` when the hospital clock advances. This avoids applying
time discount repeatedly to decisions that occur within the same 15-minute tick.
Training logs also include per-episode mean SmoothL1 loss (`mean_loss`) to make
optimization behavior inspectable.

These are modeling/training corrections, not evidence that DQN now outperforms the
heuristic baselines. Retrain from scratch after this observation-dimension change;
older DQN checkpoints have incompatible input dimensions. Evaluate on held-out shared
seeds and compare reward and operational metrics before drawing conclusions.

\n### Double DQN and prioritized replay update
\nThe DQN agent now uses Double DQN targets: the online network chooses the best valid next action, while the target network estimates that action's value. This reduces the overestimation that can occur when one network both selects and evaluates the maximum. The replay buffer samples transitions proportional to their TD-error priorities and applies importance-sampling weights to reduce sampling bias. Priorities are refreshed after each gradient update.
\n
For a more reliable checkpoint selection, the training script defaults to 200 fixed validation episodes (seeds 1123–1322), separate from the final held-out test seeds (default 1623 onward). Validation is still a model-selection set, not a final test set; do not report it as independent evidence. Compare multiple training seeds and preserve the final held-out set for one final evaluation.
\n

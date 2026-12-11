<!--
---------------------------------------------------------------------------
Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
---------------------------------------------------------------------------
-->

# Run analysis: `results/pilot`

Models with test results: **6**. 

Figures: `validation_curves.png`, `test_vs_best_baseline.png`. Data: `run_summary.csv`, `vs_baselines.csv`, `method_vs_method.csv`.

## Flags

| Flag | Run | Detail |
|---|---|---|
| Close call | DQN · Tiny · risk_weighted · seed 1 | ties best baseline acuity_strict (-6.9 +/- 8.6); worth a second training seed before claiming a result |
| Close call | DQN · Large ED + surge · risk_weighted · seed 1 | ties best baseline shortest_first (-71.5 +/- 140.4); worth a second training seed before claiming a result |
| Unstable | DQN · Overloaded · risk_weighted · seed 1 | 1 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | DQN · Large ED + surge · risk_weighted · seed 1 | 3 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |

## Each model vs the best baseline (test seeds)

Difference = model minus best baseline, mean ± SE over the paired test seeds; **better/worse** = more than 2 SE from zero.

| Config | Reward | Model | Seed | Test return | Best baseline | Difference | Verdict | Deaths | Treated | Wait (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| Tiny | risk_weighted | DQN | 1 | 21.3 | acuity_strict | -6.9 ± 8.6 | tie | 0.94 | 33.0 | 1.19 |
| Tiny | risk_weighted | Q-learning | 1 | 1.5 | acuity_strict | -26.7 ± 9.5 | worse | 1.12 | 30.4 | 1.39 |
| Overloaded | risk_weighted | DQN | 1 | -1,037.0 | shortest_first | -160.6 ± 77.5 | worse | 24.25 | 218.5 | 5.41 |
| Overloaded | risk_weighted | Q-learning | 1 | -1,258.0 | shortest_first | -381.6 ± 73.5 | worse | 28.81 | 221.3 | 4.99 |
| Large ED + surge | risk_weighted | DQN | 1 | -1,154.7 | shortest_first | -71.5 ± 140.4 | tie | 32.43 | 421.3 | 4.05 |
| Large ED + surge | risk_weighted | Q-learning | 1 | -2,587.8 | shortest_first | -1,504.5 ± 205.1 | worse | 55.14 | 380.8 | 5.08 |

## Training and checkpoint selection

| Config | Reward | Model | Seed | Episodes | Final ε | Best checkpoint (episode) | Best val. | Final val. | Collapses | Selection gap |
|---|---|---|---|---|---|---|---|---|---|---|
| Tiny | risk_weighted | DQN | 1 | 2000 | 0.05 | 1000 | 24.3 | 11.9 | 0 | 2.9 |
| Tiny | risk_weighted | Q-learning | 1 | 50000 | 0.05 | 20000 | 22.6 | 11.6 | 0 | 21.2 |
| Overloaded | risk_weighted | DQN | 1 | 2000 | 0.05 | 1750 | -919.4 | -1,057.9 | 1 | 117.6 |
| Overloaded | risk_weighted | Q-learning | 1 | 20000 | 0.05 | 12000 | -1,203.9 | -1,238.2 | 0 | 54.1 |
| Large ED + surge | risk_weighted | DQN | 1 | 2000 | 0.05 | 1500 | -868.2 | -1,933.5 | 3 | 286.5 |
| Large ED + surge | risk_weighted | Q-learning | 1 | 20000 | 0.05 | 17000 | -2,152.8 | -2,421.6 | 0 | 435.0 |

## Method vs method (same test seeds)

Difference = first minus second; verdict is for the first method.

### DQN vs Q-learning

| Config | Reward | Seed | Difference | Verdict | First wins |
|---|---|---|---|---|---|
| Tiny | risk_weighted | 1 | 19.9 ± 10.7 | tie | 62/100 |
| Overloaded | risk_weighted | 1 | 221.0 ± 91.6 | better | 63/100 |
| Large ED + surge | risk_weighted | 1 | 1,433.0 ± 155.6 | better | 86/100 |


## Each model vs every baseline

| Config | Reward | Model | Seed | Baseline | Difference | Verdict | Model deaths | Baseline deaths |
|---|---|---|---|---|---|---|---|---|
| Tiny | risk_weighted | DQN | 1 | random | 51.8 ± 10.9 | better | 0.94 | 1.83 |
| Tiny | risk_weighted | DQN | 1 | fifo | 31.6 ± 9.7 | better | 0.94 | 1.55 |
| Tiny | risk_weighted | DQN | 1 | acuity_first | 15.2 ± 9.0 | tie | 0.94 | 1.27 |
| Tiny | risk_weighted | DQN | 1 | acuity_strict | -6.9 ± 8.6 | tie | 0.94 | 0.74 |
| Tiny | risk_weighted | DQN | 1 | shortest_first | 61.4 ± 10.3 | better | 0.94 | 2.19 |
| Tiny | risk_weighted | Q-learning | 1 | random | 40.5 ± 10.8 | better | 1.12 | 1.96 |
| Tiny | risk_weighted | Q-learning | 1 | fifo | 11.8 ± 10.9 | tie | 1.12 | 1.55 |
| Tiny | risk_weighted | Q-learning | 1 | acuity_first | -4.7 ± 8.9 | tie | 1.12 | 1.27 |
| Tiny | risk_weighted | Q-learning | 1 | acuity_strict | -26.7 ± 9.5 | worse | 1.12 | 0.74 |
| Tiny | risk_weighted | Q-learning | 1 | shortest_first | 41.5 ± 10.9 | better | 1.12 | 2.19 |
| Overloaded | risk_weighted | DQN | 1 | random | 18.8 ± 92.3 | tie | 24.25 | 27.22 |
| Overloaded | risk_weighted | DQN | 1 | fifo | -37.5 ± 89.4 | tie | 24.25 | 26.75 |
| Overloaded | risk_weighted | DQN | 1 | acuity_first | 889.5 ± 192.5 | better | 24.25 | 37.06 |
| Overloaded | risk_weighted | DQN | 1 | acuity_strict | 2,279.7 ± 220.5 | better | 24.25 | 58.87 |
| Overloaded | risk_weighted | DQN | 1 | shortest_first | -160.6 ± 77.5 | worse | 24.25 | 27.11 |
| Overloaded | risk_weighted | Q-learning | 1 | random | -211.4 ± 78.3 | worse | 28.81 | 27.22 |
| Overloaded | risk_weighted | Q-learning | 1 | fifo | -258.6 ± 81.0 | worse | 28.81 | 26.75 |
| Overloaded | risk_weighted | Q-learning | 1 | acuity_first | 668.4 ± 173.4 | better | 28.81 | 37.06 |
| Overloaded | risk_weighted | Q-learning | 1 | acuity_strict | 2,058.7 ± 219.3 | better | 28.81 | 58.87 |
| Overloaded | risk_weighted | Q-learning | 1 | shortest_first | -381.6 ± 73.5 | worse | 28.81 | 27.11 |
| Large ED + surge | risk_weighted | DQN | 1 | random | 463.1 ± 146.0 | better | 32.43 | 42.49 |
| Large ED + surge | risk_weighted | DQN | 1 | fifo | 411.9 ± 136.8 | better | 32.43 | 42.10 |
| Large ED + surge | risk_weighted | DQN | 1 | acuity_first | 1,653.1 ± 314.4 | better | 32.43 | 57.11 |
| Large ED + surge | risk_weighted | DQN | 1 | acuity_strict | 3,622.4 ± 439.2 | better | 32.43 | 88.35 |
| Large ED + surge | risk_weighted | DQN | 1 | shortest_first | -71.5 ± 140.4 | tie | 32.43 | 39.64 |
| Large ED + surge | risk_weighted | Q-learning | 1 | random | -875.2 ± 164.0 | worse | 55.14 | 43.99 |
| Large ED + surge | risk_weighted | Q-learning | 1 | fifo | -1,021.1 ± 190.1 | worse | 55.14 | 42.10 |
| Large ED + surge | risk_weighted | Q-learning | 1 | acuity_first | 220.1 ± 286.4 | tie | 55.14 | 57.11 |
| Large ED + surge | risk_weighted | Q-learning | 1 | acuity_strict | 2,189.3 ± 384.8 | better | 55.14 | 88.35 |
| Large ED + surge | risk_weighted | Q-learning | 1 | shortest_first | -1,504.5 ± 205.1 | worse | 55.14 | 39.64 |

Notes: the SE covers test-scenario variation for one trained model, not variation between training seeds. Rewards differ in scale, so compare within a reward, not across rewards.

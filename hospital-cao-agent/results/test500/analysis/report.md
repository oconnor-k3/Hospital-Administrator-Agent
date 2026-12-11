<!--
---------------------------------------------------------------------------
Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
---------------------------------------------------------------------------
-->

# Run analysis: `results/test500`

Models with test results: **64**. 

Figures: `validation_curves.png`, `test_vs_best_baseline.png`. Data: `run_summary.csv`, `vs_baselines.csv`, `method_vs_method.csv`.

## Flags

| Flag | Run | Detail |
|---|---|---|
| Seeds disagree | DQN · Large ED + surge · risk_weighted | training seeds give different verdicts vs the best baseline: ['tie', 'worse'] |
| Close call | DQN · Tiny · risk_weighted · seed 1 | ties best baseline acuity_strict (-8.2 +/- 4.2); worth a second training seed before claiming a result |
| Close call | DQN · Tiny · risk_weighted · seed 2 | ties best baseline acuity_strict (-3.1 +/- 3.3); worth a second training seed before claiming a result |
| Close call | DQN · Tiny · fairness · seed 1 | ties best baseline acuity_first (-0.9 +/- 0.5); worth a second training seed before claiming a result |
| Close call | Q-learning (tick discount only) · Tiny · fairness · seed 1 | ties best baseline acuity_first (-0.4 +/- 0.6); worth a second training seed before claiming a result |
| Close call | DQN · Small hospital · risk_weighted · seed 1 | ties best baseline acuity_first (-16.7 +/- 9.1); worth a second training seed before claiming a result |
| Close call | Q-learning (tick discount only) · Small hospital · throughput · seed 1 | ties best baseline fifo (-1.2 +/- 0.7); worth a second training seed before claiming a result |
| Close call | DQN · Small hospital · fairness · seed 1 | ties best baseline fifo (+1.0 +/- 0.9); worth a second training seed before claiming a result |
| Close call | DQN · Overloaded · risk_weighted · seed 1 | ties best baseline shortest_first (+28.1 +/- 33.7); worth a second training seed before claiming a result |
| Close call | DQN · Overloaded · risk_weighted · seed 2 | ties best baseline shortest_first (+11.9 +/- 29.0); worth a second training seed before claiming a result |
| Close call | DQN · Overloaded · throughput · seed 1 | ties best baseline shortest_first (-0.0 +/- 0.7); worth a second training seed before claiming a result |
| Close call | DQN · Large ED · risk_weighted · seed 1 | ties best baseline acuity_first (-39.5 +/- 27.3); worth a second training seed before claiming a result |
| Close call | DQN · Large ED · risk_weighted · seed 2 | ties best baseline acuity_first (-44.8 +/- 32.0); worth a second training seed before claiming a result |
| Close call | DQN · Large ED · throughput · seed 1 | ties best baseline shortest_first (-0.0 +/- 1.0); worth a second training seed before claiming a result |
| Close call | DQN · Large ED · fairness · seed 1 | ties best baseline fifo (-1.9 +/- 3.5); worth a second training seed before claiming a result |
| Close call | DQN · Large ED + surge · risk_weighted · seed 2 | ties best baseline shortest_first (-11.2 +/- 73.2); worth a second training seed before claiming a result |

## Each model vs the best baseline (test seeds)

Difference = model minus best baseline, mean ± SE over the paired test seeds; **better/worse** = more than 2 SE from zero.

| Config | Reward | Model | Seed | Test return | Best baseline | Difference | Verdict | Deaths | Treated | Wait (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| Tiny | risk_weighted | DQN | 1 | 12.2 | acuity_strict | -8.2 ± 4.2 | tie | 1.07 | 32.5 | 1.22 |
| Tiny | risk_weighted | DQN | 2 | 17.3 | acuity_strict | -3.1 ± 3.3 | tie | 0.96 | 31.8 | 1.20 |
| Tiny | risk_weighted | Q-learning | 1 | 0.9 | acuity_strict | -19.5 ± 4.3 | worse | 1.17 | 30.6 | 1.27 |
| Tiny | risk_weighted | Q-learning v2 | 1 | 5.9 | acuity_strict | -14.5 ± 4.3 | worse | 1.10 | 31.3 | 1.42 |
| Tiny | risk_weighted | Q-learning (tick discount only) | 1 | 5.8 | acuity_strict | -14.6 ± 4.2 | worse | 1.12 | 31.4 | 1.31 |
| Tiny | throughput | DQN | 1 | 35.4 | shortest_first | -0.9 ± 0.3 | worse | 2.09 | 35.4 | 1.08 |
| Tiny | throughput | Q-learning | 1 | 34.0 | shortest_first | -2.3 ± 0.3 | worse | 1.63 | 34.0 | 1.14 |
| Tiny | throughput | Q-learning v2 | 1 | 34.3 | shortest_first | -2.0 ± 0.3 | worse | 1.43 | 34.3 | 1.05 |
| Tiny | throughput | Q-learning (tick discount only) | 1 | 34.1 | shortest_first | -2.2 ± 0.3 | worse | 1.61 | 34.1 | 1.15 |
| Tiny | fairness | DQN | 1 | 7.3 | acuity_first | -0.9 ± 0.5 | tie | 1.40 | 33.2 | 1.07 |
| Tiny | fairness | Q-learning | 1 | 6.8 | acuity_first | -1.4 ± 0.6 | worse | 1.09 | 31.7 | 1.22 |
| Tiny | fairness | Q-learning v2 | 1 | 7.0 | acuity_first | -1.3 ± 0.6 | worse | 1.25 | 32.7 | 1.20 |
| Tiny | fairness | Q-learning (tick discount only) | 1 | 7.8 | acuity_first | -0.4 ± 0.6 | tie | 1.11 | 32.5 | 1.15 |
| Small hospital | risk_weighted | DQN | 1 | 334.0 | acuity_first | -16.7 ± 9.1 | tie | 2.46 | 204.5 | 1.15 |
| Small hospital | risk_weighted | Q-learning | 1 | 316.0 | acuity_first | -34.7 ± 8.7 | worse | 2.86 | 204.3 | 0.89 |
| Small hospital | risk_weighted | Q-learning v2 | 1 | 327.8 | acuity_first | -22.9 ± 8.9 | worse | 2.71 | 204.7 | 0.85 |
| Small hospital | risk_weighted | Q-learning (tick discount only) | 1 | 319.1 | acuity_first | -31.6 ± 10.3 | worse | 2.74 | 203.6 | 1.01 |
| Small hospital | throughput | DQN | 1 | 203.8 | fifo | -3.1 ± 0.7 | worse | 5.84 | 203.8 | 0.96 |
| Small hospital | throughput | Q-learning | 1 | 205.2 | fifo | -1.7 ± 0.7 | worse | 3.40 | 205.2 | 0.81 |
| Small hospital | throughput | Q-learning v2 | 1 | 205.2 | fifo | -1.7 ± 0.7 | worse | 5.40 | 205.2 | 0.57 |
| Small hospital | throughput | Q-learning (tick discount only) | 1 | 205.7 | fifo | -1.2 ± 0.7 | tie | 3.04 | 205.7 | 0.84 |
| Small hospital | fairness | DQN | 1 | 85.2 | fifo | 1.0 ± 0.9 | tie | 3.26 | 206.0 | 0.52 |
| Small hospital | fairness | Q-learning | 1 | 77.7 | fifo | -6.5 ± 1.8 | worse | 3.18 | 205.0 | 0.85 |
| Small hospital | fairness | Q-learning v2 | 1 | 76.0 | fifo | -8.2 ± 2.7 | worse | 3.25 | 205.0 | 0.85 |
| Small hospital | fairness | Q-learning (tick discount only) | 1 | 67.2 | fifo | -17.0 ± 4.2 | worse | 3.17 | 204.0 | 0.94 |
| Overloaded | risk_weighted | DQN | 1 | -855.4 | shortest_first | 28.1 ± 33.7 | tie | 22.40 | 231.3 | 4.67 |
| Overloaded | risk_weighted | DQN | 2 | -871.6 | shortest_first | 11.9 ± 29.0 | tie | 22.83 | 235.8 | 4.82 |
| Overloaded | risk_weighted | Q-learning | 1 | -1,302.5 | shortest_first | -419.0 ± 33.1 | worse | 29.96 | 225.6 | 5.00 |
| Overloaded | risk_weighted | Q-learning v2 | 1 | -1,189.8 | shortest_first | -306.3 ± 49.3 | worse | 27.10 | 215.8 | 4.76 |
| Overloaded | risk_weighted | Q-learning (tick discount only) | 1 | -1,499.8 | shortest_first | -616.3 ± 36.9 | worse | 32.46 | 212.2 | 5.28 |
| Overloaded | throughput | DQN | 1 | 286.6 | shortest_first | -0.0 ± 0.7 | tie | 24.92 | 286.6 | 1.13 |
| Overloaded | throughput | Q-learning | 1 | 230.5 | shortest_first | -56.1 ± 0.9 | worse | 28.34 | 230.5 | 5.05 |
| Overloaded | throughput | Q-learning v2 | 1 | 268.8 | shortest_first | -17.8 ± 0.8 | worse | 28.37 | 268.8 | 2.79 |
| Overloaded | throughput | Q-learning (tick discount only) | 1 | 259.7 | shortest_first | -27.0 ± 0.8 | worse | 26.58 | 259.7 | 3.48 |
| Overloaded | fairness | DQN | 1 | -26.9 | shortest_first | -28.5 ± 6.9 | worse | 26.56 | 279.9 | 1.95 |
| Overloaded | fairness | Q-learning | 1 | -326.1 | shortest_first | -327.7 ± 18.1 | worse | 29.84 | 252.6 | 3.25 |
| Overloaded | fairness | Q-learning v2 | 1 | -189.7 | shortest_first | -191.3 ± 16.2 | worse | 22.87 | 268.1 | 2.52 |
| Overloaded | fairness | Q-learning (tick discount only) | 1 | -1,050.4 | shortest_first | -1,052.0 ± 39.4 | worse | 36.22 | 212.5 | 5.04 |
| Large ED | risk_weighted | DQN | 1 | 645.1 | acuity_first | -39.5 ± 27.3 | tie | 5.29 | 413.8 | 1.25 |
| Large ED | risk_weighted | DQN | 2 | 639.8 | acuity_first | -44.8 ± 32.0 | tie | 4.82 | 406.4 | 1.46 |
| Large ED | risk_weighted | Q-learning | 1 | 354.2 | acuity_first | -330.4 ± 43.6 | worse | 9.01 | 393.2 | 1.84 |
| Large ED | risk_weighted | Q-learning v2 | 1 | 568.7 | acuity_first | -115.9 ± 32.8 | worse | 6.30 | 407.8 | 1.27 |
| Large ED | risk_weighted | Q-learning (tick discount only) | 1 | 315.8 | acuity_first | -368.8 ± 40.5 | worse | 9.11 | 387.1 | 2.22 |
| Large ED | throughput | DQN | 1 | 424.3 | shortest_first | -0.0 ± 1.0 | tie | 11.48 | 424.3 | 0.27 |
| Large ED | throughput | Q-learning | 1 | 390.8 | shortest_first | -33.6 ± 1.9 | worse | 8.18 | 390.8 | 2.03 |
| Large ED | throughput | Q-learning v2 | 1 | 417.0 | shortest_first | -7.3 ± 1.1 | worse | 11.37 | 417.0 | 0.84 |
| Large ED | throughput | Q-learning (tick discount only) | 1 | 410.1 | shortest_first | -14.2 ± 1.4 | worse | 7.98 | 410.1 | 1.31 |
| Large ED | fairness | DQN | 1 | 156.8 | fifo | -1.9 ± 3.5 | tie | 8.65 | 418.1 | 0.79 |
| Large ED | fairness | Q-learning | 1 | 17.2 | fifo | -141.5 ± 15.8 | worse | 9.85 | 401.5 | 1.59 |
| Large ED | fairness | Q-learning v2 | 1 | 136.5 | fifo | -22.1 ± 7.6 | worse | 7.49 | 416.4 | 0.86 |
| Large ED | fairness | Q-learning (tick discount only) | 1 | -101.5 | fifo | -260.2 ± 28.0 | worse | 10.48 | 392.2 | 1.77 |
| Large ED + surge | risk_weighted | DQN | 1 | -1,520.4 | shortest_first | -355.6 ± 72.9 | worse | 37.82 | 407.0 | 4.24 |
| Large ED + surge | risk_weighted | DQN | 2 | -1,176.0 | shortest_first | -11.2 ± 73.2 | tie | 32.73 | 421.1 | 4.00 |
| Large ED + surge | risk_weighted | Q-learning | 1 | -2,205.8 | shortest_first | -1,041.0 ± 80.1 | worse | 49.44 | 394.2 | 4.49 |
| Large ED + surge | risk_weighted | Q-learning v2 | 1 | -1,425.8 | shortest_first | -261.0 ± 90.8 | worse | 37.68 | 423.7 | 3.32 |
| Large ED + surge | risk_weighted | Q-learning (tick discount only) | 1 | -2,568.8 | shortest_first | -1,404.1 ± 90.1 | worse | 55.02 | 382.2 | 4.59 |
| Large ED + surge | throughput | DQN | 1 | 516.2 | shortest_first | -6.8 ± 1.1 | worse | 40.60 | 516.2 | 0.80 |
| Large ED + surge | throughput | Q-learning | 1 | 351.8 | shortest_first | -171.2 ± 4.0 | worse | 61.27 | 351.8 | 6.23 |
| Large ED + surge | throughput | Q-learning v2 | 1 | 448.9 | shortest_first | -74.1 ± 2.9 | worse | 41.83 | 448.9 | 3.10 |
| Large ED + surge | throughput | Q-learning (tick discount only) | 1 | 462.6 | shortest_first | -60.3 ± 2.2 | worse | 37.60 | 462.6 | 2.95 |
| Large ED + surge | fairness | DQN | 1 | -279.6 | shortest_first | -199.7 ± 36.1 | worse | 44.25 | 507.0 | 0.93 |
| Large ED + surge | fairness | Q-learning | 1 | -1,815.4 | shortest_first | -1,735.5 ± 93.0 | worse | 46.82 | 411.2 | 3.97 |
| Large ED + surge | fairness | Q-learning v2 | 1 | -1,032.2 | shortest_first | -952.3 ± 84.8 | worse | 35.35 | 462.0 | 2.16 |
| Large ED + surge | fairness | Q-learning (tick discount only) | 1 | -2,185.6 | shortest_first | -2,105.7 ± 108.4 | worse | 56.88 | 384.4 | 4.15 |

## Training and checkpoint selection

| Config | Reward | Model | Seed | Episodes | Final ε | Best checkpoint (episode) | Best val. | Final val. | Collapses | Selection gap |
|---|---|---|---|---|---|---|---|---|---|---|

## Across training seeds

Same settings and test seeds; only the training seed differs. If the seeds' differences vs the best baseline are far apart compared with their ± SE, results depend on the training run.

| Config | Reward | Model | Best baseline | Each seed: difference (verdict) | Mean difference | Seed spread |
|---|---|---|---|---|---|---|
| Tiny | risk_weighted | DQN | acuity_strict | s1: -8.2 ± 4.2 (tie); s2: -3.1 ± 3.3 (tie) | -5.6 | 5.1 |
| Overloaded | risk_weighted | DQN | shortest_first | s1: +28.1 ± 33.7 (tie); s2: +11.9 ± 29.0 (tie) | +20.0 | 16.1 |
| Large ED | risk_weighted | DQN | acuity_first | s1: -39.5 ± 27.3 (tie); s2: -44.8 ± 32.0 (tie) | -42.2 | 5.3 |
| Large ED + surge | risk_weighted | DQN | shortest_first | s1: -355.6 ± 72.9 (worse); s2: -11.2 ± 73.2 (tie) | -183.4 | 344.4 |

## Method vs method (same test seeds)

Difference = first minus second; verdict is for the first method.

### DQN vs Q-learning

| Config | Reward | Seed | Difference | Verdict | First wins |
|---|---|---|---|---|---|
| Tiny | risk_weighted | 1 | 11.3 ± 4.8 | better | 282/500 |
| Tiny | throughput | 1 | 1.4 ± 0.3 | better | 277/500 |
| Tiny | fairness | 1 | 0.5 ± 0.6 | tie | 247/500 |
| Small hospital | risk_weighted | 1 | 18.0 ± 9.1 | tie | 272/500 |
| Small hospital | throughput | 1 | -1.4 ± 0.7 | tie | 227/500 |
| Small hospital | fairness | 1 | 7.5 ± 1.9 | better | 282/500 |
| Overloaded | risk_weighted | 1 | 447.1 ± 38.4 | better | 353/500 |
| Overloaded | throughput | 1 | 56.1 ± 0.9 | better | 499/500 |
| Overloaded | fairness | 1 | 299.2 ± 19.1 | better | 414/500 |
| Large ED | risk_weighted | 1 | 290.8 ± 38.2 | better | 307/500 |
| Large ED | throughput | 1 | 33.6 ± 1.8 | better | 406/500 |
| Large ED | fairness | 1 | 139.6 ± 16.4 | better | 331/500 |
| Large ED + surge | risk_weighted | 1 | 685.4 ± 66.8 | better | 364/500 |
| Large ED + surge | throughput | 1 | 164.4 ± 4.0 | better | 499/500 |
| Large ED + surge | fairness | 1 | 1,535.8 ± 83.2 | better | 412/500 |

### DQN vs Q-learning v2

| Config | Reward | Seed | Difference | Verdict | First wins |
|---|---|---|---|---|---|
| Tiny | risk_weighted | 1 | 6.3 ± 4.6 | tie | 259/500 |
| Tiny | throughput | 1 | 1.1 ± 0.3 | better | 266/500 |
| Tiny | fairness | 1 | 0.4 ± 0.6 | tie | 245/500 |
| Small hospital | risk_weighted | 1 | 6.2 ± 8.3 | tie | 260/500 |
| Small hospital | throughput | 1 | -1.4 ± 0.7 | worse | 221/500 |
| Small hospital | fairness | 1 | 9.2 ± 2.7 | better | 278/500 |
| Overloaded | risk_weighted | 1 | 334.4 ± 55.6 | better | 288/500 |
| Overloaded | throughput | 1 | 17.8 ± 0.7 | better | 432/500 |
| Overloaded | fairness | 1 | 162.8 ± 17.6 | better | 307/500 |
| Large ED | risk_weighted | 1 | 76.3 ± 25.4 | better | 260/500 |
| Large ED | throughput | 1 | 7.3 ± 1.0 | better | 308/500 |
| Large ED | fairness | 1 | 20.3 ± 8.4 | better | 257/500 |
| Large ED + surge | risk_weighted | 1 | -94.6 ± 71.1 | tie | 216/500 |
| Large ED + surge | throughput | 1 | 67.3 ± 2.8 | better | 448/500 |
| Large ED + surge | fairness | 1 | 752.6 ± 72.5 | better | 272/500 |

### DQN vs Q-learning (tick discount only)

| Config | Reward | Seed | Difference | Verdict | First wins |
|---|---|---|---|---|---|
| Tiny | risk_weighted | 1 | 6.4 ± 4.4 | tie | 274/500 |
| Tiny | throughput | 1 | 1.3 ± 0.3 | better | 279/500 |
| Tiny | fairness | 1 | -0.5 ± 0.6 | tie | 232/500 |
| Small hospital | risk_weighted | 1 | 14.9 ± 10.0 | tie | 255/500 |
| Small hospital | throughput | 1 | -1.9 ± 0.8 | worse | 221/500 |
| Small hospital | fairness | 1 | 18.0 ± 4.3 | better | 264/500 |
| Overloaded | risk_weighted | 1 | 644.3 ± 44.2 | better | 392/500 |
| Overloaded | throughput | 1 | 26.9 ± 0.8 | better | 460/500 |
| Overloaded | fairness | 1 | 1,023.5 ± 40.7 | better | 456/500 |
| Large ED | risk_weighted | 1 | 329.3 ± 35.3 | better | 332/500 |
| Large ED | throughput | 1 | 14.2 ± 1.3 | better | 344/500 |
| Large ED | fairness | 1 | 258.3 ± 28.8 | better | 328/500 |
| Large ED + surge | risk_weighted | 1 | 1,048.4 ± 74.8 | better | 387/500 |
| Large ED + surge | throughput | 1 | 53.6 ± 2.1 | better | 443/500 |
| Large ED + surge | fairness | 1 | 1,906.0 ± 96.4 | better | 424/500 |

### Q-learning v2 vs Q-learning

| Config | Reward | Seed | Difference | Verdict | First wins |
|---|---|---|---|---|---|
| Tiny | risk_weighted | 1 | 5.0 ± 4.8 | tie | 271/500 |
| Tiny | throughput | 1 | 0.3 ± 0.3 | tie | 225/500 |
| Tiny | fairness | 1 | 0.1 ± 0.7 | tie | 252/500 |
| Small hospital | risk_weighted | 1 | 11.8 ± 9.0 | tie | 255/500 |
| Small hospital | throughput | 1 | 0.0 ± 0.7 | tie | 261/500 |
| Small hospital | fairness | 1 | -1.7 ± 3.2 | tie | 244/500 |
| Overloaded | risk_weighted | 1 | 112.7 ± 56.6 | tie | 301/500 |
| Overloaded | throughput | 1 | 38.3 ± 0.9 | better | 486/500 |
| Overloaded | fairness | 1 | 136.4 ± 22.1 | better | 342/500 |
| Large ED | risk_weighted | 1 | 214.5 ± 35.2 | better | 290/500 |
| Large ED | throughput | 1 | 26.3 ± 1.7 | better | 363/500 |
| Large ED | fairness | 1 | 119.3 ± 15.5 | better | 326/500 |
| Large ED + surge | risk_weighted | 1 | 780.0 ± 68.4 | better | 370/500 |
| Large ED + surge | throughput | 1 | 97.1 ± 2.4 | better | 494/500 |
| Large ED + surge | fairness | 1 | 783.2 ± 59.0 | better | 401/500 |

### Q-learning v2 vs Q-learning (tick discount only)

| Config | Reward | Seed | Difference | Verdict | First wins |
|---|---|---|---|---|---|
| Tiny | risk_weighted | 1 | 0.0 ± 4.5 | tie | 260/500 |
| Tiny | throughput | 1 | 0.2 ± 0.3 | tie | 228/500 |
| Tiny | fairness | 1 | -0.9 ± 0.6 | tie | 240/500 |
| Small hospital | risk_weighted | 1 | 8.7 ± 9.8 | tie | 254/500 |
| Small hospital | throughput | 1 | -0.5 ± 0.7 | tie | 244/500 |
| Small hospital | fairness | 1 | 8.8 ± 4.9 | tie | 233/500 |
| Overloaded | risk_weighted | 1 | 309.9 ± 55.2 | better | 333/500 |
| Overloaded | throughput | 1 | 9.2 ± 0.8 | better | 333/500 |
| Overloaded | fairness | 1 | 860.7 ± 40.7 | better | 435/500 |
| Large ED | risk_weighted | 1 | 253.0 ± 35.6 | better | 304/500 |
| Large ED | throughput | 1 | 6.9 ± 1.3 | better | 287/500 |
| Large ED | fairness | 1 | 238.1 ± 27.4 | better | 320/500 |
| Large ED + surge | risk_weighted | 1 | 1,143.0 ± 80.4 | better | 408/500 |
| Large ED + surge | throughput | 1 | -13.7 ± 1.7 | worse | 184/500 |
| Large ED + surge | fairness | 1 | 1,153.4 ± 71.9 | better | 420/500 |

### Q-learning (tick discount only) vs Q-learning

| Config | Reward | Seed | Difference | Verdict | First wins |
|---|---|---|---|---|---|
| Tiny | risk_weighted | 1 | 4.9 ± 4.6 | tie | 266/500 |
| Tiny | throughput | 1 | 0.1 ± 0.3 | tie | 238/500 |
| Tiny | fairness | 1 | 1.0 ± 0.7 | tie | 251/500 |
| Small hospital | risk_weighted | 1 | 3.1 ± 9.9 | tie | 256/500 |
| Small hospital | throughput | 1 | 0.5 ± 0.7 | tie | 259/500 |
| Small hospital | fairness | 1 | -10.5 ± 4.5 | worse | 249/500 |
| Overloaded | risk_weighted | 1 | -197.2 ± 40.6 | worse | 204/500 |
| Overloaded | throughput | 1 | 29.1 ± 0.9 | better | 463/500 |
| Overloaded | fairness | 1 | -724.3 ± 42.6 | worse | 121/500 |
| Large ED | risk_weighted | 1 | -38.5 ± 41.2 | tie | 240/500 |
| Large ED | throughput | 1 | 19.4 ± 1.6 | better | 344/500 |
| Large ED | fairness | 1 | -118.7 ± 28.1 | worse | 248/500 |
| Large ED + surge | risk_weighted | 1 | -363.0 ± 70.8 | worse | 207/500 |
| Large ED + surge | throughput | 1 | 110.9 ± 2.7 | better | 494/500 |
| Large ED + surge | fairness | 1 | -370.2 ± 67.3 | worse | 206/500 |


## Each model vs every baseline

| Config | Reward | Model | Seed | Baseline | Difference | Verdict | Model deaths | Baseline deaths |
|---|---|---|---|---|---|---|---|---|
| Tiny | risk_weighted | DQN | 1 | random | 45.0 ± 4.9 | better | 1.07 | 1.84 |
| Tiny | risk_weighted | DQN | 1 | fifo | 27.1 ± 4.6 | better | 1.07 | 1.63 |
| Tiny | risk_weighted | DQN | 1 | acuity_first | 0.2 ± 4.1 | tie | 1.07 | 1.12 |
| Tiny | risk_weighted | DQN | 1 | acuity_strict | -8.2 ± 4.2 | tie | 1.07 | 0.84 |
| Tiny | risk_weighted | DQN | 1 | shortest_first | 54.1 ± 4.6 | better | 1.07 | 2.19 |
| Tiny | risk_weighted | DQN | 2 | random | 50.1 ± 4.7 | better | 0.96 | 1.84 |
| Tiny | risk_weighted | DQN | 2 | fifo | 32.2 ± 4.2 | better | 0.96 | 1.63 |
| Tiny | risk_weighted | DQN | 2 | acuity_first | 5.2 ± 3.4 | tie | 0.96 | 1.12 |
| Tiny | risk_weighted | DQN | 2 | acuity_strict | -3.1 ± 3.3 | tie | 0.96 | 0.84 |
| Tiny | risk_weighted | DQN | 2 | shortest_first | 59.2 ± 4.7 | better | 0.96 | 2.19 |
| Tiny | risk_weighted | Q-learning | 1 | random | 33.7 ± 5.0 | better | 1.17 | 1.84 |
| Tiny | risk_weighted | Q-learning | 1 | fifo | 15.8 ± 4.8 | better | 1.17 | 1.63 |
| Tiny | risk_weighted | Q-learning | 1 | acuity_first | -11.1 ± 4.4 | worse | 1.17 | 1.12 |
| Tiny | risk_weighted | Q-learning | 1 | acuity_strict | -19.5 ± 4.3 | worse | 1.17 | 0.84 |
| Tiny | risk_weighted | Q-learning | 1 | shortest_first | 42.8 ± 5.1 | better | 1.17 | 2.19 |
| Tiny | risk_weighted | Q-learning v2 | 1 | random | 38.7 ± 5.3 | better | 1.10 | 1.84 |
| Tiny | risk_weighted | Q-learning v2 | 1 | fifo | 20.8 ± 4.7 | better | 1.10 | 1.63 |
| Tiny | risk_weighted | Q-learning v2 | 1 | acuity_first | -6.2 ± 4.4 | tie | 1.10 | 1.12 |
| Tiny | risk_weighted | Q-learning v2 | 1 | acuity_strict | -14.5 ± 4.3 | worse | 1.10 | 0.84 |
| Tiny | risk_weighted | Q-learning v2 | 1 | shortest_first | 47.7 ± 4.9 | better | 1.10 | 2.19 |
| Tiny | risk_weighted | Q-learning (tick discount only) | 1 | random | 38.7 ± 4.6 | better | 1.12 | 1.84 |
| Tiny | risk_weighted | Q-learning (tick discount only) | 1 | fifo | 20.8 ± 4.4 | better | 1.12 | 1.63 |
| Tiny | risk_weighted | Q-learning (tick discount only) | 1 | acuity_first | -6.2 ± 4.2 | tie | 1.12 | 1.12 |
| Tiny | risk_weighted | Q-learning (tick discount only) | 1 | acuity_strict | -14.6 ± 4.2 | worse | 1.12 | 0.84 |
| Tiny | risk_weighted | Q-learning (tick discount only) | 1 | shortest_first | 47.7 ± 4.7 | better | 1.12 | 2.19 |
| Tiny | throughput | DQN | 1 | random | 3.2 ± 0.3 | better | 2.09 | 1.84 |
| Tiny | throughput | DQN | 1 | fifo | 0.8 ± 0.3 | better | 2.09 | 1.63 |
| Tiny | throughput | DQN | 1 | acuity_first | 2.2 ± 0.3 | better | 2.09 | 1.12 |
| Tiny | throughput | DQN | 1 | acuity_strict | 4.8 ± 0.3 | better | 2.09 | 0.84 |
| Tiny | throughput | DQN | 1 | shortest_first | -0.9 ± 0.3 | worse | 2.09 | 2.19 |
| Tiny | throughput | Q-learning | 1 | random | 1.8 ± 0.3 | better | 1.63 | 1.84 |
| Tiny | throughput | Q-learning | 1 | fifo | -0.6 ± 0.3 | worse | 1.63 | 1.63 |
| Tiny | throughput | Q-learning | 1 | acuity_first | 0.8 ± 0.3 | better | 1.63 | 1.12 |
| Tiny | throughput | Q-learning | 1 | acuity_strict | 3.4 ± 0.3 | better | 1.63 | 0.84 |
| Tiny | throughput | Q-learning | 1 | shortest_first | -2.3 ± 0.3 | worse | 1.63 | 2.19 |
| Tiny | throughput | Q-learning v2 | 1 | random | 2.1 ± 0.3 | better | 1.43 | 1.84 |
| Tiny | throughput | Q-learning v2 | 1 | fifo | -0.3 ± 0.3 | tie | 1.43 | 1.63 |
| Tiny | throughput | Q-learning v2 | 1 | acuity_first | 1.1 ± 0.3 | better | 1.43 | 1.12 |
| Tiny | throughput | Q-learning v2 | 1 | acuity_strict | 3.7 ± 0.3 | better | 1.43 | 0.84 |
| Tiny | throughput | Q-learning v2 | 1 | shortest_first | -2.0 ± 0.3 | worse | 1.43 | 2.19 |
| Tiny | throughput | Q-learning (tick discount only) | 1 | random | 1.9 ± 0.3 | better | 1.61 | 1.84 |
| Tiny | throughput | Q-learning (tick discount only) | 1 | fifo | -0.5 ± 0.3 | tie | 1.61 | 1.63 |
| Tiny | throughput | Q-learning (tick discount only) | 1 | acuity_first | 0.9 ± 0.3 | better | 1.61 | 1.12 |
| Tiny | throughput | Q-learning (tick discount only) | 1 | acuity_strict | 3.5 ± 0.3 | better | 1.61 | 0.84 |
| Tiny | throughput | Q-learning (tick discount only) | 1 | shortest_first | -2.2 ± 0.3 | worse | 1.61 | 2.19 |
| Tiny | fairness | DQN | 1 | random | 3.2 ± 0.6 | better | 1.40 | 1.84 |
| Tiny | fairness | DQN | 1 | fifo | -0.2 ± 0.5 | tie | 1.40 | 1.63 |
| Tiny | fairness | DQN | 1 | acuity_first | -0.9 ± 0.5 | tie | 1.40 | 1.12 |
| Tiny | fairness | DQN | 1 | acuity_strict | 1.1 ± 0.6 | tie | 1.40 | 0.84 |
| Tiny | fairness | DQN | 1 | shortest_first | 0.9 ± 0.5 | tie | 1.40 | 2.19 |
| Tiny | fairness | Q-learning | 1 | random | 2.7 ± 0.7 | better | 1.09 | 1.84 |
| Tiny | fairness | Q-learning | 1 | fifo | -0.7 ± 0.6 | tie | 1.09 | 1.63 |
| Tiny | fairness | Q-learning | 1 | acuity_first | -1.4 ± 0.6 | worse | 1.09 | 1.12 |
| Tiny | fairness | Q-learning | 1 | acuity_strict | 0.6 ± 0.7 | tie | 1.09 | 0.84 |
| Tiny | fairness | Q-learning | 1 | shortest_first | 0.4 ± 0.6 | tie | 1.09 | 2.19 |
| Tiny | fairness | Q-learning v2 | 1 | random | 2.8 ± 0.6 | better | 1.25 | 1.84 |
| Tiny | fairness | Q-learning v2 | 1 | fifo | -0.5 ± 0.6 | tie | 1.25 | 1.63 |
| Tiny | fairness | Q-learning v2 | 1 | acuity_first | -1.3 ± 0.6 | worse | 1.25 | 1.12 |
| Tiny | fairness | Q-learning v2 | 1 | acuity_strict | 0.7 ± 0.6 | tie | 1.25 | 0.84 |
| Tiny | fairness | Q-learning v2 | 1 | shortest_first | 0.6 ± 0.6 | tie | 1.25 | 2.19 |
| Tiny | fairness | Q-learning (tick discount only) | 1 | random | 3.7 ± 0.7 | better | 1.11 | 1.84 |
| Tiny | fairness | Q-learning (tick discount only) | 1 | fifo | 0.3 ± 0.6 | tie | 1.11 | 1.63 |
| Tiny | fairness | Q-learning (tick discount only) | 1 | acuity_first | -0.4 ± 0.6 | tie | 1.11 | 1.12 |
| Tiny | fairness | Q-learning (tick discount only) | 1 | acuity_strict | 1.6 ± 0.6 | better | 1.11 | 0.84 |
| Tiny | fairness | Q-learning (tick discount only) | 1 | shortest_first | 1.4 ± 0.6 | better | 1.11 | 2.19 |
| Small hospital | risk_weighted | DQN | 1 | random | 197.2 ± 9.0 | better | 2.46 | 6.00 |
| Small hospital | risk_weighted | DQN | 1 | fifo | 55.9 ± 8.1 | better | 2.46 | 3.77 |
| Small hospital | risk_weighted | DQN | 1 | acuity_first | -16.7 ± 9.1 | tie | 2.46 | 2.36 |
| Small hospital | risk_weighted | DQN | 1 | acuity_strict | -12.3 ± 15.1 | tie | 2.46 | 2.16 |
| Small hospital | risk_weighted | DQN | 1 | shortest_first | 160.4 ± 9.2 | better | 2.46 | 5.64 |
| Small hospital | risk_weighted | Q-learning | 1 | random | 179.3 ± 9.8 | better | 2.86 | 6.00 |
| Small hospital | risk_weighted | Q-learning | 1 | fifo | 38.0 ± 8.9 | better | 2.86 | 3.77 |
| Small hospital | risk_weighted | Q-learning | 1 | acuity_first | -34.7 ± 8.7 | worse | 2.86 | 2.36 |
| Small hospital | risk_weighted | Q-learning | 1 | acuity_strict | -30.3 ± 15.5 | tie | 2.86 | 2.16 |
| Small hospital | risk_weighted | Q-learning | 1 | shortest_first | 142.4 ± 9.9 | better | 2.86 | 5.64 |
| Small hospital | risk_weighted | Q-learning v2 | 1 | random | 191.1 ± 9.6 | better | 2.71 | 6.00 |
| Small hospital | risk_weighted | Q-learning v2 | 1 | fifo | 49.7 ± 8.3 | better | 2.71 | 3.77 |
| Small hospital | risk_weighted | Q-learning v2 | 1 | acuity_first | -22.9 ± 8.9 | worse | 2.71 | 2.36 |
| Small hospital | risk_weighted | Q-learning v2 | 1 | acuity_strict | -18.5 ± 15.3 | tie | 2.71 | 2.16 |
| Small hospital | risk_weighted | Q-learning v2 | 1 | shortest_first | 154.2 ± 9.6 | better | 2.71 | 5.64 |
| Small hospital | risk_weighted | Q-learning (tick discount only) | 1 | random | 182.3 ± 10.7 | better | 2.74 | 6.00 |
| Small hospital | risk_weighted | Q-learning (tick discount only) | 1 | fifo | 41.0 ± 9.7 | better | 2.74 | 3.77 |
| Small hospital | risk_weighted | Q-learning (tick discount only) | 1 | acuity_first | -31.6 ± 10.3 | worse | 2.74 | 2.36 |
| Small hospital | risk_weighted | Q-learning (tick discount only) | 1 | acuity_strict | -27.2 ± 16.0 | tie | 2.74 | 2.16 |
| Small hospital | risk_weighted | Q-learning (tick discount only) | 1 | shortest_first | 145.5 ± 10.4 | better | 2.74 | 5.64 |
| Small hospital | throughput | DQN | 1 | random | 0.7 ± 0.7 | tie | 5.84 | 6.00 |
| Small hospital | throughput | DQN | 1 | fifo | -3.1 ± 0.7 | worse | 5.84 | 3.77 |
| Small hospital | throughput | DQN | 1 | acuity_first | -2.0 ± 0.8 | worse | 5.84 | 2.36 |
| Small hospital | throughput | DQN | 1 | acuity_strict | 0.8 ± 1.0 | tie | 5.84 | 2.16 |
| Small hospital | throughput | DQN | 1 | shortest_first | -2.8 ± 0.8 | worse | 5.84 | 5.64 |
| Small hospital | throughput | Q-learning | 1 | random | 2.2 ± 0.7 | better | 3.40 | 6.00 |
| Small hospital | throughput | Q-learning | 1 | fifo | -1.7 ± 0.7 | worse | 3.40 | 3.77 |
| Small hospital | throughput | Q-learning | 1 | acuity_first | -0.5 ± 0.8 | tie | 3.40 | 2.36 |
| Small hospital | throughput | Q-learning | 1 | acuity_strict | 2.2 ± 0.9 | better | 3.40 | 2.16 |
| Small hospital | throughput | Q-learning | 1 | shortest_first | -1.3 ± 0.7 | worse | 3.40 | 5.64 |
| Small hospital | throughput | Q-learning v2 | 1 | random | 2.2 ± 0.7 | better | 5.40 | 6.00 |
| Small hospital | throughput | Q-learning v2 | 1 | fifo | -1.7 ± 0.7 | worse | 5.40 | 3.77 |
| Small hospital | throughput | Q-learning v2 | 1 | acuity_first | -0.5 ± 0.7 | tie | 5.40 | 2.36 |
| Small hospital | throughput | Q-learning v2 | 1 | acuity_strict | 2.2 ± 0.9 | better | 5.40 | 2.16 |
| Small hospital | throughput | Q-learning v2 | 1 | shortest_first | -1.3 ± 0.6 | worse | 5.40 | 5.64 |
| Small hospital | throughput | Q-learning (tick discount only) | 1 | random | 2.7 ± 0.7 | better | 3.04 | 6.00 |
| Small hospital | throughput | Q-learning (tick discount only) | 1 | fifo | -1.2 ± 0.7 | tie | 3.04 | 3.77 |
| Small hospital | throughput | Q-learning (tick discount only) | 1 | acuity_first | -0.0 ± 0.7 | tie | 3.04 | 2.36 |
| Small hospital | throughput | Q-learning (tick discount only) | 1 | acuity_strict | 2.7 ± 0.9 | better | 3.04 | 2.16 |
| Small hospital | throughput | Q-learning (tick discount only) | 1 | shortest_first | -0.8 ± 0.7 | tie | 3.04 | 5.64 |
| Small hospital | fairness | DQN | 1 | random | 15.2 ± 1.0 | better | 3.26 | 6.00 |
| Small hospital | fairness | DQN | 1 | fifo | 1.0 ± 0.9 | tie | 3.26 | 3.77 |
| Small hospital | fairness | DQN | 1 | acuity_first | 18.1 ± 5.3 | better | 3.26 | 2.36 |
| Small hospital | fairness | DQN | 1 | acuity_strict | 53.9 ± 13.7 | better | 3.26 | 2.16 |
| Small hospital | fairness | DQN | 1 | shortest_first | 10.4 ± 0.9 | better | 3.26 | 5.64 |
| Small hospital | fairness | Q-learning | 1 | random | 7.7 ± 1.9 | better | 3.18 | 6.00 |
| Small hospital | fairness | Q-learning | 1 | fifo | -6.5 ± 1.8 | worse | 3.18 | 3.77 |
| Small hospital | fairness | Q-learning | 1 | acuity_first | 10.6 ± 5.6 | tie | 3.18 | 2.36 |
| Small hospital | fairness | Q-learning | 1 | acuity_strict | 46.4 ± 13.8 | better | 3.18 | 2.16 |
| Small hospital | fairness | Q-learning | 1 | shortest_first | 2.9 ± 1.9 | tie | 3.18 | 5.64 |
| Small hospital | fairness | Q-learning v2 | 1 | random | 6.0 ± 2.7 | better | 3.25 | 6.00 |
| Small hospital | fairness | Q-learning v2 | 1 | fifo | -8.2 ± 2.7 | worse | 3.25 | 3.77 |
| Small hospital | fairness | Q-learning v2 | 1 | acuity_first | 8.8 ± 5.9 | tie | 3.25 | 2.36 |
| Small hospital | fairness | Q-learning v2 | 1 | acuity_strict | 44.7 ± 14.0 | better | 3.25 | 2.16 |
| Small hospital | fairness | Q-learning v2 | 1 | shortest_first | 1.2 ± 2.7 | tie | 3.25 | 5.64 |
| Small hospital | fairness | Q-learning (tick discount only) | 1 | random | -2.8 ± 4.2 | tie | 3.17 | 6.00 |
| Small hospital | fairness | Q-learning (tick discount only) | 1 | fifo | -17.0 ± 4.2 | worse | 3.17 | 3.77 |
| Small hospital | fairness | Q-learning (tick discount only) | 1 | acuity_first | 0.1 ± 6.8 | tie | 3.17 | 2.36 |
| Small hospital | fairness | Q-learning (tick discount only) | 1 | acuity_strict | 35.9 ± 14.4 | better | 3.17 | 2.16 |
| Small hospital | fairness | Q-learning (tick discount only) | 1 | shortest_first | -7.6 ± 4.2 | tie | 3.17 | 5.64 |
| Overloaded | risk_weighted | DQN | 1 | random | 207.4 ± 40.0 | better | 22.40 | 27.39 |
| Overloaded | risk_weighted | DQN | 1 | fifo | 167.0 ± 38.2 | better | 22.40 | 27.22 |
| Overloaded | risk_weighted | DQN | 1 | acuity_first | 1,059.9 ± 78.6 | better | 22.40 | 36.94 |
| Overloaded | risk_weighted | DQN | 1 | acuity_strict | 2,418.4 ± 99.0 | better | 22.40 | 58.21 |
| Overloaded | risk_weighted | DQN | 1 | shortest_first | 28.1 ± 33.7 | tie | 22.40 | 27.19 |
| Overloaded | risk_weighted | DQN | 2 | random | 191.3 ± 33.8 | better | 22.83 | 27.39 |
| Overloaded | risk_weighted | DQN | 2 | fifo | 150.9 ± 33.6 | better | 22.83 | 27.22 |
| Overloaded | risk_weighted | DQN | 2 | acuity_first | 1,043.8 ± 80.3 | better | 22.83 | 36.94 |
| Overloaded | risk_weighted | DQN | 2 | acuity_strict | 2,402.3 ± 97.1 | better | 22.83 | 58.21 |
| Overloaded | risk_weighted | DQN | 2 | shortest_first | 11.9 ± 29.0 | tie | 22.83 | 27.19 |
| Overloaded | risk_weighted | Q-learning | 1 | random | -239.7 ± 37.8 | worse | 29.96 | 27.39 |
| Overloaded | risk_weighted | Q-learning | 1 | fifo | -280.1 ± 38.1 | worse | 29.96 | 27.22 |
| Overloaded | risk_weighted | Q-learning | 1 | acuity_first | 612.9 ± 78.9 | better | 29.96 | 36.94 |
| Overloaded | risk_weighted | Q-learning | 1 | acuity_strict | 1,971.3 ± 96.2 | better | 29.96 | 58.21 |
| Overloaded | risk_weighted | Q-learning | 1 | shortest_first | -419.0 ± 33.1 | worse | 29.96 | 27.19 |
| Overloaded | risk_weighted | Q-learning v2 | 1 | random | -127.0 ± 54.3 | worse | 27.10 | 27.39 |
| Overloaded | risk_weighted | Q-learning v2 | 1 | fifo | -167.3 ± 52.3 | worse | 27.10 | 27.22 |
| Overloaded | risk_weighted | Q-learning v2 | 1 | acuity_first | 725.6 ± 86.7 | better | 27.10 | 36.94 |
| Overloaded | risk_weighted | Q-learning v2 | 1 | acuity_strict | 2,084.0 ± 104.2 | better | 27.10 | 58.21 |
| Overloaded | risk_weighted | Q-learning v2 | 1 | shortest_first | -306.3 ± 49.3 | worse | 27.10 | 27.19 |
| Overloaded | risk_weighted | Q-learning (tick discount only) | 1 | random | -436.9 ± 42.6 | worse | 32.46 | 27.39 |
| Overloaded | risk_weighted | Q-learning (tick discount only) | 1 | fifo | -477.3 ± 41.1 | worse | 32.46 | 27.22 |
| Overloaded | risk_weighted | Q-learning (tick discount only) | 1 | acuity_first | 415.6 ± 80.9 | better | 32.46 | 36.94 |
| Overloaded | risk_weighted | Q-learning (tick discount only) | 1 | acuity_strict | 1,774.1 ± 100.1 | better | 32.46 | 58.21 |
| Overloaded | risk_weighted | Q-learning (tick discount only) | 1 | shortest_first | -616.3 ± 36.9 | worse | 32.46 | 27.19 |
| Overloaded | throughput | DQN | 1 | random | 39.2 ± 1.2 | better | 24.92 | 27.39 |
| Overloaded | throughput | DQN | 1 | fifo | 31.8 ± 1.0 | better | 24.92 | 27.22 |
| Overloaded | throughput | DQN | 1 | acuity_first | 106.0 ± 2.1 | better | 24.92 | 36.94 |
| Overloaded | throughput | DQN | 1 | acuity_strict | 142.7 ± 2.1 | better | 24.92 | 58.21 |
| Overloaded | throughput | DQN | 1 | shortest_first | -0.0 ± 0.7 | tie | 24.92 | 27.19 |
| Overloaded | throughput | Q-learning | 1 | random | -16.9 ± 1.2 | worse | 28.34 | 27.39 |
| Overloaded | throughput | Q-learning | 1 | fifo | -24.3 ± 1.0 | worse | 28.34 | 27.22 |
| Overloaded | throughput | Q-learning | 1 | acuity_first | 49.9 ± 2.1 | better | 28.34 | 36.94 |
| Overloaded | throughput | Q-learning | 1 | acuity_strict | 86.7 ± 2.2 | better | 28.34 | 58.21 |
| Overloaded | throughput | Q-learning | 1 | shortest_first | -56.1 ± 0.9 | worse | 28.34 | 27.19 |
| Overloaded | throughput | Q-learning v2 | 1 | random | 21.4 ± 1.2 | better | 28.37 | 27.39 |
| Overloaded | throughput | Q-learning v2 | 1 | fifo | 14.0 ± 1.0 | better | 28.37 | 27.22 |
| Overloaded | throughput | Q-learning v2 | 1 | acuity_first | 88.2 ± 2.1 | better | 28.37 | 36.94 |
| Overloaded | throughput | Q-learning v2 | 1 | acuity_strict | 125.0 ± 2.2 | better | 28.37 | 58.21 |
| Overloaded | throughput | Q-learning v2 | 1 | shortest_first | -17.8 ± 0.8 | worse | 28.37 | 27.19 |
| Overloaded | throughput | Q-learning (tick discount only) | 1 | random | 12.3 ± 1.1 | better | 26.58 | 27.39 |
| Overloaded | throughput | Q-learning (tick discount only) | 1 | fifo | 4.8 ± 1.0 | better | 26.58 | 27.22 |
| Overloaded | throughput | Q-learning (tick discount only) | 1 | acuity_first | 79.0 ± 2.0 | better | 26.58 | 36.94 |
| Overloaded | throughput | Q-learning (tick discount only) | 1 | acuity_strict | 115.8 ± 2.2 | better | 26.58 | 58.21 |
| Overloaded | throughput | Q-learning (tick discount only) | 1 | shortest_first | -27.0 ± 0.8 | worse | 26.58 | 27.19 |
| Overloaded | fairness | DQN | 1 | random | 428.6 ± 27.6 | better | 26.56 | 27.39 |
| Overloaded | fairness | DQN | 1 | fifo | 249.1 ± 19.1 | better | 26.56 | 27.22 |
| Overloaded | fairness | DQN | 1 | acuity_first | 2,132.4 ± 63.7 | better | 26.56 | 36.94 |
| Overloaded | fairness | DQN | 1 | acuity_strict | 3,152.5 ± 75.0 | better | 26.56 | 58.21 |
| Overloaded | fairness | DQN | 1 | shortest_first | -28.5 ± 6.9 | worse | 26.56 | 27.19 |
| Overloaded | fairness | Q-learning | 1 | random | 129.5 ± 31.7 | better | 29.84 | 27.39 |
| Overloaded | fairness | Q-learning | 1 | fifo | -50.1 ± 24.3 | worse | 29.84 | 27.22 |
| Overloaded | fairness | Q-learning | 1 | acuity_first | 1,833.2 ± 64.0 | better | 29.84 | 36.94 |
| Overloaded | fairness | Q-learning | 1 | acuity_strict | 2,853.3 ± 75.5 | better | 29.84 | 58.21 |
| Overloaded | fairness | Q-learning | 1 | shortest_first | -327.7 ± 18.1 | worse | 29.84 | 27.19 |
| Overloaded | fairness | Q-learning v2 | 1 | random | 265.8 ± 30.9 | better | 22.87 | 27.39 |
| Overloaded | fairness | Q-learning v2 | 1 | fifo | 86.3 ± 23.3 | better | 22.87 | 27.22 |
| Overloaded | fairness | Q-learning v2 | 1 | acuity_first | 1,969.6 ± 64.0 | better | 22.87 | 36.94 |
| Overloaded | fairness | Q-learning v2 | 1 | acuity_strict | 2,989.7 ± 74.1 | better | 22.87 | 58.21 |
| Overloaded | fairness | Q-learning v2 | 1 | shortest_first | -191.3 ± 16.2 | worse | 22.87 | 27.19 |
| Overloaded | fairness | Q-learning (tick discount only) | 1 | random | -594.9 ± 47.1 | worse | 36.22 | 27.39 |
| Overloaded | fairness | Q-learning (tick discount only) | 1 | fifo | -774.4 ± 42.3 | worse | 36.22 | 27.22 |
| Overloaded | fairness | Q-learning (tick discount only) | 1 | acuity_first | 1,108.9 ± 71.6 | better | 36.22 | 36.94 |
| Overloaded | fairness | Q-learning (tick discount only) | 1 | acuity_strict | 2,128.9 ± 78.8 | better | 36.22 | 58.21 |
| Overloaded | fairness | Q-learning (tick discount only) | 1 | shortest_first | -1,052.0 ± 39.4 | worse | 36.22 | 27.19 |
| Large ED | risk_weighted | DQN | 1 | random | 450.6 ± 15.9 | better | 5.29 | 13.50 |
| Large ED | risk_weighted | DQN | 1 | fifo | 168.5 ± 17.2 | better | 5.29 | 8.99 |
| Large ED | risk_weighted | DQN | 1 | acuity_first | -39.5 ± 27.3 | tie | 5.29 | 4.51 |
| Large ED | risk_weighted | DQN | 1 | acuity_strict | 217.5 ± 60.5 | better | 5.29 | 7.80 |
| Large ED | risk_weighted | DQN | 1 | shortest_first | 349.1 ± 16.4 | better | 5.29 | 12.47 |
| Large ED | risk_weighted | DQN | 2 | random | 445.3 ± 26.4 | better | 4.82 | 13.50 |
| Large ED | risk_weighted | DQN | 2 | fifo | 163.2 ± 26.1 | better | 4.82 | 8.99 |
| Large ED | risk_weighted | DQN | 2 | acuity_first | -44.8 ± 32.0 | tie | 4.82 | 4.51 |
| Large ED | risk_weighted | DQN | 2 | acuity_strict | 212.3 ± 59.3 | better | 4.82 | 7.80 |
| Large ED | risk_weighted | DQN | 2 | shortest_first | 343.8 ± 25.8 | better | 4.82 | 12.47 |
| Large ED | risk_weighted | Q-learning | 1 | random | 159.7 ± 37.5 | better | 9.01 | 13.50 |
| Large ED | risk_weighted | Q-learning | 1 | fifo | -122.3 ± 37.3 | worse | 9.01 | 8.99 |
| Large ED | risk_weighted | Q-learning | 1 | acuity_first | -330.4 ± 43.6 | worse | 9.01 | 4.51 |
| Large ED | risk_weighted | Q-learning | 1 | acuity_strict | -73.3 ± 67.1 | tie | 9.01 | 7.80 |
| Large ED | risk_weighted | Q-learning | 1 | shortest_first | 58.3 ± 37.8 | tie | 9.01 | 12.47 |
| Large ED | risk_weighted | Q-learning v2 | 1 | random | 374.2 ± 25.7 | better | 6.30 | 13.50 |
| Large ED | risk_weighted | Q-learning v2 | 1 | fifo | 92.2 ± 25.2 | better | 6.30 | 8.99 |
| Large ED | risk_weighted | Q-learning v2 | 1 | acuity_first | -115.9 ± 32.8 | worse | 6.30 | 4.51 |
| Large ED | risk_weighted | Q-learning v2 | 1 | acuity_strict | 141.2 ± 61.8 | better | 6.30 | 7.80 |
| Large ED | risk_weighted | Q-learning v2 | 1 | shortest_first | 272.8 ± 25.1 | better | 6.30 | 12.47 |
| Large ED | risk_weighted | Q-learning (tick discount only) | 1 | random | 121.3 ± 34.9 | better | 9.11 | 13.50 |
| Large ED | risk_weighted | Q-learning (tick discount only) | 1 | fifo | -160.8 ± 35.8 | worse | 9.11 | 8.99 |
| Large ED | risk_weighted | Q-learning (tick discount only) | 1 | acuity_first | -368.8 ± 40.5 | worse | 9.11 | 4.51 |
| Large ED | risk_weighted | Q-learning (tick discount only) | 1 | acuity_strict | -111.8 ± 63.9 | tie | 9.11 | 7.80 |
| Large ED | risk_weighted | Q-learning (tick discount only) | 1 | shortest_first | 19.8 ± 34.6 | tie | 9.11 | 12.47 |
| Large ED | throughput | DQN | 1 | random | 9.0 ± 1.0 | better | 11.48 | 13.50 |
| Large ED | throughput | DQN | 1 | fifo | 1.5 ± 1.0 | tie | 11.48 | 8.99 |
| Large ED | throughput | DQN | 1 | acuity_first | 11.7 ± 1.7 | better | 11.48 | 4.51 |
| Large ED | throughput | DQN | 1 | acuity_strict | 29.7 ± 2.8 | better | 11.48 | 7.80 |
| Large ED | throughput | DQN | 1 | shortest_first | -0.0 ± 1.0 | tie | 11.48 | 12.47 |
| Large ED | throughput | Q-learning | 1 | random | -24.5 ± 1.8 | worse | 8.18 | 13.50 |
| Large ED | throughput | Q-learning | 1 | fifo | -32.1 ± 1.7 | worse | 8.18 | 8.99 |
| Large ED | throughput | Q-learning | 1 | acuity_first | -21.9 ± 1.9 | worse | 8.18 | 4.51 |
| Large ED | throughput | Q-learning | 1 | acuity_strict | -3.9 ± 2.7 | tie | 8.18 | 7.80 |
| Large ED | throughput | Q-learning | 1 | shortest_first | -33.6 ± 1.9 | worse | 8.18 | 12.47 |
| Large ED | throughput | Q-learning v2 | 1 | random | 1.7 ± 1.1 | tie | 11.37 | 13.50 |
| Large ED | throughput | Q-learning v2 | 1 | fifo | -5.8 ± 1.0 | worse | 11.37 | 8.99 |
| Large ED | throughput | Q-learning v2 | 1 | acuity_first | 4.4 ± 1.7 | better | 11.37 | 4.51 |
| Large ED | throughput | Q-learning v2 | 1 | acuity_strict | 22.4 ± 2.9 | better | 11.37 | 7.80 |
| Large ED | throughput | Q-learning v2 | 1 | shortest_first | -7.3 ± 1.1 | worse | 11.37 | 12.47 |
| Large ED | throughput | Q-learning (tick discount only) | 1 | random | -5.2 ± 1.3 | worse | 7.98 | 13.50 |
| Large ED | throughput | Q-learning (tick discount only) | 1 | fifo | -12.7 ± 1.2 | worse | 7.98 | 8.99 |
| Large ED | throughput | Q-learning (tick discount only) | 1 | acuity_first | -2.5 ± 1.7 | tie | 7.98 | 4.51 |
| Large ED | throughput | Q-learning (tick discount only) | 1 | acuity_strict | 15.5 ± 2.7 | better | 7.98 | 7.80 |
| Large ED | throughput | Q-learning (tick discount only) | 1 | shortest_first | -14.2 ± 1.4 | worse | 7.98 | 12.47 |
| Large ED | fairness | DQN | 1 | random | 28.5 ± 5.0 | better | 8.65 | 13.50 |
| Large ED | fairness | DQN | 1 | fifo | -1.9 ± 3.5 | tie | 8.65 | 8.99 |
| Large ED | fairness | DQN | 1 | acuity_first | 127.4 ± 28.6 | better | 8.65 | 4.51 |
| Large ED | fairness | DQN | 1 | acuity_strict | 395.0 ± 55.6 | better | 8.65 | 7.80 |
| Large ED | fairness | DQN | 1 | shortest_first | 7.6 ± 1.9 | better | 8.65 | 12.47 |
| Large ED | fairness | Q-learning | 1 | random | -111.1 ± 16.8 | worse | 9.85 | 13.50 |
| Large ED | fairness | Q-learning | 1 | fifo | -141.5 ± 15.8 | worse | 9.85 | 8.99 |
| Large ED | fairness | Q-learning | 1 | acuity_first | -12.2 ± 31.2 | tie | 9.85 | 4.51 |
| Large ED | fairness | Q-learning | 1 | acuity_strict | 255.4 ± 55.1 | better | 9.85 | 7.80 |
| Large ED | fairness | Q-learning | 1 | shortest_first | -132.0 ± 16.7 | worse | 9.85 | 12.47 |
| Large ED | fairness | Q-learning v2 | 1 | random | 8.2 ± 9.7 | tie | 7.49 | 13.50 |
| Large ED | fairness | Q-learning v2 | 1 | fifo | -22.1 ± 7.6 | worse | 7.49 | 8.99 |
| Large ED | fairness | Q-learning v2 | 1 | acuity_first | 107.1 ± 27.5 | better | 7.49 | 4.51 |
| Large ED | fairness | Q-learning v2 | 1 | acuity_strict | 374.7 ± 54.6 | better | 7.49 | 7.80 |
| Large ED | fairness | Q-learning v2 | 1 | shortest_first | -12.7 ± 8.8 | tie | 7.49 | 12.47 |
| Large ED | fairness | Q-learning (tick discount only) | 1 | random | -229.8 ± 29.1 | worse | 10.48 | 13.50 |
| Large ED | fairness | Q-learning (tick discount only) | 1 | fifo | -260.2 ± 28.0 | worse | 10.48 | 8.99 |
| Large ED | fairness | Q-learning (tick discount only) | 1 | acuity_first | -131.0 ± 35.8 | worse | 10.48 | 4.51 |
| Large ED | fairness | Q-learning (tick discount only) | 1 | acuity_strict | 136.6 ± 55.0 | better | 10.48 | 7.80 |
| Large ED | fairness | Q-learning (tick discount only) | 1 | shortest_first | -250.8 ± 29.3 | worse | 10.48 | 12.47 |
| Large ED + surge | risk_weighted | DQN | 1 | random | 230.6 ± 64.4 | better | 37.82 | 44.68 |
| Large ED + surge | risk_weighted | DQN | 1 | fifo | 159.5 ± 59.2 | better | 37.82 | 43.94 |
| Large ED + surge | risk_weighted | DQN | 1 | acuity_first | 1,670.4 ± 146.7 | better | 37.82 | 63.39 |
| Large ED + surge | risk_weighted | DQN | 1 | acuity_strict | 2,784.6 ± 177.7 | better | 37.82 | 80.67 |
| Large ED + surge | risk_weighted | DQN | 1 | shortest_first | -355.6 ± 72.9 | worse | 37.82 | 40.92 |
| Large ED + surge | risk_weighted | DQN | 2 | random | 575.0 ± 63.8 | better | 32.73 | 44.68 |
| Large ED + surge | risk_weighted | DQN | 2 | fifo | 503.9 ± 53.4 | better | 32.73 | 43.94 |
| Large ED + surge | risk_weighted | DQN | 2 | acuity_first | 2,014.8 ± 147.6 | better | 32.73 | 63.39 |
| Large ED + surge | risk_weighted | DQN | 2 | acuity_strict | 3,129.0 ± 178.2 | better | 32.73 | 80.67 |
| Large ED + surge | risk_weighted | DQN | 2 | shortest_first | -11.2 ± 73.2 | tie | 32.73 | 40.92 |
| Large ED + surge | risk_weighted | Q-learning | 1 | random | -454.8 ± 64.8 | worse | 49.44 | 44.68 |
| Large ED + surge | risk_weighted | Q-learning | 1 | fifo | -525.9 ± 60.9 | worse | 49.44 | 43.94 |
| Large ED + surge | risk_weighted | Q-learning | 1 | acuity_first | 985.0 ± 142.4 | better | 49.44 | 63.39 |
| Large ED + surge | risk_weighted | Q-learning | 1 | acuity_strict | 2,099.2 ± 173.4 | better | 49.44 | 80.67 |
| Large ED + surge | risk_weighted | Q-learning | 1 | shortest_first | -1,041.0 ± 80.1 | worse | 49.44 | 40.92 |
| Large ED + surge | risk_weighted | Q-learning v2 | 1 | random | 325.2 ± 70.6 | better | 37.68 | 44.68 |
| Large ED + surge | risk_weighted | Q-learning v2 | 1 | fifo | 254.1 ± 65.4 | better | 37.68 | 43.94 |
| Large ED + surge | risk_weighted | Q-learning v2 | 1 | acuity_first | 1,765.0 ± 144.1 | better | 37.68 | 63.39 |
| Large ED + surge | risk_weighted | Q-learning v2 | 1 | acuity_strict | 2,879.2 ± 176.8 | better | 37.68 | 80.67 |
| Large ED + surge | risk_weighted | Q-learning v2 | 1 | shortest_first | -261.0 ± 90.8 | worse | 37.68 | 40.92 |
| Large ED + surge | risk_weighted | Q-learning (tick discount only) | 1 | random | -817.9 ± 70.3 | worse | 55.02 | 44.68 |
| Large ED + surge | risk_weighted | Q-learning (tick discount only) | 1 | fifo | -888.9 ± 71.1 | worse | 55.02 | 43.94 |
| Large ED + surge | risk_weighted | Q-learning (tick discount only) | 1 | acuity_first | 622.0 ± 142.6 | better | 55.02 | 63.39 |
| Large ED + surge | risk_weighted | Q-learning (tick discount only) | 1 | acuity_strict | 1,736.2 ± 170.6 | better | 55.02 | 80.67 |
| Large ED + surge | risk_weighted | Q-learning (tick discount only) | 1 | shortest_first | -1,404.1 ± 90.1 | worse | 55.02 | 40.92 |
| Large ED + surge | throughput | DQN | 1 | random | 80.6 ± 3.5 | better | 40.60 | 44.68 |
| Large ED + surge | throughput | DQN | 1 | fifo | 73.4 ± 3.1 | better | 40.60 | 43.94 |
| Large ED + surge | throughput | DQN | 1 | acuity_first | 164.2 ± 5.8 | better | 40.60 | 63.39 |
| Large ED + surge | throughput | DQN | 1 | acuity_strict | 197.0 ± 6.2 | better | 40.60 | 80.67 |
| Large ED + surge | throughput | DQN | 1 | shortest_first | -6.8 ± 1.1 | worse | 40.60 | 40.92 |
| Large ED + surge | throughput | Q-learning | 1 | random | -83.8 ± 2.3 | worse | 61.27 | 44.68 |
| Large ED + surge | throughput | Q-learning | 1 | fifo | -91.0 ± 2.3 | worse | 61.27 | 43.94 |
| Large ED + surge | throughput | Q-learning | 1 | acuity_first | -0.3 ± 3.7 | tie | 61.27 | 63.39 |
| Large ED + surge | throughput | Q-learning | 1 | acuity_strict | 32.6 ± 4.0 | better | 61.27 | 80.67 |
| Large ED + surge | throughput | Q-learning | 1 | shortest_first | -171.2 ± 4.0 | worse | 61.27 | 40.92 |
| Large ED + surge | throughput | Q-learning v2 | 1 | random | 13.3 ± 1.7 | better | 41.83 | 44.68 |
| Large ED + surge | throughput | Q-learning v2 | 1 | fifo | 6.1 ± 1.6 | better | 41.83 | 43.94 |
| Large ED + surge | throughput | Q-learning v2 | 1 | acuity_first | 96.9 ± 4.1 | better | 41.83 | 63.39 |
| Large ED + surge | throughput | Q-learning v2 | 1 | acuity_strict | 129.7 ± 4.6 | better | 41.83 | 80.67 |
| Large ED + surge | throughput | Q-learning v2 | 1 | shortest_first | -74.1 ± 2.9 | worse | 41.83 | 40.92 |
| Large ED + surge | throughput | Q-learning (tick discount only) | 1 | random | 27.1 ± 2.1 | better | 37.60 | 44.68 |
| Large ED + surge | throughput | Q-learning (tick discount only) | 1 | fifo | 19.8 ± 2.0 | better | 37.60 | 43.94 |
| Large ED + surge | throughput | Q-learning (tick discount only) | 1 | acuity_first | 110.6 ± 4.5 | better | 37.60 | 63.39 |
| Large ED + surge | throughput | Q-learning (tick discount only) | 1 | acuity_strict | 143.5 ± 4.9 | better | 37.60 | 80.67 |
| Large ED + surge | throughput | Q-learning (tick discount only) | 1 | shortest_first | -60.3 ± 2.2 | worse | 37.60 | 40.92 |
| Large ED + surge | fairness | DQN | 1 | random | 1,027.1 ± 80.1 | better | 44.25 | 44.68 |
| Large ED + surge | fairness | DQN | 1 | fifo | 895.6 ± 65.4 | better | 44.25 | 43.94 |
| Large ED + surge | fairness | DQN | 1 | acuity_first | 3,229.4 ± 157.3 | better | 44.25 | 63.39 |
| Large ED + surge | fairness | DQN | 1 | acuity_strict | 3,989.4 ± 173.5 | better | 44.25 | 80.67 |
| Large ED + surge | fairness | DQN | 1 | shortest_first | -199.7 ± 36.1 | worse | 44.25 | 40.92 |
| Large ED + surge | fairness | Q-learning | 1 | random | -508.7 ± 62.8 | worse | 46.82 | 44.68 |
| Large ED + surge | fairness | Q-learning | 1 | fifo | -640.2 ± 57.5 | worse | 46.82 | 43.94 |
| Large ED + surge | fairness | Q-learning | 1 | acuity_first | 1,693.6 ± 117.3 | better | 46.82 | 63.39 |
| Large ED + surge | fairness | Q-learning | 1 | acuity_strict | 2,453.6 ± 135.2 | better | 46.82 | 80.67 |
| Large ED + surge | fairness | Q-learning | 1 | shortest_first | -1,735.5 ± 93.0 | worse | 46.82 | 40.92 |
| Large ED + surge | fairness | Q-learning v2 | 1 | random | 274.5 ± 60.1 | better | 35.35 | 44.68 |
| Large ED + surge | fairness | Q-learning v2 | 1 | fifo | 143.0 ± 56.1 | better | 35.35 | 43.94 |
| Large ED + surge | fairness | Q-learning v2 | 1 | acuity_first | 2,476.8 ± 126.3 | better | 35.35 | 63.39 |
| Large ED + surge | fairness | Q-learning v2 | 1 | acuity_strict | 3,236.8 ± 144.2 | better | 35.35 | 80.67 |
| Large ED + surge | fairness | Q-learning v2 | 1 | shortest_first | -952.3 ± 84.8 | worse | 35.35 | 40.92 |
| Large ED + surge | fairness | Q-learning (tick discount only) | 1 | random | -878.9 ± 69.5 | worse | 56.88 | 44.68 |
| Large ED + surge | fairness | Q-learning (tick discount only) | 1 | fifo | -1,010.4 ± 69.7 | worse | 56.88 | 43.94 |
| Large ED + surge | fairness | Q-learning (tick discount only) | 1 | acuity_first | 1,323.4 ± 115.0 | better | 56.88 | 63.39 |
| Large ED + surge | fairness | Q-learning (tick discount only) | 1 | acuity_strict | 2,083.5 ± 131.4 | better | 56.88 | 80.67 |
| Large ED + surge | fairness | Q-learning (tick discount only) | 1 | shortest_first | -2,105.7 ± 108.4 | worse | 56.88 | 40.92 |

Notes: the SE covers test-scenario variation for one trained model, not variation between training seeds. Rewards differ in scale, so compare within a reward, not across rewards.

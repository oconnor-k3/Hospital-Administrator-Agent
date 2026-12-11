<!--
---------------------------------------------------------------------------
Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
---------------------------------------------------------------------------
-->

# Run analysis: `results/runs`

Models with test results: **64**. 
Expected for the full grid: 60; with no files at all: 0.

Figures: `validation_curves.png`, `test_vs_best_baseline.png`. Data: `run_summary.csv`, `vs_baselines.csv`, `method_vs_method.csv`.

## Flags

| Flag | Run | Detail |
|---|---|---|
| Close call | Q-learning v2 · Tiny · risk_weighted · seed 1 | ties best baseline acuity_strict (-14.4 +/- 8.0); worth a second training seed before claiming a result |
| Close call | DQN · Tiny · fairness · seed 1 | ties best baseline fifo (+0.4 +/- 1.1); worth a second training seed before claiming a result |
| Close call | Q-learning · Tiny · fairness · seed 1 | ties best baseline fifo (-1.6 +/- 1.3); worth a second training seed before claiming a result |
| Close call | Q-learning v2 · Tiny · fairness · seed 1 | ties best baseline fifo (-0.4 +/- 1.3); worth a second training seed before claiming a result |
| Close call | Q-learning (tick discount only) · Tiny · fairness · seed 1 | ties best baseline fifo (+0.4 +/- 1.3); worth a second training seed before claiming a result |
| Close call | DQN · Small hospital · throughput · seed 1 | ties best baseline fifo (-3.2 +/- 1.8); worth a second training seed before claiming a result |
| Close call | Q-learning · Small hospital · throughput · seed 1 | ties best baseline fifo (-2.3 +/- 1.7); worth a second training seed before claiming a result |
| Close call | Q-learning v2 · Small hospital · throughput · seed 1 | ties best baseline fifo (-2.3 +/- 1.7); worth a second training seed before claiming a result |
| Close call | DQN · Small hospital · fairness · seed 1 | ties best baseline fifo (+0.5 +/- 1.9); worth a second training seed before claiming a result |
| Close call | Q-learning v2 · Small hospital · fairness · seed 1 | ties best baseline fifo (-16.6 +/- 10.0); worth a second training seed before claiming a result |
| Close call | Q-learning (tick discount only) · Small hospital · fairness · seed 1 | ties best baseline fifo (-27.8 +/- 15.1); worth a second training seed before claiming a result |
| Close call | DQN · Overloaded · risk_weighted · seed 1 | ties best baseline shortest_first (+10.8 +/- 73.5); worth a second training seed before claiming a result |
| Close call | DQN · Overloaded · risk_weighted · seed 2 | ties best baseline shortest_first (+0.6 +/- 63.9); worth a second training seed before claiming a result |
| Close call | DQN · Overloaded · throughput · seed 1 | ties best baseline shortest_first (-0.8 +/- 1.5); worth a second training seed before claiming a result |
| Close call | DQN · Overloaded · fairness · seed 1 | ties best baseline shortest_first (-49.3 +/- 27.6); worth a second training seed before claiming a result |
| Close call | DQN · Large ED · risk_weighted · seed 1 | ties best baseline acuity_first (+96.2 +/- 76.3); worth a second training seed before claiming a result |
| Close call | DQN · Large ED · risk_weighted · seed 2 | ties best baseline acuity_first (+61.6 +/- 90.5); worth a second training seed before claiming a result |
| Close call | Q-learning v2 · Large ED · risk_weighted · seed 1 | ties best baseline acuity_first (-25.9 +/- 89.9); worth a second training seed before claiming a result |
| Close call | DQN · Large ED · throughput · seed 1 | ties best baseline shortest_first (-0.8 +/- 2.0); worth a second training seed before claiming a result |
| Close call | DQN · Large ED · fairness · seed 1 | ties best baseline fifo (-0.8 +/- 4.5); worth a second training seed before claiming a result |
| Close call | Q-learning v2 · Large ED · fairness · seed 1 | ties best baseline fifo (-1.4 +/- 5.5); worth a second training seed before claiming a result |
| Close call | DQN · Large ED + surge · risk_weighted · seed 1 | ties best baseline shortest_first (-145.4 +/- 116.7); worth a second training seed before claiming a result |
| Close call | DQN · Large ED + surge · risk_weighted · seed 2 | ties best baseline shortest_first (+149.1 +/- 131.0); worth a second training seed before claiming a result |
| Close call | Q-learning v2 · Large ED + surge · risk_weighted · seed 1 | ties best baseline shortest_first (-160.3 +/- 168.9); worth a second training seed before claiming a result |
| Selection gap | DQN · Overloaded · risk_weighted · seed 2 | best validation -726.7 vs test -875.8; the chosen checkpoint looked better than it is |
| Selection gap | Q-learning v2 · Overloaded · risk_weighted · seed 1 | best validation -916.5 vs test -1287.1; the chosen checkpoint looked better than it is |
| Selection gap | Q-learning · Overloaded · throughput · seed 1 | best validation 235.2 vs test 230.3; the chosen checkpoint looked better than it is |
| Unstable | DQN · Tiny · risk_weighted · seed 2 | 1 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | DQN · Tiny · throughput · seed 1 | 4 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | Q-learning · Small hospital · risk_weighted · seed 1 | 1 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | Q-learning v2 · Small hospital · throughput · seed 1 | 1 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | Q-learning (tick discount only) · Small hospital · throughput · seed 1 | 1 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | DQN · Small hospital · fairness · seed 1 | 1 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | Q-learning · Small hospital · fairness · seed 1 | 1 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | DQN · Overloaded · risk_weighted · seed 2 | 1 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | DQN · Overloaded · throughput · seed 1 | 5 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | Q-learning (tick discount only) · Overloaded · throughput · seed 1 | 4 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | DQN · Overloaded · fairness · seed 1 | 1 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | Q-learning v2 · Overloaded · fairness · seed 1 | 4 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | DQN · Large ED · risk_weighted · seed 1 | 3 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | DQN · Large ED · risk_weighted · seed 2 | 8 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | Q-learning v2 · Large ED · risk_weighted · seed 1 | 1 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | DQN · Large ED · throughput · seed 1 | 3 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | DQN · Large ED · fairness · seed 1 | 2 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | DQN · Large ED + surge · risk_weighted · seed 2 | 3 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | Q-learning · Large ED + surge · throughput · seed 1 | 6 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | Q-learning (tick discount only) · Large ED + surge · throughput · seed 1 | 3 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |
| Unstable | DQN · Large ED + surge · fairness · seed 1 | 6 checkpoint(s) dropped far below the best so far (more than half the curve's range and 4x the validation noise); keeping the best checkpoint protects the result |

## Each model vs the best baseline (test seeds)

Difference = model minus best baseline, mean ± SE over the paired test seeds; **better/worse** = more than 2 SE from zero.

| Config | Reward | Model | Seed | Test return | Best baseline | Difference | Verdict | Deaths | Treated | Wait (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| Tiny | risk_weighted | DQN | 1 | 10.7 | acuity_strict | -17.5 ± 7.9 | worse | 1.13 | 33.3 | 1.24 |
| Tiny | risk_weighted | DQN | 2 | 13.4 | acuity_strict | -14.8 ± 5.5 | worse | 1.05 | 32.1 | 1.21 |
| Tiny | risk_weighted | Q-learning | 1 | 1.5 | acuity_strict | -26.7 ± 9.5 | worse | 1.12 | 30.4 | 1.39 |
| Tiny | risk_weighted | Q-learning v2 | 1 | 13.8 | acuity_strict | -14.4 ± 8.0 | tie | 0.96 | 31.9 | 1.33 |
| Tiny | risk_weighted | Q-learning (tick discount only) | 1 | 5.7 | acuity_strict | -22.5 ± 9.9 | worse | 1.10 | 31.5 | 1.29 |
| Tiny | throughput | DQN | 1 | 35.7 | shortest_first | -1.9 ± 0.6 | worse | 2.13 | 35.7 | 1.12 |
| Tiny | throughput | Q-learning | 1 | 34.1 | shortest_first | -3.5 ± 0.6 | worse | 1.54 | 34.1 | 1.13 |
| Tiny | throughput | Q-learning v2 | 1 | 34.4 | shortest_first | -3.2 ± 0.6 | worse | 1.43 | 34.4 | 1.05 |
| Tiny | throughput | Q-learning (tick discount only) | 1 | 34.1 | shortest_first | -3.5 ± 0.5 | worse | 1.64 | 34.1 | 1.13 |
| Tiny | fairness | DQN | 1 | 8.6 | fifo | 0.4 ± 1.1 | tie | 1.26 | 34.2 | 1.02 |
| Tiny | fairness | Q-learning | 1 | 6.5 | fifo | -1.6 ± 1.3 | tie | 1.15 | 32.1 | 1.26 |
| Tiny | fairness | Q-learning v2 | 1 | 7.8 | fifo | -0.4 ± 1.3 | tie | 1.12 | 33.0 | 1.19 |
| Tiny | fairness | Q-learning (tick discount only) | 1 | 8.6 | fifo | 0.4 ± 1.3 | tie | 1.03 | 32.5 | 1.04 |
| Small hospital | risk_weighted | DQN | 1 | 319.4 | acuity_first | -50.5 ± 18.4 | worse | 2.71 | 204.8 | 1.25 |
| Small hospital | risk_weighted | Q-learning | 1 | 317.0 | acuity_first | -52.9 ± 22.5 | worse | 2.80 | 204.4 | 0.96 |
| Small hospital | risk_weighted | Q-learning v2 | 1 | 326.5 | acuity_first | -43.4 ± 13.7 | worse | 2.79 | 205.8 | 0.88 |
| Small hospital | risk_weighted | Q-learning (tick discount only) | 1 | 305.2 | acuity_first | -64.7 ± 26.0 | worse | 2.93 | 203.4 | 1.00 |
| Small hospital | throughput | DQN | 1 | 206.6 | fifo | -3.2 ± 1.8 | tie | 6.31 | 206.6 | 0.98 |
| Small hospital | throughput | Q-learning | 1 | 207.6 | fifo | -2.3 ± 1.7 | tie | 3.52 | 207.6 | 0.88 |
| Small hospital | throughput | Q-learning v2 | 1 | 207.6 | fifo | -2.3 ± 1.7 | tie | 5.71 | 207.6 | 0.59 |
| Small hospital | throughput | Q-learning (tick discount only) | 1 | 205.5 | fifo | -4.3 ± 1.9 | worse | 2.63 | 205.5 | 0.72 |
| Small hospital | fairness | DQN | 1 | 86.1 | fifo | 0.5 ± 1.9 | tie | 3.05 | 205.5 | 0.47 |
| Small hospital | fairness | Q-learning | 1 | 76.8 | fifo | -8.8 ± 4.1 | worse | 3.15 | 205.6 | 0.88 |
| Small hospital | fairness | Q-learning v2 | 1 | 69.0 | fifo | -16.6 ± 10.0 | tie | 3.27 | 204.4 | 0.88 |
| Small hospital | fairness | Q-learning (tick discount only) | 1 | 57.9 | fifo | -27.8 ± 15.1 | tie | 3.17 | 204.4 | 0.86 |
| Overloaded | risk_weighted | DQN | 1 | -865.6 | shortest_first | 10.8 ± 73.5 | tie | 22.57 | 232.2 | 4.77 |
| Overloaded | risk_weighted | DQN | 2 | -875.8 | shortest_first | 0.6 ± 63.9 | tie | 22.74 | 236.8 | 5.07 |
| Overloaded | risk_weighted | Q-learning | 1 | -1,394.1 | shortest_first | -517.7 ± 75.9 | worse | 31.18 | 222.8 | 5.41 |
| Overloaded | risk_weighted | Q-learning v2 | 1 | -1,287.1 | shortest_first | -410.7 ± 118.8 | worse | 28.55 | 212.5 | 5.01 |
| Overloaded | risk_weighted | Q-learning (tick discount only) | 1 | -1,483.0 | shortest_first | -606.6 ± 81.7 | worse | 32.21 | 212.0 | 5.26 |
| Overloaded | throughput | DQN | 1 | 287.0 | shortest_first | -0.8 ± 1.5 | tie | 24.75 | 287.0 | 1.09 |
| Overloaded | throughput | Q-learning | 1 | 230.3 | shortest_first | -57.4 ± 2.3 | worse | 28.83 | 230.3 | 5.12 |
| Overloaded | throughput | Q-learning v2 | 1 | 268.2 | shortest_first | -19.6 ± 1.7 | worse | 28.50 | 268.2 | 2.82 |
| Overloaded | throughput | Q-learning (tick discount only) | 1 | 258.2 | shortest_first | -29.6 ± 1.9 | worse | 27.75 | 258.2 | 3.64 |
| Overloaded | fairness | DQN | 1 | -46.5 | shortest_first | -49.3 ± 27.6 | tie | 27.19 | 279.5 | 2.05 |
| Overloaded | fairness | Q-learning | 1 | -292.1 | shortest_first | -294.9 ± 34.2 | worse | 30.42 | 254.2 | 3.19 |
| Overloaded | fairness | Q-learning v2 | 1 | -215.9 | shortest_first | -218.7 ± 40.3 | worse | 23.99 | 266.3 | 2.66 |
| Overloaded | fairness | Q-learning (tick discount only) | 1 | -1,085.1 | shortest_first | -1,087.9 ± 87.5 | worse | 36.81 | 209.8 | 5.20 |
| Large ED | risk_weighted | DQN | 1 | 722.5 | acuity_first | 96.2 ± 76.3 | tie | 4.22 | 417.8 | 1.11 |
| Large ED | risk_weighted | DQN | 2 | 687.9 | acuity_first | 61.6 ± 90.5 | tie | 4.40 | 411.3 | 1.28 |
| Large ED | risk_weighted | Q-learning | 1 | 330.6 | acuity_first | -295.7 ± 121.5 | worse | 9.44 | 394.1 | 1.90 |
| Large ED | risk_weighted | Q-learning v2 | 1 | 600.3 | acuity_first | -25.9 ± 89.9 | tie | 5.80 | 409.9 | 1.31 |
| Large ED | risk_weighted | Q-learning (tick discount only) | 1 | 393.7 | acuity_first | -232.6 ± 91.3 | worse | 8.10 | 391.9 | 2.15 |
| Large ED | throughput | DQN | 1 | 426.1 | shortest_first | -0.8 ± 2.0 | tie | 11.36 | 426.1 | 0.27 |
| Large ED | throughput | Q-learning | 1 | 390.2 | shortest_first | -36.7 ± 3.8 | worse | 8.53 | 390.2 | 2.11 |
| Large ED | throughput | Q-learning v2 | 1 | 416.0 | shortest_first | -10.9 ± 2.3 | worse | 10.51 | 416.0 | 0.80 |
| Large ED | throughput | Q-learning (tick discount only) | 1 | 412.2 | shortest_first | -14.7 ± 2.5 | worse | 7.91 | 412.2 | 1.35 |
| Large ED | fairness | DQN | 1 | 164.8 | fifo | -0.8 ± 4.5 | tie | 7.63 | 420.3 | 0.74 |
| Large ED | fairness | Q-learning | 1 | 6.4 | fifo | -159.2 ± 40.0 | worse | 10.30 | 400.2 | 1.67 |
| Large ED | fairness | Q-learning v2 | 1 | 164.2 | fifo | -1.4 ± 5.5 | tie | 6.58 | 414.4 | 0.73 |
| Large ED | fairness | Q-learning (tick discount only) | 1 | -107.8 | fifo | -273.4 ± 69.8 | worse | 9.89 | 395.4 | 1.78 |
| Large ED + surge | risk_weighted | DQN | 1 | -1,228.7 | shortest_first | -145.4 ± 116.7 | tie | 33.29 | 412.9 | 4.07 |
| Large ED + surge | risk_weighted | DQN | 2 | -934.2 | shortest_first | 149.1 ± 131.0 | tie | 28.89 | 426.9 | 3.91 |
| Large ED + surge | risk_weighted | Q-learning | 1 | -2,082.2 | shortest_first | -999.0 ± 158.1 | worse | 47.49 | 396.2 | 4.41 |
| Large ED + surge | risk_weighted | Q-learning v2 | 1 | -1,243.5 | shortest_first | -160.3 ± 168.9 | tie | 34.76 | 426.4 | 3.37 |
| Large ED + surge | risk_weighted | Q-learning (tick discount only) | 1 | -2,566.9 | shortest_first | -1,483.7 ± 198.9 | worse | 54.96 | 382.0 | 4.71 |
| Large ED + surge | throughput | DQN | 1 | 519.3 | shortest_first | -6.3 ± 3.0 | worse | 40.08 | 519.3 | 0.80 |
| Large ED + surge | throughput | Q-learning | 1 | 351.4 | shortest_first | -174.2 ± 9.1 | worse | 61.35 | 351.4 | 6.46 |
| Large ED + surge | throughput | Q-learning v2 | 1 | 455.5 | shortest_first | -70.2 ± 6.5 | worse | 39.35 | 455.5 | 3.05 |
| Large ED + surge | throughput | Q-learning (tick discount only) | 1 | 466.1 | shortest_first | -59.6 ± 4.9 | worse | 35.67 | 466.1 | 3.03 |
| Large ED + surge | fairness | DQN | 1 | -168.9 | shortest_first | -126.9 ± 60.3 | worse | 42.23 | 510.3 | 0.85 |
| Large ED + surge | fairness | Q-learning | 1 | -1,724.5 | shortest_first | -1,682.4 ± 199.1 | worse | 44.86 | 412.7 | 3.97 |
| Large ED + surge | fairness | Q-learning v2 | 1 | -954.6 | shortest_first | -912.5 ± 192.7 | worse | 34.42 | 464.1 | 2.13 |
| Large ED + surge | fairness | Q-learning (tick discount only) | 1 | -2,050.9 | shortest_first | -2,008.8 ± 223.4 | worse | 55.03 | 386.0 | 4.06 |

## Training and checkpoint selection

| Config | Reward | Model | Seed | Episodes | Final ε | Best checkpoint (episode) | Best val. | Final val. | Collapses | Selection gap |
|---|---|---|---|---|---|---|---|---|---|---|
| Tiny | risk_weighted | DQN | 1 | 3000 | 0.05 | 3000 | 27.5 | 27.5 | 0 | 16.8 |
| Tiny | risk_weighted | DQN | 2 | 3000 | 0.05 | 1050 | 25.6 | 8.3 | 1 | 12.2 |
| Tiny | risk_weighted | Q-learning | 1 | 50000 | 0.05 | 20000 | 22.6 | 11.6 | 0 | 21.2 |
| Tiny | risk_weighted | Q-learning v2 | 1 | 50000 | 0.05 | 15000 | 22.8 | 8.9 | 0 | 9.0 |
| Tiny | risk_weighted | Q-learning (tick discount only) | 1 | 50000 | 0.05 | 22500 | 23.0 | 7.7 | 0 | 17.3 |
| Tiny | throughput | DQN | 1 | 3000 | 0.05 | 1950 | 35.5 | 33.9 | 4 | -0.1 |
| Tiny | throughput | Q-learning | 1 | 50000 | 0.05 | 32500 | 34.1 | 33.0 | 0 | 0.0 |
| Tiny | throughput | Q-learning v2 | 1 | 50000 | 0.05 | 42500 | 33.7 | 33.3 | 0 | -0.7 |
| Tiny | throughput | Q-learning (tick discount only) | 1 | 50000 | 0.05 | 40000 | 33.9 | 33.6 | 0 | -0.2 |
| Tiny | fairness | DQN | 1 | 3000 | 0.05 | 1950 | 10.2 | 9.5 | 0 | 1.6 |
| Tiny | fairness | Q-learning | 1 | 50000 | 0.05 | 20000 | 9.1 | 8.3 | 0 | 2.6 |
| Tiny | fairness | Q-learning v2 | 1 | 50000 | 0.05 | 42500 | 9.6 | 8.4 | 0 | 1.8 |
| Tiny | fairness | Q-learning (tick discount only) | 1 | 50000 | 0.05 | 40000 | 9.5 | 7.9 | 0 | 1.0 |
| Small hospital | risk_weighted | DQN | 1 | 3000 | 0.05 | 600 | 307.1 | 283.1 | 0 | -12.3 |
| Small hospital | risk_weighted | Q-learning | 1 | 40000 | 0.05 | 40000 | 343.8 | 343.8 | 1 | 26.8 |
| Small hospital | risk_weighted | Q-learning v2 | 1 | 40000 | 0.05 | 26000 | 348.7 | 301.7 | 0 | 22.2 |
| Small hospital | risk_weighted | Q-learning (tick discount only) | 1 | 40000 | 0.05 | 18000 | 350.7 | 317.0 | 0 | 45.6 |
| Small hospital | throughput | DQN | 1 | 3000 | 0.05 | 1800 | 205.8 | 204.0 | 0 | -0.8 |
| Small hospital | throughput | Q-learning | 1 | 40000 | 0.05 | 34000 | 206.2 | 201.5 | 0 | -1.4 |
| Small hospital | throughput | Q-learning v2 | 1 | 40000 | 0.05 | 20000 | 206.8 | 204.2 | 1 | -0.8 |
| Small hospital | throughput | Q-learning (tick discount only) | 1 | 40000 | 0.05 | 30000 | 206.3 | 202.8 | 1 | 0.8 |
| Small hospital | fairness | DQN | 1 | 3000 | 0.05 | 2850 | 85.2 | 80.7 | 1 | -0.9 |
| Small hospital | fairness | Q-learning | 1 | 40000 | 0.05 | 28000 | 83.1 | 69.7 | 1 | 6.2 |
| Small hospital | fairness | Q-learning v2 | 1 | 40000 | 0.05 | 12000 | 84.4 | 82.5 | 0 | 15.3 |
| Small hospital | fairness | Q-learning (tick discount only) | 1 | 40000 | 0.05 | 24000 | 80.1 | 63.9 | 0 | 22.3 |
| Overloaded | risk_weighted | DQN | 1 | 3000 | 0.05 | 600 | -776.3 | -1,017.7 | 0 | 89.3 |
| Overloaded | risk_weighted | DQN | 2 | 3000 | 0.05 | 1950 | -726.7 | -814.0 | 1 | 149.1 |
| Overloaded | risk_weighted | Q-learning | 1 | 40000 | 0.05 | 28000 | -1,220.4 | -1,487.0 | 0 | 173.7 |
| Overloaded | risk_weighted | Q-learning v2 | 1 | 40000 | 0.05 | 38000 | -916.5 | -1,095.0 | 0 | 370.5 |
| Overloaded | risk_weighted | Q-learning (tick discount only) | 1 | 40000 | 0.05 | 28000 | -1,439.3 | -2,000.5 | 0 | 43.7 |
| Overloaded | throughput | DQN | 1 | 3000 | 0.05 | 2550 | 288.2 | 284.9 | 5 | 1.2 |
| Overloaded | throughput | Q-learning | 1 | 40000 | 0.05 | 20000 | 235.2 | 215.3 | 0 | 4.8 |
| Overloaded | throughput | Q-learning v2 | 1 | 40000 | 0.05 | 36000 | 269.6 | 265.1 | 0 | 1.4 |
| Overloaded | throughput | Q-learning (tick discount only) | 1 | 40000 | 0.05 | 32000 | 261.2 | 251.9 | 4 | 3.0 |
| Overloaded | fairness | DQN | 1 | 3000 | 0.05 | 300 | -25.3 | -35.8 | 1 | 21.2 |
| Overloaded | fairness | Q-learning | 1 | 40000 | 0.05 | 26000 | -307.4 | -384.7 | 0 | -15.3 |
| Overloaded | fairness | Q-learning v2 | 1 | 40000 | 0.05 | 24000 | -150.8 | -373.7 | 4 | 65.0 |
| Overloaded | fairness | Q-learning (tick discount only) | 1 | 40000 | 0.05 | 34000 | -1,167.5 | -1,176.1 | 0 | -82.4 |
| Large ED | risk_weighted | DQN | 1 | 3000 | 0.05 | 600 | 688.1 | 469.7 | 3 | -34.5 |
| Large ED | risk_weighted | DQN | 2 | 3000 | 0.05 | 750 | 745.1 | 598.3 | 8 | 57.2 |
| Large ED | risk_weighted | Q-learning | 1 | 40000 | 0.05 | 24000 | 558.0 | 391.0 | 0 | 227.4 |
| Large ED | risk_weighted | Q-learning v2 | 1 | 40000 | 0.05 | 40000 | 699.3 | 699.3 | 1 | 99.0 |
| Large ED | risk_weighted | Q-learning (tick discount only) | 1 | 40000 | 0.05 | 16000 | 533.0 | 523.6 | 0 | 139.4 |
| Large ED | throughput | DQN | 1 | 3000 | 0.05 | 1050 | 428.5 | 413.2 | 3 | 2.4 |
| Large ED | throughput | Q-learning | 1 | 40000 | 0.05 | 34000 | 398.7 | 395.9 | 0 | 8.5 |
| Large ED | throughput | Q-learning v2 | 1 | 40000 | 0.05 | 32000 | 422.0 | 419.5 | 0 | 6.0 |
| Large ED | throughput | Q-learning (tick discount only) | 1 | 40000 | 0.05 | 40000 | 418.5 | 418.5 | 0 | 6.3 |
| Large ED | fairness | DQN | 1 | 3000 | 0.05 | 2850 | 159.2 | 99.1 | 2 | -5.7 |
| Large ED | fairness | Q-learning | 1 | 40000 | 0.05 | 28000 | 61.9 | 34.9 | 0 | 55.5 |
| Large ED | fairness | Q-learning v2 | 1 | 40000 | 0.05 | 16000 | 154.1 | 141.8 | 0 | -10.1 |
| Large ED | fairness | Q-learning (tick discount only) | 1 | 40000 | 0.05 | 30000 | -10.8 | -172.1 | 0 | 97.0 |
| Large ED + surge | risk_weighted | DQN | 1 | 3000 | 0.05 | 2100 | -1,204.8 | -1,709.8 | 0 | 23.9 |
| Large ED + surge | risk_weighted | DQN | 2 | 3000 | 0.05 | 2400 | -843.7 | -1,879.2 | 3 | 90.4 |
| Large ED + surge | risk_weighted | Q-learning | 1 | 40000 | 0.05 | 36000 | -2,003.7 | -2,135.2 | 0 | 78.5 |
| Large ED + surge | risk_weighted | Q-learning v2 | 1 | 40000 | 0.05 | 22000 | -1,089.1 | -1,853.7 | 0 | 154.5 |
| Large ED + surge | risk_weighted | Q-learning (tick discount only) | 1 | 40000 | 0.05 | 30000 | -2,210.1 | -2,778.3 | 0 | 356.9 |
| Large ED + surge | throughput | DQN | 1 | 3000 | 0.05 | 2250 | 520.4 | 504.9 | 0 | 1.1 |
| Large ED + surge | throughput | Q-learning | 1 | 40000 | 0.05 | 2000 | 356.1 | 348.4 | 6 | 4.7 |
| Large ED + surge | throughput | Q-learning v2 | 1 | 40000 | 0.05 | 32000 | 452.8 | 435.4 | 0 | -2.7 |
| Large ED + surge | throughput | Q-learning (tick discount only) | 1 | 40000 | 0.05 | 30000 | 465.4 | 455.1 | 3 | -0.7 |
| Large ED + surge | fairness | DQN | 1 | 3000 | 0.05 | 450 | -105.0 | -611.0 | 6 | 63.9 |
| Large ED + surge | fairness | Q-learning | 1 | 40000 | 0.05 | 34000 | -1,448.1 | -1,662.0 | 0 | 276.4 |
| Large ED + surge | fairness | Q-learning v2 | 1 | 40000 | 0.05 | 28000 | -796.2 | -891.6 | 0 | 158.3 |
| Large ED + surge | fairness | Q-learning (tick discount only) | 1 | 40000 | 0.05 | 38000 | -1,702.7 | -1,820.6 | 0 | 348.2 |

## Across training seeds

Same settings and test seeds; only the training seed differs. If the seeds' differences vs the best baseline are far apart compared with their ± SE, results depend on the training run.

| Config | Reward | Model | Best baseline | Each seed: difference (verdict) | Mean difference | Seed spread |
|---|---|---|---|---|---|---|
| Tiny | risk_weighted | DQN | acuity_strict | s1: -17.5 ± 7.9 (worse); s2: -14.8 ± 5.5 (worse) | -16.1 | 2.7 |
| Overloaded | risk_weighted | DQN | shortest_first | s1: +10.8 ± 73.5 (tie); s2: +0.6 ± 63.9 (tie) | +5.7 | 10.2 |
| Large ED | risk_weighted | DQN | acuity_first | s1: +96.2 ± 76.3 (tie); s2: +61.6 ± 90.5 (tie) | +78.9 | 34.6 |
| Large ED + surge | risk_weighted | DQN | shortest_first | s1: -145.4 ± 116.7 (tie); s2: +149.1 ± 131.0 (tie) | +1.8 | 294.5 |

## Method vs method (same test seeds)

Difference = first minus second; verdict is for the first method.

### DQN vs Q-learning

| Config | Reward | Seed | Difference | Verdict | First wins |
|---|---|---|---|---|---|
| Tiny | risk_weighted | 1 | 9.2 ± 10.8 | tie | 57/100 |
| Tiny | throughput | 1 | 1.6 ± 0.7 | better | 58/100 |
| Tiny | fairness | 1 | 2.0 ± 1.3 | tie | 54/100 |
| Small hospital | risk_weighted | 1 | 2.4 ± 27.9 | tie | 43/100 |
| Small hospital | throughput | 1 | -0.9 ± 1.6 | tie | 42/100 |
| Small hospital | fairness | 1 | 9.3 ± 4.1 | better | 59/100 |
| Overloaded | risk_weighted | 1 | 528.5 ± 84.1 | better | 69/100 |
| Overloaded | throughput | 1 | 56.6 ± 2.1 | better | 100/100 |
| Overloaded | fairness | 1 | 245.6 ± 45.3 | better | 84/100 |
| Large ED | risk_weighted | 1 | 391.9 ± 92.0 | better | 71/100 |
| Large ED | throughput | 1 | 35.9 ± 4.0 | better | 80/100 |
| Large ED | fairness | 1 | 158.4 ± 39.9 | better | 70/100 |
| Large ED + surge | risk_weighted | 1 | 853.5 ± 129.6 | better | 77/100 |
| Large ED + surge | throughput | 1 | 167.9 ± 9.3 | better | 99/100 |
| Large ED + surge | fairness | 1 | 1,555.5 ± 187.0 | better | 85/100 |

### DQN vs Q-learning v2

| Config | Reward | Seed | Difference | Verdict | First wins |
|---|---|---|---|---|---|
| Tiny | risk_weighted | 1 | -3.1 ± 9.0 | tie | 48/100 |
| Tiny | throughput | 1 | 1.3 ± 0.7 | tie | 56/100 |
| Tiny | fairness | 1 | 0.8 ± 1.2 | tie | 49/100 |
| Small hospital | risk_weighted | 1 | -7.1 ± 19.8 | tie | 51/100 |
| Small hospital | throughput | 1 | -0.9 ± 1.6 | tie | 49/100 |
| Small hospital | fairness | 1 | 17.1 ± 10.0 | tie | 60/100 |
| Overloaded | risk_weighted | 1 | 421.5 ± 133.2 | better | 60/100 |
| Overloaded | throughput | 1 | 18.8 ± 1.6 | better | 87/100 |
| Overloaded | fairness | 1 | 169.4 ± 49.6 | better | 65/100 |
| Large ED | risk_weighted | 1 | 122.2 ± 45.5 | better | 55/100 |
| Large ED | throughput | 1 | 10.1 ± 2.0 | better | 70/100 |
| Large ED | fairness | 1 | 0.6 ± 3.9 | tie | 51/100 |
| Large ED + surge | risk_weighted | 1 | 14.8 ± 134.4 | tie | 43/100 |
| Large ED + surge | throughput | 1 | 63.8 ± 6.8 | better | 87/100 |
| Large ED + surge | fairness | 1 | 785.6 ± 181.9 | better | 56/100 |

### DQN vs Q-learning (tick discount only)

| Config | Reward | Seed | Difference | Verdict | First wins |
|---|---|---|---|---|---|
| Tiny | risk_weighted | 1 | 5.0 ± 9.8 | tie | 56/100 |
| Tiny | throughput | 1 | 1.6 ± 0.7 | better | 61/100 |
| Tiny | fairness | 1 | 0.0 ± 1.2 | tie | 47/100 |
| Small hospital | risk_weighted | 1 | 14.2 ± 29.8 | tie | 47/100 |
| Small hospital | throughput | 1 | 1.1 ± 1.7 | tie | 50/100 |
| Small hospital | fairness | 1 | 28.3 ± 15.1 | tie | 49/100 |
| Overloaded | risk_weighted | 1 | 617.4 ± 93.4 | better | 78/100 |
| Overloaded | throughput | 1 | 28.8 ± 1.8 | better | 95/100 |
| Overloaded | fairness | 1 | 1,038.6 ± 94.3 | better | 93/100 |
| Large ED | risk_weighted | 1 | 328.9 ± 65.3 | better | 66/100 |
| Large ED | throughput | 1 | 13.9 ± 2.6 | better | 72/100 |
| Large ED | fairness | 1 | 272.6 ± 70.2 | better | 72/100 |
| Large ED + surge | risk_weighted | 1 | 1,338.3 ± 177.4 | better | 80/100 |
| Large ED + surge | throughput | 1 | 53.3 ± 4.7 | better | 92/100 |
| Large ED + surge | fairness | 1 | 1,881.9 ± 208.1 | better | 85/100 |

### Q-learning v2 vs Q-learning

| Config | Reward | Seed | Difference | Verdict | First wins |
|---|---|---|---|---|---|
| Tiny | risk_weighted | 1 | 12.3 ± 9.9 | tie | 57/100 |
| Tiny | throughput | 1 | 0.3 ± 0.7 | tie | 47/100 |
| Tiny | fairness | 1 | 1.3 ± 1.5 | tie | 51/100 |
| Small hospital | risk_weighted | 1 | 9.5 ± 25.0 | tie | 48/100 |
| Small hospital | throughput | 1 | -0.0 ± 1.4 | tie | 49/100 |
| Small hospital | fairness | 1 | -7.8 ± 10.6 | tie | 46/100 |
| Overloaded | risk_weighted | 1 | 107.1 ± 137.0 | tie | 62/100 |
| Overloaded | throughput | 1 | 37.9 ± 2.1 | better | 97/100 |
| Overloaded | fairness | 1 | 76.2 ± 51.3 | tie | 63/100 |
| Large ED | risk_weighted | 1 | 269.8 ± 94.4 | better | 65/100 |
| Large ED | throughput | 1 | 25.8 ± 4.0 | better | 67/100 |
| Large ED | fairness | 1 | 157.8 ± 39.5 | better | 69/100 |
| Large ED + surge | risk_weighted | 1 | 838.7 ± 152.0 | better | 74/100 |
| Large ED + surge | throughput | 1 | 104.1 ± 5.9 | better | 99/100 |
| Large ED + surge | fairness | 1 | 769.9 ± 142.3 | better | 75/100 |

### Q-learning v2 vs Q-learning (tick discount only)

| Config | Reward | Seed | Difference | Verdict | First wins |
|---|---|---|---|---|---|
| Tiny | risk_weighted | 1 | 8.1 ± 10.1 | tie | 52/100 |
| Tiny | throughput | 1 | 0.3 ± 0.5 | tie | 48/100 |
| Tiny | fairness | 1 | -0.7 ± 1.2 | tie | 47/100 |
| Small hospital | risk_weighted | 1 | 21.4 ± 25.4 | tie | 47/100 |
| Small hospital | throughput | 1 | 2.0 ± 1.7 | tie | 52/100 |
| Small hospital | fairness | 1 | 11.2 ± 17.8 | tie | 41/100 |
| Overloaded | risk_weighted | 1 | 195.9 ± 141.4 | tie | 61/100 |
| Overloaded | throughput | 1 | 10.0 ± 1.9 | better | 64/100 |
| Overloaded | fairness | 1 | 869.2 ± 95.1 | better | 84/100 |
| Large ED | risk_weighted | 1 | 206.7 ± 70.9 | better | 61/100 |
| Large ED | throughput | 1 | 3.8 ± 2.9 | tie | 52/100 |
| Large ED | fairness | 1 | 272.0 ± 71.1 | better | 64/100 |
| Large ED + surge | risk_weighted | 1 | 1,323.4 ± 190.9 | better | 83/100 |
| Large ED + surge | throughput | 1 | -10.6 ± 4.2 | worse | 45/100 |
| Large ED + surge | fairness | 1 | 1,096.3 ± 191.0 | better | 81/100 |

### Q-learning (tick discount only) vs Q-learning

| Config | Reward | Seed | Difference | Verdict | First wins |
|---|---|---|---|---|---|
| Tiny | risk_weighted | 1 | 4.2 ± 10.9 | tie | 49/100 |
| Tiny | throughput | 1 | 0.0 ± 0.6 | tie | 44/100 |
| Tiny | fairness | 1 | 2.0 ± 1.4 | tie | 49/100 |
| Small hospital | risk_weighted | 1 | -11.9 ± 30.5 | tie | 45/100 |
| Small hospital | throughput | 1 | -2.0 ± 1.6 | tie | 47/100 |
| Small hospital | fairness | 1 | -19.0 ± 15.5 | tie | 54/100 |
| Overloaded | risk_weighted | 1 | -88.9 ± 85.6 | tie | 50/100 |
| Overloaded | throughput | 1 | 27.9 ± 2.1 | better | 91/100 |
| Overloaded | fairness | 1 | -792.9 ± 94.4 | worse | 23/100 |
| Large ED | risk_weighted | 1 | 63.1 ± 99.6 | tie | 54/100 |
| Large ED | throughput | 1 | 22.0 ± 4.1 | better | 68/100 |
| Large ED | fairness | 1 | -114.2 ± 81.0 | tie | 55/100 |
| Large ED + surge | risk_weighted | 1 | -484.7 ± 156.2 | worse | 40/100 |
| Large ED + surge | throughput | 1 | 114.6 ± 6.3 | better | 98/100 |
| Large ED + surge | fairness | 1 | -326.4 ± 139.7 | worse | 40/100 |


## Each model vs every baseline

| Config | Reward | Model | Seed | Baseline | Difference | Verdict | Model deaths | Baseline deaths |
|---|---|---|---|---|---|---|---|---|
| Tiny | risk_weighted | DQN | 1 | random | 48.3 ± 10.6 | better | 1.13 | 1.92 |
| Tiny | risk_weighted | DQN | 1 | fifo | 21.0 ± 9.0 | better | 1.13 | 1.55 |
| Tiny | risk_weighted | DQN | 1 | acuity_first | 4.6 ± 8.2 | tie | 1.13 | 1.27 |
| Tiny | risk_weighted | DQN | 1 | acuity_strict | -17.5 ± 7.9 | worse | 1.13 | 0.74 |
| Tiny | risk_weighted | DQN | 1 | shortest_first | 50.8 ± 10.1 | better | 1.13 | 2.19 |
| Tiny | risk_weighted | DQN | 2 | random | 51.0 ± 11.8 | better | 1.05 | 1.92 |
| Tiny | risk_weighted | DQN | 2 | fifo | 23.7 ± 9.8 | better | 1.05 | 1.55 |
| Tiny | risk_weighted | DQN | 2 | acuity_first | 7.3 ± 7.7 | tie | 1.05 | 1.27 |
| Tiny | risk_weighted | DQN | 2 | acuity_strict | -14.8 ± 5.5 | worse | 1.05 | 0.74 |
| Tiny | risk_weighted | DQN | 2 | shortest_first | 53.5 ± 10.2 | better | 1.05 | 2.19 |
| Tiny | risk_weighted | Q-learning | 1 | random | 39.1 ± 11.9 | better | 1.12 | 1.92 |
| Tiny | risk_weighted | Q-learning | 1 | fifo | 11.8 ± 10.9 | tie | 1.12 | 1.55 |
| Tiny | risk_weighted | Q-learning | 1 | acuity_first | -4.7 ± 8.9 | tie | 1.12 | 1.27 |
| Tiny | risk_weighted | Q-learning | 1 | acuity_strict | -26.7 ± 9.5 | worse | 1.12 | 0.74 |
| Tiny | risk_weighted | Q-learning | 1 | shortest_first | 41.5 ± 10.9 | better | 1.12 | 2.19 |
| Tiny | risk_weighted | Q-learning v2 | 1 | random | 51.4 ± 11.4 | better | 0.96 | 1.92 |
| Tiny | risk_weighted | Q-learning v2 | 1 | fifo | 24.1 ± 9.2 | better | 0.96 | 1.55 |
| Tiny | risk_weighted | Q-learning v2 | 1 | acuity_first | 7.7 ± 8.6 | tie | 0.96 | 1.27 |
| Tiny | risk_weighted | Q-learning v2 | 1 | acuity_strict | -14.4 ± 8.0 | tie | 0.96 | 0.74 |
| Tiny | risk_weighted | Q-learning v2 | 1 | shortest_first | 53.9 ± 9.8 | better | 0.96 | 2.19 |
| Tiny | risk_weighted | Q-learning (tick discount only) | 1 | random | 43.3 ± 11.0 | better | 1.10 | 1.92 |
| Tiny | risk_weighted | Q-learning (tick discount only) | 1 | fifo | 16.0 ± 10.4 | tie | 1.10 | 1.55 |
| Tiny | risk_weighted | Q-learning (tick discount only) | 1 | acuity_first | -0.4 ± 9.9 | tie | 1.10 | 1.27 |
| Tiny | risk_weighted | Q-learning (tick discount only) | 1 | acuity_strict | -22.5 ± 9.9 | worse | 1.10 | 0.74 |
| Tiny | risk_weighted | Q-learning (tick discount only) | 1 | shortest_first | 45.8 ± 10.2 | better | 1.10 | 2.19 |
| Tiny | throughput | DQN | 1 | random | 3.3 ± 0.7 | better | 2.13 | 1.92 |
| Tiny | throughput | DQN | 1 | fifo | 0.4 ± 0.6 | tie | 2.13 | 1.55 |
| Tiny | throughput | DQN | 1 | acuity_first | 1.6 ± 0.7 | better | 2.13 | 1.27 |
| Tiny | throughput | DQN | 1 | acuity_strict | 4.3 ± 0.7 | better | 2.13 | 0.74 |
| Tiny | throughput | DQN | 1 | shortest_first | -1.9 ± 0.6 | worse | 2.13 | 2.19 |
| Tiny | throughput | Q-learning | 1 | random | 1.7 ± 0.7 | better | 1.54 | 1.92 |
| Tiny | throughput | Q-learning | 1 | fifo | -1.1 ± 0.6 | tie | 1.54 | 1.55 |
| Tiny | throughput | Q-learning | 1 | acuity_first | -0.0 ± 0.6 | tie | 1.54 | 1.27 |
| Tiny | throughput | Q-learning | 1 | acuity_strict | 2.7 ± 0.7 | better | 1.54 | 0.74 |
| Tiny | throughput | Q-learning | 1 | shortest_first | -3.5 ± 0.6 | worse | 1.54 | 2.19 |
| Tiny | throughput | Q-learning v2 | 1 | random | 2.0 ± 0.6 | better | 1.43 | 1.92 |
| Tiny | throughput | Q-learning v2 | 1 | fifo | -0.8 ± 0.6 | tie | 1.43 | 1.55 |
| Tiny | throughput | Q-learning v2 | 1 | acuity_first | 0.3 ± 0.6 | tie | 1.43 | 1.27 |
| Tiny | throughput | Q-learning v2 | 1 | acuity_strict | 3.0 ± 0.6 | better | 1.43 | 0.74 |
| Tiny | throughput | Q-learning v2 | 1 | shortest_first | -3.2 ± 0.6 | worse | 1.43 | 2.19 |
| Tiny | throughput | Q-learning (tick discount only) | 1 | random | 1.7 ± 0.6 | better | 1.64 | 1.92 |
| Tiny | throughput | Q-learning (tick discount only) | 1 | fifo | -1.1 ± 0.6 | tie | 1.64 | 1.55 |
| Tiny | throughput | Q-learning (tick discount only) | 1 | acuity_first | -0.0 ± 0.6 | tie | 1.64 | 1.27 |
| Tiny | throughput | Q-learning (tick discount only) | 1 | acuity_strict | 2.8 ± 0.7 | better | 1.64 | 0.74 |
| Tiny | throughput | Q-learning (tick discount only) | 1 | shortest_first | -3.5 ± 0.5 | worse | 1.64 | 2.19 |
| Tiny | fairness | DQN | 1 | random | 5.3 ± 1.6 | better | 1.26 | 1.92 |
| Tiny | fairness | DQN | 1 | fifo | 0.4 ± 1.1 | tie | 1.26 | 1.55 |
| Tiny | fairness | DQN | 1 | acuity_first | 0.7 ± 1.2 | tie | 1.26 | 1.27 |
| Tiny | fairness | DQN | 1 | acuity_strict | 1.4 ± 1.3 | tie | 1.26 | 0.74 |
| Tiny | fairness | DQN | 1 | shortest_first | 1.4 ± 1.0 | tie | 1.26 | 2.19 |
| Tiny | fairness | Q-learning | 1 | random | 3.3 ± 1.9 | tie | 1.15 | 1.92 |
| Tiny | fairness | Q-learning | 1 | fifo | -1.6 ± 1.3 | tie | 1.15 | 1.55 |
| Tiny | fairness | Q-learning | 1 | acuity_first | -1.3 ± 1.3 | tie | 1.15 | 1.27 |
| Tiny | fairness | Q-learning | 1 | acuity_strict | -0.7 ± 1.5 | tie | 1.15 | 0.74 |
| Tiny | fairness | Q-learning | 1 | shortest_first | -0.7 ± 1.3 | tie | 1.15 | 2.19 |
| Tiny | fairness | Q-learning v2 | 1 | random | 4.6 ± 1.6 | better | 1.12 | 1.92 |
| Tiny | fairness | Q-learning v2 | 1 | fifo | -0.4 ± 1.3 | tie | 1.12 | 1.55 |
| Tiny | fairness | Q-learning v2 | 1 | acuity_first | -0.0 ± 1.2 | tie | 1.12 | 1.27 |
| Tiny | fairness | Q-learning v2 | 1 | acuity_strict | 0.6 ± 1.4 | tie | 1.12 | 0.74 |
| Tiny | fairness | Q-learning v2 | 1 | shortest_first | 0.6 ± 1.3 | tie | 1.12 | 2.19 |
| Tiny | fairness | Q-learning (tick discount only) | 1 | random | 5.3 ± 1.5 | better | 1.03 | 1.92 |
| Tiny | fairness | Q-learning (tick discount only) | 1 | fifo | 0.4 ± 1.3 | tie | 1.03 | 1.55 |
| Tiny | fairness | Q-learning (tick discount only) | 1 | acuity_first | 0.7 ± 1.3 | tie | 1.03 | 1.27 |
| Tiny | fairness | Q-learning (tick discount only) | 1 | acuity_strict | 1.3 ± 1.2 | tie | 1.03 | 0.74 |
| Tiny | fairness | Q-learning (tick discount only) | 1 | shortest_first | 1.4 ± 1.2 | tie | 1.03 | 2.19 |
| Small hospital | risk_weighted | DQN | 1 | random | 159.1 ± 20.2 | better | 2.71 | 5.51 |
| Small hospital | risk_weighted | DQN | 1 | fifo | 36.8 ± 21.0 | tie | 2.71 | 3.77 |
| Small hospital | risk_weighted | DQN | 1 | acuity_first | -50.5 ± 18.4 | worse | 2.71 | 2.03 |
| Small hospital | risk_weighted | DQN | 1 | acuity_strict | -42.5 ± 32.8 | tie | 2.71 | 1.98 |
| Small hospital | risk_weighted | DQN | 1 | shortest_first | 125.0 ± 20.1 | better | 2.71 | 5.24 |
| Small hospital | risk_weighted | Q-learning | 1 | random | 156.7 ± 27.0 | better | 2.80 | 5.51 |
| Small hospital | risk_weighted | Q-learning | 1 | fifo | 34.4 ± 25.1 | tie | 2.80 | 3.77 |
| Small hospital | risk_weighted | Q-learning | 1 | acuity_first | -52.9 ± 22.5 | worse | 2.80 | 2.03 |
| Small hospital | risk_weighted | Q-learning | 1 | acuity_strict | -44.9 ± 37.9 | tie | 2.80 | 1.98 |
| Small hospital | risk_weighted | Q-learning | 1 | shortest_first | 122.6 ± 25.8 | better | 2.80 | 5.24 |
| Small hospital | risk_weighted | Q-learning v2 | 1 | random | 166.2 ± 19.9 | better | 2.79 | 5.51 |
| Small hospital | risk_weighted | Q-learning v2 | 1 | fifo | 43.9 ± 16.6 | better | 2.79 | 3.77 |
| Small hospital | risk_weighted | Q-learning v2 | 1 | acuity_first | -43.4 ± 13.7 | worse | 2.79 | 2.03 |
| Small hospital | risk_weighted | Q-learning v2 | 1 | acuity_strict | -35.4 ± 33.8 | tie | 2.79 | 1.98 |
| Small hospital | risk_weighted | Q-learning v2 | 1 | shortest_first | 132.1 ± 18.5 | better | 2.79 | 5.24 |
| Small hospital | risk_weighted | Q-learning (tick discount only) | 1 | random | 144.9 ± 28.8 | better | 2.93 | 5.51 |
| Small hospital | risk_weighted | Q-learning (tick discount only) | 1 | fifo | 22.6 ± 26.6 | tie | 2.93 | 3.77 |
| Small hospital | risk_weighted | Q-learning (tick discount only) | 1 | acuity_first | -64.7 ± 26.0 | worse | 2.93 | 2.03 |
| Small hospital | risk_weighted | Q-learning (tick discount only) | 1 | acuity_strict | -56.7 ± 40.4 | tie | 2.93 | 1.98 |
| Small hospital | risk_weighted | Q-learning (tick discount only) | 1 | shortest_first | 110.7 ± 29.1 | better | 2.93 | 5.24 |
| Small hospital | throughput | DQN | 1 | random | 2.9 ± 1.7 | tie | 6.31 | 5.51 |
| Small hospital | throughput | DQN | 1 | fifo | -3.2 ± 1.8 | tie | 6.31 | 3.77 |
| Small hospital | throughput | DQN | 1 | acuity_first | -1.1 ± 1.5 | tie | 6.31 | 2.03 |
| Small hospital | throughput | DQN | 1 | acuity_strict | 1.1 ± 2.2 | tie | 6.31 | 1.98 |
| Small hospital | throughput | DQN | 1 | shortest_first | -0.2 ± 1.7 | tie | 6.31 | 5.24 |
| Small hospital | throughput | Q-learning | 1 | random | 3.9 ± 1.6 | better | 3.52 | 5.51 |
| Small hospital | throughput | Q-learning | 1 | fifo | -2.3 ± 1.7 | tie | 3.52 | 3.77 |
| Small hospital | throughput | Q-learning | 1 | acuity_first | -0.1 ± 1.7 | tie | 3.52 | 2.03 |
| Small hospital | throughput | Q-learning | 1 | acuity_strict | 2.0 ± 2.1 | tie | 3.52 | 1.98 |
| Small hospital | throughput | Q-learning | 1 | shortest_first | 0.8 ± 1.5 | tie | 3.52 | 5.24 |
| Small hospital | throughput | Q-learning v2 | 1 | random | 3.8 ± 1.5 | better | 5.71 | 5.51 |
| Small hospital | throughput | Q-learning v2 | 1 | fifo | -2.3 ± 1.7 | tie | 5.71 | 3.77 |
| Small hospital | throughput | Q-learning v2 | 1 | acuity_first | -0.2 ± 1.5 | tie | 5.71 | 2.03 |
| Small hospital | throughput | Q-learning v2 | 1 | acuity_strict | 2.0 ± 2.2 | tie | 5.71 | 1.98 |
| Small hospital | throughput | Q-learning v2 | 1 | shortest_first | 0.7 ± 1.5 | tie | 5.71 | 5.24 |
| Small hospital | throughput | Q-learning (tick discount only) | 1 | random | 1.8 ± 1.7 | tie | 2.63 | 5.51 |
| Small hospital | throughput | Q-learning (tick discount only) | 1 | fifo | -4.3 ± 1.9 | worse | 2.63 | 3.77 |
| Small hospital | throughput | Q-learning (tick discount only) | 1 | acuity_first | -2.2 ± 1.6 | tie | 2.63 | 2.03 |
| Small hospital | throughput | Q-learning (tick discount only) | 1 | acuity_strict | -0.1 ± 2.3 | tie | 2.63 | 1.98 |
| Small hospital | throughput | Q-learning (tick discount only) | 1 | shortest_first | -1.3 ± 1.7 | tie | 2.63 | 5.24 |
| Small hospital | fairness | DQN | 1 | random | 13.1 ± 1.9 | better | 3.05 | 5.51 |
| Small hospital | fairness | DQN | 1 | fifo | 0.5 ± 1.9 | tie | 3.05 | 3.77 |
| Small hospital | fairness | DQN | 1 | acuity_first | 16.6 ± 10.8 | tie | 3.05 | 2.03 |
| Small hospital | fairness | DQN | 1 | acuity_strict | 38.4 ± 30.4 | tie | 3.05 | 1.98 |
| Small hospital | fairness | DQN | 1 | shortest_first | 9.2 ± 1.9 | better | 3.05 | 5.24 |
| Small hospital | fairness | Q-learning | 1 | random | 3.8 ± 4.2 | tie | 3.15 | 5.51 |
| Small hospital | fairness | Q-learning | 1 | fifo | -8.8 ± 4.1 | worse | 3.15 | 3.77 |
| Small hospital | fairness | Q-learning | 1 | acuity_first | 7.3 ± 11.5 | tie | 3.15 | 2.03 |
| Small hospital | fairness | Q-learning | 1 | acuity_strict | 29.1 ± 30.5 | tie | 3.15 | 1.98 |
| Small hospital | fairness | Q-learning | 1 | shortest_first | -0.0 ± 4.3 | tie | 3.15 | 5.24 |
| Small hospital | fairness | Q-learning v2 | 1 | random | -4.0 ± 10.1 | tie | 3.27 | 5.51 |
| Small hospital | fairness | Q-learning v2 | 1 | fifo | -16.6 ± 10.0 | tie | 3.27 | 3.77 |
| Small hospital | fairness | Q-learning v2 | 1 | acuity_first | -0.5 ± 14.4 | tie | 3.27 | 2.03 |
| Small hospital | fairness | Q-learning v2 | 1 | acuity_strict | 21.3 ± 32.3 | tie | 3.27 | 1.98 |
| Small hospital | fairness | Q-learning v2 | 1 | shortest_first | -7.9 ± 10.3 | tie | 3.27 | 5.24 |
| Small hospital | fairness | Q-learning (tick discount only) | 1 | random | -15.2 ± 15.2 | tie | 3.17 | 5.51 |
| Small hospital | fairness | Q-learning (tick discount only) | 1 | fifo | -27.8 ± 15.1 | tie | 3.17 | 3.77 |
| Small hospital | fairness | Q-learning (tick discount only) | 1 | acuity_first | -11.7 ± 18.8 | tie | 3.17 | 2.03 |
| Small hospital | fairness | Q-learning (tick discount only) | 1 | acuity_strict | 10.1 ± 34.1 | tie | 3.17 | 1.98 |
| Small hospital | fairness | Q-learning (tick discount only) | 1 | shortest_first | -19.0 ± 15.1 | tie | 3.17 | 5.24 |
| Overloaded | risk_weighted | DQN | 1 | random | 257.5 ± 99.9 | better | 22.57 | 28.18 |
| Overloaded | risk_weighted | DQN | 1 | fifo | 133.9 ± 83.1 | tie | 22.57 | 26.75 |
| Overloaded | risk_weighted | DQN | 1 | acuity_first | 1,060.9 ± 169.3 | better | 22.57 | 37.06 |
| Overloaded | risk_weighted | DQN | 1 | acuity_strict | 2,451.1 ± 213.4 | better | 22.57 | 58.87 |
| Overloaded | risk_weighted | DQN | 1 | shortest_first | 10.8 ± 73.5 | tie | 22.57 | 27.11 |
| Overloaded | risk_weighted | DQN | 2 | random | 247.3 ± 80.6 | better | 22.74 | 28.18 |
| Overloaded | risk_weighted | DQN | 2 | fifo | 123.7 ± 73.5 | tie | 22.74 | 26.75 |
| Overloaded | risk_weighted | DQN | 2 | acuity_first | 1,050.7 ± 172.7 | better | 22.74 | 37.06 |
| Overloaded | risk_weighted | DQN | 2 | acuity_strict | 2,440.9 ± 213.6 | better | 22.74 | 58.87 |
| Overloaded | risk_weighted | DQN | 2 | shortest_first | 0.6 ± 63.9 | tie | 22.74 | 27.11 |
| Overloaded | risk_weighted | Q-learning | 1 | random | -271.0 ± 89.8 | worse | 31.18 | 28.18 |
| Overloaded | risk_weighted | Q-learning | 1 | fifo | -394.7 ± 81.6 | worse | 31.18 | 26.75 |
| Overloaded | risk_weighted | Q-learning | 1 | acuity_first | 532.3 ± 175.1 | better | 31.18 | 37.06 |
| Overloaded | risk_weighted | Q-learning | 1 | acuity_strict | 1,922.5 ± 214.7 | better | 31.18 | 58.87 |
| Overloaded | risk_weighted | Q-learning | 1 | shortest_first | -517.7 ± 75.9 | worse | 31.18 | 27.11 |
| Overloaded | risk_weighted | Q-learning v2 | 1 | random | -164.0 ± 128.3 | tie | 28.55 | 28.18 |
| Overloaded | risk_weighted | Q-learning v2 | 1 | fifo | -287.6 ± 131.9 | worse | 28.55 | 26.75 |
| Overloaded | risk_weighted | Q-learning v2 | 1 | acuity_first | 639.4 ± 205.5 | better | 28.55 | 37.06 |
| Overloaded | risk_weighted | Q-learning v2 | 1 | acuity_strict | 2,029.6 ± 245.0 | better | 28.55 | 58.87 |
| Overloaded | risk_weighted | Q-learning v2 | 1 | shortest_first | -410.7 ± 118.8 | worse | 28.55 | 27.11 |
| Overloaded | risk_weighted | Q-learning (tick discount only) | 1 | random | -359.9 ± 100.7 | worse | 32.21 | 28.18 |
| Overloaded | risk_weighted | Q-learning (tick discount only) | 1 | fifo | -483.5 ± 87.2 | worse | 32.21 | 26.75 |
| Overloaded | risk_weighted | Q-learning (tick discount only) | 1 | acuity_first | 443.5 ± 174.4 | better | 32.21 | 37.06 |
| Overloaded | risk_weighted | Q-learning (tick discount only) | 1 | acuity_strict | 1,833.7 ± 219.6 | better | 32.21 | 58.87 |
| Overloaded | risk_weighted | Q-learning (tick discount only) | 1 | shortest_first | -606.6 ± 81.7 | worse | 32.21 | 27.11 |
| Overloaded | throughput | DQN | 1 | random | 41.5 ± 2.5 | better | 24.75 | 28.18 |
| Overloaded | throughput | DQN | 1 | fifo | 31.8 ± 2.2 | better | 24.75 | 26.75 |
| Overloaded | throughput | DQN | 1 | acuity_first | 107.4 ± 4.9 | better | 24.75 | 37.06 |
| Overloaded | throughput | DQN | 1 | acuity_strict | 144.3 ± 4.8 | better | 24.75 | 58.87 |
| Overloaded | throughput | DQN | 1 | shortest_first | -0.8 ± 1.5 | tie | 24.75 | 27.11 |
| Overloaded | throughput | Q-learning | 1 | random | -15.2 ± 2.9 | worse | 28.83 | 28.18 |
| Overloaded | throughput | Q-learning | 1 | fifo | -24.9 ± 2.3 | worse | 28.83 | 26.75 |
| Overloaded | throughput | Q-learning | 1 | acuity_first | 50.7 ± 4.9 | better | 28.83 | 37.06 |
| Overloaded | throughput | Q-learning | 1 | acuity_strict | 87.7 ± 5.1 | better | 28.83 | 58.87 |
| Overloaded | throughput | Q-learning | 1 | shortest_first | -57.4 ± 2.3 | worse | 28.83 | 27.11 |
| Overloaded | throughput | Q-learning v2 | 1 | random | 22.7 ± 2.7 | better | 28.50 | 28.18 |
| Overloaded | throughput | Q-learning v2 | 1 | fifo | 13.0 ± 2.5 | better | 28.50 | 26.75 |
| Overloaded | throughput | Q-learning v2 | 1 | acuity_first | 88.6 ± 5.1 | better | 28.50 | 37.06 |
| Overloaded | throughput | Q-learning v2 | 1 | acuity_strict | 125.5 ± 4.9 | better | 28.50 | 58.87 |
| Overloaded | throughput | Q-learning v2 | 1 | shortest_first | -19.6 ± 1.7 | worse | 28.50 | 27.11 |
| Overloaded | throughput | Q-learning (tick discount only) | 1 | random | 12.7 ± 2.6 | better | 27.75 | 28.18 |
| Overloaded | throughput | Q-learning (tick discount only) | 1 | fifo | 3.0 ± 2.2 | tie | 27.75 | 26.75 |
| Overloaded | throughput | Q-learning (tick discount only) | 1 | acuity_first | 78.6 ± 5.0 | better | 27.75 | 37.06 |
| Overloaded | throughput | Q-learning (tick discount only) | 1 | acuity_strict | 115.5 ± 5.0 | better | 27.75 | 58.87 |
| Overloaded | throughput | Q-learning (tick discount only) | 1 | shortest_first | -29.6 ± 1.9 | worse | 27.75 | 27.11 |
| Overloaded | fairness | DQN | 1 | random | 486.6 ± 68.3 | better | 27.19 | 28.18 |
| Overloaded | fairness | DQN | 1 | fifo | 196.1 ± 42.8 | better | 27.19 | 26.75 |
| Overloaded | fairness | DQN | 1 | acuity_first | 2,169.9 ± 150.9 | better | 27.19 | 37.06 |
| Overloaded | fairness | DQN | 1 | acuity_strict | 3,157.4 ± 171.3 | better | 27.19 | 58.87 |
| Overloaded | fairness | DQN | 1 | shortest_first | -49.3 ± 27.6 | tie | 27.19 | 27.11 |
| Overloaded | fairness | Q-learning | 1 | random | 240.9 ± 76.6 | better | 30.42 | 28.18 |
| Overloaded | fairness | Q-learning | 1 | fifo | -49.5 ± 47.8 | tie | 30.42 | 26.75 |
| Overloaded | fairness | Q-learning | 1 | acuity_first | 1,924.3 ± 144.7 | better | 30.42 | 37.06 |
| Overloaded | fairness | Q-learning | 1 | acuity_strict | 2,911.8 ± 173.1 | better | 30.42 | 58.87 |
| Overloaded | fairness | Q-learning | 1 | shortest_first | -294.9 ± 34.2 | worse | 30.42 | 27.11 |
| Overloaded | fairness | Q-learning v2 | 1 | random | 317.2 ± 74.3 | better | 23.99 | 28.18 |
| Overloaded | fairness | Q-learning v2 | 1 | fifo | 26.7 ± 53.8 | tie | 23.99 | 26.75 |
| Overloaded | fairness | Q-learning v2 | 1 | acuity_first | 2,000.6 ± 147.1 | better | 23.99 | 37.06 |
| Overloaded | fairness | Q-learning v2 | 1 | acuity_strict | 2,988.0 ± 169.2 | better | 23.99 | 58.87 |
| Overloaded | fairness | Q-learning v2 | 1 | shortest_first | -218.7 ± 40.3 | worse | 23.99 | 27.11 |
| Overloaded | fairness | Q-learning (tick discount only) | 1 | random | -552.0 ± 114.2 | worse | 36.81 | 28.18 |
| Overloaded | fairness | Q-learning (tick discount only) | 1 | fifo | -842.4 ± 92.7 | worse | 36.81 | 26.75 |
| Overloaded | fairness | Q-learning (tick discount only) | 1 | acuity_first | 1,131.4 ± 170.2 | better | 36.81 | 37.06 |
| Overloaded | fairness | Q-learning (tick discount only) | 1 | acuity_strict | 2,118.8 ± 178.3 | better | 36.81 | 58.87 |
| Overloaded | fairness | Q-learning (tick discount only) | 1 | shortest_first | -1,087.9 ± 87.5 | worse | 36.81 | 27.11 |
| Large ED | risk_weighted | DQN | 1 | random | 530.1 ± 31.2 | better | 4.22 | 13.56 |
| Large ED | risk_weighted | DQN | 1 | fifo | 218.5 ± 36.3 | better | 4.22 | 8.49 |
| Large ED | risk_weighted | DQN | 1 | acuity_first | 96.2 ± 76.3 | tie | 4.22 | 5.54 |
| Large ED | risk_weighted | DQN | 1 | acuity_strict | 110.3 ± 95.0 | tie | 4.22 | 5.21 |
| Large ED | risk_weighted | DQN | 1 | shortest_first | 405.4 ± 28.8 | better | 4.22 | 12.24 |
| Large ED | risk_weighted | DQN | 2 | random | 495.4 ± 58.6 | better | 4.40 | 13.56 |
| Large ED | risk_weighted | DQN | 2 | fifo | 183.9 ± 62.8 | better | 4.40 | 8.49 |
| Large ED | risk_weighted | DQN | 2 | acuity_first | 61.6 ± 90.5 | tie | 4.40 | 5.54 |
| Large ED | risk_weighted | DQN | 2 | acuity_strict | 75.7 ± 76.4 | tie | 4.40 | 5.21 |
| Large ED | risk_weighted | DQN | 2 | shortest_first | 370.8 ± 55.7 | better | 4.40 | 12.24 |
| Large ED | risk_weighted | Q-learning | 1 | random | 138.1 ± 85.1 | tie | 9.44 | 13.56 |
| Large ED | risk_weighted | Q-learning | 1 | fifo | -173.4 ± 84.4 | worse | 9.44 | 8.49 |
| Large ED | risk_weighted | Q-learning | 1 | acuity_first | -295.7 ± 121.5 | worse | 9.44 | 5.54 |
| Large ED | risk_weighted | Q-learning | 1 | acuity_strict | -281.6 ± 120.9 | worse | 9.44 | 5.21 |
| Large ED | risk_weighted | Q-learning | 1 | shortest_first | 13.5 ± 90.9 | tie | 9.44 | 12.24 |
| Large ED | risk_weighted | Q-learning v2 | 1 | random | 407.9 ± 47.2 | better | 5.80 | 13.56 |
| Large ED | risk_weighted | Q-learning v2 | 1 | fifo | 96.3 ± 47.6 | better | 5.80 | 8.49 |
| Large ED | risk_weighted | Q-learning v2 | 1 | acuity_first | -25.9 ± 89.9 | tie | 5.80 | 5.54 |
| Large ED | risk_weighted | Q-learning v2 | 1 | acuity_strict | -11.8 ± 103.0 | tie | 5.80 | 5.21 |
| Large ED | risk_weighted | Q-learning v2 | 1 | shortest_first | 283.2 ± 43.9 | better | 5.80 | 12.24 |
| Large ED | risk_weighted | Q-learning (tick discount only) | 1 | random | 201.2 ± 62.6 | better | 8.10 | 13.56 |
| Large ED | risk_weighted | Q-learning (tick discount only) | 1 | fifo | -110.3 ± 66.0 | tie | 8.10 | 8.49 |
| Large ED | risk_weighted | Q-learning (tick discount only) | 1 | acuity_first | -232.6 ± 91.3 | worse | 8.10 | 5.54 |
| Large ED | risk_weighted | Q-learning (tick discount only) | 1 | acuity_strict | -218.5 ± 103.5 | worse | 8.10 | 5.21 |
| Large ED | risk_weighted | Q-learning (tick discount only) | 1 | shortest_first | 76.5 ± 62.1 | tie | 8.10 | 12.24 |
| Large ED | throughput | DQN | 1 | random | 10.1 ± 2.0 | better | 11.36 | 13.56 |
| Large ED | throughput | DQN | 1 | fifo | 3.0 ± 2.2 | tie | 11.36 | 8.49 |
| Large ED | throughput | DQN | 1 | acuity_first | 11.6 ± 4.5 | better | 11.36 | 5.54 |
| Large ED | throughput | DQN | 1 | acuity_strict | 22.5 ± 4.9 | better | 11.36 | 5.21 |
| Large ED | throughput | DQN | 1 | shortest_first | -0.8 ± 2.0 | tie | 11.36 | 12.24 |
| Large ED | throughput | Q-learning | 1 | random | -25.7 ± 3.9 | worse | 8.53 | 13.56 |
| Large ED | throughput | Q-learning | 1 | fifo | -32.9 ± 3.9 | worse | 8.53 | 8.49 |
| Large ED | throughput | Q-learning | 1 | acuity_first | -24.3 ± 5.0 | worse | 8.53 | 5.54 |
| Large ED | throughput | Q-learning | 1 | acuity_strict | -13.3 ± 5.6 | worse | 8.53 | 5.21 |
| Large ED | throughput | Q-learning | 1 | shortest_first | -36.7 ± 3.8 | worse | 8.53 | 12.24 |
| Large ED | throughput | Q-learning v2 | 1 | random | 0.1 ± 2.4 | tie | 10.51 | 13.56 |
| Large ED | throughput | Q-learning v2 | 1 | fifo | -7.1 ± 2.4 | worse | 10.51 | 8.49 |
| Large ED | throughput | Q-learning v2 | 1 | acuity_first | 1.5 ± 4.7 | tie | 10.51 | 5.54 |
| Large ED | throughput | Q-learning v2 | 1 | acuity_strict | 12.4 ± 5.2 | better | 10.51 | 5.21 |
| Large ED | throughput | Q-learning v2 | 1 | shortest_first | -10.9 ± 2.3 | worse | 10.51 | 12.24 |
| Large ED | throughput | Q-learning (tick discount only) | 1 | random | -3.7 ± 2.6 | tie | 7.91 | 13.56 |
| Large ED | throughput | Q-learning (tick discount only) | 1 | fifo | -10.9 ± 3.1 | worse | 7.91 | 8.49 |
| Large ED | throughput | Q-learning (tick discount only) | 1 | acuity_first | -2.3 ± 4.8 | tie | 7.91 | 5.54 |
| Large ED | throughput | Q-learning (tick discount only) | 1 | acuity_strict | 8.6 ± 4.6 | tie | 7.91 | 5.21 |
| Large ED | throughput | Q-learning (tick discount only) | 1 | shortest_first | -14.7 ± 2.5 | worse | 7.91 | 12.24 |
| Large ED | fairness | DQN | 1 | random | 30.2 ± 3.7 | better | 7.63 | 13.56 |
| Large ED | fairness | DQN | 1 | fifo | -0.8 ± 4.5 | tie | 7.63 | 8.49 |
| Large ED | fairness | DQN | 1 | acuity_first | 204.4 ± 87.6 | better | 7.63 | 5.54 |
| Large ED | fairness | DQN | 1 | acuity_strict | 226.9 ± 81.4 | better | 7.63 | 5.21 |
| Large ED | fairness | DQN | 1 | shortest_first | 13.1 ± 3.1 | better | 7.63 | 12.24 |
| Large ED | fairness | Q-learning | 1 | random | -128.2 ± 39.5 | worse | 10.30 | 13.56 |
| Large ED | fairness | Q-learning | 1 | fifo | -159.2 ± 40.0 | worse | 10.30 | 8.49 |
| Large ED | fairness | Q-learning | 1 | acuity_first | 46.0 ± 93.9 | tie | 10.30 | 5.54 |
| Large ED | fairness | Q-learning | 1 | acuity_strict | 68.5 ± 84.7 | tie | 10.30 | 5.21 |
| Large ED | fairness | Q-learning | 1 | shortest_first | -145.3 ± 39.6 | worse | 10.30 | 12.24 |
| Large ED | fairness | Q-learning v2 | 1 | random | 29.5 ± 3.9 | better | 6.58 | 13.56 |
| Large ED | fairness | Q-learning v2 | 1 | fifo | -1.4 ± 5.5 | tie | 6.58 | 8.49 |
| Large ED | fairness | Q-learning v2 | 1 | acuity_first | 203.8 ± 87.9 | better | 6.58 | 5.54 |
| Large ED | fairness | Q-learning v2 | 1 | acuity_strict | 226.3 ± 81.1 | better | 6.58 | 5.21 |
| Large ED | fairness | Q-learning v2 | 1 | shortest_first | 12.5 ± 3.3 | better | 6.58 | 12.24 |
| Large ED | fairness | Q-learning (tick discount only) | 1 | random | -242.5 ± 71.4 | worse | 9.89 | 13.56 |
| Large ED | fairness | Q-learning (tick discount only) | 1 | fifo | -273.4 ± 69.8 | worse | 9.89 | 8.49 |
| Large ED | fairness | Q-learning (tick discount only) | 1 | acuity_first | -68.2 ± 112.0 | tie | 9.89 | 5.54 |
| Large ED | fairness | Q-learning (tick discount only) | 1 | acuity_strict | -45.7 ± 95.9 | tie | 9.89 | 5.21 |
| Large ED | fairness | Q-learning (tick discount only) | 1 | shortest_first | -259.5 ± 70.9 | worse | 9.89 | 12.24 |
| Large ED + surge | risk_weighted | DQN | 1 | random | 288.2 ± 150.9 | tie | 33.29 | 41.02 |
| Large ED + surge | risk_weighted | DQN | 1 | fifo | 338.0 ± 108.9 | better | 33.29 | 42.10 |
| Large ED + surge | risk_weighted | DQN | 1 | acuity_first | 1,579.2 ± 314.8 | better | 33.29 | 57.11 |
| Large ED + surge | risk_weighted | DQN | 1 | acuity_strict | 3,548.4 ± 438.3 | better | 33.29 | 88.35 |
| Large ED + surge | risk_weighted | DQN | 1 | shortest_first | -145.4 ± 116.7 | tie | 33.29 | 39.64 |
| Large ED + surge | risk_weighted | DQN | 2 | random | 582.7 ± 164.8 | better | 28.89 | 41.02 |
| Large ED + surge | risk_weighted | DQN | 2 | fifo | 632.5 ± 121.2 | better | 28.89 | 42.10 |
| Large ED + surge | risk_weighted | DQN | 2 | acuity_first | 1,873.7 ± 309.8 | better | 28.89 | 57.11 |
| Large ED + surge | risk_weighted | DQN | 2 | acuity_strict | 3,842.9 ± 440.9 | better | 28.89 | 88.35 |
| Large ED + surge | risk_weighted | DQN | 2 | shortest_first | 149.1 ± 131.0 | tie | 28.89 | 39.64 |
| Large ED + surge | risk_weighted | Q-learning | 1 | random | -565.3 ± 145.5 | worse | 47.49 | 41.02 |
| Large ED + surge | risk_weighted | Q-learning | 1 | fifo | -515.5 ± 130.3 | worse | 47.49 | 42.10 |
| Large ED + surge | risk_weighted | Q-learning | 1 | acuity_first | 725.7 ± 288.9 | better | 47.49 | 57.11 |
| Large ED + surge | risk_weighted | Q-learning | 1 | acuity_strict | 2,694.9 ± 417.3 | better | 47.49 | 88.35 |
| Large ED + surge | risk_weighted | Q-learning | 1 | shortest_first | -999.0 ± 158.1 | worse | 47.49 | 39.64 |
| Large ED + surge | risk_weighted | Q-learning v2 | 1 | random | 273.3 ± 169.7 | tie | 34.76 | 41.02 |
| Large ED + surge | risk_weighted | Q-learning v2 | 1 | fifo | 323.2 ± 149.3 | better | 34.76 | 42.10 |
| Large ED + surge | risk_weighted | Q-learning v2 | 1 | acuity_first | 1,564.4 ± 303.1 | better | 34.76 | 57.11 |
| Large ED + surge | risk_weighted | Q-learning v2 | 1 | acuity_strict | 3,533.6 ± 438.3 | better | 34.76 | 88.35 |
| Large ED + surge | risk_weighted | Q-learning v2 | 1 | shortest_first | -160.3 ± 168.9 | tie | 34.76 | 39.64 |
| Large ED + surge | risk_weighted | Q-learning (tick discount only) | 1 | random | -1,050.1 ± 154.2 | worse | 54.96 | 41.02 |
| Large ED + surge | risk_weighted | Q-learning (tick discount only) | 1 | fifo | -1,000.3 ± 184.4 | worse | 54.96 | 42.10 |
| Large ED + surge | risk_weighted | Q-learning (tick discount only) | 1 | acuity_first | 240.9 ± 323.7 | tie | 54.96 | 57.11 |
| Large ED + surge | risk_weighted | Q-learning (tick discount only) | 1 | acuity_strict | 2,210.2 ± 401.4 | better | 54.96 | 88.35 |
| Large ED + surge | risk_weighted | Q-learning (tick discount only) | 1 | shortest_first | -1,483.7 ± 198.9 | worse | 54.96 | 39.64 |
| Large ED + surge | throughput | DQN | 1 | random | 78.3 ± 7.8 | better | 40.08 | 41.02 |
| Large ED + surge | throughput | DQN | 1 | fifo | 74.4 ± 7.1 | better | 40.08 | 42.10 |
| Large ED + surge | throughput | DQN | 1 | acuity_first | 161.7 ± 12.4 | better | 40.08 | 57.11 |
| Large ED + surge | throughput | DQN | 1 | acuity_strict | 209.8 ± 14.4 | better | 40.08 | 88.35 |
| Large ED + surge | throughput | DQN | 1 | shortest_first | -6.3 ± 3.0 | worse | 40.08 | 39.64 |
| Large ED + surge | throughput | Q-learning | 1 | random | -89.6 ± 6.1 | worse | 61.35 | 41.02 |
| Large ED + surge | throughput | Q-learning | 1 | fifo | -93.5 ± 5.3 | worse | 61.35 | 42.10 |
| Large ED + surge | throughput | Q-learning | 1 | acuity_first | -6.2 ± 8.4 | tie | 61.35 | 57.11 |
| Large ED + surge | throughput | Q-learning | 1 | acuity_strict | 41.9 ± 9.9 | better | 61.35 | 88.35 |
| Large ED + surge | throughput | Q-learning | 1 | shortest_first | -174.2 ± 9.1 | worse | 61.35 | 39.64 |
| Large ED + surge | throughput | Q-learning v2 | 1 | random | 14.5 ± 3.8 | better | 39.35 | 41.02 |
| Large ED + surge | throughput | Q-learning v2 | 1 | fifo | 10.6 ± 3.9 | better | 39.35 | 42.10 |
| Large ED + surge | throughput | Q-learning v2 | 1 | acuity_first | 97.9 ± 8.8 | better | 39.35 | 57.11 |
| Large ED + surge | throughput | Q-learning v2 | 1 | acuity_strict | 145.9 ± 10.6 | better | 39.35 | 88.35 |
| Large ED + surge | throughput | Q-learning v2 | 1 | shortest_first | -70.2 ± 6.5 | worse | 39.35 | 39.64 |
| Large ED + surge | throughput | Q-learning (tick discount only) | 1 | random | 25.1 ± 4.8 | better | 35.67 | 41.02 |
| Large ED + surge | throughput | Q-learning (tick discount only) | 1 | fifo | 21.1 ± 4.2 | better | 35.67 | 42.10 |
| Large ED + surge | throughput | Q-learning (tick discount only) | 1 | acuity_first | 108.5 ± 9.6 | better | 35.67 | 57.11 |
| Large ED + surge | throughput | Q-learning (tick discount only) | 1 | acuity_strict | 156.5 ± 11.5 | better | 35.67 | 88.35 |
| Large ED + surge | throughput | Q-learning (tick discount only) | 1 | shortest_first | -59.6 ± 4.9 | worse | 35.67 | 39.64 |
| Large ED + surge | fairness | DQN | 1 | random | 979.5 ± 170.0 | better | 42.23 | 41.02 |
| Large ED + surge | fairness | DQN | 1 | fifo | 900.6 ± 143.8 | better | 42.23 | 42.10 |
| Large ED + surge | fairness | DQN | 1 | acuity_first | 3,060.7 ± 342.8 | better | 42.23 | 57.11 |
| Large ED + surge | fairness | DQN | 1 | acuity_strict | 4,473.7 ± 413.3 | better | 42.23 | 88.35 |
| Large ED + surge | fairness | DQN | 1 | shortest_first | -126.9 ± 60.3 | worse | 42.23 | 39.64 |
| Large ED + surge | fairness | Q-learning | 1 | random | -576.1 ± 136.4 | worse | 44.86 | 41.02 |
| Large ED + surge | fairness | Q-learning | 1 | fifo | -655.0 ± 136.0 | worse | 44.86 | 42.10 |
| Large ED + surge | fairness | Q-learning | 1 | acuity_first | 1,505.1 ± 250.3 | better | 44.86 | 57.11 |
| Large ED + surge | fairness | Q-learning | 1 | acuity_strict | 2,918.2 ± 319.4 | better | 44.86 | 88.35 |
| Large ED + surge | fairness | Q-learning | 1 | shortest_first | -1,682.4 ± 199.1 | worse | 44.86 | 39.64 |
| Large ED + surge | fairness | Q-learning v2 | 1 | random | 193.8 ± 136.2 | tie | 34.42 | 41.02 |
| Large ED + surge | fairness | Q-learning v2 | 1 | fifo | 114.9 ± 156.0 | tie | 34.42 | 42.10 |
| Large ED + surge | fairness | Q-learning v2 | 1 | acuity_first | 2,275.0 ± 281.2 | better | 34.42 | 57.11 |
| Large ED + surge | fairness | Q-learning v2 | 1 | acuity_strict | 3,688.1 ± 344.1 | better | 34.42 | 88.35 |
| Large ED + surge | fairness | Q-learning v2 | 1 | shortest_first | -912.5 ± 192.7 | worse | 34.42 | 39.64 |
| Large ED + surge | fairness | Q-learning (tick discount only) | 1 | random | -902.5 ± 146.9 | worse | 55.03 | 41.02 |
| Large ED + surge | fairness | Q-learning (tick discount only) | 1 | fifo | -981.4 ± 164.1 | worse | 55.03 | 42.10 |
| Large ED + surge | fairness | Q-learning (tick discount only) | 1 | acuity_first | 1,178.7 ± 265.3 | better | 55.03 | 57.11 |
| Large ED + surge | fairness | Q-learning (tick discount only) | 1 | acuity_strict | 2,591.8 ± 311.0 | better | 55.03 | 88.35 |
| Large ED + surge | fairness | Q-learning (tick discount only) | 1 | shortest_first | -2,008.8 ± 223.4 | worse | 55.03 | 39.64 |

Notes: the SE covers test-scenario variation for one trained model, not variation between training seeds. Rewards differ in scale, so compare within a reward, not across rewards.

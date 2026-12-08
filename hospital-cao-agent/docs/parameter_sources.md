# Parameter Sources and Grounding (v0.2)

Every number in the simulator is labelled by how well it is grounded:
**Literature** = taken from a published estimate; **Calibrated** = chosen so the simulator matches a published aggregate; **Assumption** = our own choice (varied in `scripts/sensitivity.py`).

Verify every citation yourselves before the final summary. These were located by web search, and details (exact titles, page numbers, definitions) may be off.

| Parameter | Value | Grounding | Source / reasoning |
|---|---|---|---|
| ESI mix of baseline arrivals | 1.8 / 7.8 / 36.3 / 41.9 / 12.2 % | Literature (proxy) | NHAMCS triage "immediacy" categories (immediate, emergent, urgent, semi-urgent, non-urgent) in an NHAMCS-based table, PMC6951392. These are triage categories, not strictly ESI. A different NHAMCS-derived ESI (Theiling et al. 2020, *West J Emerg Med* 21(5):1147-1155) reports level 3 as the largest group at 42.5%. |
| Treatment time by ESI (mean min) | 180 / 150 / 120 / 90 / 60 | Calibrated (interpolated) | Theiling et al. 2020: median length of stay about 200 min for ESI-1 down to about 80 min for ESI-5, with median waits of roughly 14-25 min. We interpolated linearly between the endpoints and subtracted a wait allowance. Spread (lognormal sigma 0.5) is an assumption. |
| ESI-1 length of stay (output check) | 196 min simulated | Validated | Matches the published ~200 min. |
| Mean wait (output check) | about 46 min target; simulated about 47-57 min under triage (large_ed, baseline load) | Validated | NHAMCS-based table (PMC6951392) reports a mean waiting time of 46.1 min across visits. |
| Physician / nurse concurrency | 3 / 4 patients per person | Assumption | Commonly cited ED ratios, not verified here. |
| Staff and bed requirements by ESI | see `config.py` | Assumption | ESI levels 3-5 are defined by expected resource count (handbook), but our slot numbers are invented. |
| Escalation hazard while waiting | mean hours to escalate: 1 / 4 / 12 / 24 / 48 | Assumption (weakest) | No published figure used. Changed once from (1, 2, 5, 8, 12) after the original gave about 60x the published death share. See "Calibration history". |
| Treatment success probability | 90 / 95 / 97 / 99 / 99.5 % | Assumption | Failure of ESI-1 treatment is fatal; others re-queue one level sicker. |
| SIR: R0 | N(1.28, 0.10) per episode, clipped to [0.8, 3.0] | Literature | Biggerstaff et al. 2014, *BMC Infect Dis* 14:480: median seasonal-influenza reproduction number 1.28 (IQR 1.19-1.37). |
| SIR: infectious period | 3 days | Literature | About 2.9 days (95% CI 1.8-4.3) in a fitted influenza model (*J Theor Biol* 2008;254:499-507, Table 1). Three days is also a common SIR assumption. |
| SIR: initial infectious count | median 600 of 150,000 (lognormal) | Assumption | Randomised per episode so each episode starts at a different point in an outbreak. |
| SIR: catchment population | 150,000 | Assumption | Sized so baseline volume is consistent with a large ED. |
| SIR: P(new infection presents to ED) | 0.05 | Calibrated | Chosen so influenza-like illness is about 8% of ED visits on average (AHRQ HCUP Statistical Brief 269, 2016-2018). Simulated: mean 10.1%, range 2-21% across episodes. |
| SIR: ESI mix of outbreak patients | 1 / 5 / 34 / 45 / 15 % | Assumption | Slightly milder than overall mix. |
| Reward weights | see `rewards.py` | Design choice | Not comparable across objectives. |

## Calibration history (disclosure)

1. First v0.2 run: escalation means (1, 2, 5, 8, 12) h gave about 30-45 deaths per 1000 visits, versus roughly 0.5 per 1000 in-hospital deaths in the NHAMCS-based table. The cause was ESI-1 patients waiting about 70 minutes (they need 7 slots at once, with no preemption) against a 1-hour mean time to death.
2. We tried reserving a resuscitation team (`critical_reserve=(3, 4)`). It collapsed the rest of the ED because capacity for ESI 3-5 shrank, so it stays an option (default off) and would need extra staffing.
3. We slowed the hazards to (1, 4, 12, 24, 48) h. Deaths fell to about 10 per 1000 under standard triage, still too high (see limitations).

**Methodological point.** Parameters were adjusted after looking at outputs, but only to match published aggregates (deaths, waits, length of stay), never to make a particular policy win. Keep it that way: tuning the environment until the RL agent looks good is exactly the circularity risk the instructor raised.

## Where the model still disagrees with the literature
- Deaths are still roughly 10x the published share under standard triage.
- ESI-5 length of stay is about 270 min against a published ~80, because low-acuity patients wait several hours under strict priority. Real EDs use fast-track areas that we do not model.
- ESI-1 patients wait about 25 min before starting; real EDs preempt staff and start immediately.

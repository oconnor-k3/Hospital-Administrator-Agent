<!--
---------------------------------------------------------------------------
Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
---------------------------------------------------------------------------
-->

# MDP Specification (v0.2, emergency-department testbed)

Implemented in `src/hospital_cao/env/`. This is an ED resource-allocation **testbed**, not a clinical tool. Parameter provenance is in `docs/parameter_sources.md`.

---------------------------------------------------------------------------
Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this file, as well as debugging syntax issues if the code broke.#
---------------------------------------------------------------------------

## What changed from v0.1 (instructor and TA feedback)
- Deterministic timers replaced by **per-tick probabilities**: waiting patients escalate with a hazard, and treatment succeeds only with some probability.
- Three invented acuity levels replaced by **five ESI levels** with a published mix and published length-of-stay anchors.
- **SIR outbreak layer** drives surges in influenza-like arrivals, with literature-based R0 and infectious period.
- New **large ED** configuration (about 140 patients/day) and a **surge** stress test.
- Staff modelled as **concurrent slots** (a physician covers several patients), which fixes an unrealistic one-patient-per-doctor assumption.

## Time and episode
1 tick = 15 minutes. Episode = 72 hours (288 ticks). Several decisions can happen within one tick; time advances only on the "end turn" action.

## State (observation, `obs_dim = 8 + 3K`, all in [0, 1])
| Feature | Meaning |
|---|---|
| `obs[0..2]` | free physician slots, nurse slots, beds (fraction of capacity) |
| `obs[3]` | fraction of episode elapsed |
| `obs[4..5]` | time of day, encoded as (sin+1)/2 and (cos+1)/2 |
| `obs[6]` | total queue length / 50 (capped) |
| `obs[7]` | outbreak signal: infectious percent of catchment, capped at 1 (0 if SIR off) |
| per slot k < K: occupied, sickness, hours waited / 12 | the K visible waiting patients, ordered by `queue_order` |

Hidden from the agent: remaining treatment time of patients in care, patients beyond the first K, and the true outbreak parameters (R0, state of S/I/R).

## Actions (`Discrete(K+1)`)
- `k in [0, K)`: start the patient in visible slot k.
- `K`: end turn, advance one tick.
- Invalid start (empty slot, insufficient slots/beds): ignored, reward -0.01, no time passes. `info["action_mask"]` marks valid actions.
- After 30 decisions in a tick, time is forced forward.

## Patients and resources (ESI 1 to 5)
| ESI | Needs (doctor slots, nurse slots, beds) | Mean treatment | Mean wait before escalating | P(treatment succeeds) |
|---|---|---|---|---|
| 1 | 3, 4, 1 | 180 min | 1 h (to death) | 90% |
| 2 | 2, 4, 1 | 150 min | 4 h | 95% |
| 3 | 1, 2, 1 | 120 min | 12 h | 97% |
| 4 | 1, 2, 0 | 90 min | 24 h | 99% |
| 5 | 1, 1, 0 | 60 min | 48 h | 99.5% |

Staff supply = doctors x 3 slots, nurses x 4 slots. `critical_reserve=(d, n)` can hold slots back for ESI 1-2 (default off).

## Transitions (per tick)
1. Waiting patients: wait += 1; each escalates one ESI level with probability `1 - exp(-tick_hours / mean_hours)`. An ESI-1 patient "escalating" dies.
2. Patients in care: treatment time is lognormal (sigma 0.5). On completion, success with probability above; otherwise ESI-1 dies and all others re-queue **one level sicker** with wait reset.
3. `t += 1`. Arrivals: Poisson, rate x daily cycle (+/-35%, peak mid-afternoon), ESI drawn from the baseline mix.
4. If `sir_enabled`: one chain-binomial SIR step; each new infection presents to the ED with probability 0.05, with its own ESI mix. R0 and starting prevalence are redrawn every episode.
5. Reward computed from the tick's events.

## Rewards (`HospitalConfig.objective`)
- `risk_weighted`: +10/6/3/1.5/1 per successful treatment by ESI level, -50 per death, -2 per failed treatment, -0.1 x level weight per waiting patient per hour.
- `throughput`: +1 per successful treatment.
- `fairness`: +0.5 per success, quadratic wait penalty, -5 per death.

## Configurations
| File | What it is |
|---|---|
| `small_hospital.yaml` | community ED, about 3 patients/hr, no outbreak |
| `large_ed.yaml` | large ED, about 5.5/hr plus SIR outbreak, lean staffing |
| `surge.yaml` | merge on top of `large_ed`: faster outbreak, higher starting prevalence |
| `overloaded.yaml` | merge to raise baseline arrivals to 4.5/hr |
| `tiny.yaml` | enumerable testbed for tabular Q-learning (`env.tabular_state()`) |

## Baselines
`random`, `fifo`, `acuity_first` (sickest first, greedy about resources), `acuity_strict` (standard ESI priority, holds resources for the top patient), `shortest_first` (throughput-greedy, not clinically acceptable, used as a contrast).

## Baseline results (risk_weighted return, 20 seeded episodes, higher is better)
| Config | random | fifo | acuity_first | acuity_strict | shortest_first |
|---|---|---|---|---|---|
| small_hospital | 189 | 260 | **360** | 335 | 224 |
| large_ed | 210 | 477 | 611 | **698** | 413 |
| large_ed + surge | -1957 | -1480 | -1399 | -2123 | **-966** |
| tiny | -22 | -15 | 15 | **40** | -14 |

Under surge, strict triage collapses: low-acuity patients wait for hours and escalate. No fixed rule is best across loads, which is the case for a learned policy.

## Sensitivity (`scripts/sensitivity.py`, large_ed)
The best baseline changes with the assumptions (acuity_strict, acuity_first, or shortest_first depending on the scenario). Random is almost always worst, and the acuity-based rules are usually top two. **Conclusion: "which fixed heuristic is best" is not robust to our assumed parameters.** A robust claim has to come from an agent trained across randomised parameters (domain randomisation) and evaluated on held-out parameter draws.

## Known limitations
1. **No preemption.** ESI-1 patients wait about 25 min because staff cannot be pulled off other patients.
2. **No fast-track area.** ESI-5 length of stay is about 270 min vs a published ~80.
3. **No typed staff or specialties.** All physicians can treat everyone. The TA's example (a broken foot should not go to a cardiologist) is **not yet addressed**.
4. **Deaths still about 10x the published share** under standard triage (see parameter_sources.md).
5. Escalation hazards and treatment-success probabilities are assumptions, and they drive outcomes.
6. The SIR layer is a well-mixed model driving arrivals, not a contact network and not patient-level disease progression.
7. Only the first K patients in the chosen order are actionable.
8. Beds almost never bind at default sizes (no boarding or admission stage).
9. Rewards are hand-scaled and not comparable across objectives.

# #1896 Research: NHTSA Tesla sudden acceleration petition denial DP23002

Date: December 25, 2026 run. Journalist: Vin Wreckage (Existential Dread).

## Kill test
Genuinely newsworthy: NHTSA denied DP23002 on Dec 4, 2026 and published reasoning Dec 9 (91 FR 80549), second denial on Tesla sudden unintended acceleration, covering an estimated 2.2 million vehicles, with unusually detailed crash-log tables comparing two petition cohorts. Queue check: no DP23002 / sudden unintended entry. Angle is not "Tesla cleared" but the log evidence and the one-pedal foot-behavior mechanism NHTSA itself names.

## Primary sources
1. NHTSA Federal Register denial, 91 FR 80549, Dec 9, 2026, Docket NHTSA-2026-2608: https://www.govinfo.gov/content/pkg/FR-2026-12-09/pdf/2026-24892.pdf
2. ODI closing resume DP23002, closed Dec 4, 2026: https://static.nhtsa.gov/odi/inv/2023/INCLA-DP23002-13233.pdf
3. ODI DP20001 denial (Jan 13, 2021), linked in FR footnote: https://static.nhtsa.gov/odi/inv/2020/INCLA-DP20001-6158.PDF
4. Pedal misapplication science cited by NHTSA: Padmanaban et al. 2013, SAE 2013-01-0446, https://doi.org/10.4271/2013-01-0446 ; Rundus et al. 2023 wagging foot, https://doi.org/10.4271/09-11-01-0001

## Key facts (all FR unless noted)
- Petitioner Dr. Ronald A. Belt, May 12, 2023, supplements May 19/June 5, 2023, more through 2024-2025; DP23002 opened June 29, 2023; asked reconsideration of DP20001 (Brian Sparks petition Dec 19, 2019, denied Jan 13, 2021).
- Closing resume population: est. 2.2M; 2013-2023 Model S, 2015-2023 Model X, 2017-2023 Model 3, 2019-2023 Model Y.
- Brownout hypothesis: inrush current (e.g. electric power steering) dips 12V bus; if dip coincides with ADC recalibration, low reference voltage multiplies accelerator pedal signal 1-6x, even from zero; logs would record it as driver application, no alerts.
- Tesla fault-injection testing July 2023: accel supply 5V fault triggers after 200 ms, shuts down torque, recorded in logs; ADC reference diagnostic also triggers and logs.
- Two crashes Belt cited: both one-pedal driving on descending grades, no meaningful brake until collision, confidential log data showed no low-voltage condition.
- Brake-light stiction hypothesis (2-3 s delay): ODI found master cylinder pressure jumps within a fraction of a second of switch engagement.
- 336 VOQs Jan 2021-Aug 2026, 250 reported collisions (74.4%); closing resume: 63 injury incidents, 94 injuries, 2 fatal incidents, 3 fatalities.
- Vehicle data obtained for 61 of 250 collisions (24.4%).
- Table 2: accelerator >=85% in last 5 s: DP20001 97% (n=118), DP23002 85% (n=61). Peak accelerator within 2 s of collision: 97% vs 93%. No braking: 90% vs 90%.
- Table 1 circumstances: braking-required scenarios 85% DP20001, 77% DP23002, 81% of combined 467; highway limited/no braking 2% vs 0%, combined 1%.
- 38 of 61 drivers (62.3%) said they braked with no corresponding record; all but five of those (33) recorded >=95% accelerator for at least one of six pre-crash increments.
- Only 6 of 61 showed pre-collision brake applications; 2 too late, 4 more than 1 s prior, 3 of those decelerated over 0.3g or stayed stationary, fourth brief brake then accelerator to 50 mph.
- 8 of 61 (13.1%) showed signs of Pedal Misapplication Mitigation intervention, starting at or below 10 mph, speed stayed low despite >=95% accelerator time that would otherwise exceed 40 mph.
- DP20001: about 51% of reviewed crashes within first six months of ownership.
- Fatal cases: Rancho Palos Verdes Aug 30, 2022 Model Y utility pole, log showed appropriate responses then heavy accelerator after regenerative descent toward curve; Conroe, TX Aug 23, 2023 Model 3 parking garage, no vehicle data available, police probable cause driver believed brake applied.
- Brake override: simultaneous pedals cut motor torque; hydraulic brakes independent of motor control.
- One-pedal mechanism: regenerative braking removes coasting feedback, foot hovers/wags between pedals (Rundus 2023); silent rapid acceleration, vehicle hold.
- SAE 2013: pedal misapplication 15x more likely under 15 mph, 78% under 25 mph, 57% distracted/negligent.
- Conclusion: no evidence of hardware design defect in any cited incident; denial does not order recall/remedy; NHTSA keeps reviewing new reports.

## Original calculations
- 336 VOQs / 2.2M est. population = 15.3 reports per 100,000 vehicles over Jan 2021-Aug 2026 window (self-selected reports, not incidence rate; population is estimate, exposure unknown).
- Data coverage 61/250 = 24.4% of reported collisions.
- Driver-claimed braking with no record 38/61 = 62.3%; 33/38 = 86.8% of those at >=95% accelerator.
- PMM signs 8/61 = 13.1%.
- No-braking share identical across cohorts (90% and 90%) despite different petitioners, theories, and sample sizes: the stable number in the whole file.

## Counterargument / limitations
- Belt's strongest point: if the pedal signal itself is corrupted, EDR/log traces are the corrupted signal, so logs cannot exonerate themselves. ODI answer rests on fault-injection diagnostics, absence of low-voltage signs in the two cited crashes, brake pressure timing, and scenario distribution, not logs alone.
- VOQs are allegations, self-selected; 61-log subset may not represent 250 collisions; Conroe fatal had no vehicle data.
- Denial standard is whether to open an investigation, considering resources/priorities/litigation likelihood, not proof no defect ever occurred.
- PMM intervention is inferred from speed traces ("signs"), not confirmed activations.

## Actionable
- No recall or repair from DP23002; check VIN for unrelated recalls at nhtsa.gov/recalls.
- One-pedal drivers: treat parking/queuing as brake-pedal territory, move foot to brake when maneuvering near obstacles; brake override cuts torque when both pedals pressed, so firm brake application is the escape.
- Report any surge to NHTSA hotline 888-327-4236 / VOQ, preserve details; agency says it keeps reviewing.

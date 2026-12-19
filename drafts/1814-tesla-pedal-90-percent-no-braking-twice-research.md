# Research: Tesla pedal misapplication, second denial (#1814)

Journalist: Rex Driverton (investigations)
Date: 2026-12-18

## Angle
NHTSA denied defect petition DP23002 on Dec 4, 2026 (Federal Register notice Dec 9, 91 FR 80549), refusing for a second time to open a sudden unintended acceleration investigation into an estimated 2.2 million 2013-2023 Teslas. Original calculations: 336 owner questionnaires Jan 2021-Aug 2026 = 15.3 reports per 100,000 vehicles in the estimated population; 250 reported collisions (74.4% of reports); vehicle data obtained for 61 crashes (24.4% of reported collisions); 38 of 61 drivers (62.3%) reported braking that the data do not show; Pedal Misapplication Mitigation signs in 8 of 61 (13.1%). Replication hook: no braking in 90% of data-backed crashes in BOTH DP20001 (n=118, denied Jan 13, 2021) and DP23002 (n=61). Kill test: fresh Dec 2026 federal decision, primary-source rich, not in queue (checked tesla/unintended slugs; #1221 is Prius 2010).

## Primary sources
1. NHTSA, Denial of Motor Vehicle Defect Petition DP23002, Federal Register Dec 9, 2026 (91 FR 80549, docket NHTSA-2026-2608): Belt petition May 12, 2023; brownout/ADC hypothesis (1-6x multiplication); Tesla fault-injection testing (5V fault triggers after 200 ms, shuts down torque, logged); 336 VOQs, 250 collisions, 77% braking-required scenarios, 0% highway; 61 crashes with data: 85% accelerator >=85% in last 5 s, 93% peak within 2 s, 90% no braking; 38 claimed braking not recorded; 8 PMM interventions; one-pedal/wagging-foot discussion; manual driving only, Autopilot/FSD excluded; conclusion pedal misapplication, no hardware design defect evidence.
   https://www.govinfo.gov/content/pkg/FR-2026-12-09/pdf/2026-24892.pdf
2. NHTSA ODI closing resume DP23002 (Dec 4, 2026): population 2,200,000 estimated (2013-2023 Model S, 2017-2023 Model 3, 2019-2023 Model Y, 2015-2023 Model X); 336 incidents, 250 crashes/fires, 63 injury incidents, 94 injuries, 2 fatality incidents, 3 fatalities; petition denied and closed.
   https://static.nhtsa.gov/odi/inv/2023/INCLA-DP23002-13233.pdf
3. NHTSA DP20001 denial (Jan 13, 2021), via DP23002 notice: 118 crashes with data; accelerator >=85% in 97%, peak within 2 s in 97%, no braking 90%, late braking 10%; about 51% within first six months of ownership; brake override logic cut torque when both pedals applied.
   https://static.nhtsa.gov/odi/inv/2020/INCLA-DP200016158.PDF
4. Padmanaban, Fitzgerald, Marsh (2013), SAE 2013-01-0446, cited in notice: pedal misapplication 15x more likely under 15 mph; 78% under 25 mph; 57% distracted/negligent.
   https://doi.org/10.4271/2013-01-0446

## Limits / counterargument
- Denial decides only that evidence does not support opening a defect investigation; it does not adjudicate individual crashes or civil claims, and NHTSA says it will keep reviewing new information.
- Vehicle data exist for only 61 of 250 reported collisions; complaint counts are self-selected, not a crash rate, and the 2.2M denominator is an estimate spanning a decade of production.
- Scope is manual driving in 2013-2023 cars; Autopilot/FSD events and newer models/Cybertruck are outside it.
- Strongest counter: petitioner argued the logs themselves could be corrupted by the hypothesized fault, so log-based exoneration is circular; NHTSA answer is fault-injection testing plus brake-system independence (hydraulic brakes, brake override), but Tesla submissions were confidential, so readers cannot inspect raw test data.
- One-pedal driving may genuinely raise pedal-error risk even with no defect; that is a design/human-factors question the denial does not settle.

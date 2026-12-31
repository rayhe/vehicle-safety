# Research #1955: Tesla door handle probe expands to 3.7 million

Date: December 30, 2026. Journalist: Clara Rollover. Kicker: Investigation.

## Kill test
A federal probe that began with one model year of Model Y grew 21.2x in one day to cover nearly every Tesla line, because the failure is architectural, not a bad batch: with the high-voltage system down, every door latch runs on the 12V battery and there is no exterior mechanical override. China already recalled 2.98 million Teslas over emergency door opening and bans hidden handles from 2027, while the US file is still an investigation with Tesla's own complaint count marked confidential. Dated (opened Dec 28), actionable (find your manual releases now, check rear doors actually have one), and distinct from #1086, which covered the absence of an escape law before this expansion.

## Primary sources
1. NHTSA ODI opening resume, Engineering Analysis EA26008, opened December 28, 2026:
   - Population 3,702,444 (estimated): 2013-2026 Model S, 2016-2026 Model X, 2017-2026 Model 3, 2020-2026 Model Y, 2023-2026 Cybertruck.
   - Mechanism: when the high-voltage system is powered down, electronic actuators and latches for exterior and interior handles are powered exclusively by the 12V DC battery. Without that power, entry requires supplying external 12V power to the jump-start leads. A car can have enough power for initial entry, then lose power, disabling handles, preventing reentry and potentially entrapping occupants.
   - Interior mechanical release levers exist, but occupants who cannot locate or operate them are at risk.
   - 34 ODI complaints, entrapment alleged in 29, one injury incident, zero crashes/fires/fatalities in the ODI tally. Tesla submitted data indicating additional relevant incidents; Tesla requested confidential treatment under 49 CFR Part 512, so the manufacturer column reads CONF.
   - Scope expanded to other Tesla models with electronic exterior door handles and no exterior accessible mechanical override. Investigation, not a recall; no defect finding.
   - URL: https://static.nhtsa.gov/odi/inv/2026/INOA-EA26008-95646.pdf
2. NHTSA ODI closing resume, Preliminary Evaluation PE25010, closed December 28, 2026 (upgraded to EA26008):
   - Original scope: 2021 Model Y only, population 174,290 (estimated), opened September 2025.
   - By closing: 23 complaints in that narrow population, entrapment alleged in 22, no injuries.
   - URL: https://static.nhtsa.gov/odi/inv/2025/INCLA-PE25010-57609.pdf
3. Reuters, December 29, 2026, on the expansion and China:
   - NHTSA said four complaints involved parents breaking windows to reach children trapped inside.
   - China ordered its largest-ever recall campaign in August 2026, about 4.3 million vehicles from Tesla and eight other automakers; Tesla accounted for 2.98 million. China plans to ban flush-mounted door handles from 2027. Tesla said it would address China with warning labels for emergency mechanical releases and an over-the-air update to lower windows automatically after a crash.
   - URL: https://www.supplychainbrain.com/industries/automotive/article/16614441/us-regulator-expands-tesla-door-handle-probe-to-37m-vehicles
4. Tesla Model Y Owner's Manual (2020-2024), "Opening Doors with No Power":
   - Front door: pull up the manual door release in front of the window switches.
   - Rear door, if equipped: remove the mat at the bottom of the rear door pocket, press the red tab to remove the access door, pull the mechanical release cable forward.
   - Manual states plainly: "Not all Model Y vehicles are equipped with a manual release for the rear doors."
   - URL: https://www.tesla.com/ownersmanual/2020_2024_modely/en_sg/GUID-AAD769C7-88A3-4695-987E-0E00025F64E0.html

## Original calculations
- Expansion factor: 3,702,444 / 174,290 = 21.2x. Vehicles added by the upgrade: 3,702,444 - 174,290 = 3,528,154.
- Entrapment share of ODI complaints: 29 / 34 = 85.3%. In the original narrow PE population it was 22 / 23 = 95.7%.
- Complaint density: 34 complaints over an estimated 3,702,444 vehicles = 0.92 complaints per 100,000 vehicles in scope. This is a count over an estimated population, not an annual failure rate; exposure time varies by model year and reporting is voluntary.
- US probe vs China Tesla recall: 3,702,444 / 2,980,000 = 1.24, so the US investigation population is about 24% larger than the Tesla portion of China's recall, yet China has a remedy (labels plus software) and the US has an open file.
- Failure-mode split (analytical point): China's remedy targets occupants finding the interior release and windows lowering after a crash. The US file targets loss of low-voltage power with no exterior override, which labels cannot fix for a parent standing outside a locked car.

## Counterargument (full strength)
Thirty-four complaints against 3.7 million vehicles is a tiny reported rate, with one injury and no crashes, fires, or deaths in the ODI tally. Every covered car has interior mechanical releases, the failure needs a dead 12V battery, and an engineering analysis is a fact-finding step, not a defect finding; NHTSA may close it or accept a labeling/software remedy like China's. Complaint counts also rise with publicity, and Tesla's confidential submission might show a denominator of successful manual-release use that never becomes a complaint. None of that helps a child in a car seat, who cannot reach any release, or a parent outside with no exterior override, which is why the entrapment share (85%) matters more than the raw count.

## Limitations
- ODI complaints are allegations, not verified failures; entrapment is alleged in 29 of 34.
- Tesla's own complaint count is confidential (CONF in the resume), so the true incident count is unknown and the 0.92 per 100,000 figure is a floor based on public complaints only.
- Population is an agency estimate across 14 model years; no per-model breakdown in the resume, so model-specific risk cannot be computed.
- China figures (4.3M total, 2.98M Tesla) come via Reuters reporting of the August 2026 campaign, not the Chinese regulator's primary notice.
- Rear-release fitment varies by model and year; the manual quoted is 2020-2024 Model Y. Owners must check their exact car.

## Actionable
Today, in the driveway: find the front manual release (lever ahead of the window switches on Model 3/Y), then check each rear door for a release under the door-pocket mat and confirm your car actually has one; show regular rear passengers where it is. Know that from outside, a dead 12V battery means external power to the jump-start leads, not a key. Report any inoperative-handle incident to NHTSA referencing EA26008.

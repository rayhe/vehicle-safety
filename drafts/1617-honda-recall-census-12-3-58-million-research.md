# Research — #1617: Honda Filed 12 Recalls in 2026. The Biggest Was a Bottle of Tire Sealant.

**Number:** 1617
**Slug:** 1617-honda-recall-census-12-3-58-million
**Journalist:** Rex Driverton (Senior Crash Correspondent — deadpan dark humor, loves paradoxes; a census where the largest recall is a bottle of tire sealant and the smallest is 32 loose seat bolts is his beat)
**Kicker:** Investigation
**Date researched:** 2026-11-28
**Target ship_date:** 2028-12-15 (1 day after #1616's 2028-12-14)

## Angle (1-2 sentences)

Honda filed **12 safety recall campaigns in 2026** covering **3,580,423 recall actions** — 2.76 times the 1,297,144 Honda-brand cars it sold in the US in all of 2025. The largest single recall, 1,048,613 cars, is a bottle of tire sealant whose cap can blow off; the smallest, 32 cars, is a driver's seat that was never bolted down properly; and one campaign, 26V663, re-recalls 4,804 cars that Honda already "fixed" once under 26V366.

## Kill test

- **Genuinely newsworthy?** YES. Honda is the fourth-best-selling brand in America and this is the first company-level census of its 2026 recalls on this site. The count (12) and the total (3.58M actions) are both new numbers, and the census catches three stories no standalone article has told: the tire-kit recall-of-recall, the Odyssey airbag recall Honda sat on for nine years, and the 32-car seat-bolt recall that is the smallest population in the entire census series.
- **Novel on site?** YES. No prior Honda company-level census exists (queue/title grep: Honda appears only in individual recall stories — #1545 S2000, #1593 steering, #1521 Acura ZDX — never counted). The census-series precedent is #1492 (Tesla, 4 campaigns) and #1522 (Mini, 1 campaign, 4 cars). Honda at 12 campaigns / 3.58M actions is the largest census total in the series by population.
- **3+ primary sources?** YES. (1) NHTSA recalls API, api.nhtsa.gov, queried live this run: 18 model spellings x 9 model years (~162 queries) + S2000/Prelude checks + a 72-query Acura cross-sweep; raw results saved at drafts/1617-honda-recall-census-raw.json. (2) NHTSA acknowledgment letters RCAK-26V332-8189 and RCAK-26V365-6495 (populations 98,892 and 880,514, with per-model breakdowns). (3) NHTSA owner letters RCONL-26V112-1906 and RCONL-26V054-5365. (4) Independent aggregators consumersun.com/honda-recalls and ridetruth.com/blog/honda-recalls-2026 (count cross-checks). (5) Honda's own 2025 US sales release via hondanews.com (1,297,144 Honda-brand units). (6) Court and investigation records for 26V227 (Carr et al. v. Honda, N.D. Cal. No. 5:26-cv-04431; NHTSA PE25-018).
- **Verdict:** PROCEED.

## Primary sources

1. **NHTSA recalls API** (api.nhtsa.gov/recalls/recallsByVehicle) — census conducted Nov 28, 2026. Method: models Accord, Civic, CR-V, HR-V, Pilot, Odyssey, Ridgeline, Passport, Prologue, Accord Hybrid, Civic Hybrid, CR-V Hybrid, Insight, Clarity, CR-Z, Fit, Element, Pilot Hybrid, Odyssey Hybrid queried make+model+modelYear for 2019-2027 (~162 queries); 90 HTTP 400s (no-records semantics, documented in #1492: the API 400s when no recall records exist for a model-year). Kept campaigns with NHTSA campaign number 26Vxxx and ReportReceivedDate in calendar 2026; deduped by campaign number. **Result: 11 campaigns.** Raw: drafts/1617-honda-recall-census-raw.json. https://www.nhtsa.gov/recalls
2. **The S2000 catch (API-gap lesson, same class as #1522's 25V717).** The API sweep missed 26V749 because "S2000" was not in the model list and the campaign covers 2004-2005 model years, outside the 2019-2027 sweep window. Found via the consumersun aggregator cross-check, then verified live via API (make=honda, model=S2000, modelYear=2004: 26V749000, ReportReceivedDate 12/11/2026). Census total corrected 11 -> 12. The 26V749 story itself was told standalone by #1545 (Clara Rollover, Nov 20); the census counts it and cites that article.
3. **Acura cross-sweep (72 queries: 8 models x 9 years).** 7 Acura 26V campaigns; 6 are shared Honda/Acura campaigns already in the Honda 12; only 26V735 (Acura ZDX brake software, 14,648) is Acura-only. It is excluded from the Honda census and was covered by #1521. American Honda therefore filed **13 car/SUV campaigns in 2026 total** (12 Honda-naming + 1 Acura-only).
4. **NHTSA acknowledgment letter RCAK-26V332-8189 (May 28, 2026).** 26V332: 98,892 units; seat weight sensor may crack and short circuit, air bags may deploy unintentionally during a crash; expands previous recall 24V064; 16 Honda/Acura model lines listed. https://static.nhtsa.gov/odi/rcl/2026/RCAK-26V332-8189.pdf
5. **NHTSA acknowledgment letter RCAK-26V365-6495 (June 9, 2026).** 26V365: **880,514 units**; rear subframe may corrode at suspension mounting points in 22 states + DC; per-model: Pilot 463,253 / Ridgeline 110,070 / MDX 217,517 / Passport 89,674 (sums to exactly 880,514). https://static.nhtsa.gov/odi/rcl/2026/RCAK-26V365-6495.pdf
6. **NHTSA owner letters RCONL-26V112-1906 and RCONL-26V054-5365.** 26V112: instrument cluster and infotainment display may go blank while driving; FMVSS 101/111/305 noncompliance; radio control module software update, ~2 hours, free. 26V054: driver's seat cushion frame bolts improperly torqued; FMVSS 207 noncompliance; replace seat cushion frame, free. https://static.nhtsa.gov/odi/rcl/2026/RCONL-26V112-1906.pdf and https://static.nhtsa.gov/odi/rcl/2026/RCONL-26V054-5365.pdf
7. **ConsumersUn, "Honda Recalls 2026" (checked Nov 17, 2026 against NHTSA's recall data file).** Lists 14 Honda+Acura car/SUV recalls in the Nov 17, 2025 - Nov 17, 2026 window and 7 Honda motorcycle recalls; per-campaign populations used for 26V054 (32), 26V112 (65,135), 26V227 (440,830), 26V306 (59,887), 26V366 (1,048,613), 26V423 (325,588), 26V424 (3,933), 26V663 (4,804), 26V721 (635,808). Reconciles with the census: 12 Honda + 26V735 Acura-only = 13 in calendar 2026; the 14th is a late-2025 25V filing inside consumersun's 12-month window. https://consumersun.com/honda-recalls
8. **RideTruth, "Honda Recalls 2026" (data as of Oct 24, 2026).** 10 campaigns through Oct 8 — exactly the census's first 10, in the same order; confirms the count at that date and the per-model listings. The 11th and 12th (26V721 Oct 29, 26V749 Nov 12) postdate it. https://ridetruth.com/blog/honda-recalls-2026
9. **Honda, "American Honda Rides Record Sales of Light Trucks and Electrified Models to Post Sales Increase in 2025" (Jan 5, 2026).** American Honda 1,430,577 units in 2025 (+0.5%, best since 2021); Honda brand 1,297,144 (+0.4%); Acura 133,433; CR-V 403,768 (second straight year over 400,000, 54% hybrid). https://hondanews.com/en-US/releases/american-honda-rides-record-sales-of-light-trucks-and-electrified-models-to-post-sales-increase-in-2025
10. **26V227 court and investigation record.** NHTSA Preliminary Evaluation PE25-018 opened Oct 28, 2025 after 18 consumer complaints incl. 2 injury reports; Honda decided Apr 2, 2026; 130 warranty claims and 25 injury reports as of Apr 2, 2026, no deaths. Class action Carr et al. v. Honda Motor Company, Ltd. et al., No. 5:26-cv-04431 (N.D. Cal.); Honda moved to dismiss July 27, 2026. NHTSA denied petition DP26-005 (2011-2017 Odysseys) Sept 28, 2026. Sources: schmidtandclark.com Honda Odyssey recall pages; nextappszone.com. https://www.schmidtandclark.com/honda-odyssey-recall-lawsuit
11. **26V721 per-model split (CDG Recall Tracker, Nov 20, 2026).** TLX 75,598 + MDX 177,100 + Pilot 383,110 = 635,808; 146 warranty claims, 1 injury, no deaths as of Oct 22, 2026. https://news.dealershipguy.com/p/car-dealership-guy-automaker-recall-tracker

## The numbers

### The 2026 census: 12 campaigns, 3,580,423 recall actions

| Campaign | Filed | Population | Defect |
|---|---|---|---|
| 26V054 | Jan 29, 2026 | 32 | Driver's seat cushion frame bolts improperly torqued; seat may come unsecured in a crash (FMVSS 207) |
| 26V112 | Feb 26, 2026 | 65,135 | Prologue/ZDX software: instrument cluster and infotainment display may go blank while driving (FMVSS 101/111/305) |
| 26V227 | Apr 9, 2026 | 440,830 | Odyssey SRS software: side/curtain airbags can fire over potholes and speed bumps |
| 26V306 | May 14, 2026 | 59,887 | Prologue/ZDX rearview camera may display distorted or blank image |
| 26V332 | May 21, 2026 | 98,892 | Front passenger seat weight sensor may crack and short; airbags may deploy unintentionally in a crash; expands 24V064 |
| 26V365 | Jun 4, 2026 | 880,514 | Rear subframe corrosion at suspension mounts, 22 salt-belt states + DC |
| 26V366 | Jun 4, 2026 | 1,048,613 | Tire repair kit sealant bottle cap can blow off under pressure |
| 26V423 | Jul 1, 2026 | 325,588 | Odyssey rearview camera: water intrusion, image may fail; expands 20V438 |
| 26V424 | Jul 1, 2026 | 3,933 | 2026 Pilot/Passport rear subframe bolts improperly tightened |
| 26V663 | Oct 8, 2026 | 4,804 | Re-recall: tire kit nozzles already fixed under 26V366; cap can still blow off |
| 26V721 | Oct 29, 2026 | 635,808 | EPS software can drop into failsafe, losing power steering assist |
| 26V749 | Nov 12, 2026 | 16,387 | 2004-2005 S2000 fuel flange joint may separate and leak (see #1545) |

- **Total recall actions: 3,580,423.** Sum: 32 + 65,135 + 440,830 + 59,887 + 98,892 + 880,514 + 1,048,613 + 325,588 + 3,933 + 4,804 + 635,808 + 16,387 = 3,580,423. Verified by addition in this run.
- **Scale:** 3,580,423 / 1,297,144 Honda-brand US sales in 2025 = **2.76x**. Honda recalled nearly three cars for every one it sold last year. (Recall actions, not unique vehicles — see Limitations.)
- **The biggest is the smallest problem.** 26V366, the tire sealant kit, is 1,048,613 actions — **29.3%** of the entire census. A bottle of goo outsizes the steering recall (635,808, 17.8%) and the rust recall (880,514, 24.6%).
- **The smallest is 32 cars.** 26V054 covers 32 vehicles across five model lines (2023 Accord/Accord Hybrid, 2024 HR-V, Pilot, Acura Integra). The smallest of the twelve campaigns, and smaller than any single campaign in the Tesla census (173 Cybertrucks, #1492) or the Polestar census (213 cars, #1520).
- **The recall of the recall.** 26V663 (Oct 8) re-recalls 4,804 hybrids and fuel-cell CR-Vs whose tire kits were already remedied under 26V366 (June 4). The fix did not fix it: 4,804 / 1,048,613 = **0.46%** of the first recall's population came back four months later.
- **Two campaigns, same day, same system.** June 4 brought both 26V365 (rust) and 26V366 (tire kit): 1,929,127 actions in one day, 53.9% of the year's total.
- **The Odyssey got three recalls.** 26V227 (airbags), 26V332 (seat sensor, shared), 26V423 (camera): the minivan appears in three of the twelve campaigns.
- **The Prologue got two recalls in three months** (26V112 Feb 26, 26V306 May 14) — both shared with the Acura ZDX, both about screens going blank. Honda's first EV and its Acura twin share a GM platform (Ultium) and, apparently, its software.
- **The steering recall is the sequel.** 26V721 (635,808, EPS software failsafe) follows Honda's October 2024 steering-gearbox recall 24V744 (1,693,199 vehicles, worm-wheel friction). Different failure mode (software vs. gearbox), same system, two years apart.

### The Odyssey airbag timeline (26V227)

| Date | Event |
|---|---|
| 2017 | Honda first learns of unexpected Odyssey airbag deployments |
| 2021 | Honda concludes the issue does not present a safety concern |
| Oct 28, 2025 | NHTSA opens PE25-018 after 18 complaints, incl. 2 injury reports |
| Apr 2, 2026 | Honda determines a safety-related defect exists; recall approved |
| Apr 9, 2026 | 26V227 filed: 440,830 Odysseys, 2018-2022 |
| Jul 27, 2026 | Honda asks the court to dismiss the Carr class action |
| Sept 28, 2026 | NHTSA denies petition DP26-005 (2011-2017 Odysseys) |

- 130 warranty claims and 25 injury reports as of Apr 2, 2026; no deaths. The defect: incorrect SRS deployment parameters let a pothole or speed bump read as a side collision.
- Nine years from first knowledge to recall. Four years from Honda's own "not a safety concern" conclusion to the recall NHTSA's investigation forced.

### Census-series context

- Honda is the largest single-year census by population in the series: 3,580,423 actions vs. Tesla's 14,782 (#1492), Mini's 4 Minis in a 428-car group campaign (#1522), Acura's 14,648 for 26V735 (#1521). For scale, Honda's one-year total is larger than the six-year, six-campaign Ford backup-camera tally (3,368,065) from #1516 — one year of Honda recalls outsizes six years of Ford camera recalls.
- Campaign count: 12, vs. Kia's 9 (#1519), Ford's 85 in 2026 (per Detroit Free Press, cited in #1522's counterargument), Tesla's 4. Honda sits mid-pack on count and first on population — the campaigns are big because they cover decade-old model-year ranges, not because Honda files often.

## Original contribution (Rex's math and synthesis)

1. **The 12-campaign, 3,580,423-action census with corrected vocabulary.** Found by a ~162-query API sweep plus the S2000 catch (26V749, found via aggregator cross-check after the sweep missed it — same API-gap class as #1522's 25V717) plus a 72-query Acura cross-sweep that closes the shared-campaign question (only 26V735 is Acura-only). No prior article has summed Honda's 2026 campaigns.
2. **The 2.76x scale ratio.** 3,580,423 recall actions against 1,297,144 Honda-brand US sales in 2025. The year's recalls cover nearly three times the cars Honda sold.
3. **The 26V365 population correction.** ConsumersUn lists 965,561 for 26V365; the NHTSA acknowledgment letter (RCAK-26V365-6495) and the CDG tracker both say 880,514, and the per-model split (463,253 + 110,070 + 217,517 + 89,674) sums to exactly 880,514. The 965,561 figure is wrong; the census uses 880,514.
4. **The recall-of-recall ratio.** 26V663's 4,804 is 0.46% of 26V366's 1,048,613 — the June fix failed on roughly 1 in 217 cars it touched.
5. **The Odyssey nine-year timeline.** Assembled from the Part 573 chronology, the PE25-018 record, and the Carr docket: first knowledge 2017, internal dismissal 2021, NHTSA investigation 2025, recall 2026, lawsuit pending.
6. **The June 4 double.** Two campaigns filed the same day totaling 1,929,127 actions — 53.9% of the year's census in a single day.

## Limitations

- The census counts campaigns filed Jan 1 – Nov 28, 2026. Late filings will move the count; the article must date the census.
- Campaign populations count recall actions, not unique vehicles. The same car appears in multiple campaigns (a 2026 Pilot can be in 26V054, 26V332, 26V365, 26V424, and 26V721), and 26V663's 4,804 cars are a subset of 26V366's 1,048,613. The 3,580,423 total is actions, not cars. The article must say so.
- The NHTSA API indexes campaigns by make/model/year of the vehicles covered. The sweep's 90 HTTP 400s are the API's no-records signal (documented in #1492), but a campaign indexed under an untested spelling or model year outside 2019-2027 could still hide — which is exactly how 26V749 was nearly missed. Mitigations: the consumersun/ridetruth cross-checks (both reconcile to 12 Honda + 26V735), the Acura cross-sweep, and the S2000 check. A campaign could still hide; the article should note the census is as of Nov 28, 2026.
- The 26V365 population uses the RCAK figure (880,514), not consumersun's 965,561. The per-model arithmetic supports 880,514; if NHTSA later amends the count, the census total moves by the difference.
- No FARS model-level fatality data is used; this is a recall census, not a fatality-rate story. Do not import Honda fatality rates as if they applied to these vehicles.
- The 26V721 "sequel" framing compares a 2026 software recall with the October 2024 steering-gearbox recall; they are different failure modes in the same system, not the same defect recurring.
- Honda motorcycle recalls (7 campaigns in the same 12-month window per consumersun) are excluded: this is a car/SUV census, per series precedent (Harley got its own census, #1517).
- Injury/claim counts (26V227: 130 claims, 25 injuries; 26V721: 146 claims, 1 injury) are as of the Part 573 filing dates and will have moved since.

## Strongest counterargument

Twelve campaigns and 3.58 million actions sounds like a disaster, and it is mostly not one. The two biggest campaigns are a bottle of tire sealant and rust on decade-old trucks in salt states — no crashes, no injuries, no deaths in either filing. The Odyssey airbag recall, the one with 25 injuries, is a software calibration Honda fixed with a reprogram. Honda found most of these defects itself, filed them promptly once decided, and the remedies are free. Compare the count with the context: Honda sold 1.43 million cars in 2025 and has roughly 15 million of its vehicles on American roads; 3.58 million recall actions across a decade of model years is the system working at scale, not a brand falling apart. The article must grant all of this fully, then answer it: the count is not the scandal, the timeline is. Honda knew about the Odyssey airbags in 2017, decided in 2021 it was not a safety concern, and recalled only after NHTSA opened an investigation in 2025. A tire kit that needs recalling twice in four months is a fix that did not work the first time. And a 32-car recall for seat bolts that were never torqued is a factory that shipped cars with a safety-critical fastener loose. Both sentences are true at the same time.

## Actionable guidance (required)

- **If you own a 2023-2026 Accord Hybrid or CR-V Hybrid, or a 2025-2026 CR-V Fuel Cell EV:** check your VIN at nhtsa.gov/recalls for **26V366** (tire repair kit) and, if you already had the 26V366 fix done, **26V663** (the October re-recall). The cap can blow off the sealant bottle while you use it. The fix is a free nozzle/bottle replacement.
- **If you own a 2018-2022 Odyssey:** check for **26V227** (airbags can fire over potholes — free SRS reprogram), **26V332** (seat weight sensor), and, for 2018-2020, **26V423** (rearview camera water intrusion). Three recalls, three free fixes, one VIN check.
- **If you own a 2023-2025 Pilot, 2021-2025 Acura TLX, or 2022-2024 Acura MDX:** check for **26V721** (power steering software failsafe — 635,808 cars). The fix is a free control-unit reprogram. One injury is on the record; do not wait for the letter.
- **If you own a 2016-2022 Pilot, 2017-2023 Ridgeline, 2019-2023 Passport, or 2014-2020 Acura MDX in a salt-belt state (22 states + DC):** check for **26V365** (rear subframe corrosion). The fix is a free inspection plus a reinforcement kit.
- **If you own a 2024-2025 Prologue:** check for **26V112** (screens can go blank while driving) and **26V306** (rearview camera distorted or blank). Both are free software/camera fixes.
- **If you own a 2004-2005 S2000:** see #1545 — **26V749** (fuel flange joint, 16,387 cars). Check the VIN before paying collector money for one.
- **Buying a used Honda:** verify all open campaigns on the specific VIN at nhtsa.gov/recalls, not just the Carfax. A car that shows 26V366 as complete may still have 26V663 open — the 2026 re-recall exists precisely because some June fixes did not hold.

## Killed angles (do not resurrect)

- **"Honda recalled 3.58 million cars, therefore Honda is unsafe."** Killed: the total is recall actions across a decade of model years, not unique vehicles, and the two biggest campaigns have zero crashes/injuries/deaths. The article's thesis is the timeline and the re-recall, not the raw total.
- **26V735 (Acura ZDX brakes) as a Honda census entry.** Killed: Acura-only campaign, covered by #1521. The Honda census counts campaigns naming a Honda-badged vehicle; 26V735 names only the ZDX.
- **Honda motorcycle recalls as census entries.** Killed: 7 campaigns in the window, separate division, separate series precedent (#1517 Harley). Note as excluded scope at most.
- **The 26V365 population as 965,561.** Killed: consumersun's figure; the RCAK letter and the per-model sum both say 880,514. Use 880,514.
- **26V721 as "the same steering defect as 2024."** Killed: different failure mode (EPS software failsafe vs. steering gearbox). Same system, different defect — say exactly that.
- **The S2000 recall as a new discovery.** Killed: #1545 told it standalone on Nov 20. The census counts 26V749 and cites #1545; it does not re-report the flange story.

## References (for article)

1. NHTSA recalls API — 2026 Honda census (~162 queries + S2000/Prelude checks + 72-query Acura cross-sweep; raw: drafts/1617-honda-recall-census-raw.json). https://www.nhtsa.gov/recalls
2. NHTSA, acknowledgment letter RCAK-26V332-8189, May 28, 2026 (98,892 units). https://static.nhtsa.gov/odi/rcl/2026/RCAK-26V332-8189.pdf
3. NHTSA, acknowledgment letter RCAK-26V365-6495, June 9, 2026 (880,514 units). https://static.nhtsa.gov/odi/rcl/2026/RCAK-26V365-6495.pdf
4. NHTSA, owner letter RCONL-26V112-1906, April 2026. https://static.nhtsa.gov/odi/rcl/2026/RCONL-26V112-1906.pdf
5. NHTSA, owner letter RCONL-26V054-5365, March 2026. https://static.nhtsa.gov/odi/rcl/2026/RCONL-26V054-5365.pdf
6. ConsumersUn, "Honda Recalls 2026: Current List and How to Check Your VIN" (checked Nov 17, 2026). https://consumersun.com/honda-recalls
7. RideTruth, "Honda Recalls 2026: Every NHTSA Campaign, by Model" (data as of Oct 24, 2026). https://ridetruth.com/blog/honda-recalls-2026
8. Honda, "American Honda Rides Record Sales of Light Trucks and Electrified Models to Post Sales Increase in 2025," Jan 5, 2026 (Honda brand 1,297,144; American Honda 1,430,577). https://hondanews.com/en-US/releases/american-honda-rides-record-sales-of-light-trucks-and-electrified-models-to-post-sales-increase-in-2025
9. Schmidt & Clark, "Honda Odyssey Lawsuit — Injuries & Claims" (26V227: 130 claims, 25 injuries; Carr et al. v. Honda, No. 5:26-cv-04431; PE25-018). https://www.schmidtandclark.com/honda-odyssey-recall-lawsuit
10. CDG Recall Tracker (Nov 20, 2026) — 26V721 per-model split and claim counts; 26V365 per-model split. https://news.dealershipguy.com/p/car-dealership-guy-automaker-recall-tracker
11. The Crash Report #1545, "Honda Is Recalling the S2000. The Cars Are 21 Years Old." (26V749). https://www.vehicle-safety.org/stories/1545-s2000-fuel-flange-21-year-recall
12. The Crash Report #1521, Acura ZDX brake recall-of-recall (26V735). https://www.vehicle-safety.org/stories/1521-acura-zdx-brake-recall-of-recall-26v735
13. NHTSA, Fatality Analysis Reporting System (FARS). https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars

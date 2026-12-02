# Research — #1631: Ford Escape/Bronco Sport carbon monoxide leak (26V782)

**Slug:** `1631-ford-escape-bronco-sport-carbon-monoxide-catalyst-crack`
**Journalist:** Dale Impactor III (toxicology desk — carbon monoxide poisoning is literally his beat; least-used journalist in the last 30, 2 appearances)
**Kicker:** Investigation
**Date:** December 2, 2026

## Angle (1–2 sentences)
Ford announced today that 704,152 Escapes and Bronco Sports can leak carbon monoxide into the cabin through a cracked catalytic converter, worst when the car sits idling. It is the same two nameplates, the same 1.5-liter engine, and nearly the same fleet Ford recalled 501 days ago because cracked fuel injectors could set the same cars on fire — the first defect smelled like gasoline, this one has no smell at all, and the fix is not expected until August 2027.

## Self-critique gate
- Surprising after 1,630 articles? Yes: announced December 2, 2026 (today); first CO-in-cabin recall on the site for a current-production Ford nameplate; the original contribution is the full 1.5L crack lineage (six campaigns, four distinct cracking parts, 1,705 days) plus the population math (26V782 covers 9,881 more vehicles than 25V467) plus the Explorer irony (NHTSA spent six years, EA17002, concluding Explorer cabins did not have a CO problem — while examining cracked mani-cats — and now Ford concedes a cracked catalyst does exactly that in 704,152 different cars).
- Real data with sources? Yes: NHTSA recalls API (primary, both campaign summaries quoted verbatim), Reuters Dec 2, 2026, Torque News on the $570M injector recall cost, CDC/Annals of Emergency Medicine CO mortality figures, NHTSA EA17002 closing summary.

## Kill test — PASS
- **Duplicate screen (queue title/slug/note grep + drafts full-text grep, Dec 2, 2026):** zero hits for "26v782", "704,152", "704152", "25v467", "injector" anywhere in the queue. "carbon monoxide" hits only #852 (Forest River camper CO recalls) and an undated CO-detector piece — different vehicles, different defect. "bronco sport" has zero queue hits at all. Nearest neighbors:
  - #852 (Forest River Vibe, fourth CO recall) — RV propane, not a car exhaust defect.
  - #1527 (Honda stop-start second probe) — different maker, different system.
  - #1620 (Ram Classic ABS) — different defect.
  - #1630 (Gillig electric bus neutral drop) — different vehicle class, yesterday's article.
- Killed this run, all already covered or too thin:
  - Honda stop-start EA (1,033,632 cars, Nov 13) — #1527, Nov 16.
  - Ford Explorer side-airbag burns PE26008 (1.2M) — #1590.
  - Toyota RAV4 PHEV power loss 26V659 (30,978) — #1233, Oct 21 (same campaign number, same population).
  - Hyundai Ioniq 9 power-seat trap 26V588 — #933 (covers Ioniq 9 26V588000 explicitly).
  - Rivian rearview camera 26V597 (98,828) — #977 (same population).
  - VW Tiguan stall 26V587 (49,958) — #951 (same population).
  - JLR hybrid stall 26V599 (23,677) — #1352.
  - Ram ProMaster steering water ingress (265,512) — #1104/#1148.
  - Dodge Durango wrong engine 26V760 (15 cars) — #1603.
  - Dodge Durango tail lights 26V701 (13,330) — #1329.
  - Ford Ranger rearview camera 26V605 (11,405) — #994/#1075/#1128 (counterfeit capacitor).
  - Ford F-150 tailgate cable 26S78 (30,123) — #1297.
  - Jeep Compass tire-speed 26V772 (81,541) — #1627.
  - BMW 26V733 water-pump fire (720,796) — #1490/#1548/#1595.
  - Honda Takata 26V765 (810,592) — #1550/#1583. Genesis GV80 ball joint 26V766 (188 cars) — too small alone.
  - Lincoln Nautilus/Corsair hybrid neutral shift (Dec 2) — #1321/#1356 covered the same defect family (anti-rust oil / neutral shift, 11,623 hybrids).
  - Porsche Panamera/911 airbag fires on its own 26V762 (14,345, Nov 19) — genuinely uncovered, held as backup; the Ford CO story is bigger, fresher (today), and has the lineage angle.

## Facts (verified)
- **26V782000, report received Nov 24, 2026; announced Dec 2, 2026 (NHTSA API, primary):** "Ford Motor Company (Ford) is recalling certain 2020–2022 Escape and 2021-2024 Bronco Sport vehicles equipped with 1.5L engines. The catalytic converter may develop cracks and allow carbon monoxide to leak inside the vehicle cabin, especially when the vehicle sits idling." Consequence: "A carbon monoxide leak inside the cabin increases the risk of injury or death from carbon monoxide poisoning." Remedy: "The remedy is currently under development. Interim letters, notifying owners of the safety risk, are expected to be mailed December 11, 2026. Additional letters will be sent once the remedy is available, anticipated in August 2027." Ford number 26S84. VINs became searchable on NHTSA.gov on December 2, 2026. Component: ENGINE AND ENGINE COOLING:EXHAUST SYSTEM:EMISSION CONTROL:CATALYTIC CONVERTER. Population: 704,152 (Reuters, Dec 2, 2026).
- **The part:** a cracked catalyst inlet cone lets untreated exhaust gas, including carbon monoxide, escape before the converter and enter the cabin instead of flowing out the tailpipe. The risk is worst at idle, when there is no airflow to carry the gas away and the car is often sitting with the occupants inside it.
- **25V467000, report received Jul 11, 2025 (NHTSA API, primary):** "Ford Motor Company (Ford) is recalling certain 2021-2024 Bronco Sport and 2020-2022 Escape vehicles equipped with 1.5L engines. A fuel injector may crack and leak fuel inside the engine compartment." Consequence: fire. Remedy: software update plus replacement of the high-pressure fuel rail assembly and fuel injectors. "This recall expands and replaces previous recall numbers 22V-859, 24V187, and 25V165. Vehicles previously remedied under 22V-859, 24V187, and 25V165 will need to have the new final remedy performed once it is available." Interim letters mailed Aug 29, 2025; final remedy anticipated July 2026. NHTSA action number RQ24008 (a recall query forced it). Population 694,271 (339,044 Bronco Sports + 355,227 Escapes, per Ford's filing via Torque News). Ford told investors the recall would cost $570 million (Torque News, earnings call).
- **The injector saga, four rounds:** 22V859 (Nov 19, 2022 — fuel injector crack, fire; folded in all 22V191 oil-separator vehicles), 24V187 (2024 round, referenced in 25V165), 25V165 (Mar 14, 2025 — vehicles "previously repaired incorrectly" under 22V859 or 24V187), 25V467 (Jul 11, 2025 — final fix, new injectors + fuel rail). Ford identified injector cracking on 8 vehicles experiencing underhood fire, 6 of which did not have updated engine control software (Torque News, from the Part 573 report). "A fuel leak may result in fuel odor both outside and inside the vehicle" — the fire defect announced itself by smell.
- **The full 1.5L crack lineage (same engine, same two nameplates):** 22V191 (Mar 25, 2022 — engine oil separator housing may crack, oil leak, fire risk), 22V859 (Nov 2022 — fuel injector crack), 24V187 (2024 — injector again), 25V165 (Mar 2025 — incorrectly repaired injectors), 25V467 (Jul 2025 — injector final), 26V782 (Nov 2026 — catalytic converter crack, CO). Six campaigns, four distinct cracking parts, one engine family.
- **Carbon monoxide, the numbers (CDC / Annals of Emergency Medicine, 2023, 2005–2018 data):** unintentional non-fire CO poisoning causes at least 430 deaths a year in the United States, approximately 101,847 emergency department visits, and 14,365 hospitalizations annually. CO is colorless and odorless; early symptoms (headache, dizziness, nausea) mimic flu or fatigue, which is why it kills people who are asleep or idling in a closed car.
- **The Explorer irony (NHTSA EA17002, Jul 27, 2017 – Jan 18, 2023):** NHTSA reviewed 6,500+ consumer complaints about exhaust odors in 2011–2017 Ford Explorer cabins, tested vehicles, and closed the six-year investigation in January 2023 without a recall, finding that accurately measured CO levels "fall below current accepted health standards" after Ford's field service action. The investigation explicitly "examined the effects of cracked exhaust mani-cats on the measured CO levels." The highest measured levels were traced to police upfitter sealing issues, not the exhaust itself. Three deaths and 657 alleged injuries were in the complaint file. Ford now concedes, in its own Part 573 filing, that a cracked catalyst can leak CO into the cabin of 704,152 Escapes and Bronco Sports.

## Original calculations (show the math)
1. **9,881 more cars this time:** 704,152 (26V782) − 694,271 (25V467) = 9,881. The CO recall covers nearly the same fleet as the fire recall, plus about ten thousand more vehicles. Same nameplates, same model years, same 1.5L engine — the overlap is the story.
2. **501 days between poisons:** Jul 11, 2025 (25V467 filed) → Nov 24, 2026 (26V782 filed) = 501 days, about 16.5 months. The fire fix was still rolling out (final remedy anticipated July 2026) when the CO defect was filed.
3. **Six crack recalls in 1,705 days:** Mar 25, 2022 (22V191) → Nov 24, 2026 (26V782) = 1,705 days, about 4 years 8 months. One engine family, six campaigns, four parts that crack: oil separator, fuel injector (four rounds), catalytic converter. The pattern is not a bad part; it is a bad habit of parts cracking on the same engine.
4. **Eight months with no fix, starting now:** interim letters Dec 11, 2026; remedy anticipated August 2027. That is roughly 8 months of driving a car Ford knows can leak CO into the cabin, and it starts at the beginning of winter — remote-start season, when cars idle longest with people inside them.
5. **$570 million for the last one:** the injector recall alone cost Ford $570 million (earnings call via Torque News). The CO recall's cost is unannounced, but the population is larger (704,152 vs 694,271), and the remedy does not exist yet.

## Strongest counterargument (full strength)
704,152 sounds enormous, but no injuries, crashes, or deaths are cited in the public NHTSA summary for 26V782 — the filing states a risk, not a body count, and a cracked catalyst cone is a long way from a measured CO poisoning. Ford found this itself and filed voluntarily, the remedy timeline (August 2027) is an estimate, and most of these cars will never develop the crack at all. The Explorer comparison is also unfair in one direction: NHTSA spent six years measuring Explorer cabins and found the CO levels safe, which is evidence Ford's exhaust systems are generally fine, not evidence of a cover-up. And the "six recalls" lineage inflates the count — four of the six are the same fuel-injector defect being re-fixed, so the engine really has three problems (oil separator, injector, catalyst), not six. The honest answer: all true, and the article should say so. But three distinct parts cracking on one engine in under five years, the newest one leaking an odorless poison into the cabin at idle with no fix for eight months, is still the story — especially because the previous defect at least smelled like gasoline, and this one does not smell like anything.

## Limitations (what this does NOT prove)
- No injury, crash, or death count appears in the public NHTSA summary for 26V782; do not assert anyone was poisoned. The consequence is the stated risk.
- The 9,881 population delta is arithmetic on the two published totals; the two campaigns' VIN populations are not published side by side, so do not assert a specific overlap count beyond "nearly the same fleet."
- The 24V187 campaign details (month, population) were not retrieved directly; it is cited only as referenced in 25V165's remedy text ("previously repaired incorrectly under recall numbers 22V-859 or 24V-187").
- The $570 million figure is Ford's earnings-call statement as reported by Torque News, not a NHTSA figure; attribute it.
- The August 2027 remedy date is NHTSA's "anticipated" date from the 26V782 summary; Ford could beat it or miss it.
- The Explorer EA17002 summary is NHTSA's closing statement; the three deaths and 657 injuries were allegations in the complaint file, not findings.
- CO mortality figures (430 deaths, ~101,847 ED visits) are national all-cause unintentional non-fire estimates from the CDC/Annals of Emergency Medicine 2005–2018 study, not vehicle-specific numbers.

## Actionable takeaways
- If you own a 2020–2022 Escape or 2021–2024 Bronco Sport with the 1.5L engine: check your VIN at nhtsa.gov/recalls right now — VINs became searchable December 2, 2026, nine days before the interim letters go out. The check is free and takes a minute.
- Until the fix exists: do not idle the car with the windows closed, do not remote-start it in a closed garage, and do not sit in it warming up with the heater running. The risk is worst at idle, which is exactly what winter invites.
- If you smell exhaust in the cabin, or anyone in the car develops a headache, dizziness, or nausea that clears up outside the car: stop driving, ventilate, get fresh air, and call a doctor if symptoms persist. CO has no smell — an exhaust smell means untreated gas is already inside.
- If you were already in for the injector recall (25V467): this is a different defect on the same car. Getting the injectors replaced does not fix the catalyst, and the catalyst recall has no remedy yet — the letters will come separately.
- File a complaint at nhtsa.gov if you have smelled exhaust or felt ill in one of these cars. Complaint counts are what turn a voluntary filing into a forced timeline.

## Sources (3+ primary)
1. NHTSA recalls API (primary), 2021 Bronco Sport — https://api.nhtsa.gov/recalls/recallsByVehicle?make=ford&model=bronco%20sport&modelYear=2021 (26V782000 and 25V467000 summaries quoted verbatim, including report dates, remedies, letter dates, August 2027 remedy estimate)
2. Reuters, "Ford recalls more than 704,000 US vehicles over potential carbon monoxide leak inside cabin," Dec 2, 2026 — https://www.reuters.com/legal/litigation/ford-recalls-more-than-704000-us-vehicles-over-potential-carbon-monoxide-leak-2026-12-02/ (704,152 population, catalyst inlet cone, interim letters Dec 11, 2026)
3. Torque News, "Ford's Huge Bronco Sport Recall Put a Major Dent in What Could Have Been Record Profits" — https://www.torquenews.com/3768/fords-huge-bronco-sport-recall-put-major-dent-what-could-have-been-record-profits ($570M cost, 339,044 + 355,227 split, 8 underhood fires, fuel odor as only warning)
4. CDC / Annals of Emergency Medicine, "Morbidity and Mortality of Unintentional Carbon Monoxide Poisoning: United States 2005 to 2018" — https://pmc.ncbi.nlm.nih.gov/articles/PMC9975060/ (at least 430 deaths, ~101,847 ED visits, 14,365 hospitalizations annually)
5. NHTSA EA17002 closing summary (Explorer exhaust odor investigation, 2017–2023) — https://www.nhtsa.gov/vehicle/2013/FORD/EXPLORER/SUV/AWD (6,500+ complaints, cracked mani-cats examined, closed Jan 2023 without recall); AP via Insurance Journal — https://www.insurancejournal.com/news/national/2023/01/23/704204.htm (1.47M Explorers, three deaths and 657 injuries alleged in complaints)
6. NHTSA recalls database — https://www.nhtsa.gov/recalls (VIN lookup)

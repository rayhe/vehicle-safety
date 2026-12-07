# Research — #1674: Ford's Same-Day Twin Recalls: One Engine, Poison In, Fuel Out

**Slug:** 1674-ford-one-engine-two-recalls-poison-fire
**Journalist:** Dale Impactor III (Toxicology Desk — carbon monoxide is literally his beat)
**Date:** 2026-12-06
**Kicker:** Investigation

## The hook

On November 24, 2026, Ford filed TWO safety recalls on the SAME day for the SAME engine in the SAME two SUVs. One recall says exhaust gas — including carbon monoxide — leaks INTO the cabin. The other says gasoline leaks OUT of the fuel pump onto hot engine parts. Ford's own internal numbers are consecutive: 26S83 (fuel pump) and 26S84 (carbon monoxide). One engine, two failure modes, two opposite directions, one filing day.

Then on December 4, Ford quietly amended the big recall to DELETE its own assurance that the defect posed "no risk while driving." NHTSA asked Ford to describe the injury risk more clearly. Ford complied by deleting the sentence.

## The two recalls

### 26V782 — carbon monoxide (the big one)
- Filed November 24, 2026; NHTSA consumer alert December 2, 2026
- Population: **704,152** — 270,179 Ford Escape 2020–2022 + 433,973 Ford Bronco Sport 2021–2024, all 1.5L engines
- Defect: cracked catalyst inlet cone (thermo-mechanical fatigue at the inlet-cone weld) lets untreated exhaust, including CO, enter the cabin, especially during extended stationary idling
- Deaths: 2 occupants found dead January 2026 in a parked 2021 Bronco Sport in Ohio; Ford learned of the deaths in July 2026 and could not inspect the vehicle to confirm the defect's role
- Defect estimate: **18%** of recalled vehicles ≈ **126,747** vehicles actually cracked (704,152 × 0.18 = 126,747.36)
- Reports: 6,959 warranty/field reports (Aug 6, 2020–May 29, 2026, 6,843 distinct vehicles); first 2023 review closed on 169 claims
- Remedy: NONE yet — under development, expected August 2027; interim letters Dec 11–15, 2026; second notice August 2027; dealer notice targets July 30, 2027 for repair instructions
- Ford number 26S84; VIN lookup opened December 2, 2026
- Context: NHTSA says it learned of the defect through oversight under the November 2024 consent order ($165M civil penalty, second-largest in NHTSA history, for late rearview-camera recalls and incomplete information)

### 26V776 — fuel pump bolt (the tiny one)
- Filed November 24, 2026 (same day); VINs searchable December 1, 2026
- Population: **6 vehicles** — 2025–2026 Escape and Bronco Sport
- Defect: high-pressure fuel pump mounting bolt may have been tightened improperly; pump can loosen and leak fuel
- Consequence: fuel leak + ignition source (hot engine components) = fire risk
- Remedy: dealers replace the HPFP and cam cover, free; owner letters expected December 10, 2026
- Ford number 26S83; 6 fuel-system owner complaints on file before the filing
- Parts: HPFP P2GE-9D376-AA, bolts W716591-S437, 1.5L MPC engine

## Original arithmetic (the novel contribution)

1. **Consecutive internal numbers, same filing day.** 26S83 and 26S84. Ford's recall desk filed a 6-car fuel leak and a 704,152-car poisoning on the same day for the same 1.5L engine. The NHTSA campaign numbers are NOT consecutive (26V776 vs 26V782) because Ford filed other campaigns that week (26V777 IPC blank, 26V781 connecting rod, 26V784 Zeekr brake light).
2. **Combined distinct population: 704,158.** No overlap — 26V782 covers MY2020–2024, 26V776 covers MY2025–2026. 704,152 + 6 = 704,158.
3. **117,000-to-1 ratio.** The big recall is 117,359x the small one (704,152 / 6 = 117,358.7). Same engine, same day, same failure family (fluids going where they shouldn't), populations differing by five orders of magnitude.
4. **The remedy gap.** The 6-car recall has a fix ready now (swap the pump and cam cover). The 704,152-car recall has no fix until August 2027 — roughly 19 months after the two deaths, 8+ months from filing. Owners of the poisoned cars wait; owners of the six leaky cars get new parts.
5. **The deleted assurance.** Nov 24 filing: "no risk while driving." Dec 4 amendment: sentence gone, after NHTSA asked Ford to describe the injury risk more clearly. The only thing Ford's own filing now promises is that prolonged idling is dangerous — it no longer promises driving is safe. Ten days from assurance to retraction.
6. **The scope question.** A 2021 Bronco Sport owner with the 2.0L engine reported exhaust in the cabin on December 2 (ODI 11781899) — same symptom, same model year, outside the recall because the recall is 1.5L-only. A 2022 Bronco Sport owner reported exhaust odor while warming up (ODI 11781850). The 1.5L boundary is a filing decision, not a physical one: the catalyst inlet cone weld is a design, and the 2.0L cars share the platform.
7. **The count discrepancy.** Ford's Dec 2 dealer notice lists 697,251 U.S. vehicles — 6,901 fewer than the federal report's 704,152. Ford gives no explanation (MotorAlmanac).

## FARS context (honest)

The site's FARS dataset (2014–2023, 337 models with 50+ deaths) contains NO row for the Escape or the Bronco Sport — neither model clears the 50-death cutoff as a distinct model entry in that extract. That is not a safety claim; it means this article's numbers come from the recall filings, not from FARS fatality rates. The deaths here are two people in a parked car, not a crash-rate story — which is the point: the car killed its occupants while standing still.

## Limitations

- The two January 2026 deaths are "potentially related" — Ford could not inspect the vehicle and NHTSA has not confirmed causation. The article must say so.
- The 18% defect estimate is Ford's; it cannot tell any individual owner whether their converter is cracked.
- ODI complaints are unverified owner accounts; the 2.0L complaint proves a symptom report exists, not that the 2.0L has the same defect.
- The 6-vehicle fuel-pump recall may grow if Ford finds more affected builds; population is as-filed Nov 24.
- NHTSA's public recalls API returned 503 from this environment, so campaign details were verified against the Part 573 PDF text (via Reuters/NHTSA), the NHTSA consumer alert, and MotorAlmanac's Dec 5 reading of the amended Part 573 — not a live API pull.

## Strongest counterargument

Six cars is not a story, and a 704,152-car recall already has three Crash Report articles (#1631, #1662, #1669). The counter: none of those three mention 26V776, the consecutive filing numbers, or the December 4 amendment deleting the driving-safety assurance. The new facts are the pair and the retraction, not the recall itself. And the 6-car recall matters precisely because it shows Ford's own quality system catching a torque error on the same engine line while the bigger defect ran for 1,407 days — the small recall is the control group that proves the big one was catchable.

## Actionable takeaways

- Own a 2020–2022 Escape or 2021–2024 Bronco Sport with the 1.5L: check your VIN at nhtsa.gov/recalls NOW (searchable since Dec 2). If you smell exhaust, hear louder exhaust, or see a check-engine light, call a dealer immediately — do not wait for the December 11 letter.
- Do not idle in a closed garage or enclosed area. Ford and NHTSA both say this explicitly.
- Own a 2025–2026 Escape/Bronco Sport: check your VIN too — the 6-car fuel-pump recall is small but the fix is ready, letters go out December 10.
- Own a 2.0L Bronco Sport with exhaust smell in the cabin: report it to NHTSA (888-327-4236) — you are outside the recall, and complaints are how the scope gets revisited.
- The CO fix is not coming until August 2027. That is the timeline to plan around.

## Sources (3+ primary)

1. NHTSA, Part 573 Safety Recall Report 26V782 (Ford, Nov 24, 2026; amended Dec 4, 2026) — https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26V782-9154.pdf
2. NHTSA, Consumer Alert: Ford Recalls 700K Vehicles for Lethal Carbon Monoxide Risk While Idling (Dec 2, 2026) — https://www.nhtsa.gov/press-releases/ford-recall-carbon-monoxide-risk
3. NHTSA recalls database, campaign 26V776000 (reported Nov 24, 2026) — https://www.nhtsa.gov/recalls
4. Reuters, "Ford recalls more than 704,000 US vehicles over potential carbon monoxide leak inside cabin" (Dec 2, 2026) — https://www.reuters.com/legal/litigation/ford-recalls-more-than-704000-us-vehicles-over-potential-carbon-monoxide-leak-2026-12-02/
5. MotorAlmanac, "2021–24 Ford Bronco Sport, 2020–22 Escape carbon monoxide recall" (Dec 5, 2026; reads the amended Part 573, dealer notice, ODI complaints 11781850/11781899) — https://www.motoralmanac.com/news/2026-12-05-2021-24-ford-bronco-sport-2020-22-escape-carbon-monoxide-recall/
6. USA Today, "Urgent Ford recall after 2 deaths, more than 700K vehicles affected" (Dec 3, 2026) — https://www.usatoday.com/story/cars/recalls/2026/12/03/ford-recall-bronco-escape-toxic-fumes/93068730007/
7. NHTSA FARS — https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars

## Duplicate screen (killed)

- Ford 26V782 standalone: #1631, #1662, #1669 (all three cover the CO recall; none cover 26V776 or the Dec 4 amendment — this article's novelty is the pair + retraction, not the recall)
- Porsche 26V762: #1633/#1665
- Jeep DP26015: #1639
- BMW X3 pedestrian: #1624
- Durango 26V760: #1603
- Explorer 26V774: #1672; Rivian 26V790: #1670; Ford IPC 26V777: #1653; Zeekr 26V784: #1654
- Genesis GV80 26V766 ball joint: #1632 (standalone) — not used here
- 2026 recall year census: #1673; December part-one census: #1664

# Research — #1639: NHTSA defect petition, 2023 Jeep Grand Cherokee / Grand Cherokee L electric brake booster

**Slug:** `1639-jeep-grand-cherokee-brake-booster-petition`
**Journalist:** Mia Crumplezone (safety engineering editor — the story's core is a brake-assist mechanism: a displaced pedal position sensor inside an electric booster)
**Kicker:** Investigation
**Date:** December 3, 2026

## Angle (1–2 sentences)
NHTSA opened a defect petition today, December 3, 2026, covering an estimated 261,685 model-year 2023 Jeep Grand Cherokee and Grand Cherokee L SUVs after drivers reported the electric brake booster failing: a pedal position sensor slips out of place, power assist drops away, and the pedal goes hard. The complaint trail in NHTSA's own database starts in May 2023 — 1,290 days before the petition — and the nameplate's fatality record is unremarkable, which is exactly the point: a brake that needs twice the leg force rarely kills anyone on paper, because most drivers still stop, just later.

## Self-critique gate
- Surprising after 1,638 articles? Yes: announced today (Dec 3, 2026); first defect-petition story on the site built from a same-day NHTSA complaints-API pull rather than a press release; the original contribution is the complaint archaeology (5 verified exact-mechanism complaints, May 2023–June 2026, with ODI numbers, plus the 21-campaign recall census for the 2023 Grand Cherokee) and the FARS paradox (Grand Cherokee rate 0.51, below the 337-model median of 0.54 — a statistically ordinary nameplate carrying a brake defect FARS cannot see, because FARS counts deaths, not near-misses).
- Real data with sources? Yes: Reuters Dec 3, 2026 (primary news); NHTSA complaints API queried Dec 3, 2026 (primary, 412 Grand Cherokee + 106 Grand Cherokee L complaints, ODI numbers quoted); NHTSA recalls API (primary, 21 campaigns touching the 2023 Grand Cherokee); FARS 2014–2023 via fars_output.js (primary, Grand Cherokee 1,161 deaths / 0.51 per 100M VMT).

## Kill test — PASS
- **Duplicate screen (queue title/slug/note grep + drafts full-text grep, Dec 3, 2026):** zero hits for "261,685", "261685", "brake booster" as a Jeep defect (only #790 GM eBoost, different maker), "electric brake", "pedal position sensor". "Grand Cherokee" hits are coil-spring recalls (#847/#858/#865/#891, 23V413/26V051/26V562 — third spring recall) and the Jeep recall census #1508, none of them brake. "Defect petition" hits: #952 Ford Edge coolant DP26008, #971 BMW 540i wear-vs-failure, #1124 Grand Highlander grille, #1205 Tesla robotaxi school zone — all different vehicles and defects. "Waymo 26E087" is #1619. Nearest neighbors:
  - #790 (GM eBoost, 1M brakes fail mid-stop) — same failure class (loss of brake assist), different maker, different booster supplier chain; cited as precedent, not overlap.
  - #952 (Ford Edge coolant petition DP26008) — same regulatory instrument, different system.
  - #1631 (Ford Escape/Bronco Sport CO, 26V782) — yesterday's story, different defect.
- Killed this run, all already covered or too thin:
  - Ford 26V782 CO recall (704,152) — #1631, Dec 2.
  - Porsche/BMW airbag 26V762/26V757 — #1633, Dec 2.
  - IIHS driver death rates, July 30, 2026 release (Rio 170, Versa 164, Q7 0) — #993/#1446/#1449/#1635 already used it.
  - IIHS commercial van/pickup crash prevention — #1629, Dec 1.
  - IIHS Mazda3 vs Silverado paradox — Silverado's M/P/A failures already tabulated in #1621.
  - NHTSA 2024 fact sheets (older population DOT HS 813 839, rural/urban 813 828) — #1600/#1421/#1406.
  - BMW M3/M4 turbocharger oil line 26V775 (3 cars), Tiffin mirrors 26V771 (17), Ram ProMaster fan 26V773 (88, expansion of 25V720) — too small alone, no pattern partner.
  - Waymo 26E086/26E087 — #1619, Nov 29.

## Facts (all verified Dec 3, 2026)
- **The petition:** NHTSA opened a defect petition Dec 3, 2026, covering an estimated 261,685 model-year 2023 Jeep Grand Cherokee and Grand Cherokee L SUVs, to evaluate electric brake booster assemblies. Alleged mechanism: the pedal position sensor in the electric brake booster becomes displaced, resulting in excessive brake pedal pressure. NHTSA statement: "A defect petition has been opened to evaluate the issue and determine whether to grant or deny the petition." A petition is the first step; it does not mean a recall will follow. No petition (DP) number had been published in searchable sources as of this writing — do not invent one.
- **What the part does:** an electric brake booster uses an electric motor, not engine vacuum, to amplify the driver's foot force. If the sensor misreads pedal position, assist drops away; the hydraulic brakes still work, but only with far greater leg force. NHTSA: "A power brake assist system failure could result in extended braking distance and higher risk of a crash."
- **The complaint trail (NHTSA complaints API, queried Dec 3, 2026; 412 Grand Cherokee + 106 Grand Cherokee L complaints on file):** five complaints describe the petition's exact failure mode — loss of power brake assist / hard pedal / booster module:
  1. ODI 11523878, May 23, 2023 — "I lost power steering and the brakes (felt like bricks when I tried to stop the vehicle). The vehicle never slowed and continued at 35 MPH. I had to swerve to not hit other vehicles."
  2. ODI 11603787, July 20, 2024 — "While driving lost the power brakes making stopping vehicle incredibly difficult having to apply excessive force to brake pedal and shift into neutral to stop. Vehicle could not be driven for service and needed to be towed. If my wife had been driving her car, she would not be able to stop."
  3. ODI 11626761, Nov 22, 2024 — "brakes virtually not functional. This has now occurred 3 times... Booster module replaced..."
  4. ODI 11693418, Sept 13, 2025 (Grand Cherokee L) — dealer "diagnosed that the power brake booster was faulty, the vehicle had no brakes."
  5. ODI 11754867, June 1, 2026 — "When we applied the brakes, there was no assist, we had to depress the pedal all the way down and basically stand on it to slow down."
  - Two more brake complaints in the set describe pedal-to-floor (hydraulic-side) failures, a different mechanism — ODI 11744285 (June 6, 2026, crashed into three parked cars) and ODI 11557538 (Nov 21, 2023). Do not conflate them with the booster mechanism.
  - Most of the 74 brake-tagged complaints (59 Grand Cherokee + 15 Grand Cherokee L) are AEB phantom-braking or 4xe hybrid electrical issues, not the booster. The five above are the verified exact-mechanism subset.
- **Recall census (NHTSA recalls API, 2023 Grand Cherokee):** 21 campaigns touch the model year, 23V336 through 26V562 — including three rear coil-spring recalls (23V413, 26V051, 26V562), two back-over camera recalls, the 4xe battery recalls (25V576, 25V741), and an airbag control-module software recall (26V328). The 2023 Grand Cherokee is already one of the most-recalled single model years on the site.
- **FARS (2014–2023, all Grand Cherokee model years pooled):** 1,161 deaths, 2,637 crashes, rate 0.51 deaths per 100M VMT, fleet 1,837,500. The 337-model median rate is 0.54; Grand Cherokee sits at 0.94x the median — statistically ordinary. For scale, the Cherokee is 1.73 and the Wrangler 0.84. Toxicology: 5,879 drivers, 20.8% any impairment.
- **Arithmetic (all computed Dec 3, 2026):**
  - Earliest exact-mechanism complaint (May 23, 2023) to petition (Dec 3, 2026): **1,290 days**.
  - Most recent exact-mechanism complaint (June 1, 2026) to petition: 185 days.
  - 5 verified complaints / 261,685 vehicles = 0.0019% — a small numerator, which is why the petition matters: NHTSA's decision will turn on whether the failure mode is systematic, not on complaint volume.
  - 518 total complaints / 261,685 = 0.20% of the petition population has filed any complaint.
  - 261,685 is 14.2% of the FARS Grand Cherokee fleet estimate (1,837,500, all model years) — the petition covers one model year, not the nameplate.

## Original contribution
1. Same-day complaints-API archaeology: the five ODI-numbered complaints above, with the 1,290-day trail from first report to petition — nobody else has published this linkage yet (Reuters and the wire copies carry no complaint history).
2. The 21-campaign recall census for the 2023 Grand Cherokee, showing the brake petition lands on a model year already recalled three times for the same coil spring.
3. The FARS paradox: a 0.51 fatality rate (below median) on a nameplate now facing a brake petition — FARS counts deaths, and a hard pedal usually produces a near-miss, not a body. The defect lives in the gap between "stopped" and "stopped in time."

## Strongest counterargument
A defect petition is the weakest regulatory signal NHTSA issues — a citizen asked, and NHTSA agreed to look. NHTSA may deny it after review, as it has denied petitions before (#971 BMW 540i is the site's own precedent for a petition that went nowhere). Five verified complaints out of 261,685 vehicles is a thin numerator, and the hydraulic brakes never stop working: a strong driver can still stop the car. Most of the 74 brake-tagged complaints are unrelated failure modes. The honest read: this is a watch-list story, not a recall story, and the article must say so in the lede, not the footnotes.

## Limitations
- No DP petition number, complaint count, crash count, or injury count from NHTSA's petition notice had been published as of Dec 3, 2026; Reuters is the only primary news source and it is thin. The article must not present petition counts it does not have.
- The NHTSA complaints API returns the complaint set as filed; it may truncate or lag, and complaint text is self-reported and unverified. The five-complaint subset is my classification by failure-mode language, not NHTSA's.
- FARS figures pool all Grand Cherokee model years (2014–2023); no 2023-model-year-specific fatality rate exists in the site's data. The 0.51 rate describes the nameplate, not the petition population.
- Whether the displaced sensor is a design defect, an assembly defect, or a wear item is unknown; Stellantis has not commented in any source found.

## Actionable insight
If you drive a 2023 Grand Cherokee or Grand Cherokee L: a brake pedal that suddenly feels hard, or needs far more force than usual, is the symptom — pull over, do not keep driving, and file a complaint at nhtsa.gov (your report is literally what a defect petition is built from). Check your VIN at nhtsa.gov/recalls for the 21 existing campaigns, especially the coil-spring recalls if you have not had them done. If the pedal ever goes hard, shifting to neutral and standing on the pedal is what the July 2024 complainant did to stop — know that before you need it.

## Sources
1. Reuters, "NHTSA opens defect petition into over 261,000 Jeep vehicles over electric brake booster failure," Dec 3, 2026. https://www.reuters.com/business/autos-transportation/nhtsa-opens-defect-petition-into-over-261000-jeep-vehicles-over-electric-brake-2026-12-03/
2. NHTSA complaints API, api.nhtsa.gov/complaints/complaintsByVehicle (make=jeep, model=grand cherokee / grand cherokee l, modelYear=2023), queried Dec 3, 2026. ODI numbers 11523878, 11603787, 11626761, 11693418, 11754867 (exact-mechanism); 11744285, 11557538 (pedal-to-floor, different mechanism).
3. NHTSA recalls API, api.nhtsa.gov/recalls/recallsByVehicle (make=jeep, model=grand cherokee, modelYear=2023), queried Dec 3, 2026 — 21 campaigns, 23V336–26V562.
4. NHTSA FARS 2014–2023 via fars_output.js — Grand Cherokee: 1,161 deaths, 2,637 crashes, rate 0.51/100M VMT; 337-model median rate 0.54.
5. NHTSA FARS database. https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars
6. NHTSA recalls database. https://www.nhtsa.gov/recalls
7. Site precedent: #790 GM eBoost brake-assist failure; #952 Ford Edge coolant petition DP26008; #971 BMW 540i defect petition; #847/#858/#865/#891 Grand Cherokee coil-spring recalls.

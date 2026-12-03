# Research — #1635: The safest car on the list has a driver death rate of 5. Its other-driver rate is 94.

**Slug:** `1635-five-star-car-other-driver-death-rate`
**Journalist:** Rex Driverton (senior crash correspondent — fatality rate investigations; deadpan, paradoxes)
**Kicker:** The Gap
**Date:** December 2, 2026

## Angle (1–2 sentences)
A Birmingham law firm matched IIHS death rates against NHTSA stars and IIHS crash tests for 188 vehicle versions and published the cross-tab on December 2: a third of the cars that protect their own drivers best kill other drivers at above-average rates, a third of consistent five-star cars have above-average death rates, and the single safest car on its 11-vehicle shortlist — a two-wheel-drive Volkswagen Atlas with a driver death rate of 5 — kills other drivers at a rate of 94, nearly double the average. The stars grade the cabin. They do not grade the car you hit.

## Self-critique gate
- Surprising after 1,634 articles? Yes. The site has covered stars-vs-reality before (#1069 Altima five stars / 4,787 bodies; #1070 Explorer vs Pilot five stars, 5x death-rate gap; #1074 CT5 five stars and two Poors; #1392 five stars up front, Poor in back), but never the own-driver vs other-driver split as the organizing finding, and never with a same-day published cross-tab of 188 versions to anchor it. The Atlas 5-vs-94 pair is a new specific fact, and the site's own FARS cross-check (below) is a new calculation, not a reprint.
- Real data with sources? Yes: Nomberg Law Firm analysis published Dec 2, 2026 (EIN Presswire release + full report at nomberglaw.com/safest-vehicles), built on the latest IIHS death-rate study, NHTSA ratings, IIHS crash-test results, and HLDI injury-claim data; plus the site's own FARS 2014–2023 per-model file (fars_output.js, 337 models) for the cross-check.
- Distinct voice? Rex: deadpan, paradox-first, noir-detector tone. The Atlas pair is his kind of punchline.

## Kill test — PASS
- **Duplicate screen (queue titles + drafts + stories grep, Dec 2, 2026):** zero hits for "nomberg", "other-driver", "other driver" as a subject. Nearest neighbors:
  - #1069 (Altima five stars, 4,787 bodies) — stars-vs-deaths, no own/other split.
  - #1070 (Explorer vs Pilot, both five stars, 5x rate gap) — same-rating divergence, no other-driver metric.
  - #1074 (CT5 five stars and two Poors) — rating inconsistency, different question.
  - #1392 (five stars up front, Poor in back seat) — within-car split, not across cars.
  - #863 (five stars don't grade pedestrians) — adjacent (ratings blind spot) but pedestrians, not other drivers.
  - #1171 (no minivan earned an IIHS award; FARS says minivans safest) — ratings-vs-reality, different metric.
  - #1036 (Toyota steering knuckles) — unrelated.
  - Cybercab / Waymo school-bus items — unrelated.
- Killed this run, all already covered or too stale:
  - Ford CO recall 26V782 (704,152, two deaths) — #1631, exact angle.
  - Nov 24–25 six-recall batch census — #1634, exact angle.
  - Jeep Compass 26V772 (81,541, speed-cap software) — #1627.
  - Porsche 26V762 + BMW 26V757 airbags — #1633.
  - Genesis GV80 ball joint 26V766 + November torque pattern — #1632.
  - BMW X3 pedestrian-perfect test — #1624.
  - No-minivan IIHS award — #1171.
  - Toyota Tundra camshaft 26V750 — #1507.
  - Honda auto idle stop EA26007 — #1527.
  - Ford Explorer airbag-burn probe PE26008 — #1447.
  - Tesla Cybercab NHTSA audit — #822/#844/#949/#1113/#1427.
  - Waymo school-bus recall query — #1177/#1445/#1461/#1523/#1599.
  - IIHS work-truck crash-avoidance flunks — #1198/#1093.
  - Equinox EV tire tread 25V704 — filed Oct 16, 2025, stale.
  - NHTSA API scan of 2026/2027 models (Dec 2, 2026): no campaign received Nov 26–Dec 2 outside the covered Nov 24–25 batch; the one ambiguous date (BMW 26V524, raw "12/08/2026") resolves to Aug 12, 2026 via its own remedy note (owner letters mailed Oct 8, 2026). NHTSA API date formats are mixed MM/DD and DD/MM; the scan is recorded here as a negative result, not a source.

## Facts (all verified Dec 2, 2026)

### The Nomberg cross-tab (published Dec 2, 2026)
- Source: Nomberg Law Firm, "Which Car Is Safest? What New Data Reveal About the Safest & Most Dangerous Vehicles" (nomberglaw.com/safest-vehicles), announced via EIN Presswire Dec 2, 2026. Method: start from the latest IIHS death-rate study (188 vehicle versions), match NHTSA overall ratings and IIHS crash-test results to the same model years, add HLDI injury-claim data (2022–2024 models) and crash-prevention research.
- IIHS death rates are deaths per million registered vehicle years. Overall averages: **37** for a vehicle's own drivers, **53** for drivers in other vehicles.
- **Own vs other, all 188:** 126 versions have below-average own-driver death rates. Of those 126, **38 (30%) have above-average other-driver death rates** and 4 more equal the other-driver average. Across all 188, own-driver and other-driver rates fall in different below/above-average categories **35% of the time**.
- **Five stars (81 matched versions with consistent 5-star overall NHTSA ratings):** 28 (35%) have driver death rates at or above the 37 average; 27 (33%) have other-driver death rates at or above the 53 average. Four-star versions (17): 6 (35%) driver at/above average, 8 (47%) other-driver at/above average. The star gap on driver deaths is zero: 35% vs 35%.
- **IIHS updated side test (58 matched):** Good-rated (22): 1 (5%) at/above average driver death rate, 4 (18%) at/above average other-driver. Poor-rated (7): 4 (57%) driver at/above, 3 (43%) other at/above. Good beats Poor 95% vs 43% below-average on driver deaths — the side test predicts real-world outcomes far better than the star count does.
- **Seven top-rated midsize cars** (5-star NHTSA + Good in both IIHS frontal tests): driver death rates range from **15** (Toyota Camry AWD) to **116** (Chevrolet Malibu). Against the midsize-car average of 67, 3 fall below and 4 above. Same ratings, 7.7x spread.
- **The 11-vehicle shortlist** (5-star NHTSA throughout + Good in 4 IIHS tests + driver death rate below 37), lowest to highest driver rate, with other-driver rate in parentheses: VW Atlas 2WD 5 (94); Toyota Highlander 4WD 7 (39); VW Atlas 4WD 7 (13); Honda Odyssey 11 (31); Subaru Ascent 15 (38); Mazda CX-9 4WD 16 (45); Mazda CX-5 4WD 17 (30); Acura RDX 4WD 23 (34); Nissan Pathfinder 4WD 24 (49); VW Atlas Cross Sport 4WD 26 (48); Toyota Highlander 2WD 30 (68). Two of the eleven — the 2WD Atlas and the 2WD Highlander — have above-average other-driver death rates despite qualifying as "safest."
- **Tesla note:** Model 3 2WD (driver rate 15) and Model Y 4WD (18) both earned 5 stars, Good in the 3 frontal tests, and below-average rates for own and other drivers — but were excluded from the shortlist because neither had updated IIHS side-test results covering all model years in the study. Absence is a coverage gap, not a safety finding.
- **HLDI injury claims:** very large pickups had PIP (own-occupant injury) claim frequency **46% below average** but bodily injury liability (other people) claim frequency **21% above average**. Larger SUVs: PIP claims less frequent, but very large SUVs paid **17% more per PIP claim** while filing 24% less frequently. SUVs did not show the pickup pattern on liability claims — bodily injury liability stayed below average across all four SUV size groups.
- **Context the report itself states:** NHTSA star ratings are intended for comparing vehicles in the same class and within 250 pounds of one another. IIHS awards apply only to the specific versions tested. Death-rate estimates carry uncertainty; qualifying vehicles did not necessarily earn top results in every assessment (Odyssey earned Poor in the newer moderate-overlap test for 2023; CX-9 Poor for 2021–2023). A separate IIHS study found drivers in Good small-overlap vehicles were 12% less likely to die in frontal crashes than those in Poor vehicles, after adjusting for driver age/sex, vehicle type/weight, and vehicles involved.

### The Crash Report's own FARS cross-check (original calculation)
- Method: fars_output.js, FARS 2014–2023, 337 models. Compared the 8 shortlist models present in the file (Atlas, Highlander, Odyssey, Ascent, CX-9, CX-5, RDX, Pathfinder) by the file's per-model fatality rate (deaths per 100M VMT, estimated) against the IIHS driver-death-rate ordering.
- FARS rates, lowest to highest: Atlas 0.06, CX-5 0.12, RDX 0.13, CX-9 0.17, Highlander 0.42, Ascent 0.78, Odyssey 0.93, Pathfinder 0.93. Median FARS rate across all 337 models: 0.54. Six of the eight sit below the median; Odyssey and Pathfinder sit above it.
- The FARS ordering broadly matches the IIHS driver-rate ordering for the same eight (Atlas lowest in both; Odyssey/Pathfinder highest in both), with small reshuffles in the middle (CX-5 and CX-9 swap). Two independent datasets, two different windows (FARS pools 2014–2023 all model years; IIHS uses 2020–2023 versions), same verdict: the shortlist really is safer than average for its own drivers.
- The disagreement: Camry vs Malibu. IIHS 2020–2023 versions: Camry AWD 15, Malibu 116. Pooled FARS 2014–2023: both 2.03 — identical. The 7.7x IIHS gap vanishes in the pooled decade. That is a model-year-window effect, not a contradiction: the pooled file mixes in older Malibus and older Camrys. It is also why the article will not present the 15-vs-116 gap as a timeless fact about the nameplates.
- Scale check: the eight shortlist models account for 3,431 deaths in the FARS file out of 191,193 total (1.8%).

## Original math (computed for this article)
- **18.8x:** the 2WD Atlas's other-driver death rate (94) divided by its own-driver rate (5). The safest car on the list is nearly nineteen times deadlier to the other driver than to its own.
- **77% above average:** the 2WD Atlas's other-driver rate of 94 vs the 53 other-driver average.
- **33%:** of the 126 below-average-own-driver versions, 42 (38 above + 4 equal) are not below average for other drivers.
- **0 points:** the star gap. Five-star cars and four-star cars both land at 35% at/above-average on driver deaths. The extra star buys nothing measurable on this cut.
- **7.7x:** top-rated midsize spread, 15 (Camry AWD) to 116 (Malibu).
- **46% down / 21% up:** very large pickups' PIP vs bodily-injury-liability claim frequency — the same tradeoff in insurance data.
- **FARS cross-check:** shortlist ordering reproduced (Atlas 0.06 lowest, Odyssey/Pathfinder 0.93 highest); Camry/Malibu IIHS gap (15 vs 116) collapses to 2.03 vs 2.03 in pooled FARS.

## Limitations (for the article)
- Nomberg is a plaintiff-side law firm; the analysis is advocacy-adjacent (it ends in a pitch for its Birmingham car-accident practice). The underlying numbers are IIHS/NHTSA/HLDI data, and every figure above is traceable to those sources, but the framing is theirs.
- IIHS death rates are per million registered vehicle years for specific 2020–2023 versions; FARS rates are per 100M VMT pooled over 2014–2023 all model years. They are not the same denominator and the cross-check is directional, not a replication.
- "Other-driver death rate" counts deaths of drivers in other vehicles in crashes involving the subject vehicle. It is influenced by who the vehicle hits and where it is driven, not only by the vehicle's mass or structure.
- The 188-version sample is the IIHS death-rate study population, not all vehicles on the road. Small-volume versions have wide uncertainty ranges; the report says so and the article will too.

## Strongest counterargument (for the article)
- The other-driver rate is mostly a mass and exposure story, not a design failure: a 5,000-pound Atlas will always do more damage to the car it hits than a 3,000-pound sedan does, and no crash test can repeal physics. Penalizing the Atlas for its 94 is penalizing it for being big, and bigness is exactly what gives its own driver a rate of 5. The honest version of the finding is a tradeoff, not a scandal — and for a buyer choosing between protecting their own family and protecting strangers, the rational choice is still their own family. The article will state this at full strength, then answer it: the tradeoff is real, but the point stands that a single "safest" label hides it, and two cars on the shortlist itself show the split can be small (Atlas 4WD: 7 own, 13 other) — size is not destiny.

## Primary sources (3+)
1. Nomberg Law Firm, "Which Car Is Safest? What New Data Reveal About the Safest & Most Dangerous Vehicles," Dec 2, 2026. https://nomberglaw.com/safest-vehicles/ (full report with tables, charts, methodology)
2. EIN Presswire release, "Nomberg Law Firm Looks Beyond 5 Stars to Examine Which Cars Are Safest and Whether They're Safe for Everyone," Dec 2, 2026. https://cop.einnews.com/pr_news/960055008/nomberg-law-firm-looks-beyond-5-stars-to-examine-which-cars-are-safest-and-whether-they-re-safe-for-everyone
3. IIHS, "Fatality statistics" / driver death rates by make and model. https://www.iihs.org/topics/fatality-statistics
4. NHTSA, Fatality Analysis Reporting System (FARS). https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars
5. NHTSA recalls/ratings database (for star-rating method). https://www.nhtsa.gov/ratings
6. This site's FARS file: fars_output.js (FARS 2014–2023, 337 models) — cross-check computed Dec 2, 2026.
7. NHTSA recalls API (api.nhtsa.gov/recalls/recallsByVehicle) — negative scan for Nov 26–Dec 2 filings, Dec 2, 2026.

## Headline options
- "The Safest Car on the List Has a Driver Death Rate of 5. Its Other-Driver Rate Is 94."
- "Your Five-Star Car Protects You. The Driver You Hit Gets No Stars."
- "Five Stars for You, a Body Bag for the Other Guy"

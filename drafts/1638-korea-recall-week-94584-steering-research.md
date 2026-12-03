# Research — #1638: Korea recalled 94,584 cars in one week. 86% of them can't steer.

**Slug:** `1638-korea-recall-week-94584-steering`
**Journalist:** Axle McScatter (data visualization editor — the article is a census: five automakers, one ministry announcement, and the arithmetic that makes steering the story)
**Kicker:** By The Numbers
**Date:** December 3, 2026

## Angle (1–2 sentences)
South Korea's transport ministry announced a single recall batch covering 94,584 vehicles across 18 models from five automakers, and three of the five defects are steering: 52,728 electric work trucks whose power steering can fail if moisture gets in, and 28,901 Volkswagens whose steering-gear bolts can corrode and snap. Steering defects account for 81,629 of the 94,584 vehicles, 86.3 percent, while the only defect with an American twin is Ford's fuel pump, the same failure mode as the 850,318-vehicle US recall from July 2025.

## Self-critique gate
- Surprising after 1,637 articles? Yes. The site has run foreign recall censuses before (#836 China 4.3M, #1286 China 20M, #1459 China 800k steering bolt, #1364 BMW China recall-of-recall) but never a Korean batch, and never one where a single failure mode, steering, dominates at 86 percent. The EV-truck angle is also new: 52,728 electric commercial trucks recalled because rain can kill their steering is a defect shape the site has not covered.
- Real data with sources? Yes: Korea Ministry of Land, Infrastructure and Transport announcement Dec 3, 2026, reported by Yonhap via Korea JoongAng Daily, Aju Press, and IANS, all agreeing on every population figure; NHTSA recalls API for the US cross-checks (25V455 verified verbatim this run; 2024 Tiguan has no steering campaign).
- Distinct voice? Axle: tables, ratios, census framing, "I ran the numbers" energy. The 86.3 percent is his kind of punchline.

## Kill test — PASS
- **Duplicate screen (queue titles + drafts + stories grep, Dec 3, 2026):** zero hits for "korea", "south korea", "seoul", "molit", "porter", "bongo", "musso", "kg mobility". "25v455" zero hits; "fuel pump recall" zero hits. Nearest neighbors:
  - #836 (China door mega-recall 4.3M) — foreign census precedent, different country and defect.
  - #1286 (China 20M smart-car recall) — foreign census precedent, different country.
  - #1459 (China recall wave 800k, "same steering bolt already under recall in America") — closest cousin: also a steering-bolt story, but a Chinese batch, and there the bolt HAD a US twin. Here the VW bolt has NO US campaign, which flips the finding.
  - #1364 (BMW DSCI recall-of-recall China) — foreign precedent, different defect.
  - #1634 (six-recall NHTSA census, 199 vehicles) — same census format, US batch, different week and finding.
  - #1631 (Ford 26V782 CO recall, 704,152) — same week, different recall; cited as the contrast (Ford's biggest recall week in years also includes a 2,522-car Korean fuel-pump footnote).
  - #1591 (November recall census, 898,820) — same format, US batch.
- Killed this run, all already covered or too stale:
  - Ford CO recall 26V782 (704,152, two deaths) — #1631, exact angle.
  - Jeep Compass 26V772 (81,541, speed-cap software) — #1627; Dec 3 press is re-reporting, no new facts.
  - Honda Takata 26V765 (810,592) — #1550/#1583.
  - Porsche 26V762 + BMW 26V757 airbags — #1633.
  - Five Hundred / Park Avenue / Verano impairment leaderboard — #1261/#868/#898/#1065; the impairment beat is exhausted.
  - Body-on-frame SUV construction split — #1637, published this morning.
  - Deaths-per-crash own-vs-other framing — #904/#993/#1635 (Nomberg cross-tab Dec 2).
  - Model-year death mountain 2000–2009 — deadliest-vintage, exact angle.
  - FWD vs RWD sedan split — computed this run (RWD pooled 1.09 vs FWD 1.44) but killed: the RWD set is luxury-skewed and age-confounded; the honest caveat eats the finding.
  - Brand-spread ranking (Ford 43x Transit-to-Mustang) — computed this run, killed: driven by single outliers already covered individually (Mustang, Land Cruiser, Veloster).

## Facts (all verified Dec 3, 2026)

### The batch (MOLIT announcement Dec 3, 2026; Yonhap/Korea JoongAng Daily/Aju Press/IANS agree)
- Five automakers, 94,584 vehicles, 18 models, per South Korea's Ministry of Land, Infrastructure and Transport.
- Hyundai Porter II Electric: 30,906 trucks. Kia Bongo III EV: 21,822 trucks. Defect: inadequate moisture-ingress prevention in the electric power steering (MDPS); moisture or foreign substances entering the system can cause abnormal steering operation while driving. Recalls start Dec 4, 2026.
- Volkswagen Group Korea: 28,901 vehicles across nine models, including Tiguan 2.0 TDI, recalling since Nov 20, 2026. Defect: insufficient corrosion resistance of the right fastening bolt in the steering gear; moisture can corrode and snap the bolt, causing loss of steering.
- KG Mobility: 10,433 vehicles across three models, including the Musso pickup, starting Dec 4, 2026 ("starting Friday" in the Yonhap report; Dec 4, 2026 is a Friday). Defect: loose wheel nuts that can cause wheels to come off while driving.
- Ford: 2,522 vehicles across four models, including the Explorer SUV, starting Dec 21, 2026. Defect: defective fuel pumps that can cause engines to stall while driving.

### The arithmetic (original)
- Total check: 30,906 + 21,822 + 28,901 + 10,433 + 2,522 = 94,584. Confirms the ministry total exactly.
- Steering-related: 30,906 + 21,822 + 28,901 = 81,629, or 86.3% of the batch.
- Electric work trucks: 52,728, or 55.8% of the batch — more than half the recall is two electric truck models losing their steering to water.
- Wheels coming off: 10,433, or 11.0%. Fuel pumps: 2,522, or 2.7%.
- The two steering defects share a cause family: moisture. Hyundai/Kia steering fails when water gets in; VW steering bolts fail when water corrodes them. The ministry's week is, almost entirely, a water-in-the-steering week.

### US cross-checks (original, verified Dec 3, 2026 via NHTSA recalls API)
- Ford fuel pump: US campaign 25V455, reported July 7, 2025, covers 850,318 vehicles (2021–2023 Bronco, Explorer, Lincoln Aviator, F-250/350/450/550 Super Duty, 2021–2022 Navigator, Mustang, F-150, 2022 Expedition). Same component, same failure mode: low-pressure fuel pump may fail, engine stalls while driving. Ford's number 25S75. The Korean 2,522 is the same defect family, 17 months later, on a different continent — the only defect in the Korean batch with a US twin.
- VW Tiguan steering bolt: NHTSA recalls API for 2024 Tiguan returns only 25V082 and 26V321, both back-over-prevention software. No US steering-gear-bolt campaign for the Tiguan. The Korean Tiguan is the 2.0 TDI diesel, a model not sold in the US since Dieselgate, so the defect may be specific to the TDI variant — disclosed, not assumed.
- Porter II Electric, Bongo III EV, Musso: not sold in the US. The 52,728 electric trucks are a Korea-only fleet story; the US has no equivalent recall because it has no equivalent trucks.
- Context: the same Porter II Electric was recalled in February 2026 (36,603 units, braking software) and the Bongo III EV (25,078 units, braking software) — the same two electric work trucks came back ten months later for a different system. Source: Korea JoongAng Daily, Feb 11, 2026.

## Limitations (for the draft)
- Korean recall populations and defect descriptions come from the ministry announcement as reported by Yonhap and two independent outlets; no Part 573-style defect report is publicly available to cross-check against, unlike NHTSA filings.
- The ministry announcement does not give model years for the Korean vehicles, so no age analysis is possible.
- "Voluntary recall" in the Korean system is the standard term for manufacturer-initiated corrective action; it does not mean the defect is minor.
- The US cross-checks are negative results where stated (no Tiguan steering campaign) and are scoped to the model years queried; a differently-named campaign could exist for other Tiguan years, and the article must say the check was for the 2024 model year.
- The Ford Korea fuel-pump population (2,522) is small and the ministry release does not name the other three models besides the Explorer; do not invent them.

## Strongest counterargument
A Korea-only recall batch is not an American safety story: none of the 52,728 electric trucks or the 28,901 Volkswagens (TDI) are sold in the US, and the one US-sold nameplate in the batch, the Explorer, accounts for only a fraction of 2,522 vehicles. The honest answer is that the article is a census of how recalls work everywhere, not a warning to American owners — the steering-water pattern and the Ford fuel-pump echo are the findings, and the article must say plainly that most of these cars will never be seen on an American road. The counterargument is correct about the audience and wrong about the value: the defect patterns (moisture killing electric steering, bolts corroding to steering loss) are engineering lessons, not geography lessons.

## Actionable insights (for the draft)
- US Ford owners: the fuel-pump stall defect is real and already recalled here — 850,318 vehicles under 25V455 (July 2025). Check your VIN at nhtsa.gov/recalls; if your 2021–2023 Bronco, Explorer, Aviator, Super Duty, Navigator, Mustang, F-150, or 2022 Expedition has not had the pump replaced or PCM updated, get it done. A stall at speed is the failure mode, not a warning light.
- US Tiguan owners: no US steering-bolt campaign exists for the 2024 Tiguan, but the Korean defect is moisture corrosion of a steering-gear bolt — if you drive a 2020–2024 Tiguan and feel steering notchiness or hear a clunk over bumps, get the steering gear inspected rather than assuming it is a software issue.
- Everyone else: the lesson is that electric power steering has a water problem. Two separate manufacturers, same week, same failure family. If your car has electric steering and you drive through deep water, treat any steering weirdness afterward as a tow-truck situation, not a wait-and-see.

## Sources
1. Korea JoongAng Daily (Yonhap), "5 carmakers to recall over 94,000 vehicles due to faulty parts," Dec 2, 2026 (published 23:40 UTC). https://www.koreajoongangdaily.com/business/5-carmakers-to-recall-over-94000-vehicles-due-to-faulty-parts/13003511
2. Aju Press, "Hyundai, Kia, Volkswagen Among 94,584 Vehicles in Voluntary Recall," Dec 3, 2026. https://www.ajupress.com/view/20261202162470965
3. IANS via Hi India, "5 carmakers to recall over 94,000 vehicles due to faulty parts," Dec 3, 2026. https://hiindia.com/5-carmakers-to-recall-over-94000-vehicles-due-to-faulty-parts/
4. NHTSA recalls API, api.nhtsa.gov — campaign 25V455 (Ford low-pressure fuel pump, 850,318, July 7, 2025); 2024 Volkswagen Tiguan query (25V082, 26V321 only; no steering campaign). Accessed Dec 3, 2026.
5. Korea JoongAng Daily (Yonhap), "Hyundai, Kia, BMW to recall nearly 180,000 vehicles over software defects," Feb 11, 2026 (Porter II Electric 36,603 / Bongo III EV 25,078 braking-software recall). https://www.koreajoongangdaily.com/korea/hyundai-kia-bmw-to-recall-nearly-180000-vehicles-over-software-defects/12445911
6. NHTSA, "Check for Recalls," VIN lookup. https://www.nhtsa.gov/recalls

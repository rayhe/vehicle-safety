# Research — #1634: Six recalls filed Nov 24–25, 2026 cover 199 vehicles combined (26V771/773/775/779/785/788)

**Slug:** `1634-six-recalls-199-vehicles-ford-704152-week`
**Journalist:** Axle McScatter (data visualization editor — the article is a census: six filings, one table, and the arithmetic that makes the smallness the story)
**Kicker:** By The Numbers
**Date:** December 2, 2026

## Angle (1–2 sentences)
In the two days NHTSA received Ford's 704,152-vehicle carbon monoxide recall, the agency also received seven other vehicle recalls, and six of them combined cover 199 vehicles: three BMW M cars with a loose turbo oil line, 17 motorhomes whose mirrors can fall off, 19 travel trailers whose light-up logo can give you an electric shock, 32 RVs whose steering can come apart, 40 fire trucks whose hosebed cover can fall on someone, and 88 delivery vans whose cooling fan can catch fire. Ford's one recall is 3,538 times bigger than all six put together.

## Self-critique gate
- Surprising after 1,633 articles? Yes, as a distribution story rather than a defect story. The site has covered single tiny recalls before (#1513: a Buick recall covering one car; #1603: 15 Durangos with the wrong engine; #1632: 188 Genesis GV80s) but never the whole tail of a filing batch at once, and never with the batch arithmetic: the six smallest recalls in a two-day batch total 0.028% of the batch's biggest recall, and 0.4% of one average 2026 recall. The defects are also individually vivid — an electrified brand logo, a fire truck dropping its own cover — which is why the census works as a story instead of a list.
- Real data with sources? Yes: NHTSA recalls API records for 26V771, 26V773, 26V775, 26V785, 26V788 quoted verbatim (defect, consequence, remedy, dates); 26V779 verified against the DOT public recall dataset mirror (same fields, same values); populations cross-checked between the DOT dataset and AnyRecalls (NHTSA data as of Dec 2, 2026) — all six agree exactly.

## Kill test — PASS
- **Duplicate screen (queue title/slug/note grep + drafts grep, Dec 2, 2026):** zero standalone hits for "26v771", "26v773", "26v779", "26v785", "26v788", "pitman", "hosebed", "energized". "26v775" appears once, inside #1632's note, as one term in its November torque-pattern math (GM 26V718 + Altec 26V753 + BMW 26V775 = 13,067) — mentioned, never the subject. "grand design" appears twice: #1059 (26V616 solar charger, different recall) and nowhere else. "tiffin" appears once: #1373 (26V662 L9 hose, different recall). "spartan fire" zero hits. Nearest neighbors:
  - #1513 (Buick 2026 recall census, one recall covers a single car) — same small-recall spirit, different batch and no cross-batch arithmetic.
  - #1603 (15 Durangos, wrong engine) — single tiny recall, different week.
  - #1632 (Genesis GV80 ball joint, 188, Nov 19 batch) — same filing week, different batch day, and its 188 alone is 94% of our six combined; used here as a comparison, not repeated.
  - #1631 (Ford 26V782, 704,152) — the other side of the comparison.
  - #1627 (Jeep Compass 26V772, 81,541) — the batch's second big recall.
  - #1619 (Waymo double recall 26E086/26E087, Nov 19–20 batch) — different batch, different week.
- Killed this run, all already covered or too stale:
  - Waymo 26E086 + 26E087 (closed freeway lanes + police hand signals, 4,488) — #1619, exact angle.
  - Toyota Tundra camshaft 26V750 (62,490 trucks, ~300 bad camshafts) — #1507, exact angle ("Recalled 62,000 Tundras to Find 300 Bad Camshafts").
  - Toyota/Lexus steering knuckle (2026 Grand Highlander/RX/TX) — #1163 (26V598, 617 vehicles); the Dec 3 ProblemsByVin writeup is a re-post of the same recall and admits it could not confirm a campaign number.
  - Ford Escape/Maverick stability control + brake assist (ProblemsByVin Nov 30) — actually the year-old 25V787 (2 vehicles, Nov 14, 2025), stale re-post.
  - Honda Accord Hybrid ICM reset 25V785 (256,603, 832 warranty claims) — filed Nov 13, 2025, stale re-post.
  - Rivian EDV seat belts 25V816 (34,824, Nov 25, 2025) — a year old, stale re-post.
  - Rivian rearview camera 26V597 (98,828) — #977. Rivian rear suspension probe — #1133.
  - Honda EPS 26V721 (635,808) — #1533. NHTSA EA26007 (Honda auto idle stop) — #1527. NHTSA PE26008 (Explorer airbag burns) — #1447. Ford Transit BCMC 26V727 — #1537. BMW water pump 26V733 — #1490. Censal Road Deaths Map county analysis — #1565. IIHS Kicks/Q3/RAV4/Trailblazer moderate-overlap round — #1278/#1346/#1408/#1484/#1592.
  - Ram ProMaster cooling fan 26V773 alone — killed in #1633's research as "too small alone, no pattern partner"; the roundup IS the pattern partner.

## Facts (all verified Dec 2, 2026)

### The batch
- NHTSA received eight vehicle recalls on November 24–25, 2026: 26V771, 26V772, 26V773, 26V775, 26V779, 26V782 (Nov 24) and 26V785, 26V788 (Nov 25), per the DOT NHTSA Recalls by Manufacturer dataset and AnyRecalls (NHTSA data as of Dec 2, 2026).
- Two were big: Ford 26V782 (704,152 Escape/Bronco Sport, carbon monoxide — #1631) and Jeep 26V772 (81,541 Compass, speed-cap software — #1627).
- The other six total 199 vehicles: 17 + 88 + 3 + 40 + 19 + 32.

### 26V771 — Tiffin Cornerstone/Zephyr mirrors detach (17 vehicles)
- **Population:** 17 — 2027 Tiffin Cornerstone and Zephyr recreational vehicles.
- **Defect:** sideview mirrors may detach from the support arm. (NHTSA API summary quoted verbatim: "The sideview mirrors may detached from the support arm." — NHTSA's typo, not ours.)
- **Consequence:** a detached mirror can reduce the driver's visibility and become a road hazard for other vehicles.
- **Remedy:** dealers replace the sideview mirror, free. Owner letters Jan 22, 2027. Tiffin TIF-151. VINs searchable on nhtsa.gov.
- **Filed:** report received Nov 24, 2026.

### 26V773 — Ram ProMaster cooling fan bearing overheats (88 vehicles)
- **Population:** 88 — 2023–2025 Ram ProMaster vans.
- **Defect:** engine cooling fan bearing may fail and overheat.
- **Consequence:** overheating cooling fans can increase the risk of a fire.
- **Remedy:** dealers replace the cooling fan module and fuse, plus an owner's manual addendum and a power distribution center label. Letters Dec 22, 2026. Chrysler B5D. Expansion of 25V720.
- **Filed:** report received Nov 24, 2026.

### 26V775 — BMW M3/M4 Competition turbo oil line (3 vehicles)
- **Population:** 3 — 2027 BMW M3 and M4 Competition vehicles.
- **Defect:** an improperly tightened turbocharger oil line can loosen and leak oil.
- **Consequence:** an oil leak increases the risk of a fire.
- **Remedy:** dealers replace the turbocharger, free of charge — a whole new turbocharger, per car, for three cars. Letters Jan 15, 2027. VINs searchable Jan 15, 2027. BMW customer service 1-800-525-7417.
- **Filed:** report received Nov 24, 2026. (Also one term in #1632's November torque-pattern math; never the subject of its own article.)

### 26V779 — Spartan Fire hosebed cover detaches (40 vehicles)
- **Population:** 40 — 2023–2024 FC-94, 2016–2019/2022 Gladiator, 2017–2020/2022/2024–2025 Metrostar, 2023 KME Panther, and Predator emergency vehicles.
- **Defect:** the rear cover may bypass the track latch and physical stop and detach if the sliding hosebed covers are not fully seated.
- **Consequence:** a detached cover may fall and hit people near the vehicle.
- **Remedy:** dealers inspect and install a secondary mechanical stop as necessary, free. Letters Jan 11, 2027. Spartan 26019. Customer service 1-517-543-6400.
- **Filed:** report received Nov 24, 2026.

### 26V785 — Grand Design Momentum logo becomes energized (19 vehicles)
- **Population:** 19 — 2027 Grand Design Momentum fifth wheel recreational trailers.
- **Defect:** the light-up logo may have insufficient electrical isolation, causing the logo to become energized.
- **Consequence:** contact with an energized logo may cause an electric shock.
- **Remedy:** dealers will disconnect the inverter, free of charge — the fix for a glowing logo is to unplug it. Letters Jan 11, 2027. Grand Design 920072.
- **Filed:** report received Nov 25, 2026.

### 26V788 — Grand Design Lineage pitman arm loosens (32 vehicles)
- **Population:** 32 — 2025–2027 Grand Design Lineage recreational vehicles.
- **Defect:** the suspension pitman arm may become loose over time.
- **Consequence:** a loose or detached pitman arm can cause loss of steering control.
- **Remedy:** currently under development — the only one of the six with no fix ready. Interim letters Jan 4, 2027; a second notice when the remedy is ready. Grand Design M910070.
- **Filed:** report received Nov 25, 2026.

## Original math (computed for this article)
- **199:** 17 + 88 + 3 + 40 + 19 + 32. The six recalls combined cover 199 vehicles.
- **3,538x:** 704,152 / 199 = 3,538.4. Ford's single recall is about 3,538 times bigger than all six combined.
- **0.028%:** 199 / 704,152 = 0.0283%. The six combined are 0.028% of the Ford recall.
- **33.2:** 199 / 6. Average vehicles per recall across the six.
- **~1,500x:** 2026 to date has 740 recalls covering 36,940,312 vehicles (tracker checked Dec 1, 2026), an average of 49,919 per recall. 49,919 / 33.2 = 1,503. The average 2026 recall is about 1,500 times bigger than these six's average; all six combined are 0.4% of one average recall.
- **72x:** 14,345 / 199 = 72.1. Porsche's airbag recall from the same week (#1633) is 72 times the six combined.
- **4,073x:** 810,592 / 199 = 4,073.3. Honda's Takata recall from the same week is 4,073 times the six combined.
- **94.5%:** 188 / 199. The Genesis GV80 recall (#1632, 188 vehicles) alone is 94.5% of the six combined.
- **51 / 25.6%:** Grand Design filed two of the six (19 + 32 = 51), a quarter of the total, from one manufacturer in one day.
- **196 / 98.5%:** only 3 of the 199 are passenger cars (the BMWs). The other 196 are RVs, a delivery van, and fire trucks.
- **2 of 6** list fire as the consequence (ProMaster fan, BMW oil line). 1 of 6 has no remedy ready (Lineage pitman arm).
- **31 days:** owner letters span Dec 22, 2026 (ProMaster) to Jan 22, 2027 (Tiffin).

## Limitations / counterarguments
- Small recalls are not unimportant recalls: a 3-car recall can still be a fire risk, and a 17-vehicle mirror recall can still kill someone on the highway behind the RV. Population size is not severity, and this article's framing (small = funny) risks implying otherwise; the piece must say so plainly.
- The "eight recalls in two days" count comes from the DOT dataset / AnyRecalls vehicle-recall listing as of Dec 2, 2026. Equipment recalls (26E-series), tire recalls, and child-seat recalls filed the same days are not in that count; the article's batch is vehicle recalls only, and must say so.
- The 2026 average-recall figure (49,919) comes from a tracker checked Dec 1, 2026, whose newest filing was Nov 20 — it predates the Nov 24–25 batch itself, so the true average is slightly higher; the ~1,500x ratio is approximate and stated as such.
- Populations are NHTSA's "potentially affected" counts, not confirmed-defective counts: for the BMW, all 3 are in scope but the filing does not say all 3 have a loose oil line; for the Tundra-style logic, the defective share is unknown for all six.
- Strongest counterargument: this is a listicle dressed as analysis — six unrelated defects with no common cause, and the only connection is the calendar. The honest answer is that the calendar IS the connection the site is documenting: NHTSA's filing batch is the unit of publication, and the distribution inside one batch (two recalls at 785,693 vehicles, six at 199) is itself the finding about how recall counts work.
- The Grand Design logo remedy (disconnect the inverter) means owners lose the light-up logo, not just a repair; the article should not present it as a free upgrade.

## Actionable takeaways
- Own a 2027 BMW M3 or M4 Competition? Check your VIN at nhtsa.gov/recalls starting January 15, 2027 (26V775) — there are only three of you, and the fix is a free turbocharger.
- Own a 2023–2025 Ram ProMaster? Letters go out December 22, 2026 (26V773, Chrysler B5D); a cooling fan that smells hot or sounds wrong is the defect announcing itself.
- Own a 2027 Tiffin Cornerstone or Zephyr? Check the mirrors before every trip (26V771); a loose mirror is the defect, and a detached one is a road hazard for the car behind you.
- Own a 2027 Grand Design Momentum? Do not touch the light-up logo if it tingles or buzzes (26V785); the dealer fix is to disconnect the inverter, free.
- Own a 2025–2027 Grand Design Lineage? The pitman arm fix is not ready yet (26V788); interim letters go out January 4, 2027, and any new looseness in the steering is a park-it-and-call moment.
- Drive a Spartan fire apparatus (FC-94, Gladiator, Metrostar, KME Panther, Predator)? Make sure the sliding hosebed covers are fully seated before rolling (26V779); the fix is a secondary mechanical stop, free, letters January 11, 2027.
- The general rule this batch proves: check your VIN at nhtsa.gov/recalls even if your vehicle is rare, new, or a commercial unit — small recalls are still free repairs, and the VIN lookup is the only way to know.

## Sources
1. NHTSA recalls API, api.nhtsa.gov/recalls/recallsByVehicle — campaign records 26V771 (Tiffin Zephyr 2027), 26V773 (Ram ProMaster 2024), 26V775 (BMW M4 Competition 2027), 26V785 (Grand Design Momentum 2027), 26V788 (Grand Design Lineage 2026), summaries/consequences/remedies quoted verbatim; report-received dates Nov 24–25, 2026. https://www.nhtsa.gov/recalls
2. U.S. DOT, NHTSA Recalls by Manufacturer dataset (data.transportation.gov) — filing dates and populations for 26V771 (17), 26V773 (88), 26V775 (3), 26V772 (81,541), 26V782 (704,152). https://data.transportation.gov/Automobiles/NHTSA-Recalls-by-Manufacturer/mu99-t4jn
3. AnyRecalls, latest recalls list, NHTSA data as of December 2, 2026 — Nov 24–25 batch membership and populations for all six. https://www.anyrecalls.com/
4. Vehicle Safety Recalls, campaign records 26V779000, 26V785000, 26V788000 (sourced from the DOT public dataset) — populations, remedies, letter dates. https://vehiclesafetyrecalls.com/recall/26V779000 / https://vehiclesafetyrecalls.com/recall/26V785000 / https://vehiclesafetyrecalls.com/recall/26V788000
5. aifreeforever, 2026 car recall tracker — 740 recalls filed in 2026 covering 36,940,312 vehicles, last checked December 1, 2026. https://aifreeforever.com/chart/car-recalls
6. Reuters, "Ford recalls more than 704,000 US vehicles over potential carbon monoxide leak," December 2, 2026 — 26V782, 704,152. https://www.reuters.com/legal/litigation/ford-recalls-more-than-704000-us-vehicles-over-potential-carbon-monoxide-leak-2026-12-02/
7. NHTSA, "Check for Recalls," VIN lookup. https://www.nhtsa.gov/recalls
8. NHTSA FARS, fatality data context. https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars

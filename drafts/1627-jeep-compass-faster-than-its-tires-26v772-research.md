# Research — #1627: The Jeep Compass Can Outrun Its Own Tires

**Slug:** 1627-jeep-compass-faster-than-its-tires-26v772
**Journalist:** Rex Driverton (Senior Crash Correspondent — investigations, FARS deep dives; deadpan dark humor, loves paradoxes)
**Kicker:** Investigation
**Date:** December 1, 2026

## The story in one sentence

Chrysler is recalling 81,541 Jeep Compasses because the engine computer may let the SUV go faster than its own tires are rated to handle, and on the Trailhawk trim the factory tires top out at 112 mph while the truck itself will do about 120.

## Kill test

- **Genuinely newsworthy?** YES. Filed with NHTSA Nov 24, 2026; announced in the press Nov 30–Dec 1, 2026. A speed limiter whose failure mode is *more* speed is a genuine paradox, and 81,541 vehicles is a real population.
- **Novel angle on data?** YES. (1) The per-trim overshoot math: cross-referencing Jeep's own 2024 spec sheet (Trailhawk ships 215/65R17 Falken Wildpeak all-terrains) with tire-rating data (Trailhawk S-rated, 112 mph) against the Compass's ~120 mph top speed gives an ~8 mph overshoot on the off-road trim — the trim marketed for going further, faster, on the tires least rated for speed. (2) The November software cluster: two FCA software recalls filed five days apart (Ram ABS 26V756, 82,843, Nov 19; Compass ECM 26V772, 81,541, Nov 24) total 164,384 vehicles whose defect is code, not hardware. (3) The notification gap: VINs searchable Dec 3, owner letters not mailed until Jan 21 — 49 days, seven weeks, during which the only way to know is to check the VIN yourself.
- **Duplicate screen (queue + full-content grep, Dec 1, 2026):** No queue entry or story covers 26V772, "tire speed rating", or a Compass speed-limiter defect. Compass coverage on site is the 2022 head-restraint recall (22V248, cited in passing) and the Sept 2026 rearview-camera recall (844,027 vehicles, covered in #1490-era census context) — neither is this defect. Killed this run, all already covered: Honda 26V721 steering (#1457); Lincoln Navigator 26V691 seat (#1423); VW Atlas 26V732 child-seat anchors (#1540); Acura ZDX 26V735 brakes (#1521); BMW water-pump 26V733 park-outside (#1490, #1548, #1595); PACCAR radar 26V744 (#1542); Ram Classic ABS 26V756 (#1620); Dodge Durango wrong powertrain 26V760 (#1603); Honda Takata 26V765 (#1550, #1583); Rivian placard 26V761 (#1581); Volvo/Mack steering knuckle 26V758/26V759 (#1626); Ford Explorer PI map lights 26V726 (#1466); Rosenbauer fuse box 26V740 (passed over twice, #1542/#1543 — small, Rosenbauer already #1162); Genesis GV80 ball joint 26V766 (standalone never filed, but a 188-car tool-failure story one run after #1626's tool-failure story — passed over as too soon, too similar).
- **3+ primary sources?** YES. (1) NHTSA recalls API (api.nhtsa.gov/recalls/recallsByVehicle), queried live this run: full 26V772000 record (summary, consequence, remedy, dates). (2) NHTSA recalls database (nhtsa.gov/recalls) — campaign 26V772, the authoritative public record. Note: the acknowledgment-letter PDF (RCAK-26V772) was not directly located this run; campaign facts below are verified against the live NHTSA API record and three independent press reports. (3) Stellantis 2024 Jeep Compass spec sheet (chryslermedia PDF): 2.0L turbo, 200 hp, Trailhawk tire 215/65R17. (4) Tire-rating data (tirepressure.org, 2024 Compass by trim): Trailhawk S (112 mph), North T (118 mph), most trims H (130 mph) / V (149 mph). (5) Independent press: AutoGuide (Dec 1, 2026), automotor.news, craigandlandrethauto.com (Dec 1, 2026).
- **Verdict:** PROCEED.

## Verified facts (primary sources)

### The recall — NHTSA campaign 26V772
- **Campaign:** 26V772 (26V772000). FCA/Stellantis number B4D.
- **Population:** 81,541 vehicles — certain 2023–2027 Jeep Compass.
- **Report received by NHTSA:** November 24, 2026. Press coverage Nov 30–Dec 1, 2026.
- **Component:** ENGINE AND ENGINE COOLING:ENGINE:ENGINE CONTROL MODULE (ECU/ECM):SOFTWARE.
- **Defect (NHTSA record, verbatim substance):** "The engine control module software may improperly allow the vehicle speed to exceed the tire speed rating, which can result in unexpected tire failure."
- **Consequence:** "Unexpected tire failure can lead to a loss of vehicle control and increase the risk of a crash."
- **Remedy:** Dealers will update the engine control module software, free of charge. NOT an over-the-air update (NHTSA record: overTheAirUpdate false). No park-outside or do-not-drive advisory.
- **Timing:** Owner notification letters expected to be mailed January 21, 2027. VINs searchable on NHTSA.gov beginning December 3, 2026.
- **Contact:** FCA customer service 1-800-853-1403, reference B4D.

### The vehicle — Jeep's own numbers
- 2023–2027 Compass (MP generation): 2.0-liter turbo I-4, 200 hp, 221 lb-ft, 8-speed automatic, standard 4x4 (Stellantis spec sheet).
- Dealer-published figures put the Compass's top speed around 120 mph.
- Factory tires by trim (Stellantis spec sheet + tire-rating data):
  - Sport / Latitude 4x4: 225/60R17 Firestone Destination LE2 — H-rated (130 mph) on most listings.
  - Altitude / Limited 4x4: 225/55R18 Continental ProContact — H-rated (130 mph).
  - Trailhawk 4x4: 215/65R17 Falken Wildpeak all-terrain — S-rated (112 mph).
  - One listing shows a T-rated (118 mph) fitment on a North trim.

### The overshoot math (original cross-reference)
- Trailhawk: top speed ~120 mph minus tire rating 112 mph = **~8 mph past the tires' certified limit** if the ECM lets it run free.
- T-rated fitment: ~120 − 118 = **~2 mph** over.
- H-rated (130 mph) and V-rated (149 mph) trims: no overshoot at the Compass's top speed — the defect is harmless for them, which is presumably why the filing says "certain" vehicles, not all 2023–2027 Compasses.
- 81,541 across five model years is a subset: Compass US sales run roughly 75,000–90,000 a year, so the recall covers on the order of one year of production spread across five — a software-variant slice, not the whole model line.

### The November software cluster (original count)
- Nov 19, 2026: Ram 1500 Classic ABS software, 26V756, 82,843 vehicles — ABS module misreads the brake pedal, can kill stability control, AutoPark, and forward collision warning.
- Nov 24, 2026: Jeep Compass ECM software, 26V772, 81,541 vehicles — can exceed tire speed rating.
- Combined: **164,384 FCA vehicles recalled in five days for software defects.** Two campaigns, zero hardware replaced — the fix in both cases is a reflash.

### The notification gap (original count)
- VINs searchable: December 3, 2026. Owner letters mailed: January 21, 2027.
- Gap: **49 days, exactly seven weeks.** The defect is public on Dec 1; the letters arrive seven weeks after the lookup opens. Same pattern as #1626 (Volvo/Mack: VINs Nov 26, letters Jan 18).

## Original analysis (the contribution)

1. **The limiter that fails upward.** Speed limiters exist to keep a car inside its tires' envelope. Nearly every limiter defect in recall history fails safe: the car won't go fast enough, or a warning light comes on. This one fails in the other direction. The software's job is to say "no" at the tire's limit, and the filing says it may not say "no." A safety device whose failure mode is more danger, not less, is a different species of defect.
2. **The trim that gets punished is the off-road one.** The Trailhawk is the Compass Jeep markets to people who want to go further and faster off the pavement, and it is the trim riding on the lowest-rated tires in the lineup: S-rated all-terrains at 112 mph, a full 8 mph below the truck's own top speed. The H-rated Latitude next to it on the lot has 10 mph of headroom to spare. Same model, same engine, same software bug — but the consequence lands hardest on the trim whose buyers were sold capability.
3. **A speed rating is a certification, not a suggestion.** A tire's speed rating is the maximum speed at which it can carry its rated load for a sustained period without overheating. Past it, heat builds in the carcass faster than it sheds, and the failure mode is not a slow leak — it is a sudden loss of pressure at the worst possible speed. The filing's phrase "unexpected tire failure" is doing a lot of quiet work.
4. **Software is now the recall.** 164,384 FCA vehicles in five days, two campaigns, and the remedy for both is a reflash at a dealer. No parts, no wrenches, no hardware. The defect lives in code that decides what the car is allowed to do, and the fix is different code. The November cluster is the shape of modern recalls: the car is a computer that happens to have tires, and the tires are the only part that still obeys physics.

## Strongest counterargument

No crashes or injuries are reported in the published record, the remedy is a free software flash, and the failure requires a driver to actually hold the car near its top speed long enough to overheat a tire — something almost no Compass owner will ever do, since American speed limits top out at 85 mph and the overshoot only exists above 112. Fair. The rebuttal is that the rating is a hard certification limit, the defect is silent (no warning tells the driver the limiter is not limiting), and a tire failure at 115+ mph is a loss-of-control event, not a flat. The risk is narrow but the consequence is total, and the car itself was supposed to make the risk impossible.

## Limitations

- The filing does not state which trims or software variants are in scope, the defect rate, or the exact overshoot — the per-trim math is my own cross-reference of Jeep's spec sheet and tire-rating data, not filing data. The "~120 mph" top speed is dealer-published, not from the Stellantis spec sheet.
- No crash, injury, or field-report counts appear in the published NHTSA record or the press coverage as of Dec 1, 2026; the Part 573 chronology may contain more.
- The NHTSA acknowledgment letter (RCAK-26V772) PDF URL was not directly located this run; campaign facts are verified against the live NHTSA recalls API record and three independent press reports.
- Whether any owner has actually experienced tire failure from this defect is unknown.

## References (for article)

1. NHTSA recalls API, campaign 26V772000, report received Nov 24, 2026. <a href="https://www.nhtsa.gov/recalls">nhtsa.gov/recalls</a>
2. AutoGuide, "Jeep Compass Recall Covers 81,541 Over Tire Speed Risk," Dec 1, 2026. <a href="https://www.autoguide.com/auto/manufacturers/jeep/jeep-compass-recall-covers-81-541-over-tire-speed-risk-44643019">autoguide.com</a>
3. automotor.news, "Jeep Compass recall: 81,541 vehicles risk tire failure." <a href="https://automotor.news/news/jeep-compass-engine-software-tire-failure-recall-26v772/">automotor.news</a>
4. Stellantis, 2024 Jeep Compass Specifications (2.0L turbo, tire fitments by trim). <a href="https://s3.amazonaws.com/chryslermedia.iconicweb.com/mediasite/specs/2024_JP_Compass_SP6a3206brllt0000fcjetp4i341.pdf">chryslermedia PDF</a>
5. TirePressure.org, 2024 Jeep Compass tire sizes and speed ratings by trim. <a href="https://tirepressure.org/jeep/compass/2024">tirepressure.org</a>
6. NHTSA, Fatality Analysis Reporting System (FARS). <a href="https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars">nhtsa.gov</a>

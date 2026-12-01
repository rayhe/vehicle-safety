# Research — #1629: IIHS work trucks fail crash prevention (Oct 8, 2026)

**Slug:** `1629-iihs-work-trucks-fail-crash-prevention`
**Journalist:** Clara Rollover (consumer safety advocate / fleet-buying guidance beat)
**Kicker:** The Gap
**Date:** December 1, 2026

## Angle (1–2 sentences)
IIHS ran its crash-avoidance tests on work trucks and cargo vans for the first time. Seven of eleven flunked the vehicle-to-vehicle test, and the reason is written into federal law: the AEB mandate stops at 10,000 pounds, and every vehicle in this test weighs more than that.

## Self-critique gate
- Surprising after 1,628 articles? Yes: first IIHS crash-avoidance ratings for commercial vehicles, first time the site covers the FMVSS 127 weight cutoff as a live safety gap, and the only van with no weak spot is one GM stopped building. No queue entry covers cargo vans, Class 3 pickups, or IIHS commercial-vehicle ratings (verified by slug grep Dec 1, 2026).
- Real data with sources? Yes: IIHS news release Oct 8, 2026 (MediaRoom), full ratings table reprinted by MOTOR/Automotive Fleet, test-level detail from Autoblog and The Autowire, FMVSS 127 text at 49 CFR 571.127.

## Kill test — PASS
- **Duplicate screen (queue + full-content grep, Dec 1, 2026):** zero hits for "cargo-van", "front-crash-prevention", "class-3", "commercial-vehicle" in queue slugs. Nearest neighbors: #1472 (heavy-duty pickups zero deaths, a FARS data-hole piece, not IIHS ratings); #1625 (GM Express/Savana steering recall 26V718 — same vans, different defect, useful tie-in); #1608 (AEB mandate delayed two years — the light-vehicle rule, different scope).
- Killed this run, all already covered or too thin:
  - Lincoln Navigator chauffeur seat 26V691 — #1423.
  - Acura ZDX brake-pressure 26V735 — #1521/#1585.
  - VW Atlas child-seat anchors 26V732 — #1540/#1577.
  - Honda Takata 26V765 (810,592) — #1550/#1583; Toyota Takata 26V748 — #1493/#1563.
  - Hyundai ACU 26V728 — #1400/#1429/#1435/#1444.
  - Waymo 26E086/26E087 — #1619. Ram Classic ABS 26V756 — #1620. Tundra camshaft 26V750 — #1507. Explorer airbag burns PE26008 — #1590. Chicco Fit360 PE26009 — #1572. GM EV brakes 26V717 — #1387. Mack/Volvo knuckle 26V758/26V759 — #1626.
  - IIHS Palisade/Prius Top Safety Pick+ — the release is May 14, 2026, not November; a November reprint date fooled the first search. Not fresh.
  - Genesis GV80 ball joint 26V766 (188 cars) — too small, passed over twice already.
  - Gillig Low Floor EV 26V755 (1,323 electric transit buses) — genuine and uncovered, held as alternate (#1628 note).

## Facts (verified)
- **IIHS release, Oct 8, 2026:** "Cargo vans and heavy-duty pickups lag behind passenger vehicles when it comes to front crash prevention." Second round of IIHS's new commercial-vehicle program (first round, June 2026, covered seat-belt reminders and driver protection features). Same test protocols and four-tier ratings (Good/Acceptable/Marginal/Poor) as passenger vehicles.
- **Vehicles tested:** 7 cargo vans + 4 Class 3 pickups (GVWR 10,001–14,000 lbs). 11 total.
- **Vehicle-to-vehicle ratings:** Good 1 (Mercedes-Benz Sprinter 2500); Acceptable 1 (Chevrolet BrightDrop 400); Marginal 2 (Rivian RCV-Delivery 500, Ram 3500); Poor 7 (Chevrolet Express 2500, GMC Savana 2500, Ford Transit T250, Ram ProMaster 2500, Chevrolet Silverado 3500HD, GMC Sierra 3500HD, Ford F-350).
- **Pedestrian ratings:** Good 2 (BrightDrop 400, Rivian RCV-Delivery 500); Acceptable 3 (Sprinter 2500, F-350, Ram 3500); Marginal 4 (Transit T250, ProMaster 2500, Silverado 3500HD, Sierra 3500HD); Poor 2 (Express 2500, Savana 2500).
- **No pickup earned Good in either test.** Best pickup result: Acceptable (F-350 and Ram 3500, pedestrian only).
- **F-350 detail (Autoblog):** avoided the passenger-car target at 31 mph only; in four other tests above that speed it failed; in one 43-mph test it failed to reduce speed at all.
- **Silverado 3500HD detail (Autoblog/The Autowire):** failed to avoid the passenger-car target in all six runs; slowed 12 mph in one run and not at all in the other five; 7 mph once against the motorcycle.
- **Transit T250 detail (The Autowire):** Ford lists Pre-Collision Assist with AEB as standard, still rated Poor. Against the car target it cut 27 mph at 31 mph and 23 mph in the centered 37-mph run, then did not slow at all in the offset 37-mph run or either 43-mph run. Against the motorcycle it slowed 7 mph once, not at all in the other five, and gave no timely warning in any of the six runs.
- **Sprinter detail:** avoided the car target in all six runs and the motorcycle in five; in the sixth (43 mph, motorcycle off-center) it slowed 20 mph without a timely warning.
- **Express/Savana:** Poor/Poor in both tests because they have no AEB at all. Design dates to 1996 (Autoblog). Same vans as #1625's steering-gear-nut recall (26V718, 12,715 vans, Oct 29, 2026).
- **BrightDrop 400:** the only vehicle with no Marginal or Poor score in the crash-avoidance tests (The Autowire). GM ended BrightDrop production Oct 21, 2025 (The Autowire).
- **Test protocol:** vehicle-to-vehicle evaluation runs the truck at a stationary passenger-car target and a motorcycle target at 31, 37, and 43 mph, centered and offset; forward-collision warning also tested against a semitrailer target. Tests run unloaded or in incomplete builds; IIHS notes heavy loads and upfits may affect performance.
- **IIHS quotes:** President David Harkey: "These results are a wake-up call for commercial vehicle makers. Front crash prevention is especially important for these larger, heavier vans and trucks because of the danger they pose to other road users." VP David Kidd: "Our ratings show fleet managers which cargo vans and heavy-duty pickups offer the strongest protection against crashes with pedestrians and other vehicles."
- **The regulatory cutoff (verified, 49 CFR 571.127):** FMVSS 127, final rule May 9, 2024 (89 FR 39686), requires FCW + AEB + pedestrian AEB only for passenger cars, MPVs, trucks, and buses with GVWR of 4,536 kg (10,000 lbs) or less, manufactured on or after Sept 1, 2029. Every Class 3 pickup in this test is 10,001–14,000 lbs GVWR — outside the rule by definition. NHTSA's Nov 2026 NPRM (Docket NHTSA-2026-2476) proposes delaying the light-vehicle compliance date two years, to Sept 1, 2031 (#1608).
- **Heavy-vehicle AEB proposal (July 2023, still a proposal as of Oct 2026):** NHTSA/FMCSA proposed AEB for heavy vehicles; estimated 19,118 collisions, 155 deaths, and 8,814 injuries prevented per year once fully deployed. As of October 2026 it remained a proposal.

## Original calculations (show the math)
1. **Poor share, vehicle-to-vehicle:** 7 of 11 = 63.6% Poor. Good share: 1 of 11 = 9.1%. For comparison, IIHS's Feb 2025 passenger-car front-crash-prevention round had 22 of 30 vehicles earn Good or Acceptable — the commercial fleet is inverted.
2. **Pickups, either test:** 0 of 4 Good in vehicle-to-vehicle, 0 of 4 Good in pedestrian. The best a 14,000-lb truck can do in IIHS's tests is Acceptable, and only against pedestrians.
3. **Vans vs pickups, vehicle-to-vehicle:** vans 4 of 7 Poor (57%); pickups 3 of 4 Poor (75%). The trucks are worse than the vans.
4. **Kinetic energy at 43 mph (illustrative):** KE = 1/2 m v-squared. A ~7,000-lb F-350 at 43 mph (19.2 m/s) carries about 585 kJ; a 3,500-lb car at the same speed carries about 293 kJ. The truck hits with roughly twice the energy of a car — and in the 43-mph test the F-350 did not slow at all, so the full 585 kJ arrived at the target. Labeled illustrative: test weight is unloaded curb weight, approximately 7,000 lbs for a crew-cab F-350.
5. **Age of the worst vans:** Express/Savana design dates to 1996 — 30 years old in 2026. A van designed the year the first DVD players shipped still has no automatic emergency braking, and it is still on sale.
6. **The mandate gap in one line:** FMVSS 127 covers up to 10,000 lbs; the lightest Class 3 pickup starts at 10,001 lbs. The cutoff misses by one pound, and everything above it is unregulated.

## Strongest counterargument (full strength)
These are work trucks, tested unloaded, and IIHS itself says heavy loads and upfits may change performance. A Transit full of tools or an F-350 towing a trailer is not the vehicle IIHS tested, and a professional driver in a fleet truck is not the average commuter. The Express and Savana are cheap for a reason: small businesses buy them because they cost tens of thousands less than a Sprinter, and a Poor rating on a van that mostly does low-speed city deliveries matters less than it looks. And the BrightDrop, the one van that aced the tests, was so expensive to build that GM killed it. The market already voted. The honest answer: the counterargument is about the buyer's wallet, not the victim's body. A 7,000-pound truck that cannot see a motorcycle at 43 mph is a danger to everyone around it regardless of who signed the purchase order, and "tested unloaded" cuts both ways — a loaded truck stops worse, not better.

## Limitations (what this does NOT prove)
- IIHS tested unloaded vehicles (or incomplete builds). Loaded performance is untested and would almost certainly be worse, but that is an inference, not a rating.
- No crash or injury counts are attached to these specific models' AEB failures. The ratings are test performance, not real-world outcomes.
- The F-350's exact test weight was not published in the coverage used; the kinetic-energy figure is illustrative math on an approximate 7,000-lb curb weight, labeled as such.
- The BrightDrop production-end claim rests on The Autowire's reporting (Oct 21, 2025); GM's own announcements frame it as a production pause/idling. Article will say GM stopped building it, citing the trade press, not assert a permanent shutdown.
- No model-year-by-model-year breakdown beyond the ranges IIHS published (e.g., "2025-27" ranges). Do not assert a specific model year's rating beyond the published range.

## Actionable takeaways
- Fleet buyers: the Sprinter 2500 is the only tested work vehicle with a Good vehicle-to-vehicle rating; the BrightDrop 400 is the only one with no weak score, but GM stopped building it — buy used or move fast. Everything else is Marginal or Poor at avoiding the car in front.
- If you drive an Express or Savana for work: your van has no AEB at all. It is a 1996 design. The only crash prevention is you. Keep following distance generous and assume the van will not save you.
- If you share the road with Class 3 pickups: give them room. The federal AEB mandate does not cover them, and IIHS just showed three of four cannot stop for the car ahead at highway-test speeds.
- Buying a 2026 work truck? Ask the dealer for the IIHS front-crash-prevention rating by name. "Standard AEB" on the spec sheet meant nothing for the Transit — it still rated Poor.
- Check your van or truck for open recalls at nhtsa.gov/recalls. The Express/Savana were just recalled for a steering-gear nut (26V718, #1625).

## Sources (3+ primary)
1. IIHS, "Cargo vans and heavy-duty pickups lag behind passenger vehicles when it comes to front crash prevention," news release Oct 8, 2026 (MediaRoom listing, Sept 30, 2026) — https://mediaroom.iihs.org/news-releases?l=50
2. IIHS via MOTOR, "IIHS Finds Gaps in Commercial Vehicle Crash Prevention," Oct 19, 2026 — https://www.motor.com/2026/10/iihs-commercial-vehicle-crash-prevention-ratings/ (full ratings table, Harkey/Kidd quotes)
3. Autoblog, "Heavy-Duty Pickups Are Failing New Crash-Prevention Tests," Oct 8, 2026 — https://www.autoblog.com/news/heavy-duty-pickups-are-failing-new-crash-prevention-tests (F-350 43-mph detail, Silverado all-six failure)
4. The Autowire, "IIHS Commercial Vehicle Ratings: Work Vans and Pickups Fall Short," Oct 14, 2026 — https://theautowire.com/2026/10/14/the-only-work-van-with-no-weak-spot-in-iihss-new-tests-is-one-gm-stopped-building/ (Transit test detail, BrightDrop production end)
5. Automotive Fleet, "IIHS Crash Avoidance Tests Reveal Safety Gaps in Cargo Vans and Work Trucks," Oct 22, 2026 — https://www.automotive-fleet.com/articles/iihs-crash-avoidance-tests-reveal-safety-gaps-in-cargo-vans-and-work-trucks (full ratings table)
6. Jalopnik, "IIHS Launches New Attack In War To Make Heavy-Duty Trucks And Cargo Vans Less Deadly," Oct 2026 — https://www.jalopnik.com/2282710/iihs-heavy-duty-trucks-cargo-vans-crash-safety-tests/ (program context, June 2026 first round)
7. FMVSS 127, 49 CFR 571.127 (10-1-25 Edition) — https://www.govinfo.gov/content/pkg/CFR-2025-title49-vol6/pdf/CFR-2025-title49-vol6-sec571-127.pdf (S3 application: GVWR 10,000 lbs or less)
8. NHTSA NPRM, Docket NHTSA-2026-2476 (Nov 2026) — https://www.nhtsa.gov/document/nprm-automatic-emergency-braking-systems-light-vehicles (proposed 2-year delay to Sept 1, 2031; FMVSS 127 scope restated)

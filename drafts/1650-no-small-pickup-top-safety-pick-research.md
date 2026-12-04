# Research — #1650: No Small Pickup Is an IIHS Top Safety Pick

**Slug:** 1650-no-small-pickup-top-safety-pick
**Journalist:** Axle McScatter (Data Visualization Editor; kicker: By The Numbers)
**Date:** 2026-12-04
**News peg:** IIHS current small-pickup class summary, verified live 2026-12-04.

## The finding

Nine small pickups are on sale in the US. **Zero** of them earn a 2026 IIHS Top Safety Pick or Top Safety Pick+ award. Every single one fails at least one required test, and seven of the nine fail the same one: the updated moderate overlap front test, which puts a dummy in the rear seat.

## Primary sources

1. **IIHS, "Current vehicle ratings for small pickups"** (class summary, accessed 2026-12-04): https://www.iihs.org/ratings/class-summary/small-pickups
   - TSP requires Good in small overlap front, moderate overlap front, and side, plus acceptable-or-good headlights on all trims, plus an acceptable-or-good pedestrian front crash prevention system.
   - TSP+ additionally requires a Good pedestrian rating and acceptable-or-good vehicle-to-vehicle 2.0 rating.
2. **NHTSA FARS 2014–2023** via repo `fars_output.js` (FARS_BY_MODEL): fatality rates per 100M VMT.
3. **IIHS, "About the awards and ratings"** (same page): test definitions — moderate overlap is a 40 mph test with a dummy seated behind the driver.

## The table (IIHS, Dec 4 2026)

| Truck | Small overlap | Moderate overlap | Side | Headlights | V2V 2.0 | Pedestrian | Fails TSP on |
|---|---|---|---|---|---|---|---|
| Ford Maverick 2027 | G | **M** | G | GA | A | G | Moderate |
| Hyundai Santa Cruz 2027 | G | **A** | G | G | M | A | Moderate |
| Toyota Tacoma 2027 | G | **M** | G | A | G | G | Moderate |
| Nissan Frontier 2027 | G | G | **A** | AM | P | A | Side |
| Ford Ranger 2026 | G | **M** | **A** | AM | not tested | not tested | Moderate + side |
| Chevrolet Colorado 2027 | G | **M** | G | AP | P | A | Moderate |
| GMC Canyon 2027 | G | **M** | G | A | P | A | Moderate |
| Honda Ridgeline 2026 | **A** | **P** | G | M | P | P | Moderate + small overlap |
| Jeep Gladiator 2027 | **A** | G | G | MP | not tested | P | Small overlap |

Count: 7 of 9 fail moderate overlap (M/A/P). Only Frontier and Gladiator pass it; both fail elsewhere. Zero TSP, zero TSP+.

## Original cross-tab: lab vs. real world (FARS 2014–2023)

FARS fatality rates (deaths per 100M VMT) for the nameplates with data:

| Model | FARS rate | FARS deaths (10 yrs) | IIHS moderate overlap |
|---|---|---|---|
| Honda Ridgeline | 0.24 | 84 | Poor |
| Chevrolet Colorado | 0.28 | 348 | Marginal |
| GMC Canyon | 0.59 | 209 | Marginal |
| Toyota Tacoma | 0.80 | 2,274 | Marginal |
| Nissan Frontier | 1.45 | 1,030 | Good |
| Ford Ranger | 2.91 | 3,089 | Marginal |

**The inversion:** the truck with the lowest real-world fatality rate (Ridgeline, 0.24) has the worst lab score (Poor). The truck with the only Good moderate rating (Frontier, 1.45) kills at 6x the Ridgeline's rate. The updated moderate test measures rear-seat dummy injury in a 40 mph frontal; FARS rates are dominated by driver deaths across all crash types. The two instruments measure different things, and they disagree.

**Missing from FARS:** Maverick, Santa Cruz, Gladiator are absent from the 2014–2023 FARS file (launched 2020–2022, under the 50-death inclusion threshold for the window). Their real-world rates are not yet measurable in this dataset.

**Context rates:** full-size Silverado 1.25, F-150 1.04 (from FARS file; see #1647). Four of the six small pickups with FARS data are below the Silverado's rate.

## Why it matters / what to do

- Small pickups are the default first truck for young buyers and fleets. The class sells on "truck capability, car footprint" and none of it clears IIHS's bar.
- The common failure is the rear seat. If you carry kids or passengers in the back, the updated moderate test is the rating to watch, not the small-overlap score every truck aces.
- Buying advice: of the nine, only the Frontier passes the updated moderate test, and it fails on side impact and crash prevention instead. There is no "safe pick" in this class right now; check the rear-seat rating specifically, and if the back seat matters, a small SUV in the same price range (CX-30, Forester, Tucson — all TSP+) clears the bar the trucks miss.

## Limitations

- IIHS ratings are model-year specific; 2026 vs 2027 model years are mixed in the table as tested.
- FARS rates use estimated VMT, not odometer readings (±15% uncertainty for low-volume models); Ridgeline's 84 deaths over 10 years is a small sample.
- The updated moderate overlap test is stricter than the test these trucks were designed against; a Marginal today is not the same as a Marginal in 2015.
- FARS 2014–2023 predates the current generation of several of these trucks (Tacoma redesigned 2024, Ranger 2024, Colorado/Canyon 2023).

## Strongest counterargument

The headline overstates the danger. Real-world death rates for these trucks are low: four of six nameplates with FARS data are safer than a Silverado, and the Ridgeline is among the safest vehicles in the entire FARS file. The updated moderate test is a deliberately harsh new bar aimed at rear-seat protection, and failing it does not mean the truck is a death trap — it means the back seat lags the front. A buyer who never carries rear passengers is barely affected by the failure that defines this story.

## Kill test / duplicate check (verified 2026-12-04)

- Ford 26V782 CO recall: covered #1631. Porsche 26V762: #1633. BMW 26V733: #1548/#1595. GM Lyriq 26V717: #1643. Hyundai 26V728: #1400/#1435. Genesis 26V766 + BMW 26V775: #1632. Jeep Compass 26V772: #1627. IC Bus EVSB: #1645. Hyundai Kona 26V069 (Feb 2026, knuckle): stale, knuckle theme covered #1036/#1163/#1405/#1626.
- No prior article on small pickups + Top Safety Pick: queue grep for "pickup" + "top safety"/"tsp"/"iihs" returned only #1189/#1198 (heavy-duty AEB tests) and #1196 (compact pickup death gap). #1647 covered full-size rear-seat failure (Silverado vs Mazda3), not small pickups.
- IIHS 75 safest list: #1622 — different angle (list, not class shutout).

## Verdict

Proceed. Genuine novelty: a whole class with a 0-for-9 award record, plus a documented lab-vs-real-world inversion (Ridgeline safest in FARS, worst in the lab). Actionable: rear-seat rating guidance for buyers.

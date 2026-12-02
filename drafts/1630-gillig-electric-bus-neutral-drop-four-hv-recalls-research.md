# Research — #1630: Gillig electric buses drop into neutral (26V755 + EV recall thread)

**Slug:** `1630-gillig-electric-bus-neutral-drop-four-hv-recalls`
**Journalist:** Axle McScatter (data visualization editor / statistical roundups beat — this is a recall census)
**Kicker:** By The Numbers
**Date:** December 1, 2026

## Angle (1–2 sentences)
Gillig just recalled 1,323 electric city buses because a resolver cable can silently drop a 40-foot bus from drive into neutral with no warning. It is the fourth high-voltage electrical recall on the same bus platform in 23 months, and the fifth Gillig Low Floor recall of calendar 2026 — the electric bus keeps failing, and every time it fails differently.

## Self-critique gate
- Surprising after 1,629 articles? Yes: first electric-transit-bus census on the site; first article built from a full NHTSA API enumeration of one platform (MY2023–2026 queries, 25 distinct campaigns); the EV thread (four high-voltage recalls, four different components) is an original cross-tab nobody ran. The bus that carries 40 passengers losing drive power without warning is a new failure mode for the site.
- Real data with sources? Yes: NHTSA recalls API (api.nhtsa.gov, primary source, all campaign summaries quoted verbatim), Part 573 filing details via trade/aggregator coverage, Gillig's own BEB history, King County Metro and PSTA fleet orders.

## Kill test — PASS
- **Duplicate screen (queue slug + full-text grep, Dec 1, 2026):** zero hits for "gillig" except #1419; zero hits for "26v755", "transit-bus", "electric-bus", "low-floor", "resolver", "neutral-drop". Nearest neighbors:
  - #1419 (Gillig L9 hose cascade, 33,930 vehicles) — covers 26V707 as one chapter of a Cummins hose story; different defect, different analysis. 26V707 appears here only as one row of the 2026 census, cited to #1419.
  - #1143 (E-One fire trucks, loose wire fire risk) — different maker, different vehicle class.
  - #1162 (Rosenbauer do-not-drive, cracked rim welds) — different maker and defect.
  - #1040 (Blue Bird G5E electric school bus wiring) — school buses, not transit; different defect.
- Killed this run, all already covered or too thin:
  - Rosenbauer 26V740 fuse-box fire risk (937 fire trucks, Nov 9, 2026) — passed over twice already (#1627 note); third fire-truck-fire piece in seven weeks, single-campaign, weaker than the Gillig census.
  - BMW 26V733 water-pump park-outside — #1490/#1548/#1595.
  - Honda Takata 26V765 (810,592) — #1550/#1583; Toyota Takata 26V748 — #1493/#1563.
  - Honda steering 26V721 — #1593/#1457. Ram Classic ABS 26V756 — #1620. Explorer PE26008 airbag burns — #1590. Chicco Fit360 PE26009 — #1572. Rivian tire placard 26V761 — #1581. Ford Explorer Police Interceptor map lights 26V726 — #1466. BMW convertible mirror 26V757 — 83 cars, too small.
  - IIHS driver death rates (Kia Rio 170, Versa 164, Audi Q7 0) — the release is dated July 30, 2026, not November; November coverage is syndication churn. Site already covered it twice: #985 (Rio) and #993 (Ram 3500 other-driver).
  - NHTSA AEB mandate delay NPRM (2029→2031) — #1608, Nov 27, 2026.
  - NHTSA 2024 FARS overview (39,254 deaths, −4.3%) — mined out: #1413 (SUV deaths rose), #1611 (every occupant died less except SUVs), #1399 (state map), #1609 (Maine), #1618 (children), #1448 (speeding), #1154/#1155/#1455 (injury divergence).
  - IIHS small-SUV awards / RAV4-CR-V back-seat gap — #1244/#1408/#1484/#1557/#1622.

## Facts (verified)
- **26V755000, reported Nov 18, 2026 (NHTSA API, primary):** "Gillig, LLC (Gillig) is recalling certain 2023-2026 Low Floor electric transit buses. The EV resolver cable may lose electrical connectivity, unexpectedly switching from drive to neutral with no warning." Consequence: "An unexpected switch to neutral can cause a loss of drive power and increase the risk of a crash." Remedy: "Gillig will replace the external resolver cable support bracket and clamp, free of charge. Owner notification letters are expected to be mailed December 14, 2026." Population: 1,323 vehicles. Build window: Jan 25, 2023 onward (through Oct 2026). Bracket part: 13-79720-000. Gillig customer service: 1-800-735-1500. Component: ELECTRICAL SYSTEM:PROPULSION SYSTEM:CABLES:FASTENER/CONNECTOR.
- **What a resolver is:** the resolver reports the electric motor's rotor position to the drive controls (TML). The drive controller needs rotor position to commutate the motor; lose the signal and the safe state is neutral — a bus that stops being a bus, silently, in traffic.
- **The 2026 Low Floor census (NHTSA API, MY2023–2026 queries):** five campaigns filed in calendar 2026 — 26V142 (Mar 12, air compressor intake pipe may contact and damage the fuel line, fire risk), 26V144 (Mar 13, high-voltage cable splice reduces amp capacity, overheat, fire risk; software interim, cable replacement final), 26V190 (Mar 26, FMVSS 120 placard GAWR exceeds Michelin tire load rating), 26V707 (Oct 23, 1,853 buses, remote fuel filter hoses separate, fuel leak + engine stall; Cummins L9 cascade chapter, see #1419), 26V755 (Nov 18, resolver neutral drop).
- **The EV high-voltage thread (four campaigns, four different components):** 24V959 (Dec 20, 2024 — high-voltage electric air compressor not connected to the High Voltage Interlock Loop, so the loop cannot detect a loose/disconnected power cable; shock risk), 25V203 (Apr 2, 2025 — high-voltage batteries may have loose hardware that can fall inside the pack and short-circuit; fire risk, plus battery contactors may open suddenly and cause loss of drive power), 26V144 (Mar 13, 2026 — HV cable splice overheat, fire risk), 26V755 (Nov 18, 2026 — resolver cable, neutral drop). One system, four failure modes, none of them the same part twice.
- **Also on the platform:** 24V958 (Dec 20, 2024 — fire suppression relay cable chafing against a mounting bolt can fail, so the fire suppression system itself can fail during a fire). The bus's fire extinguisher can break the same way its wiring does.
- **Scale of the EV program:** Gillig debuted its battery-electric bus in May 2019; Gen3 buses carry up to 686 kWh (BorgWarner/Akasol packs). King County Metro (Seattle) has a firm order for 89 Low Floor EVs with options up to 395; PSTA (St. Petersburg, FL) has a 62-bus, five-year contract. First buses entered service in Seattle Feb 2, 2026. Gillig builds the buses in Livermore, California, and is the leading U.S. manufacturer of heavy-duty transit buses.
- **November context:** 26V755 was one of 65 vehicle and related recalls NHTSA had posted for November 2026 (TML, Nov 29).

## Original calculations (show the math)
1. **Five recalls in 251 days:** Mar 12 → Nov 18, 2026 = 251 days, 5 campaigns = one Low Floor recall every ~50 days on average (4 intervals averaging 62.75 days). Three of the five landed within 15 days (Mar 12, 13, 26).
2. **Four HV recalls in 698 days:** Dec 20, 2024 (24V959) → Nov 18, 2026 (26V755) = 698 days ≈ 23 months. Four distinct high-voltage failure modes in under two years — shock risk, battery short-circuit fire, cable overheat fire, silent neutral drop.
3. **Loss-of-drive-power thread:** three campaigns carry loss of drive power as a stated consequence — 25V203 (battery contactors open), 26V707 (engine stall), 26V755 (neutral drop). The newest one is the only one with no warning at all.
4. **1,323 buses, one bracket:** the entire 26V755 population (2023–2026 EV production window, built Jan 2023–Oct 2026) is fixed by replacing a support bracket (part 13-79720-000) and a clamp. The failure is not the cable; it is the hardware holding the cable.
5. **Fire-risk share of the 2026 census:** three of the five 2026 campaigns list fire as a consequence (26V142 fuel line, 26V144 HV cable overheat, 26V707 fuel leak). The electric bus's fire risks arrive by cable, hose, and battery — three different routes to the same outcome.

## Strongest counterargument (full strength)
1,323 buses is small next to a million-car recall, and Gillig found this itself and filed voluntarily — no injuries, no crashes, no NHTSA investigation forced it. The resolver fix is a bracket, not a redesign, which suggests a supplier tolerance issue, not a fundamentally broken bus. Transit buses also fail safe by design: neutral is the safe state, and a bus that loses drive power still has brakes and steering, unlike a car that loses power steering. And the census framing is arguably unfair: five campaigns include a tire placard typo (26V190) and a Cummins hose (26V707) that also hit ten other manufacturers — Gillig is not uniquely bad, it is just the name on the filing. The honest answer: all true, and none of it changes the pattern that matters. Four high-voltage recalls in 23 months on one platform, each a different component, means the EV integration — not any single part — is where the failures live. A bus full of 40 passengers dropping into neutral without warning in an intersection is a real hazard even if the brakes still work, because the hazard is the bus becoming a 40-foot obstacle in live traffic. And "voluntary filing" is what every manufacturer does after NHTSA's reporting rules make hiding it worse.

## Limitations (what this does NOT prove)
- No incident, injury, or crash count appears in the public NHTSA summary for 26V755; the filing's consequence is the risk itself. Do not assert anyone was hurt or stranded.
- Unit counts for 26V142, 26V144, and 26V190 were not retrievable from the public API summary (the API returns summaries, not populations); only 26V755 (1,323) and 26V707 (1,853, per #1419) are stated with populations. Do not assert a total 2026 unit count.
- The "four HV recalls" thread groups campaigns by component family as NHTSA classifies them; it is an analyst grouping, not a NHTSA finding. Gillig has not stated a common root cause.
- The resolver-fail-safe explanation (controller needs rotor position; safe state is neutral) is standard EV drivetrain behavior as described in trade coverage, not a statement from Gillig's filing.
- The census counts campaigns filed in calendar 2026 affecting the Low Floor platform as returned by NHTSA's recalls-by-vehicle API for model years 2023–2026; campaigns covering only other model years or filed under a different model name would not appear.

## Actionable takeaways
- Transit agencies: check every Low Floor EV built Jan 2023–Oct 2026 by VIN at nhtsa.gov/recalls for 26V755; the letters go out Dec 14, 2026, but the VIN lookup works now and the fix is free.
- If you ride a Gillig electric bus: a sudden loss of power with no warning light is this defect, not driver error. Tell the driver to report it — NHTSA's complaint counts are what turn a bracket replacement into a pattern.
- Fleet buyers: ask Gillig for the full recall history of the Low Floor EV platform, not just the current campaign. Four high-voltage recalls in 23 months is the number that matters, and it is not in any brochure.
- If you maintain these buses: the 26V755 fix is a bracket and clamp, but inspect the resolver cable routing on every EV in the fleet, not just the ones in the campaign window.

## Sources (3+ primary)
1. NHTSA recalls API (primary), Gillig Low Floor MY2023–2026 — https://api.nhtsa.gov/recalls/recallsByVehicle?make=gillig&model=low%20floor&modelYear=2025 (26V755, 26V144, 26V142, 26V707 summaries quoted verbatim; MY2023/2024/2026 queries for the full census)
2. TML, "Gillig Recalls 1,323 Electric Buses That Can Slip Into Neutral," Nov 2026 — https://tml.news/stories/gillig-recalls-electric-buses-neutral/ (1,323 population, Jan 25 2023 build start, bracket part 13-79720-000, resolver function, "one of 65 November recalls")
3. Vehicle Recall / Vehicle Safety Recalls / fixes.com, 26V755000 — https://vehicle-recall.com/recalls/26v755000-gillig-fastener-connector (population, remedy, Dec 14 letters, 1-800-735-1500)
4. NHTSA FARS / IIHS background: Gillig BEB history — https://www.masstransitmag.com/bus/vehicles/hybrid-hydrogen-electric-vehicles/article/21231597/c-tran-awards-gillig-contract-to-bring-first-electric-buses-into-fleet (BEB debuted May 2019, Cummins propulsion, Low Floor platform); https://www.electrive.com/2024/03/19/gillig-to-deliver-up-to-395-electric-buses-to-the-greater-seattle-area/ (King County Metro 89 firm / up to 395, 686 kWh)
5. #1419 queue entry (26V707: 1,853 buses, Cummins L9 cascade, 10 recalls, 33,930 vehicles) — internal cross-reference

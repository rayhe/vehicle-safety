# Research — #1672: Ford Explorer Left Low Beam Fades Out (26V774)

**Slug:** 1672-ford-explorer-headlight-fades-to-dark-26v774
**Journalist:** Clara Rollover (consumer safety advocate; VIN-check + two-letter timing angle)
**Kicker:** Investigation
**Date:** December 6, 2026

## News peg
NHTSA campaign 26V774 (Ford 26C53), filed Nov 24, 2026, posted Dec 3, VINs searchable Dec 2. 15,356 model-year 2026-2027 Ford Explorers, built Apr 30–Jul 21, 2026. Left low beam LED improperly mounted to its heatsink by supplier North American Lighting (Muscle Shoals, AL); poor heat dissipation leads to loss of light output. FMVSS 108 noncompliance.

## Verified facts (primary sources)
- **Population:** 15,356 Explorers (2026 built from Apr 30, 2026; 2027 built up to Jul 21, 2026). Ford Part 573 via Motoring Chronicle; confirmed by KBB and NHTSA API (api.nhtsa.gov recallsByVehicle, 26V774000, ReportReceivedDate 24/11/2026).
- **Defect mechanism:** LED inside left-hand headlamp assembly (part RB5B-13W030-AG) may have been mounted improperly to its heatsink; poor mount prevents adequate heat dissipation, leading to loss of light output. Gradual fade, then inoperative low beam — not a sudden burnout.
- **Defect rate:** Ford estimates 1% of covered SUVs carry the defect = ~154 of 15,356. The other ~15,202 owners get a recall letter for a headlight that works.
- **Timeline:** First warranty claim Jul 20, 2026. Issue reached Ford's Critical Concern Review Group Oct 9, 2026. 7 warranty claims tied to the problem. Field Review Committee approved field action Nov 17; filed with NHTSA Nov 24 (7 days later).
- **Injuries/crashes:** "Ford is not aware of any reports of accident or injury related to this condition." (Part 573)
- **Warning:** "If the condition occurs, customers will receive a lighting fault message in the instrument panel cluster." (Part 573)
- **Remedy:** Dealer replaces left headlight assembly free. Replacement is the same part with LEDs mounted properly to heatsinks. Interim owner letters Dec 14–18, 2026; remedy letters not before Q2 2027 (phased recall). Dealers notified Dec 2–4. Ford customer line 1-866-436-7332.
- **VIN caveat:** Vehicles "not produced in VIN order" — model year alone does not settle coverage; only a VIN check at nhtsa.gov/recalls or Ford's OASIS database does.
- **No park-it / park-outside flags** on the campaign record.
- **Explorer tally (own NHTSA API census, Dec 6, 2026):** Querying api.nhtsa.gov recallsByVehicle for a 2026 Explorer returns 17 campaigns. The site's own census in #1430 counted 14 as of Nov 7–8. Three more in a month (26V726 Police Interceptor interior lighting Nov 2, 26V774, 26V781 connecting-rod Nov 24). Includes multi-model campaigns; same method as #1430.

## Original contribution
1. **The fade, not the failure.** Every prior Ford headlight recall on this site was a sudden total loss (26C43 contaminated LED chip, #1054/#1067: 41,748 trucks, lights die in the dark). This one dims gradually as the LED cooks. A driver adapts to dimming light and does not notice their own headlights fading — the only tell is a cluster message most drivers will not connect to a dying headlight. The hazard is the slow onset.
2. **154-of-15,356 math.** Ford's own 1% estimate means 99% of the recall letters go to owners whose headlight is fine — the recall exists because Ford cannot tell which LEDs were mis-mounted without inspection. The letter is a sorting operation, not a repair notice.
3. **Two-letter gap.** Warning letter Dec 14–18; repair letter Q2 2027. Owners drive up to ~6 months knowing their headlight may fade, with no fix available. Compare: the Dec 5 batch's Genesis GV80 letters go Jan 18 with remedy available at the dealer visit.
4. **Four-month-old cars.** Youngest affected Explorers were built Jul 21, 2026 and the defect was filed Nov 24 — ~4 months from assembly line to federal recall.

## Strongest counterargument
This is a small, well-managed recall and arguably the system working: 1% defect rate, zero reported crashes or injuries, a dashboard warning that announces the fault, free replacement, letters out within 20 days of filing (inside NHTSA's 60-day limit). 15,356 cars is a rounding error next to the 704,152-vehicle CO recall filed the same week. The Explorer tally (17 campaigns) counts multi-model campaigns and includes a Police Interceptor-only lighting recall — it overstates how recall-prone a civilian Explorer is. The honest read: the story is the failure mode (slow fade you cannot perceive), not the scale.

## Limitations
- "Gradual fade" is inferred from the mechanism (heat damage degrades LED output over time) and the AutoSpies/Motoring Chronicle descriptions ("gradually lose light output"); the Part 573 does not publish a lux-over-time curve. Do not claim a specific dimming rate.
- The 14-to-17 tally comparison uses the site's own #1430 census method (NHTSA API, 2026 Explorer) — different query dates, same endpoint. State the method.
- No data on how many of the 7 warranty claims involved nighttime driving or whether any owner reported the fade before the cluster warning.

## Actionable takeaways
- 2026–2027 Explorer owners: check the VIN at nhtsa.gov/recalls now (VINs live since Dec 2); model year alone does not settle it.
- Watch the instrument cluster for a lighting fault message; if it appears, call Ford at 1-866-436-7332.
- Keep both letters: December's is a warning, Q2 2027's is the repair appointment. The fix is free.
- If buying a used 2026–2027 Explorer, check for open 26V774 alongside the other 16 campaigns touching the model year.

## Duplicate screen (killed this run)
- Ford 26V782 CO recall → #1631, #1662. Porsche 26V762 airbag → #1633, #1665. Jeep Compass 26V772 → #1627. Grand Cherokee DP26015 → #1639. Tesla DP23002 denial → #1658. Palisade DP26013 → #1538. Honda EA26007 start-stop → #1604. IIHS commercial AEB → #1629 et al. NHTSA H1 2026 estimates → #1458, #1494, #1598. Genesis GV80 26V766 → #1632. IIHS AEB pledge completion → #1646. Children 2024 deaths → #1407, #1618. FMVSS 213a → #1644. Thomas Built 26V702 → #1369. PACCAR 26V744 → #1542. BMW 26V731 → #1511. Rivian 26V761 → #1581. Ford 26V781 → #1657. Ford 26V777 → #1653. Ford 26V776 (6 vehicles, HPFP bolt) → too small standalone; torque-pattern sequel to #1632 considered, rejected (one 6-car campaign is not a new pattern finding). FARS sober-death paradoxes (Veloster #1064, Land Cruiser #1220, Solara #1013, Tracker #908) all covered.
- Ford LED headlight pattern (#1033, #1054, #1067, #1078, #1097, #1164) is about contaminated chips / sudden total loss — different failure mode; heatsink/fade angle is uncovered (grep: heatsink 0, fade 0, dimming 0, gradual 0).

## Sources
1. NHTSA Part 573 Safety Recall Report 26V774 (via Motoring Chronicle, which cites it directly): https://motoringchronicle.com/ford-recalls-15-356-2026-and-2027-explorers-whose-left-headlight-can-fail/
2. NHTSA recalls API record 26V774000 (api.nhtsa.gov/recalls/recallsByVehicle?make=ford&model=explorer&modelYear=2026)
3. KBB, "Ford Recalls Explorer SUVs for Failing Headlight Unit": https://www.kbb.com/car-news/ford-recalls-explorer-suvs-for-failing-headlight-unit/
4. Vehicle Service Pros, NHTSA Recalls Nov. 30–Dec. 4, 2026 (26V774 in weekly roundup): https://www.vehicleservicepros.com/industry-news/service-repair/article/55423062/national-highway-traffic-safety-administration-nhtsa-nhtsa-recalls-nov-30dec-4-2026-ford-jeep-porsche
5. NHTSA FARS: https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars
6. NHTSA recalls database: https://www.nhtsa.gov/recalls
7. FMVSS 108, 49 CFR 571.108: https://www.ecfr.gov/current/title-49/subtitle-B/chapter-V/part-571/subpart-B/section-571.108

## Kill test verdict
PROCEED. Fresh filing (Nov 24, posted Dec 3), uncovered failure mode (slow fade vs sudden loss), original math (154 of 15,356; 14→17 tally; 4-month-old cars; 6-month letter gap), and a real consumer action (VIN check + cluster watch). Not a retread of the Ford LED-chip recalls.

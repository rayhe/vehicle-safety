# Research — #1670: Rivian Window Switch Opens Doors (26V790)

**Slug:** 1670-rivian-window-switch-opens-doors-26v790
**Journalist:** Vin Wreckage (Existential Dread — the absurdity of a car that mishears you fits his beat)
**Date:** 2026-12-06
**Status:** RESEARCH complete, moving to DRAFT

## Angle (1-2 sentences)
A loose grounding bolt on Rivian's East Zone Controller lets a window-switch press unlatch a door or the front trunk, possibly while moving. The switches and the latches are both fine; the car is mishearing the driver, because one module runs all three systems and one bolt grounds it.

## Kill test
- **Genuinely newsworthy?** Yes. Smallest recall of the season (114 cars vs Ford's 704,152 the same week) with the most cinematic failure mode. A $100k EV whose door pops open when you roll down the window is a story, not a data dump.
- **Novel angle?** Yes. The coverage so far reports the recall; nobody has written the zonal-architecture reading: one module controls windows, door latches, and frunk, so one bad ground cross-wires them. Plus the 50-day remedy-vs-VIN gap (below) is original arithmetic.

## Facts (verified)
- **NHTSA campaign 26V790000**, reported Nov 27, 2026; Rivian internal number **FSAM-1928**. Verified directly against the NHTSA recalls API record for 2026 Rivian R1S (api.nhtsa.gov, ReportReceivedDate 27/11/2026, component ELECTRICAL SYSTEM, parkIt false, parkOutSide false, overTheAirUpdate false).
- **Population: 114 vehicles** — 100 R1S SUVs + 14 R1T pickups, model years 2025–2026, built **May 1, 2024 – Feb 11, 2026**.
- **Defect:** improperly tightened grounding fastener on the **Eastern Zone Controller (EZC)** module; the fastener can loosen over time and weaken the module's electrical ground.
- **Failure mode:** the EZC responds incorrectly to driver inputs — using the **window switches can unlatch a door or the front trunk**.
- **Consequence (NHTSA):** "An unlatched door or front trunk may open unexpectedly while the vehicle is in motion, increasing the risk of injury or a crash."
- **Warning:** none before the event. If a door or the frunk unlatches while moving, a notification appears on the driver display and an audible alert sounds — the alert fires *after* the latch releases.
- **Chronology (per Part 573 filing, via TruckDaily/AutoGuide summaries):** warranty claim on a vehicle with a loose EZC ground → investigation opened **June 2026** → recall decision **November 19, 2026** → Part 573 filed **November 27, 2026** → NHTSA acknowledgement **December 3, 2026**.
- **Remedy:** inspect and repair or replace the EZC module, free of charge. Rivian's recall page lists the remedy as **available December 4, 2026**.
- **Owner letters + VIN lookup:** not until **January 23, 2027** — VINs become searchable on NHTSA.gov that day.
- **No related accidents or injuries** reported before filing (per filing summaries).
- **Contacts:** Rivian customer service 1-888-748-4261 (NHTSA record); 1-855-748-4265 to book the repair (Rivian recall page). NHTSA Vehicle Safety Hotline 1-888-327-4236.
- **Part:** Module C100392686-L Multifunction, East/RH.

## Original contributions (the article must contain these)
1. **Zonal single point of failure.** The window switches have no defect. The door latches have no defect. The frunk latch has no defect. The only defect is a shared ground on the module that runs all three. Consolidation is the story: Rivian's zonal architecture means one loose bolt is a cross-wiring event between systems that used to be physically separate. When your window switch and your door latch share a brain, a bad ground lets one impersonate the other.
2. **The 50-day gap (original arithmetic).** Remedy available Dec 4, 2026; owner letters and VIN lookup Jan 23, 2027. That is 50 days during which the fix exists but an owner cannot check whether their truck is included. Rivian will fix it free if you ask — but the federal system will not tell you to ask until January 23.
3. **Timeline arithmetic.** June 2026 investigation open to Nov 19, 2026 recall decision is about five and a half months of investigation for a 114-car recall — slow for a defect with a known physical cause (a fastener), fast compared with Ford's 1,407-day CO timeline (#1669). The contrast is the point: same month, two recalls, wildly different clocks.
4. **Population arithmetic.** 100 R1S vs 14 R1T: 88% SUVs. A 21-month build window (May 2024–Feb 2026) yielding 114 cars is a needle, not a haystack — Rivian traced it to a specific fastener population in its production records, not a model-year blanket.
5. **Smallest recall, strangest failure.** Same week NHTSA logged Ford's 704,152-car CO recall, Honda's 810,592-car Takata recall, and Toyota's 314,029-car Takata recall. Rivian's 114 cars are 0.016% of Ford's population — and the only recall where the car does something the driver never asked for.

## Limitations (must state in article)
- The June/Nov 19 chronology dates come from secondary summaries of the Part 573 filing (TruckDaily, AutoGuide, TheTruckSavers), not from the PDF itself; the core record (campaign, population, defect, remedy, dates) was verified directly against NHTSA's API.
- 114 vehicles, zero crashes, zero injuries: this is a defect story, not a body-count story. The risk is prospective.
- NHTSA's complaint database shows 17 electrical-system complaints on covered vehicles (16 before the recall), but those are general electrical complaints, not confirmed EZC unlatch reports — do not cite them as defect evidence.
- Rivian has not said how the fastener was under-torqued (tool fault, process gap, or supplier issue) — the filing describes the fastener, not the root cause on the line.

## Strongest counterargument (must state at full strength)
114 cars, no crashes, no injuries, fix already available, letters coming. This is a rounding error of a recall and the system worked exactly as designed: warranty claim, investigation, voluntary recall, free fix. Treating it as a scandal overstates it. The honest answer: it is not a scandal. It is a warning about what zonal consolidation does to failure modes — the next loose bolt might sit on a module that runs steering, not windows.

## Actionable takeaways
- Own a 2025–2026 R1S or R1T? Do not wait for the January 23 letter. Call Rivian at 1-888-748-4261, reference FSAM-1928, and ask whether your VIN is included — the remedy is already available (Dec 4).
- If a door or the frunk unlatches while you are moving, the display notification + audible alert is the car telling you it already happened. Pull over; do not keep driving with an unlatched door.
- Check any Rivian VIN at nhtsa.gov/recalls once the VINs post on January 23, 2027.

## Duplicate screen (killed this run)
- Ford CO 26V782 — covered #1669 (just shipped). Killed.
- Porsche airbag 26V762 — covered #1665. Killed.
- Jeep Compass 26V772 (faster than its tires) — covered #1627. Killed.
- BMW X3 pedestrian-perfect vs GLC/Q5 — covered #1624. Killed.
- NHTSA DOT HS 813 829 sub-category breakdown (2025 deaths) — mined repeatedly: #1663 "everything fell except cyclists", #1299, "senior-zero-improvement-2025", "seniors-zero-decline-8039-dead", "senior-safety-stall-519-excess-deaths", #1418/#1615 ejection, "driver-passenger-death-gap". Killed.
- Jeep Grand Cherokee brake-booster petition (Dec 3) — covered #1639. Killed.
- Honda Takata desiccant 26V765 — covered #1550/#1583. Toyota Takata 26V748 — covered #1563 ("recall of the recall"). Killed.
- Genesis GV80 26V766 ball joint — covered #1632. GM EV brake 26V717 — covered #1387/#1643. Honda steering 26V721 — covered #1593. VW Atlas child seat 26V732 — covered #1577. Sienna seatback — covered #1332. Land Cruiser fuel — covered #1248/#1340. Ram ABS 26V756 — covered twice (#1568, #1620). Killed.
- Rivian 26V790: NO slug hits for rivian-ground / rivian-door / frunk / 26v790. Clear.

## Sources (3+ primary)
1. NHTSA recalls API record, campaign 26V790000 (verified directly 2026-12-06): https://api.nhtsa.gov/recalls/recallsByVehicle?make=rivian&model=r1s&modelYear=2026
2. NHTSA recalls database / VIN lookup: https://www.nhtsa.gov/recalls
3. Rivian Part 573 Safety Recall Report 26V790, filed Nov 27, 2026 (via TruckDaily summary with filing citations): https://truckdaily.com/rivian-r1t-r1s-recall-26v790/
4. AutoGuide, "Rivian Recalls R1S and R1T Models For Unlatching Doors and Frunk": https://www.autoguide.com/auto/car-recalls/rivian-recalls-r1s-and-r1t-models-for-unlatching-doors-and-frunk-44643205
5. TheTruckSavers, "Rivian Lists Repair for Door-Release Recall" (Dec 4 remedy availability): https://news.thetrucksavers.com/en/news/rivian-lists-repair-for-door-release-recall
6. NHTSA FARS database (background): https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars

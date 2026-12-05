# Research — 1651: Rivian Window Switch Unlatches Doors (26V790)

**Slug:** 1651-rivian-window-switch-unlatches-doors
**Journalist:** Rex Driverton (paradox beat: a window switch that opens doors)
**Date:** 2026-12-04
**Ship target:** 2029-01-18 (1 day after latest SHIP_BLOCKED #1650, 2029-01-17)

## The defect (verified across 3 sources)

- NHTSA campaign **26V790**, Rivian internal **FSAM-1928**, filed early December 2026, reported Dec 4, 2026.
- **114 vehicles:** 100 R1S SUVs + 14 R1T pickups, model years 2025–2026, built **May 1, 2024 – Feb 11, 2026**.
- Root cause: an **improperly torqued grounding fastener** on the **Eastern Zone Controller (EZC)** module.
- Failure mode: driver or passenger uses a power-window switch; the loose ground makes the EZC misread the input and fire the **door or front-trunk (frunk) latch** instead.
- Consequence per NHTSA: a door or the frunk can unlatch while the vehicle is moving, swing open, and raise the risk of occupant injury or a crash.
- **No accidents or injuries reported** before filing (per Wisevoter summary of the filing).
- **Investigation began June 2026** after a warranty claim involving a loose connection (Wisevoter).
- Remedy: inspect the EZC, repair the ground connection or replace the module, free of charge.
- Owner letters mailed **January 23, 2027**; VINs searchable on NHTSA.gov the same day. Rivian customer service 1-888-748-4261.

## Sources

1. AutoGuide, "Rivian Recalls R1S and R1T Models For Unlatching Doors and Frunk," Dec 4, 2026. https://www.autoguide.com/auto/car-recalls/rivian-recalls-r1s-and-r1t-models-for-unlatching-doors-and-frunk-44643205
2. IMPO / MBT Mag, "Rivian Warns Doors May Unlatch When Window Switches Are Used," Dec 2026. https://www.impomag.com/safety/news/22979497/rivian-warns-doors-may-unlatch-when-window-switches-are-used
3. Wisevoter, "Rivian Recalls 114 R1 Vehicles Over Window Switch Fault," Dec 4, 2026. https://wisevoter.com/world/us/2026/12/04/rivian-recalls-114-r1-vehicles-window-switch
4. NHTSA recalls database (VIN lookup from Jan 23, 2027). https://www.nhtsa.gov/recalls
5. Rivian R2 HV-battery fastener recall 26V625 / FSAM-1888 (14 vehicles, caught Sep 17, 2026) — site #1047/#1082/#1087/#1159.
6. Rivian 2022 steering-knuckle fastener recall, 12,212 vehicles (TechCrunch, Oct 7, 2022). https://techcrunch.com/2022/10/07/rivian-voluntarily-recalls-13000-evs-for-a-potential-loose-fastener/
7. Rivian instrument-panel ground-nut campaign RCA-78-26-001-1, Aug 5, 2026 (customer-satisfaction campaign, not a safety recall; loose/cross-threaded IP ground nut, no-start symptoms). https://evoutdoors.org/blogs/rivian-sleuth/rivian-r1t-r1s-ground-nut-no-start-campaign
8. Rivian HV distribution-box improper-grounding recall 25V537 (RRC-30-25-001-1, Aug 26, 2025). https://static.nhtsa.gov/odi/rcl/2025/RCRIT-25V537-0392.pdf

## Original contribution (the novel math)

**Rivian's grounding-and-fastener census — five campaigns, one failure mode:**

| Campaign | Date | Vehicles | Defect |
|---|---|---|---|
| Steering knuckle fastener | Oct 2022 | 12,212 | Fastener connecting upper control arm + steering knuckle improperly tightened |
| HV distribution-box ground (25V537) | Aug 2025 | not stated in sources checked | Improperly grounded connection inside HV battery |
| R2 HV battery fastener (26V625) | Sep 2026 | 14 | Under-torqued M6 HV battery fastener, passed automated torque station |
| Instrument-panel ground nut (RCA-78-26-001-1) | Aug 2026 | not stated | Loose/cross-threaded ground nut, car won't start |
| EZC ground fastener (26V790) | Dec 2026 | 114 | Loose ground, window switch pops doors/frunk |

- 26V790's 114 vehicles are **0.12% of the 98,828-vehicle 26V597 camera recall** population (site #977) — Rivian's biggest recall vs. its smallest safety recall, a 867-to-1 ratio.
- R1S:R1T split is **100:14, or 7.1 to 1**; R1S is 87.7% of the population.
- Build window **May 1, 2024 – Feb 11, 2026 = 651 days** of production for 114 vehicles — about **one affected vehicle per 5.7 days of production**.
- Investigation to filing: warranty claim June 2026 → filing early Dec 2026, roughly **5–6 months**; letters then take another **~50 days** (filing to Jan 23, 2027).
- Zonal-architecture point: the EZC is one module that owns windows AND latches for its zone of the truck. In an old car, a window switch and a door latch share nothing but a fuse box. In the R1, they share a brain and a single ground bolt. One bolt, two systems, zero redundancy in the ground path.

## Kill test

- **Newsworthy?** Yes. Filed this week, reported Dec 4, 2026; a window switch opening doors is a first-of-its-kind failure mode on the site.
- **Novel angle?** Yes. Not "another Rivian recall" — the census shows Rivian has now filed five fastener/grounding campaigns, and the EZC case is the first where a loose ground makes one control operate a different system entirely. The zonal-architecture coupling is the story.
- **Duplicate check (full queue, 2026-12-04):** 26V790 / FSAM-1928 / EZC / frunk-unlatch — zero hits. Rivian coverage on site: #977 (26V597 camera, 98,828), #1047/#1082/#1087/#1159 (26V625 R2 bolt, 14), #1496 (Rivian recall census, 3 campaigns), #1581 (26V761 tire placard), #877 (turn-signal expansion), #1133 (PE26004 toe link). None covers 26V790. Killed this run: Ford 26V782 (#1631, #1634), Porsche 26V762 (#1633), BMW 26V775 (#1632), NHTSA H1 2026 DOT HS 813 875 (#1053/#1353/#1402/#861 cover adjacent H1-2026 estimates), IIHS work-truck crash avoidance (#1144/#1189/#1327/#1341/#1417), IIHS small-SUV Poor roundup (rear-seat Poor covered #1592/#1484/#1557/#1584).

## Limitations

- Rivian has not published an estimated defect rate for 26V790 (unlike Ford's 18% on 26V782); do not invent one.
- The 25V537 and RCA-78-26-001-1 populations were not stated in the sources checked; the census counts campaigns, not vehicles, for those two.
- No accidents or injuries were reported — the risk is prospective, and the article must say so.
- The 651-day build window is calendar days; production was not continuous at a constant rate, so "one per 5.7 days" is an average, not a rate.

## Strongest counterargument

114 vehicles is a rounding error. Rivian builds tens of thousands of trucks a year; a 114-car recall with zero injuries is the system working — a warranty claim in June became a recall by December. The story is not that Rivian is unsafe; it is that zonal architecture concentrates failure modes, so a defect class that used to strand one switch can now cross-wire two systems. The counterargument is right about scale and wrong about the lesson.

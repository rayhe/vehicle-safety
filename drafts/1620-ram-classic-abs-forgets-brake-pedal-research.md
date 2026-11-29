# Research #1620 — Ram 1500 Classic ABS Software Forgets Where the Brake Pedal Is (26V756)

**Slug:** 1620-ram-classic-abs-forgets-brake-pedal
**Journalist:** Mia Crumplezone (Safety Engineering Editor — sensor/adaptation failure is her beat)
**Kicker:** Investigation
**Date:** 2026-11-29

## Angle (1-2 sentences)
A brake pedal drifts a fraction of an inch over two years of normal wear. The Ram 1500 Classic's ABS module was supposed to track that drift and adapt. It never learned. Now 82,843 trucks — every one of them, by FCA's own estimate — can light their brake lights with nobody braking, shift out of Park with nobody's foot on the pedal, and eventually lose stability control, AutoPark, and forward collision warning, with no warning first.

## Kill test
- **Genuinely newsworthy?** Yes. Filed with NHTSA November 19, 2026 — ten days ago. 82,843 trucks, 100% estimated defect rate, a truck that can roll out of Park on its own. Reuters covered it November 20.
- **Novel angle?** Yes. Not "another Ram recall." The defect is a *learning failure*: the software's one job was to adapt to pedal drift, and it doesn't. Plus the precedent: the same ABS module family already cost Ram a 1,025,432-truck recall in September 2024 (24V653) for disabling ESC — this is the second failure mode in the same module in two years. Plus the trigger: seven complaints from a single unnamed fleet.
- **Not covered already?** Verified against the queue: no 26V756 entry; no 24V653 standalone article; Ram census #1510 (Nov 14) predates the filing. Killed angles this run: Honda Takata 26V765 (#1550, #1583 already covered it), motorcycles 2024 (#1455, same source DOT HS 813 824), Intoxalock DP26014 (#1571), AEB mandate delay to 2031 (#1608), PACCAR 26V744 false braking (#1542), bicyclists 2024 (#1453), EA26007 start-stop (#1604), speeding 2024 (#1448), Rivian EDV 25V816 (filed Nov 25, 2025 — a year old, not new).

## Key verified facts
- **The recall:** NHTSA campaign 26V756, Chrysler (FCA US) recall A9D. Part 573 report filed November 19, 2026; NHTSA acknowledged November 20. Covers certain 2022–2024 Ram 1500 Classic pickups built September 12, 2022 to October 2, 2024 — the day Classic production ended. 82,843 trucks. FCA estimates 100% of them have the defect.
- **The defect:** ABS module software may misread inputs from the brake pedal and the brake pedal position sensor (BPPS). The module is supposed to adapt to normal pedal drift over time. It doesn't. Modules supplied by Aumovio Systems Inc. of Auburn Hills, Ram part numbers 68627430AA and 68469507AC.
- **Three consequences, in sequence:** (1) brake lights illuminate with no pedal application; (2) the truck can be shifted out of Park without a foot on the brake; (3) eventual loss of driver-assist features — electronic stability control (ESC), AutoPark, and forward collision warning (FCW). FCA says there is no warning before the failure.
- **The paper trail (as of October 21, 2026):** 6,001 warranty claims, 5,310 other service records, 48 field reports, 12 customer assistance records — 11,371 records total, across all markets. One potentially related accident, no injuries. NHTSA holds 153 owner complaints about ESC, exterior lighting, and hydraulic brakes on the covered vehicles, 152 of them received before the recall.
- **The trigger:** On February 5, 2026, NHTSA told FCA about seven vehicle owner questionnaires reporting brake lights stuck on and loss of ESC. All seven came from one fleet, which FCA contacted February–March 2026 to inspect the trucks. The fleet is not named in the filing.
- **The timeline:** First potentially related service records May 18, 2023. NHTSA's fleet complaints February 5, 2026. FCA's Vehicle Regulations Committee decided a safety defect exists November 12, 2026. Filed November 19 — within the five-working-day window in 49 CFR 573.6. VINs searchable on NHTSA.gov from November 26, 2026. Owner letters expected January 14, 2027 — 56 days after filing. Dealer notification on or about November 26, 2026.
- **The remedy:** Dealers reprogram the ABS module software, free of charge. No over-the-air update; a dealer visit is required. No park-it or park-outside instruction. Chrysler customer service: 800-853-1403.
- **The precedent:** September 5, 2024, campaign 24V653 (Chrysler 85B): 1,025,432 Ram 1500 trucks, model years 2019 and 2021–2024, ABS control module software malfunction can disable ESC, failing FMVSS 126. Same system, different failure mode, two years earlier.
- **The sibling recall:** Chrysler also recalled 669 Mopar ABS control modules (part numbers 68630789AA and 68630302AA) carrying the same software, sold as service parts.
- **Context:** NHTSA had posted 58 vehicle, tire, and accessory recalls in November 2026 as of November 24.

## Original contributions (show the work)
1. **13.7% of the trucks already left a paper trail.** 11,371 potentially related records (6,001 warranty + 5,310 service + 48 field + 12 customer assistance) against 82,843 trucks is 13.7%. Warranty claims alone are 7.2% of the population. For a defect FCA says affects 100% of the trucks, roughly one in seven had already generated a record before the recall existed.
2. **1,274 days from first signal to recall.** The earliest potentially related service records date to May 18, 2023. The defect determination came November 12, 2026 — 1,274 days later, about three and a half years. The filing itself was fast (seven days from determination); the three and a half years before it were not.
3. **Seven complaints from one fleet did what 152 complaints could not.** NHTSA held 152 owner complaints before the recall, but the filing's chronology starts with seven questionnaires from a single fleet on February 5, 2026. One fleet, speaking with one voice, moved the file; 152 individual owners did not. The decision came 280 days after that fleet contact.
4. **The same module, the second failure mode, 12.4x smaller.** 24V653 (2024) covered 1,025,432 trucks for ABS software disabling ESC. 26V756 covers 82,843 for ABS software misreading the pedal and eventually disabling ESC anyway. The 2024 recall was 12.4 times larger and addressed the same end state — a truck with no stability control — through a different fault in the same box. Fixing the module once did not fix the module.
5. **The defect is the missing adaptation, not the drift.** Brake pedals drift. That is normal, expected, designed-for wear. The recall's own language says the software "does not correctly adapt" to it. The failure is not that a part wore out; it is that the software was never taught the one thing it was installed to do. Every truck built in the 751-day production window carries the same untaught software.

## Limitations
- No crashes or injuries are attributed to the defect in the filing except one potentially related accident with no injuries. The article must not imply a body count.
- The 11,371-record count covers all markets, not only the U.S., while the 82,843 population is U.S. trucks — the 13.7% rate slightly overstates the U.S.-only rate, and the article says so.
- The 152 pre-recall complaints cover ESC, lighting, and brakes on these vehicles broadly, not all of them are confirmed to be this defect. The article must not present 152 as 152 confirmed defect reports.
- The fleet that filed the seven triggering complaints is unnamed; the article must not guess who it is.
- FCA's 100% defect estimate is the manufacturer's estimate in the Part 573 filing, not an observed failure rate — every truck has the defective software, not every truck has yet shown symptoms.
- Owner letters go out January 14, 2027; the article is written November 29, 2026, before any owner has been notified by mail.

## Actionable takeaways
- If you own a 2022–2024 Ram 1500 Classic: check your VIN at nhtsa.gov/recalls — searchable since November 26. Do not wait for the January letter.
- If your brake lights stay on with nobody braking, or your truck shifts out of Park without your foot on the pedal, that is this defect showing itself. Call Chrysler at 800-853-1403 (campaign A9D) and get the software update.
- If you park on a slope or unhitch a trailer: use the parking brake every time until the update is done. The "shift out of Park with no foot on the brake" failure is the one that moves a parked truck.
- If you shop used Rams: the Classic is the old-body truck sold alongside the new one through October 2024. Any 2022–2024 Classic is a candidate until a VIN check clears it. Ask for the A9D completion record, not a verbal assurance.

## Sources
1. NHTSA, Part 573 Safety Recall Report, campaign 26V756 (Chrysler A9D), filed November 19, 2026. https://www.nhtsa.gov/recalls
2. The Autowire, "Ram 1500 Classic Recall: 82,843 Trucks Over ABS Software," November 24, 2026 (Part 573 chronology, Aumovio supplier, part numbers, 6,001 warranty claims). https://theautowire.com/2026/11/24/ram-1500-classic-recall-abs-software-stability-control/
3. MotorBiscuit, "Brake Glitch Has Chrysler Recalling 82,843 Ram 1500 Trucks," November 2026 (BPPS wording, fleet origin, Oct 21 counts). https://www.motorbiscuit.com/a-brake-software-glitch-has-chrysler-recalling-82843-ram-1500-trucks/
4. Vehicle Service Pros, "NHTSA Recalls Nov. 23–27: Honda, Ram, Ford, Rivian, BMW," November 27, 2026 (week context, 26V756 summary). https://www.vehicleservicepros.com/industry-news/service-repair/article/55421704/nhtsa-recalls-nov-2327-honda-ram-ford-rivian-bmw
5. NHTSA campaign 24V653 (Chrysler 85B), September 5, 2024 — 1,025,432 Ram 1500 trucks, ABS software disables ESC, FMVSS 126. https://www.nhtsa.gov/recalls
6. The BRAKE Report, November 24, 2026 — 669 Mopar ABS control modules recalled for the same software. https://thebrakereport.com/recall/
7. NHTSA, Fatality Analysis Reporting System (FARS). https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars

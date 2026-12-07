# Research — #1680: The Dodge Journey That Wouldn't Let Its Driver Out (EA24-003)

**Slug:** `1680-dodge-journey-traps-driver-burning-car-ea24-003`
**Working title:** "She Pulled Over. The Car Caught Fire. The Doors Wouldn't Let Her Out."
**Journalist:** Vin Wreckage (existential dread columnist — the paradox is the story: a car built to protect you becomes a box you cannot open; last Vin was #1670)
**Kicker:** Existential Dread
**Date:** December 7, 2026

## Angle (1–2 sentences)
A 73-year-old woman pulled her 2009 Dodge Journey to the side of the road near Madison, Wisconsin, after the electrics went haywire, called her fiance, and then died inside the car as it caught fire because the doors and windows would not work. Four years later, NHTSA's engineering analysis of nearly a million Journeys is still open, past the agency's own 18-month deadline, and the manufacturer says there is no defect at all.

## Self-critique gate
- Surprising after 1,679 articles? Yes. The site has covered Takata ruptures, counterfeit airbags, airbags that fire and airbags that don't, and a Journey piece about missing AEB (#... journey-eleven-years-no-aeb-317-dead) — but never a car that traps its occupants, never EA24-003, and never a federal probe where the manufacturer's defense is "the child locks were on" for a driver who died in the front seat. The defect under review is not a part failing; it is the exit failing.
- Real data with sources? Yes: NHTSA ODI opening resume EA24-003 (static.nhtsa.gov, primary), NHTSA information request to FCA June 6, 2025 (primary), AP via Manufacturing.net on the fatal incident (primary reporting, victim named by Wisconsin State Journal), Carscoops Aug 2024 on the 19-report count, and the Dec 1, 2026 status check via the CarVins/CheapCarfaxAutocheck investigation tracker (secondary, corroborates "still open, no recall").
- Distinct voice? Vin: cosmic absurdity, the car as a sealed box, the manual's escape hatch nobody knows about. "Here's a fun fact that will ruin your morning commute" energy, applied to a door handle.

## Kill test — PASS
- **Duplicate screen (queue title/slug/note grep + drafts full-text grep, Dec 7, 2026):** zero hits for "EA24-003", "EA24003", "Journey entrapment", "trapped", "door lock" as a lead, "Mary Frahm", "TIPM7" as a lead. Nearest neighbors:
  - journey-eleven-years-no-aeb-317-dead — same model, different defect entirely (no AEB, 317 deaths). No overlap in facts.
  - #1086 (Tesla door release / NHTSA denial gap) — electronic door releases, different manufacturer and mechanism.
  - #1447/#1590 (Explorer side airbag burns) — airbag burns occupants; here the fire traps them. Adjacent horror, different defect.
- Killed this run, all already covered or too thin:
  - Ford 26V782 CO recall — #1669 (Dec 6).
  - Ford 26V777 instrument cluster recall-of-a-recall — #1653.
  - Porsche 26V762 airbag fires without a crash — #1633.
  - Jeep Grand Cherokee brake booster petition DP26015 — #1639.
  - Grand Design Reflection trailer brake lockup DP26016 — #1659.
  - Tesla sudden-acceleration petition denial DP23-002 — #1658 (Dec 5).
  - IIHS cargo van / Class 3 crash avoidance ratings — #1093/#1102/#1110/#1121/#1140 (five articles).
  - 2024 FARS SUV-only death rise — #1413/#1611.
  - Rivian 26V790 door-latch recall (114 cars) — #1670.

## The facts (all from NHTSA ODI documents unless noted)

- **Investigation:** EA24-003, engineering analysis opened **August 1, 2024**, upgraded from preliminary evaluation PE23-008 (opened May 1, 2023). Population: **992,643** Dodge Journey vehicles, model years 2009–2020. Still open as of December 1, 2026.
- **Subject:** "Inoperative door locks and windows may prevent vehicle occupants from exiting the vehicle during an emergency." (ODI opening resume, verbatim.)
- **The fatal incident:** December 9, 2022. Mary Frahm, 73, driving a 2009 Journey near Madison, Wisconsin, pulled to the side of the road after warning lights started flashing, the windshield wipers came on by themselves, and the horn started honking. The windows would not go down and the doors would not unlock. She called her fiance. The vehicle caught fire, apparently starting in the engine compartment, and she was unable to exit. She died. (AP via Manufacturing.net, May 2023; Wisconsin State Journal, January 2023.)
- **Report count:** 19 unique entrapment reports (7 to ODI, 13 to the manufacturer, duplicates eliminated). One fatality, zero other injuries. (NHTSA opening resume via Carscoops, August 2024.)
- **June 6, 2025 information request (EA24003-01):** primary subject component is the door latch and lock actuator assembly for all four doors; secondary component is the Totally Integrated Power Module 7 (TIPM7), the under-hood fuse and power box. The alleged defect is defined as any door that will not open when the interior handle is pulled, or anything else that keeps occupants from getting out through a door, apart from crash damage. The request lists 21 ODI report numbers as subject reports.
- **FCA's August 8, 2025 response:** the front door handles are mechanically connected to the latches and will open the doors when pulled, regardless of lock status or any lock command from the TIPM. On the 2022 death, FCA wrote that it is likely the child locks were on, which would explain why the rear inside handles did not open, while the front doors would still have opened. FCA found no trend tying fires near the TIPM7 to the problem, concluded there is no defect, and asked NHTSA to close the investigation. (Summarized by CarVins, December 2026; FCA response on file with NHTSA.)
- **Status:** NHTSA had not closed the investigation as of December 1, 2026. No Journey entrapment recall exists.
- **The manual's escape hatch:** the Journey owner's manual says the doors can be unlocked manually by pulling up a plunger on the top of the door trim panel. (AP/Manufacturing.net.)
- **The 2009 precedent:** in 2009, Chrysler recalled about 17,000 Journeys because an unused electrical connector could corrode and short circuit, potentially causing a fire. Same failure family — an electrical short that can start a fire — thirteen years before the fatal fire. (AP/Manufacturing.net.)

## The numbers that make it novel (original computation)

1. **1,459 days** from Mary Frahm's death (Dec 9, 2022) to today (Dec 7, 2026). Four years, no recall, no closure.
2. **858 days** since EA24-003 opened (Aug 1, 2024). NHTSA's stated goal for an engineering analysis is 18 months (~548 days). The probe is **310 days past** its own deadline.
3. **142 days** from the death to PE23-008 opening (May 1, 2023); **458 days** from PE to the EA upgrade (Aug 1, 2024).
4. **1.91 entrapment reports per 100,000 vehicles** (19 / 992,643). The rarity is the manufacturer's best argument and the deadliest part of the story: a one-in-52,000 failure mode that is unsurvivable when it happens.
5. **The child-lock paradox:** FCA's defense addresses the rear doors. The victim was the driver. The agency's own letter says "the driver of the vehicle... was unable to exit the vehicle." If the front handles are mechanically linked and always open, the driver's death is unexplained by FCA's answer, and NHTSA has not accepted the answer in the 16 months since FCA gave it.
6. **2009 to 2022:** the connector-corrosion fire recall (17,000 cars) and the fatal fire are 13 years apart, same model, same failure family. The 2009 fix covered a connector; the 2022 fire's origin is still, per ODI, under exploration.

## Context: what an engineering analysis is

An EA is the deeper stage of an ODI investigation, usually upgraded from a preliminary evaluation. NHTSA tests, requests engineering documents, and decides whether a safety defect exists. An open investigation is not a finding that a defect exists and puts no duty on anyone. An EA ends either with NHTSA closing it or asking the manufacturer for a recall. EA24-003 has now run more than 2.3 years.

## Limitations (must state in article)

- NHTSA has found no defect. FCA disputes that one exists. The article must present the entrapment allegation as alleged and under investigation, not established.
- The 19 reports are allegations, not confirmed defect cases; the count comes from the August 2024 opening resume and may have grown since — ODI has not published an updated count.
- The exact cause of the 2022 fire is still, per ODI, under exploration; the TIPM7 link is a hypothesis, not a finding.
- The 1,089 complaints figure cited by some trackers is the total complaint count for the model years at opening, not the count of entrapment reports — do not use it as the defect count.
- The child-lock claim is FCA's explanation, not a verified fact about the fatal vehicle.
- FARS has no Journey entrapment rows; this story's data anchor is the ODI file itself.

## Strongest counterargument

FCA's case is not frivolous. Nineteen reports across nearly a million cars over fourteen model years is a thin file, and the front doors are mechanically linked to their latches by design — a handle that physically pulls a cable does not care what the computer thinks. If the child locks were on, the rear doors behaved exactly as designed, and the driver's door remains the only open question. One death in a 2009 car with a 13-year-old electrical system could be age and corrosion, not a defect present at manufacture. NHTSA may well close this with no recall, and if it does, the four-year investigation will have been the system working as designed: slowly, skeptically, and without ruining a manufacturer on a hypothesis.

## What to tell readers (actionable)

- If you own a 2009–2020 Journey: test every door from the inside with the locks on and off, and check the rear child locks before you drive. Know where the manual lock plunger on the door trim is before you need it — it is the only exit if the electrics die.
- If any door ever fails to open from the inside handle, file a complaint at nhtsa.gov (ODI report) — the investigation's file is built from those reports, and 19 reports is what keeps it alive.
- A VIN check will not settle this: there is no recall, so nhtsa.gov/recalls shows nothing. The absence of a recall is not a clean bill of health; it is an open question.
- If your Journey ever shows the warning-light/wiper/horn electrical cascade Frahm described, pull over, get out immediately, and do not wait to diagnose it.

## Sources

1. NHTSA ODI, Opening Resume EA24-003 (Aug 1, 2024). https://static.nhtsa.gov/odi/inv/2024/INOA-EA24003-10819.pdf
2. NHTSA ODI, Information Request EA24003-01 to FCA (June 6, 2025). https://static.nhtsa.gov/odi/inv/2024/INIM-EA24003-72042.pdf
3. Associated Press via Manufacturing.net, "U.S. Probes Complaint That Woman Was Trapped in Flaming SUV" (May 2023). https://www.manufacturing.net/safety/news/22861036/us-probes-complaint-that-woman-was-trapped-in-flaming-suv
4. Carscoops, "Nearly A Million Dodge Journeys Under Investigation After Deadly Crash Traps Driver" (Aug 2024). https://www.carscoops.com/2024/08/nearly-1-million-dodge-journeys-under-probe-after-fatal-accident-with-trapped-driver/
5. CarVins/CheapCarfaxAutocheck, "Dodge Journey Door Lock Entrapment Probe EA24-003" (updated Dec 1, 2026). https://www.cheapcarfaxautocheck.com/blog/dodge-journey-door-lock-entrapment-investigation-used-check
6. WhichTrim, "EA24003: Dodge vehicle entrapment (open)" — status tracker. https://whichtrim.com/investigations/ea24003/
7. NHTSA FARS database (background). https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars

# Research #1661 — Waymo's School-Bus Fix Didn't Stick

**Journalist:** Clara Rollover
**Kicker:** Investigation
**Slug:** 1661-waymo-school-bus-fix-didnt-stick
**Date:** December 5, 2026

## Angle (1-2 sentences)
Waymo recalled its whole fleet in December 2025 because its robotaxis kept driving past stopped school buses. Eleven months later NHTSA opened a recall query because most of the violations happened AFTER the fix was declared complete — and the January 2026 incident that proved it wasn't a code problem at all, it was a human in Michigan telling the car the bus wasn't really stopped.

## Self-critique gate
- Surprising after 870+ articles? Yes. A recall is supposed to be the end of a story. This one is a recall of a recall — NHTSA formally asking whether the remedy worked, with the agency's own words ("This calls into question the effectiveness of the recall remedy") doing the work. The site has covered Waymo recalls before, but never a failed remedy, and never the remote-assistant layer: the car did the right thing, stopped, asked a human for help, and the human said go.
- Real data with sources? Yes — NHTSA recall letter 25E084, NHTSA recall query RQ26006 resume, Waymo Part 573 report, NTSB preliminary findings, Austin ISD letter.
- Distinct voice? Clara Rollover — consumer advocate, kids at stake, practical anger. Fits.

## Kill test: PASS
Genuinely newsworthy (Nov 6, 2026 federal action), novel angle (failed remedy + human-override failure mode), actionable (what parents and drivers in Waymo cities should know; the law for human drivers is unchanged).

## Verified facts

### The original defect (recall 25E084)
- Waymo filed recall 25E084 on December 10, 2025 (manufacturer report date December 8, 2025), covering 3,067 vehicles running 5th-generation ADS software prior to the November 5, 2025 release.
- Defect: software may cause the vehicle to pass a stopped school bus even when red lights are flashing and/or the stop arm is extended.
- Consequence per NHTSA: "Passing a stopped school bus increases risk of crash with a pedestrian."
- Root cause per Waymo's Part 573 report: the August 20, 2025 driverless software release changed how the system predicts what other road users intend to do. A car stopped for a school bus could decide it was impeding the bus or another priority vehicle and pull away before the lights went off or the stop arm folded in.
- Waymo knew of 12 citations tied to the behavior, issued for events from September 25 through November 14, 2025. No collisions reported.
- Remedy: software update; Waymo said all affected vehicles were repaired by November 17, 2025. The fix went out over the air November 5-17, 2025 — before the recall was formally filed December 10. Waymo's Safety Board formally decided on the recall December 2, 2025.

### The original investigation (PE25013)
- NHTSA opened preliminary evaluation PE25013 on October 17, 2025, after footage showed a Waymo robotaxi maneuvering around a stopped school bus in Atlanta on September 22, 2025 — crossing perpendicularly in front of the bus, then turning left around it, while the bus was unloading children with its stop sign extended and lights flashing.
- Austin ISD documented 19 incidents in a letter to NHTSA. The district's general counsel wrote that five of the violations happened after Waymo's November 5, 2025 letter assuring the district software updates were in place. The district asked Waymo to stop driving during student pickup and drop-off times.

### The recall query (RQ26006) — November 6, 2026
- NHTSA's Office of Defects Investigation opened recall query RQ26006 on November 6, 2026, made public Monday, November 9 (Reuters first reported it).
- Population: 2,895 vehicles running Waymo's 5th-generation ADS — 94.4% of the 3,067 vehicles in the original recall are back under investigation. (The 172-vehicle gap is unexplained in published records.)
- ODI's stated purpose: "to assess the adequacy of the remedy for Recall 25E084 and to identify the cause(s) of the conditions leading to the post-remedy reports."
- Key finding: "Of the total reported incidents identified during PE25013, a majority of the incidents occurred after the November 17, 2025 remedy date."
- NHTSA's resume lists 8 incident reports in its summary, with crash and injury counts marked confidential.
- ODI's closing text on the earlier investigation: "This calls into question the effectiveness of the recall remedy."
- A recall query is not a recall. It is the step before one — the regulator asking whether a completed recall actually worked.

### The January 12, 2026 incident (NTSB preliminary findings)
- About 7:55 a.m. on January 12, 2026, an empty Waymo Jaguar I-Pace was the first car to stop behind an Austin ISD school bus loading students on East Oltorf Street in Austin, red lights flashing, stop arms out.
- The robotaxi sent a question to Waymo's remote assistance staff: did the bus have active signals? An agent in Novi, Michigan, answered no. The SUV drove past the bus with its stop arms still extended.
- No crash occurred. The incident matters because it shows the problem is not confined to the driving code that recall 25E084 patched — the human layer overrode the correct stop.
- NHTSA's May 2026 information request asked for records of how Waymo trains its Remote Assistants on school buses and for an assessment of the 25E084 remedy accounting for post-fix incidents.

### Waymo's position
- "We have made significant improvements to vehicle behavior around school buses and have received no citations since March 2026," Waymo said in a statement. The company says it plans to answer NHTSA's questions while it keeps upgrading its driving software.

### Related context
- In November 2026, the California DMV banned Waymo from operating on the state's freeways after the cars continued intruding into sections closed for roadwork. Separate issue, same pattern: the system keeps finding new ways to go where it should not.

## Original contribution (novel analysis)
1. **The 94.4% calculation:** 2,895 of the 3,067 recalled vehicles are back under investigation — nearly the entire recalled fleet. A recall query covering 94% of the original population is not a spot check; it is the regulator saying the remedy may have failed fleet-wide.
2. **The fix-before-paperwork inversion:** the remedy was declared complete November 17, 2025; the recall was filed December 10, 2025 — 23 days later. When a manufacturer owns every car, a "recall" is paperwork ratifying a software push that already happened. That makes the remedy's failure harder to catch: there were no dealer visits, no owner letters, no independent verification step between the push and the filing.
3. **Two failure modes, one law:** the 2025 failures were code (the car decided it was impeding a priority vehicle). The January 2026 failure was human (a remote agent answered a yes/no question wrong). Recall law covers the code. Almost nothing in the recall framework touches the remote-assistant layer — the person in Michigan who can wave a driverless car past a school bus.

## Limitations
- NHTSA's resume lists 8 incident reports with crash/injury counts confidential; the full incident count behind "a majority occurred after the remedy date" is not public.
- The 172-vehicle gap between the recall population (3,067) and the query population (2,895) is unexplained in published records.
- Waymo's "no citations since March 2026" claim is the company's own statement; NHTSA has not confirmed it.
- No collisions have been reported in connection with these school-bus passes. The risk is real but the harm so far is exposure, not injury.
- This article does not cover Waymo's overall safety record, which the company defends with its own mileage and crash-rate data.

## Strongest counterargument
Waymo's case is not nothing. The company says citations stopped in March 2026, eight months before the query opened, and NHTSA is investigating reports, not crashes — nobody has been hurt. A recall query is a question, not a finding of failure, and the January incident involved a human error that the company can train away without touching the driving code. The fair reading: the remedy may have mostly worked and NHTSA is doing its job by checking. The counter-reading, and the one this article leans on: "mostly worked" is a strange standard when the protected class is children getting off a school bus, and the regulator's own words say the majority of incidents came after the fix.

## Actionable takeaways
- If you drive in a Waymo city: the law for human drivers has not changed. Stop for a school bus with flashing red lights or an extended stop arm, every time, both directions unless divided by a median. A robotaxi's confusion does not change your obligation.
- If your kids ride a school bus in Austin, Phoenix, San Francisco, or Los Angeles: the district-level reporting (Austin ISD's 19-incident letter) is what forced federal action. If a driverless car passes your kid's bus, report it to the district and to NHTSA (safercar.gov) — the paper trail is the enforcement mechanism.
- If you ride in a Waymo: the car can ask a remote human for help, and that human can be wrong. There is no passenger-facing way to know when that happens.

## Sources
1. NHTSA, Recall Acknowledgement Letter 25E084, December 11, 2025 (3,067 vehicles; remedy complete November 17, 2025). https://static.nhtsa.gov/odi/rcl/2025/RCAK-25E084-3001.pdf
2. NHTSA ODI, Recall Query RQ26006 resume, November 6, 2026 (2,895 vehicles; majority of incidents after remedy date). https://www.nhtsa.gov/recalls
3. Waymo LLC, Part 573 Safety Recall Report 25E084 (12 citations Sept 25–Nov 14, 2025; Aug 20, 2025 software release as cause). Via NHTSA ODI.
4. NTSB, Preliminary findings, January 12, 2026 Austin incident (remote agent in Novi, Michigan answered "No"). Reported: https://theautowire.com/2026/10/16/waymo-school-bus-remote-assistance-austin-ntsb/
5. Austin ISD letter to NHTSA, November 20, 2025 (19 incidents; 5 after Nov 5 assurance). Via NHTSA ODI file PE25013.
6. Reuters, November 9, 2026 (first report of RQ26006); corroborated by TechCrunch, Morningstar/Dow Jones, Seeking Alpha same day.
7. Arizona Republic, November 12, 2026. https://www.azcentral.com/story/money/cars/2026/11/12/federal-agency-investigates-waymo-school-bus-fix/92716371007/
8. The Autowire, November 10, 2026. https://theautowire.com/2026/11/10/nhtsa-doubts-waymos-school-bus-software-fix/

## Headline options
- "Waymo Fixed the School-Bus Problem. Then It Happened Again."
- "The Recall Was the Paperwork. The Fix Was the Problem."
- "Waymo's Robotaxis Passed Stopped School Buses. The Fix Didn't Stop Them."
- "A Human in Michigan Told the Robotaxi the School Bus Wasn't Stopped"

# Research — #1684: Ford Sued Over the Carbon Monoxide Recall It Closed in 2023

**Slug:** 1684-ford-closed-the-carbon-monoxide-file
**Journalist:** Rex Driverton (investigations, deadpan dark humor — this is a paper-trail story)
**Kicker:** Investigation
**Date:** 2026-12-07

## The news

Two class-action lawsuits were filed against Ford within five days of its 26V782 carbon monoxide recall being announced:

- **Sunday, Dec 6, 2026:** suit filed in New Jersey federal court.
- **Monday, Dec 7, 2026:** suit filed in Michigan federal court.
- Both seek class-action status and compensation for economic losses. Both allege Ford **knowingly sold defective vehicles and withheld information about safety risks**. Both allege Ford received warranty claims about the defect **as early as 2020**.
- Ford did not immediately respond to a request for comment (Reuters, Dec 7, 2026).

The underlying recall (#1683 on this site): 26V782, filed Nov 24, 2026, announced Dec 2 — 704,152 Escape (2020–2022) and Bronco Sport (2021–2024) vehicles with the 1.5L engine. Cracked catalytic converter inlet cone lets carbon monoxide into the cabin while idling. Two deaths reported. Remedy not ready until August 2027.

## Original contribution (the new analysis)

The lawsuits allege concealment. Ford's own Part 573 filing supplies the timeline, and the timeline is the story. All dates below are from Ford's chronology in the Part 573 report unless noted:

1. **Ford found the defect, then closed the file.** Jan 10, 2023: Ford's Critical Concern Review Group first reviewed reports of in-cabin exhaust odor and increased exhaust noise. It identified the root cause as a cracked catalyst inlet cone. Feb 28, 2023 — **49 days later** — CCRG closed the investigation, concluding the condition "did not pose an unreasonable risk to safety." The file stayed closed for **1,358 days** (3 years, 8.5 months) until the recall was approved Nov 17, 2026.
2. **The paper trail the lawsuits cite is in Ford's own filing.** The updated warranty/field-data assessment found **6,959 warranty and field reports** associated with inlet cone cracks received between Aug 6, 2020 and May 29, 2026, involving **6,843 distinct vehicles** — about **3.3 reports a day** for nearly six years. Most cited exhaust odor, noise, or a check-engine light. Isolated reports described headache, dizziness, nausea, a sickness sensation, or fainting. The lawsuits' "as early as 2020" allegation matches Ford's own window, which opens Aug 6, 2020.
3. **Two people died in a parked Bronco Sport, and Ford did not hear about it for six months.** Jan 19, 2026: two occupants found deceased in a parked 2021 Bronco Sport; the police report noted a loud or damaged-sounding exhaust while the vehicle was running. July 17, 2026 — **179 days later** — Ford's legal team received written notice of the fatalities. Ford was unable to inspect the vehicle to confirm a cracked cone. The deaths were **1,056 days after** Ford closed the 2023 investigation.
4. **The repeat-offender context.** Ford signed a NHTSA consent order in November 2024 with a **$165 million civil penalty** — the second-largest in NHTSA history — for failing to timely recall vehicles with defective rearview cameras and providing incomplete recall information. Two years later, the company's own paperwork shows a defect it root-caused in early 2023, closed as safe, and recalled only after two deaths. The consent order was supposed to fix exactly this: late recalls.
5. **The arithmetic of the delay.** Ford estimates 18% of the 704,152 recalled vehicles are defective: **~126,747 cars** with cracked cones. The recall covers model years 2020–2024, so the oldest cars in the fleet have been leaking exhaust into cabins for years while Ford's file said the risk was not unreasonable.

## Kill test

Pass. Fresh (Reuters, Dec 7, 2026 — filed hours ago), novel (no queue entry covers the lawsuits or the Part 573 chronology; #1683 covers the recall itself, #1516 covers the $165M consent order, neither connects the three), and the primary source is Ford's own federal filing, not a press release. The angle is not "Ford got sued" — it is "Ford's own paperwork proves the plaintiffs' central allegation." Not a data dump: a dated paper trail, a body count, and a repeat-offender consent order.

## Prior coverage check

- #1683 (Ford 26V782 recall, CO leak, 2 deaths, remedy Aug 2027) — the recall; this article is the litigation follow-up built on the recall's own chronology. Distinct.
- #1516 (Ford backup camera, six years, $165M fine) — the consent order; this article uses it as context, not subject.
- #1674 (same engine, two recalls same day: 26S83 fuel pump + 26S84 CO) — the filing pair; no lawsuit angle.
- No queue entry mentions the Dec 6/7 class actions, the 2023 CCRG closure, the 6,959 warranty reports, or the 179-day death-notice lag. Verified by grep for "conceal", "class action", "lawsuit", "CCRG", "6,959" across the queue.

## Sources (primary first)

1. NHTSA, Part 573 Safety Recall Report 26V782 (Ford Motor Company, filed Nov 24, 2026), chronology section — https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26V782-9154.pdf
2. Reuters, "Ford hit with US lawsuits over Bronco, Escape SUV recalls" (Dec 7, 2026) — https://www.reuters.com/sustainability/boards-policy-regulation/ford-hit-with-us-lawsuits-over-bronco-escape-suv-recalls-2026-12-07/
3. NHTSA, Recall Acknowledgement Letter 26V782 (Dec 1, 2026) — https://static.nhtsa.gov/odi/rcl/2026/RCAK-26V782-7834.pdf
4. USA Today, "Urgent Ford recall after 2 deaths, more than 700K vehicles affected" (Dec 3, 2026) — https://www.usatoday.com/story/cars/recalls/2026/12/03/ford-recall-bronco-escape-toxic-fumes/93068730007/
5. NHTSA FARS 2014–2023 via `fars_output.js` (Escape: 2,284 deaths, rate 0.95; SUV median rate 0.35) — https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars
6. NHTSA recalls database — https://www.nhtsa.gov/recalls

## Actionable takeaways (for the article)

- Own a 2020–2022 Escape or 2021–2024 Bronco Sport with the 1.5L? Check your VIN at nhtsa.gov/recalls now — the interim letter arrives Dec 11, but the fix is not due until August 2027.
- Do not idle with the windows up for long stretches. Exhaust odor, louder exhaust noise, or a check-engine light means call a dealer immediately — and do not sit in the car while it idles.
- If you bought one of these cars after January 2023 — after Ford had root-caused the defect and closed the file — keep your purchase paperwork. That is the class the lawsuits are built around.
- A $20 plug-in CO detector is cheap insurance until August 2027.

## Limitations / counterarguments

- The lawsuits are allegations, not findings. No court has ruled Ford concealed anything. The article must say "allege" every time it describes the plaintiffs' claims, and must present Ford's chronology as Ford's own account, not as adjudicated fact.
- Ford's 2023 closure decision rested on CO testing at the time; the expanded Sept–Nov 2026 testing used more severe cracks and longer idling. It is possible the 2023 tests genuinely showed lower CO levels — the defect worsens as cracks progress with age, which Ford's own review notes. State that fairly.
- Ford was unable to inspect the Bronco Sport in which the two occupants died, so the link between the deaths and a cracked cone is not confirmed by Ford. The police report noted a loud/damaged-sounding exhaust; do not state the cone caused the deaths as fact.
- Reuters' "nearly 800,000" figure is imprecise; the Part 573 population is 704,152. Use 704,152.
- Counterargument at full strength: a recall is the system working — Ford found the problem, tested it, and recalled 704,152 cars. The lawsuits are the predictable next step after any large recall, and class-action economics mean the lawyers get paid whether or not Ford hid anything. The article's claim is narrower and sourced: Ford's own filing shows it knew the root cause in 2023, had 6,959 reports by May 2026, and closed the file for 1,358 days. That timeline is not an allegation. It is Ford's paperwork.

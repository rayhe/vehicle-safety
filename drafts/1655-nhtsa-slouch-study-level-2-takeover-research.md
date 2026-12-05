# Research — #1655: NHTSA Is Studying the Slouch. Its Own Notice Can't Add Up.

**Slug:** `1655-nhtsa-slouch-study-level-2-takeover`
**Journalist:** Dale Impactor III (toxicology desk chief — beat is driver behavior and impairment-adjacent data; the posture study is a driver-behavior dataset, and Dale has not appeared in the last 12 articles)
**Kicker:** Investigation
**Date:** December 5, 2026

## Angle (1–2 sentences)
NHTSA published a Federal Register notice on November 25, 2026 announcing a study of how drivers sit when Level 2 systems steer — slouched, reclined, legs crossed, leaning on the cabin — and how fast they can grab the wheel back. The study is real and needed. The notice announcing it cannot add up its own numbers: its burden estimate is 1,606 hours in one section and 1,608 in another, its baseline drive is listed at 33 hours and then at six, and its travel-cost math uses the wrong IRS mileage rate.

## Self-critique gate
- Surprising after 1,654 articles? Yes. The site has covered every BlueCruise and FSD crash, probe, and recall, but never the posture question itself: what the driver's body is doing in the seconds before a takeover request. The original contribution is an arithmetic audit of the notice itself (1,606 vs 1,608; 33 vs 6 hours; $210 vs $201 travel), which no other coverage ran, plus a ratio the notice never states: 30 simulator drivers are supposed to speak for the roughly 3.2 million Teslas under the FSD engineering analysis alone.
- Real data with sources? Yes: the Federal Register notice text itself (primary), the IIHS July 2024 partial-automation study (primary), the IIHS March 2024 safeguard ratings (primary), and NHTSA's investigations file via EVXL's December 2, 2026 summary (secondary, cross-checked against the notice's own citations).

## Kill test — PASS
- **Duplicate screen (queue title/slug grep + drafts grep, Dec 5, 2026):** zero hits for "posture", "slouch", "nhtsa-2026-0299", "91 fr 76303", "body position". Nearest neighbors are crash/probe coverage, not the study:
  - #893 (BlueCruise NTSB toxicology report) — a crash, not the study.
  - #968 (FSD drowsiness detection), #1225 (FSD asleep CHP crash), #1524 (FSD blind in glare), #1561 (three more fatal FSD crashes) — FSD crash coverage.
  - #905 (Tesla hidden Autopilot crashes) — Autopilot crash coverage.
  - #1056/#1371/#1485 (seatback recliner recalls) — hardware recliners, unrelated.
- Killed this run, all already covered or too thin:
  - Ford CO recall 26V782 (704,152 Escape/Bronco Sport, 2 deaths) — #1631.
  - Porsche airbag 26V762 (14,345, fires without a crash) — #1633.
  - Jeep Compass 26V772 (81,541, outruns its own tires) — #1627.
  - Ford 1.0L Fox wet-belt engine seizure EA26004 — #974.
  - IIHS work-truck crash-avoidance ratings — covered at #1093/#1144/#1175/#1198/#1227/#1327/#1341/#1417/#1452/#1629 and more.
  - Ram ProMaster cooling-fan expansion 26V773 (88 vans) — too small alone, no pattern partner.
  - BMW turbo oil line 26V775 (3 vehicles) — too small.
  - GM eBoost brake probe expansion — #979/#1050.

## Facts (all verified Dec 5, 2026)

### The notice — Federal Register 91 FR 76303, Doc. 2026-23966
- **Title:** "Driver Body Position and Readiness to Respond When Using L2 Systems." Published November 25, 2026. Comments close January 25, 2027. Docket No. NHTSA-2026-0299. Contact: Jeremiah Singer, Human Factors/Engineering Integration, (202) 366-7679. Signed by Cem Hatipoglu, Associate Administrator for Vehicle Safety Research.
- **What it is:** a Paperwork Reduction Act notice. NHTSA must get OMB approval before collecting the data, so it is asking the public whether the study is necessary and whether its burden estimate is accurate.
- **Design:** 12 voluntary information collections, up to 2,780 licensed drivers over 18. Contractor: Virginia Tech Transportation Institute (VTTI); subcontractors University of Minnesota (simulator) and Keisler Social & Behavioral Research (survey). Both the survey and the simulator protocols are IRB-approved (Virginia Tech and University of Minnesota respectively).

### The survey — 2,750 drivers, 30 minutes
- Two samples: 1,650 adults matched to the U.S. population by age, sex, race and ethnicity, education and region; 1,100 adults who drive a vehicle with at least one L2 feature. NHTSA expects to screen about 3,929 people to reach 2,750 finishers.
- Questions cover socioeconomic metrics, perceptions and attitudes toward L2 features, and typical driving postures assumed.

### The simulator — 30 drivers, Minneapolis
- Four 12-minute drives each, varying posture and takeover scenario. Participants are told to adopt a specific posture and monitor the drive. The simulated L2 features support what the notice calls "hands-off, feet-off driving," then hit a system limit and ask the driver to take over, with urgency rated low to medium-low. A mental task (possibly counting backward by threes from a number like 800) pulls attention away from the road.
- After each drive, participants rate stress, mental effort, trust in the automation, and simulator sickness.

### The postures NHTSA names
- The notice says the "standard driving position" may not represent "slouched, reclining, leaning on some portion of the cabin, or sitting with crossed lower legs." It adds that L2 features can "induce an unwarranted sense of security, and encourage driver disengagement."
- Four goals: catalog the postures drivers take under partial automation, learn what they believe about them, find out why some choose them, and turn that into design guidance for countermeasures that keep drivers in a position to resume driving.
- Output: a technical report with summary statistics, published through the National Transportation Library. No individual responses reported. The notice states no report due date and no participant pay.

### The notice's own arithmetic (verified against the full text, 91 FR 76303–76307)
- **Burden hours:** the summary states the complete data collection is "estimated at 1,606 burden hours." A later section states "1,608 hours total, or 536" per year. The two figures disagree by 2 hours.
- **Baseline drive:** listed at 33 hours in one place and at six hours in the next sentence. The line items total 1,608 only with the six-hour figure; with 33 hours they total 1,635.
- **Travel cost:** $210 (30 drivers at $7 each) uses a $0.70-a-mile IRS rate that the footnote calls a 2024 rate. The IRS lists 67 cents for 2024 and 70 cents for 2025, which puts the total at $201, not $210.

### The probes this study sits next to (NHTSA investigations file, as of Dec 2, 2026)
- **Autopilot recall query RQ24-009:** opened the day engineering analysis EA22002 closed (April 25, 2024). EA22002 identified at least 13 fatal crashes in which foreseeable driver misuse played an apparent role. Tesla recall 23V-838 (Dec 12, 2023) covered 2,031,220 vehicles. The query asks whether the over-the-air fix works.
- **FSD engineering analysis EA26002:** opened March 18, 2026, from the October 2024 probe of reduced-visibility crashes. Covers 3,203,754 vehicles and nine crashes, one fatal. A second FSD case, PE25-012 (opened Oct 7, 2025), covers red-light and opposing-lane violations in 2,882,566 vehicles.
- **BlueCruise engineering analysis EA25-001:** covers four frontal collisions involving Mustang Mach-E vehicles, two of them fatal. In a June 18, 2025 information request, NHTSA asked Ford which hand positions drivers may use in hands-free mode, how hand placement and other activities affect their ability to intervene, and what Ford's data show on reaction times.
- **Super Cruise:** no open NHTSA investigation listed.
- **Standing General Order:** an L2 crash is reportable if the system was in use within 30 seconds and a fatality, hospital transport, air bag deployment, or struck vulnerable road user followed. NHTSA opened an audit of the timeliness of Tesla's reports (AQ25-002) in August 2025. Senators Edward Markey and Richard Blumenthal asked in June whether Tesla counts crashes only within five seconds of impact.

### What IIHS already found
- **July 11, 2024 study (Cicchino, Traffic Injury Prevention):** examined 2017–2019 Nissan Rogues with ProPILOT Assist and 2013–2017 BMWs with Driving Assistant Plus. BMW's system was not associated with significantly lower crash rates than lane-departure prevention alone. Nissan rear-end crash rates were 26% lower on limited-access roads and 43% lower on roads with speed limits at or below 35 mph versus AEB alone. Conclusion: "There is no convincing evidence that partial driving automation is a safety system that is preventing crashes in the real world." IIHS President David Harkey: partial automation is "a convenience feature" like power windows or heated seats.
- **March 12, 2024 safeguard ratings:** 14 partial driving automation systems tested. One acceptable (Lexus Teammate on the LS), two marginal (GMC Sierra Super Cruise, Nissan Ariya), eleven poor — including BlueCruise on the Mustang Mach-E, Tesla Autopilot and FSD (Beta) on the Model 3. IIHS noted many systems do not adequately monitor whether the driver is looking at the road.

## Original contribution
1. **Arithmetic audit of the notice itself.** Nobody else ran the notice's numbers: 1,606 vs 1,608 burden hours, a baseline drive listed at both 33 and 6 hours, and a $210 travel estimate built on the wrong year's IRS rate ($201 at the correct 67-cent 2024 rate). A regulator asking the public to verify its burden estimate published a burden estimate that fails its own check.
2. **The 30-to-3.2-million ratio.** The simulator arm has 30 participants from the Minneapolis area. The FSD engineering analysis alone covers 3,203,754 vehicles. That is one simulator driver per roughly 107,000 vehicles under probe — and the simulator assigns postures rather than observing them, while the survey asks drivers to report their own slouching.
3. **The camera-data gap.** Driver-monitoring cameras already sit in these cars. The notice does not say whether NHTSA will ask automakers for that data. Until it does, the study rests on what drivers admit and what 30 people do on instruction.

## Limitations
- The study has not happened yet. This article reports a notice and a plan, not results. No takeover times, no posture frequencies, no findings exist.
- The arithmetic discrepancies are in the notice's burden-estimate section, not in the study design. They do not show the study itself is flawed, only that the paperwork justifying it is sloppy.
- The 30-to-3.2-million ratio is this article's framing, not NHTSA's claim; the simulator is designed to measure takeover time by posture, not to represent the FSD fleet.
- EVXL's December 2 summary is the secondary source for the investigations-file snapshot and the burden discrepancies; the Federal Register full text was read directly to verify the posture list, the "unwarranted sense of security" quote, the survey/simulator design, and the 1,606-hour figure, and the 1,608 figure was located in the full text by search.

## Strongest counterargument
A study notice is paperwork, and paperwork typos are not a safety scandal. The 1,606/1,608 gap is two hours out of sixteen hundred, a rounding-level error in a 60-day comment notice that exists precisely so the public can catch mistakes like this. The simulator's 30 drivers are not meant to represent 3.2 million Teslas; they are meant to measure a mechanism, whether a reclined driver takes longer to grab the wheel than an upright one, and 30 people doing four drives each is a standard human-factors sample. The survey's 2,750 drivers are the representative arm. Judging a study by its Federal Register arithmetic is like judging a crash test by the press release's font. Fair. But the study's entire premise is that small human-factors details — where a foot rests, how far back a seat leans — decide whether a driver can retake control in time. A regulator that cannot keep its own numbers straight in the document announcing that study has given the public a reason to read the eventual report twice.

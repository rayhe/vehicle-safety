# Research — #1625: GM Express/Savana steering recall redo (26V718)

**Slug:** 1625-gm-express-savana-steering-recall-redo-26v718
**Journalist:** Rex Driverton (investigations / fatality-rate deep dives beat)
**Kicker:** Investigation
**Date:** December 1, 2026

## News peg
NHTSA recall 26V718, filed October 29, 2026 (acknowledgment letter November 3): GM recalls 12,715 Chevrolet Express and GMC Savana vans for the same loose steering-gear nut it already recalled in June — because the June recall's inspection list was wrong. Autoblog, November 5, 2026: "GM Expands Van Recall After Suspect Steering Parts Were Missd [sic]." Fresh (filed ~4 weeks ago, owner letters mail December 14); no queue entry covers 26V718, 26V399, or the Express/Savana steering nut (dedupe: "26V718"/"26V399"/"savana"+"steering"/"recall-of-a-recall" = 0 hits on the campaigns; prior recall-of-a-recall pieces cover Honda 26V663 and Nova Bus, not GM).

## Kill test — PASS
- Novel: the recall failed its own inspection. GM's June list of suspect steering-gear serial numbers covered 51 serials and missed 108 — the missed list was more than twice the size of the covered list (108/51 = 2.1x).
- Novel: the arithmetic of the redo. 12,715 vans is 47.9% of the 26,541 vans in the original June recall — nearly half the population is back in the shop because the first pass could not tell a good gear from a bad one.
- Novel: the failure was caught the way recalls are supposed to be caught — by a dealer, in September, finding a loose nut in a 2025 Express that had supposedly already passed inspection — plus two more warranty claims that might be linked.
- Killed this run: Honda 26V721 power-steering loss (635,808) — covered by #1502; Acura ZDX 26V735 — #1521; Lincoln Navigator 26V691 seat — #1423; Ram ProMaster 26V621 — #1148; Mack 26V747 driveline snap ring (978 trucks, thin, no consumer angle); IIHS small-SUV back-seat round (RAV4/CR-V/Kicks/Q3) — #1592 and #1408.

## Verified facts (primary sources first)

### The two recalls (NHTSA acknowledgment letters + Part 573 reports)
- **26V399, June 23, 2026** (GM number N262563570): 26,541 vans — 2025–2026 Chevrolet Express and GMC Savana. Steering gear assembly nut may not have been properly tightened. Remedy: inspect, replace steering gear if necessary, free. Owner letters mailed August 10, 2026 (per the June letter; one aggregator says July 20 — using the NHTSA letter date).
- **26V718, October 29, 2026** (GM number N262579350): 12,715 vans — same models, same defect, same remedy. Population is vans from 26V399 with no recorded non-suspect steering-gear serial number or no completed steering-gear replacement. Owner letters expected to be mailed December 14, 2026. VINs searchable on NHTSA.gov since October 29, 2026.
- 26V718 breakdown (NHTSA acknowledgment letter): 2025 Chevrolet Express 5,434; 2026 Chevrolet Express 3,259; 2025 GMC Savana 3,568; 2026 GMC Savana 454. Express = 8,693 (68.4%), Savana = 4,022 (31.6%). Production January 21, 2025 – June 1, 2026.
- Part 573 (26V718): "GM previously conducted a recall for this condition (NHTSA Recall 26V399), and is filing this recall because approximately 108 suspect steering gears were inadvertently excluded from the original recall scope."
- Estimated percentage with the defect: 1% of 12,715 — roughly 127 vans actually carry a loose nut.
- Safety risk (Part 573, GM's own words): "A loose nut that separates from the steering gear assembly while driving can cause a loss of steering control, increasing the risk of a crash." GM reports no known crashes or injuries linked to the condition. No do-not-drive or park-outside instruction.

### How the first recall went wrong (Autoblog, Nov 5, 2026; Motoring Chronicle)
- The June inspection covered only 51 suspect steering-gear serial numbers. Another 108 suspect serials were left out because GM thought they had been handled at the supplier.
- September 2026: a dealer found a loose nut in a 2025 Chevrolet Express that had supposedly already passed inspection. GM dug in and found two more warranty claims that might be linked to vans already marked as fixed.
- The supplier is Nexteer Automotive Group of Saginaw, Michigan. A faulty sensor on Nexteer's line let some assemblies through with the nut not fully tightened. Nexteer contained the condition on May 29, 2026; GM says vans produced after June 1, 2026 carry properly torqued gears. Three part numbers listed: 86285183, 85819773, 85056974.
- Symptom named in the filing: drivers may notice degraded steering precision or the steering wheel off-center when driving straight. No other symptom named.
- All covered vans are under warranty, so GM offers no reimbursement program. Repair is free either way.

### Stakes: what these vans are
- The Express/Savana platform is GM's full-size van line, in production since the 1996 model year (current generation 2003) — one of the oldest vehicles on sale in America. They sell almost entirely to fleets: delivery vans, shuttle buses, cutaway ambulances, school transport, work trucks. A steering failure in a loaded 15-passenger shuttle or an ambulance is not a solo-driver problem.
- Steering loss is a total-control failure, not a degraded-performance failure: unlike a bad brake pad or a dim headlight, a separated steering-gear nut can leave the driver with a wheel that turns and a van that does not.

## Original contribution
1. The missed-list ratio: 108 suspect serials missed vs. 51 covered — the hole in the June recall was 2.1x the size of the list itself. GM inspected for the wrong 51 numbers and missed the other 108.
2. The redo share: 12,715 / 26,541 = 47.9% — nearly half of every van recalled in June has to come back because the first inspection could not prove the gear was good. The "fix" covered less than the defect.
3. The detection story inverts the usual recall narrative: the system worked at the dealer level (a tech found a loose nut in a cleared van) and failed at the paperwork level (the serial-number list). The recall was not undone by a crash — it was undone by a serial-number spreadsheet.

## Strongest counterargument (to state at full strength in the article)
Nobody has crashed. Nobody has been hurt. Only about 1% of the 12,715 vans — roughly 127 — actually carry the defect, and every one of them gets a free inspection and a free replacement gear. GM found the gap itself, through a dealer and warranty claims, and filed the second recall voluntarily before any injury. This is the recall system working as designed: a defect found, a population identified, a fix offered, no blood on the road. Calling it a failure of the first recall is fair only if you also credit the second one for catching it.

## Limitations
- The "108 missed vs. 51 covered" serial counts come from Autoblog's November 5 write-up and the Motoring Chronicle piece, which agree; the Part 573 report states "approximately 108 suspect steering gears were inadvertently excluded" but does not itself give the 51 figure in the excerpts retrieved. Treat 51 as secondary-sourced.
- The amended Part 573 (submitted November 6, 2026) lists a total of 12,728 with slightly different per-vehicle counts (5,444 / 3,261 / 3,568 / 455) vs. the October 29 acknowledgment letter's 12,715 (5,434 / 3,259 / 3,568 / 454). Using the acknowledgment letter's 12,715 as the headline number; the 13-unit gap is noted, not resolved.
- "Nuts only hand-tightened" (Margarian Law, citing Fox) is third-hand; the Part 573 says only "not properly tightened." Using the Part 573 wording in the article.
- No FARS nameplate-level data links Express/Savana steering failures to real-world crashes; the article proves a recall-process failure, not a body count. GM reports zero crashes/injuries — that is GM's statement, and the article says so.
- Owner-letter mailing date for 26V399: NHTSA letter says August 10, 2026; Car Record Book says July 20, 2026. Using the NHTSA letter.

## Actionable takeaways (for the article)
- Own a 2025–2026 Express or Savana? Check your VIN at nhtsa.gov/recalls even if a dealer already cleared the van under the June recall — a cleared van can show up as open again under 26V718.
- Fleet managers: 12,715 vans is a small recall, but these are work vans — check the whole fleet's VINs in one pass at nhtsa.gov/recalls rather than waiting for the December 14 letters.
- Symptom to watch: steering that feels vague, or a wheel that sits off-center while driving straight — the filing's only named warning signs.
- If the dealer inspects and finds a suspect serial, the gear swap is free, and the van stays drivable meanwhile — NHTSA issued no do-not-drive order.

## Sources
1. NHTSA, Acknowledgment letter, recall 26V718 (November 3, 2026). https://static.nhtsa.gov/odi/rcl/2026/RCAK-26V718-9753.pdf
2. NHTSA, Part 573 Safety Recall Report 26V718 (October 29, 2026). https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26V718-4302.pdf
3. NHTSA, Acknowledgment letter, recall 26V399 (June 26, 2026). https://static.nhtsa.gov/odi/rcl/2026/RCAK-26V399-0494.pdf
4. Autoblog, "GM Expands Van Recall After Suspect Steering Parts Were Missd," November 5, 2026. https://www.autoblog.com/news/gm-expands-van-recall-after-suspect-steering-parts-were-missd
5. Motoring Chronicle, "12,715 Chevy Express and GMC Savana Vans Need a Second Steering Check," ~November 26, 2026. https://motoringchronicle.com/12-715-chevy-express-and-gmc-savana-vans-need-a-second-steering-check/
6. Fleet Maintenance, "NHTSA commercial vehicle recalls target GM vans, Cummins generators, and Mack trucks," ~November 10, 2026. https://www.fleetmaintenance.com/equipment/news/55417559/nhtsa-commercial-vehicle-recalls-target-gm-vans-cummins-generators-and-mack-trucks
7. NHTSA recalls database (VIN lookup). https://www.nhtsa.gov/recalls
8. NHTSA FARS. https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars

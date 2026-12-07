# Research — #1679: Waymo Recalled Its Entire Fleet. The June Fix Lasted Three Months.

**Slug:** `1679-waymo-construction-zone-fix-didnt-stick`
**Journalist:** Rex Driverton (Senior Crash Correspondent — fatality-rate investigations, vehicle-specific deep dives; deadpan dark humor; a recall that recalls a recall is his beat)
**Kicker:** Investigation
**Date:** December 7, 2026

## Angle (1–2 sentences)
Nine days after California kicked Waymo off its freeways, Waymo recalled its entire fleet — all 4,488 robotaxis, fifth- and sixth-generation hardware — in two filings. One admits the cars still drive into closed freeway lanes at speed, the same defect recalled in June; the other admits a car that stopped for a police officer's hand signal drove into an intersection once the officer was hidden by passing traffic, and collided with another vehicle.

## Self-critique gate
- Surprising after 1,678 articles? Yes — but only because of the recalls. #1579 (Nov 25, Vin Wreckage) already covered the DMV "imminent hazard" order, the Nov 5/6 incidents, the nationwide freeway pause, the fix-lifespan math (~4 months), the 177-day arc, the escalation ladder, and the five-market spillover. This article must NOT re-report that. Its new material is strictly post-Nov-25 or missed by #1579: the two November recalls 26E086/26E087 (filed Nov 19, logged Nov 20, acknowledged Nov 23), the whole-fleet scope (4,488, both generations), the 11-incident Oct 1–Nov 9 count, and the May 8 hand-gesture collision. The original contribution is the recall-of-a-recall arithmetic: same defect description filed twice in five months, population up 15.9%, hardware generation expanded.
- Real data with sources? Yes: NHTSA acknowledgment letters Nov 23, 2026 for 26E086/26E087 (primary); NHTSA 26E035 acknowledgment (primary); CA DMV statement (primary, via #1579's sources, cited as prior coverage).
- Distinct voice? Rex: deadpan, noir-detective, loves paradoxes. A recall that recalls a recall is his case file.

## Kill test — PASS (with a hard boundary)
- **Duplicate screen (queue slug grep + drafts/stories grep, Dec 7, 2026):** zero hits for "construction" in any queue slug. BUT #1579 (waymo-california-freeway-ban-imminent-hazard, Vin Wreckage, researched Nov 25, queued for 2028-11-08) already covers the DMV order, the Nov 5/6 incidents, the nationwide pause, the fix-lifespan math, the 177-day arc, the escalation ladder, and the spillover. **Hard boundary for this article:** the DMV order gets two sentences of context, cited to #1579 as prior coverage. The lede, the pull stat, and the original math are the two November recalls. If the draft drifts back into re-reporting the ban, it fails its own kill test.
- New material vs #1579 (all post-dating or missed by its Nov 25 research): recalls 26E086 + 26E087 (filed Nov 19, logged Nov 20, acknowledged Nov 23); whole-fleet scope 4,488; 6th-gen inclusion; 11 incidents Oct 1–Nov 9; May 8 hand-gesture collision; RQ26006 as the trigger for the filings (Nov 6).
- Nearest neighbors: #1661 (waymo-school-bus-fix-didnt-stick) — same "fix didn't stick" theme, different defect; cite the pattern, do not re-litigate the school bus. #1619 (waymo-two-recalls-one-fix-done-one-missing) — different recall pair. #995/#1100 — safety-record pieces, not recalls.
- Killed this run, all already covered or too thin:
  - Ford CO recall 26V782 (704,152, 2 deaths) — #1669 (+ #1631/#1662/#1674 per #1678 notes).
  - Porsche airbag 26V762 — #1665. Rivian 26V790 — #1670. Explorer headlight 26V774 — #1672. Honda Takata desiccant 810k — #1550/#1583. Honda power-steering 635,808 — #1502 census-adjacent. Toyota Land Cruiser fuel leak — #1230/#1248/#1340. Toyota Sienna seatback — #1332. GM eBoost probe — #790/#835/#979/#1050. Stellantis Wrangler/Gladiator fire recall (~1M, power-steering wiring) — check before any future use; #1055 covered the probe closure. NHTSA 2025 estimates (36,640, -6.7%) — #1663. Q1 2026 estimate (7,770, rate 0.99) — #814/#856. H1 2026 stall — #1402/#1494/#1598. IIHS updated moderate overlap Oct 31 (Q3/Trailblazer Poor) — #1592/#1484/#1567/#1584 rear-seat-test family. Silverado zero good ratings — #1676.

## Facts (all verified Dec 7, 2026)

### Round one: the June recall (primary: NHTSA recall acknowledgment 26E035, Jun 17, 2026; NHTSA Part 573)
- **May 18, 2026:** seven Waymo vehicles entered active freeway construction lanes in the San Francisco Bay Area by driving between cones. April 2026: six events in Phoenix, vehicles drove past ramp closure signs into pre-planned freeway construction zones. **13 events total.**
- **June 12, 2026:** Waymo files voluntary recall **26E035**, **3,871 vehicles**, 5th Generation ADS only. Defect: "the software may allow the vehicle to enter a closed freeway construction zone and continue driving at speed." Cause per filing: software may fail to recognize the zone or "inappropriately prioritize avoiding other freeway hazards."
- **June 16, 2026:** software fix deployment begins; **all vehicles fixed by June 29**. Freeway rides paused May 21 in SF, LA, Phoenix, Miami; **resumed July 29** (Phoenix first).
- Waymo: no injuries or collisions in the 13 events.

### The fix fails: autumn 2026 (primary: NHTSA filings for 26E086/26E087 via Carscoops/Gizmodo/CarC; Robotaxi Database regulatory timeline)
- **Oct 1–Nov 6, 2026:** eight closed-freeway-lane incidents. **Nov 9:** three more Waymo cars entered freeway lanes closed for construction, marked with cones. **11 incidents total** in the new window.
- **Nov 5, 2026:** three Waymo vehicles entered an active construction closure on **U.S. Route 101 near Burlingame**.
- **Nov 6, 2026:** a Waymo vehicle tried to bypass California Highway Patrol vehicles conducting a traffic break on **Interstate 280** in San Francisco (drove onto the shoulder briefly before police blocked the lane, per Carscoops). Same day, NHTSA opens recall query **RQ26006** into 2,895 Waymo vehicles.
- Fix-failure interval: software fix completed June 29, freeway service resumed July 29, first new closed-lane incident Oct 1 — the fix held about **three months of freeway operation** (94 days from June 29 to Oct 1).

### California acts (primary: CA DMV statement, via TechCrunch Nov 17, CNN, Fox Business, The Robot Report)
- **Nov 11, 2026:** California DMV restricts Waymo from operating or testing driverless vehicles on **all California freeways**; made public **Nov 17**. Verbatim: "The Department determined that Waymo's driverless freeway operations pose an **imminent hazard to public safety** due to recurring incursions by its vehicles into active construction zones where construction workers, vehicles and equipment are present, **despite a prior restriction and corrective actions implemented following similar incidents that occurred on May 18, 2026**."
- Restriction stays until Waymo demonstrates "effective corrective actions." First big test of CA's AV rules adopted April 28, 2026.
- **Hours after the order went public, Waymo voluntarily suspended freeway rides nationwide** — all five freeway markets (SF Bay Area, Los Angeles County, Phoenix, Miami, Austin). Surface-street service continues (500,000+ trips/week).

### Round two: the whole fleet is recalled (primary: NHTSA acknowledgment letters Nov 23, 2026; NHTSA campaign records)
- **Nov 19, 2026:** Waymo files two recalls; NHTSA logs them Nov 20; acknowledges **Nov 23**.
- **26E086 — 4,488 units, 5th AND 6th Generation ADS.** "The software may allow the vehicle to enter a closed freeway lane and continue driving at speed." 11 incidents Oct 1–Nov 9, none causing a collision or injury. **Final remedy still under development; interim remedy is keeping the cars off freeways.**
- **26E087 — 4,488 units, 5th and 6th Gen ADS running software before the Sept 17, 2026 release.** "The vehicle may fail to remain stopped after initially stopping for traffic control hand gestures from law enforcement." Rooted in a **May 8, 2026 collision**: vehicle stopped for an officer directing traffic, passing cross-traffic temporarily hid the officer, vehicle proceeded into the intersection and collided with another vehicle. OTA fix deployed mid-September; **all vehicles repaired by Nov 6, 2026**.
- These are Waymo's **4th and 5th recalls of 2026**. Both filings cover the **entire U.S. fleet** — there is no Waymo robotaxi left unrecalled.

### Original calculations (this article's contribution)
- **Population growth:** 3,871 (June, 5th-gen only) to 4,488 (November, 5th + 6th gen) = **+617 vehicles, +15.9%**, and the defect expanded to the newer generation. The June fix did not merely fail; the failure mode outgrew the hardware generation it was filed against.
- **Fix-failure interval:** June 29 (fix complete) to Oct 1 (first new incident) = **94 days**; July 29 (service resumed) to Oct 1 = **64 days of resumed freeway operation** before the first repeat.
- **Same words, second filing:** June 26E035 — "enter a closed freeway construction zone and continue driving at speed." November 26E086 — "enter a closed freeway lane and continue driving at speed." NHTSA received the same recall twice in five months, the second time bigger.
- **Regulator escalation ladder:** June — voluntary recall, company-managed. November — state "imminent hazard" finding + federal recall query (RQ26006) + whole-fleet recall. The same behavior, handled three different ways, because the first way did not work.

### Counterargument (strongest case against the thesis)
- No injuries or collisions in any of the 24 construction-zone incursions (13 in spring, 11 in autumn) or in the closed-lane incidents. Waymo's rider-only fleet has driven 170.7 million miles without a human driver (through Dec 2025), and the company says its vehicles are involved in 95% fewer serious crashes than human drivers. The DMV order covers freeways only; surface streets — where Waymo does the overwhelming majority of its 500,000+ weekly trips — were never restricted. A fair reading: the system is extremely safe in aggregate and has a specific, narrow blind spot for freeway work zones. The article's claim is not that robotaxis are unsafe overall; it is that this one failure mode survived a filed fix, a software update, and a service resumption, and the regulator's "imminent hazard" language is the price of that repeat.

### Limitations
- NHTSA filings describe the defect and incident counts but do not publish per-incident telemetry; the article cannot say exactly what the software saw in each of the 11 autumn incursions.
- The 26E087 hand-gesture collision (May 8) predates the June recall and is a separate defect; it is included because it was filed the same day and covers the same fleet, not because it shares a cause.
- Whether the November closed-lane incidents involved the June software fix (i.e., the fix failed) versus a different code path is inferred from the identical defect description and the DMV's own "despite corrective actions" language; Waymo has not published a root-cause statement for the repeat as of Dec 7, 2026.
- CA DMV has set no date for lifting the restriction; "effective corrective actions" is undefined in the public record.

### What readers should do
- Waymo riders: nothing to check — there is no VIN, no letter, no version number; the fix arrives over the air and the interim remedy is that your freeway ride is a surface-street ride for now.
- Everyone else: the lesson is about recall language. When a company says a software recall is "fixed," ask what the fix was tested against. Waymo's June fix was tested against the May incidents. The October incidents were the test it failed.
- Construction-zone workers and highway patrol: the November incidents put workers and officers in the path, not just cones. The DMV's phrase "where construction workers, vehicles and equipment are present" is the sentence that matters.

## Sources
1. NHTSA, Recall Acknowledgment 26E035 (Jun 17, 2026) — https://static.nhtsa.gov/odi/rcl/2026/RCAK-26E035-6843.pdf
2. NHTSA, Campaign 26E086 / 26E087 records (logged Nov 20, acknowledged Nov 23, 2026) — via Robotaxi Database regulatory timeline, https://www.robotaxidatabase.com/oversight/timeline
3. TechCrunch, "Waymo suspends freeway rides nationwide after California DMV order" (Nov 17, 2026) — https://techcrunch.com/2026/11/17/waymo-suspends-freeway-rides-nationwide-after-california-dmv-order/
4. CNN, "Waymo pauses all US freeway operations of its self-driving cars after California ban" (Nov 17, 2026) — https://www.cnn.com/2026/11/17/us/california-waymo-ban-freeways
5. Carscoops, "Waymo Issues Two Important Safety Recalls On The Same Day" (Nov 2026) — https://www.carscoops.com/2330419/waymo-issues-two-safety-recalls-same-day/
6. CarC, "Waymo Recalls Its Whole 4,488-Robotaxi Fleet in Two Safety [Filings]" (Dec 2026) — https://www.carc.com/news/waymo-recalls-4488-robotaxis-closed-lanes-police-signals-december-2026
7. The Robot Report, "California DMV bars Waymo AVs from operating on the state's freeways" (Nov 2026) — https://www.therobotreport.com/california-dmv-bars-waymo-avs-from-operating-on-the-states-freeways/
8. CyberGuy, "Waymo recalls robotaxis over construction-zone risk" (Jun 2026, 26E035 detail) — https://cyberguy.com/transportation/waymo-recalls-robotaxis-construction-zone-risk/
9. NHTSA FARS — https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars (context only; no FARS data used in this piece — defect is a software/recall story, stated explicitly)

## TODO before DRAFT
- Dateline: ship_date (2029-02-15) per queue convention — verify against status.json at SHIP time.
- Lead with the recalls; DMV order is two sentences of context citing #1579 as prior coverage.

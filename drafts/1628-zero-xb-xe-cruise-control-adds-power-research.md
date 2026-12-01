# Research — #1628: Zero XB/XE dirt bikes, cruise control adds power (CPSC 27-107)

**Slug:** `1628-zero-xb-xe-cruise-control-adds-power`
**Journalist:** Mia Crumplezone (safety engineering / safety-tech beat)
**Kicker:** Investigation
**Date:** December 1, 2026

## Angle (1–2 sentences)
Zero's smallest bikes have cruise control. On 2,371 of them the cruise control can hit the gas by itself, and the federal order that followed is stricter than the company's own notice in every dimension — scope, color, and whether you may ride at all.

## Self-critique gate
- Surprising after 1,627 articles? Yes: first CPSC (not NHTSA) recall on the site, first dirt-bike recall, first cruise-control-as-the-defect story, and a company-vs-federal escalation where the feds widened the remedy 50 days later. No queue entry covers Zero Motorcycles, CPSC, dirt bikes, or a cruise-control defect (verified by slug grep Dec 1, 2026).
- Real data with sources? Yes: CPSC recall 27-107 full text, Zero's own Oct 6 notice, Transport Canada Oct 12 notice.

## Kill test — PASS
- **Duplicate screen (queue + full-content grep, Dec 1, 2026):** No queue entry or story covers 26V728-adjacent Hyundai ACU, Zero, CPSC, "dirt bike", or "cruise control" as a defect (BlueCruise #893 is NTSB toxicology, different subject).
- Killed this run, all already covered or too thin:
  - Waymo 26E086/26E087 (closed freeway lanes + police hand signals) — #1619, filed Nov 19.
  - Hyundai Kona Electric / Veloster N ACU 26V728 (37,901) — #1400/#1429/#1435/#1444 covered the ACU-corrupts-itself story four times.
  - Honda Takata 26V765 (810,592) — #1550/#1583; Toyota Takata 26V748 (314,029) — #1493/#1563 Takata lineage.
  - Ram ProMaster EPS water 26V621 — #1148/#1599.
  - BMW 26V757 (83 convertibles, airbag knocks mirror loose) — 83 cars, too small; passed over.
  - Genesis GV80 ball joint 26V766 (188 cars) — passed over twice already (#1627 note).
  - Gillig Low Floor EV 26V755 (1,323 electric transit buses, drive-to-neutral) — genuine and uncovered, held as alternate; Zero chosen for Nov 25 freshness, the escalation hook, and the stranger failure mode.
  - Ford Explorer PI map lights 26V726 — #1466. Rivian placard 26V761 — #1581. Volvo/Mack knuckle 26V758/26V759 — #1626.

## Facts (verified)
- **CPSC recall 27-107, announced Nov 25, 2026.** About 2,371 model-year 2026 Zero XB and XE electric off-road motorcycles. Hazard: cruise control can malfunction and unexpectedly increase power, risk of serious injury or death from a crash. Remedy: free dealer repair — qualified technician installs updated cruise-control operating firmware.
- **Incidents:** Zero received 4 reports of cruise control unexpectedly increasing power. No injuries reported. No crashes reported in the notice.
- **Scope:** All 2026 XB and XE, white and black. Sold at Zero dealers nationwide and online at zeromotorcycles.com, April 2025–October 2026, $4,400–$6,000. Importer: Zero Motorcycles, Inc., Scotts Valley, California. Made in China. "Zero" and model printed on frame.
- **Company campaign:** SV-RCL-026-005. Zero's U.S. recall page dated Oct 6, 2026 lists "2026 XB White" and "2026 XE White" and tells owners to stop using the cruise-control function until the firmware update is installed.
- **Federal escalation (50 days):** Oct 6 company notice (white bikes only, stop using cruise control) → Nov 25 CPSC notice (all 2026 XB/XE, both colors, stop using the motorcycles immediately). Transport Canada Oct 12 notice is also narrower: do not use cruise control, keep fingers covering brake levers, get the dealer update.
- **Contacts:** Zero toll-free 888-786-9376, 9 a.m.–5 p.m. PT Mon–Fri; support@zeromotorcycles.com; zeromotorcycles.com/recall-information.
- **XE specs (verified via trade coverage):** 223 lb, 20.1 hp (15.5 kW), top speed 53 mph, 65-mile range at 31 mph test speed. Cruise control set from a menu on a 2.4-inch color dash, alongside ride modes, traction control, and reverse. List prices: XB $3,995, XE $5,995.
- **Jurisdiction note:** off-road motorcycles fall under CPSC, not NHTSA — why this is a CPSC recall number (27-107) with no NHTSA campaign. First CPSC recall in site history.

## Original calculations (show the math)
1. **Report-to-unit ratio:** 4 reports / 2,371 bikes = 0.17%. This is a report count divided by units, NOT a failure rate — it ignores riding time, cruise-control use, unreported events, and units still in dealer inventory. Say so in the article.
2. **Power-to-weight (XE):** 20.1 hp / 223 lb = 1 hp per 11.1 lb. A Honda Civic (158 hp, ~2,935 lb) carries about 1 hp per 18.6 lb. The little XE has a better power-to-weight ratio than a family sedan — on two wheels, standing on the pegs, off-road, with a motor that delivers torque instantly.
3. **Escalation gap:** Oct 6 → Nov 25 = 50 days between Zero's narrow notice and the federal stop-riding order. Sales window April 2025–Oct 2026 = 19 months of bikes sold before the federal notice.
4. **Exposure framing:** 2,371 bikes × 0 reported injuries = the recall is precautionary, triggered by 4 reports. The system worked before anyone got hurt — and the counterargument gets its full hearing below.

## Strongest counterargument (full strength)
Four reports. Zero injuries. Zero crashes in the notice. A 0.17% report ratio on a $4,400–$6,000 toy most owners ride on weekends, and the fault only bites when cruise control is engaged — a feature many dirt-bike riders never touch. Parking all 2,371 bikes over four non-injury reports looks like regulatory overreach, and the owners who never switch cruise on are arguably unaffected. The honest answer: the public notices do not say whether the fault requires cruise control to be engaged, which is exactly why CPSC went whole-bike instead of feature-only. Hazard, incident, and injury are three separate boxes — keep them that way.

## Limitations (what this does NOT prove)
- No root cause published: no faulty code, sensor input, firmware version, or test protocol in any public notice. The precise failure chain is unknown.
- No crash, injury, or exposure-hour data. Four reports cannot support a personal probability for any one bike.
- No repair duration, loaner, transport reimbursement, or over-the-air option published. The remedy is dealer-only firmware; how a bike gets to the dealer under a stop-riding order is the owner's problem to solve with the dealer.
- XB specs (weight/power) not independently verified — article uses XE figures only, labeled as XE.

## Actionable takeaways
- Own a 2026 Zero XB or XE (either color): stop riding it, call an authorized Zero dealer, quote CPSC 27-107 and Zero campaign SV-RCL-026-005, book the free firmware repair. Zero: 888-786-9376.
- Do not rely on the older Oct 6 company wording (white bikes, cruise-control-only) or the Canadian notice. The U.S. instruction is stop riding, all colors.
- Do not ride the bike to the appointment without asking the dealer how to transport it under the stop-use order. Trailer it.
- Report any surge to CPSC at SaferProducts.gov.

## Sources (3+ primary)
1. U.S. CPSC recall 27-107 (Nov 25, 2026), full text via Motor Sports NewsWire reproduction — https://motorsportsnewswire.com/2026/11/27/zero-motorcycles-recall-zero-off-road-motorcycles-due-to-risk-of-serious-injury-or-death-from-crash-hazard/
2. Zero Motorcycles U.S. recall page, campaign SV-RCL-026-005, dated Oct 6, 2026 — https://zeromotorcycles.com/recall-information (cited in CPSC notice; NOCTI verified live Nov 28)
3. Transport Canada recall 2026493 (Oct 12, 2026) — cited via NOCTI's Nov 28 verification pass — https://www.joinnocti.com/news/zero-xb-xe-electric-dirt-bike-recall-cruise-control-2026
4. TechCheatCodes, "Zero XB and XE Recall After Cruise Control Adds Power" (XE specs: 223 lb, 20.1 hp, 53 mph top speed; 2.4-inch dash menu) — https://techcheatcodes.com/news/2026/zero-xb-xe-cruise-control-recall-what-to-do/
5. NHTSA FARS / recalls lookup for owner VIN checks — https://www.nhtsa.gov/recalls (not the recalling agency here; listed for the general VIN-check action)

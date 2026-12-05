# Research — #1653: Ford's Blank Dashboard, Third Recall (26V777)

**Slug:** 1653-ford-blank-dashboard-third-recall-26v777
**Journalist:** Rex Driverton (investigations beat)
**Date:** December 5, 2026
**Kicker:** Investigation

## Angle (1–2 sentences)

Ford recalled the same blank instrument-cluster defect for the third time in seven years on November 24, 2026 (26V777): the middle recall exists because Ford's own records show the 2019 fix was logged as successfully completed on cars that never actually received it.

## Kill test — PASS

- Genuinely newsworthy: a manufacturer recalling the identical defect three times, with the second round caused by its own botched-repair bookkeeping, is a failure-of-remedy story, not a routine filing.
- Novel on this site: zero matches for 26V777, 26V372, or 19V076 anywhere in stories/ or drafts/. The site covered blank dashboards as a theme (digital-dashboard-single-point-failure, digital-display-blank-epidemic) but never this recall trilogy.
- 3+ primary sources: NHTSA Part 573 reports for 19V076 and 26V372 (static.nhtsa.gov PDFs), NHTSA recall record 26V777 via the DOT public dataset, FARS 2014–2023.
- Duplicate check rejected this run: Jeep Compass 26V772 (#1627 queued), Waymo 26E086/26E087 (#1619 queued), Porsche 26V762 (#1633), Ford 26V774 (#1652), Rivian 26V790 (#1651), Ford Ranger 26V605 (#994), Lexus NX cluster (#1277/#1360), Land Cruiser fuel tube (#1230/#1248), Ram ProMaster steering (#1104/#1148).

## The trilogy (all three campaigns, same defect, same three models)

### Round 1 — 19V076 (Ford 19C03), filed Feb 11, 2019
- 4,212 vehicles: 2019 Mustang (958), Lincoln Nautilus (1,824), Lincoln Navigator (1,430). Built Nov 2018–Jan 2019.
- Defect: at key-on, the instrument panel cluster (IPC) may not function, showing a blank display — no speed, no fuel/temp gauges, no PRNDL, no telltale warning lights. Violates FMVSS 101 (Controls and Displays).
- Cause: Visteon-supplied 2GB memory chips in LX/SX cluster assemblies failed to load display data during high-temperature bench testing; a data-transfer timing issue between the memory chip and the graphics processor.
- Remedy: dealers reprogram the IPC software, free. Recall began March 8, 2019. Ford reported no accidents or injuries known at filing.
- Chronology: first reported to Ford's Critical Concern Review Group Dec 11, 2018; shipping freeze while investigated.

### Round 2 — 26V372 (Ford 26C27), filed Jun 9, 2026
- 4,151 vehicles: same three 2019 models (Navigator 1,406; Mustang 943; Nautilus remainder).
- The damning sentence, from Ford's own Part 573: certain vehicles "did not have the remedy for Safety Recall 19C03 / 19V-076 installed correctly but were recorded as having the repair successfully completed."
- Translation: the 2019 fix was applied wrong and logged as done. The underlying blank-cluster condition survived on those cars for seven years.
- Remedy: reprogram the IPC software again, free. Owner letters mailed July 13, 2026; VINs searchable July 6, 2026.
- Completion rate: 26% of affected vehicles repaired per the manufacturer's latest quarterly completion report (as compiled by knowncarissues.com) — roughly three-quarters of round-2 cars still unrepaired months after letters went out.

### Round 3 — 26V777 (Ford 26S85), filed Nov 24, 2026
- 1,130 vehicles: same three 2019 models, built Oct 20, 2018–Jun 13, 2019.
- Defect: identical — IPC display may become blank, hiding speed and safety warnings.
- NHTSA record states this campaign "expands previous NHTSA recalls 19V076 and 26V372."
- Remedy: dealers reprogram the IPC software, free — the same remedy, third time. Owner letters expected Dec 23, 2026; VINs searchable on NHTSA.gov since Dec 1, 2026. Ford customer service 1-866-436-7332.

### Trilogy total
4,212 + 4,151 + 1,130 = **9,493 vehicles** recalled for the same blank dashboard across 7 years 9 months. The fix has never changed: a software reflash. The defect has never changed either.

## Supporting data

- **FARS (2014–2023):** Mustang 2,739 deaths, rate 6.02 per 100M VMT — the highest fatality rate of any model in the top 30 by body count. Model-year deaths: 2019 MY Mustang, 49. Navigator: 469 drivers in fatal crashes, 17.7% any impairment; Mustang drivers 21.9% any impairment (alc 16.4%, drug 9.6%). Context only — the recall defect is not alleged to have caused any of these deaths, and Ford reported no accidents or injuries tied to the blank-cluster condition at the 2019 filing.
- **Owner complaints:** NHTSA complaint files show owners reporting the cluster going blank *while driving*, not just at key-on — one 2019 Mustang owner at ~45,500 miles was told by a dealer there was no recall on the VIN. 72 owner complaints mention the electrical system across the three models; 32 on Mustang, 29 on Nautilus, 11 on Navigator (AutoStatsIQ compilation of NHTSA data).
- **Pattern, not an outlier:** the site has covered blank-screen defects repeatedly (Lexus NX cluster, Ford Ranger counterfeit-capacitor black screen 26V605, digital-dashboard single-point-of-failure). The 2019 Mustang/Navigator/Nautilus cluster is the only one Ford has now recalled three times for the same failure mode.

## Original contribution

- The trilogy arithmetic (9,493 vehicles across three campaigns) and the timeline reconstruction (Feb 2019 → Jun 2026 → Nov 2026) have not been published as a single account anywhere found in research.
- The round-2 admission — repairs "recorded as having the repair successfully completed" when they were not — is the story's center: a recall that failed because the fix was faked by paperwork, and a third recall that exists because the second round's population kept growing.

## Limitations

- No crashes or injuries are attributed to the blank-cluster defect in any of the three filings. The risk is FMVSS 101 noncompliance and loss of speed/warning information, not a demonstrated crash cause.
- The 26% round-2 completion figure comes from the manufacturer's quarterly completion report as compiled by a third-party tracker (knowncarissues.com); NHTSA's own quarterly data was not independently pulled for this piece.
- Owner complaints are unverified and may describe other electrical issues.
- FARS Mustang fatality-rate context is correlation, not causation: nothing ties the IPC defect to any Mustang death.

## Strongest counterargument

1,130 cars is a small recall, the fix is free and takes 18 minutes of dealer labor (0.3 hours per the 2019 service bulletin), and nobody has been hurt. A reasonable reader could call this a paperwork cleanup, not a safety scandal — and Ford did, to its credit, catch its own bad repair records and re-recall the cars rather than burying the error. The piece must grant that and still hold the line: three recalls for one defect means the remedy system failed twice, and the second failure was Ford marking homework done that wasn't.

## Actionable takeaways

- Own a 2019 Mustang, Nautilus, or Navigator? Run the VIN at nhtsa.gov/recalls now — three campaigns cover this defect and your car may sit in any of them, including the December round that only became searchable December 1.
- If a dealer ever told you the 2019 cluster recall was "already done," check again: round 2 exists specifically because some cars were marked repaired when they weren't.
- A blank cluster at startup is not a quirk to ignore — it means no speedometer and no warning lights, and it is a free fix at any Ford or Lincoln dealer.

## Sources

1. NHTSA Part 573 Safety Recall Report 19V076 (Ford 19C03), Feb 11, 2019. https://static.nhtsa.gov/odi/rcl/2019/RCLRPT-19V076-8698.PDF
2. NHTSA Part 573 Safety Recall Report 26V372 (Ford 26C27), Jun 9, 2026. https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26V372-6848.pdf
3. NHTSA recall record 26V777000 (Ford 26S85), reported Nov 24, 2026, via U.S. DOT public dataset. https://vehiclesafetyrecalls.com/recall/26V777000
4. AutoGuide, "Ford Recalls 1,130 Mustang, Nautilus, Navigator Units," Dec 2026. https://www.autoguide.com/auto/car-recalls/ford-recalls-1-130-mustang-nautilus-navigator-units-44643184
5. NHTSA FARS 2014–2023, via site fars_output.js (Mustang 2,739 deaths, rate 6.02; 2019 MY 49 deaths). https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars
6. Ford OEM DTC bulletin, Compliance Recall 19C03, Instrument Panel Cluster Reprogramming. https://ford.oemdtc.com/4269/compliance-recall-19c03-instrument-panel-cluster-reprogramming-2019-ford-lincoln/
7. AutoStatsIQ compilation of NHTSA complaints/recalls, campaign 19V076000. https://www.sigmon.net/autostatsiq/campaign/19V076000/
8. knowncarissues.com, 2019 Ford Mustang recall pages (26V372 completion rate, 26V777 summary). https://knowncarissues.com/recalls/26V372000

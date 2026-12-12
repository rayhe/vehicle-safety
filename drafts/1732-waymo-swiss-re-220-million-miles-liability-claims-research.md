# #1732 Research: Waymo Swiss Re 220.7M miles

Date: 2026-12-11. Journalist: Axle McScatter (data/methodology).

## Kill test
New Dec 10, 2026 Swiss Re third study. Not in queue (checked Swiss Re/95.2/220.7; prior Waymo items were school-bus RQ #1523 and older 25M-mile study as counterargument). Novel angle: advantage sharpened with 8.7x scale, contrary to regression-to-mean expectation; responsibility (liability) metric vs IIHS involvement metric gap.

## Primary sources
1. Waymo blog Dec 10 2026 https://waymo.com/blog/2026/12/swissre220milestudy/
   - 220.7M fully autonomous miles, Jan 1 2019-Mar 31 2026, Atlanta/Austin/LA/Phoenix/SF Bay Area
   - 95.2% (20.8x) fewer bodily injury liability claims, 93.7% (15.9x) fewer property damage, vs same-zip humans
   - Scale: 25.3M late-2024 to 220.7M, +195.4M, claim rates dropped further
   - Benchmarks: MY2020+ 94.6/92.3; ADAS-equipped 94.3/91.9; best automaker cohort 92.7/90.9; lowest-risk 35-65 in best cohort 92.2/90.4
   - Counterfactual 100% collision-avoidance fleet: ~11x BI, ~8x PD lower
   - Urban surface streets only vs human baseline incl highways = conservative minimum (Waymo claim)
   - Swiss Re baseline: ~1M PD claims, >400k BI claims, >300B insured miles, zip-matched, exposure-weighted
   - Safety Hub >270M miles thru Jun 2026: 82% fewer any-injury, 95% fewer serious-injury-or-worse
   - Partnership since 2022; 3.8M (2023) -> 25.3M (2024) -> 220.7M
2. Swiss Re Dec 10 2026 https://www.swissre.com/reinsurance/insights/waymo-safety.html
   - Third/largest study, same headline numbers, >90% vs toughest benchmarks
   - Caveat: different AV providers/jurisdictions may differ; more research required for generic AV conclusions
3. IIHS July 2026 Rise of the Machines (via motor.com summary + IIHS PDF)
   - ~50M driverless miles 2021-2024, 68% fewer police-reportable crash involvements, 81% fewer injury crashes, 85% fewer single-vehicle, rear-ending 91% lower, being rear-ended 40% lower
   - Human benchmark includes impaired/distracted/aggressive; no freeway driving in period
4. Waymo/Swiss Re Dec 19 2024 https://waymo.com/blog/2024/12/new-swiss-re-study-waymo/
   - 25.3M miles, 88% PD / 92% BI reduction; 9 PD + 2 BI claims vs expected 78 + 26 human; baseline >500k claims, >200B miles

## Original calculations
- Scale factor: 220.7/25.3 = 8.72x
- Residual claim share fell: BI 8.0% (2024) -> 4.8% (2026), a 40% cut in residual; PD 12.0% -> 6.3%, 47.5% cut in residual
- Lowest-risk cohort: 92.2% lower = 1/0.078 = 12.8x; PD 90.4% = 10.4x
- Human baseline exposure multiple: 300B/220.7M = ~1,359x Waymo exposure
- Metric gap: IIHS involvement -68% vs liability -95.2%: involvement counts being hit; liability isolates responsibility. Not directly comparable (different periods/metrics), state that.
- Implied 2024 rates: BI expected 26/25.3M = 1.03 per M miles human; Waymo 2/25.3M=0.079. Do NOT extrapolate raw 2026 claim counts (not published in summaries retrieved).

## Limitations / counterargument
- No raw 2026 claim counts in public summaries; percentages without numerators
- Partnership since 2022, published by partners; benchmarks independent per Waymo, funding not stated in summaries
- Urban surface streets, 5 metros, no freeway/snow/rural; data ends Mar 31 2026
- Liability proxy misses harm where Waymo not liable, near misses, school-bus/freeway-lane failures (RQ26006, 26E086 context from earlier coverage; keep brief or omit to avoid stale claims)
- Swiss Re own caveat: not generic to other AV providers/geographies

## Actionable
- Riders/cities: ask any AV operator for liability-claim rates per million miles vs zip-matched humans, raw counts, ODD limits; do not accept involvement-only or miles-only claims. Drivers: ADAS cohort still 17.5x BI claim rate vs Waymo, so AEB helps but is not parity.

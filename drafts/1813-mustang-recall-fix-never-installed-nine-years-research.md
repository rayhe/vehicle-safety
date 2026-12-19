# Research: Mustang recall fix never installed (#1813)

Journalist: Clara Rollover (consumer safety)
Date: 2026-12-18

## Angle
Ford's Dec 14, 2026 recall 26V813 covers 1,262 model-year 2018 Mustangs whose 2017 rollaway-warning recall (17V814, Ford 17C21) was recorded as successfully completed even though the correct software may never have been uploaded, or cannot be verified. Original campaign: 2,100 cars. Crash Report calculation: 1,262 / 2,100 = 60.1% of the original population is back nine years later. Ford's audit found 1,299 mismatched/unknown (61.9%); filing does not explain the 37-car difference from the 1,262 U.S. recall population. Kill test: novel, concrete, consumer-actionable; not covered in queue (checked lucid/tundra/mustang slugs; #1804 is the separate airbag-door recall, #825 ground-wire).

## Primary sources
1. Ford Part 573 report 26V813 (Dec 14, 2026): 1,262 cars, 100% estimated defect, built Flat Rock Jun 5-Nov 22 2017; correct software not uploaded through service tool; legacy IDS passive transfer + 12-month purge deleted records; backups only to Jan 1, 2023; audit Mar 2025 of software FSAs back to Jan 1, 2017; CCRG Oct 21, 2026; Field Review Committee Dec 7, 2026; no accident/injury reports known; remedy PCM check/update + Software Validation Code before closing; FMVSS 102/114; no warning.
   https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26V813-0142.pdf
2. NHTSA acknowledgment 26V813 (Dec 17, 2026): previously repaired incorrectly under 17V814; PRNDL display may not illuminate, no chime; rollaway risk; letters expected Dec 18, 2026; VINs searchable Dec 11, 2026; Ford 26C56.
   https://static.nhtsa.gov/odi/rcl/2026/RCAK-26V813-8108.pdf
3. NHTSA acknowledgment 17V814 (Jan 2, 2018): 2,100 cars, automatic + 12.4-inch cluster, report date Dec 18, 2017, remedy instrument cluster software from Feb 5, 2018.
   https://static.nhtsa.gov/odi/rcl/2017/RCAK-17V814-5173.pdf
4. Safety Research & Strategies (Jan 6, 2025) on NHTSA non-traffic data: 816 rollaway deaths 2017-2021, five-year average 163/year, 1,428 injuries in 2021.
   https://safetyresearch.net/kias-recall-to-address-rollaways-in-half-a-million-suvs-highlights-several-significant-trends-with-the-addition-of-auto-applied-epbs/

## Limits / counterargument
- Population mixes confirmed-incorrect software with unverifiable software; filing does not split the two, so 60.1% is share recalled again, not share proven unrepaired.
- No known accidents/injuries; parking brake use prevents rollaway; defect removes warning, does not shift car out of Park.
- 1,299 audit count vs 1,262 recall count unexplained in filing.

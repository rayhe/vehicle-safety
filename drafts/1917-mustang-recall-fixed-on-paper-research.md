# #1917 Research: Mustang recall fixed on paper (26V813 / 17V814)

Journalist: Clara Rollover (consumer). Kicker: Investigation.
Duplicate screen: Toyota hybrid 26V816/817 already #1895; Ford Explorer/Transit rod cap already #1727/#1745. No queue entry for 26V813.

## Primary sources
1. Ford Part 573 report 26V813, submitted Dec 14, 2026. https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26V813-0142.pdf
   - 1,262 potentially involved, 100% estimated with defect, 2018 Mustang built Jun 5-Nov 22, 2017 at Flat Rock.
   - Narrative also says "1,299 Mustang vehicles are affected" and audit identified 1,299 with mismatched/unknown software. Gap = 37 unexplained in filing.
   - Cars may not have correct PCM software from FSA 17C21, or software cannot be verified, but were recorded as repair successfully completed.
   - Cause: correct software not uploaded through service tool during 17C21 repair. Legacy IDS passive transfer prevented records being received; standard purging deleted data after 12 months. Backups recovered only to Jan 1, 2023.
   - Risk: key off while not in Park, PRNDL display may not illuminate and/or key-in-ignition chime may not activate with door ajar; driver may exit without recognizing not in Park; rollaway. Warning identification: None. FMVSS 102 and 114.
   - Chronology: condition identified Nov 16, 2017; FSA 17C21 approved Dec 11, 2017. Mar 2025 comprehensive audit of software FSAs back to Jan 1, 2017 during IDS-to-FDRS transition. Oct 21, 2026 CCRG. Dec 7, 2026 Field Review Committee approved field action. No accident/injury reports known.
   - Remedy: dealer checks PCM software level, updates if needed, validates part numbers via Software Validation Code before closing. Free.
   - Schedule conflict inside filing: narrative dealer Jan 11, 2027, owner letters Jan 18-22, 2027, VIN searchable Jan 11; structured fields remedy owner notification Dec 18-22, 2026, VIN searchable Dec 11, 2026.
2. NHTSA acknowledgment 26V813, Dec 17, 2026. https://static.nhtsa.gov/odi/rcl/2026/RCAK-26V813-8108.pdf
   - Previously repaired incorrectly under 17V814; letters expected Dec 18, 2026; VINs searchable Dec 11, 2026; Ford 26C56; Ford customer service 1-866-436-7332.
3. Ford Part 573 report 17V-814, Dec 18, 2017. https://static.nhtsa.gov/odi/rcl/2017/RCLRPT-17V814-7599.PDF
   - Original population 2,100, 100% defect, automatic + premium 12.4-inch cluster, production Mar 14-Nov 26, 2017.
   - Cause: cluster software checks internal power supply status at 10 ms after start-up; IPS can take 12 ms to reach stable voltage.
4. NHTSA acknowledgment 17V-814, Jan 2, 2018. https://static.nhtsa.gov/odi/rcl/2017/RCAK-17V814-5173.pdf
   - 2,100 units; recall expected to begin Feb 5, 2018; Ford number 17C21.

## Original calculations
- 1,262 / 2,100 = 60.1% of original recall population is back in the re-recall (screening populations, not proof each car lacks software; some are unverifiable only).
- 1,299 audit count minus 1,262 filing population = 37 cars, 2.8% of audit count, unexplained.
- Dec 11, 2017 FSA approval to Dec 7, 2026 re-recall approval = 3,284 days, just under 9 years.
- Mar 2025 audit start to Dec 7, 2026 approval = about 21 months.
- 12-month purge vs Jan 1, 2023 backup floor: a Feb 2018 repair record was outside backup window by about 5 years.

## Kill test / angle
Not another rollaway recall. Angle is completion records as safety fiction: repair marked done, tool never uploaded, records purged on schedule, audit nine years later cannot reconstruct. Counterargument: no accidents/injuries known, some cars may actually have correct software, Ford audited voluntarily and new SVC validation closes loop. Limitations: filing does not split confirmed-wrong vs unverifiable, does not explain 37-car gap, letter dates conflict.

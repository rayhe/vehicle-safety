# Research #1887: IC Bus inverter misses its off command (26V831)

Journalist: Clara Rollover. Date: 2026-12-25.

## Primary sources
1. NHTSA Part 573 Safety Recall Report 26V831, International Motors, submitted Dec 17, 2026. https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26V831-1239.pdf
2. NHTSA acknowledgment letter 26V831, Dec 22, 2026. https://static.nhtsa.gov/odi/rcl/2026/RCAK-26V831-0343.pdf
3. The EV Report, Dec 23, 2026 (reads the Part 573 filing). https://theevreport.com/ic-bus-electric-school-bus-recall-inverter
4. SDV Sector, Dec 24, 2026 (hardware defect, software remedy framing). https://sdvsector.com/news/2026-12-24-ic-bus-electric-school-bus-inverter-software-recall-26v831

## Facts
- 2,510 IC Bus EVSB electric school buses, model years 2022-2026, built June 7, 2021 to Nov 9, 2026.
- Traction Power Inverter Module (TPIM), supplier Dana, part 4227687C96. Hardware misses an off-command signal; repeated misses damage motor windings.
- Damaged windings can put the bus into low-power or no-power. Filing: a disabled school bus may require evacuation in uncontrolled traffic, raising injury risk to passengers.
- Warning field in the defect section: "None." Chronology Dec 8: two warning lights activate when the motor enters low-power state. Tension worth flagging, not overstating.
- Estimated defect rate 7% (about 176 buses).
- Chronology: Oct 22, 2026 Dana and International review a motor failure from winding damage. Nov 3-13 Dana reprograms 514 loose TPIMs at Tulsa Bus Plant; IC Bus reprograms 10 buses there Nov 5-9. Thirteen buses had a similar fault code; five eventually had TPIM and drive motor replaced after repeated fault codes. Dec 2 fault-code analysis finds a repetitive code that may precede winding failure. Dec 10 recall declared. Dec 17 filed.
- Remedy: new TPIM software, free. Dealers notified Feb 8, 2027; owner letters Feb 15, 2027. International recall 26518; customer service 1-331-332-5000.

## Original calculations
- 7% of 2,510 = 175.7, about 176 buses expected defective; about 14.3 buses recalled per expected defective bus.
- 5 of 13 fault-code buses needed TPIM plus motor replacement: 38.5%.
- 514 loose modules reprogrammed at the plant equals 20.5% of the entire recalled fleet count, done weeks before the recall was declared.
- Oct 22 first review to Dec 10 declaration: 49 days. Declaration to owner letters Feb 15: 67 days.

## Novel angle
A school bus inverter that cannot reliably hear the word "off." Hardware defect, software remedy. Plant stock got reprogrammed in November; buses already carrying kids wait until February letters. Prior coverage #1645 counted four EVSB recalls in a year; this is a new campaign, not a repeat of that census.

## Kill test
Newsworthy: children, evacuation in live traffic, a defect whose warning field says none, and a fix timeline that protected inventory before passengers. Pass.

## Limitations
No crashes or injuries are reported in the sources read. Whether the software remedy fully compensates for a hardware signal miss is not demonstrated in the filing. Warning-light behavior in low-power state may mitigate the no-warning field; both statements are in the filing.

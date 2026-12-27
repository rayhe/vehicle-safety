# #1914 Research: unrestrained deaths supplied half the per-mile decline, belt use flat

Journalist: Axle McScatter (data/methodology). Kicker: By The Numbers.
Title: Deaths Without a Belt or Helmet Supplied Half the Safety Gains. Belt Use Never Moved.

## Kill test
Novel: queue has state belt-use gaps (#1912 Arkansas/New Mexico) and national
death-rate trend pieces (#1402, #1494, #1598), but no article decomposes the
2021-2024 decline by behavioral category. Newsworthy paradox: the largest
single slice of improvement came from fewer unrestrained decedents while
observed belt use stayed near 91 percent, so the obvious mechanism (more
people buckling up) is ruled out by the authors themselves.
Original contribution: re-aggregation of the paper's 11-category table into
unrestrained-involved vs rest, conversion of rate contributions to
annual-deaths equivalents at 2024 population, and cross-check against
NHTSA's separate occupant-protection fact sheet (48 percent of known-restraint
occupant deaths unrestrained in 2024, 9,758 people, down 7.4 percent YoY).

## Primary sources
1. Kiang MV, Alexander MJ. Factors Associated With Postpandemic Decline in
   US Motor Vehicle Mortality. JAMA Network Open. 2026;9(10):e2638041.
   Published Oct 8, 2026. Kitagawa decomposition, FARS + Census + FHWA VMT.
   https://pmc.ncbi.nlm.nih.gov:443/articles/PMC13650661/
   PDF: https://mathewkiang.com/papers/jamanetwopen_2026_kiang_factors-associated-with-postpandemic-decline.pdf
2. JAMA supplement eMethods: category definitions. Unrestrained is
   decedent-level (passenger occupant with no seat belt, or motorcyclist
   with no helmet); speeding and alcohol are crash-level flags, so a
   decedent counts in those categories even if their own vehicle was not
   speeding or their driver was sober. Alcohol via majority of 10
   multiply-imputed BAC values >= 0.08. FARS 2024 is provisional ARF.
   NCHS death-certificate counts run 4.2-5.5 percent above FARS.
3. NHTSA, Occupant Protection in Passenger Vehicles: 2024 Data,
   DOT HS 813 840, Oct 2026. 39,254 deaths in 2024; 22,713 passenger
   occupants; 9,758 unrestrained, 10,402 restrained, 2,553 unknown;
   48 percent unrestrained among known; unrestrained count down 7.4
   percent vs 2023; 56 percent unrestrained at night vs 41 percent day.
   https://crashstats.nhtsa.dot.gov/Api/Public/Publication/813840
4. NHTSA, Seat Belt Use in 2024 - Overall Results, DOT HS 813 682:
   observed front-seat belt use 91.2 percent in 2024 vs 91.9 percent in
   2023, not statistically different; daylight observation only.
   https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813682
5. AAA Foundation, 2024 Traffic Safety Culture Index (Dec 2025):
   self-reported speeding stable 2019-2024 per paper's citation;
   speeding-driver prevalence 23-27 percent across the period.
   https://aaafoundation.org/research/2024-traffic-safety-culture-index/
6. US Census Bureau: July 1, 2024 population 340.1 million.
   https://www.census.gov/library/stories/2024/12/population-estimates.html

## Data (contribution to 2021-2024 rate change, deaths per 100,000)
Total crude rate change -1.48 (13.0 in 2021 to 11.5 in 2024).
VMT component +0.33 (driving rose 3.13T to 3.29T miles, +5.2 percent).
Per-mile risk component -1.81.
Behavioral categories total -1.23 (67.8 percent of per-mile decline):
unrestrained only -0.42 (23.0%), speed+unrestrained -0.21 (11.4%),
alcohol+unrestrained -0.19 (10.5%), all three -0.11 (6.1%),
speed only -0.10 (5.3%), alcohol only -0.11 (6.0%),
speed+alcohol -0.10 (5.5%).
No behavioral flag -0.33 (18.1%). Pedestrian -0.23 (12.5%).
Bicyclist +0.02 (flat, UI includes zero). Other road users -0.05.
166,230 deaths 2021-2024; median age 42; 72.1 percent male.
Largest state declines: Louisiana -4.62, Georgia -4.22, South Carolina
-4.11 per 100,000. VMT rose in 44 of 51 jurisdictions; no state had a
statistically significant mortality increase.

## Original math
- Unrestrained-involved categories sum: 0.42+0.21+0.19+0.11 = 0.93 per
  100,000, which is 51.4 percent of the 1.81 per-mile decline (paper
  rounds to 51 percent). At 340.1M population that rate equals about
  3,160 deaths a year; the full per-mile decline equals about 6,160 a
  year, partly offset by about 1,120 a year from extra driving
  (0.33 x 3,401), netting about 5,030 a year. Rate equivalents, not a
  headcount of identified survivors.
- Every behavioral category containing "unrestrained" fell more than its
  restrained counterpart: unrestrained only (-0.42) is 4.2x speed only
  and 3.8x alcohol only; speed+unrestrained (-0.21) is double
  speed+alcohol (-0.10). Restraint status, not the crash behavior, is
  where the gradient sits.
- Belt use flat (91.2 vs 91.9 percent, NS) plus unrestrained deaths down
  7.4 percent in 2024 alone means the improvement is in crash outcomes
  or exposure mix among the unbuckled minority, not conversion of that
  minority. The 8.8 percent who ride unbuckled in daylight still supply
  48 percent of known-restraint occupant deaths.
- Bicyclists are the only category that went the wrong way (+0.02),
  against pedestrian -0.23: walking got safer per mile, cycling did not.

## Limitations / counterargument
- Decomposition is accounting, not causation. It says where the decline
  sits, not why. Candidate mechanisms (pandemic-era risk spike unwinding,
  enforcement, vehicle fleet turnover and crash avoidance preventing
  fatal outcomes, exposure mix shifting away from high-risk trips) are
  not separated by this design.
- Strongest counter: 2021 was a freak peak, so a large unrestrained
  decline is partly regression from an extreme baseline, and 11.5 per
  100,000 remains far above peer countries. Both true; the finding is
  about composition of the fall, not absolution.
- Unrestrained mixes unbelted occupants and unhelmeted motorcyclists;
  belt-use survey is daylight front-seat observation and does not
  measure nighttime or rear-seat use, where unrestrained shares are
  higher (56 percent of nighttime occupant deaths).
- Speeding/alcohol flags are crash-level; alcohol BAC is imputed for
  many drivers; FARS 2024 provisional; FARS misses deaths after 30 days
  and off public roads (NCHS counts 4.2-5.5 percent higher).
- No demographic decomposition possible (VMT not stratified), so whether
  pandemic-era racial disparities narrowed is unknown.

## Actionable
- Buckle up in every seat, including rear (58 percent of rear-seat
  occupant deaths unrestrained per NHTSA marketing summary; verify
  before use or drop) and at night, where the unrestrained share jumps
  to 56 percent.
- Riders: helmet, since unhelmeted motorcyclists sit inside the same
  unrestrained category that drove the national numbers.
- Drivers: refuse to move until passengers buckle; the unbuckled are
  9 percent of observed occupants and roughly half the occupant dead.
- Policymakers: primary belt laws and nighttime enforcement target the
  exact slice where gains concentrated; cyclist infrastructure is the
  category with no gains at all.

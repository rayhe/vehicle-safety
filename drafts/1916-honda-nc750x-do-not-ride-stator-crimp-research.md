# Research #1916: Honda NC750X do-not-ride stator crimp (26V819)

Journalist: Mia Crumplezone (safety engineering; rotation after Rex #1915)
Kicker: Investigation
Date: 2026-12-27

## Kill test / duplicate screen
Queue search 2026-12-27: no 26V819 / NC750X article (only incidental note mentions).
Recent December recalls mostly covered (#1873 Volvo, #1874 BMW X5, #1875 Winnebago
camera, #1876-1899 etc.). This one is uncovered and has a genuine timeline paradox:
production fixed months before the recall decision, do-not-ride advisory, owner
letters weeks after VIN lookup opens, zero US claims.

## Primary sources (3+)
1. Honda Part 573 Safety Recall Report 26V819 (submitted Dec 15, 2026; Honda KV6)
   https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26V819-6662.pdf
2. NHTSA acknowledgment letter, Dec 18, 2026, "Do Not Ride: Generator Wiring
   Connector May Overheat"
   https://static.nhtsa.gov/odi/rcl/2026/RCAK-26V819-2928.pdf
3. NHTSA Traffic Safety Facts, Motorcycles: 2024 Data, DOT HS 813 824 (July 2026):
   6,228 motorcyclists killed in 2024, 16% of all traffic fatalities; FARS counts.
   https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813824
4. IIHS motorcycles fatality statistics (per-mile death risk almost 27x cars, 2024;
   posted June 2026, based on FARS)
   https://www.iihs.org/research-areas/fatality-statistics/detail/motorcycles-and-atvs?pp=1%3Fpp%3D1

## Facts from Part 573 (read in full)
- Population: 1,634 certain 2024-2026 Honda NC750X, built Sep 28, 2023 to
  Dec 5, 2025, determined from manufacturing records; range reflects all possible
  vehicles that could experience the problem.
- Estimated percentage with defect: 1%.
- Defect: improper production of terminal wiring in alternating current generator
  (ACG) stator; terminal crimp may contain gaps between wire strands; continued
  use, electrical resistance may cause abnormal heat generation of stator coupler.
- Risk: abnormal overheating at ACG stator connector may result in fire, increasing
  risk of crash, injury, or property damage. NHTSA letter adds electrical short circuit.
- Cause chain: stripped lead wires could fray passing through grommets; variations
  in wire-alignment correction could leave strands misaligned; crimp height plus
  replacement of a crimper that previously had stepped surfaces could leave gaps;
  contact resistance generates heat; thermal expansion/contraction at mating
  terminal may further increase heating, potentially melting coupler and
  surrounding components.
- Warning identification field: blank. No warning sign listed.
- Supplier: Mitsuba Corporation, Japan. Part: STATOR COMP 31120-MKW-D11.
- Chronology:
  - May 6, 2025: initial report in Europe, investigation began.
  - Jul 9, 2025: additional reports in Europe.
  - Nov 4, 2025: focus on crimping section.
  - Nov 19, 2025: supplier discovered gaps in crimped wire strands.
  - Dec 18, 2025: supplier implemented quality improvement to minimize gaps.
  - Jan 23, 2026: supplier observed rise in terminal temperature in testing.
  - Mar 24, 2026: Honda began production with improved wire strands
    (corrected in production same date).
  - Jun 4, 2026: supplier able to reproduce issue in testing.
  - Nov 2, 2026: supplier provided analysis/findings to Honda.
  - Nov 20, 2026: Honda + supplier testing to verify cause.
  - Dec 8, 2026: Honda determined safety defect, decided recall.
  - As of Dec 8, 2026: no US warranty claims, no injury/death/fire reports
    Mar 4, 2021 through Dec 4, 2026.
- Remedy: dealers replace ACG stator with improved part (properly crimped wiring
  and terminals), free. Consumer advisories: Do Not Drive, Park Outside.
  NHTSA letter: owners advised not to ride until remedy complete; interim letters
  expected Feb 5, 2027; VINs searchable on NHTSA.gov beginning Dec 21, 2026;
  Honda customer service 1-866-784-1870; Honda number KV6.
- Schedule: dealer notification on/about Dec 8, 2026; owner notification
  on/about Feb 5, 2027 (interim); phased recall, further letters when final
  remedy available per NHTSA letter wording.

## Original calculations (show math in article)
- 1% of 1,634 = 16.34, so about 16 bikes expected to carry the defect;
  1,634 / 16.34 = 100 recalled per expected defective bike. Caveat: 1% is
  Honda's estimate, integer-rounded in the filing; treat as order of magnitude.
- Europe report May 6, 2025 to recall decision Dec 8, 2026 = 581 days.
- Production correction Mar 24, 2026 to recall decision Dec 8, 2026 = 259 days.
- Supplier reproduction Jun 4, 2026 to decision Dec 8, 2026 = 187 days.
- Gaps discovered Nov 19, 2025 to decision Dec 8, 2026 = 384 days.
- Decision Dec 8, 2026 to interim owner letters Feb 5, 2027 = 59 days.
- VIN searchable Dec 21, 2026 to letters Feb 5, 2027 = 46 days where the only
  notice is a VIN lookup the owner has to initiate (dealers told Dec 8).
- Build window Sep 28, 2023 to Dec 5, 2025 = 799 days; 1,634 US bikes over
  that window is about 2.0 per day (population rate, not production rate;
  label carefully).

## Angle
A crimp is a promise that metal strands act as one conductor. Gaps break that
promise quietly: resistance, heat, thermal cycling, melting coupler, possible
fire, on a motorcycle where the rider sits on top of the machine with no cabin
around the failure. Honda fixed production in March, reproduced the fault in
June, decided in December, and mails interim letters in February. The
do-not-ride instruction is correct; the calendar is the story. Owners who never
check a VIN get 59 days of riding a bike Honda had already decided was unsafe,
unless a dealer happens to reach them.

## Counterargument (full strength)
Zero US warranty claims, injuries, deaths, or fires; 1% defect estimate; Europe
reports may have involved different duty cycles; reproducing a thermal fault
reliably before recalling avoids a useless remedy; phased notification may
reflect parts supply for 1,634 stators. A do-not-ride order on thin field data
could be overcaution that strands owners. Answer: that argues for the recall
being precautionary, not for the 59-day letter gap after the decision, and the
blank warning field means riders cannot self-screen by symptom.

## Limitations
Part 573 does not say how many European reports, their outcomes, temperatures
reached, or how many US bikes actually have gaps (1% is an estimate). No field
fire data in the US. FARS/IIHS motorcycle context describes crash risk generally,
not fire risk from this defect; do not imply these bikes contributed to 2024 deaths.

## Actionable
2024-2026 NC750X owners: check VIN at nhtsa.gov/recalls now (searchable since
Dec 21, 2026), do not wait for the Feb 5, 2027 letter; if included, do not ride,
park outside, call Honda 1-866-784-1870 (KV6) or a Honda Powersports dealer about
stator replacement and transport, since riding it in contradicts the advisory.

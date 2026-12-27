# #1918 Research: Mercedes EQB battery recall count round trip

Date: December 27, 2026. Journalist: Vin Wreckage.
Angle: Mercedes told 12,236 EQB owners their battery might catch fire,
cut the list to 11,895, then restored it to exactly 12,236 after finding
suspect packs installed during workshop visits and early cells in later
packs. Two software remedies are formally "failed remedies." Owners live
at 80% charge, parked outside, with a phased replacement and no
repair-ready letter in the public file as of Dec 27. A Dec 10 proposed
class action seeks buybacks. No EQB coverage in queue (grep: zero hits).

## Primary sources
1. Mercedes-Benz USA Part 573 26V073, amended Dec 3, 2026 (12,236;
   100% estimated with defect; 2022-2024 EQB 300/350 4MATIC and
   2023-2024 EQB 250+; Farasis Energy Ganzhou cells, early production
   deviations, internal short at high SoC cannot be ruled out; no warning
   when parked; workshop-swapped batteries found outside US after June
   2026 launch; July-Oct 2026 field review found early cells possibly in
   later packs; Nov 27, 2026 decision to add vehicles; 25V050/25V894
   remedies are failed remedies; two US fire reports, none in US after
   software update; original recall completion about 74%; park outside,
   max 80% SoC; dealer notice for added vehicles Dec 18, 2026; interim
   owner letters Mar 13, 2026-Jan 8, 2027; remedy owner notification
   Dec 1, 2026, phased):
   https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26V073-5638.pdf
2. NHTSA acknowledgment 26V073, Feb 11, 2026 (11,895 units; park outside
   away from structures; max 80%; free battery replacement; replaces
   25V050 and 25V894; MBUSA 1-800-367-6372; VINs searchable Feb 13, 2026):
   https://static.nhtsa.gov/odi/rcl/2026/RCAK-26V073-0966.pdf
3. Mercedes-Benz USA Part 573 26V073 original, Feb 6, 2026 (12,236 units
   before Feb 11 cut to 11,895):
   https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26V073-9251.pdf
4. Jackson v. Mercedes-Benz USA, LLC, No. 1:26-cv-01611 (D. Del., filed
   Dec 10, 2026; proposed class action, no certification, no ruling):
   https://dockets.justia.com/docket/delaware/dedce/1:2026cv01611/95781
5. Complaint details via LearnMyEV Dec 27, 2026 (plaintiff bought used
   2022 EQB 300 4MATIC in 2023 for about $52,156; buyback refused in
   April; $5,000 goodwill, $4,000 new-car credit, up to $43/day rental
   offered; car at Manhattan dealer since May; battery Jan 2027 earliest,
   possibly March; seeks buybacks, court-supervised replacement, damages;
   no repair-ready owner letter or replacement count in NHTSA file as of
   Dec 27; remedy letters first planned Apr 3, 2026, moved to Dec 1):
   https://www.learnmyev.com/post/mercedes-eqb-lawsuit-buyback-battery-fire-recall-26v073-check-vin
6. EPA fueleconomy.gov, 2022 EQB 300 4MATIC: 243 miles total range:
   https://www.fueleconomy.gov/feg/Find.do?action=sbs&id=46331

## Original calculations
- Count round trip: 12,236 (Feb 6) -> 11,895 (Feb 11) -> 12,236 (Dec 3).
  Net change zero; December increase 341 = 2.9% over 11,895. Model counts
  in December match February original. Filing does not explain identity.
- Range cap illustration: 80% of 243 EPA miles = 194.4 miles, a 48.6-mile
  haircut if range scaled linearly with SoC (illustration, not a tested
  range; usable window and buffers mean real loss differs).
- Timeline: Jan 31, 2025 first filing to Dec 27, 2026 = 695 days.
  Feb 6, 2026 battery-replacement filing to Dec 1, 2026 planned remedy
  letters = 298 days, still phased with no repair-ready letter on file
  Dec 27 per source 5.
- Goodwill math: $5,000 / $52,156 purchase = 9.6% of what plaintiff paid.
- Two US fires over 12,236 vehicles = 1 per 6,118 vehicles. NOT a fire
  rate: exposure time, charge habits, and reporting completeness unknown.

## Limitations / counterargument
- Lawsuit allegations unproven; no class certified; no Mercedes response
  found in reports. Concealment claim is an allegation, not a finding.
- Mercedes found the workshop-swap problem itself, expanded voluntarily,
  and reports no US fire after the software update. Park-outside plus 80%
  is a real interim mitigation, and full pack replacement is the right
  remedy if parts actually flow.
- Filing says fire "cannot be ruled out," not that every pack will burn.
  100% estimated with defect means suspect cells, not certain failure.
- No public count of batteries replaced, so completion pace is unknown.
- Count identity (12,236 twice) may be coincidence or restored VINs; the
  filing does not say, so present as unexplained, not as proof of error.

## Actionable
- EQB owners: re-run VIN at nhtsa.gov/recalls even if clear earlier in
  2026; added vehicles got dealer notice Dec 18, letters through Jan 8.
- Cap charge at 80%, park outside away from structures until pack replaced.
- Used shoppers: demand proof of 26V073 battery replacement, not software.
- Call MBUSA 1-800-367-6372 if no outdoor parking; get battery date in
  writing from dealer.

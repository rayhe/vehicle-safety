# #1700 Research: Safety That Works but Cannot Say So

Date: 2026-12-09 run. Journalist: Vin Wreckage. Kicker: Existential Dread.
Slug: 1700-brakes-work-tire-fine-recalled-for-silence
Title: The Brakes Work. The Tire Is Fine. Both Got Recalled for Staying Silent.

## Angle / kill test
Two November 2026 NHTSA campaigns, neither previously covered on site (grep 26V742 / 26T017 / Indian Chief in drafts/status.json: 0 hits), where the hardware works and the communication layer failed:
- Indian 26V742 (I-26-03): 290 Chief/Chief Bobber, ABS hardware works, ABS warning light permanently set to "off" by gauge software default. FMVSS 122 noncompliance.
- Michelin 26T017: ~473 Pilot Alpin 5 SUV winter tires, meet all other FMVSS requirements, missing "DOT" letters on both sidewalls. FMVSS 139 noncompliance.
Novel synthesis: 763 units combined; both found by internal review/development, not crashes; both production spans ~2.5 years; remedy asymmetry (software flash vs physical replacement, with same-tire replacement unavailable until June 1, 2027, after winter).

## Indian facts (sources: motorcycles.news summary of NHTSA report; NHTSA summary via ConsumerSun/RecallDesk)
- 171 Chief + 119 Chief Bobber = 290, MY2025-2026, analogue speedometer only.
- Chief built Jan 10, 2024-Jun 3, 2026; Bobber May 9, 2024-Aug 6, 2026.
- Gauge supplier Aumovio (Tlajomulco de Zuniga, Mexico), part 3287041; light permanently "off".
- Found Aug 7, 2026 analyzing data logs of a 2027 development bike; investigation Sep 3; noncompliance determined Nov 4; production switched ~Nov 9; reported Nov 10/11. 95 days anomaly-to-report.
- All 290 assumed to have fault (100%).
- Owner letters Dec 9, 2026-Jan 29, 2027 in waves; VIN searchable Nov 20; free gauge software update; 877-204-3697.
- Risk: unnoticed ABS fault can reduce stability, serious injury (Indian to NHTSA).
- No incident/injury count in sources found; disclose.

## Michelin facts (sources: Michelin owner letter Nov 20, 2026 via Costco PDF; Traction News Dec 8; NHTSA summary via checkrecalls)
- ~473 Pilot Alpin 5 SUV 235/55R19 105H XL, replacement only, not OE; typically Audi Q5 / Genesis GV70 / Hyundai Tucson; Canada not affected.
- Produced DOT week 1924 (May 2024) to 3526 (Sep 2026) = 120-week span, European plant (1FT, Bad Kreuznach per Tyrepress), no longer sold.
- Identified Oct 1, 2026 internal review (Tyrepress); no complaints/returns, no accidents/property damage (Traction News).
- Meets all other FMVSS requirements; missing DOT on either sidewall violates FMVSS 139 S5.5(a): DOT symbol = certification of conformance.
- NHTSA risk framing: missing DOT may lead to inappropriate applications, crash risk.
- Letters by Dec 26, 2026; free replacement incl mounting/balancing: X-Ice Snow+ now or updated Pilot Alpin 5 SUV available Jun 1, 2027; offer valid thru Dec 31, 2027; 1-888-971-3801.
- Identifiers: CAI 920905, MSPN 79576, plant 1FT, sequence 8F 080X, weeks 1924-3526.

## Original math
- Combined 763 units (290 + 473).
- 473 tires = 118 full sets of four + 1 tire (illustrative; sold as replacements, set composition unknown).
- Michelin span 120 weeks; Indian Chief span ~875 days (Jan 10 2024-Jun 3 2026).
- Discovery lag: Indian 95 days anomaly-to-report after ~2.5 years of production; Michelin ~29 months production before Oct 2026 identification.
- Remedy timing: winter tire same-model replacement Jun 1, 2027 = after the 2026-27 winter season the tire exists for; X-Ice alternative avoids wait.

## Counterargument
Not paperwork trivia: ABS telltale is the only signal of a disabled system; DOT symbol is the certification/resale/inspection signal and its absence can put a tire in wrong application. Recall system working as designed for noncompliance, cheap now vs harm later.

## Limitations
No Indian incident data in sources; Michelin counts approximate; no field failure rate for either (fault is present in all units, harm requires a second event: ABS fault on bike, misapplication of tire). Set math illustrative.

## Duplicate screen killed
Ford 26V782 CO (#1631/#1662/#1683), Ford 26V781 (#1657), Compass 26V772 (#1695), ProMaster EPS 26V621 (#1104/#1148), Palisade seat 26V160 (#933), DP26015 (#1639), DP26016 (#1659), FMVSS 213a (#1644), Nautilus labels 26V778 (#1677), Roadmap (#1688), H1 2026 estimates (multiple).

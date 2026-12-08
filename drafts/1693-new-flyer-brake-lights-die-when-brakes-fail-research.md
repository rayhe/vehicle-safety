# Research #1693 — New Flyer brake lights die exactly when the brakes start failing

**Slug:** `1693-new-flyer-brake-lights-die-when-brakes-fail`
**Journalist:** Mia Crumplezone (safety engineering — a line of code deleted a brake-light signal)
**Campaign:** NHTSA 26V763000, filed November 19, 2026
**Date researched:** 2026-12-08

## The story in one line
A 40-ton city bus can brake with no brake lights at all — but only in the exact scenario where its brakes are already failing.

## Verified facts
- **180 transit buses** recalled (2022–2027 XE40, 2025–2026 XE60, 2026 XN35, XE35, 2026–2027 XD40, XHE40, 2027 XDE40, XD60).
- **100% of the recalled population estimated to contain the defect** (per NHTSA record / Go Backs: "180 (100% estimated defective)").
- **Defect:** a programming error removed the rear brake-pressure transducer signal from the stop-lamp circuit. When the front brake-system reservoir is empty and the driver brakes on the rear service circuit only, the stop lamps do not illuminate.
- **Standard violated:** FMVSS No. 121, "Air Brake Systems" (49 CFR 571.121) — noncompliance recall.
- **Consequence (NHTSA's words):** "Brake lights that fail to illuminate can fail to indicate to other drivers that the bus is slowing down, increasing the risk of a crash."
- **Remedy:** free software update; owner letters expected mailed January 8, 2027. New Flyer customer service 1-800-241-2947.
- **Driver does get warnings about the underlying low-air condition:** low-air buzzer, dashboard low-air lamp, secondary-system pressure gauge reading zero (per Part 573 filing via ProntoCDL). The following driver gets nothing.
- **Fleet mix (per-model counts from the filing):** 70 XE60 battery-electric, 51 XE40 battery-electric, 35 XHE40 fuel-cell, 13 XD40 diesel, 3 XE35 battery-electric, 3 XDE40 hybrid, 3 XD60 diesel, 2 XN35 CNG. **159 of 180 (88%) are battery-electric or fuel-cell** — the newest zero-emission fleets carry this one.
- **Production window for some configurations:** built July 24–Aug 7, 2026 (per 77.today filing extract); population identified by installed programming, not by model/year alone.

## The angle (why this is new, not a census line)
- **Failure compounds failure.** The lights don't fail randomly. They fail precisely when the front air reservoir is empty — i.e., when the bus is already braking on its backup circuit, stopping longer, in the one moment following traffic most needs the warning. The warning system and the braking system fail together, by design of the same bug.
- **A software defect, not a part.** No cracked hose, no worn pad. A programming change deleted a transducer signal from the stop-lamp circuit. The bus's brain stopped telling its tail to light up.
- **New Flyer's second November recall.** Nine days earlier (Nov 10) New Flyer filed the Cummins L9 fuel-hose recall (1,182 buses in its own filing; 35,118 vehicles downstream, #1692). Same manufacturer, same month, two unrelated systems — hoses that leak fuel, lights that don't.
- **The buses are the future fleet.** 88% of the affected buses are battery-electric or hydrogen fuel-cell — the exact vehicles cities are buying to replace diesel. The defect lives in the newest iron, not the oldest.

## Kill test
- Genuinely newsworthy? Yes — a 40-ton passenger vehicle braking invisibly in traffic, caused by a single deleted software signal, with a 100% defect rate in the population.
- Novel angle? Yes — no prior Crash Report article on 26V763 (verified: zero queue hits; #1632 research flagged it as "uncovered, thin, no verified unit counts" — this run supplies the counts and the filing detail). The "failure compounds failure" framing is original.
- Actionable? Yes — transit fleet managers check VINs now, don't wait for the January 8 letter; riders can't check anything, which is itself the point.

## What to be careful about
- Do NOT claim crashes or injuries — none are reported in the filing. The risk is a rear-end crash, not a documented one.
- Do NOT call it a "brake failure" — the brakes still work on the rear circuit; it's the brake *lights* that fail. The distinction is the story.
- The 180 count is small; the story is the failure mode, not the body count. Say so.
- FMVSS 121 requires the stop lamps to activate on brake application; the filing frames this as noncompliance, not a safety-defect determination. Keep that framing.

## Primary sources (3+)
1. **NHTSA recalls API, campaign 26V763000** (verified live 2026-12-08) — defect, consequence, remedy, report date 19/11/2026. `https://api.nhtsa.gov/recalls/recallsByVehicle?make=New%20Flyer&model=XD40&modelYear=2027`
2. **FMVSS No. 121, 49 CFR 571.121** (Cornell LII, verified live 2026-12-08) — scope: "insure safe braking performance under normal and emergency conditions"; applies to trucks, buses, trailers with air brakes. `https://www.law.cornell.edu/cfr/text/49/571.121`
3. **ProntoCDL, "New Flyer Recalls 180 Transit Buses Over Brake-Light Software Error" (Dec 3, 2026)** — quotes the Part 573 filing: programming error removed the rear brake-pressure transducer signal; per-model population counts; driver low-air warnings; remedy details. `https://prontocdl.com/news/new-flyer-transit-bus-brake-light-recall-26v763-2026`
4. **NHTSA recalls database** (lookup / general reference). `https://www.nhtsa.gov/recalls`
5. Corroboration: fixes.com recall 26V763000 page (180 units, Nov 19 filing, Jan 8 letters); Go Backs recall page (100% estimated defective).

## Numbers to use in the article
- 180 buses; 100% defective; 8 configurations; model years 2022–2027
- 159 of 180 (88%) battery-electric or fuel-cell
- Filed Nov 19, 2026; letters Jan 8, 2027 (50 days later)
- Second New Flyer recall in 9 days (Nov 10 fuel hose, 35,118 vehicles — #1692)
- FMVSS 121; NHTSA campaign 26V763

## Suggested headline
"A 40-Ton Bus Can Brake With No Brake Lights. All It Takes Is One Empty Tank."
Kicker: "The Gap" or "Trend Watch"
Pull stat: **180 buses, 100% defective** / **88% zero-emission**

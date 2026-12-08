# Critic Panel — #1691: The Recall With No VINs Just Got 5,180 School Buses
**Journalist:** Mia Crumplezone | **Round:** 0 | **Date:** 2026-12-08 06:30 run

## Hard gates (regex/script = source of truth)
- Em dashes (literal): **0** (max 3) — PASS
- Banned phrases: **0** — PASS
- "The" sentence starters: **4.5%** (3 of 67 sentences; max 15%) — PASS
- CSS: `class="story"`, `../style.css`, no story-detail/story-content/story-page/story.css — PASS
- Sentence rhythm: variance **620.1** (>=200), short **5.6%** (<=15%), long **57.4%** (>=15%) — PASS
- Hero: real JPEG (FFD8), 1920x1280, hash fff7569f, `?v=fff7569f` on img + og:image + twitter:image (3 refs) — PASS
- Word count: 1,268 prose words (excl. references)

## Math verification (all recomputed from NHTSA Part 573 filings + Motoring Chronicle)
- Handoff scorecard: 5,180 / 14,238 = 36.38% → "36.4%" ✓; 14,238 - 5,180 = 9,058; 9,058 / 14,238 = 63.62% → "63.6%" ✓
- Defect estimates: 0.1% of 4,981 = 4.98 → "about five buses" ✓; 0.1% of 14,238 = 14.24 → "about 14" ✓; 9 known bad / 14.24 = 63.2% → "roughly two-thirds" (research file) ✓
- Model split: Vision 4,601 / 4,981 = 92.4%; All American 380 / 4,981 = 7.6% ✓
- Model years: 2026 3,463 / 4,981 = 69.5%; 2027 1,518 / 4,981 = 30.5% ✓
- Powertrain: diesel 1,865 / 4,981 = 37.4%; spark 2,668 / 4,981 = 53.6%; electric 448 / 4,981 = 9.0%; 448 / 4,981 = 8.99% → "nearly one in eleven" ✓
- Timeline: Dec 10, 2025 → Nov 11, 2026 = 336 days ✓; Dec 10, 2025 → Aug 18, 2026 = 251 days ✓; Nov 13 → Nov 20 = 7 days ✓; Nov 18 → Nov 20 = 2 days ✓; Jan 16 → Dec 10, 2025 = 328 days ✓; Nov 20 → Jan 19, 2027 = 60 days ✓; Sep 24 → Nov 4 = 41 days → "six weeks" ✓
- Part 573 vehicle-group counts sum to 4,981 (46+1,076+1,851+181+41+268+129+512+6+765+96+10) ✓; diesel groups sum 1,865, spark 2,668, electric 448 ✓

## 1. General Editor — 8.8
Structure is the investigation format done right: sequel lede with the two-day flip, pull stat, the fastener mechanics, the chronology, the scorecard, the unexplained gap, the VIN trap, action, counterargument, limitations. The pull stat (36.4%) adds a second hook instead of duplicating the headline number. Deductions: 1,268 words is long for the site's punchy norm and the "What to do" paragraph packs five distinct actions into one block, which asks a lot of a skimming reader. Neither blocks.

## 2. Voice Coach — 8.8
Unmistakably Mia: the swaging mechanics, the six inspection dots, "the safety net for a 13,200-pound steer axle is a person looking at dots," the 150-millisecond-style engineering opener in the lede. Rhythm passes with a huge margin (variance 620.1). Zero banned phrases, zero em dashes, 4.5% The-starters. Deductions: long-sentence share is 57.4%, so the mechanics and scorecard paragraphs are dense; and "That is the good news, and it is also the reason this story is about process instead of bodies" is a slightly soft pivot that lands lighter than the math deserves.

## 3. Ethics Reviewer — 9.0
There are no victims to exploit (none exist in either filing) and the article says so plainly instead of inventing jeopardy. Children are discussed as passengers whose safety depends on adult process, not as sympathy props. The advocacy stance (ask the district, report the defect) is proportionate to a recall-stage story. No gore, no moralizing about bus drivers or districts, no self-congratulation about the site's own prior story beyond the dated research-file fact.

## 4. Social / Shareability — 8.8
Headline carries both hooks (no VINs + 5,180 school buses), so it survives being shared without the article. "A person looking at dots" is the quotable line; the two-day flip is the water-cooler fact. Deduction: the headline is long for a social card, and the pull stat (36.4%) needs its label to land, since the number alone means nothing out of context.

## 5. Legal Accuracy — 8.9
Every count, date, and remedy characterization traces to the NHTSA Part 573 filings (26V768 verified primary PDF, 26E078) or Motoring Chronicle's full filing read. The "no vehicle recall from the other three" claim is dated December 8 and grounded in an NHTSA recalls API check plus the November heavy-duty recall review. The VIN-search limitation is attributed to Motoring Chronicle's reporting, not stated as the article's own test. No invented citations; all seven reference links are real pages verified in research. Deduction: the "only Blue Bird" claim leans on a trade-press monthly review rather than a primary source, and the article is honest about that only in the research file, not in the text.

## 6. Research Rigor — 9.0
Five original calculations (handoff scorecard, two-day flip, 251-day gap, 336-day fix-to-filing gap, degradation test), each recomputed and verified above. Kill test documented in the research file: fifteen candidate angles killed as already covered or stale. Limitations are honest about the unexplained date gap, the estimate-vs-measured defect rate, the unconfirmed inventory explanation, and the missing 26V767 internal recall number. Counterargument is stated at full strength and partly concedes (the system worked, slowly; the truck makers may be handling it through serial-number lists). Deductions: the "other three haven't filed" claim rests on an API check plus one trade review rather than an exhaustive NHTSA docket search, and the 251-day gap's likely explanation is flagged but unconfirmed.

## 7. Data Presentation — 8.8
Numbers are consistent throughout: pull stat matches the scorecard, 36.4% and 63.6% sum to 100%, the 0.1% estimates are explicitly framed as manufacturer estimates rather than measured rates, and the per-bus defect figure is labeled "about five." Deduction: no table; the five key ratios (36.4%, 63.6%, 0.1%, 5 of 4,981, 9 of 14) appear in different paragraphs, so a reader cannot verify them side by side the way a census table allows.

## Verdict
| Critic | Score |
|---|---|
| General Editor | 8.8 |
| Voice Coach | 8.8 |
| Ethics Reviewer | 9.0 |
| Social / Shareability | 8.8 |
| Legal Accuracy | 8.9 |
| Research Rigor | 9.0 |
| Data Presentation | 8.8 |
| **Average** | **8.87** |

**7/7 critics >= 8.5. All hard gates pass. VERDICT: SHIP (round 0).**
Polish nits (long article, dense long-sentence share, no side-by-side table for the ratios, "only Blue Bird" sourcing) noted above; none blocks shipment and none is revised in this round, consistent with round-0 ship practice.

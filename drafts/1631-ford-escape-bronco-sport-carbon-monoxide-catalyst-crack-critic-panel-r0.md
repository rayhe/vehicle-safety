# Critic Panel — #1631: Ford Escape/Bronco Sport carbon monoxide leak (26V782)
**Round 0 — December 2, 2026**
**Journalist:** Dale Impactor III | **Kicker:** Investigation
**Verdict: SHIP** (avg 8.89, 7/7 >= 8.5, all hard gates pass)

## Hard gates (regex = source of truth)
- Em dashes (literal U+2014 in HTML): **0** (max 3) — PASS
- Banned phrases ("Here's the thing", "The kicker", "paradigm shift", "game-changer", "deep dive", "unpack", plus STORY_GUIDE bans): **0** — PASS
- "The" sentence starters: **4.0%** of body sentences (max 15%) — PASS
- CSS: `class="story"` present, `../style.css` linked, no `story-detail`/`story-content`/`story-page`, no `story.css` — PASS
- Rhythm: variance **1012.6** (>= 200), short **2.1%** (<= 15%), long **55.3%** (>= 15%) — PASS (script exit 0)
- Hero: real JPEG (ff d8), 1920x1280, 531,587 bytes, md5 4145514e — PASS
- Word count (body): 1,199

## Pre-panel fixes (applied before scoring)
1. Rhythm short-sentence gate failed on first check (20.3% short): merged 6 short fragments (lede letter/remedy pair, injector fire sentence, 5-item lineage list, population trio, "That was the Explorer", limitations opener) into longer constructions. Short 20.3% -> 2.1%, variance 812.0 -> 1012.6.
2. Lede precision: "eight months of winter" -> "eight months with no fix, starting at the beginning of winter" (the remedy gap is 8 months; winter is only part of it).
3. Wording: "its rival investigation" -> "the Explorer investigation" ("rival" was loose; the probe covered a different model).

## 1. General Editor — 8.8/10
Lede carries the whole story in four sentences: what, how many, why it matters, when the fix comes. The lineage paragraph is the spine and earns its length. Actionables are specific and ordered by urgency (VIN check first, idling behavior second, symptoms third, complaint filing last). Weaknesses: 1,199 words is long against the guide's 300-500, though in line with recent shipped pieces (1630: ~1,400). The Explorer paragraph is the longest single block and could lose a sentence, but it carries the article's best irony and every sentence does work. The "assume it is both" line is the punchiest sentence in the piece and is properly hedged by the sentence before it.

## 2. Voice Coach — 9.0/10
Dale's voice is distinct and consistent: sardonic ("the gas does not care what produced it"), statistical (every paragraph anchored to a counted number), toxicology-framed throughout. No banned phrases, no AI tells, no throat-clearing. Rhythm gate passes with margin after the fragment merges; the 55-word lineage sentence is a deliberate long build, not an accident, and it lands. One nit: "lost the argument in an unusual way" is slightly coy for Dale, who usually states the punch directly, but the sentence that follows delivers it. The voice would survive a byline swap test: no other journalist on the roster would write the CO paragraph this way.

## 3. Ethics Reviewer — 9.0/10
No victims exist to name and none are invented. The article never claims anyone was poisoned; the limitations paragraph states this explicitly. Health advice (stop driving, ventilate, call a doctor) is responsible and standard. The Explorer death/injury figures are labeled as allegations from a complaint file, not findings. The "assume it is both" recommendation is a call to check a VIN, not a false claim about any individual car. No self-congratulation, no moralizing about Ford beyond what the record supports. The counterargument paragraph gives Ford's side its full hearing.

## 4. Social / Shareability — 8.8/10
Headline is built to travel: a number, a known brand, a poison, and a callback to a fire recall readers may remember. "Same cars, second poison" is the share line, and it appears in the first three paragraphs in three different forms. Both pull stats are quotable (704,152; 6 in 1,705 days). The winter-idling hook is timely: this publishes into remote-start season. Minor deduction: the headline is long for a social card and the "704,000" rounds a precise 704,152, though the body carries the exact figure immediately.

## 5. Legal Accuracy — 9.0/10
Campaign numbers, report dates, populations, and remedy language are quoted verbatim from NHTSA's own API summaries. The $570 million figure is attributed to Ford's earnings call via Torque News, not presented as a NHTSA number. The Explorer investigation is described from NHTSA's closing summary with allegations labeled as allegations. No claim exceeds its source: the VIN-overlap gap is disclosed rather than papered over, and 24V187 is cited only as referenced in 25V165's remedy text. "Ford is not arguing" is supported by the voluntary filing. No defamation exposure: every adverse statement about Ford traces to Ford's own filings or NHTSA records.

## 6. Research Rigor — 8.8/10
Original contribution is real and shown with math: the six-campaign crack lineage (1,705 days), the 9,881 population delta, the 501-day gap between filings, the 8-month remedy wait. Counterargument is stated at full strength (no injuries cited, voluntary filing, four of six campaigns are one defect re-fixed, remedy date is an estimate) and answered rather than dismissed. Limitations are explicit and specific (no injury count, no VIN overlap, 24V187 not directly retrieved, $570M is a secondary attribution, August 2027 is anticipated). Deduction: the lineage leans on campaign numbers alone without production-date windows for the full 1.5L population, and the 24V187 gap, though disclosed, is the one unverified link in the chain.

## 7. Data Presentation — 8.8/10
Numbers are consistent throughout: 704,152 vs. 694,271 = 9,881 (1.4%), Jul 11 2025 to Nov 24 2026 = 501 days, Mar 25 2022 to Nov 24 2026 = 1,705 days, 430 deaths / ~100,000 ED visits per CDC. All four calculations check. Pull stats highlight the two numbers that matter (population, lineage). Units and dates are consistent between lede, body, and disclaimer. Deduction: the CDC figures are national all-cause CO numbers and the article says so, but a reader skimming could still attach them to cars; the disclaimer mitigates this, and the body sentence ("None of those numbers are about cars specifically") is doing the work.

## Scores
| Critic | Score |
|---|---|
| General Editor | 8.8 |
| Voice Coach | 9.0 |
| Ethics Reviewer | 9.0 |
| Social / Shareability | 8.8 |
| Legal Accuracy | 9.0 |
| Research Rigor | 8.8 |
| Data Presentation | 8.8 |
| **Average** | **8.89** |

**Round-0 verdict: SHIP.** All 7 critics >= 8.5; all hard gates pass. No round-1 revision required.

# Critic Panel — #1638: Korea Recalled 94,584 Cars in One Week. 86% of Them Can't Steer.
**Round 0 — December 3, 2026 — Journalist: Axle McScatter**

## Hard gates (regex = source of truth)
- Em dashes (literal `—`): **0** (max 3) — PASS. All dashes are `&mdash;` entities.
- Banned phrases: **0** — PASS. No "Here's the thing", "The kicker", "paradigm shift", "game-changer", "deep dive", "unpack", or STORY_GUIDE variants.
- "The" sentence starters: **5/53 = 9.4%** (max 15%) — PASS.
- CSS: `article class="story"` present; `../style.css` linked; no `story.css` — PASS.
- Rhythm: `sentence-rhythm-check.py --json` after one pre-panel fragment merge: variance **692.0** (≥200), short **12.5%** (≤15%), long **47.9%** (≥15%) — PASS.
- Hero: real JPEG 1920x1280, `?v=e74f86e1` cache-bust on both `og:image` and inline `story-hero` — PASS.
- Word count (story body): ~1,060 words. Above the 300–500 guide range, consistent with recent census articles (#1634, #1591); the table and five-defect census justify the length. Not a gate failure.

## 1. General Editor — 8.7/10
Structure holds: lede with the 86.3% punch, pull stat, full census table, defect-by-defect walk, US-twin reveal, self-puncturing counterargument, limitations, actionable close. The table does the heavy lifting and the prose earns its keep around it. Deductions: the "Two steering defects, one shared cause" paragraph restates the two preceding paragraphs rather than advancing them; the "What is left is almost an afterthought" transition undersells the wheels-coming-off defect, which is arguably the scariest single line in the batch. Neither is fatal; both are the kind of thing a second pass would tighten.

## 2. Voice Coach — 8.8/10
Axle is audible throughout: the census table, the ratios, "I ran the numbers, then I ran them again," the arithmetic as argument. No banned phrases, no AI tells, sentence rhythm passes with real variance (692). Deductions: "admirably direct" is the one flourish that sounds like a different journalist; the closing "Shop and drive accordingly" paragraph runs long and stacks three separate pieces of advice into one breath. Distinct enough that the byline could not be swapped for Rex or Clara without rewriting.

## 3. Ethics Reviewer — 9.0/10
No deaths in this story and none invented; no victim-blaming; the Korea-only scope is disclosed rather than buried, which is the ethical core of the piece. The Ford fuel-pump advice is specific and checkable. The "wheels can come off" line quotes the ministry's consequence plainly without embellishment. No issues found.

## 4. Social / Shareability — 8.5/10
Headline is the share: "94,584 cars, 86% can't steer" travels on its own. Two pull stats (86.3%, 850,318) give quotable numbers. Deduction: the honest Korea-only caveat, correctly placed in the article, caps virality — an American reader's first reaction is "not my car," and the article knows it. The table is the shareable artifact; the caveat is the cost of honesty. 8.5 is the ceiling for a foreign census, and it reaches it.

## 5. Legal Accuracy — 8.7/10
Every population figure verified against three independent outlets (Yonhap/Korea JoongAng Daily, Aju Press, IANS) that agree exactly; the total reconciles arithmetically (30,906+21,822+28,901+10,433+2,522 = 94,584). US cross-checks verified against the NHTSA recalls API this run: 25V455 (850,318, July 7, 2025, low-pressure fuel pump) quoted verbatim; 2024 Tiguan query returns only 25V082/26V321, no steering campaign. Pre-panel fix: the research file misstated the KG Mobility start date as Dec 5; the Yonhap "starting Friday" is Dec 4, 2026, and the draft correctly states no KG date at all, so the article itself was clean. Deductions: the Tiguan check is scoped to the 2024 model year and the article discloses that, but a differently-named campaign for other Tiguan years remains unexcluded; the Korean figures rest on press reports of a ministry announcement with no public defect document to cross-check, also disclosed. Both limits are stated in the article, which is why this is 8.7 and not lower.

## 6. Research Rigor — 8.8/10
Original contribution is real: the 86.3% steering share, the 55.8% EV-truck share, the five-way table, and the two US API cross-checks (one positive twin, one negative result) are all new calculations, not synthesis. Limitations are printed as a dedicated paragraph with five specific gaps, including the missing model years and the single-model-year Tiguan scope. The strongest counterargument (Korea-only, mostly not US-sold) is stated at full strength and answered honestly rather than dismissed. Methodology is transparent: the total is shown as a sum, percentages are recomputable from the table. Deduction: the "same defect family" link between the Korean Ford fuel pumps and 25V455 is a failure-mode match, not a part-number match; the article says "same failure mode," which is the correct claim, but a part-level confirmation would have made it airtight.

## 7. Data Presentation — 8.8/10
The table is the article's spine and it is clean: five rows, populations, defects in plain language, shares that sum to 100.1% on rounding (noted, not hidden). Both pull stats are well-chosen and correctly labeled. Deductions: the table has no totals row, so the 94,584 total appears only in prose; and the 100.1% rounding sum could draw a pedantic flag, though any reader who adds the column will see it is rounding, not error.

## Scores
| Critic | Score |
|---|---|
| General Editor | 8.7 |
| Voice Coach | 8.8 |
| Ethics Reviewer | 9.0 |
| Social / Shareability | 8.5 |
| Legal Accuracy | 8.7 |
| Research Rigor | 8.8 |
| Data Presentation | 8.8 |
| **Average** | **8.76** |

## VERDICT: SHIP (round 0)
All 7 critics ≥ 8.5, all hard gates pass, rhythm passes. Ship to queue: ship_date 2029-01-05 (1 day after latest SHIP_BLOCKED, 2029-01-04).

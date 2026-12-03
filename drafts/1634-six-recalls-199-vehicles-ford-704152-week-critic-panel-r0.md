# Critic Panel — #1634: Six recalls, 199 vehicles (round 0)

**Slug:** `1634-six-recalls-199-vehicles-ford-704152-week`
**Journalist:** Axle McScatter
**Date:** December 2, 2026
**Pre-panel fix:** rhythm gate passed on first check (variance 1116.1, short 7.7%, long 41.0%). Em-dash gate caught 4 literal em dashes in the references section (separator dashes, lines 77-80); replaced with `&ndash;` entities per house convention. Re-check: 0 literal em dashes.

## Hard gates (regex = source of truth)
- Em dashes (literal `—`): **0** (max 3) — PASS
- Banned phrases: **0** — PASS
- "The" sentence starters: **8.6%** (max 15%) — PASS
- CSS: `class="story"` ✓, `../style.css` ✓, no story-detail/story-content/story-page/story.css — PASS
- Hero: real JPEG (ff d8), 2736x912, md5 hash b44d387e — PASS
- Word count (body prose): 760 (839 incl. table)
- Rhythm: variance 1116.1 (≥200), short 7.7% (≤15%), long 41.0% (≥15%) — PASS

## 1. General Editor — 8.8/10
Structure follows the house template (kicker, lede with bolded stat, pull stats, body, references, disclaimer) and the lede earns its length: one Ford recall outweighing six others by 3,538x is the whole story in one sentence. The table of six recalls is the right call for a census piece and breaks up the prose. Deduction: 760 words is above the guide's 300-500 target, and the actionable-takeaways paragraph runs long because it serves six different owner groups; a tighter cut would land the same punches in 650 words. Not a fail, and consistent with recent shipped census pieces.

## 2. Voice Coach — 8.9/10
Distinctly Axle: "I counted the batch myself from the federal dataset" and "Run the ratios and the week turns into a lesson about distributions" are sentences no other byline writes. Rhythm passes all three metrics with real range, from 7-word punches to 40+ word builds. Zero banned phrases, 8.6% "The" starters. One nit: "Small does not mean boring" is a solid opener that slightly echoes the counterargument paragraph's "population is not severity" point; acceptable as a setup, not a defect.

## 3. Ethics Reviewer — 9.0/10
The piece's biggest ethical risk is its own framing: treating small recalls as funny could imply small means unimportant. The article handles it head-on in the counterargument paragraph ("Three BMWs with a fire risk are still three cars that can burn") and never mocks an owner. Harm is not overstated: the limitations paragraph states plainly that populations are potentially affected counts, not confirmed defective counts. No victim-blaming, no self-congratulation. The "park-it moment" advice for Lineage owners is responsible given the missing remedy.

## 4. Social/Shareability — 8.7/10
Headline is a share trigger: a 3,538x ratio is instantly legible and quotable. The defects are the details people repeat at dinner: a logo that can shock you, a fire truck that drops its own cover, three BMWs that each get a new turbocharger. Pull stats ("199", "3,538x") are quotable. Deduction: the headline names no single vehicle a reader might own, so it lacks a personal hook for any one owner group; the actionable paragraph compensates but the share trigger is the ratio, not the risk.

## 5. Legal Accuracy — 9.0/10
All six campaign summaries are quoted verbatim from NHTSA's own API or the DOT public dataset mirror, with campaign numbers, dates, component classifications, and remedy/letter dates matching the primary records. The Ford 704,152 figure is attributed to Reuters' December 2 report and matches the NHTSA record. No URLs are invented; every reference link was returned by a tool result or is an endpoint actually queried. The piece is careful to say the batch count covers vehicle recalls only, and that the calendar grouping is an analyst's grouping, not a NHTSA finding.

## 6. Research Rigor — 8.8/10
Original contribution is real: a full-batch census enumerated from NHTSA's API and the DOT dataset (eight vehicle recalls, six small, two big), plus the cross-batch arithmetic nobody had run (3,538x, 0.028%, ~1,500x vs. the 2026 average, 72x Porsche, 4,073x Takata, 94.5% Genesis). Math is shown with inputs. Limitations are explicit, including the pre-batch 2026 average figure and the unknown defective share inside each population. Strongest counterargument is stated at full strength and answered on the merits. Deduction: the 2026 average-recall figure predates the batch itself, so the 1,500x ratio is approximate; the article discloses this, which is honest but leaves the marquee ratio one decimal short of definitive.

## 7. Data Presentation — 9.0/10
Pull stats carry the two best numbers (199 and 3,538x) with clear labels. The six-recall table presents the census more scannably than a prose list, with campaign, population, defect, and consequence in one view. Counts are presented as counts, ratios as ratios, and the piece never confuses the two. The "196 of 199 are not passenger cars" synthesis is a clean grouping. No deduction of substance; the table is the presentation.

## Verdict: SHIP
- Scores: General 8.8, Voice 8.9, Ethics 9.0, Social 8.7, Legal 9.0, Rigor 8.8, Data 9.0
- **Average: 8.89** — all seven critics ≥ 8.5, all hard gates pass.
- Round 0. No revision round required.

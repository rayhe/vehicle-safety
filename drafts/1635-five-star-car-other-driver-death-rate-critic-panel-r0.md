# Critic Panel — #1635: Five-star car, other-driver death rate (round 0)

**Slug:** `1635-five-star-car-other-driver-death-rate`
**Journalist:** Rex Driverton
**Date:** December 2, 2026
**Pre-panel fix:** rhythm gate failed on first check (short sentences 16.9% vs ≤15% max). Merged two fragment pairs in the counterargument paragraph ("The finding is a tradeoff, not a scandal" + "But the tradeoff is the point"; "Size is not destiny" + following sentence). Re-check: variance 488.3, short 14.0%, long 45.6% — PASS. Em-dash gate: 0 literal em dashes on first check (title uses `&mdash;` entity, ranges use `&ndash;`).

## Hard gates (regex = source of truth)
- Em dashes (literal `—`): **0** (max 3) — PASS
- Banned phrases: **0** — PASS (checked: "Here's the thing", "The kicker", "paradigm shift", "game-changer", "deep dive", "unpack", "Let's be clear", "Make no mistake", "And it's not even close", "The numbers don't lie")
- "The" sentence starters: **7.8%** (5 of 64 body sentences, max 15%) — PASS
- CSS: `class="story"` ✓, `../style.css` ✓, no story-detail/story-content/story-page/story.css — PASS
- Hero: real JPEG (ff d8), 1920x1280, md5 hash 247eda22 — PASS
- Word count (body prose): 1,085 (1,169 incl. table)
- Rhythm: variance 488.3 (≥200), short 14.0% (≤15%), long 45.6% (≥15%) — PASS

## 1. General Editor — 8.6/10
Structure follows the house template (kicker, lede with bolded stat, two pull stats, body, full 11-row table, references, disclaimer) and the lede earns its length: the Atlas 5-vs-94 pair is the whole story in one sentence. The table is the right call for a shortlist piece and breaks up the prose. Deduction: 1,085 words of prose is more than double the guide's 300–500 target and well above #1634's 760. The piece earns most of it — two datasets, a counterargument, limitations — but the star-gap paragraph and the FARS paragraph both restate the setup once too often, and a tighter cut would land the same punches in ~900 words. Not a fail, and consistent with recent shipped long-form pieces.

## 2. Voice Coach — 8.9/10
Distinctly Rex: "A car can be a fortress and a battering ram in the same crash, and the ratings only ever measured the fortress" and "Whatever drives the other-driver number, it is not the badge on the grille" are sentences no other byline writes. Rhythm passes all three metrics with real range, from 4-word punches to 37-word builds. Zero banned phrases, 7.8% "The" starters. One nit: "Five stars, top marks in four crash tests, and nearly nineteen times deadlier to the other guy than to you" slightly overlaps the lede's bolded sentence it follows; acceptable as a drumbeat, not a defect.

## 3. Ethics Reviewer — 9.0/10
The piece's biggest ethical risk is its own framing: treating a high other-driver death rate as a mark against a car could read as shaming buyers of large vehicles. The article handles it head-on in the counterargument paragraph (mass is physics, buyers should protect their own family first) and never mocks an owner or a nameplate. Harm is not overstated: the limitations paragraph states plainly that other-driver rates reflect who a car hits and where, not just mass. No victim-blaming, no self-congratulation. The Atlas is criticized as a data point, not as a moral failure.

## 4. Social/Shareability — 8.8/10
Headline is a share trigger: two numbers, 5 and 94, in one sentence, instantly legible and quotable. Pull stats ("94", "35%") are quotable. The table is the detail people screenshot. Deduction: the headline names no vehicle a reader might own except by reading on (Atlas appears in the lede, not the headline), so the personal hook arrives one sentence late; the actionable paragraph compensates but the share trigger is the ratio, not the risk to your own car.

## 5. Legal Accuracy — 9.0/10
All Nomberg figures match the published report and the December 2 EIN Presswire release: 188 versions, 126 below-average own-driver, 38 above-average other-driver, 4 equal, 35% category disagreement, 81 five-star versions at 35%/33%, 17 four-star at 35%/47%, side-test Good 22 / Poor 7 splits, midsize spread 15–116, the full 11-vehicle table with model years and both rates, HLDI 46%/21% pickup figures, and the Tesla Model 3/Y exclusion note. The NHTSA 250-pound comparison caveat and the IIHS 12% small-overlap finding are attributed to the report. No URLs are invented; every reference link was returned by a tool result or is an endpoint actually queried. The piece is careful to say IIHS and FARS rates use different denominators and are not interchangeable.

## 6. Research Rigor — 8.9/10
Original contribution is real: the FARS 2014–2023 cross-check (337 models, median rate 0.54) reproduces the shortlist's IIHS ordering with small reshuffles, and the Camry/Malibu disagreement (IIHS 15 vs 116 collapsing to 2.03 vs 2.03 in pooled FARS) is a genuine finding about model-year windows, not a reprint. Derived math is shown with inputs (18.8x, 77% above average, 33%, 0-point star gap, 7.7x, 46% down / 21% up). Limitations are explicit, including the plaintiff-firm provenance of the source and the denominator mismatch. Strongest counterargument is stated at full strength and answered on the merits. Deduction: the FARS cross-check covers only 8 of the 11 shortlist models (the file has no separate 2WD/4WD Atlas or Highlander splits), so the 2WD-vs-4WD Atlas puzzle cannot be cross-checked the same way, and the article discloses the limit only implicitly.

## 7. Data Presentation — 8.8/10
Pull stats carry the two best numbers (94 and 35%) with clear labels. The 11-row table presents the shortlist more scannably than a prose list, with vehicle, model years, and both death rates in one view. Counts are presented as counts, ratios as ratios, and the piece never confuses the two. The "18.8x" and "7.7x" derived ratios are labeled as computed. Deduction: the table has no average reference row (37 own-driver, 53 other-driver), so a reader who skips the prose has no baseline for judging the table's numbers; the averages live only in the pull-stat label and body text.

## Verdict: SHIP
- Scores: General 8.6, Voice 8.9, Ethics 9.0, Social 8.8, Legal 9.0, Rigor 8.9, Data 8.8
- **Average: 8.86** — all seven critics ≥ 8.5, all hard gates pass.
- Round 0. No revision round required.

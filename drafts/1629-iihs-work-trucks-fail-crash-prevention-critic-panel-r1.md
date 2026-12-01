# Critic Panel — #1629: IIHS work trucks fail crash prevention (Oct 8, 2026)
**Round:** 1 | **Date:** December 1, 2026 | **Journalist:** Clara Rollover | **Kicker:** The Gap

## Hard gates (regex/script = source of truth, re-run after round-0 fixes)

| Gate | Result | Status |
|---|---|---|
| Em dashes (`grep -o '—'`) | 0 (max 3) | PASS |
| Banned phrases | 0 | PASS |
| "The" sentence starters | 4.9% (max 15%) | PASS |
| CSS class `story`, link `../style.css` | true / true, no `story.css` | PASS |
| Sentence rhythm | variance 1256.9 (≥200), short 11.3% (≤15%), long 58.5% (≥15%) | PASS |
| Hero image | real JPEG 1920x1280, md5 5cdcd145 | PASS |
| Word count | 1393 (story-body) | — |

## Round-0 fixes applied (verified in the HTML)
1. Ratings paragraph now reads "Two rated Marginal: the Rivian RCV-Delivery 500 van and the Ram 3500 pickup." The Ram 3500 is no longer mislabeled as a van. Counts re-verified against the IIHS table: Good 1 (Sprinter), Acceptable 1 (BrightDrop), Marginal 2 (Rivian, Ram 3500), Poor 7 (Express, Savana, Transit, ProMaster, Silverado 3500HD, Sierra 3500HD, F-350) = 11.
2. Pedestrian paragraph now reads "Best result any Class 3 pickup could manage was an Acceptable." GVWR no longer conflated with curb weight.

## 1. General Editor — 8.6/10
Unchanged from round 0. Lede, arc, pull stats, and action close all hold. Length (1,393 words) remains the deduction: nearly three times house style, and the ratings paragraph is still a wall of model names. The Harkey paragraph still restates the FMVSS point. None of that is a ship-blocker at this bar, and the fixes did not disturb the structure.

## 2. Voice Coach — 8.8/10
Unchanged from round 0. Distinctly Clara, rhythm passes on all three metrics, no banned phrases, zero em dashes. The two fixes are invisible to voice: both read as Clara sentences.

## 3. Ethics Reviewer — 9.0/10
Unchanged from round 0. No victims exploited, counterargument full-strength, BrightDrop caveat honest, headline supported by the test results.

## 4. Social/Shareability — 8.6/10
Unchanged from round 0. Headline and lede quotable, pull stats screenshot-ready, regulatory hook carries the niche audience.

## 5. Legal Accuracy — 8.8/10
Up from 8.5. Both round-0 wording errors are fixed and verified in the HTML: the Marginal pair is correctly split between van and pickup, and the Class 3 phrasing no longer conflates GVWR with curb weight. FMVSS 127 scope, NPRM delay, Harkey quote, and the 26V718 tie-in were already verified and are untouched.

## 6. Research Rigor — 8.7/10
Unchanged from round 0. Four original calculations stand (Poor share, pickup zero-Good, KE math, one-pound mandate gap); limitations explicit; counterargument full-strength. Residual deductions (approximate curb weight for KE math, single trade outlet for BrightDrop production end, IIHS release cited via reprints) are recorded in the research file and the article's limitations paragraph.

## 7. Data Presentation — 8.8/10
Up from 8.4. The Marginal error is fixed and the full ratings count re-verified: 1 Good, 1 Acceptable, 2 Marginal, 7 Poor in vehicle-to-vehicle, summing to eleven. Pedestrian counts re-verified: 2 Good, 3 Acceptable, 4 Marginal, 2 Poor, summing to eleven. Pull stats and inline arithmetic (63.6% Poor, 30-year-old design, 585 kJ vs 293 kJ) all check out against the cited sources.

## Verdict: SHIP
**Average: 8.76/10 — 7/7 critics ≥ 8.5, all hard gates pass.**
Round-1 ship. No further revision round required.

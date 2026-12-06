# Critic Panel — #1666: Traffic Is Still the Leading Killer of Cops. The Deaths Moved From the Shoulder Into the Patrol Car.

**Slug:** `1666-officer-traffic-deaths-collisions-not-struck-by`
**Journalist:** Rex Driverton
**Round:** 0
**Date:** 2026-12-06

## Hard gates (regex / file checks — source of truth)
- **Em dashes (literal `—` in file):** 0 (max 3). All three initial occurrences were in meta/og descriptions and the pull-label; reworded to 0.
- **Banned phrases:** 0 ("Here's the thing", "The kicker", "paradigm shift", "game-changer", "deep dive", "unpack", "Let's be clear", "Make no mistake", "And it's not even close", "The numbers don't lie", "Here's where it gets interesting" — all 0).
- **"The" sentence starters:** 2 of 57 sentences, 3.5% (max 15%).
- **CSS class check:** `class="story"` present; no `story-detail`/`story-content`/`story-page`; links `../style.css`, no `story.css`.
- **Hero image:** real JPEG (FFD8), 2352x1008, 385,707 bytes, md5 `7c8effa5`, `?v=7c8effa5` on img src and og:image.
- **Sentence rhythm** (`sentence-rhythm-check.py --json`): PASS — variance 405.3 (target ≥200), short 13.7% (≤15%), long 39.2% (≥15%).
- **Word count:** 897 prose words in `<p>` tags (article element 1,055 incl. references); in line with #1665 (905 prose words).

## 1. General Editor — 8.5/10
Lede opens on Detective Smith's Thanksgiving-morning death, then pivots to the count that closed the day before — a clean cold open with a built-in reason to keep reading. Structure is textbook Crash Report: lede, pull stat, decomposition, mechanism arithmetic, counterargument, limitations, action. One nit: the final action paragraph runs four takeaways into a single long paragraph; splitting it would breathe better, but it reads as a deliberate closing rush rather than a defect. Length is above the 300–500-word guide, but matches the previous article's 905 words and the subject (a sequel with a decomposition) needs the room.

## 2. Voice Coach — 8.5/10
Rex is audible throughout: deadpan body-count arithmetic ("39 of the 91 dead, more than guns"), the paradox-first framing ("the shape is not what anyone who read that first piece would have guessed"), the closing "flying blind" callback to #1398. No banned phrases, no AI tells. Rhythm script passes all three metrics. Nits: "Some arithmetic makes the mechanism plain" is the flattest transition in the piece, and "Read the activity split and the picture gets sharper" does the same job better two paragraphs earlier. Voice is distinct and consistent; it would not survive a byline swap to Mia or Axle.

## 3. Ethics Reviewer — 9.0/10
Only one officer is named — Detective Alan Smith, publicly identified by his own agency (PBSO) via WPBF/CBS12 — and his death is handled without graphic detail. No non-traffic deaths are imported into the traffic count. The "40th death" figure is explicitly labeled as arithmetic, not a Memorial Fund statement. Preliminary status is stated twice (lede context and limitations). The piece does not use the dead to score points against the enforcement plan; the policy ask is directed at NHTSA's own metrics, not at the officers.

## 4. Social / Shareability — 8.5/10
The 186% pull stat is the share trigger, and the headline's "moved from the shoulder into the patrol car" is a quotable frame that survives cropping. The Thanksgiving hook (a detective killed the morning after the count closed) gives it a news peg beyond the quarterly report. Headline is long but scans as two clean clauses. Minor: the article's most surprising line — "seven of those collisions were head-on crashes that were not the officer's fault" — sits mid-paragraph rather than in the lede; a social pull-quote would have to dig for it.

## 5. Legal Accuracy — 9.0/10
Every number traces to a primary source verified first-hand on Dec 6: the NLEOMF/NHTSA Q3 report PDF (read directly, all decomposition figures confirmed), the NLEOMF preliminary fatalities page (all four Nov 25 figures confirmed exactly: 104→91, 42→31, 29→39, 33→21), NSC's Thanksgiving estimate, and WPBF for Smith's identification. No statutes or case law are invoked, so there is nothing to misstate. The Q3 report's typo'd header ("up by 62% in Second Quarter") is correctly not quoted. The different-window warning (Q3 vs Nov 25) is stated, not elided.

## 6. Research Rigor — 9.0/10
Original contribution is computed, not quoted: the collision share shift (33% → 59% of officer traffic deaths), the regional concentration (25 of 34, 74%, in Regions 4 + 6), and the exposure-hypothesis test (flat struck-by cuts against the roadside-exposure story; patrol-mile exposure remains open). Limitations are a dedicated paragraph naming what is not proven, what FARS cannot see, and what the arithmetic is. The strongest counterargument is stated at full strength with its own paragraph and an explicit concession about missing exposure data. One nit, now closed: the Nov 25 count initially came via Law Officer (secondary); it has since been verified directly against NLEOMF's own page.

## 7. Data Presentation — 9.0/10
Paired comparisons carry the whole article: 20 vs 7, 10 vs 10, 4 vs 4, 39 vs 29, 104 vs 91, 42 vs 31, 33 vs 21 — every claim arrives with its comparator. Shares are computed and labeled as computed (33% → 59%, 74% regional). Regions are named, not just numbered. The pull stat (186%) matches its label exactly. No chart is needed; the numbers are small enough to hold in prose and every one of them is sourced inline.

## Verdict
| Critic | Score |
|---|---|
| General Editor | 8.5 |
| Voice Coach | 8.5 |
| Ethics Reviewer | 9.0 |
| Social / Shareability | 8.5 |
| Legal Accuracy | 9.0 |
| Research Rigor | 9.0 |
| Data Presentation | 9.0 |
| **Average** | **8.79** |

**VERDICT: SHIP.** All 7 critics at 8.5+, all hard gates pass. No revision round needed. Nits recorded (final-paragraph density, flat transition, buried head-on line) are polish notes, not blocks; the round-0 draft ships as written.

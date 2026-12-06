# Critic Panel — Round 0 — #1664: December Part-One Recall Census, 869,969 Filed

**Slug:** `1664-december-part-one-recall-census-869969-filed`
**Journalist:** Axle McScatter
**Date:** 2026-12-05
**Verdict:** SHIP (all 7 critics at 8.5+, all hard gates pass, no revision)

## Hard gates (regex-measured, source of truth)
- Em dashes in article body text: **0** (max 3) — PASS
- Banned phrases: **0** ("Here's the thing", "The kicker", "paradigm shift", "game-changer", "deep dive", "unpack", plus the extended STORY_GUIDE list) — PASS
- "The" sentence starters: **0.0%** (0 of 54 sentences, max 15%) — PASS
- CSS class: `class="story"` (not story-detail/story-content/story-page) — PASS
- Stylesheet: `../style.css` (not story.css) — PASS
- Hero: real JPEG, 1920x1280, hash ba55dfc1, `?v=ba55dfc1` on img + og:image — PASS
- Word count: 1,247 (census table included; prose ~900)
- Sentence rhythm (sentence-rhythm-check.py --json): variance 2165.1 (target ≥200), short 6.2% (target ≤15%), long 37.5% (target ≥15%) — PASS

## Pre-panel fixes (caught by the author's own verification pass, before scoring)
1. Median campaign corrected: the draft said "a median campaign is 114 Rivian trucks." The 21 sorted counts run 3, 6, 16, 17, 19, 32, 40, 47, 88, 114, **142**, 183, 721, 1,130, 2,286, 2,577, 5,115, 15,356, 56,384, 81,541, 704,152 — the 11th value is 142, not 114. Fixed to "A median campaign in this window covers 142 Entegra motorhomes."
2. "A fifth of the month's vehicles" corrected to "more than a quarter": late filings were 874,991 of corrected 3,100,864 (28.2 percent). The original phrasing understated the correction.

## Scores

### 1. General Editor — 8.7/10
The lede earns its keep: "Zero held for eight days" is the strongest opening the census series has produced, and the piece never coasts after it. Structure is clean (lede, concentration, correction, 2026 share, announcement trap, counterargument, action). The table is long but it is the article's evidence, not padding. Deduction: the middle sags slightly — the 2026-share paragraph restates the correction paragraph's numbers in a second key, and a reader skimming could lose the thread between the November rewrite and the December window. Not worth a revision round; the numbers are the point and they are all checkable.

### 2. Voice Coach — 8.8/10
Axle throughout: "I re-ran the count" is his opener, the percentages do the arguing, and the dry aside ("new usually means last week") lands without breaking the numbers-desk register. Rhythm check passes decisively (variance 2165, short 6.2 percent, long 37.5 percent). No banned phrases, no "The" starters, no throat-clearing. Deduction: two sentences in the Ford paragraph run long enough to need a second read ("Take the Jeep Compass out of that remainder and fourteen campaigns cover 6,285 vehicles" is fine; the 26V782 clause before it is doing three jobs). Minor.

### 3. Ethics Reviewer — 9.0/10
The counterargument paragraph is the article's best ethical move: it states at full strength that #1605's zero was a true statement about a lagging record, and it refuses the cheap "finale was wrong" framing the headline could have invited. No self-congratulation, no manufacturer-bashing where the data doesn't support it (Ford's dominance is reported, not moralized), and the December caveat ("this census will need the same recount") is stated before the reader can raise it. No deduction of substance.

### 4. Social Shareability — 8.6/10
Headline is built to travel ("Finale Said Zero. Recount Says 869,969"), the pull stat is a single number, and the correction narrative (a zero that didn't survive the week) is the kind of thing people forward with "told you so" attached. Deduction: the 21-row table is the article's core and it will not survive a screenshot; the shareable unit is the headline plus the three-days-own-80-percent stat, and the article buries that stat in paragraph four. Acceptable for a census piece.

### 5. Legal Accuracy — 8.7/10
Every campaign number, date, and vehicle count traces to the NHTSA API (live Dec 5) or the AnyRecalls NHTSA-data mirror, with the four largest verified against a second source each. No legal claims are made beyond what the filings say. Deduction (nit, not blocking): the 26V794 date discrepancy (AnyRecalls Dec 1 vs API Dec 2) is disclosed in the research file but not in the article itself; a reader checking the table against AnyRecalls will find a one-day difference with no explanation. The disclaimer covers count sourcing but not this date. Worth one sentence in a future revision, not a re-score.

### 6. Research Rigor — 8.9/10
Original contribution is real and checkable: the corrected census, the falsification of the finale's zero, the corrected November totals and by-week split, the three-days-own-80-percent finding, the 2026-share doubling, and the Dec 1–5 announcement audit. Method is documented (scoped API enumeration + campaign-number sweep with 404-verified gaps + prior-series baselines). Limitations are stated honestly, including the single-source counts for 17 campaigns and the Dec 3–5 exposure. Two arithmetic errors were caught and fixed before scoring (median, fifth-vs-quarter), which is the process working, not failing. Deduction: the "three days own 80.0 percent" figure depends on #1605's Nov 4 and Nov 19 day-totals, which this run did not re-verify independently — it inherits them from #1605's research. Stated in the article as fact; the research file should carry the inheritance note. Minor.

### 7. Data Presentation — 8.7/10
The table is complete (all 21 campaigns, dates, vehicles, defects, counts) and the percentages in the prose all reconcile to it — verified independently in this round (863,832 + 5,818 + 114 + 47 + 142 + 16 = 869,969; Ford 782,143 = 89.9 percent; 2026-touching 161,713 = 18.6 percent; corrected November 59 / 3,100,864). Pull stat is the right number. Deduction: the table's "Defect" column is terse to the point of opacity for two rows (26V785 "Logo insufficient isolation, energized" and 26V787 "Exterior ladder unsecured" need no more, but 26V783's "park outside" flag is the window's only one and deserves the bold treatment the prose gives it, not a comma in a cell). Cosmetic.

## Average: 8.77/10 (61.4 / 70)
All seven critics at or above 8.5. No hard-gate failures. No revision required.

## Verdict: SHIP
Proceed to SHIP phase: ship_date 2029-01-31 (1 day after #1663's 2029-01-30), phase SHIP_BLOCKED, append queue entry, bump next to 1665.

# Critic Panel — Round 0 — #1665: Your Airbag Can Fire With No Crash. Porsche Just Recalled 14,345 Cars to Prove It.

**Slug:** `1665-porsche-airbag-fires-without-crash`
**Journalist:** Mia Crumplezone
**Date:** 2026-12-06
**Verdict:** SHIP (all 7 critics at 8.5+, all hard gates pass, no revision)

## Hard gates (regex-measured, source of truth)
- Em dashes in article body text: **0** (max 3) — PASS
- Banned phrases: **0** ("Here's the thing", "The kicker", "paradigm shift", "game-changer", "deep dive", "unpack", plus the extended STORY_GUIDE list) — PASS
- "The" sentence starters: **0.0%** (0 of 46 sentences, max 15%) — PASS
- CSS class: `class="story"` (not story-detail/story-content/story-page) — PASS
- Stylesheet: `../style.css` (not story.css) — PASS
- Hero: real JPEG, 1920x1280, magic bytes FF D8, hash 17883f67, `?v=17883f67` on img + og:image — PASS
- Word count: 1,037 (prose + references)
- Sentence rhythm (sentence-rhythm-check.py --json): variance 369.2 (target ≥200), short 5.0% (target ≤15%), long 55.0% (target ≥15%) — PASS

## Pre-panel fixes (caught by the author's own verification pass, before scoring)
1. Sentence rhythm initially FAILED: short sentences 25.0% (13 of 52). Seven fragment merges applied (lede fragments, "Bare wire, sharp edge, permanent ground", "No impact needed / No sensor input", warning-signs list, fuse sentence, fail-safe sentence, "Timing matters too", "That case is correct", "That pattern shows up again"). Re-check: variance 369.2, short 5.0%, long 55.0% — PASS. No facts changed; two punchy fragments ("Counts fade" dropped in the merge) sacrificed for the gate.

## Scores

### 1. General Editor — 8.7/10
The lede is the article's best asset: a driver reversing out of a parking space, no crash, airbag fires anyway. Structure is clean (incident, defect chain, fuse blind spot, timeline, counterargument, limitations, action). Deduction: the "1 in 7,170" paragraph presents the arithmetic and then immediately disclaims it, which reads slightly backwards — the disclaimer earns its place, but the sentence does two jobs and the second one undercuts the first. Not worth a revision round.

### 2. Voice Coach — 8.8/10
Mia throughout: "Let's talk about what happens inside the steering wheel" is her catchphrase deployed as the engineering pivot, the clock-spring explainer is technical without jargon fog, and "fails loud, in your face, at parking speed" is the judgmental snap her beat demands. Rhythm passes decisively after the pre-panel merges. No banned phrases, no "The" starters, no throat-clearing. Deduction: two merged sentences now run long enough to need a second read (the 49-word timeline sentence carries three dates and a rate correction). Minor.

### 3. Ethics Reviewer — 9.0/10
The counterargument paragraph is the article's best ethical move: it states at full strength that this is a small recall working the way recalls should work, with no deaths and a free fix, and refuses the cheap "Porsche is hiding a killer defect" framing the headline could have invited. The no-do-not-drive point is stated plainly rather than buried. No self-congratulation, no manufacturer-bashing where the data doesn't support it. No deduction of substance.

### 4. Social Shareability — 8.6/10
Headline is built to travel ("Your Airbag Can Fire With No Crash"), the pull stat is a single number, and the parking-space incident is the kind of anecdote people forward with "read this before your next drive" attached. Deduction: the most shareable engineering detail (the fuse can't see the short) sits in paragraph four, after the defect chain; a skimmer gets the incident and the count but may miss the mechanism. Acceptable for an investigation piece.

### 5. Legal Accuracy — 8.7/10
Every campaign number, date, vehicle count, and quote traces to the NHTSA filing as reported by four independent press sources (Motoring Chronicle, Autoblog, Hemmings, AutoGuide), with the 15-amp fuse detail explicitly flagged in the disclaimer as press-reported rather than independently verified against the Part 573 PDF. No legal claims beyond what the filings say. Deduction (nit, not blocking): the Part 573 PDF itself was not read directly in this run, so the build-date windows and the seven-group population split rely on press summaries; the article only asserts the headline numbers, which are consistent across all four sources.

### 6. Research Rigor — 8.8/10
Original contribution is real and checkable: the Hands-On Detection feature as the fault vector, the fuse-blindness mechanism, the 21-month vs 5-month timeline math, and the publication-lag second sighting (#1591's Nov 25 sweep 404'd a campaign filed Nov 19). Method is documented (duplicate screen against queue + drafts grep, #1631's explicit "held as backup" note). Limitations are stated honestly, including the unknown pinched-wire denominator and the single-source fuse detail. Deduction: the per-defective-car rate is correctly flagged as unknown, but the article still leads the paragraph with "roughly 1 in 7,170" before the caveat; the caveat is in the same paragraph, so this is a nit.

### 7. Data Presentation — 8.5/10
Pull stat is a single clean number with a one-line label, counts are consistent across the article (14,345 total, two deployments, one injury, 21 vs 5 months), and the references section links all six sources. Deduction: the population split (10,315 Panamera / 4,030 911) lives in the research file but never reaches the article; a reader gets the total and the largest subgroup only by implication. The article survives without it, but the split is the kind of checkable detail the numbers desk expects on the page.

## Average: 8.73/10 — SHIP

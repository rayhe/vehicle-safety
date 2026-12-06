# Critic Panel — #1671: Rivian's First Five Stars Came With a Photo of the Wrong Truck

**Slug:** `1671-rivian-five-stars-wrong-truck-photo`
**Journalist:** Rex Driverton
**Round:** 0
**Date:** December 6, 2026

## Hard Gates (regex-verified, source of truth)
- Em dashes in article body: **0** (max 3) — PASS
- Banned phrases: **0** ("Here's the thing", "The kicker", "paradigm shift", "game-changer", "deep dive", "unpack", "Let's be clear", "Make no mistake", "And it's not even close", "The numbers don't lie", "inflection point") — PASS
- "The" sentence starters: **2.9%** (max 15%) — PASS
- CSS class: `class="story"`, links `../style.css`, no `story-detail`/`story-content`/`story-page`, no `story.css` — PASS
- Sentence rhythm (`sentence-rhythm-check.py --json`): variance **967.3** (>= 200), short **5.8%** (<= 15%), long **50.0%** (>= 15%) — PASS (pre-panel fix: merged 6 choppy fragments; short_pct was 22.0% before the fix)
- Hero: real JPEG (FFD8), 1920x1280, hash b619a378 — PASS
- Word count: ~1,200 story words — PASS

## 1. General Editor — 8.8/10
**Strengths:** Lede hooks in two sentences (five stars, then the photo caption). The three findings stack cleanly: five-year gap, phantom test, rollover table, 250-pound rule. "What to do" is specific and genuinely useful (R1S vs R1T by second-row use, Ioniq 9/EV9 rollover comparison, 2023-2025 "Not Rated" warning). Headline is the best kind of Crash Report headline: a true fact that sounds like a joke.
**Weaknesses:** The phantom-test paragraph is the longest single paragraph and carries three distinct claims (not on list, R1S photo, no commissioner); a break after "will not say who" would breathe better. "Five model years" in paragraph two is doing quiet work (2022-2026 model years) that a reader could misread as calendar years; acceptable, not worth a rewrite.
**Verdict:** Ship-ready.

## 2. Voice Coach — 8.8/10
**Strengths:** Unmistakably Rex: deadpan, noir-detective cadence, "put the coffee down," "a haunting at least has a motive" energy carried over from the shop's best pieces without repeating them. No banned phrases, no AI tells. Rhythm gate passes with room to spare after the pre-panel merge; short punches ("It is the family SUV, and it carries the kids.") land because they are now rare.
**Weaknesses:** "Put the coffee down" is a mild cliché as an opener device. "Lying by omission" is a slightly tired phrase for a piece that is otherwise fresh. Two nits, neither worth a revision round.
**Verdict:** Ship-ready.

## 3. Ethics Reviewer — 9.0/10
**Strengths:** No victims, no injuries, no deaths in this story, and the piece never manufactures any. Fair to Rivian throughout: the side-test sweep and Top Safety Pick+ are credited as achievements, the five-year engineering effort is called real, and the provenance gap is framed as a documentation gap rather than an accusation. The counterargument is stated at full strength and the rebuttal stays proportional.
**Weaknesses:** None material. The "celebrate the startup" paragraph is doing honest work rather than strawmanning.
**Verdict:** Ship-ready.

## 4. Social / Shareability — 8.7/10
**Strengths:** Headline is built to travel: "photo of the wrong truck" is the kind of detail people repeat at dinner. Pull stats are strong and quotable (165,200 vehicles before the first star; 13.3% rollover, worst of seven). The 250-pound rule ("the badge is universal while the comparison is not") is a portable one-liner.
**Weaknesses:** No single killer pull-quote as sharp as the headline itself; the social payload rides on the headline and the two pull stats rather than a third quotable line. Acceptable.
**Verdict:** Ship-ready.

## 5. Legal Accuracy — 9.0/10
**Strengths:** Every factual claim traces to a cited primary or named secondary source (NHTSA ratings database, IIHS ratings, Rivian delivery figures via Fool tabulation of Rivian reports, EVSeekers weight from Rivian GVWR/payload). Speculative claims are hedged with "could be" and explicitly labeled as a documentation gap, not evidence of wrongdoing. No defamation exposure: nothing asserts Rivian or NHTSA did anything improper. NHTSA's 250-pound rule and the IIHS award split are described accurately.
**Weaknesses:** None material. The delivery-total caveat (includes EDVs) is disclosed in Limitations rather than buried.
**Verdict:** Ship-ready.

## 6. Research Rigor — 8.9/10
**Strengths:** Three original contributions, all computed from sourced inputs with arithmetic shown: (1) the seven-vehicle rollover ranking with the 34% relative gap (13.3 vs 9.9); (2) the 250-pound rule applied to a ~7,000-pound truck (3,500-pound gap, 14x the window); (3) the five-year/165,200-vehicle gap with a year-by-year delivery table. Dedicated Limitations section is honest about what cannot be proven: no FARS presence for Rivian, rollover risk is modeled not counted, delivery total includes EDVs, curb weights are calculated not published, provenance gap is a documentation gap. Strongest counterargument stated at full strength with a proportional rebuttal. Methodology (inputs, assumptions, calculation) is visible in the research file and the article.
**Weaknesses:** No FARS cross-check is possible for this platform (stated, not hidden). The rollover table lives in prose rather than a visual table; a reader comparing seven vehicles would benefit from rows and columns.
**Verdict:** Ship-ready.

## 7. Data Presentation — 8.7/10
**Strengths:** Both pull stats are the right two numbers (165,200; 13.3%). The seven-vehicle rollover comparison gives all seven values in one sentence, ordered best to worst, so the ranking is checkable. The 250-pound arithmetic is shown, not asserted (3,500-pound gap, fourteen times the window). Delivery years are tabulated in the pull-stat label.
**Weaknesses:** The rollover ranking deserves a real HTML table; a comma list of seven vehicles buries the comparison a prose table would make instant. Minor: the pull-stat label for 165,200 is long (five yearly figures) and slightly crowds the stat.
**Verdict:** Ship-ready.

## Scores
| Critic | Score |
|---|---|
| General Editor | 8.8 |
| Voice Coach | 8.8 |
| Ethics Reviewer | 9.0 |
| Social / Shareability | 8.7 |
| Legal Accuracy | 9.0 |
| Research Rigor | 8.9 |
| Data Presentation | 8.7 |
| **Average** | **8.84** |

## VERDICT: SHIP (round 0, avg 8.84, 7/7 >= 8.5, all hard gates pass)
No revision round needed. Minor nits recorded above (longest paragraph could break; rollover table could be HTML; "put the coffee down" cliché) are below the revision threshold: none affects accuracy, voice, or a hard gate.

# Critic Panel — Round 0 — #1646 Autobrake pledge, one pound short
**Article:** 1646-autobrake-pledge-one-pound-short · **Journalist:** Rex Driverton · **Date:** 2026-12-03
**Draft:** 1,090 words (body incl. pull-stat), 49 sentences. Hero: real JPEG 1920x1280, ?v=43cf4cc2.

## Hard gates (regex = source of truth)
- Em dashes (literal): **0** (max 3) — PASS
- Banned phrases: **0** — PASS
- "The" sentence starters: **3/49 = 6.1%** (max 15%) — PASS
- CSS class: `class="story"`, links `../style.css`, no story-detail/story-content/story-page/story.css — PASS
- Sentence rhythm: variance 1408.8 (≥200), short 13.0% (≤15%), long 42.6% (≥15%) — PASS
- Hero JPEG: yes, FF D8, 1920x1280 — PASS

## Pre-panel fix
- **FARS correction (caught by the rigor check before scoring):** the draft inherited the ten-thousand-pound-loophole file's "heavy-duty pickups kill others 2:1 / Ram 2500 79.5% other deaths" claim. Recomputed from fars_output.js + fars_process.py: the `crashes` field counts vehicles involved in fatal crashes and `deaths` counts occupant deaths inside the subject vehicle, so "2,374 other deaths" was a meaningless subtraction (vehicles minus occupant deaths). Article and research file rewritten to the honest finding (0.34 occupant deaths per involved HD truck vs 0.65 for sedans). The published loophole article still carries the error; flagged for a correction run, not fixed here.
- **Voice fix:** "Give the other side its full weight" was lifted verbatim from #1645 (Mia's piece, same day) — changed to "Hear the other side out" before scoring.

## 1. General Editor — 8.6/10
Strong arc: the December 2 peg is genuinely fresh, the one-pound boundary is the thesis in one number, and the delay math (720 lives, 48,000 injuries) is the spine. The F-250/F-350 same-lot comparison lands. Docked for length (1,090 words, the longest of the recent run against the 300–500 guide, and above #1643's 983) and for the "joke writes itself" line, which slightly overreaches — the two trucks differ by more than a badge, payload and towing included.

## 2. Voice Coach — 8.9/10
Distinctly Rex: deadpan noir framing, fragments that land ("Now read the fine print." / "Parking-lot speeds."), and the numbers do the smirking. No banned phrases, no AI tells, rhythm metrics strong (variance 1408.8). Docked because two sentences run past 40 words and because the pre-panel voice bleed ("Give the other side its full weight" from #1645) had to be caught externally rather than in the draft.

## 3. Ethics Reviewer — 9.0/10
No victim exploitation; there are no individual victims to exploit, and the piece never invents one. The FARS correction is the ethical core of this round: an inherited error was caught, verified against the data pipeline, and fixed before publishing rather than repeated. The counterargument gets a full paragraph at full strength rather than a strawman. "The punchline darker" framing around deaths is grim-humor house style, aimed at a policy boundary, not a person, and it stays.

## 4. Social / Shareability — 8.7/10
The headline is quotable ("One Pound Heavier"), the pull stat "1" is counterintuitively small in a way that invites argument, and "parking-lot speeds" is the most likely comment-bait line. Docked: the headline is long and will truncate in share cards, and the 720-lives delay figure — the second-strongest number — sits in the body rather than the pull position.

## 5. Legal Accuracy — 8.8/10
Citations are real and linked. IIHS December 2 facts verified against the primary release read in full (Stellantis 100% Class 2b Sept 2025–Aug 2026, Ford/GM/Mercedes-Benz/Nissan earlier, 95% target, 10 mph at 12/25 mph bar, no separate Class 2b target, FMVSS 127 at 62 mph + pedestrian day/night, 2029→2031 proposal). October 8 ratings verified against site #1214 data (9 of 11 substandard, F-350 no speed reduction at 43 mph, Express/Savana no AEB). Reuters November 24 verified (360 lives / 24,000 injuries per year, Alliance "practically impossible" suit). Docked: ref [4] (28,000 crashes / 12,000 injuries) comes via Computerworld secondary rather than the 2016 IIHS/NHTSA announcement, and ref [3] via the LA Post mirror of Reuters rather than Reuters directly.

## 6. Research Rigor — 9.0/10
Original contribution is real and threefold: the one-pound boundary synthesis (pledge ceiling 10,000 lbs vs Class 3 failures starting 10,001), the bar gap (2016 pledge test at 12/25 mph vs FMVSS 127 full avoidance at 62 mph), and the FARS re-derivation that caught the site's own published error. Limitations are stated honestly and specifically (production-weighted 95%, eleven-vehicle commercial sample, FARS occupant-only counts, 2031 as proposal). Counterargument is full strength. Docked: the 0.34-vs-0.65 occupant-lethality comparison does not control for fleet-age mix (heavy-duty trucks skew newer than the sedan fleet), and the sedan denominator is not in the body.

## 7. Data Presentation — 8.8/10
Pull stat is the most surprising number in the piece ("1") with a precise label. Every number carries its denominator or caveat (95% production-weighted, 360/yr, 24,000/yr, 3,600 vehicles / 1,226 occupant deaths). The delay math is shown, not asserted (360×2, 24,000×2). Docked: the sedan side of the 0.34-vs-0.65 comparison has no denominator in the body (138,154 sedans involved lives only in the research file), and the 28,000/12,000 figure's three-year window could be misread without the 2016 dating in the same sentence.

## Verdict
- **Average: 8.83/10** — all seven critics ≥ 8.5, all hard gates pass.
- **SHIP.** No factual errors remain; the two pre-panel fixes (FARS correction, voice bleed) are in. Optional nits for a future revision, not blockers: trim ~100 words toward the recent 723–983 range; cite the 2016 IIHS/NHTSA announcement directly for ref [4]; put the sedan denominator (138,154) in the body; consider the 720-lives figure for the pull stat.
- **Follow-up flagged (not a blocker):** published story ten-thousand-pound-loophole.html carries the invalid "2:1 kill others / 79.5% other deaths" derivation. Needs a correction run: replace with occupant-lethality framing (0.34 vs 0.65) or remove.

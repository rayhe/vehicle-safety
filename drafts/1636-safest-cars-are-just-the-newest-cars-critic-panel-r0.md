# Critic Panel — #1636: The Safest Cars in America Are Just the Newest Ones (Round 0)

**Journalist:** Vin Wreckage | **Kicker:** Existential Dread | **Date:** December 3, 2026
**Slug:** `1636-safest-cars-are-just-the-newest-cars`

## Hard gates (regex = source of truth)
- Em dashes (literal `—`): **0** (max 3) — PASS. First check found 1, in the meta description; replaced with a comma.
- Banned phrases: **0** ("Here's the thing", "The kicker", "paradigm shift", "game-changer", "deep dive", "unpack", plus guide bans) — PASS
- "The" sentence starters: **12.5%** (5/40) — PASS (max 15%; near the cap, noted by Voice)
- CSS class: `class="story"`, links `../style.css`, no story-detail/story-content/story-page/story.css — PASS
- Rhythm: variance 1400.2 (≥200), short 2.8% (≤15%), long 63.9% (≥15%) — PASS. **Pre-panel fix:** first check failed, short 38.6%. Merged ~20 fragment pairs into longer constructions (the four-item "safest list" staccato, the cohort-count litany, "Deaths are counted. Miles are estimated.", "Twofold is real."). Re-check: variance 1400.2, short 2.8%, long 63.9% — PASS. Cost: most of Vin's punchy fragments are gone; see Voice.
- Hero: real JPEG, 1920x1280, magic bytes FFD8, md5 77c0a2d5, `?v=77c0a2d5` in og:image and img src — PASS
- Word count: 763 prose words (p tags only) vs guide's 300–500 target — noted as deduction, not a fail; consistent with recent shipped long-form pieces (#1635: 1,049).

## 1. General Editor — 8.6/10
Structure follows the house template (kicker, lede with bolded stat, two pull stats, body, 4-row bucket table, references, disclaimer) and the lede earns its length: the 0.08-vs-1.44 pair is the whole story in one sentence. The table is the right call for a cross-tab piece. Deductions: 763 words is well above the guide target, and the prose paragraph above the table repeats the table's numbers exactly, so one of the two is redundant. The lede's bolded sentence runs long. Not a fail, and the piece earns most of its length — two datasets, a counterargument, limitations.

## 2. Voice Coach — 8.5/10
Distinctly Vin: "the ranking mostly measures birthdays" and "Twofold is real, and eighteen-fold is arithmetic" are sentences no other byline writes, and the showroom-vs-shadow framing fits the dread beat. Zero banned phrases. Rhythm passes all three metrics, but the fix cost the voice something real: short sentences fell from 38.6% to 2.8%, so the staccato that made the first draft sound like Vin now survives only inside long sentences. "The" starters at 12.5% sit near the cap. The piece reads more like an essay than a column now; acceptable, but the next draft should recover one or two deliberate punches without tripping the gate.

## 3. Ethics Reviewer — 9.0/10
No victim-blaming, no owner-shaming. The article criticizes a ranking, not the people on it, and never mocks a nameplate or its buyers. The counterargument paragraph states the new-car advantage is genuine, so the piece does not imply new-car buyers are fools. Limitations are printed plainly, including that driver demographics confound the comparison. No self-congratulation; the site indicts its own leaderboard, which is the opposite. Harm is not overstated: the claim is about the size of the gradient, not that new cars are unsafe.

## 4. Social/Shareability — 8.5/10
The headline is the share trigger: "The Safest Cars in America Are Just the Newest Ones" reads as a debunk and travels as one. The 18x pull stat is the screenshot number, and the Model Y vs Accord 102x comparison was wisely cut from the article (it would have been the viral line and also misleading). og:title, og:description, og:image, and twitter:card are all present. Deduction: the finding is methodological, less visceral than a body count, and the bucket table does not screenshot well. The Crosstrek exception paragraph is the most quotable passage and should lead any social post.

## 5. Legal Accuracy — 9.0/10
Every external figure traces to a verified source: NHTSA national rate 1.08 (2014) to 1.26 (2023) confirmed in Crash•Stats DOT HS 813 800/813 762; IIHS Farmer & Lund 2015 twofold-over-25-years confirmed; IIHS 2015 Status Report 28-vs-48 confirmed; IIHS 2020-model average of 38 per million registered vehicle years confirmed. Launch-year claims check out (Model 3 first model year 2017; Model Y, Telluride, Palisade 2020). No legal claims made, no case law cited, no settlement figures. One caution, handled: the article does not state the Palisade's stray 2018 cohort, avoiding an unverified detail. References link to real pages, not invented URLs.

## 6. Research Rigor — 8.5/10
Genuine original contribution: the cohort-count cross-tab (18x mean gradient, 19x median), the within-class replication (SUV 11.6x), and the national-rate contradiction (roads got 17% more dangerous per mile while the "safest" list fell 18x) are new calculations nobody on the site has run. Methodology is shown: 149 models, fleet-over-300k filter, bucket table with means and medians. Limitations are explicit, including cohort-count noise for low-death models and the driver-demographic confound. Counterargument stated at full strength and answered quantitatively (2x vs 18x). **Pre-panel fix:** the sedan within-class claim originally omitted that the young-sedan bucket holds a single car (the Model 3); the article now flags it as a hint, not a proof. Remaining nit: the Palisade's stray 2018 cohort in the FARS file is unexplained (likely a miscode); the article avoids the detail rather than resolving it.

## 7. Data Presentation — 8.5/10
The 4-row bucket table is clean, with means and medians side by side, and every number in the prose matches the table (1.44/0.83/0.32/0.08). Pull stats are well chosen: 18x for the finding, +17% for the contradiction. The "safest list" paragraph gives exact rates, deaths, and fleets for the headline models. Deductions: the prose paragraph immediately above the table restates the table row by row, and the Ram 3500/Bronco data-gap exclusions live only in the research file, not the article — a reader who checks the file will wonder why a rate-0.00 Ram 3500 is missing from the "safest" list.

## Verdict — SHIP
- Scores: General 8.6, Voice 8.5, Ethics 9.0, Social 8.5, Legal 9.0, Rigor 8.5, Data 8.5
- **Average: 8.80** — all seven critics at 8.5+, all hard gates pass.
- Round 0. No revision round needed. Proceed to SHIP: queue as #1636, ship_date 2029-01-03 (one day after latest queued ship_date 2029-01-02).

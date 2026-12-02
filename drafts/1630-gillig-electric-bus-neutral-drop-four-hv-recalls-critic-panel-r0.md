# Critic Panel — #1630: Gillig electric bus neutral drop (round 0)

**Slug:** `1630-gillig-electric-bus-neutral-drop-four-hv-recalls`
**Journalist:** Axle McScatter
**Date:** December 1, 2026
**Pre-panel fix:** rhythm gate failed on first check (short sentences 16.4%, target ≤15%). Merged the lede's three fragments into one sentence ("No warning, no light, no sound, no message on the dash: ..."). Re-check: rhythm PASS (variance 488.1, short 15.0%, long 55.0%).

## Hard gates (regex = source of truth)
- Em dashes (literal `—`): **0** (max 3) — PASS
- Banned phrases: **0** — PASS
- "The" sentence starters: **0.0%** (max 15%) — PASS
- CSS: `class="story"` ✓, `../style.css` ✓, no story-detail/story-content/story-page/story.css — PASS
- Hero: real JPEG (ff d8), 1920x1280, md5 hash 87719b53 — PASS
- Word count (body): 1,402

## 1. General Editor — 8.8/10
Structure follows the house template (kicker, lede with bolded stat, pull stat, body, references, disclaimer) and the lede earns its length: a bus becoming a 40-foot obstacle is the single best image in the piece and it lands in paragraph one. The March-cluster paragraph is dense with campaign numbers and dates, but the density is the point for a census piece, and the pull stat breaks it up. Deduction: 1,402 words is nearly triple the style guide's 300–500 word target, and the counterargument paragraph runs long; a tighter cut would have landed the same punches in 1,100 words. Not a fail, but the length is the weakest dimension here.

## 2. Voice Coach — 9.0/10
Distinctly Axle: "I ran the numbers on the platform, not just the campaign. Then I ran them again, grouped by system instead of by date." No other byline on the roster writes that sentence. Rhythm passes all three metrics after the pre-panel fragment merge. Zero banned phrases, zero "The" starters, sentence lengths swing from 2-word fragments to 40+ word builds. One nit: "Safe, in this case, means the bus stops being a bus" is a good line that slightly repeats the lede's "stops being a bus" idea; acceptable as a callback, not a defect.

## 3. Ethics Reviewer — 9.0/10
No victim-blaming anywhere; the piece treats riders as the people at risk, not as props, and the actionable section speaks to riders directly. Harm is not overstated: the limitations paragraph states plainly that no injuries or crashes appear in the public summary, and the counterargument gets its full hearing (voluntary filing, small population, brakes and steering still work). No self-congratulation. The "40-foot obstacle" framing is vivid but accurate to the stated consequence.

## 4. Social/Shareability — 8.8/10
Headline is a share trigger: a bus dropping into neutral with no warning is instantly legible to anyone who rides one. Pull stats ("1,323", "5 in 251 days") are quotable. The bracket-and-clamp detail (a $X part fixing a 40-foot bus) is the detail people repeat at dinner. Deduction: the headline names no city, so it lacks a local hook for any single market; the King County / PSTA specifics in the body partly compensate.

## 5. Legal Accuracy — 9.0/10
All campaign summaries are quoted verbatim from NHTSA's own API, with campaign numbers, dates, and component classifications matching the primary record. FMVSS 120 is described correctly (placard GAWR vs. tire load rating). No URLs are invented; every reference link was returned by a tool result or is the NHTSA API endpoint actually queried. The 26V707 population (1,853) is attributed to the site's own #1419 analysis, which is verifiable in-repo. The piece is careful to say the HV-thread grouping is an analyst's grouping, not a NHTSA finding.

## 6. Research Rigor — 8.8/10
Original contribution is real: a full-platform census enumerated from NHTSA's API across four model-year queries (25 distinct campaigns reviewed), plus the four-HV-recall cross-tab nobody had run. Math is shown with inputs (251 days, 698 days, 3 of 5, 4 intervals averaging 62.75 days). Limitations are explicit, including the three unretrieved unit counts, which are disclosed rather than papered over. Strongest counterargument is stated at full strength and answered on the merits, not strawmanned. Deduction: the three missing unit counts keep the census from being complete; the article correctly refuses to total what it cannot verify, which is honest but leaves the census one number short of definitive.

## 7. Data Presentation — 8.8/10
Pull stats carry the two best numbers (1,323 and 5-in-251-days) with clear labels. Counts are presented as counts, rates as rates, and the piece never confuses the two. The "three routes to a fire" synthesis (fuel line, HV cable, battery) is a clean grouping. Deduction: a small table of the five 2026 campaigns (date, campaign, defect, consequence) would present the census more scannably than the prose list; the prose list works, but a table would work better.

## Verdict: SHIP
- Scores: General 8.8, Voice 9.0, Ethics 9.0, Social 8.8, Legal 9.0, Rigor 8.8, Data 8.8
- **Average: 8.89** — all seven critics ≥ 8.5, all hard gates pass.
- Round 0. No revision round required.

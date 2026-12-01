# Critic Panel — #1628: Zero XB/XE dirt bikes, cruise control adds power (CPSC 27-107)
**Round:** 0 | **Date:** December 1, 2026 | **Journalist:** Mia Crumplezone | **Kicker:** Investigation

## Hard gates (regex/script = source of truth)

| Gate | Result | Status |
|---|---|---|
| Em dashes (`grep -o '—'`) | 0 (max 3) | PASS |
| Banned phrases | 0 | PASS |
| "The" sentence starters | 1.9% (max 15%) | PASS |
| CSS class `story`, link `../style.css` | true / true, no `story.css` | PASS |
| Sentence rhythm | variance 512.8 (≥200), short 13.0% (≤15%), long 50.0% (≥15%) | PASS |
| Hero image | real JPEG 1920x1280, md5 e6f7624d | PASS |
| Word count | 925 (story-body) | — |

## 1. General Editor — 8.8/10
Lede lands the absurdity in one paragraph: cruise control on a dirt bike, and the cruise control can hit the gas by itself. The arc runs cleanly from defect to physics (instant electric torque) to the 50-day escalation to the report-ratio math to the CPSC-vs-NHTSA jurisdiction note to a fair counterargument and a concrete action close. Two pull stats (2,371 and 0.17%) break the piece well. Deductions: 925 words runs long against the site's punchy 300–500 word house style, though it sits inside recent practice; the jurisdiction paragraph is a slight detour from the narrative, and the headline's "These Dirt Bikes" leans on the deck to name the brand. The close ("a defect you cannot model is a defect you park") is the strongest line in the piece.

## 2. Voice Coach — 8.8/10
Distinctly Mia: technical but accessible, genuinely excited about the mechanism ("Cruise control is a feedback loop"), judgmental about bad design ("a shove is the whole crash"). No banned phrases, zero em dashes, "The" starters at 1.9%, rhythm script passes on all three metrics. Deductions: short-sentence share is 13.0%, close to the 15% ceiling — the four fragments in the counterargument paragraph ("Four reports. Zero injuries. Zero crashes in the notice.") are doing deliberate work, but one more fragment anywhere would have tripped the gate; "That is the logic of a stop-riding order" is slightly stiff, and "That ignorance is the story" flirts with self-consciousness. Voice holds end to end and could not be swapped for Rex or Dale without rewriting.

## 3. Ethics Reviewer — 9.0/10
No victims to exploit (no injuries or crashes in the notice) and the piece does not manufacture any. Zero gets a fair hearing: the counterargument paragraph is genuinely strong rather than a strawman, and the article credits the recall as precautionary — the system working before anyone got hurt. "The bike deciding to accelerate" is vivid but supported by the CPSC hazard language. No sensationalism beyond what the filing supports; the stop-riding order is the agency's own instruction, quoted, not inflated.

## 4. Social/Shareability — 8.6/10
Headline is the share: "The Cruise Control on These Dirt Bikes Hits the Gas By Itself." Both pull stats are screenshot-ready, and "It shoves" is the quotable line that travels. Deduction: electric dirt bikes are a niche audience — 2,371 bikes against a site that usually covers cars — and the piece has no victim story or crash footage to push it wider. The escalation hook (company said one thing, feds said stop riding) is the element that carries it past the niche. Still above bar.

## 5. Legal Accuracy — 8.9/10
CPSC recall number (27-107), Zero campaign (SV-RCL-026-005), unit count (2,371), model years (2026 XB/XE), dates (Oct 6 company notice, Oct 12 Transport Canada, Nov 25 CPSC), price range ($4,400–$6,000), phone number (888-786-9376), and remedy (free dealer firmware, not OTA) all verified against the CPSC full text and NOCTI's Nov 28 verification pass. The CPSC-vs-NHTSA jurisdiction claim is correct: off-road motorcycles are consumer products under CPSC, not motor vehicles under NHTSA. XE specs (223 lb, 20.1 hp) come from a trade report, not a filing. Minor: the Transport Canada notice (2026493) was verified via NOCTI's citation, not read directly this run; the article does not claim to have read it, and the research file records the sourcing chain.

## 6. Research Rigor — 8.7/10
Original contribution is real and threefold: the 50-day escalation math (Oct 6 narrow notice to Nov 25 stop-riding order), the 0.17% report ratio with an explicit not-a-failure-rate caveat, and the power-to-weight cross (XE 1 hp per 11.1 lb vs Civic ~1 per 18.6 lb). First CPSC recall in site history is a genuine first. Limitations are explicit in the article (no root cause, no firmware version, no trigger conditions, no personal probability). Counterargument is stated at full strength and conceded where fair. Deductions: the XE specs rest on a single trade blog rather than a manufacturer spec sheet, and the Civic curb-weight figure is approximate without a cited source; CPSC publishes no Part 573 equivalent, so trigger conditions are genuinely unknown rather than merely unreviewed.

## 7. Data Presentation — 8.7/10
Numbers are carried by two pull stats plus inline arithmetic that is shown, not just asserted: 4 divided by 2,371 equals 0.17%, 223 divided by 20.1 equals 11.1 lb/hp, October 6 to November 25 equals 50 days. Deduction: the Civic comparison uses an approximate curb weight with no cited source, and the price-range discrepancy (CPSC $4,400–$6,000 vs list $3,995 XB / $5,995 XE) is noted in the research file but never explained in the article, leaving a scanning reader to wonder which number is right.

## Verdict: SHIP
**Average: 8.79/10 — 7/7 critics ≥ 8.5, all hard gates pass.**
Round-0 ship. No revision round required.

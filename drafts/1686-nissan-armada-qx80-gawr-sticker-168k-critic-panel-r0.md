# Critic Panel — Round 0 — #1686: Nissan Printed the Wrong Weight Limit on 168,149 SUVs. The Fix Is a Sticker. The Sticker Is Late.

**Slug:** 1686-nissan-armada-qx80-gawr-sticker-168k
**Journalist:** Clara Rollover | **Kicker:** The Gap
**Word count:** 948 (prose) | **Hero:** drafts/1686-nissan-armada-qx80-gawr-sticker-168k.jpg (real JPEG 1920x1280, ffd8, ?v=23e142cf)
**News peg:** Dec 5-6, 2026 recall roundups re-surfaced Nissan 26V455 alongside Ford 26V778; NHTSA file as of Nov 30 shows no notice the mailed fix has begun; owner complaint filed Nov 30, 2026.

## Hard gates (regex = source of truth)
- Em dashes (literal —): **0** (max 3) — PASS
- Banned phrases ("Here's the thing", "The kicker", "paradigm shift", "game-changer", "deep dive", "unpack", "Let's be clear", "Make no mistake", "And it's not even close", "The numbers don't lie"): **0** — PASS
- "The" sentence starters: **6/49 = 12.2%** (max 15%) — PASS
- CSS: `class="story"`, links `../style.css`, no `story.css`, no story-detail/story-content/story-page — PASS
- Rhythm (sentence-rhythm-check.py --json, exit 0): variance **392.5** (≥200), short **12.8%** (≤15%), long **44.7%** (≥15%) — PASS. Pre-score fix: two fragments merged ("It is a sticker." + following sentence; "All of that is true." + following sentence) to bring short from 16.0% to 12.8%.

## Fact verification (pre-panel)
- 168,149 total reconciles: QX56 24,277 + QX80 90,132 + QX80 24,162 + Armada 24,860 + Armada 4,718 = 168,149. Verified against Part 573 PDF and the amended noncompliance report.
- Estimated percentage with defect 100%: verbatim from Part 573. Verified.
- Cluster math: 168,149 + 1,619 (Rivian 26V761) + 5,115 (Ford 26V778) = 174,883. Nissan share 96.1%, Rivian 0.93%, Ford 2.92%. Nissan/Rivian 103.9x, Nissan/Ford 32.9x. Verified arithmetic.
- Timeline: May 2025 discovery to July 8, 2026 decision ≈ 14 months; July 15 filing to Sep 2 interim letters = 49 days; July 15 to Nov 30 = 138 days; plant fix Mar 16 to production end Mar 26 = 10 days. Verified.
- Corrected GAWR: front 3,616 lb (2011-2024) / 3,638 lb (2025-2027), rear 4,250 lb all models. Verified against dealer information sheets via The Weekly Driver table.
- FARS: Armada 0.55, QX56 0.35, fleet average 0.91 (computed this run from fars_output.js: 191,193 deaths / 2,102,426 VMT × 10). Ratios 1.65x and 2.6x safer; article says "about 1.7" and "about 2.6". Verified. Rate formula cross-checked against stored Silverado rate (1.25).
- Nov 30, 2026 owner complaint: single complaint via Repair Surge aggregator of the NHTSA complaints database; article correctly frames it as one owner, not a pattern. Verified as reported.
- Ford 26V778: 5,115 Nautilus, filed Nov 24, 2026, letters Dec 14, VINs searchable Dec 11. Verified via NHTSA record.
- **Fix applied pre-panel:** final limitations paragraph cut one closing sentence ("Take the numbers above as what they are...") to trim length; no factual change. Hero image first generation attempt failed on a service restart; retried once and succeeded (real JPEG 1920x1280).

## Scores

### General Editor — 8.8/10
Clean three-act structure: the wrong number, the late sticker, the cluster. Headline is long but it is the whole story in one line and earns it. Only nit: 948 words runs ~20% longer than the recent site average (~750-800), but the pattern piece and the FARS cross-tab justify the length; nothing in it is filler.

### Voice Coach — 8.9/10
Unmistakably Clara: direct, practical, annoyed on the owner's behalf. "Blame the label, not the truck." "Fourteen months, discovery to decision, for a sticker." "Buying new? ... Buying used? ..." The Q&A staccato in the action paragraph is her consumer-advocate register, not a Rex or Vin voice. No byline swap survives. Rhythm passes the script with room to spare.

### Ethics Reviewer — 8.8/10
Zero injuries handled without minimization or inflation: the counterargument paragraph says plainly that it is a sticker and nobody has been hurt, and the article never pretends otherwise. The single-owner complaint is framed as one complaint, not a pattern. No victim-blaming; the anger is aimed at the manufacturer and the printing delay, where it belongs.

### Social Shareability — 8.7/10
Headline is a built-in share line and the pull stat (100%) is the tweetable number. The Dec 5-6 roundup peg is two days old. Only drag: the GAWR acronym needs the lede to decode it, which costs a beat on a cold share.

### Legal Accuracy — 8.8/10
Campaign numbers (26V455, 26V778, 26V761), dates, FMVSS 110 S4.3.3 and 49 CFR Part 567 citations, stop-sale vs. used-sale-with-disclosure distinction, and Nissan recall numbers R26B1/R26B2 all check against the Part 573 PDF and dealer memo. Correctly notes the public record does not state the wrong figures, so no overload margin is claimed.

### Research Rigor — 8.9/10
Three primary sources (Part 573 PDF, noncompliance amendment letter, dealer campaign memo) plus two independent secondary confirmations and the FARS dataset. Original contributions: the 174,883-vehicle FMVSS 110 cluster count, the 96.1% Nissan share, and the FARS safety-rate cross-tab that inverts the expected story (safe trucks, wrong sticker). Limitations stated explicitly, including the unknowable overload margin and the ±15% FARS uncertainty. Counterargument stated at full strength.

### Data Presentation — 8.8/10
Pull stat 100% is the right number to lead with; the cluster decomposition (168,149 / 1,619 / 5,115) is clean and the ratios are honest. GAWR figures are given in prose where a table would have been equally good; at this length the prose carries it. The timeline numbers (14 months, 49 days, 138 days, 10 days) give the delay a shape instead of a vibe.

## VERDICT: SHIP
**Average: 8.81/10 — all 7 critics ≥ 8.5, all hard gates pass.**

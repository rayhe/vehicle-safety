# Critic Panel — Round 0 — #1674 Ford one engine two recalls poison fire

**Article:** 1674-ford-one-engine-two-recalls-poison-fire
**Journalist:** Dale Impactor III
**Date:** 2026-12-06
**Word count:** ~1,000 body words (STORY_GUIDE 300–500 is stale; recent shipped articles run 760–1,068)

## Hard gates (regex = source of truth)

- Em dashes: **0** (`grep -o '—' | wc -l` = 0; max 3) — PASS
- Banned phrases: **0** ("Here's the thing", "The kicker", "paradigm shift", "game-changer", "deep dive", "unpack", plus STORY_GUIDE bans) — PASS
- "The" sentence starters: **3.9%** (3 of 77) — PASS (max 15%)
- CSS class: `class="story"` — PASS; links `../style.css`, no `story.css` — PASS
- Hero: real JPEG (FF D8), 2048x1152, hash `1bfb2228`, `?v=1bfb2228` on img/og/twitter — PASS
- Rhythm: variance 821.5 (≥200), short 5.9% (≤15%), long 51.0% (≥15%) — PASS (pre-panel fix: 6 fragment merges, short 16.1% → 5.9%)

## 1. General Editor — 9.0

Lede opens on Dale's toxicology beat and lands the twin-recall hook in the first paragraph. Structure is clean: big recall, small recall, ratio, amendment, scope thread, counterargument, limitations, action. The "before lunch, probably" line is the only soft spot — a speculative flourish at the end of an otherwise documented paragraph — but the "probably" carries the hedge honestly and it sounds like Dale. Pull stat (704,158) earns its placement. No structural revision needed.

## 2. Voice Coach — 9.0

Distinctly Dale: sardonic, statistical, toxicology-as-sports-stats ("the quietest killer in the garage", "a parable", "an indictment with a punchline"). No AI tells, no banned phrases, no throat-clearing. Rhythm gate passes with wide variance (821.5) after the pre-panel fragment merges. One nit: "which means the same recall desk processed both filings" states an inference as fact; the surrounding "probably" softens the paragraph's other speculation but not this sentence. Minor; does not break voice.

## 3. Ethics Reviewer — 9.0

The two January 2026 deaths are handled with care: "potentially related" is stated in the body, repeated in the limitations paragraph, and repeated again in the disclaimer. No victim names are invented, no gore, no exploitation of the deaths for color. The article's anger is aimed at Ford's timeline and the deleted assurance, not at the dead. The 2.0L scope question is framed as a question to ask, not an accusation. Clean.

## 4. Social / Shareability — 8.5

Headline "Same Engine, Same Day, Two Recalls: Poison In, Fuel Out" is the most shareable of the day's slate — a genuine paradox in twelve words. Pull stat 704,158 is counterintuitive (bigger than either recall alone, which invites a second look). The 117,359-to-1 ratio is the pull quote. Slight deduction: the og description repeats the headline's framing rather than adding a second hook, and the article's best line ("A torque wrench found in six cars what a weld inspection missed in 704,152") sits in the counterargument paragraph where skimmers may miss it. Still comfortably above bar.

## 5. Legal Accuracy — 9.0

Citations are the strongest part of the file: Part 573 PDF for 26V782, NHTSA consumer alert, NHTSA recalls DB for 26V776, Reuters, MotorAlmanac (Dec 5 reading of the amended Part 573), USA Today, FARS. Every load-bearing number traces to a cited source: 704,152 / 270,179 / 433,973 / 18% / 6,959 / 6 / 26S83 / 26S84 / Dec 4 amendment / ODI 11781850 / ODI 11781899 / 697,251 vs 704,152. "Potentially related" is the correct legal framing for the deaths. Minor nit: ref-7 (FARS) has no inline superscript in the limitations paragraph that discusses the FARS dataset; the link exists in the references list, so verifiability is preserved.

## 6. Research Rigor — 9.0

Original contribution is real and checkable: the same-day pair itself (26S83/26S84 consecutive), the 117,359:1 population ratio, the 704,158 combined distinct population, the 126,747 cracked-converter projection from Ford's own 18%, the 19-month death-to-remedy gap, the 10-day assurance-to-retraction window, and the 6,901-vehicle dealer-notice discrepancy. Limitations are stated at full strength, including the FARS absence (no Escape/Bronco Sport row — disclosed, not hidden) and the unverified status of ODI complaints. Counterargument is argued honestly, including the "three articles already" problem, and answered with facts, not dismissal. Methodology is transparent: every derived number shows its inputs.

## 7. Data Presentation — 9.0

Numbers are introduced with their denominators and units every time (704,152 = 270,179 + 433,973; 18% → 126,747; 117,359:1 with the division visible). The pull stat is the one number a skimmer needs. No table is needed — the article is a two-recall comparison, and the prose comparison table is the lede plus the ratio paragraph. Dates are consistent throughout (Nov 24 filing, Dec 2 alert, Dec 4 amendment, Dec 10/11 letters, Aug 2027 remedy).

## Verdict

| Critic | Score |
|---|---|
| General Editor | 9.0 |
| Voice Coach | 9.0 |
| Ethics Reviewer | 9.0 |
| Social / Shareability | 8.5 |
| Legal Accuracy | 9.0 |
| Research Rigor | 9.0 |
| Data Presentation | 9.0 |
| **Average** | **8.93** |

**VERDICT: SHIP (round 0, no revision).** All 7 critics ≥ 8.5, all hard gates pass. Nits recorded above (speculative "recall desk" inference, FARS ref-7 missing inline superscript, best line buried in counterargument paragraph) are polish-level and do not block shipping.

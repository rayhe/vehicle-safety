# Critic Panel — #1617: Honda Filed 12 Recalls in 2026. The Biggest Was a Bottle of Tire Sealant.
**Journalist:** Rex Driverton | **Kicker:** Investigation | **Round:** 0 | **Date:** 2026-11-28

## Hard gates (regex = source of truth)
- Em dashes: **0** (max 3) — PASS
- Banned phrases: **0** — PASS
- "The" sentence starters: **2.9%** (max 15%) — PASS
- CSS class: `class="story"`, links `../style.css`, no story-detail/story-content/story-page, no story.css — PASS
- Sentence rhythm: variance 855.1 (≥200), short 11.8% (≤15%), long 39.5% (≥15%) — PASS
- Word count: 1,522 body words (census norm; #1492 was 1,759, #1616 was 997)
- Hero: real JPEG (FF D8), 1920x1280, md5 7bb2bf5e, ?v=7bb2bf5e in img + og:image — PASS
- References: 18; every inline [n] anchor resolves; no dangling refs
- Table: 12 campaigns, sums to 3,666,740 — verified by addition in this run

## Pre-panel corrections (caught during self-review, fixed before scoring)
1. "roughly one car in 217" → "one in 219" (4,804/1,049,883 = 0.4576%, 1/0.004576 = 218.5).
2. "Four years from the company's own dismissal" → "Five years" (2021 → April 2026). Same fix in the research file.
3. "Honda's own split puts 463,253 of those on the Pilot alone" → "The original filing put 463,253 of those on the Pilot alone; the amended total's per-model split is not public." The 463,253 is an original-filing figure; the amended 965,561 total's allocation is unknown, and the old sentence let a reader attribute it to the amended total.

## Scores

### 1. General Editor — 8.8/10
Structure is textbook census: lede with bolded total, pull stat, full 12-row table, campaign-by-campaign narrative, the Odyssey timeline, counterargument, action list. Every paragraph carries a new number or a new claim. Two deductions. First, "A bottle of goo outsizes the steering recall, the rust recall, and the airbag recall combined in the public imagination, if not in the arithmetic" is a tangled sentence that asks the reader to hold a negation to parse a joke; the comparison it makes (1,049,883 vs. 2,042,199 combined) deserves a plain sentence. Second, the "What to do" paragraph is one dense block, the same ding #1545's panel gave Clara's closer; a census with six owner groups earns a list. Length (1,522 words) is above the 300-500 guide but inside the census range, and nothing in it is filler.

### 2. Voice Coach — 8.7/10
Distinctly Rex: deadpan, fragments ("Thirty-two cars."), the June-4 payoff ("Honda had a bad morning, and the morning was 2.0 million cars long"), the closer ("Both sentences are true at the same time, which is usually the case with the sentences that matter"). Rhythm passes with wide variance (855.1). No banned phrases, no AI tells, "The" starters at 2.9%. Deductions: "Fairness demands the other side" is shared site furniture, flagged in #1545's panel and now on its third appearance across bylines; and "A company can have a bad day" is filler-grade throat-clearing before the one good sentence that follows it. If you can lift a sentence onto any byline, it is not Rex's.

### 3. Ethics Reviewer — 9.0/10
No victims exploited: injury counts are stated exactly as filed (8 tire kit, 25 Odyssey, 1 steering, no deaths in any of the three), and the article never speculates about unnamed individuals. Honda is treated fairly: the counterargument concedes the clean-year reading at full strength before answering it with the timeline. The S2000 collector guidance is practical, not alarmist. One mild note: "Somebody on an assembly line shipped a safety-critical fastener loose" assigns blame to an unnamed line worker; it is a fact (bolts improperly torqued, per the filing), not an accusation of an individual, so it stands.

### 4. Social / Shareability — 8.8/10
The headline is the share: "The Biggest Was a Bottle of Tire Sealant" travels without context. The pull stat (3,666,740) is a single number that renders in a card. "32 cars" and "one car in 219" are comment-bait, and the June-4 double is quotable. The table is rendered as an HTML table, per the #1492 standing note, so the comparison that makes the census land is screenshot-ready. Deduction: the headline is long, and there is no single one-line kicker quote; the best line ("the morning was 2.0 million cars long") is buried in paragraph four.

### 5. Legal Accuracy — 9.0/10
Campaign numbers, filing dates, and populations verified against RCAK letters and NHTSA's current campaign record; the amended-vs-filed population distinction is handled explicitly and is the article's strongest accuracy feature. FMVSS citations check out: 207 (seating systems, 26V054), 101/111/305 (26V112). Carr et al. v. Honda, No. 5:26-cv-04431 (N.D. Cal.), PE25-018, DP26-005, and 24V744 (1,693,199, via Consumer Reports) are all correctly cited. The Ford "85 recalls" figure is secondhand (Detroit Free Press via #1522) and is attributed inline, which is the right handling. One nit: the article states the Prologue/ZDX "share a GM platform" without a citation; it is widely documented (Ultium), but the reference list carries no source for it.

### 6. Research Rigor — 8.9/10
Original contribution is real and documented: first Honda census in the series; 162-query API sweep plus 72-query Acura cross-sweep; the S2000 catch (same API-gap class as #1522's 25V717); the amended-population correction (86,317-action undercount avoided); the TEK Corporation mechanism for the re-recall; the Odyssey nine-year timeline; the 2.83x scale ratio. Limitations are explicit and honest: actions vs. unique vehicles, the API-gap caveat, per-model splits identified as original-filing figures. Counterargument argued at full strength and conceded. Deductions: the 26V365 amendment rests on four aggregators' readings of NHTSA's current campaign record rather than an amended Part 573 document in hand; the article is honest about this in the disclaimer, but the evidence chain is one step removed from primary. And the Odyssey "knew since 2017" claim relies on secondary reporting (Schmidt & Clark / NextAppsZone) rather than the Part 573 chronology itself.

### 7. Data Presentation — 8.9/10
Numbers are correct throughout: table sums to 3,666,740; percentages check (28.6%, 26.3%, 17.3%, 55.0%, 0.46%, 2.83x); per-model splits quoted only where verified (26V721 sums to 635,808; 26V663 splits to 4,804). The table is the article's best data choice, and the amended-vs-filed distinction is carried in the disclaimer rather than smuggled into the prose. Deductions: the table carries no injury/claim column, so the harm data (8/25/1) lives only in prose; and two arithmetic errors (217, four years) were caught in pre-panel review rather than by the draft itself, which is what the panel is for, but they were errors in the submitted draft.

## Verdict
| Critic | Score |
|---|---|
| General Editor | 8.8 |
| Voice Coach | 8.7 |
| Ethics Reviewer | 9.0 |
| Social / Shareability | 8.8 |
| Legal Accuracy | 9.0 |
| Research Rigor | 8.9 |
| Data Presentation | 8.9 |
| **Average** | **8.87** |

**All 7 critics ≥ 8.5 and all hard gates pass → SHIP.** Round-0 pass. Known nits (tangled goo sentence, dense action paragraph, "Fairness demands the other side" house phrase, Ultium claim uncited, no harm column in the table, 26V365 amendment evidence one step from primary) are minor and do not block shipment.

# Critic Panel — #1672: Ford Explorer Headlight Fades to Dark (26V774)
**Round:** 0 — December 6, 2026
**Journalist:** Clara Rollover
**Verdict:** REVISE (Rigor 8.0 < 8.5)

## Hard gates (round 0, measured)
- Em dashes (literal `—`, whole file): 0 (max 3) — PASS
- Banned phrases: 0 — PASS
- "The" sentence starters: 7/61 = 11.5% (max 15%) — PASS
- CSS class: `class="story"` present; `../style.css` linked; no story-detail/story-content/story-page/story.css — PASS
- Sentence rhythm (sentence-rhythm-check.py --json): variance 478.1 (≥200), short 12.8% (≤15%), long 55.3% (≥15%) — PASS
- Hero: real JPEG, 1920x1280, first bytes FF D8, hash ddc7635d, `?v=ddc7635d` on img + og:image + twitter:image — PASS
- Word count (story-body): 1,326 (recent range: #1670 1,222; #1671 1,643) — PASS

## 1. General Editor — 8.5
Structure holds: hook lede, two pull stats, mechanism, timeline, counterargument, limitations, action section, references. Clara's consumer-advocate voice is consistent and the "sorting operation wearing a repair notice" line earns its place. Dings: lede says "last week" for a filing dated Nov 24 (posted Dec 3 — the posting was last week, the filing was 12 days ago; looseness a careful reader will catch), and "On paper is doing a lot of work there" is a clunky sentence that lands awkwardly after the zero-injury quote. Neither is fatal.

## 2. Voice Coach — 9.0
Distinct Clara voice throughout: direct, practical, angry on the reader's behalf, never swaps with Rex or Vin. No banned phrases. Rhythm metrics pass with margin. "You will not notice your own headlights dimming. Nobody does." is the article's best two-sentence run. Minor: the lede's second sentence runs ~70 words; the metrics absorb it, but a breath there would help.

## 3. Ethics Reviewer — 9.0
No fabrication, no victim-blaming, no overstated danger: the article states plainly that Ford reports zero crashes and zero injuries, and the counterargument is given at full strength rather than strawmanned. The limitations paragraph is honest about what "gradual fade" is inferred from. No ethical concerns.

## 4. Social / Shareability — 9.0
Hook travels: a headlight that fades so slowly you cannot see it happening. Two clean pull stats (154; 17). The VIN-check action gives readers something to do tonight. Headline is specific and unsettling without being clickbait. Would share.

## 5. Legal Accuracy — 8.5
Part 573 quotes verified against the filing as reported by Motoring Chronicle: 1% estimate, seven warranty claims, "not aware of any reports of accident or injury," cluster fault message, FMVSS 108, interim letters Dec 14-18, remedy Q2 2027, part RB5B-13W030-AG, supplier North American Lighting. Docked half a point: the 14-to-17 tally comparison is presented without its scope caveat in the article text (the delta includes 26V726, a Police Interceptor-only campaign filed Nov 2, which the earlier census did not count). The limitation paragraph covers the comparison only in general terms.

## 6. Research Rigor — 8.0 (BELOW GATE — revision required)
Original contribution is real: the fade-vs-failure distinction, the 154-of-15,356 math, the two-letter gap, the young age of the cars. But three factual slips, all date arithmetic:
1. **"The youngest affected Explorers were about four months old when the defect reached Ford's Critical Concern Review Group on October 9."** Wrong. Jul 21 to Oct 9 is 80 days, about two and a half months. Four months applies to the Nov 24 filing (126 days). The sentence conflates the two dates.
2. **"Three arrived in a month."** Wrong as stated. The 14-to-17 delta is three campaigns, but 26V726 was filed Nov 2, before the Nov 7-8 census, and is Police Interceptor-only; only 26V774 and 26V781 arrived after the census. The article must not present all three as post-census arrivals.
3. **"Four to six months after the warning."** The remedy window is Q2 2027; Dec 14 to Apr 1 is 108 days (about three and a half months), Dec 18 to Jun 30 is 194 days (about six and a half). Correct range is three to six months.
All three are fixable by rewording, not by re-reporting. Fix and re-score.

## 7. Data Presentation — 8.5
Pull stats are legible and sourced; the 1% math is shown, not asserted; the API query is cited with its endpoint. Docked half a point for the tally comparison: the pull-stat label says "up from 14 in this site's own census a month ago" without noting that the earlier census's list (verified in #1430's research file) did not include the Police Interceptor-only campaign. Add the scope note.

## Scores
| Critic | Score |
|---|---|
| General Editor | 8.5 |
| Voice Coach | 9.0 |
| Ethics Reviewer | 9.0 |
| Social / Shareability | 9.0 |
| Legal Accuracy | 8.5 |
| Research Rigor | 8.0 |
| Data Presentation | 8.5 |
| **Average** | **8.64** |

## Required revisions (round 1)
1. Fix the CCRG age: youngest cars ~2.5 months old at Oct 9 CCRG review; ~4 months old at Nov 24 filing.
2. Fix the tally: two campaigns arrived after the census (26V774, 26V781, both Nov 24); the third in the delta, 26V726, is Police Interceptor-only and predates the census. State the scope caveat in the body and the pull-stat label.
3. Fix the letter gap to "three to six months."
4. Tighten the lede: drop "last week" or anchor it to the Dec 3 posting.
5. Optional: smooth "On paper is doing a lot of work there."

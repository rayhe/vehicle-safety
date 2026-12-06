# Critic Panel — #1661: Waymo Fixed the School-Bus Problem. Then It Happened Again.
## Round 0 — Clara Rollover — December 5, 2026

## Hard gates (regex = source of truth)
- Em dashes in article HTML: **0** (max 3) — PASS
- Banned phrases ("Here's the thing", "The kicker", "paradigm shift", "game-changer", "deep dive", "unpack", plus site list): **0** — PASS
- "The" sentence starters (story body): **4 of 52 (7.7%)** (max 15%) — PASS
- CSS class: `class="story"`, links `../style.css`, no `story.css` — PASS
- Hero: real JPEG (FF D8), 1920x1280, md5 44f44044, `?v=44f44044` on og:image, twitter:image, hero img — PASS
- Sentence rhythm: variance 284.8 (>= 200), short 13.3% (<= 15%), long 48.3% (>= 15%) — PASS
- Word count: 1,024 (body)

## 1. General Editor — 8.6/10
Lede lands the paradox in the first sentence and the bolded stat is the news, not throat-clearing. Structure is clean: the query, the timeline, the root cause, the January incident, the counterargument, the two failure modes, the action. The "timeline is the indictment" paragraph is the strongest section and earns its length. Deductions: at 1,024 words this is long for the format; the counterargument paragraph and the two-failure-modes paragraph overlap on the human layer and could be one tighter section; the final paragraph carries three separate pieces of advice plus a closing question, which is a lot for one landing. None of it is worth a revision round on its own.

## 2. Voice Coach — 8.7/10
Distinctly Clara: direct, practical, angry on behalf of consumers, not on behalf of the data. "Read that sentence twice." "No dealer visits. No owner letters." "A robotaxi's confusion does not change your obligation, and it never will." No banned phrases, no em dashes, "The" starters 7.7%, rhythm passes with variance 284.8. One nit: "Here is the part that should worry you more than the code" is throat-clearing before a paragraph that does not need it; the paragraph's first real sentence could open it. Another nit: "the timeline is the indictment" is the best line in the piece and it arrives in paragraph two; it could have carried the lede. Not defects.

## 3. Ethics Reviewer — 9.0/10
Children are the protected class here and the article handles that without exploiting them: no graphic content, no invented close calls, and the no-collisions-no-injuries fact is stated plainly rather than buried. No self-congratulation, no moralizing about parents who let kids ride in robotaxis. Waymo's defense is given full strength and quoted directly. No issues.

## 4. Social Shareability — 8.7/10
Headline is the share: a fix that did not fix is a story anyone can retell in one sentence. Pull stat "94.4%" is clean and quotable. The Michigan remote-agent detail is the second share trigger, the kind of fact that travels on its own. Deduction: no second pull stat or timeline table; a reader who wants the dates has to read the prose, and at 1,024 words this is a long read for social skimming. Site format is consistent with prior articles, so this is a nit, not a fail.

## 5. Legal Accuracy — 8.7/10
All load-bearing claims trace to cited sources: the NHTSA 25E084 recall letter (direct PDF), the RQ26006 resume (quoted text, linked to the NHTSA recalls database parent page per the guide's fallback rule since the direct resume PDF URL was not verified), the Waymo Part 573 report, the NTSB preliminary findings via theautowire, the Austin ISD letter via the ODI file, and the Waymo statement via the Arizona Republic. The California DMV freeway ban is in the research notes but correctly kept out of the article, since it was not separately verified to the same standard. No defamation exposure: every comparative claim is a cited count, date, or quoted agency statement. Deduction: the RQ26006 quotes reach the reader through secondary reporting rather than a direct ODI document link; a direct link would be better when one is confirmed.

## 6. Research Rigor — 8.9/10
Three original contributions, all shown with inputs: the 94.4% fleet-coverage calculation (2,895 / 3,067), the 23-day fix-before-paperwork inversion (remedy complete November 17, 2025; recall filed December 10, 2025), and the two-failure-modes analysis (2025 code failure vs 2026 human-override failure) with the observation that recall law covers the first and barely touches the second. Limitations are stated at full strength in-body and in the disclaimer: the incident count behind "majority after the remedy date" is not public, the 172-vehicle gap is unexplained, Waymo's no-citations claim is unconfirmed, and no collisions have been reported. Strongest counterargument gets its own paragraph and is conceded as "not nothing." Deduction: the "majority" finding rests on NHTSA's summary rather than a public count, so the article's central claim inherits the agency's opacity; the article says so, but it cannot fix it.

## 7. Data Presentation — 8.6/10
Numbers arrive with their denominators attached (2,895 of 3,067, 94.4%, 12 citations, 19 incidents, 5 after the assurance letter, 23 days). Pull stat is the right number. Methodology and ratio inputs are spelled out in the disclaimer. Deduction: the September 2025 to November 2026 timeline is delivered as prose; a compact timeline list would serve the skimming reader better, especially since the dates are the argument. Consistent with site style; not a fail.

## Verdict
- General Editor: 8.6
- Voice Coach: 8.7
- Ethics Reviewer: 9.0
- Social Shareability: 8.7
- Legal Accuracy: 8.7
- Research Rigor: 8.9
- Data Presentation: 8.6
- **Average: 8.74 — all 7 critics >= 8.5, all hard gates pass.**
- **VERDICT: SHIP (round 0, no revision required)**
- No pre-panel fixes required: gates passed on the first draft (em 0, banned 0, The 7.7%, rhythm PASS, hero JPEG 1920x1280 hash 44f44044).

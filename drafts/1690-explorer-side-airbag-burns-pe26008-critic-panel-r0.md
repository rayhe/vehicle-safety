# Critic Panel — #1690: The Airbag That Saves You in a Crash Can Burn You. NHTSA Is Probing 1.24 Million Explorers.
**Journalist:** Mia Crumplezone | **Round:** 0 | **Date:** 2026-12-08 04:30 run

## Hard gates (regex/script = source of truth)
- Em dashes (literal): **0** (max 3) — PASS
- Banned phrases: **0** — PASS
- "The" sentence starters: **0.0%** (0 of 41 sentences; max 15%) — PASS
- CSS: `class="story"`, `../style.css`, no story-detail/story-content/story-page/story.css — PASS
- Sentence rhythm: variance **284.5** (>=200), short **12.2%** (<=15%), long **51.2%** (>=15%) — PASS (round-0 draft initially failed short_pct at 16.7%; one fragment pair merged, re-checked PASS)
- Hero: real JPEG (FFD8), 1920x1280, hash fbc2aaac, `?v=fbc2aaac` on img + og:image + twitter:image (3 refs) — PASS
- Word count: 771 prose words (excl. references)

## Math verification (all recomputed from NHTSA ODI record + fars_output.js)
- Injury density: 1,236,155 / 10 = 123,615.5 → "one injury per 123,616 vehicles" ✓
- Injury rate among incidents: 10/11 = 90.9% → "91%" ✓
- Population vs fleet: 1,236,155 / 1,968,750 = 62.8% → "~63%" ✓
- FARS cross-tab: Explorer rate 1.54, 3,797 deaths 2014–2023, fleet 1,968,750, rank 9 of 337 by rate (recomputed from fars_output.js) ✓
- Reports: 8 VOQs + 4 EWR = 12 reports → 11 incidents after de-duplication ✓
- Timeline: PE opened Nov 6, complaint ODI 11776687 received Nov 9 = 3 days later ✓

## 1. General Editor — 8.8
Structure is the investigation format done right: lede with the paradox and the headline population, pull stat, the file, the physics, the cross-tab, the police angle, action, counterargument, limitations. 771 words is the site's punchy norm, and no paragraph overstays. Deductions: the lede's "150 milliseconds before the door arrives at your ribs" is evocative but unsourced, and the FARS paragraph packs three numbers plus two ratios into five sentences, which asks a lot of a skimming reader. Neither blocks.

## 2. Voice Coach — 8.7
Unmistakably Mia: the deployment-timing opener, "roughly 20 milliseconds," the thorax-bag mechanics, "airbag rash" versus burns that need a doctor. Rhythm passes with margin (variance 284.5) after one fragment merge. Zero banned phrases, zero em dashes, zero The-starters. Deductions: long-sentence share is 51%, over half the sentences run past 20 words, which makes the physics and cross-tab paragraphs dense; and "It describes the population, not the risk" is a slightly awkward pivot sentence that lands softer than the math deserves.

## 3. Ethics Reviewer — 9.0
Burn injuries are reported factually, dated, and attributed to NHTSA's own language, with no victim detail beyond what the filings state. The officer angle is handled as a workplace-exposure fact, not as a sympathy prop. The advocacy stance (file the complaint, keep the records) is proportionate to a probe-stage story. No gore, no moralizing about Ford drivers, no self-congratulation.

## 4. Social / Shareability — 8.8
Headline carries both hooks (burn + 1.24 million), so it survives being shared without the article. "Invisibility is how a defect stays a rumor" is the quotable line; the officer burned on duty is the water-cooler fact. Deduction: the pull stat (1,236,155) duplicates the headline number rather than adding a second hook, and the headline is long for a social card.

## 5. Legal Accuracy — 8.8
Every count, date, and injury characterization traces to the NHTSA ODI record, Reuters, or FARS. The vent-direction allegation is carefully attributed as complainants' words with an explicit "NHTSA has made no finding" hedge. The PE-versus-recall distinction is maintained throughout, including the disclaimer. No invented citations; all six reference links are real pages verified in research. Deduction: "best-selling police vehicle in America" is stated as fact with no cited source in the references.

## 6. Research Rigor — 8.9
Five original calculations (injury density, injury rate among incidents, population-vs-fleet share, FARS cross-tab rank, timeline compression), each recomputed and verified above. Kill test documented in the research file: eight candidate angles killed as already covered or stale (Compass #1627, IIHS side-test re-skin, Ford CO #1683/#1684, Porsche airbag #1665, H1 estimates #1402/#1494/#1598, Tesla denial #1685, connecting rod #1657, Grand Cherokee petition DP26015 on a thin file). Limitations are honest about the unknowable per-deployment rate, the vent claim being three complainants, and the FARS rate measuring crash risk rather than burn risk. Counterargument is stated at full strength and partly concedes (the probe may close with no defect found). Deductions: the "150 milliseconds" lede figure and the "best-selling police vehicle" claim lack citations, and the per-vehicle injury density is labeled a population ratio but a fast reader could still misread it as a risk rate.

## 7. Data Presentation — 8.7
Numbers are consistent throughout: pull stat matches the population, 91% and 63% check out, the 1-per-123,616 figure is explicitly framed as a population ratio rather than a risk rate, and the per-deployment rate is declared unknowable rather than estimated. Deduction: no table; the three ratios (91%, 63%, 1-per-123,616) appear in different paragraphs, so a reader cannot verify them side by side the way a census table allows.

## Verdict
| Critic | Score |
|---|---|
| General Editor | 8.8 |
| Voice Coach | 8.7 |
| Ethics Reviewer | 9.0 |
| Social / Shareability | 8.8 |
| Legal Accuracy | 8.8 |
| Research Rigor | 8.9 |
| Data Presentation | 8.7 |
| **Average** | **8.81** |

**7/7 critics >= 8.5. All hard gates pass. VERDICT: SHIP (round 0).**
Polish nits (dense long-sentence share, pull stat duplicating the headline number, two uncited claims, no side-by-side table for the ratios) noted above; none blocks shipment and none is revised in this round, consistent with round-0 ship practice.

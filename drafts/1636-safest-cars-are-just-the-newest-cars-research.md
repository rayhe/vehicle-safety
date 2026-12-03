# Research — #1636: The safest cars in America are just the newest ones

**Slug:** `1636-safest-cars-are-just-the-newest-cars`
**Journalist:** Vin Wreckage (existential dread columnist — paradoxes, counterintuitive findings; "Here's a fun fact that will ruin your morning commute.")
**Kicker:** Existential Dread
**Date:** December 3, 2026

## Angle (1–2 sentences)
Rank the 337 models in this site's FARS 2014–2023 file by death rate and the "safest" list is a new-car showroom: Model Y, Telluride, Model 3, Palisade. Cross-tab the rate against how many model-year cohorts each nameplate actually had in the window and the ranking collapses into an exposure artifact — models with 20+ cohorts average a rate of 1.44, models with 1–5 cohorts average 0.08, an 18-fold gradient that holds inside SUVs (11.6x) and sedans (10.6x) alike. The safest cars aren't 18 times safer. They just showed up late.

## Self-critique gate
- Surprising after 1,635 articles? Yes. The site has attacked its own denominator before — #52 exposed the 52 fleet-size bins — but nobody has run the exposure-window cross-tab: rate vs. number of model-year cohorts present in the 2014–2023 window. #1635 noted a model-year-window effect in passing (Camry/Malibu IIHS gap collapsing in pooled FARS) but never quantified it; the 18x gradient, the within-class replication, and the national-rate contradiction are all new calculations.
- Real data with sources? Yes: the site's own FARS file (337 models, 2014–2023) for the cross-tab; NHTSA national fatality rate per 100M VMT (1.08 in 2014 → 1.26 in 2023) for the contradiction; IIHS Farmer & Lund (2015) and the IIHS 2015/2023 driver-death-rate releases for the genuine-improvement scale (~2x over 25 years; improvement reversing after 2011).
- Distinct voice? Vin: cosmic absurdity, the ranking itself is the joke. The punchline writes itself — a leaderboard that mostly measures birthdays.

## Kill test — PASS
- **Duplicate screen (queue titles + drafts + stories grep, Dec 3, 2026):** zero hits for "exposure window", "cohort", "newest cars" as a subject. Nearest neighbors:
  - #52 (fleet bins / denominator problem) — same family (our own rates are built on guesses) but a different mechanism: fleet-size binning, not time/exposure. This article cites #52 as prior coverage and builds on it.
  - #1635 (five-star car, other-driver rate 94) — noted a window effect in one paragraph; different finding (own-vs-other split), different headline stat (18.8x own/other).
  - #897 (drunkest drivers, safest cars, zero correlation) — impairment vs. safety, different question.
  - #811 (Model Y 19-bolt recall) — a recall story, not a rate story.
  - #818 (school bus safest ride) — "safest" in the title, different subject entirely.
  - #997 (recalls 29 million, record-low deaths) — aggregate death counts, not per-model rates.
- Killed this run, already covered or stale:
  - Ford CO recall 26V782 — #1631.
  - Nov 24–25 six-recall batch — #1634.
  - Jeep Compass 26V772 — #1627.
  - Porsche/BMW airbags — #1633.
  - Genesis GV80 ball joint — #1632.
  - BMW X3 pedestrian-perfect — #1624.
  - Tesla Cybercab audit — #822/#844/#949/#1113/#1427.

## Facts (all verified Dec 3, 2026)

### The cross-tab (original calculation, fars_output.js, FARS 2014–2023, 337 models)
- Method: for each of the 149 models with estimated fleet > 300,000, counted distinct model-year cohorts appearing in fatal crashes in the FARS_MODEL_YEAR table, and grouped by cohort count. Rate = deaths per 100M VMT (estimated, as stored in the file).
- **Mean death rate by cohort bucket (fleet > 300k):**
  - 20+ cohorts: n=69, mean **1.435**, median 1.16
  - 10–19 cohorts: n=49, mean **0.830**, median 0.58
  - 6–9 cohorts: n=16, mean **0.318**, median 0.19
  - 1–5 cohorts: n=15, mean **0.079**, median 0.06
- **18x:** 1.435 / 0.079 = 18.2. Median-to-median: 1.16 / 0.06 = 19x.
- **Within-class replication (kills the class-mix objection):**
  - SUVs only: 20+ cohorts mean 0.948 (n=26) vs 1–5 cohorts mean 0.082 (n=12) — **11.6x**.
  - Sedans only: 20+ cohorts mean 1.797 (n=26) vs 1–5 cohorts mean 0.170 (n=1, the Model 3) — 10.6x, small-n caveat stated.
- **The extremes sort perfectly by age:**
  - 10 of the 11 models with rate < 0.10 have 6 or fewer cohorts.
  - All 24 models with rate ≥ 2.00 have 10 or more cohorts.
- **The "safest" list (fleet > 300k, lowest rates):** Tesla Model Y 0.03 (57 deaths, fleet 1,750,000, 4 cohorts: 2020–2023); Kia Telluride 0.04 (31 deaths, 612,500, 4 cohorts: 2020–2023); Tesla Model 3 0.05 (92 deaths, 1,575,000, 6 cohorts: 2018–2023); Hyundai Palisade 0.06 (38 deaths, 525,000, 4 cohorts); Volkswagen Atlas 0.06 (26 deaths, 350,000, 2 cohorts); Subaru Crosstrek 0.08 (86 deaths, 875,000, 7 cohorts).
- **The other end:** Ford Mustang 6.02 (2,739 deaths, 39 cohorts); Chevrolet Impala 5.00 (3,774 deaths, 28 cohorts); Chevrolet Camaro 3.44 (1,204 deaths, 31 cohorts); Honda Accord 3.07 (7,102 deaths, 37 cohorts).
- **Exclusions (data gaps, noted in the article):** Ram 3500 (rate 0.00, 0 deaths, 0 cohorts in the model-year table) and Ford Bronco (0.05, 0 cohorts) have no model-year rows at all — a file gap, not a safety finding. They are left out of the "safest" list. Dodge Caravan (0.04, 1 cohort) is a discontinued model with a residual fleet; mentioned only in passing.
- **Mechanism:** the rate denominator (fleet × average annual miles from NHTS) treats the current fleet as if it existed for the whole decade. A model launched in 2020 contributes deaths from ~4 years but gets a denominator built from its present-day fleet. The numerator is short; the denominator is full-size. The rate is biased down by roughly the share of the window the model missed.
- **Crosstrek, the exception that tests the rule:** 7 cohorts and still 0.08, well below its bucket mean of 0.318. Newness explains most of the gradient, but not all of it — some of these cars really are safer. The article will say so.

### The contradiction (external sources)
- **National fatality rate per 100M VMT, NHTSA:** 1.08 in 2014 → 1.26 in 2023, a 17% *increase* over the exact window. The roads got more dangerous per mile while the "safest" models posted rates 18x below the old guard. If engineering improvement were driving the gradient, the national rate would have fallen. It rose. (NHTSA Crash•Stats DOT HS 813 800 / 813 762; 2023 rate 1.26, 2022 1.34, 2021 1.38, 2014 1.08.)
- **IIHS, Farmer & Lund (2015), "The effects of vehicle redesign on the risk of driver death":** by the 2009 model year, car driver fatality risk had declined 51% from its 1994 high, pickups 61% from the 1988 high, SUVs 79% from the 1988 high; 2009-model risk was about half that of 1984 models. Genuine design improvement over 25 years: roughly **2x**, not 18x.
- **IIHS Status Report, Jan 29, 2015:** 2011 models averaged 28 driver deaths per million registered vehicle years, down from 48 for 2008 models — a ~42% improvement in three model years. Real, and real fast, and still an order of magnitude short of 18x.
- **IIHS 2023 driver death rates (2020 models):** the average driver death rate *rose* to 38 per million registered vehicle years, from 36 for 2017 models and the low of 28 for 2011 models. The improvement stalled and reversed in the most recent cohort — the opposite of what an 18x gradient would need.

### Prior coverage on this site
- #52, "Every Death Rate on This Site Is Built on 52 Guesses" (Vin Wreckage, Aug 1, 2026): the fleet-size denominator problem. This article is the sequel — the time denominator problem — and cites it.

## Original math (computed for this article)
- **18x:** mean rate 20+ cohorts (1.435) / mean rate 1–5 cohorts (0.079).
- **19x:** median-to-median (1.16 / 0.06).
- **11.6x:** SUV-only gradient (0.948 / 0.082).
- **102x:** Honda Accord (3.07) vs Tesla Model Y (0.03) — the most misleading single comparison on the list; used as color with the class/age caveat attached.
- **+17%:** national fatality rate per 100M VMT, 2014 (1.08) to 2023 (1.26).
- **~2x:** IIHS-estimated genuine design improvement, 1984 → 2009 model years.
- **10 of 11 / 24 of 24:** the cohort sorting of the rate extremes.

## Limitations (for the article)
- Cohort count is distinct model years appearing in fatal crashes, not a clean "years on sale" measure: low-death models show fewer cohorts partly because they had fewer fatal crashes to record. The bucket means (n=15–69) are robust; individual cohort counts for low-death models (Atlas 2, NX 2) are noisy and will not be over-interpreted.
- The VMT denominator is estimated (fleet × NHTS average miles), per #52 — the same binning caveat applies, and the two biases compound for new models.
- Newer cars genuinely are safer (AEB, better structures, ESC universal since 2012) — the article's claim is about the *size* of the gradient, not that new cars are unsafe. The Crosstrek case and the IIHS 2011-vs-2008 improvement are the evidence for the genuine part.
- Driver demographics confound the comparison: new-car buyers skew older and wealthier, both associated with lower crash risk; the data cannot separate driver from vehicle here.
- FARS counts deaths in crashes involving the model (occupants and others); the per-model rate is the site's established estimator, not an IIHS-style driver-only rate.

## Strongest counterargument (for the article)
- The gradient is mostly real improvement, not artifact: a 2023 car has automatic emergency braking, a stiffer cage, and six airbags as standard, while a 2005 Accord has none of that; of course the new car kills fewer people per mile, and IIHS's own data shows 2011 models 42% safer than 2008 models in just three model years — compound that over a decade of redesigns and a huge gap is exactly what you'd expect. Add that new cars are bought by older, richer, more careful drivers, and the "safest" list is simply telling the truth. The article will state this at full strength, then answer it: the IIHS improvement curve tops out near 2x over 25 years and actually reversed after 2011, the national per-mile rate rose 17% across the window, and no compounding of real improvements reaches 18x — the gap between 2x and 18x is the artifact, and it is most of the gradient. The honest statement is that the list measures a mixture, and the mixture is mostly birthday.

## Primary sources (3+)
1. NHTSA, Fatality Analysis Reporting System (FARS) 2014–2023, via this site's fars_output.js (337 models; cross-tab computed Dec 3, 2026). https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars
2. NHTSA Crash•Stats, "Early Estimate of Motor Vehicle Traffic Fatalities and Fatality Rate in 2025" (DOT HS 813 800) and "Summary of Motor Vehicle Traffic Crashes: 2023 Data" (DOT HS 813 762) — national rate 1.08 (2014) → 1.26 (2023). https://crashstats.nhtsa.dot.gov/Api/Public/Publication/813800
3. IIHS, Farmer & Lund (2015), "The effects of vehicle redesign on the risk of driver death," Traffic Injury Prevention. https://www.iihs.org/research-areas/bibliography/ref/2073
4. IIHS, "Improved vehicle designs bring down death rates," Status Report Vol. 50, No. 1, Jan 29, 2015 (2011 models: 28 deaths per million registered vehicle years vs 48 for 2008). https://www.iihs.org/news/detail/improved-vehicle-designs-bring-down-death-rates
5. IIHS, driver death rates by make and model (2020 models; average 38 per million registered vehicle years, up from 28 for 2011). https://www.iihs.org/topics/fatality-statistics
6. This site, #52, "Every Death Rate on This Site Is Built on 52 Guesses" (prior denominator coverage). https://vehicle-safety.org/stories/52-fleet-bins-denominator-problem.html

## Headline options
- "The Safest Cars in America Are Just the Newest Ones"
- "Every 'Safest Car' List Is a List of Cars That Barely Existed"
- "The Model Y Isn't 100 Times Safer Than an Accord. It Just Showed Up Late."

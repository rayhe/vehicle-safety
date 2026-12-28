# 1924 Research: Lane keeping and the impossible control group

Journalist: Axle McScatter (data/methodology beat; rotation after Clara Rollover)
Slug: 1924-lane-keeping-rear-ended-27-percent

## Kill test
Genuinely newsworthy as a methods story with consumer stakes: a 2026 PARTS/FARS analysis of 98 million vehicles found lane keeping assistance (LKA) associated with 35% fewer fatal single-vehicle road departures in a VMT-based Poisson model, and also 27% fewer fatal rear-end-struck crashes, a crash type LKA should not prevent because the equipped vehicle is the one being hit. The authors themselves conclude current data and methods cannot isolate LKA's contribution to fatal-crash reductions. Duplicate check 2026-12-28: no queued slug/title contains lane-keeping, rear-end, rear-struck, or confounding; only lane hit is #1542 PACCAR radar.

## Primary sources (3+)
1. Gorman et al., "Real-World Effectiveness of Lane Keeping Assistance Systems Using FARS," ESV Paper 26-0154, Jan 30, 2026. FARS 2019-2023 linked to OEM equipage for 98M vehicles, 168 models, MY2015-2023, 9 manufacturers. https://static.nhtsa.gov/esv/pdf/ESV/Proceedings/28/ESV26-154.pdf
   - Poisson VMT model: fatal single-vehicle road departure, no maneuver: 35% reduction (95% CI 28-41); maneuver 33% (6-52); same-direction drifting 45% (3-69); opposite direction no maneuver 37% (29-45).
   - Fatal rear-end struck (system-irrelevant control): 27.2% reduction, table rounds 27% (16-37), significant.
   - QIE model: fatal no-maneuver road departure 10% (-7 to 24), non-significant; maneuver 4% (-51 to 39).
   - Authors' adjusted VMT estimate dividing by control risk ratio: road departure no maneuver falls to 10% (raw risk ratio 0.653, adjusted 0.897); maneuver 8%; opposite direction 14%.
   - Prior PARTS: all crashes 5% (3-7), injury 9% (5-13), fatal+serious 6% (-2 to 13). Leslie GM: all 9% (2-16) at speed limit >=30.
   - Customer-selected LKA usage varies 35% to 97% across implementations/time, making Poisson estimates implausible, up to about 70% implied for fatal road departures among actual users.
   - Limitations: equipage at manufacture only, no on/off or availability at crash; implementation and operational-domain variation not captured; FARS police-report limits; VMT estimated by segment/age/year/driver age only, no roadway, weather, behavior; fatal crashes cluster with impairment, speeding, unbelted occupants.
   - Conclusion verbatim in substance: estimates substantially higher than prior research or engineering expectations; system-irrelevant scenarios positive; confounding unexplained; current data/methods insufficient to isolate LKA contribution.
2. Scharber, NHTSA DOT HS 813 663, Dec 2024. FARS 2016-2022: LKA-equipped models 24% (2-42) less likely in fatal road-departure crashes; PARTS paper cites QIE variant at 26% (4-43) for posted limits >=40 mph, standard equipage only. https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813663
3. Cicchino, IIHS, Aug 23, 2017 / Accident Analysis & Prevention 2018. Lane departure warning (warning only, older fleet): relevant crashes -11% all severities, -21% injury, controlling demographics; unadjusted fatal -86% on too few fatal crashes to model. https://www.iihs.org/news/detail/stay-within-the-lines-lane-departure-warning-blind-spot-detection-help-drivers-avoid-trouble and https://pubmed.ncbi.nlm.nih.gov/30121111/
4. PARTS Nov 2025 injury-crash report (98M vehicles, MY2015-2023) for prior 5%/9% estimates. https://www.mitre.org/sites/default/files/2025-11/PR-25-3048-PARTS-Effectiveness-of-Advanced-Driver-Assistance-Systems-Nov-2025.pdf

## Original calculation
Control-adjusted check, reproducing authors' Table 8: raw road-departure risk ratio 0.653 divided by rear-end-struck risk ratio 0.728 (1 - 0.272) = 0.897, a 10.3% reduction, matching QIE point estimate of 10%. Two very different exposure methods converge near 10% once the impossible control benefit is removed, and both sit beside prior PARTS injury estimate of 9%. That convergence, not the headline 35%, is the defensible number, with wide uncertainty.

## Counterargument at full strength
LKA plausibly does prevent some fatal departures: steering intervention acts exactly on drift, prior police-reported studies consistently find single-digit reductions, NHTSA's narrower standard-equipage/high-speed-limit analysis found 26%, and fatal departures may be more preventable than minor ones because drift at speed is the mechanism. Equipped vehicles may also brake or be newer in ways that genuinely reduce being struck fatally, so the control is imperfect rather than pure placebo. None of that rescues 35% as a causal estimate.

## Actionable
Shoppers: treat lane keeping as a modest backup, roughly single-digit to about 10% in relevant-crash studies, not a 35% fatality shield. Keep it on, test whether its warnings annoy you into disabling it, and prioritize AEB and belt use, where effects are larger and better identified. Regulators and automakers: publish equipage, activation, and exposure data that can separate driver selection from system effect before crediting fatal-crash claims.

# #1959 Research: Twenty nameplates, 46.3 percent of occupant deaths

Journalist: Axle McScatter (By The Numbers)
Date: 2026-12-31

## Kill test
PASS. Novel metric computed this run from fars_output.js (337 models, FARS 2014-2023 occupant deaths): concentration curve. Top 5 models 20.3% of dataset deaths, top 10 31.6%, top 20 46.3%, top 50 69.1%, top 100 85.2%. Bottom 168 models combined 5.77%. Median model 163 deaths. Duplicate screen: no concentration/top-N share title in queue; killed Range Rover toe links 26V830 (#1878), Toyota hybrid 26V816 (#1776/#1895), Volvo VNRE 26V828 (#1930), BMW X5 (#1874), Keystone cooktop (#1881).

## Primary sources (3+)
1. NHTSA FARS 2014-2023 via fars_output.js / fars_process.py (occupant deaths by make/model, 337 models with 50+ deaths). https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars
2. IIHS fatality statistics (rates context, vehicle size/weight). https://www.iihs.org/topics/fatality-statistics
3. NHTSA recall lookup (actionable VIN check). https://www.nhtsa.gov/recalls
4. IIHS vehicle ratings. https://www.iihs.org/ratings

## Computed (this run, node over fars_output.js)
- Total dataset deaths 191,193; fleet estimate 171,465,000; VMT estimate 2,102,426 million.
- Top 10: 60,478 deaths (31.6%) on 17.6% of fleet, 18.1% of VMT.
- Top 20: 88,481 deaths (46.3%) on 24.7% of fleet, 25.2% of VMT. Death share / VMT share = 1.84x.
- Top 50: 132,128 (69.1%), fleet 42.2%, VMT 42.8%.
- Top 20 list: Silverado 9,591 (rate 1.25), F-150 9,194 (1.04), Accord 7,102 (3.07), Civic 6,553 (2.25), Camry 6,328 (2.03), Corolla 4,945 (1.85), Altima 4,787 (2.88), Ram 4,407 (0.78), Explorer 3,797 (1.54), Impala 3,774 (5.00), Malibu 3,465, Sierra 3,337, Ranger 3,089, Focus 3,046, Mustang 2,739 (6.02), Tahoe 2,592, Sentra 2,571, TrailBlazer 2,473, Elantra 2,407, Escape 2,284.
- Makes: Chevrolet 35,905 (18.8%), Ford 34,954 (18.3%); two makes 37.1%.
- Classes: Sedan 89,127 deaths / 145 models; SUV 46,442 / 121; Pickup 41,593 / 26; Van 7,897 / 28; Sports Car 6,134 / 17.
- Counterargument: concentration largely tracks sales, age, exposure; top trucks have low per-mile rates (Ram 0.78, F-150 1.04); fleet/VMT estimates crude for discontinued models (Impala), inflating death-vs-fleet gap; dataset excludes models under 50 deaths and non-occupant deaths, so shares are within-dataset, not all US road deaths.
- Leverage math: a 10% occupant-death cut in top 20 alone = 8,848 deaths over a decade in-dataset, more than entire Van class (7,897) or Sports Car class (6,134).

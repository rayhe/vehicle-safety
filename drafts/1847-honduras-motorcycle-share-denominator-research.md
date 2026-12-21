# Research #1847: Honduras motorcycle share denominator

Journalist: Axle McScatter (data/methodology). Kicker: By The Numbers.
Kill test: PASS. Honduras passed its full-2025 DNVT toll by Dec 13, 2026, and the official motorcycle share printed Dec 14 does not divide by the official death total printed in the same story. Original arithmetic below; no prior Honduras article in queue (grep 0).

## Primary / official-adjacent sources
1. Diario Nacional de Honduras (dnh.gob.hn), Dec 14, 2026: DNVT 1,926 deaths in 2026, 3,900 injured, 18,000+ crashes; spokesman Cesar Aguilar: 895 motorcyclists dead = "42.31% of fatal victims"; 20,000+ alcohol sanctions; 26 weekend deaths (fire major Sergio Madrid). https://dnh.gob.hn/diario/accidentes-de-transito-dejan-26-fallecidos-durante-el-fin-de-semana-en-honduras
2. Centroamerica360, Dec 14, 2026: 1,926 deaths Jan 1-Dec 13, 18,000+ crashes, ~3,900 injured, already 32 above full-2025 DNVT 1,894; motorcyclists >40%; PAHO motorcyclist share 12% (2009) to 27% (2021); 20,000+ alcohol sanctions. https://centroamerica360.com/region/honduras-registra-casi-6-muertes-al-dia-por-accidentes-de-transito/
3. Honduras al 100, Dec 18, 2026: first Public Road Safety Policy to be presented Jan 2027; DNVT "6 to 7 deaths daily"; "at close of 2026" 19,000+ crashes and 1,953 deaths (printed Dec 18, before close); proposed road-safety observatory; Congress drafting new law replacing 2005 legislation, 25+ institutions. https://www.hondurasal100.hn/nacionales-hn100/honduras-presentar%C3%A1-pol%C3%ADtica-de-seguridad-vial-en-enero
4. UNAH ONV (IUDPAS), 2026 report summary: 2025 traffic deaths 2,029 (+7.6% vs 2024); Jan-Jun 2026 1,018 (50.2% of 2025), ~169.7/month, hypothetical close 2,036; 2025 motorcycle drivers 879 (43.3%), pedestrians 491 (24.2%), men 86.7%, ages 15-34 47.7%; 105 drivers aged 13-17 died in 2025 (100 motorcycle, 5 vehicle), +64.1% vs 2024; Cortes 408, Francisco Morazan 365, Comayagua 168, Yoro 141 = 53.3%; human factor 69.8% (1,416); weekends 41.5% of events. https://blogs.unah.edu.hn/presencia-universitaria/muertes-por-eventos-de-transito-mantienen-ritmo-que-podria-superar-las-cifras-de-2025
5. UNAH ONV, earlier summary: homicides 4,082 (2019) to 2,332 (2025); traffic deaths 1,276 (2020) to 1,899 (2025) in this summary (conflicts with 2,029 above, likely revision/definition); 10,697 traffic deaths 2020-2025, avg 1,783/yr; motorcycle driver+passenger 37.4% of period deaths (3,563 + 537); pedestrians 2,734 (25.6%); human factor 72.4%; ONV recommends dealers sell motorcycle+helmet+third-party insurance as one package; family costs 100k-200k lempiras. https://blogs.unah.edu.hn/presencia-universitaria/honduras-homicidios-bajan-pero-muertes-por-accidentes-de-transito-se-mantienen-altas/
6. WHO Global status report 2023, Honduras profile: reported fatalities 1,743 (2021); WHO estimate 1,904 (95% CI 1,746-2,063), 18.5 per 100,000; registered vehicles 2,249,986 (2021). https://cdn.who.int/media/docs/default-source/country-profiles/road-safety/road-safety-2023-hnd.pdf?sfvrsn=9fd26ab1_3&
7. TNH (state TV), early Dec 2026: 859 motorcyclists dead in 2026; Honduras passed 1,850 deaths at November close, ~46.4% motorcyclists. https://tnh.gob.hn/television/transito-insta-a-motociclistas-a-respetar-la-ley-ante-ola-de-fallecimientos

## Original arithmetic
- 895 / 1,926 = 46.5%, not 42.31%. Implied denominator 895 / 0.4231 = 2,115, which is 189 deaths above the printed total and close to a plausible full-year ONV-style count, not the DNVT count in the same paragraph.
- November check: 859 / 1,853 = 46.4%, matching TNH. So share did not fall 4 points in two weeks while motorcycle deaths rose by 36; denominator changed or percentage is stale/wrong.
- Pace: 1,926 deaths in 347 days (to Dec 13) = 5.55/day, annualizing to ~2,026. Headline "almost 6 a day" and DNVT "6 to 7 daily" both overstate the printed pace; 6/day would need 2,082 by Dec 13.
- Dec 18 figure 1,953 in 352 days = 5.55/day, annualizes to ~2,025, essentially the ONV 2025 total of 2,029. DNVT series and ONV series differ by 135 deaths for 2025 (1,894 vs 2,029, 7.1%).
- Homicide gap: 2,332 homicides (2025) minus 2,029 traffic = 303. Homicides fell 42.9% from 2019; traffic rose 48.8% (1,276 to 1,899) or 59.0% (to 2,029) from 2020, depending which ONV summary. State both, flag revision.
- Motorcycle drivers + pedestrians 2025: 879 + 491 = 1,370 = 67.5% of 2,029. Two of three dead were outside a car body, before counting motorcycle passengers.
- Teen drivers: 105 aged 13-17, +64.1% implies ~64 in 2024.
- Alcohol sanctions 20,199 (Nov report) / 1,926 deaths = 10.5 sanctions per death; enforcement volume is not obviously the binding constraint.

## Counterargument / limitations
- Exposure: motorcycle fleet growth could raise counts while per-rider risk falls; no 2026 registered-motorcycle denominator in sources. WHO 2021 vehicle total only.
- Definitions differ (DNVT vs ONV vs SEPOL; at-scene vs 30-day), so cross-series comparisons are flagged, not merged.
- 42.31% could be a transcription error by the outlet rather than DNVT; attribute as printed, note spokesman attribution.
- Weekend share is events, not deaths. Human-factor coding is police/ONV attribution, not causal proof.

## Actionable
- Riders: helmet for driver and passenger, no underage riding, weekend/night caution; buyers demand helmet+insurance bundle ONV proposes.
- Officials: publish one reconciled series with denominator, road-user split incl. passengers, and 30-day definition before Jan 2027 policy launch; observatory should start by fixing arithmetic.
- Visitors: treat motorcycle taxi / rental risk accordingly; Cortes + Francisco Morazan concentration.

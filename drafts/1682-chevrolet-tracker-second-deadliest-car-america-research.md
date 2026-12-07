# Research — #1682: The Second-Deadliest Car in America Hasn't Been Built in 22 Years

**Slug:** `1682-chevrolet-tracker-second-deadliest-car-america`
**Journalist:** Rex Driverton (Senior Crash Correspondent — investigations, FARS deep dives; deadpan dark humor, loves paradoxes)
**Kicker:** Investigation
**Date researched:** December 7, 2026

## The story in one sentence

The Chevrolet Tracker — a 127-horsepower Suzuki-built econobox whose production ended on January 27, 2004 — has the second-highest fatality rate of all 337 nameplates in the FARS dataset, and its drivers are among the soberest in the file, so the usual explanations (speed, power, impairment) all fail and what is left is the car: a pre-ESC, pre-side-airbag-era body still on the road two decades after the last one rolled off the line.

## Kill test

- **Genuinely newsworthy?** YES as a data story. No news peg is needed: the ranking itself is the finding, recomputed from the site's own FARS dataset this run. The Tracker has never had a standalone article on this site — only passing mentions in census and comparison pieces.
- **Novel angle?** YES. Three facts nobody has put together: (1) the Tracker is #2 of 337 by death rate (7.83), behind only the Veloster (8.54); (2) among the 307 nameplates with toxicology data, the Tracker's drivers have the sixth-lowest impairment rate (12.7% any-positive), and among models with 500+ drivers in fatal crashes it is the lowest — the deadliest cars are supposed to be driven by the drunkest drivers, and here the pattern inverts; (3) the age math: every Tracker in the 2014–2023 window was at least 10 years old at the time of its crash, and the youngest possible Tracker on the road in 2023 was 19. The deaths are happening now, in cars old enough to vote.
- **Not a duplicate:** Full-content grep of drafts/ and stories/ finds no standalone Tracker article. Closest: #1064 (Veloster, deadliest sober drivers — same "sober" frame but a different car and the #1 rate, not #2), #1118 (Land Cruiser, deadliest tank sober drivers — same frame, #3 rate), #1281 (Cavalier, old car still killing — the "old car" frame, but a sedan with a different mechanism), #1002 (Maxima, deadliest sedan). This article's contribution is the ranking itself plus the impairment inversion plus the age arithmetic — none of which appear in those pieces. Killed this run, all already covered: Ford CO recall 26V782 (#1631/#1662/#1669), Ford Explorer/Transit connecting rod 26V781 (#1657), Mustang cluster 26V777 (#1653), Explorer headlight 26V774 (#1672), Ford HPFP 26V776 + CO pair (#1674), Jeep Compass tire-speed 26V772 (#1627), Rivian window-switch EZC 26V790 (#1670), GM eBoost EA26006 (#1050/#1380), AEB mandate delay (#1574), AEB pledge completion (#1646), H1 2026 fatality estimate (#1458/#1494), Stellantis backup-camera 26V531 (August filing, census #1479), Vistiq seat 26V394 (June filing), Tesla sudden-acceleration petition denial (#1658), Waymo RQ26006 (#1679), VW MIB3 (#1681), DP25002 Tesla door releases (stale), Toyota knuckle pair, BMW water pump, Takata 314k, GV80 ball joint, Durango engine, Tundra camshaft, EA26007, PE26008, DP26015.
- **3+ primary sources?** YES. (1) NHTSA FARS 2014–2023 per-model data, site dataset `fars_output.js` (337 models) — all rates recomputed this run. (2) NHTSA ESC final rule (2007) — ESC mandatory from model year 2012: https://www.govinfo.gov/content/pkg/FR-2007-06-22/html/E7-11965.htm. (3) Tracker production history: production ended January 27, 2004 at CAMI, Ingersoll, Ontario; last model year 2004; replaced by the Equinox (Autoblog Junkyard Gem, NetCarShow, VehicleCodex). (4) IIHS ESC effectiveness study: https://www.iihs.org/news/detail/life-saving-benefits-of-esc-continue-to-accrue.

## Verified facts (primary sources)

### The ranking — FARS 2014–2023, recomputed December 7, 2026
- Chevrolet Tracker: 856 deaths, 1,558 crashes, estimated fleet 87,500, rate **7.83** deaths per 100M VMT. Rank **#2 of 337** nameplates.
- #1: Hyundai Veloster, 598 deaths, rate 8.54. #3: Toyota Land Cruiser, 343 deaths, rate 6.27. #4: Ford Mustang, 2,739 deaths, rate 6.02. #5: Nissan Maxima, 1,544 deaths, rate 5.11.
- For scale: the dataset median is far below — the safest high-volume nameplates run 0.12–0.20 (Mazda CX-5 0.12, Ram 1500 0.13, RAV4 0.19). The Tracker kills at roughly **65 times the rate of a CX-5** (7.83 / 0.12) and about **7.5 times the rate of an F-150** (7.83 / 1.04).
- Annual pace: 85.6 deaths per year across the decade, in a fleet the dataset estimates at 87,500 — roughly one death per 1,022 Trackers per year.
- Deaths per crash: 856 / 1,558 = 0.55. For comparison, Silverado 9,591 / 19,732 = 0.49, F-150 9,194 / 20,066 = 0.46. When a Tracker crashes fatally, it is slightly more likely to kill than the average pickup crash — but the story is the rate, not the lethality per crash.

### The impairment inversion — FARS toxicology, recomputed
- Tracker: 573 drivers in fatal crashes, 60 alcohol-positive (10.5%), 34 drug-positive (5.9%), 73 any-positive (**12.7%**).
- Among all 307 nameplates with toxicology data and 100+ tested drivers, the Tracker has the **sixth-lowest** any-impairment rate. The five below it are all low-volume or low-death models: Toyota Solara (4.1%, 195 drivers), Saturn Outlook (8.0%, 100), Subaru Ascent (8.2%, 305), Toyota Land Cruiser (8.9%, 417), Cadillac Seville (10.5%, 171).
- Among models with **500+ drivers** in fatal crashes, the Tracker is the **lowest** at 12.7%. The dataset's deadliest cars are usually its drunkest: Corvette 26.2% any (1,147 drivers), Cadillac CTS 25.9%, Infiniti G37 25.0%, Titan 23.9%. The Tracker inverts the pattern completely.
- Caveat (standard): impairment rates cover drivers who were tested; testing is not universal. The comparison is apples-to-apples across nameplates in the same dataset, but the absolute percentages understate true impairment.

### The age math — original contribution
- Last Tracker model year: 2004. Production ended January 27, 2004, at CAMI in Ingersoll, Ontario; the Equinox replaced it on the line.
- FARS window is 2014–2023. The youngest Tracker that could appear in the data was 10 years old in 2014 and 19 in 2023. The oldest (1989 Geo Tracker) was 34 in 2023.
- The Tracker predates the ESC mandate by eight model years: NHTSA's ESC final rule (2007) required ESC on all light vehicles from model year 2012. No Tracker ever had ESC. IIHS's ESC study finds the technology cuts fatal single-vehicle crash risk by roughly half — the exact crash type a tall, narrow, short-wheelbase SUV is prone to.
- The Tracker also predates the side-curtain-airbag era: dual front airbags were standard; side airbags were not standard equipment, and anti-lock brakes were optional even on the final 2004 model (165-hp V6, four-door only).
- Power: the 2.0-liter four made 127 hp. This is not a speed story. Nothing about the Tracker is fast except its death rate.

### What the rate does NOT prove (limitations, stated honestly)
- The fleet denominator (87,500) is modeled from sales and survival data, not counted. For a discontinued nameplate the surviving-fleet estimate is the shakiest in the dataset; the site's standard ±15% uncertainty applies, and if the true surviving fleet is larger than estimated, the true rate is lower. Even at the bottom of that band (6.65), the Tracker would still rank #2.
- Age and design are confounded: a 2004 Tracker in 2023 is both old (worn suspension, deferred maintenance, aging tires) and old-designed (no ESC, no side airbags, 1990s structure). The data cannot separate the two.
- Driver demographics are a confound the dataset cannot resolve: Trackers are cheap used cars, and cheap used cars skew toward younger, lower-income drivers with less insurance and more deferred maintenance. FARS_BY_MODEL carries no driver-age or income fields, so this article cannot rule it out — it can only note that impairment, the one driver-behavior variable the dataset does carry, points the other way.

## Strongest counterargument (stated at full strength)

The rate is a fleet-estimate artifact waiting to happen. The Tracker has not been manufactured since 2004, so its "fleet" is whatever fraction of 1989–2004 production survived to 2014–2023 — a number the dataset models, not measures. If the survival model undercounts surviving Trackers, the 7.83 rate is inflated, and the #2 ranking with it. The honest version of this story is narrower than the headline: a small, aging fleet of pre-ESC SUVs is dying at a high rate per mile, and the most defensible reading is that old cars without modern stability control kill their drivers at rates new cars do not — not that the Tracker itself was uniquely cursed. The ranking is real arithmetic on the best available data; the mechanism (age vs. design vs. demographics) is not settled by it.

## Actionable takeaways

- If you own a Tracker (or any pre-2012 SUV without ESC): the single most effective safety upgrade is not a part — it is a newer vehicle. ESC alone cuts fatal single-vehicle crash risk by about half per IIHS.
- If you are shopping used under $5,000: check the model year, not just the price. A 2012-or-newer vehicle has ESC by law; a 2004 does not, and the FARS data says that difference is measured in lives.
- If you keep driving one: tires and suspension matter more than horsepower ever did. The Tracker's failure mode is loss of control, and worn tires plus a short wheelbase plus no ESC is the combination that produces it. Slow down in the rain; replace tires before they are bald.
- Check any used purchase for open recalls at nhtsa.gov/recalls — the Tracker itself has no open safety recall that would fix this, because there is nothing to recall. The car is exactly as designed.

## Sources

1. NHTSA, *Fatality Analysis Reporting System (FARS)*, 2014–2023, per-model dataset (`fars_output.js`, 337 models). https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars
2. NHTSA, *FARS Query System (CDAN)*. https://cdan.dot.gov/query
3. NHTSA, *Federal Motor Vehicle Safety Standard No. 126; Electronic Stability Control Systems* (final rule, 2007) — ESC required from MY2012. https://www.govinfo.gov/content/pkg/FR-2007-06-22/html/E7-11965.htm
4. IIHS, "Life-saving benefits of ESC continue to accrue" (2011). https://www.iihs.org/news/detail/life-saving-benefits-of-esc-continue-to-accrue
5. IIHS, *Fatality statistics* / *Vehicle size and weight*. https://www.iihs.org/topics/fatality-statistics
6. Autoblog, "Junkyard Gem: 2003 Chevrolet Tracker" — U.S. sales ended 2004; 2.0L four, 127 hp; Suzuki Vitara sibling. https://www.autoblog.com/features/junkyard-gem-2003-chevrolet-tracker
7. NetCarShow / VehicleCodex — Tracker discontinued January 27, 2004, CAMI Ingersoll; replaced by Equinox; 2004 final year V6 165 hp, ABS optional. https://www.netcarshow.com/chevrolet/2004-tracker_turbo/

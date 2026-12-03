# Research — #1637: Same badge, same dealer, 12 times the death rate

**Slug:** `1637-body-on-frame-suv-death-gap`
**Journalist:** Clara Rollover (consumer safety advocate — car-buying guidance, class comparisons; direct, practical, slightly angry on behalf of consumers)
**Kicker:** The Gap
**Date:** December 3, 2026

## Angle (1–2 sentences)
Split the SUV class in FARS 2014–2023 by construction: body-on-frame SUVs kill at 2.7 times the rate of unibody SUVs, hold 9.6% of the SUV fleet and produce 22.1% of SUV deaths — and inside one brand the gap is far wider, with the Chevrolet Tahoe at 12.5 times the death rate of the Chevrolet Traverse. But the frame is not the explanation: Lexus GX and LX are body-on-frame and among the safest SUVs in the file, and the Escalade is four times safer than its platform twin the Yukon. The gap is mass, height, age, and who drives where — and IIHS's July 2026 death-rate study shows the newest Tahoe at zero, so the FARS number is partly a generational artifact.

## Self-critique gate
- Surprising after 1,636 articles? Yes. Zero queue hits for "body-on-frame" or "unibody" as a subject; the site has never run the construction cross-tab. Nearest neighbors are all narrower: #1560 (Yukon vs Escalade twin gap, 4x — same platform, cited here as supporting evidence, not the finding), #1063 (Tahoe vs Expedition cross-brand full-size gap), #1070 (Explorer vs Pilot five-star gap), #1220 (Land Cruiser sober death rate — cited as the impairment counterpoint), #1635 (IIHS July 2026 report via the Nomberg cross-tab, stars vs own/other-driver split — different question, different organizing finding), #1354 (CX-5 vs CR-V compact gap).
- Real data with sources? Yes: the site's own FARS 2014–2023 per-model file (fars_output.js, 337 models) for the original cross-tab; IIHS driver death rates report, July 30, 2026 (2021–2024 fatalities, 2023 models); IIHS passenger-vehicle-occupants fatality statistics page (June 2026); NHTSA FARS.
- Distinct voice? Clara: buying-guidance frame, "before you sign" energy, angry on behalf of the shopper who picked the wrong three-row Chevy.

## Kill test — PASS
- **Duplicate screen (queue titles + drafts + stories grep, Dec 3, 2026):** zero hits for "body-on-frame", "unibody", "frame" as a construction subject (only #1011 Range Rover subframe cracks, a recall). No prior article splits any class by construction type.
- Killed this run, already covered or stale:
  - Ford CO recall / six-recall census — #1631/#1634.
  - IIHS July 2026 report itself — #1635 (via Nomberg cross-tab Dec 2).
  - Yukon vs Escalade twin gap — #1560.
  - Tahoe vs Expedition — #1063.
  - Land Cruiser rate — #1220.
  - TrailBlazer 2.83 rate — #1068 flagged it as a reboot artifact (old body-on-frame + new subcompact crossover sharing a nameplate); deliberately NOT the lead here.
  - Tesla Model Y 0.03 rate — #1621 covered Tesla; the 0.03 is also a fleet-window artifact and is not leaned on.

## Facts (all verified Dec 3, 2026)

### The Crash Report's own FARS cross-tab (original calculation)
- Method: fars_output.js, FARS 2014–2023, 337 models with 50+ deaths. Split the 121 SUV models by construction: body-on-frame (Tahoe, Suburban, Yukon, Escalade, Expedition, Navigator, 4Runner, Sequoia, Land Cruiser, Wrangler, GX, LX, Armada, Bronco — 14 models) vs unibody (107 models). Rate = deaths per 100M VMT, estimated, as stored in the file; class rate = total deaths / total VMT x 10, same formula the file uses per model.
- **Body-on-frame SUVs: rate 1.25. Unibody SUVs: rate 0.47. Ratio 2.7x.**
- **Body-on-frame: 9.6% of the SUV fleet, 22.1% of SUV deaths (10,243 of 46,442).**
- All-SUV rate 0.55; median SUV model rate 0.35; median across all 337 models 0.54.
- **Within Chevrolet: Tahoe 2.49 (2,592 deaths, fleet 831,250) vs Traverse 0.20 (265 deaths, fleet 1,050,000) — 12.5x.** Equinox 0.36 and Blazer 0.56 sit near the Traverse end; the gap is not "Chevrolet SUVs are dangerous," it is specific to the big truck-based ones.
- Ford shows the same gradient: Expedition 2.31 vs Explorer 1.54 vs Edge 0.46.
- **The frame does not explain it:** Lexus GX 0.16 and LX 0.16 are body-on-frame and among the safest SUVs in the file; Ford Bronco 0.05; Jeep Wrangler 0.84. GMC Yukon 2.55 vs Cadillac Escalade 0.64 — same GMT platform, 4.0x gap (#1560 covered the pair; used here as the counterpoint).
- Toyota Land Cruiser 6.27 is the highest BoF rate but on a tiny fleet (43,750) with only 343 deaths — noisy, and already covered by #1220; mentioned only as a caveat, not a finding.

### Impairment does not explain the gap (original cross-check)
- FARS toxicology file, same models: Tahoe drivers impaired 20.6%, Traverse 19.1% — nearly identical, while the death rate differs 12.5x.
- Escalade drivers are MORE impaired than Yukon drivers (22.0% vs 21.4%) yet die at a quarter the rate.
- Land Cruiser drivers are the soberest in the BoF set (8.9% impaired) and have the highest rate (6.27). Impairment runs the wrong way or not at all; it is not the confounder here.

### IIHS July 2026 driver death rates (external corroboration + the twist)
- Source: IIHS, "Driver death rates remain high for small cars, models with powerful engines," July 30, 2026. Rates are deaths per million registered vehicle years, fatalities 2021–2024, 2023 models plus equivalent earlier models back to 2020. Average across all models: 37 own-driver deaths.
- **Chevrolet Tahoe 4WD: 0 driver deaths per million registered vehicle years** — on the lowest-rate list, alongside Audi Q7 4WD (0) and BMW X7 4WD (0).
- Tension with FARS: our file gives Tahoe 2.49 across 2014–2023. The reconciliation is generational: FARS pools every Tahoe model year 2014–2023, including pre-redesign trucks; IIHS rates the 2023 design only. The Tahoe got dramatically safer in its current generation — or the older ones were dragging the average. Either way, "Tahoe 2.49" is a statement about the nameplate's decade, not about the truck on the lot today. The article must say this plainly.
- IIHS context that supports the mass/height reading: "the biggest vehicles are most dangerous to others"; heavy-duty pickups dominate the other-driver list (Ram 3500 crew cab long bed 4WD, 204 other-driver deaths per million registered vehicle years). Eighteen of the 20 models with the lowest driver death rates are SUVs.
- IIHS passenger-vehicle-occupants page (June 2026): pickups and SUVs are more likely than cars to be in fatal single-vehicle crashes, especially rollovers; SUV occupant deaths increased nearly 15 times since 1975 as the class took over the fleet.

### Limitations (must appear in the article)
- FARS rates use VMT estimates, not odometer readings; ±15% uncertainty for low-volume models (Land Cruiser, LX).
- FARS does not split deaths by model year within a nameplate in the per-model file, so the Tahoe 2.49 cannot be decomposed by generation from this file alone — the IIHS 0 is the generational evidence, and it covers a different window (2021–2024) and a different denominator (registered vehicle years, age/sex-adjusted).
- FARS does not record fleet/police use, towing, rural vs urban miles, or driver age within a model. Tahoe/Yukon/Expedition skew rural, high-speed, and heavy-use; Traverse/Equinox skew suburban family duty. Part of the gap is almost certainly use, not design — the article must not claim the frame alone kills.
- The BoF/unibody split is the author's classification of 14 models; borderline cases (Bronco, Wrangler) are included as BoF. Re-running with them excluded moves the BoF rate from 1.25 to about 1.54 — the finding does not depend on them.
- "Rate" here is deaths per 100M VMT estimated, not IIHS's per-million-registered-vehicle-years; the two are not interchangeable.

### Strongest counterargument (must appear in the article)
- The frame is a red herring. GX/LX/Bronco prove a ladder frame can be safe; Escalade vs Yukon proves the same platform can land on opposite ends; the newest Tahoe scores zero on IIHS's board. What the FARS gap actually measures is a bundle — old designs, big mass, high bumpers, rural high-speed use, and the drivers who choose full-size truck SUVs — and blaming the frame alone would be exactly the kind of single-cause story this site exists to puncture. The honest buying advice survives anyway: if you want a three-row SUV today, the unibody ones in this file kill at a little over a third the rate of the truck-based ones (0.47 against 1.25), and the current-generation Tahoe's IIHS zero says the fix is buying new, not buying a frame.

### Actionable takeaways
- Shopping three-row: Traverse (0.20), Equinox (0.36), Highlander (0.42), Pilot (0.29) vs Tahoe (2.49), Yukon (2.55), Expedition (2.31) in the 2014–2023 FARS window — but check the generation: the 2023 Tahoe's IIHS driver death rate is 0, so a new Tahoe is a different vehicle from the decade average.
- If you own a 2014–2020 full-size truck SUV, the risk in the file is real and it is not about how you drive — impairment rates are flat across the gap. It is about the vehicle and the roads it lives on.
- Check any used Tahoe/Yukon/Expedition VIN at nhtsa.gov/recalls before buying; older truck SUVs also carry the era's recall load.

## References (for the article)
1. NHTSA FARS — https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars
2. IIHS, "Driver death rates remain high for small cars, models with powerful engines," July 30, 2026 — https://www.iihs.org/news/detail/driver-death-rates-remain-high-for-small-cars-models-with-powerful-engines
3. IIHS, "Passenger vehicle occupants," fatality statistics, June 2026 — https://www.iihs.org/research-areas/fatality-statistics/detail/passenger-vehicle-occupants
4. IIHS, vehicle size and weight — https://www.iihs.org/topics/vehicle-size-and-weight
5. NHTSA recalls — https://www.nhtsa.gov/recalls

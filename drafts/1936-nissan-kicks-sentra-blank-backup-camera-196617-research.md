# Research: Nissan Kicks/Sentra blank backup camera recall 26V833
Date: 2026-12-29. Journalist: Mia Crumplezone (safety tech beat). Number: 1936 (next in status.json).

## Kill test
Fresh today (Reuters Dec 29, 2026), not in drafts (grep 26V833/196617/sentra-camera/kicks-camera = 0 hits). Novel angle: 100% estimated defect rate across 196,617 cars, but only 43 field signals (6 technical reports + 37 warranty claims) over the investigation, and 426 days from first field report (Oct 15, 2025) to recall decision (Dec 15, 2026), for a fix that is a sub-30-minute USB software update that cannot go over the air. Backup camera is a federally mandated system (FMVSS 111 S5.5), not a convenience feature.

## Primary sources (3+)
1. Nissan Part 573 Safety Recall Report 26V833, submitted Dec 17, 2026. https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26V833-9544.pdf
   - 196,617 total, estimated 100% with defect. Kicks 98,967 (built May 16, 2025-Jul 7, 2026), Sentra 97,650 (Oct 20, 2025-Jul 1, 2026). LG DA2.0 audio display, Aguascalientes Plants I and II, supplier LG Magna e-Powertrain Mexico (Tier 2).
   - Defect: software logic error in audio display controller; improper camera signal processing or failure to switch to rearview display after specific startup sequence; image unavailable, delayed, distorted, or intermittently blank in Reverse; may not meet FMVSS 111 S5.5.
   - Chronology: Oct 15, 2025 first Kicks field report (frozen infotainment, blackouts, distorted camera); dealer could not duplicate; Oct 20 customer returned with video; overnight cold soak reproduced; camera/display/LVDS cable swaps did not fix; AV control unit replacement Dec 10, 2025 fixed it. Two more Kicks reports in that period.
   - Jan-Mar 2026: Molex cable vs Analog Devices adaptive equalizer compatibility; manual equalization normal at -40C to +80C. Apr-Sep 2026: software timing issues, hot-start animation, delayed display after Reverse; updated software released for validation Sep 2026. Oct-Nov 2026: FMVSS 111 evaluation.
   - Dec 15, 2026 recall decision. 6 technical reports (5 Kicks, 1 Sentra) + 37 warranty claims, Oct 19, 2025-Nov 1, 2026. No accidents or injuries.
   - Remedy: dealer USB software update to AV Controller Assembly, free, under 0.5 hour. No Do Not Drive / Park Outside. Dealers notified Dec 18, 2026; VINs searchable Dec 18, 2026; owner letters Jan 29, 2027. Nissan R26B9.
2. Reuters, Dec 29, 2026: 196,617 vehicles, 2026 Sentra and Kicks, blank/distorted rearview camera, free AV Controller software update, no accidents/injuries reported. https://www.reuters.com/legal/litigation/nissan-recall-over-196000-us-vehicles-over-rear-view-camera-glitch-2026-12-29/
3. NHTSA rear visibility / backover problem: about 210 deaths and 15,000 injuries per year from backover crashes (light vehicles); FMVSS 111 2014 final rule requires rearview image of 10 ft by 20 ft area behind vehicle, estimated to reduce fatalities to 141-152 annually. https://www.nhtsa.gov/document/2017-sae-government-industry-meeting-mazzae
4. NHTSA recalls VIN lookup. https://www.nhtsa.gov/recalls

## Original calculations
- Oct 15, 2025 to Dec 15, 2026 = 426 days (14 months) first report to decision.
- 43 field signals / 196,617 cars = 0.022% reported rate vs 100% estimated defect prevalence. Intermittent, startup-sequence-dependent faults under-report; absence of reports is not absence of defect.
- Kicks share 98,967/196,617 = 50.3%; Sentra 49.7%. Near-even split across two nameplates sharing one LG display system: shared-component risk.

## Counterargument / limitations
No accidents or injuries; fault is intermittent and sequence-dependent; mirrors and turning around still work; Nissan did reproduce, isolate to AV unit, and validate software before recalling, and a premature recall with unvalidated software could have bricked displays. Filing gives no failure frequency per startup, no count of blank vs distorted vs delayed, and cause/warning fields are effectively thin, so real-world exposure per car is unknown. 210/15,000 backover figures are pre-mandate NHTSA estimates, not current counts.

## Actionable
2026 Kicks/Sentra owners: check VIN now at nhtsa.gov/recalls (searchable since Dec 18, 2026), do not wait for Jan 29, 2027 letter; book free USB update (under 30 min); until fixed, test camera at every startup and physically check behind car before reversing; call Nissan 800-647-7261, recall R26B9.

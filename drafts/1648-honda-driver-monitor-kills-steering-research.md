# Research — #1648: "Honda Recalled 635,808 Cars. The System Watching You Drive Is the Problem."

**Slug:** `1648-honda-driver-monitor-kills-steering`
**Journalist:** Mia Crumplezone (safety tech / design beat; last journalist was Vin Wreckage at #1647)
**Kicker:** Trend Watch
**Ship date target:** 2029-01-15 (1 day after latest SHIP_BLOCKED, #1647 at 2029-01-14)

## Angle (1-2 sentences)
Honda is recalling 635,808 Pilots, MDXs, and TLXs because a software error in the electric power steering can switch off steering assist with no warning. The error lives in a calculation tied to the Driver Attention Monitor, the system that watches the driver for signs of drowsiness: the safety feature meant to notice when you stop paying attention is the thing that takes away your steering.

## Kill test
- **Newsworthy?** Yes. Fresh peg: NHTSA campaign 26V721, filed October 29, 2026, publicized November 9-17, 2026. 635,808 vehicles, one injury, 146 warranty claims, zero deaths so far. Owner letters go out December 14, 2026, so this is live news for owners right now.
- **Novel?** Yes. No site story covers 26V721, Honda EPS failsafe, or the Driver Attention Monitor as a defect trigger. Prior Honda steering pieces covered the 2023-2024 sticky-steering recall (different mechanism, mechanical gearbox), not a software failsafe. The "safety system causes the hazard" inversion is new for this site.
- **Surprising?** Yes. The defect strikes while the car is traveling straight, the easiest driving there is. The car is not turning, not swerving, not doing anything hard. It is going straight, and the steering quietly quits. And 100 percent of the recalled population carries the faulty software, so a car that has never misbehaved is still on the list.
- **Mia-appropriate?** A software defect inside a steering system, supplied by Bosch, triggered by a driver-monitoring calculation, is squarely her safety-tech beat. Proceed.

## Primary sources
1. **NHTSA, acknowledgement letter for recall 26V721** (November 9, 2026): 2021-2025 Acura TLX, 2022-2024 Acura MDX, 2023-2025 Honda Pilot; 635,808 units; "The software for the electric power steering (EPS) assist may cause the EPS system to enter a failsafe mode, resulting in a loss of power steering assist." Remedy: dealers reprogram the EPS control unit free. Owner letters expected December 14, 2026. Honda recall numbers KQB and TQA. VINs searchable on NHTSA.gov from November 11, 2026. https://static.nhtsa.gov/odi/rcl/2026/RCAK-26V721-6050.pdf
2. **Fox Business, "Honda recalls more than 635,000 vehicles over steering defect"** (November 2026): 383,110 Pilots, 177,100 MDXs, 75,598 TLXs. Supplier is Robert Bosch Automotive Steering LLC. "The software contains an error in a calculation associated with the vehicle's Driver Attention Monitor system." Timeline: first report November 2021; supplier identified the failure August 2025; Honda reproduced it December 2025; February 2026 confirmed it occurs only under certain conditions while traveling straight; Honda determined a safety risk October 22, 2026. One injury, 146 warranty claims, no deaths as of October 22, 2026. https://foxbusiness.com/lifestyle/honda-recalls-more-than-635000-vehicles-over-steering-defect-increases-crash-risk
3. **Kelley Blue Book, "Honda Recalls 635,000 Vehicles for Loss of Power Steering Risk"** (November 17, 2026): confirms 635,808 total, model breakdown, free dealer reprogramming, owner notification by December. https://www.kbb.com/car-news/honda-recalls-635000-vehicles-for-loss-of-power-steering-risk/
4. **USA Today, "Honda recalls over 635K vehicles"** (November 10, 2026): confirms models, one injury, no deaths between May 2022 and October 22, 2026. https://www.usatoday.com/story/cars/recalls/2026/11/10/honda-recalls-vehicles-acura-tlx-mdx-pilot-models/92703780007/
5. **NHTSA FARS 2014-2023 per-model data** (site's own fars_output.js): Honda Pilot deaths and rate for context in the draft. https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars
- FARS Pilot: 514 deaths, 0.29 deaths per 100M VMT, 1.4M fleet. One of the safest large SUVs in the dataset, which makes a steering-loss defect on the current generation more striking: the car is safe until its own software takes the wheel away.

## Key numbers (all verified Dec 4, 2026)
- Population: 635,808 total. Pilot 383,110 (60.3%), MDX 177,100 (27.9%), TLX 75,598 (11.9%). Sums check: 383,110 + 177,100 + 75,598 = 635,808.
- Model years: TLX 2021-2025, MDX 2022-2024, Pilot 2023-2025. A 2025 MDX and a 2026 Pilot are NOT in this recall.
- Defect rate in population: 100 percent carry the faulty software configuration (per Honda's filing as reported).
- Claims: 146 warranty claims, 1 injury, 0 deaths as of October 22, 2026.
- Timeline: first report Nov 2021 -> supplier identifies failure Aug 2025 (45 months) -> Honda reproduces Dec 2025 -> straight-line-only confirmation Feb 2026 -> defect determination Oct 22, 2026 (59 months after first report).
- What the driver experiences: EPS warning indicators light up, steering assist is disabled, steering effort increases. Car can still be steered, with much more effort, at exactly the moment the driver is not expecting it.
- Remedy: dealer reprograms the EPS control unit, free. Owner letters December 14, 2026. VIN lookup live at nhtsa.gov/recalls since November 11, 2026.
- Supplier: Robert Bosch Automotive Steering LLC.

## Killed angles this run (do not re-propose)
- Ford Escape/Bronco Sport CO leak 26V782 (704,152, 2 deaths): killed in the 2026-12-04 00:30 run as #1631.
- Porsche 911/Panamera airbag wiring 26V762 (14,345): killed in the 00:30 run as #1633.
- BMW M3/M4 turbo oil line 26V775 (3 cars): killed in the 00:30 run.
- Ram ProMaster fan bearing 26V773 (88): killed in the 00:30 run.
- Jeep Compass speed-rating 26V772 (81,541): already covered as #1627.
- IIHS small-car rear-seat test roundup, BMW X3 pedestrian test, 2027 Telluride vs 4Runner: killed in the 00:30 run.
- Nissan Kicks / Audi Q3 / RAV4 rear-seat IIHS round: covered many times over (#1244, #1278, #1346, #1408, #1484, #1567, #1607).
- NHTSA 2024 final FARS overview / deaths-down-injuries-up divergence: covered by #1053, #1154, #1374, #1455.
- Toyota Sienna seatback #1332, Land Cruiser fuel line #1248/#1340, GM eBoost #979/#1050, Vistiq third-row #1606, Toyota Takata #1493/#1563, Dodge Durango wrong powertrain #1603: all already covered.
- Ram ProMaster EPS water intrusion 26V621 (265,512): considered this run, passed over in favor of the Honda Driver Attention Monitor angle (stronger irony, bigger population, fresher December owner-letter peg). Still available as a future angle.

## Original contribution (Mia's math, show work)
1. **Five-year lag:** first report November 2021 to defect determination October 22, 2026 = 59 months, just under five years, during which the defective software shipped in every one of the 635,808 cars. The supplier named the failure in August 2025; Honda still needed 14 more months to call it a safety defect.
2. **The failsafe that fails:** the EPS enters "failsafe mode" to protect the system, and the failsafe itself is the hazard. Failsafe is supposed to mean the system degrades gracefully. Here it means the assist vanishes on a straight road with no prior symptom except warning lights that appear at the same moment the steering gets heavy.
3. **The watcher watches wrong:** the bad calculation is associated with the Driver Attention Monitor, a system whose entire job is noticing when the driver is not paying attention. The monitor's math can knock out the steering on a car going straight, which is precisely when a driver's attention is most likely to be elsewhere.
4. **One injury, 146 claims:** the ratio of warranty claims to injuries (146:1) is the shape of a defect caught before it killed anyone, not a defect that never mattered. The recall exists because the failure mode is steering loss at speed, not because the body count forced it.

## Limitations (must state in article)
- No deaths have been tied to this defect as of October 22, 2026; one injury reported. The risk is a loss of assist, not a locked steering wheel: the car can still be steered with more effort.
- The defect triggers only under certain operating conditions while traveling straight; Honda has not published the exact trigger conditions.
- The 100 percent figure means every recalled vehicle carries the software configuration, not that every one will experience the failure.
- Model-year boundaries matter: a 2026 Pilot is not in this recall (it has a separate, much smaller subframe-bolt recall).

## Strongest counterargument
A software reflash fixes this completely, for free, and the failure gives warning lights at the moment it happens. Nobody has died. Compared with Takata airbags or the Ford CO leak that killed two people, this is a well-behaved recall: a supplier bug, a clean remedy, letters already scheduled. The five-year timeline looks bad, but most of it was Honda and Bosch failing to reproduce a fault that only appears under narrow conditions, not a cover-up. The honest framing is "big, boring, fixable," and the story's bite is the irony, not the body count.

## Actionable insights
- If you own a 2023-2025 Pilot, 2022-2024 MDX, or 2021-2025 TLX: enter your VIN at nhtsa.gov/recalls now. Do not wait for the December 14 letter.
- If the EPS warning lights come on and the wheel suddenly gets heavy: grip with both hands, do not yank, slow down gradually, pull over. The car still steers, it just stops helping.
- The fix is a dealer software reprogram, free, no parts needed. Ask for it by Honda recall numbers KQB (Honda) or TQA (Acura).
- A 2026 Pilot owner is not covered by this recall. Check your VIN anyway: the 2026 Pilot has its own separate subframe-bolt recall.

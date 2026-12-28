# #1929 Research: Nissan Rogue loose cross-member bolts (26V823)

Journalist: Mia Crumplezone (safety engineering). Kicker: Investigation.
Duplicate screen: 26V823 / R26B8 / instrument panel cross member absent from drafts+stories (grep 2026-12-28; hits were only killed-topic lists for 26V809 etc.). Prior small-recall pieces (#1789 BMW 4 cars) are different campaigns.

## Primary sources
1. NHTSA Part 573 Safety Recall Report 26V823 (Nissan North America, submitted Dec 16, 2026): https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26V823-2621.pdf
   - 13 potentially involved, estimated 100% with defect; 2026 Rogue built Sep 1-4, 2026 at Kyushu.
   - Left-hand instrument panel cross-member bolts installed with insufficient torque; fasteners may not maintain load-bearing capacity in frontal impact; may fail FMVSS 208.
   - Risk: driver airbag may deploy out of position or displace; passenger airbag unaffected.
   - Warning: some customers may notice abnormal noise from left-side instrument panel.
   - Sep 8, 2026 routine production audit found insufficient torque on left-hand upper steering member mounting bolt.
   - Yard audit: 609 inspected, 139 found with insufficient torque on left-hand mounting bolts; none on right-hand side.
   - Sep 9 stop-shipment. Cause: loose screw in socket-retaining section of tightening tool could vary applied torque; tool repaired. No loose bolts on vehicles built on/before Aug 31.
   - Oct-Nov CAE: fasteners could yield under frontal loading; late Nov: increased rearward displacement of steering member bracket (supports steering column).
   - Early Dec: could affect driver airbag performance. Dec 10 voluntary recall decision. No warranty reports, accidents, or injuries known.
   - Remedy: dealers re-torque two left-hand fasteners, free, up to 12 minutes (0.2 hour). Dealers notified Dec 17; Consumer Affairs outreach from Dec 20; mail Feb 5, 2027 if unrepaired; VINs searchable Dec 17.
2. NHTSA recall summary via search result (26V823000, Nissan R26B8, owners call 1-800-647-7261, VIN lookup nhtsa.gov/recalls). Cite https://www.nhtsa.gov/recalls
3. FMVSS 208 / 49 CFR 571.208 purpose: reduce deaths and injury severity, performance requirements for occupant protection in crashes. https://www.govinfo.gov/content/pkg/CFR-2004-title49-vol5/pdf/CFR-2004-title49-vol5-sec571-208.pdf
4. NHTSA Fourth Report to Congress (May 1999): driver air bags reduced fatality risk 31% in purely frontal crashes, 19% all frontal, 11% all crashes. https://crashstats.nhtsa.dot.gov/Api/Public/Publication/808919

## Original analysis (computed here, not in filing)
- Yard hit rate: 139 / 609 = 22.8% of inspected vehicles had loose left-hand bolts.
- US recall population as share of loose vehicles found in yard: 13 / 139 = 9.4%. Filing does not state disposition of the other 126 (plant repair, other markets, or never shipped); do not claim all 126 were caught pre-shipment, only that stop-shipment came Sep 9 and US population is 13.
- Decision lag: Sep 8 discovery to Dec 10 recall decision = 93 days. Fix time 12 minutes. Ratio framing: 93 days of engineering to authorize 12 minutes of wrenching, about 11,160 minutes of calendar per minute of repair (93*24*60/12). Careful: CAE was about whether it mattered, not how to fix.
- Asymmetry: left side only, right side clean in audit; driver airbag at risk, passenger explicitly unaffected. One loose screw in the tool, two loose bolts per car.

## Counterargument / limitations
- Tiny population, no injuries, 100% defect estimate means Nissan knows exactly which cars; containment (stop-ship in 1 day) arguably worked. 93 days could be diligence: retorquing is trivial, proving airbag displacement risk via CAE is not, and recalling without evidence has costs. But owners drove Sep-Dec with a defect Nissan found Sep 8; filing does not say owners were warned before Dec 20 outreach.
- No torque values, displacement distances, or crash-test results in filing; CAE only, no physical test cited. Unknown how far out of position the airbag deploys.
- 22.8% yard rate is not a production defect rate for all Rogues; audit sample was targeted at suspect window.

## Kill test
Pass: a loose screw in a torque tool loosened the bolts that hold the steering column structure, 139 cars in the yard, 13 escaped to US buyers, fix is 12 minutes. Genuinely surprising, fully sourced, actionable (VIN check).

## Actionable
2026 Rogue owners: run VIN at nhtsa.gov/recalls (searchable since Dec 17), ask dealer about R26B8, free 12-min retorque, listen for left dash noise but do not rely on noise. Do not wait for Feb 5 letter.

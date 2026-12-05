# Research: #1659 — Grand Design Reflection Trailer Brake Lockup (DP26-016)

## Topic
NHTSA opened defect petition DP26-016 on Dec 1, 2026: uncommanded brake lockup in 2025-2027 Grand Design Reflection travel trailers equipped with Lippert Components Inc. (LCI) anti-lock brake system modules.

## Kill test: PASS
- Fresh federal action (opened Dec 1, 2026, four days before this run).
- First trailer-ABS-lockup story on the site; only prior Grand Design article (#1059) is a different defect (solar controller).
- Novel angle: complaint-density math shows the tiny trailer population generates complaints ~9.4x faster per vehicle than the Jeep brake petition opened the same day, plus the trailer-safety regulatory gap (no crash testing, no NCAP stars, petition is the only backstop).

## Primary sources (3+)
1. NHTSA ODI, Defect Petition DP26-016 opening resume, Dec 1, 2026 (via The BRAKE Report summary of the resume; petition ODI 11774015, received Oct 28, 2026). https://thebrakereport.com/nhtsa-brake-petitions-jeep-grand-cherokee-booster-lippert-trailer-abs/
2. NHTSA ODI summary text, DP26-016 (quoted verbatim on try.vin / whichtrim investigation pages). https://try.vin/recalls/investigations/dp26016 ; https://whichtrim.com/investigations/dp26016/
3. NHTSA recall 26V616000, Grand Design Reflection solar controller (Sep 24, 2026) — same trailer line, second electrical-safety event in ~10 weeks. https://try.vin/recalls/grand-design/reflection/2027
4. NHTSA FARS 2014-2023 (site dataset fars_output.js) for context on trailer/tow-vehicle risk framing; IIHS AEB/ratings pages for ADAS context (not load-bearing).

## Verified facts
- DP26-016 opened Dec 1, 2026. Petition received Oct 28, 2026 (ODI 11774015). 34 days receipt-to-opening.
- Population: estimated 5,542 trailers, model years 2025-2027 Grand Design Reflection, equipped with LCI ABS modules.
- ODI opening resume: one incident report; no crashes, injuries, or fatalities. NHTSA complaint file held 2 owner complaints on those model years, 1 naming service brakes.
- Petitioner described multiple incidents of his own trailer locking its brakes while being towed, leaving the tow vehicle stranded in traffic.
- Petitioner asks NHTSA to investigate the LCI electric brake and ABS system on Reflection trailers starting MY2025 and order a recall if lockup under tow is an unreasonable risk.
- NHTSA goal: decide a defect petition within four months.
- Same-day pair: DP26015 (2023 Jeep Grand Cherokee electric brake booster, 261,685 vehicles) also opened Dec 1, 2026. Jeep petition covered by site article #1639 (5 verified exact-mechanism complaints).
- Same trailer line, prior event: recall 26V616 (Sep 24, 2026), 2024-2027 Reflection fifth wheels, solar charge controller can select 24V output on a 12V system; notice names fire and loss of trailer brakes or lights as possible consequences; OTA software fix; owner letters mailed Nov 16, 2026; Grand Design customer service 1-574-825-9679, campaign 910068. 68 days between the Sep 24 recall and the Dec 1 petition.

## Original analysis (new, not in sources)
1. **Complaint-density inversion.** One incident report per 5,542 trailers = 1.80 reports per 10,000 units. The Jeep petition opened the same day: 5 complaints per 261,685 vehicles = 0.19 per 10,000. The trailer generates brake complaints at ~9.4x the per-vehicle rate of the Jeep petition (1.80 / 0.19 = 9.44). Small numbers, stated as such, but the direction is the story: the smallest population produced the densest complaint signal.
2. **The pair math.** Combined Dec 1 brake-petition population: 261,685 + 5,542 = 267,227. Trailers are 2.1% of it. Jeep population is 47.2x the trailer population (261,685 / 5,542 = 47.22). One day, two brake petitions, opposite ends of the size scale, opposite failure modes: the Jeep's pedal gets harder to push, the trailer's brakes apply themselves.
3. **Two electrical events, one trailer line, ten weeks.** 26V616 (Sep 24) to DP26-016 (Dec 1) is 68 days. Both touch the trailer's brakes: the solar recall's notice lists loss of trailer brakes or lights as a possible consequence; the petition alleges the brakes lock on their own. Different components (solar controller vs LCI ABS module), same system at risk.
4. **The regulatory gap.** Travel trailers get no crash tests, no NCAP stars, no model-level FARS fatality rate. The defect-petition process, filed by a single owner, is effectively the only federal backstop. That is why one complaint can open a federal review: there is no other data stream watching.

## What this does NOT prove (limitations)
- A petition is not a finding of a defect. NHTSA can deny it. Most petitions end without a recall.
- One incident report (plus one additional brake complaint on file) is thin evidence. It could be a single faulty module, a wiring or installation fault on one trailer, or a tow-vehicle brake-controller misconfiguration rather than a systemic LCI defect.
- Population (5,542) is NHTSA's estimate, not a confirmed count.
- Whether the same LCI ABS modules appear on other RV brands is unknown from the sources checked; the petition's scope is Reflection trailers from MY2025, and ODI's review must answer the wider question.
- FARS per-model data does not cover trailers as a vehicle class, so no fatality-rate comparison is possible for the trailer itself.

## Strongest counterargument (full strength)
One owner, one trailer, multiple incidents. A single bad ABS module, a chafed wire, or a mis-set brake controller in the tow vehicle could produce every incident the petitioner describes, and none of it would generalize to the other 5,541 trailers. NHTSA opened the petition because the failure mode (brakes locking at speed) is severe if real, not because the evidence is strong. The Jeep petition opened the same day had five verified complaints across 261,685 vehicles; this one has one incident report. If the module were systematically defective, more than one owner in 5,542 would likely have noticed by now.

## Actionable takeaways
- If you tow a 2025-2027 Grand Design Reflection: test the trailer brakes in an empty lot before every trip (manual override on the brake controller, low speed, feel for grab or drag), and watch for a trailer that pulls, drags, or smells of hot brakes after a tow.
- If your trailer's brakes ever lock or drag on their own: stop, do not keep towing, and file a complaint at nhtsa.gov (Vehicle Owner Questionnaire) — this petition exists because one owner did.
- Same line, separate fix: if your Reflection is a 2024-2027 fifth wheel, check recall 26V616 (solar controller, OTA fix, letters mailed Nov 16, 2026) at nhtsa.gov/recalls or Grand Design 1-574-825-9679.
- Watch docket DP26-016: NHTSA's four-month goal puts a grant/deny decision around April 2027.

## Duplicate screen (run Dec 5, 2026, 12:30 PT)
- grand-design: only #1059 (solar controller recall, different defect). reflection: same. dp26-016: 0. trailer-brake: 0. lippert: 0. brake-lockup: 0.
- Killed this run: Ford 26V782 CO recall #1631 (+#1634), Porsche/BMW airbag 26V762/26V757 #1633, Jeep Compass 26V772 #1627, Durango 26V760 #1603, Waymo 26E087 #1619, Jeep Grand Cherokee brake booster DP #1639, Ford Explorer headlight 26V774 #1652, Ford 26V781 connecting rod #1657, Tesla SUA denial DP23-002 #1658, IIHS AEB pledge #1646, IIHS work-truck crash prevention #1629, NHTSA Recalls Next #1083, FMVSS 213a #1644, ADAS-modifications workshop #1535, FARS sober-driver paradox family (#1013 Solara, #1118/#1220 Land Cruiser, #908 Tracker, #1064 Veloster), Q1 2026 fatality estimate #814/#856, Genesis G80 26V664 (#1224/#1290/#1330), NHTSA H1 2026 DOT HS 813 875 (per #1652 note).

## Journalist / kicker
- Journalist: Mia Crumplezone (safety engineering, safety tech beat; least-recent heavy rotation check: Vin did #1658, Rex #1619; Mia fits the ABS-module engineering angle).
- Kicker: Investigation.
- Slug: 1659-grand-design-reflection-trailer-brake-lockup-dp26-016
- Title: "Your Trailer Can Lock Its Own Brakes. NHTSA Is Now Asking Why."

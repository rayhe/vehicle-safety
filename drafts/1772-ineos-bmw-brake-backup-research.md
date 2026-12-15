# #1772 Research: Ineos vs BMW brake redundancy (2026-12-15 run)

Journalist: Mia Crumplezone (safety engineering). Kicker: The Gap.
Duplicate screen: no Ineos/Grenadier, BMW iX3, 26V801, or 26V808 entries in queue. Rejected: Mazda Takata (#1768), Fiat Topolino (#1754), International 26V804/806 (#1756), Genesis GV80 (#1632), Durango wrong engine (#1603), Gillig neutral (#1630), Lucid airbag (#1724), RAV4 IIHS (#1244), CA AB435 (#1747).

## Primary sources (3+)
1. NHTSA Part 573 26V801 (Amendment 2, Dec 11, 2026), via The BRAKE Report Dec 14: 17 vehicles (16x 2024-2026 Grenadier, 1x 2025 Quartermaster built Apr 29, 2025), 100% defect estimate, Bolt Caliper M12 GRA-0000-003540. Two bolts per caliper, 8 per vehicle, 2.5 min/axle takt = 5 min/vehicle. Final bolt could be tightened after takt expired, no operator warning, detectable in equipment records. Identified in production Dec 2024, first field report Feb 2, 2026, second-operator check + bracket/process fix May 2026, line now blocks advance until all 8 fasteners verified. If bolt detaches: abnormal noise, second bolt keeps caliper secured, minor braking reduction at that wheel, controlled stop still possible; unfixed, caliper can contact rotating wheel, road hazard. Dealer notice Dec 18, 2026; Part 573 owner notice Feb 2, 2027, but NHTSA summary says Dec 18, 2026 (discrepancy to flag). Ineos 1-833-494-4748. Grenadier build window Mar 24, 2023 to Sep 2, 2026.
2. NHTSA Part 573 26V808 (Dec 10, 2026), via The BRAKE Report Dec 15: 4x 2027 BMW iX3 50 xDrive built Jul 23-Oct 15, 2026, 100% defect, Integrated Brake part 5B6F004-01 from ZF Koblenz. Extra sensor spring inside ECU housing can short circuit, disabling power-assisted braking, ABS, and DSC. Warning lamp/message shown. Longer stopping distances, handling affected. Traced from non-US vehicle Sep 16, 2026, supplier found spring Oct 8, November camera-image review, BMW recall decision Dec 3, no accidents/injuries reported. Dealers notified Dec 10, owner letters Feb 1, 2027, VINs searchable then. BMW 1-800-525-7417. Filing silent on how replacement differs / production correction date.
3. MotorBiscuit Dec 14, 2026 corroborates Ineos counts, takt, second-bolt redundancy, May 2026 safeguards, Feb 2, 2027 owner letters.
4. NHTSA recalls lookup https://www.nhtsa.gov/recalls for VIN checks.

## Original calculations
- Combined population 21 vehicles, both 100% defect estimates: certainty is total, exposure is tiny.
- Ineos: 1 suspect bolt of 8 per vehicle = 12.5% of caliper fasteners; redundancy ratio 2 bolts per caliper, failure degrades one wheel, backup remains.
- BMW: 1 stray spring disables 3 named functions (assist, ABS, DSC): single point, triple loss, no mechanical backup named in filing (base hydraulic braking remains but unassisted per longer-distance warning; do not overclaim total brake loss).
- Takt: 300 seconds / 8 bolts = 37.5 seconds per bolt including fitting; final bolt is the one the clock ate.
- Waits from Dec 15, 2026: BMW letters/VIN search Feb 1, 2027 = 48 days; Ineos Part 573 owner date Feb 2 = 49 days (or Dec 18 per NHTSA summary, 3 days; owners cannot tell which from summaries alone).
- Ineos detection lag: Dec 2024 production identification to May 2026 permanent fix = about 17 months; first field report Feb 2026 arrived about 14 months after internal identification.

## Kill test / angle
Not another recall roundup. Engineering contrast: mechanical redundancy fails soft, integrated electronics fail broad. Same week, same system (brakes), opposite failure geometry. Actionable: Grenadier owners listen for wheel noise and call Ineos now rather than wait for letter; iX3 owners cannot VIN-check until Feb 1, so call BMW; warning lamp means longer stops, leave gap.

## Limitations / counterargument
Tiny populations, no crashes reported for BMW, none stated for Ineos in sources read. 100% defect is estimate within recalled population, not fleet. BMW base braking not claimed lost; assist/ABS/DSC loss is serious but not no-brakes. Ineos second bolt prevents immediate caliper loss but detached bolt is still road hazard. Notification discrepancy may resolve in owners' favor (Dec 18).

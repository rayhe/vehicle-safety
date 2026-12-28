# 1925 Research: Tesla crossing semi, 11.2 seconds

## Kill test
Newsworthy and novel: amended complaint filed Dec 21, 2026 alleges vehicle data show camera detection 11.2s before fatal underride, path prediction final 6.5s, no warning/AEB/evasive action. No prior draft (filename search imam/monmouth/route-67 empty). Original contribution: convert times at reported 84 mph to distances and braking physics, compare with 55 mph posted limit.

## Sources
1. Amended complaint coverage / law-firm summary: Dec 21, 2026 Will County; May 15, 2025, U.S. 67 near Monmouth, 2025 Model 3, Hardware 4, Autopilot alleged engaged, semi crossing, detection 11.2s, prediction 6.5s, no FCW/AEB. Allegations, not findings. https://hutchinsonslaw.com/2026/12/25/dad-of-3-on-tesla-autopilot-careens-under-a-crossing-tractor-trailer-at-highway-speed-after-cameras-detected-the-semitruck-11-2-seconds-before-impact-lawsuit-claims/
2. Bloomberg via secondary summaries: about 84 mph past 55 mph signs, driver braked/steered about 1.5s before impact, police report blamed truck driver for failing to stop/yield. https://vibegraveyard.ai/story/tesla-autopilot-monmouth-crossing-truck-death-lawsuit/
3. Tesla Model 3 manual: FSD (Supervised)/driver assistance does not make car autonomous, fully attentive driver, intervention especially crossing intersections. https://www.tesla.com/ownersmanual/model3/en_us/GUID-59736DF1-31FA-4F67-8A3F-6111778939D9.html
4. NHTSA SGO 2021-01 third amendment: Level 2 crash reporting, effective June 16, 2025. https://www.nhtsa.gov/sites/nhtsa.gov/files/2025-04/third-amended-SGO-2021-01_2025.pdf
5. IIHS side underride: 35 mph test, guard prevented underride, no guard roof sheared; 301 of 1,542 passenger-vehicle occupant deaths in tractor-trailer crashes in 2015 struck trailer side; no federal side-guard mandate. https://ohsonline.com/articles/2017/05/11/iihs-touts-side-underride-guards-for-heavy-trucks.aspx

## Math (original)
84 mph = 123.2 ft/s. 11.2s = 1,380 ft. 6.5s = 801 ft. 1.5s = 185 ft.
Braking at 0.7g: 84 mph needs 337 ft pure braking, 460 ft with 1s reaction. 55 mph: 144 ft pure, 225 ft with 1s. Kinetic energy ratio (84/55)^2 = 2.33.
Caveat: constant-speed assumption; actual speed profile, detection definition, and complaint data unverified in court. Detection is not classification, prediction, or a braking decision.

## Counterargument
Truck driver allegedly failed to yield (police blamed truck); car reportedly 29 mph over limit; manual requires supervision; Level 2 is not self-driving; AEB may not be designed/validated for crossing trailers at 84 mph; plaintiffs' data interpretation untested, Tesla had not responded in Dec 22-23 coverage.

## Actionable
Treat Level 2 as cruise plus lane centering, cover brake at rural intersections/truck stops, obey limit (energy more than doubles 55 to 84), do not assume AEB sees crossing trailers.

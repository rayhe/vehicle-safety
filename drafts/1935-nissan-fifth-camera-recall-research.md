# 1935 Research: Nissan fifth rearview-camera recall

Angle: NHTSA 26V833 (reported Dec 17, 2026; Reuters Dec 29) recalls 196,617 2026 Kicks and Sentra for AV-controller software that can blank or distort the rearview image. It is at least the fifth Nissan FMVSS 111 camera campaign since Sep 2019. Kicks and Sentra each appear in three of the five. Three campaigns in about 18 months (Jun 2025 to Dec 2026) cover 340,457 vehicles. Five-campaign population sum is 1,722,663, a campaign-population sum, not a unique-vehicle count.

Primary / source set:
1. Reuters, Dec 29, 2026: 196,617 US vehicles, software error may intermittently blank or distort rear view, per NHTSA. https://www.reuters.com/legal/litigation/nissan-recall-over-196000-us-vehicles-over-rear-view-camera-glitch-2026-12-29/
2. DriveEdition recall summary of NHTSA 26V833 / Nissan R26B9: 2026 Kicks and Sentra, reported Dec 17, 2026, dealer AV Controller Assembly software update free, owner letters by Jan 29, 2027. https://driveedition.com/articles/nissan-recalls-196617-kicks-sentra-cars-rearview-camera
3. NHTSA acknowledgement 19V654 (Sep 12, 2019 report): 1,228,830 vehicles incl Kicks and Sentra; display settings could hide image and persist into next reverse event; FMVSS 111. https://static.oemdtc.com/Recall/19V654/RCAK-19V654-7175.pdf
4. NHTSA acknowledgement 23V628 (Sep 8, 2023): 153,376 Altima/Sentra; camera harness damage can distort or lose image. https://static.nhtsa.gov/odi/rcl/2023/RCAK-23V628-4932.pdf
5. NHTSA Part 573 25V324 (Jun 4, 2025): 79,755 Frontier/Kicks; center display software logic / IVI communication error can blank screen in reverse. https://static.nhtsa.gov/odi/rcl/2025/RCLRPT-25V324-1908.pdf
6. NHTSA 25V821 summary (Nov 26, 2025): 64,085 Murano/Armada/QX80; IVI startup software error can prevent rearview image in reverse; dealer or OTA update. https://www.carwhere.com/recalls/campaign/25V821000
7. Backover context: pre-rule NHTSA estimate about 210 deaths and 15,000 injuries a year; children under 5 were 31% of backover deaths; FMVSS 111 required cameras on vehicles built on/after May 1, 2018; projected saving 58 to 69 lives a year at full fleet equipage. Summarized at https://liveaccidenttracker.com/article/how-many-children-die-in-backover-crashes-each-year

Original calcs:
- 1,228,830 + 153,376 + 79,755 + 64,085 + 196,617 = 1,722,663.
- Last three: 79,755 + 64,085 + 196,617 = 340,457; Jun 4, 2025 to Dec 17, 2026 is about 18 months.
- New campaign is 3.07x the Nov 2025 campaign (196,617 / 64,085) and 2.47x Jun 2025 (196,617 / 79,755).
- Kicks: 2019, 2025, 2026. Sentra: 2019, 2023, 2026.

Kill test: fresh Dec 29 Reuters peg, repeat-failure census is novel, actionable VIN/dealer remedy, child backover stakes. Pass.

Limitations: five campaigns have different mechanisms (settings persistence, harness damage, display software, IVI startup, AV-controller software), so this is a repeat outcome, not proof of one root cause. Campaign populations may overlap in principle and must not be read as unique vehicles. Sources reviewed do not establish crashes or injuries for 26V833; do not claim none. Backover figures are pre-rule estimates, not a current annual count.

Counterargument: Nissan is recalling proactively, software remedies are comparatively cheap and fast, intermittent blank screens announce themselves to the driver unlike silent structural defects, and modern infotainment complexity makes camera recalls industry-wide. Rebuttal in article: a driver who has learned to trust the screen still loses the mandated 10-by-20-foot view at the exact moment of reversing, and repeat campaigns on the same nameplates suggest validation, not just complexity, is the issue.

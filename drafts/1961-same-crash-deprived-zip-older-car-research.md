# Research #1961: Same crash, more deprived ZIP, older car

## Primary sources
1. Cao et al., PLOS One, published Dec 30, 2026. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0364951
   - Linked 2019-2024 CRSS and FARS to ACS ZCTA deprivation.
   - Eligible: two-vehicle passenger/light-duty crashes, both drivers known injury status, exactly one fatal or suspected serious injury (K/A).
   - CRSS primary n=7,223 pairs. Per 1 SD higher deprivation vs paired driver, age/sex-adjusted OR 1.130 (95% CI 1.054-1.211).
   - Higher-deprivation driver vehicle mean age 10.85y vs 9.99y, paired diff 0.86y (0.54-1.18), n=6,026 unequal-score complete pairs. Older in 51.5%, same 4.4%, newer 44.1%.
   - Vehicle age/class adjustment: OR falls to 1.079 (1.000-1.163); same-sample log-OR attenuation 38.8%, marginal effect down 46.1%.
   - Restraint adjustment further: OR 1.068 (0.990-1.153).
   - Collision mechanics adjustment did not erase: OR 1.137 full sample.
   - FARS n=22,329: OR 1.177 (1.131-1.225), vehicle-adjusted 1.105 (1.065-1.148).
   - FARS nonlinearity: OR per SD 1.450 at mean deprivation -1, 1.206 at 0, 1.087 at +1.
   - CRSS death-only subset n=942: OR 1.022 (0.908-1.150), not clear. Important limit.
   - Median absolute deprivation difference weighted 0.483 SD; 49.2% at least 0.5 SD, 26.0% at least 1 SD.
   - Limitations: area deprivation not individual SES; discordant-pair selection; no delta-v; vehicle age/class only, no mass, maintenance, specific safety features, compatibility; police-reported serious injury classification error; attenuation not proof of mediation.
2. NHTSA CRSS: nationally representative probability sample of police-reported crashes. https://www.nhtsa.gov/crash-data-systems/crash-report-sampling-system
3. NHTSA FARS: fatal crashes, death within 30 days (via PLOS methods; FARS page in story guide).
4. IIHS vehicle redesign study: design changes reduced driver death risk; 2009 models about half 1984 risk, 7,700 fewer driver deaths in 2012 than unchanged designs. https://www.iihs.org/research-areas/bibliography/ref/2073

## Original calculations
- Typical pair median gap 0.483 SD: 1.130^0.483 = 1.061, about 6% higher odds, not 13%.
- Two-SD gap: 1.130^2 = 1.277, about 28% higher odds.
- FARS log-OR attenuation from vehicle adjustment: (ln1.177-ln1.105)/ln1.177 = 38.7%, nearly identical to CRSS 38.8% despite different crash frameworks.
- Odds are not probability: at a 50% conditional base, OR 1.13 maps to 53.1% vs 46.9% split in a discordant pair illustration.

## Kill test
Novel: not population death rates by income. Within the same collision, injury lands asymmetrically, and roughly two-fifths of the log-odds gradient is statistically absorbed by vehicle age/class in two independent federal systems. Counterweight: death-only CRSS null and area-level exposure.

## Journalist
Mia Crumplezone, forensic crash analysis. Kicker: The Gap.

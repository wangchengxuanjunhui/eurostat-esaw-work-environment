# Supplementary Tables S11 to S13 — Working-environment composition of non-fatal and fatal occupational accidents in 29 European countries with valid data, 2014–2024

This file contains the supplementary tables added in manuscript v0.17 (2026-12-25), prepared for Safety Science. Table S11 reports the exact paired sign-flip permutation tests with tail counts and zero-difference details for the 13 working-environment categories, responding to the Gate B v0.16 comment on the auditability of the exact permutation p values. Table S12 reports the threshold sensitivity analysis under alternative no-information share cut-offs (0.10, 0.20 and 0.30) and fatal 13-category sum thresholds (10, 20 and 30), varied one at a time or together. Table S13 is the country-level table of the eight leading working-environment categories (Table 7 of manuscript v0.14 to v0.16), moved here in v0.17 to keep the main text compact; Table 6 of the main text gives the three focus categories and Table_S10_country_level_all13_2024.md gives all 13 categories. Table S1 (country-year full table) is provided separately as Eurostat_WorkEnv_Table_S1.docx and .pdf, its codebook as Table_S1_codebook.md, and Supplementary Tables S2 to S9 with Supplementary Sections S1 to S3 as Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md.

## Table S11. Exact paired sign-flip permutation tests for the 13 working-environment categories (statistic: median paired difference; complete-pair main samples)

**Definitions.** The statistic is the median of the paired differences (FAT minus D_GE4 share) in the complete-pair main sample. Under the null hypothesis each paired difference keeps or flips its sign with equal probability, and all 2^n sign assignments are enumerated deterministically (no random sampling, no seed). The two-sided permutation p is the proportion of sign assignments whose absolute median paired difference is at least the absolute observed median (tolerance 1e-12). Zero differences remain zero under either sign and all 2^n assignments are retained with full multiplicity; assignments whose absolute median equals the observed absolute median enter the tail (greater-than-or-equal rule), and the tail is split into an equality component and a strict component. Higher FAT and Lower FAT count the pairs with a strictly higher or lower FAT share; Zero counts pairs with equal shares.

### Panel A. 2024 complete-pair main sample (n = 15 pairs, 2^15 = 32,768 sign assignments)

| Working environment | Pairs (n) | Higher FAT | Lower FAT | Zero | Tail count k | k / 32,768 | perm p | Tail: equal | Tail: strict |
|---|---|---|---|---|---|---|---|---|---|
| PUB (Public areas) | 15 | 14 | 1 | 0 | 256 | 0.007812 | 0.0078 | 256 | 0 |
| CON (Construction sites) | 15 | 13 | 2 | 0 | 256 | 0.007812 | 0.0078 | 256 | 0 |
| IND (Industrial premises) | 15 | 1 | 14 | 0 | 256 | 0.007812 | 0.0078 | 256 | 0 |
| AGR (Agricultural, forestry and fishery areas) | 15 | 14 | 1 | 0 | 256 | 0.007812 | 0.0078 | 256 | 0 |
| SERV (Commercial services and office areas) | 15 | 0 | 15 | 0 | 256 | 0.007812 | 0.0078 | 256 | 0 |
| HLTH (Health and medical facilities) | 15 | 0 | 14 | 1 | 256 | 0.007812 | 0.0078 | 256 | 0 |
| HOM_IN (Residential areas) | 15 | 3 | 12 | 0 | 3,584 | 0.109375 | 0.1094 | 2,304 | 1,280 |
| SPRT (Sports facilities) | 15 | 3 | 11 | 1 | 3,584 | 0.109375 | 0.1094 | 2,304 | 1,280 |
| WTR (Water or water-related locations) | 15 | 9 | 6 | 0 | 256 | 0.007812 | 0.0078 | 256 | 0 |
| AIR (Air or high altitude) | 15 | 10 | 5 | 0 | 256 | 0.007812 | 0.0078 | 256 | 0 |
| UNDGRD (Underground locations) | 15 | 6 | 7 | 2 | 32,768 | 1.000000 | 1.0000 | 13,728 | 19,040 |
| HPR (High-pressure environments) | 15 | 1 | 7 | 7 | 32,768 | 1.000000 | 1.0000 | 32,512 | 256 |
| OTH (Other locations n.e.c.) | 15 | 1 | 11 | 3 | 1,280 | 0.039062 | 0.0391 | 1,024 | 256 |

Zero differences in 2024: HLTH (CH); SPRT (EL); UNDGRD (EL, LT); HPR (BG, CH, EL, LT, LV, NL, RO); OTH (BG, PL, PT).

### Panel B. 2014 complete-pair main sample (n = 17 pairs, 2^17 = 131,072 sign assignments)

| Working environment | Pairs (n) | Higher FAT | Lower FAT | Zero | Tail count k | k / 131,072 | perm p | Tail: equal | Tail: strict |
|---|---|---|---|---|---|---|---|---|---|
| PUB (Public areas) | 17 | 16 | 1 | 0 | 512 | 0.003906 | 0.0039 | 512 | 0 |
| CON (Construction sites) | 17 | 14 | 3 | 0 | 2,816 | 0.021484 | 0.0215 | 2,304 | 512 |
| IND (Industrial premises) | 17 | 1 | 16 | 0 | 2,816 | 0.021484 | 0.0215 | 2,304 | 512 |
| AGR (Agricultural, forestry and fishery areas) | 17 | 16 | 1 | 0 | 512 | 0.003906 | 0.0039 | 512 | 0 |
| SERV (Commercial services and office areas) | 17 | 0 | 17 | 0 | 512 | 0.003906 | 0.0039 | 512 | 0 |
| HLTH (Health and medical facilities) | 17 | 0 | 16 | 1 | 512 | 0.003906 | 0.0039 | 512 | 0 |
| HOM_IN (Residential areas) | 17 | 6 | 11 | 0 | 512 | 0.003906 | 0.0039 | 512 | 0 |
| SPRT (Sports facilities) | 17 | 1 | 16 | 0 | 512 | 0.003906 | 0.0039 | 512 | 0 |
| WTR (Water or water-related locations) | 17 | 9 | 7 | 1 | 8,576 | 0.065430 | 0.0654 | 5,760 | 2,816 |
| AIR (Air or high altitude) | 17 | 10 | 7 | 0 | 512 | 0.003906 | 0.0039 | 512 | 0 |
| UNDGRD (Underground locations) | 17 | 6 | 10 | 1 | 79,592 | 0.607239 | 0.6072 | 24,024 | 55,568 |
| HPR (High-pressure environments) | 17 | 2 | 8 | 7 | 131,072 | 1.000000 | 1.0000 | 128,256 | 2,816 |
| OTH (Other locations n.e.c.) | 17 | 3 | 12 | 2 | 19,136 | 0.145996 | 0.1460 | 10,560 | 8,576 |

Zero differences in 2014: HLTH (CH); WTR (NL); UNDGRD (NL); HPR (BG, CH, HU, IE, LV, SI, UK); OTH (BG, UK).

**Note.** Tail count k is the number of sign assignments in the two-sided tail (absolute median paired difference at least the observed absolute median, tolerance 1e-12) out of all 2^n assignments. Repeated p values across categories do not reflect copying: the median is an order statistic, so the tail depends on the rank pattern of the absolute paired differences relative to the observed absolute median, not directly on the number of positive and negative pairs. In 2024 the eight categories with k = 256 (PUB, CON, IND, AGR, SERV, HLTH, WTR, AIR) each have 7 paired differences with absolute value below, 1 equal to and 7 above the observed absolute median; the 8 differences at or above the observed absolute median must keep the same sign while the 7 smaller ones flip freely (2 × 2^7 = 256), and the tail consists entirely of equality assignments (strict component 0). In 2014 the seven categories with k = 512 (AGR, SERV, HLTH, PUB, HOM_IN, SPRT, AIR) each have 8 absolute differences below and 8 above the observed absolute median, giving 2 × 2^8 = 512. WTR in 2024 (9 higher, 6 lower) and AIR (10 higher, 5 lower) share the same tail value 0.0078 with PUB (14 higher, 1 lower) because the minority-side absolute differences are smaller than the observed absolute median and cannot move the median out of the tail when flipped. All 26 p values were re-enumerated and match the exact permutation p column of Table 3 in the manuscript.

## Table S12. Threshold sensitivity of the restricted main sample and the three primary paired differences

### Panel A. 2024 threshold scenarios (percentage points in complete pairs)

| Scenario | No-information cut-off | Fatal 13-category sum threshold | D_GE4 countries | FAT countries | Complete pairs | P1 Public areas: median diff (95% CI) | P2 Construction sites: median diff (95% CI) | P3 Industrial premises: median diff (95% CI) |
|---|---|---|---|---|---|---|---|---|
| S0_main | 0.20 | 20 | 25 | 17 | 15 | +15.50 (+12.04 to +18.18) | +10.40 (+2.72 to +18.78) | −19.33 (−28.81 to −9.15) |
| S1_ninfo10 | 0.10 | 20 | 21 | 15 | 13 | +14.43 (+12.04 to +18.18) | +8.79 (+2.72 to +14.75) | −18.60 (−24.21 to −9.15) |
| S2_ninfo30 | 0.30 | 20 | 26 | 18 | 17 | +14.64 (+12.04 to +18.18) | +10.40 (+5.06 to +15.71) | −18.60 (−28.25 to −9.15) |
| S3_fat10 | 0.20 | 10 | 25 | 19 | 17 | +14.43 (+12.04 to +18.18) | +11.31 (+5.06 to +18.88) | −19.33 (−28.81 to −9.73) |
| S4_fat30 | 0.20 | 30 | 25 | 13 | 12 | +14.96 (+12.37 to +17.90) | +10.86 (+4.48 to +17.24) | −19.68 (−28.53 to −9.44) |
| S5_ninfo10_fat10 | 0.10 | 10 | 21 | 17 | 15 | +13.00 (+9.34 to +18.18) | +10.40 (+5.06 to +21.15) | −18.60 (−28.25 to −9.73) |
| S6_ninfo30_fat30 | 0.30 | 30 | 26 | 13 | 13 | +14.64 (+12.70 to +17.61) | +10.40 (+5.26 to +15.71) | −19.33 (−28.25 to −9.15) |

### Panel B. 2014 threshold scenarios (percentage points in complete pairs)

| Scenario | No-information cut-off | Fatal 13-category sum threshold | D_GE4 countries | FAT countries | Complete pairs | P1 Public areas: median diff (95% CI) | P2 Construction sites: median diff (95% CI) | P3 Industrial premises: median diff (95% CI) |
|---|---|---|---|---|---|---|---|---|
| S0_main | 0.20 | 20 | 23 | 17 | 17 | +15.91 (+11.05 to +23.88) | +8.25 (+5.96 to +11.19) | −18.71 (−25.34 to −9.80) |
| S1_ninfo10 | 0.10 | 20 | 21 | 16 | 15 | +13.80 (+11.05 to +17.47) | +8.25 (+4.06 to +11.19) | −18.36 (−26.02 to −6.88) |
| S2_ninfo30 | 0.30 | 20 | 24 | 19 | 19 | +17.26 (+12.17 to +23.88) | +8.25 (+5.96 to +9.96) | −18.71 (−25.34 to −15.24) |
| S3_fat10 | 0.20 | 10 | 23 | 19 | 19 | +17.26 (+12.17 to +25.36) | +8.25 (+5.96 to +11.19) | −20.92 (−25.80 to −15.24) |
| S4_fat30 | 0.20 | 30 | 23 | 15 | 15 | +13.80 (+11.05 to +18.92) | +8.25 (+4.06 to +11.44) | −18.36 (−25.34 to −6.88) |
| S5_ninfo10_fat10 | 0.10 | 10 | 21 | 18 | 17 | +15.91 (+11.05 to +25.36) | +8.25 (+4.06 to +11.19) | −18.71 (−26.02 to −9.80) |
| S6_ninfo30_fat30 | 0.30 | 30 | 24 | 16 | 16 | +14.86 (+11.05 to +18.92) | +8.34 (+7.83 to +11.19) | −18.46 (−23.13 to −9.80) |

**Note.** S0_main is the primary scenario (no-information share at most 0.20 and fatal 13-category sum at least 20). S1 lowered the no-information cut-off to 0.10, S2 raised it to 0.30, S3 lowered the fatal threshold to 10, S4 raised it to 30, S5 combined 0.10 with 10 and S6 combined 0.30 with 30. Median differences are FAT minus D_GE4 shares in the complete pairs meeting each scenario's criteria; 95% CIs are bootstrap intervals from country resampling with replacement within year (2,000 replicates, seed 20261224). Across all seven scenarios and both years, the direction of the three primary paired differences was unchanged and all scenario-level Wilcoxon two-sided p values and Benjamini–Hochberg q values were below 0.05 for the three primary outcomes (largest Wilcoxon p = 0.0191 and largest BH q = 0.031, both for construction sites in 2014 under S5_ninfo10_fat10). Sample size ranges across scenarios: 2024 D_GE4 21 to 26 countries, FAT 13 to 19, complete pairs 12 to 17; 2014 D_GE4 21 to 24, FAT 15 to 19, complete pairs 15 to 19. Median difference ranges across scenarios: 2024 public areas +13.00 to +15.50, construction sites +8.79 to +11.31, industrial premises −19.68 to −18.60; 2014 public areas +13.80 to +17.26, construction sites +8.25 to +8.34, industrial premises −20.92 to −18.36. Source: results_threshold_sensitivity_v017.json, generated by analyze_threshold_sensitivity_v017.py.

## Table S13. Country-level 2024 shares of the eight leading working-environment categories with Wilson 95% intervals and denominators (full valid sample, sensitivity; 28 countries, 13-category sum denominator)

**Panel A. Fatal accidents (FAT)**

| Country | Reported total | 13-cat sum | No-information share (%) | IND % (95% CI) | SERV % (95% CI) | PUB % (95% CI) | CON % (95% CI) | HLTH % (95% CI) | AGR % (95% CI) | HOM_IN % (95% CI) | SPRT % (95% CI) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AT | 103 | 103 | 0.0 | 9.7 (5.4–17.0) | 1.9 (0.5–6.8) | 20.4 (13.7–29.2) | 14.6 (9.0–22.6) | 0.0 (0.0–3.6) | 48.5 (39.1–58.1) | 1.9 (0.5–6.8) | 0.0 (0.0–3.6) |
| BG | 80 | 80 | 0.0 | 22.5 (14.7–32.8) | 5.0 (2.0–12.2) | 32.5 (23.2–43.4) | 28.7 (20.0–39.5) | 0.0 (0.0–4.6) | 7.5 (3.5–15.4) | 2.5 (0.7–8.7) | 0.0 (0.0–4.6) |
| CH | 54 | 54 | 0.0 | 14.8 (7.7–26.6) | 5.6 (1.9–15.1) | 29.6 (19.1–42.8) | 25.9 (16.1–38.9) | 0.0 (0.0–6.6) | 14.8 (7.7–26.6) | 1.9 (0.3–9.8) | 0.0 (0.0–6.6) |
| CY† | 5 | 5 | 0.0 | 0.0 (0.0–43.4) | 0.0 (0.0–43.4) | 40.0 (11.8–76.9) | 20.0 (3.6–62.4) | 0.0 (0.0–43.4) | 40.0 (11.8–76.9) | 0.0 (0.0–43.4) | 0.0 (0.0–43.4) |
| CZ | 70 | 64 | 8.6 | 21.9 (13.5–33.4) | 1.6 (0.3–8.3) | 31.2 (21.2–43.4) | 14.1 (7.6–24.6) | 0.0 (0.0–5.7) | 15.6 (8.7–26.4) | 0.0 (0.0–5.7) | 3.1 (0.9–10.7) |
| DE | 361 | 361 | 0.0 | 19.7 (15.9–24.1) | 5.3 (3.4–8.1) | 32.1 (27.5–37.1) | 16.3 (12.9–20.5) | 0.3 (0.0–1.6) | 19.7 (15.9–24.1) | 1.4 (0.6–3.2) | 0.8 (0.3–2.4) |
| DK† | 32 | 15 | 53.1 | 0.0 (0.0–20.4) | 0.0 (0.0–20.4) | 26.7 (10.9–52.0) | 73.3 (48.0–89.1) | 0.0 (0.0–20.4) | 0.0 (0.0–20.4) | 0.0 (0.0–20.4) | 0.0 (0.0–20.4) |
| EE† | 14 | 14 | 0.0 | 28.6 (11.7–54.6) | 0.0 (0.0–21.5) | 28.6 (11.7–54.6) | 35.7 (16.3–61.2) | 0.0 (0.0–21.5) | 7.1 (1.3–31.5) | 0.0 (0.0–21.5) | 0.0 (0.0–21.5) |
| EL | 55 | 54 | 1.8 | 14.8 (7.7–26.6) | 11.1 (5.2–22.2) | 24.1 (14.6–36.9) | 33.3 (22.2–46.6) | 0.0 (0.0–6.6) | 3.7 (1.0–12.5) | 0.0 (0.0–6.6) | 0.0 (0.0–6.6) |
| ES | 402 | 399 | 0.7 | 31.1 (26.7–35.8) | 2.8 (1.5–4.9) | 30.8 (26.5–35.5) | 18.8 (15.3–22.9) | 0.3 (0.0–1.4) | 9.3 (6.8–12.5) | 2.0 (1.0–3.9) | 0.0 (0.0–1.0) |
| FI | 36 | 28 | 22.2 | 21.4 (10.2–39.5) | 10.7 (3.7–27.2) | 17.9 (7.9–35.6) | 25.0 (12.7–43.4) | 0.0 (0.0–12.1) | 3.6 (0.6–17.7) | 3.6 (0.6–17.7) | 0.0 (0.0–12.1) |
| FR | 830 | 750 | 9.6 | 26.3 (23.2–29.5) | 20.7 (17.9–23.7) | 22.7 (19.8–25.8) | 15.2 (12.8–17.9) | 2.5 (1.6–3.9) | 4.3 (3.0–6.0) | 6.4 (4.9–8.4) | 0.4 (0.1–1.2) |
| HR | 48 | 22 | 54.2 | 13.6 (4.7–33.3) | 13.6 (4.7–33.3) | 18.2 (7.3–38.5) | 22.7 (10.1–43.4) | 0.0 (0.0–14.9) | 13.6 (4.7–33.3) | 4.5 (0.8–21.8) | 0.0 (0.0–14.9) |
| HU | 79 | 79 | 0.0 | 24.1 (16.0–34.5) | 3.8 (1.3–10.6) | 36.7 (26.9–47.7) | 17.7 (10.9–27.6) | 0.0 (0.0–4.6) | 13.9 (8.0–23.2) | 3.8 (1.3–10.6) | 0.0 (0.0–4.6) |
| IE† | 29 | 4 | 86.2 | 75.0 (30.1–95.4) | 0.0 (0.0–49.0) | 25.0 (4.6–69.9) | 0.0 (0.0–49.0) | 0.0 (0.0–49.0) | 0.0 (0.0–49.0) | 0.0 (0.0–49.0) | 0.0 (0.0–49.0) |
| IS† | 5 | 5 | 0.0 | 20.0 (3.6–62.4) | 0.0 (0.0–43.4) | 0.0 (0.0–43.4) | 80.0 (37.6–96.4) | 0.0 (0.0–43.4) | 0.0 (0.0–43.4) | 0.0 (0.0–43.4) | 0.0 (0.0–43.4) |
| IT | 482 | 324 | 32.8 | 21.6 (17.5–26.4) | 4.0 (2.4–6.7) | 47.8 (42.5–53.3) | 15.1 (11.6–19.4) | 0.6 (0.2–2.2) | 5.9 (3.8–9.0) | 1.2 (0.5–3.1) | 0.3 (0.1–1.7) |
| LT | 31 | 31 | 0.0 | 51.6 (34.8–68.0) | 0.0 (0.0–11.0) | 29.0 (16.1–46.6) | 12.9 (5.1–28.9) | 0.0 (0.0–11.0) | 6.5 (1.8–20.7) | 0.0 (0.0–11.0) | 0.0 (0.0–11.0) |
| LU† | 4 | 4 | 0.0 | 25.0 (4.6–69.9) | 0.0 (0.0–49.0) | 25.0 (4.6–69.9) | 25.0 (4.6–69.9) | 25.0 (4.6–69.9) | 0.0 (0.0–49.0) | 0.0 (0.0–49.0) | 0.0 (0.0–49.0) |
| LV | 25 | 25 | 0.0 | 32.0 (17.2–51.6) | 4.0 (0.7–19.5) | 40.0 (23.4–59.3) | 8.0 (2.2–25.0) | 0.0 (0.0–13.3) | 12.0 (4.2–30.0) | 4.0 (0.7–19.5) | 0.0 (0.0–13.3) |
| MT† | 4 | 4 | 0.0 | 0.0 (0.0–49.0) | 0.0 (0.0–49.0) | 0.0 (0.0–49.0) | 75.0 (30.1–95.4) | 0.0 (0.0–49.0) | 25.0 (4.6–69.9) | 0.0 (0.0–49.0) | 0.0 (0.0–49.0) |
| NL | 26 | 25 | 0.0 | 40.0 (23.4–59.3) | 8.0 (2.2–25.0) | 12.0 (4.2–30.0) | 8.0 (2.2–25.0) | 0.0 (0.0–13.3) | 0.0 (0.0–13.3) | 4.0 (0.7–19.5) | 4.0 (0.7–19.5) |
| NO | 25 | 22 | 12.0 | 0.0 (0.0–14.9) | 9.1 (2.5–27.8) | 45.5 (26.9–65.3) | 13.6 (4.7–33.3) | 0.0 (0.0–14.9) | 9.1 (2.5–27.8) | 0.0 (0.0–14.9) | 0.0 (0.0–14.9) |
| PL | 250 | 250 | 0.0 | 23.2 (18.4–28.8) | 5.2 (3.1–8.7) | 24.4 (19.5–30.1) | 23.2 (18.4–28.8) | 2.0 (0.9–4.6) | 9.6 (6.5–13.9) | 2.0 (0.9–4.6) | 0.4 (0.1–2.2) |
| PT | 120 | 120 | 0.0 | 13.3 (8.4–20.6) | 1.7 (0.5–5.9) | 25.0 (18.1–33.4) | 30.8 (23.3–39.6) | 0.0 (0.0–3.1) | 9.2 (5.2–15.7) | 1.7 (0.5–5.9) | 0.0 (0.0–3.1) |
| RO | 163 | 163 | 0.0 | 23.3 (17.5–30.4) | 1.2 (0.3–4.4) | 27.6 (21.3–34.9) | 20.2 (14.8–27.1) | 1.2 (0.3–4.4) | 18.4 (13.2–25.1) | 0.0 (0.0–2.3) | 0.6 (0.1–3.4) |
| SI† | 13 | 13 | 0.0 | 15.4 (4.3–42.2) | 7.7 (1.4–33.3) | 15.4 (4.3–42.2) | 46.2 (23.2–70.9) | 0.0 (0.0–22.8) | 7.7 (1.4–33.3) | 0.0 (0.0–22.8) | 0.0 (0.0–22.8) |
| SK | 25 | 22 | 12.0 | 9.1 (2.5–27.8) | 4.5 (0.8–21.8) | 45.5 (26.9–65.3) | 22.7 (10.1–43.4) | 0.0 (0.0–14.9) | 9.1 (2.5–27.8) | 0.0 (0.0–14.9) | 0.0 (0.0–14.9) |

**Panel B. Non-fatal accidents with more than three days of absence (D_GE4)**

| Country | Reported total | 13-cat sum | No-information share (%) | IND % (95% CI) | SERV % (95% CI) | PUB % (95% CI) | CON % (95% CI) | HLTH % (95% CI) | AGR % (95% CI) | HOM_IN % (95% CI) | SPRT % (95% CI) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AT | 56059 | 55824 | 0.4 | 38.5 (38.1–38.9) | 16.2 (15.9–16.5) | 11.1 (10.8–11.3) | 20.0 (19.6–20.3) | 4.1 (3.9–4.2) | 6.3 (6.1–6.5) | 1.3 (1.2–1.4) | 2.4 (2.3–2.5) |
| BG | 2263 | 2263 | 0.0 | 41.1 (39.1–43.1) | 19.4 (17.8–21.0) | 19.8 (18.2–21.5) | 7.6 (6.6–8.8) | 3.0 (2.4–3.8) | 2.6 (2.0–3.3) | 3.0 (2.4–3.8) | 0.6 (0.3–1.0) |
| CH | 99261 | 99261 | 0.0 | 24.0 (23.7–24.2) | 19.4 (19.1–19.6) | 17.6 (17.4–17.8) | 26.1 (25.8–26.4) | 0.0 (0.0–0.0) | 5.9 (5.7–6.0) | 3.0 (2.9–3.1) | 0.2 (0.1–0.2) |
| CY | 1320 | 1316 | 0.3 | 21.1 (19.0–23.4) | 34.9 (32.4–37.5) | 14.4 (12.6–16.4) | 19.1 (17.1–21.4) | 2.8 (2.0–3.9) | 2.4 (1.7–3.3) | 1.5 (1.0–2.3) | 0.6 (0.3–1.2) |
| CZ | 35874 | 34822 | 2.9 | 52.0 (51.5–52.5) | 13.5 (13.1–13.8) | 10.8 (10.5–11.1) | 3.7 (3.5–3.9) | 5.2 (4.9–5.4) | 4.5 (4.3–4.8) | 1.0 (0.9–1.1) | 1.0 (0.9–1.1) |
| DE | 761309 | 757272 | 0.5 | 39.7 (39.6–39.8) | 15.4 (15.3–15.4) | 11.3 (11.3–11.4) | 13.6 (13.5–13.7) | 7.3 (7.2–7.3) | 7.9 (7.8–7.9) | 1.7 (1.6–1.7) | 2.3 (2.3–2.3) |
| DK | 56285 | 11528 | 79.5 | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 18.6 (17.9–19.3) | 59.8 (58.9–60.7) | 0.0 (0.0–0.0) | 0.0 (0.0–0.0) | 18.8 (18.1–19.5) | 0.0 (0.0–0.0) |
| EE | 5118 | 5111 | 0.2 | 40.4 (39.1–41.8) | 19.6 (18.5–20.7) | 15.6 (14.6–16.6) | 6.8 (6.1–7.5) | 5.8 (5.2–6.4) | 4.5 (4.0–5.1) | 2.8 (2.4–3.3) | 2.8 (2.4–3.3) |
| EL | 5271 | 5166 | 2.0 | 24.5 (23.4–25.7) | 37.6 (36.3–38.9) | 24.9 (23.8–26.1) | 7.9 (7.2–8.7) | 1.5 (1.2–1.9) | 1.7 (1.4–2.1) | 1.1 (0.8–1.4) | 0.0 (0.0–0.1) |
| ES | 476082 | 471410 | 1.0 | 37.4 (37.3–37.5) | 19.4 (19.3–19.5) | 13.2 (13.1–13.3) | 10.0 (9.9–10.1) | 6.0 (5.9–6.1) | 6.1 (6.0–6.2) | 4.4 (4.4–4.5) | 2.0 (1.9–2.0) |
| FI | 31906 | 28625 | 10.3 | 31.2 (30.6–31.7) | 19.5 (19.0–20.0) | 12.2 (11.8–12.6) | 13.3 (12.9–13.7) | 12.0 (11.6–12.3) | 2.9 (2.7–3.1) | 1.8 (1.6–2.0) | 0.0 (0.0–0.0) |
| FR | 602845 | 440868 | 26.9 | 26.8 (26.7–26.9) | 35.1 (35.0–35.3) | 8.0 (8.0–8.1) | 9.9 (9.9–10.0) | 8.0 (7.9–8.1) | 4.7 (4.7–4.8) | 4.4 (4.4–4.5) | 2.1 (2.0–2.1) |
| HR | 7909 | 7734 | 2.2 | 33.2 (32.2–34.3) | 23.3 (22.4–24.3) | 18.3 (17.5–19.2) | 7.3 (6.7–7.9) | 5.2 (4.8–5.8) | 5.8 (5.3–6.4) | 2.6 (2.3–3.0) | 2.0 (1.8–2.4) |
| HU | 26190 | 26176 | 0.0 | 48.3 (47.7–48.9) | 15.5 (15.1–16.0) | 21.2 (20.7–21.7) | 3.0 (2.8–3.2) | 5.0 (4.7–5.2) | 4.3 (4.1–4.6) | 1.3 (1.2–1.4) | 0.6 (0.5–0.7) |
| IE | 22029 | 18056 | 18.0 | 31.4 (30.7–32.1) | 25.7 (25.0–26.3) | 2.1 (1.9–2.3) | 12.9 (12.4–13.4) | 19.3 (18.8–19.9) | 0.6 (0.5–0.8) | 4.9 (4.6–5.2) | 0.6 (0.5–0.7) |
| IS | 1459 | 1459 | 0.0 | 29.0 (26.7–31.4) | 19.4 (17.4–21.5) | 22.4 (20.3–24.6) | 13.2 (11.5–15.0) | 7.1 (5.9–8.5) | 2.1 (1.4–2.9) | 2.7 (2.0–3.7) | 1.8 (1.2–2.6) |
| IT | 262818 | 214780 | 18.3 | 39.1 (38.9–39.3) | 16.2 (16.0–16.3) | 17.6 (17.4–17.7) | 9.8 (9.7–10.0) | 7.4 (7.3–7.5) | 4.6 (4.5–4.7) | 3.6 (3.5–3.7) | 1.0 (1.0–1.1) |
| LT | 3234 | 3225 | 0.3 | 55.8 (54.0–57.5) | 15.8 (14.6–17.1) | 10.9 (9.8–12.0) | 6.7 (5.9–7.6) | 4.8 (4.1–5.6) | 2.2 (1.7–2.7) | 1.9 (1.4–2.4) | 0.7 (0.5–1.0) |
| LU | 5846 | 5836 | 0.2 | 27.1 (26.0–28.3) | 14.4 (13.5–15.3) | 11.5 (10.7–12.4) | 33.8 (32.6–35.1) | 3.5 (3.1–4.1) | 2.6 (2.2–3.0) | 3.7 (3.3–4.3) | 2.1 (1.7–2.5) |
| LV | 2291 | 2291 | 0.0 | 44.3 (42.2–46.3) | 20.6 (19.0–22.3) | 15.6 (14.2–17.1) | 6.3 (5.4–7.4) | 5.9 (5.0–6.9) | 3.5 (2.9–4.4) | 1.8 (1.3–2.4) | 0.7 (0.4–1.1) |
| MT | 1499 | 1437 | 4.1 | 32.8 (30.4–35.2) | 21.9 (19.9–24.1) | 18.8 (16.9–20.9) | 11.5 (9.9–13.2) | 8.2 (6.9–9.7) | 0.8 (0.5–1.5) | 3.8 (3.0–4.9) | 0.7 (0.4–1.3) |
| NL | 85177 | 82651 | 3.0 | 24.1 (23.9–24.4) | 16.8 (16.5–17.0) | 9.6 (9.4–9.8) | 2.9 (2.8–3.1) | 11.4 (11.2–11.6) | 1.7 (1.6–1.8) | 5.2 (5.1–5.4) | 1.6 (1.5–1.7) |
| NO | 18885 | 3187 | 83.1 | 15.9 (14.7–17.3) | 12.1 (11.0–13.3) | 15.7 (14.5–17.0) | 4.8 (4.1–5.6) | 27.9 (26.4–29.5) | 1.3 (0.9–1.7) | 1.0 (0.7–1.4) | 1.2 (0.8–1.6) |
| PL | 65517 | 65517 | 0.0 | 42.5 (42.1–42.9) | 24.4 (24.0–24.7) | 10.0 (9.7–10.2) | 4.4 (4.3–4.6) | 10.2 (9.9–10.4) | 1.9 (1.8–2.0) | 2.4 (2.3–2.5) | 0.8 (0.7–0.8) |
| PT | 127254 | 108275 | 14.9 | 42.6 (42.3–42.9) | 15.9 (15.7–16.2) | 8.8 (8.6–9.0) | 15.1 (14.9–15.3) | 6.3 (6.2–6.5) | 3.9 (3.7–4.0) | 3.4 (3.3–3.5) | 0.7 (0.7–0.8) |
| RO | 3762 | 3751 | 0.3 | 51.6 (50.0–53.2) | 9.7 (8.8–10.7) | 14.7 (13.6–15.8) | 8.9 (8.1–9.9) | 3.8 (3.2–4.5) | 3.3 (2.7–3.9) | 1.6 (1.3–2.1) | 0.3 (0.2–0.6) |
| SI | 13868 | 13858 | 0.1 | 45.4 (44.6–46.3) | 19.2 (18.6–19.9) | 10.0 (9.5–10.5) | 9.8 (9.3–10.3) | 5.6 (5.3–6.0) | 3.0 (2.7–3.3) | 2.6 (2.4–2.9) | 2.5 (2.3–2.8) |
| SK | 8136 | 8110 | 0.3 | 53.7 (52.6–54.7) | 17.2 (16.4–18.1) | 10.5 (9.9–11.2) | 3.8 (3.4–4.3) | 6.7 (6.2–7.3) | 4.4 (4.0–4.9) | 1.1 (0.9–1.4) | 1.1 (0.9–1.3) |

Note. All values in Table S13 refer to 2024 and use the 13-category sum as the main denominator. Each cell gives the country share as a percentage of the 13-category sum with its Wilson 95% interval in parentheses. Reported total = all reported accidents (TOTAL); 13-cat sum = accidents with a classified working-environment category; No-information share = accidents with no working-environment information (NINFO) divided by TOTAL. Countries are listed alphabetically and the same 28 countries appear in both panels. The eight categories are the eight leading working-environment categories by their 2024 median share in the full valid sample, taking the larger of the D_GE4 and FAT medians and excluding NINFO and TOTAL (IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT); the remaining five categories (WTR, OTH, AIR, UNDGRD and HPR) for both severities, with Wilson 95% intervals, are reported in Table S10, and the three focus categories with fatal counts are listed in Table 6. † Fatal 13-category sum below 20 accidents (8 countries: CY, DK, EE, IE, IS, LU, MT, SI). Source: Eurostat ESAW hsw_ph3_02, unit NR, sex TOTAL, age TOTAL, NACE Rev. 2 TOTAL, extracted 2026-12-24.

Source: Table 7 of manuscript v0.14 to v0.16 (unchanged). Table S10 in Table_S10_country_level_all13_2024.md extends this table to all 13 categories in both severity categories.


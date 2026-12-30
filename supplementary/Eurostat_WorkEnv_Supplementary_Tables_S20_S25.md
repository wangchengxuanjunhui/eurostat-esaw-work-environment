# Supplementary Tables S20–S25. External validation, country-level uncertainty, coverage threshold grid, leave-one-country-out and multiple-testing adjustments (JOSE v1)

**Overview.** This document consolidates Supplementary Tables S20 to S25 cited in the manuscript (Sections 2.4, 2.5 and 3.7 to 3.9). Table S20 is given in full below and is also provided as a standalone file Eurostat_WorkEnv_Supplementary_Table_S20.md. Tables S21 to S25 are provided as machine-readable UTF-8 CSV files and their column codebooks and summary panels are given below. All six tables are derived from the frozen Eurostat ESAW hsw_ph3_02 extraction (unit NR, sex TOTAL, age TOTAL, NACE Rev. 2 TOTAL, extracted 2026-12-24; cache sha256 prefix a26c7997c37e56af). Bootstrap intervals used 2,000 country resamples with seed 20261224, with five alternative seeds (20261230 to 20261234) used to quantify Monte Carlo stability. Table S20 derivation: upgrade_U1_external_validation.py; Tables S21 and S22 derivation: upgrade_U2_uncertainty.py; Tables S23 to S25 derivation: upgrade_U3_robustness.py. Machine-readable CSV files: Table_S21_country_level_wilson_2014_2024.csv, Table_S22_country_paired_diff_newcombe_2014_2024.csv, Table_S23_threshold_grid_2014_2024.csv, Table_S24_leave_one_country_out_2014_2024.csv and Table_S25_bh_holm_adjustment_2014_2024.csv.

---

## Table S20. External validation against Eurostat published values and cross-table totals

**Note.** External validation of the frozen hsw_ph3_02 extraction (unit NR, sex TOTAL, age TOTAL, NACE Rev. 2 TOTAL, extracted 2026-12-24) against independent official Eurostat products. The reference products are the Eurostat news release “25% of fatal work accidents happened in public areas” (published 2 December 2025, data source hsw_ph3_02, 2023 data, retrieved 30 December 2026), the separate ESAW table hsw_mi08 (accidents at work by sex and severity, NACE total, updated 25 September 2026, extracted 30 December 2026) and a 30 December 2026 hsw_ph3_02 API extraction for five NACE sectors of EU27 in 2023. All external comparisons use the official reported-total (TOTAL) denominator so that they match the published products, whereas the main analysis uses the 13-category sum (SUM13) denominator and Panel F quantifies the difference between the two denominators. Because the news release was based on the 2025 data vintage and hsw_ph3_02 was updated on 21 October 2026, tolerances were set to the size of the 2023 fatal-count revision: 0.05 percentage points for overall D_GE4, 0.25 for overall FAT, 0.05 for sector D_GE4 and 0.75 for sector FAT. All comparisons are descriptive. Panels A to D and F to I reproduce values recorded in upgrade_U1_external_validation.json (38 assertions, 0 failed) and the F_external block of upgrade_U3_robustness.json (116 assertions, 0 failed). Derivation scripts: upgrade_U1_external_validation.py and upgrade_U3_robustness.py. Source: Eurostat ESAW hsw_ph3_02 and hsw_mi08 and Eurostat news release ddn-20251202-1, accessed 30 December 2026.

**Summary of agreement.** All 19 published percentages (11 overall and 8 sector values) were reproduced within the pre-specified revision tolerances. Across the 7 overall non-fatal percentages the maximum absolute difference was 0.045 percentage points (mean 0.018) and across the 4 overall fatal percentages 0.228 points (mean 0.154), with identical leading orders. Across the 3 non-fatal and 5 fatal sector percentages the maximum absolute differences were 0.035 and 0.625 points. The 2023 fatal total rose from 3,298 in the news release to 3,322 in the 21 October 2026 data vintage (+24, +0.73%), while the non-fatal total of 2,824,711 was unchanged and rounded to 2.82 million as published. EU27 totals matched exactly between hsw_mi08 and hsw_ph3_02 in four of four comparisons. The 26 recomputed 2024 EU27 category shares matched the frozen v027 analysis file with a maximum absolute difference of 0.000000 points. Against the same-extraction 2024 EU27 aggregate, the country-median rank correlations were 0.9835 for D_GE4 and 0.9665 for FAT, with the same top three categories in both severity categories.

**Panel A. Overall shares in the 2023 EU27 news release against recomputation (TOTAL denominator, %)**

| Severity | Category | Published (%) | Recomputed (%) | Difference (percentage points) |
|---|---|---:|---:|---:|
| D_GE4 | industrial premises (IND) | 32.0 | 32.045 | +0.045 |
| D_GE4 | commercial services and office areas (SERV) | 17.8 | 17.814 | +0.014 |
| D_GE4 | public areas (PUB) | 10.2 | 10.201 | +0.001 |
| D_GE4 | construction sites (CON) | 10.2 | 10.199 | −0.001 |
| D_GE4 | health and medical facilities (HLTH) | 6.4 | 6.438 | +0.038 |
| D_GE4 | agricultural areas (AGR) | 4.8 | 4.805 | +0.005 |
| D_GE4 | residential areas (HOM_IN) | 2.9 | 2.881 | −0.019 |
| FAT | public areas (PUB) | 25.0 | 24.834 | −0.166 |
| FAT | industrial premises (IND) | 19.8 | 19.928 | +0.128 |
| FAT | construction sites (CON) | 16.9 | 17.128 | +0.228 |
| FAT | agricultural areas (AGR) | 10.6 | 10.506 | −0.094 |

**Panel B. Fatal counts and totals in the 2023 EU27 news release against recomputation**

| Item | Published | Recomputed | Difference |
|---|---:|---:|---:|
| public areas (PUB) fatal count | 825 | 825 | +0 |
| industrial premises (IND) fatal count | 654 | 662 | +8 |
| construction sites (CON) fatal count | 556 | 569 | +13 |
| agricultural areas (AGR) fatal count | 349 | 349 | +0 |
| Fatal accidents, total | 3,298 | 3,322 | +24 (+0.73%) |
| Non-fatal accidents with more than three days of absence, total | 2.82 million | 2,824,711 | unchanged, rounded as published |

The 2023 EU27 non-fatal total was 2,824,711 (no-information share 12.06%, 13-category sum 2,484,033, coverage ratio 87.94%), and the fatal total was 3,322 (no-information share 11.83%, 13-category sum 2,927, coverage ratio 88.11%; the 13 categories fall short of the total by 2 accidents after rounding).

**Panel C. Sector shares in the 2023 EU27 news release against recomputation (TOTAL denominator, %)**

| Severity | NACE sector | Category | Count / sector total | Published (%) | Recomputed (%) | Difference (percentage points) |
|---|---|---|---:|---:|---:|---:|
| D_GE4 | C Manufacturing | industrial premises (IND) | 414,424 / 522,375 | 79.3 | 79.335 | +0.035 |
| D_GE4 | F Construction | construction sites (CON) | 219,740 / 365,020 | 60.2 | 60.199 | −0.001 |
| D_GE4 | A Agriculture, forestry and fishing | agricultural areas (AGR) | 82,854 / 114,621 | 72.3 | 72.285 | −0.015 |
| FAT | H Transportation and storage | public areas (PUB) | 316 / 546 | 58.5 | 57.876 | −0.625 |
| FAT | G Distributive trades | public areas (PUB) | 89 / 248 | 36.3 | 35.887 | −0.413 |
| FAT | C Manufacturing | industrial premises (IND) | 227 / 446 | 50.9 | 50.897 | −0.003 |
| FAT | A Agriculture, forestry and fishing | agricultural areas (AGR) | 275 / 426 | 64.6 | 64.554 | −0.046 |
| FAT | F Construction | construction sites (CON) | 416 / 802 | 51.6 | 51.870 | +0.270 |

**Panel D. Cross-table check of EU27 total counts, hsw_mi08 against hsw_ph3_02**

| Year | Severity | hsw_mi08 | hsw_ph3_02 TOTAL | Equal |
|---|---|---:|---:|---|
| 2023 | D_GE4 | 2,824,711 | 2,824,711 | yes |
| 2023 | FAT | 3,322 | 3,322 | yes |
| 2024 | D_GE4 | 2,780,969 | 2,780,969 | yes |
| 2024 | FAT | 3,367 | 3,367 | yes |

**Panel E. 2024 EU27 category shares recomputed from hsw_ph3_02 against the frozen v027 file (SUM13 denominator, %)**

| Category | D_GE4 recomputed | D_GE4 v027 | D_GE4 difference | FAT recomputed | FAT v027 | FAT difference |
|---|---:|---:|---:|---:|---:|---:|
| industrial premises (IND) | 36.375 | 36.375 | 0.000 | 23.589 | 23.589 | 0.000 |
| construction sites (CON) | 11.341 | 11.341 | 0.000 | 18.790 | 18.790 | 0.000 |
| agricultural areas (AGR) | 5.694 | 5.694 | 0.000 | 10.781 | 10.781 | 0.000 |
| commercial services and office areas (SERV) | 20.404 | 20.404 | 0.000 | 8.178 | 8.178 | 0.000 |
| health and medical facilities (HLTH) | 7.267 | 7.267 | 0.000 | 1.048 | 1.048 | 0.000 |
| public areas (PUB) | 11.589 | 11.589 | 0.000 | 29.199 | 29.199 | 0.000 |
| residential areas (HOM_IN) | 3.234 | 3.234 | 0.000 | 2.805 | 2.805 | 0.000 |
| sports facilities (SPRT) | 1.820 | 1.820 | 0.000 | 0.406 | 0.406 | 0.000 |
| air or high altitude (AIR) | 0.392 | 0.392 | 0.000 | 2.062 | 2.062 | 0.000 |
| underground (UNDGRD) | 0.182 | 0.182 | 0.000 | 1.014 | 1.014 | 0.000 |
| water or water-related locations (WTR) | 0.281 | 0.281 | 0.000 | 1.419 | 1.419 | 0.000 |
| high-pressure environments (HPR) | 0.022 | 0.022 | 0.000 | 0.101 | 0.101 | 0.000 |
| other locations not elsewhere classified (OTH) | 1.398 | 1.398 | 0.000 | 0.608 | 0.608 | 0.000 |

Across all 26 category-severity cells the maximum absolute difference was 0.000000 percentage points. The 2024 EU27 counts were identical to v027: D_GE4 total 2,780,969, 13-category sum 2,375,895, no-information share 14.57%, and FAT total 3,367, 13-category sum 2,959, no-information share 12.09%.

**Panel F. Denominator comparison for the 2023 EU27 aggregate: TOTAL against SUM13 (%)**

| Severity | Category | TOTAL denominator (%) | SUM13 denominator (%) | Difference (percentage points) |
|---|---|---:|---:|---:|
| D_GE4 | industrial premises (IND) | 32.04 | 36.44 | +4.40 |
| D_GE4 | commercial services and office areas (SERV) | 17.81 | 20.26 | +2.45 |
| D_GE4 | public areas (PUB) | 10.20 | 11.60 | +1.40 |
| D_GE4 | construction sites (CON) | 10.20 | 11.60 | +1.40 |
| D_GE4 | health and medical facilities (HLTH) | 6.44 | 7.32 | +0.88 |
| D_GE4 | agricultural areas (AGR) | 4.81 | 5.46 | +0.65 |
| FAT | industrial premises (IND) | 19.93 | 22.62 | +2.69 |
| FAT | commercial services and office areas (SERV) | 6.71 | 7.62 | +0.91 |
| FAT | public areas (PUB) | 24.83 | 28.19 | +3.36 |
| FAT | construction sites (CON) | 17.13 | 19.44 | +2.31 |
| FAT | health and medical facilities (HLTH) | 0.57 | 0.65 | +0.08 |
| FAT | agricultural areas (AGR) | 10.51 | 11.92 | +1.41 |

**Panel G. 2024 EU27 aggregate against the 2024 restricted main-sample country medians (SUM13 denominator, %)**

| Severity | Category | EU27 2024 aggregate (%) | Restricted main-sample median (%) | Median minus aggregate (percentage points) |
|---|---|---:|---:|---:|
| D_GE4 | industrial premises (IND) | 36.38 | 39.07 | +2.69 |
| D_GE4 | construction sites (CON) | 11.34 | 9.81 | −1.53 |
| D_GE4 | agricultural areas (AGR) | 5.69 | 3.25 | −2.44 |
| D_GE4 | commercial services and office areas (SERV) | 20.40 | 19.35 | −1.05 |
| D_GE4 | health and medical facilities (HLTH) | 7.27 | 5.77 | −1.49 |
| D_GE4 | public areas (PUB) | 11.59 | 13.21 | +1.63 |
| FAT | industrial premises (IND) | 23.59 | 22.50 | −1.09 |
| FAT | construction sites (CON) | 18.79 | 17.72 | −1.07 |
| FAT | agricultural areas (AGR) | 10.78 | 9.27 | −1.51 |
| FAT | commercial services and office areas (SERV) | 8.18 | 4.55 | −3.63 |
| FAT | health and medical facilities (HLTH) | 1.05 | 0.00 | −1.05 |
| FAT | public areas (PUB) | 29.20 | 29.63 | +0.43 |

- Rank correlation across the 13 categories between the 2024 restricted main-sample country medians and the same-extraction EU27 2024 aggregate: D_GE4 0.9835, FAT 0.9665 (Spearman).
- Top three categories, D_GE4: IND, SERV, PUB in both the EU27 aggregate and the restricted medians. Top three categories, FAT: PUB, IND, CON in both.

**Panel H. Within-EU27 aggregate paired differences, FAT minus D_GE4, 2024 (percentage points)**

| Category | FAT minus D_GE4 (percentage points) |
|---|---:|
| public areas (PUB) | +17.61 |
| construction sites (CON) | +7.45 |
| industrial premises (IND) | −12.79 |
| agricultural areas (AGR) | +5.09 |
| commercial services and office areas (SERV) | −12.23 |
| health and medical facilities (HLTH) | −6.22 |

The EU27 aggregate contrast has the same sign as the within-country paired median differences for public areas, construction sites and industrial premises in both 2014 and 2024.

**Panel I. Rank correlation of the 13-category order across the 30 threshold settings with the 2024 EU27 aggregate**

| Year | D_GE4 minimum | D_GE4 maximum | FAT minimum | FAT maximum |
|---|---:|---:|---:|---:|
| 2014 | 0.9890 | 1.0000 | 0.9137 | 0.9766 |
| 2024 | 0.9835 | 0.9835 | 0.9449 | 0.9721 |

Spearman rank correlations between the category medians under each of the 30 coverage-threshold settings (ninfo_cut 0.05 to 0.30 crossed with fatal 13-category sum thresholds 10 to 30) and the same-extraction 2024 EU27 aggregate. Values are ranges across the 30 settings for each year.

---

## Table S21. Country-level working-environment shares with Wilson 95% intervals, 2014 and 2024 (1,404 rows)

**Note.** Table S21 reports the country-level share with its Wilson score 95% interval (z = 1.959963984540054) for both severity categories, all 13 working-environment categories and both years (2014 and 2024). The interval treats x/n as a binomial proportion on the 13-category sum denominator n and ignores the multinomial dependence across categories. It describes count uncertainty only and does not cover reporting coverage, classification error or the no-information share. Rows cover the 26 countries with valid distributions in 2014 and the 28 countries valid in 2024 (29 countries overall; 1,404 rows). `in_restricted_main` marks the restricted main sample (no-information share at most 20% and, for fatal accidents, a fatal 13-category sum of at least 20). `sparse_lt5` marks counts below 5 (reporting rule R2: retained for completeness only and not used for country ranking or narrative claims). `low_count_year` marks fatal country-years with a 13-category sum below 20 (reporting rule R3). No primary suppression is applied to these public aggregate data (R4), and country ranks are not interpreted (R5). Machine-readable UTF-8 CSV: Table_S21_country_level_wilson_2014_2024.csv (1,404 rows, 13 columns). Source: Eurostat ESAW hsw_ph3_02, extracted 2026-12-24. Derivation script: upgrade_U2_uncertainty.py, results in upgrade_U2_uncertainty.json.

**Panel A. Rows and flags by year and severity**

| Year | Severity | Countries | Rows | Restricted-main rows | sparse_lt5 rows | low_count_year rows |
|---|---|---:|---:|---:|---:|---:|
| 2014 | D_GE4 | 26 | 338 | 299 | 40 | 0 |
| 2014 | FAT | 26 | 338 | 221 | 234 | 78 |
| 2024 | D_GE4 | 28 | 364 | 325 | 55 | 0 |
| 2024 | FAT | 28 | 364 | 221 | 274 | 104 |
| 2014–2024 | both | 29 (overall) | 1,404 | 1,066 | 603 | 182 |

**Panel B. Median Wilson 95% interval width in the restricted main sample for the six leading categories (percentage points)**

| Category | 2014 D_GE4 | 2024 D_GE4 | 2014 FAT | 2024 FAT |
|---|---:|---:|---:|---:|
| agricultural areas (AGR) | 0.73 | 0.57 | 11.17 | 13.32 |
| construction sites (CON) | 0.61 | 0.98 | 13.59 | 17.04 |
| health and medical facilities (HLTH) | 0.72 | 0.77 | 3.20 | 4.64 |
| industrial premises (IND) | 1.40 | 1.66 | 17.04 | 18.05 |
| public areas (PUB) | 1.15 | 1.00 | 17.04 | 20.80 |
| commercial services and office areas (SERV) | 1.15 | 1.31 | 6.26 | 9.28 |

**Panel C. Column codebook**

| Column | Definition |
|---|---|
| year | Reference year (2014 or 2024). |
| severity | D_GE4 = non-fatal accidents with more than three calendar days of absence; FAT = fatal accidents. |
| geo | Eurostat two-letter country code (29 countries overall; 26 in 2014 and 28 in 2024). |
| category | Working-environment category code (IND, CON, AGR, SERV, HLTH, PUB, HOM_IN, SPRT, AIR, UNDGRD, WTR, HPR, OTH). |
| in_restricted_main | True when the country-year belongs to the restricted main sample for that severity (no-information share at most 20% and, for FAT, 13-category fatal sum at least 20). |
| n_sum13 | 13-category sum denominator of the country-year and severity (number of classified accidents). |
| x | Number of accidents in the category. |
| share | x / n_sum13 as a proportion (0 to 1). |
| wilson_lo | Lower bound of the Wilson score 95% interval for share (proportion scale). |
| wilson_hi | Upper bound of the Wilson score 95% interval for share (proportion scale). |
| width_pp | (wilson_hi − wilson_lo) × 100 in percentage points. |
| sparse_lt5 | True when x < 5 (reporting rule R2 flag, reported for completeness only). |
| low_count_year | True when the fatal 13-category sum is below 20 (reporting rule R3 flag); False for D_GE4 rows. |

---

## Table S22. Within-country-year FAT minus D_GE4 paired differences with Newcombe 95% intervals, 2014 and 2024 (1,118 rows)

**Note.** Table S22 reports the within-country-year difference between the fatal share and the non-fatal (D_GE4) share for the same category (percentage points) with the Newcombe method 10 hybrid score 95% interval, which combines the two Wilson intervals of the severity-specific shares and treats them as proportions on the same 13-category sum denominator. The interval is a descriptive approximation and ignores within-category dependence across the 13 categories; it does not cover reporting coverage or classification error. `sample` distinguishes the primary complete-pair sample (complete_pair: both severity categories met the restricted main-sample criteria) from the full valid pair sensitivity sample (full_valid_pair). Rows cover 2014 complete pairs (17 countries, 221 rows), 2014 full valid pairs (26 countries, 338 rows), 2024 complete pairs (15 countries, 195 rows) and 2024 full valid pairs (28 countries, 364 rows), 1,118 rows in total. Machine-readable UTF-8 CSV: Table_S22_country_paired_diff_newcombe_2014_2024.csv (1,118 rows, 23 columns). Source: Eurostat ESAW hsw_ph3_02, extracted 2026-12-24. Derivation script: upgrade_U2_uncertainty.py, results in upgrade_U2_uncertainty.json.

**Panel A. Rows and countries by year and sample**

| Year | Sample | Countries | Rows | Rows with CI excluding zero |
|---|---|---:|---:|---:|
| 2014 | complete_pair | 17 | 221 | 97 |
| 2014 | full_valid_pair | 26 | 338 | 125 |
| 2024 | complete_pair | 15 | 195 | 86 |
| 2024 | full_valid_pair | 28 | 364 | 123 |
| 2014–2024 | both | 29 (overall) | 1,118 | 431 |

**Panel B. Primary complete-pair sample, six leading categories: median difference, direction counts and interval width**

| Year | Category | n pairs | Median difference (pp) | Countries higher / lower / equal | CI excludes zero positive / negative | Median CI width (pp) |
|---|---|---:|---:|---|---|---:|
| 2024 | industrial premises (IND) | 15 | −19.33 | 1 / 14 / 0 | 0 / 10 | 18.60 |
| 2024 | construction sites (CON) | 15 | +10.40 | 13 / 2 / 0 | 9 / 0 | 17.04 |
| 2024 | agricultural areas (AGR) | 15 | +7.71 | 14 / 1 / 0 | 11 / 0 | 13.41 |
| 2024 | commercial services and office areas (SERV) | 15 | −14.23 | 0 / 15 / 0 | 0 / 13 | 9.33 |
| 2024 | health and medical facilities (HLTH) | 15 | −5.17 | 0 / 14 / 1 | 0 / 6 | 5.41 |
| 2024 | public areas (PUB) | 15 | +15.50 | 14 / 1 / 0 | 13 / 0 | 20.82 |
| 2014 | industrial premises (IND) | 17 | −18.71 | 1 / 16 / 0 | 1 / 11 | 17.52 |
| 2014 | construction sites (CON) | 17 | +8.25 | 14 / 3 / 0 | 10 / 1 | 13.80 |
| 2014 | agricultural areas (AGR) | 17 | +5.47 | 16 / 1 / 0 | 10 / 0 | 11.18 |
| 2014 | commercial services and office areas (SERV) | 17 | −14.24 | 0 / 17 / 0 | 0 / 16 | 6.27 |
| 2014 | health and medical facilities (HLTH) | 17 | −4.36 | 0 / 16 / 1 | 0 / 9 | 3.97 |
| 2014 | public areas (PUB) | 17 | +15.91 | 16 / 1 / 0 | 13 / 0 | 17.37 |

**Panel C. Column codebook**

| Column | Definition |
|---|---|
| year | Reference year (2014 or 2024). |
| sample | complete_pair = primary complete-pair sample; full_valid_pair = full valid pair sensitivity sample. |
| geo | Eurostat two-letter country code. |
| category | Working-environment category code. |
| n_ge4 | 13-category sum denominator for D_GE4 in the country-year. |
| x_ge4 | Number of D_GE4 accidents in the category. |
| share_ge4_pct | D_GE4 category share, percentage of the 13-category sum. |
| wilson_ge4_lo_pct, wilson_ge4_hi_pct | Wilson score 95% interval for the D_GE4 share (percentage points). |
| n_fat | 13-category sum denominator for FAT in the country-year. |
| x_fat | Number of FAT accidents in the category. |
| share_fat_pct | FAT category share, percentage of the 13-category sum. |
| wilson_fat_lo_pct, wilson_fat_hi_pct | Wilson score 95% interval for the FAT share (percentage points). |
| diff_pp | share_fat_pct minus share_ge4_pct in percentage points. |
| newcombe_lo_pp, newcombe_hi_pp | Newcombe method 10 hybrid score 95% interval for diff_pp (percentage points). |
| newcombe_width_pp | newcombe_hi_pp minus newcombe_lo_pp in percentage points. |
| ci_excludes_zero | True when the Newcombe interval excludes zero. |
| ci_excludes_zero_pos | True when the interval lies entirely above zero. |
| ci_excludes_zero_neg | True when the interval lies entirely below zero. |
| sparse_fat_lt5 | True when x_fat < 5 (reporting rule R2 flag). |
| low_count_fat_year | True when the fatal 13-category sum is below 20 (reporting rule R3 flag). |

---

## Table S23. Coverage threshold grid: 30 settings per year for 2014 and 2024 (60 rows)

**Note.** Table S23 reports a coverage threshold grid that crosses six no-information share limits (ninfo_cut = 0.05, 0.10, 0.15, 0.20, 0.25 and 0.30) with five minimum fatal 13-category sum thresholds (fat_min = 10, 15, 20, 25 and 30), giving 30 settings per year and 60 rows in total. The grid is a post hoc robustness check and is not interpreted as 30 inferential tests. `pair_PUB_pp`, `pair_CON_pp` and `pair_IND_pp` are the median within-country-year fatal minus non-fatal paired differences in percentage points under each setting, and `pair_*_p` are the corresponding two-sided Wilcoxon signed-rank p values. `spearman_vs_baseline_*` is the Spearman rank correlation of the 13 category medians under the setting with the baseline restricted main sample of the same year, and `spearman_vs_eu27_*` is the Spearman rank correlation with the same-extraction 2024 EU27 aggregate (Supplementary Table S17). Across all 30 settings in both years the three primary paired differences kept their sign and Wilcoxon p < 0.05 in 30 of 30 settings. Machine-readable UTF-8 CSV: Table_S23_threshold_grid_2014_2024.csv (60 rows, 28 columns). Source: Eurostat ESAW hsw_ph3_02, extracted 2026-12-24. Derivation script: upgrade_U3_robustness.py, results in upgrade_U3_robustness.json.

**Panel A. Sample-size and effect ranges across the 30 settings**

| Year | n D_GE4 | n FAT | n pairs | P1 PUB median range (pp) | P2 CON median range (pp) | P3 IND median range (pp) | Wilcoxon p < 0.05 (settings per outcome) | Spearman vs baseline D_GE4 | Spearman vs baseline FAT | Spearman vs EU27 D_GE4 | Spearman vs EU27 FAT |
|---|---|---|---:|---|---|---:|---|---|---|---|
| 2014 | 19–24 | 14–21 | 13–21 | +13.16 to +17.47 | +8.25 to +8.44 | −20.92 to −17.38 | 30 of 30 each | 0.9835–1.0000 | 0.9256–1.0000 | 0.9890–1.0000 | 0.9137–0.9766 |
| 2024 | 21–26 | 11–20 | 10–19 | +12.97 to +15.50 | +7.51 to +11.51 | −19.68 to −15.43 | 30 of 30 each | 1.0000–1.0000 | 0.9780–1.0000 | 0.9835–0.9835 | 0.9449–0.9721 |

**Panel B. Column codebook**

| Column | Definition |
|---|---|
| year | Reference year (2014 or 2024). |
| ninfo_cut | Maximum no-information share threshold (0.05 to 0.30 in steps of 0.05). |
| fat_min | Minimum fatal 13-category sum threshold (10 to 30 in steps of 5). |
| n_ge4, n_fat, n_pair | Number of countries in the restricted main sample for D_GE4 and FAT and number of complete pairs under the setting. |
| median_ge4_IND_pp, median_ge4_SERV_pp, median_ge4_PUB_pp, median_ge4_CON_pp, median_ge4_HLTH_pp, median_ge4_AGR_pp | Country median D_GE4 share (percentage points) for the six leading categories under the setting. |
| median_fat_PUB_pp, median_fat_CON_pp, median_fat_IND_pp, median_fat_AGR_pp, median_fat_SERV_pp, median_fat_HLTH_pp | Country median FAT share (percentage points) for the six leading categories under the setting. |
| pair_PUB_pp, pair_CON_pp, pair_IND_pp | Median within-country-year FAT minus D_GE4 paired difference (percentage points) for the three primary outcomes. |
| pair_PUB_p, pair_CON_p, pair_IND_p | Two-sided Wilcoxon signed-rank p value for the paired difference. |
| spearman_vs_baseline_ge4, spearman_vs_baseline_fat | Spearman rank correlation of the 13 category medians with the baseline restricted main sample of the same year. |
| spearman_vs_eu27_ge4, spearman_vs_eu27_fat | Spearman rank correlation of the 13 category medians with the same-extraction 2024 EU27 aggregate. |

---

## Table S24. Leave-one-country-out sensitivity analysis (104 rows)

**Note.** Table S24 reports how country-level summary estimates change when each country is excluded in turn. Blocks cover 2014 and 2024 composition medians for D_GE4 and FAT (composition_D_GE4, composition_FAT), 2014 and 2024 within-country-year paired differences (paired_FAT_minus_GE4), and the 2014 to 2024 paired change panels for D_GE4 and FAT (change_2014_2024_D_GE4, change_2014_2024_FAT). `baseline_pp` is the estimate before exclusion (percentage points), `loo_min_pp` and `loo_max_pp` are the minimum and maximum leave-one-out estimates, `max_abs_shift_pp` is the largest absolute shift from the baseline and `influential_unit` is the country producing that shift. `sign_preserved` is True when all leave-one-out estimates keep the baseline sign (categories with a zero baseline are flagged False where a leave-one-out estimate is non-zero). Leave-one-country-out is a post hoc influence check. Machine-readable UTF-8 CSV: Table_S24_leave_one_country_out_2014_2024.csv (104 rows, 10 columns). Source: Eurostat ESAW hsw_ph3_02, extracted 2026-12-24. Derivation script: upgrade_U3_robustness.py, results in upgrade_U3_robustness.json.

**Panel A. Rows, maximum absolute shift and sign preservation by block**

| Block | Period | Rows | Max absolute shift (pp) | Rows with sign preserved |
|---|---|---:|---:|---:|
| composition_D_GE4 | 2014 | 13 | 1.24 | 13 |
| composition_D_GE4 | 2024 | 13 | 0.61 | 13 |
| composition_FAT | 2014 | 13 | 1.43 | 10 |
| composition_FAT | 2024 | 13 | 0.69 | 13 |
| paired_FAT_minus_GE4 | 2014 | 13 | 1.11 | 12 |
| paired_FAT_minus_GE4 | 2024 | 13 | 1.20 | 11 |
| change_2014_2024_D_GE4 | 2014-2024 | 13 | 0.28 | 11 |
| change_2014_2024_FAT | 2014-2024 | 13 | 1.29 | 12 |

Across the 26 paired-difference rows in 2024 the largest absolute shift was 1.20 points (AGR, excluding AT). Among the three primary outcomes P1 to P3 the largest shifts were 0.81 points (CON, excluding BG) in 2024 and 1.11 points (IND, excluding BG) in 2014. The 2014 to 2024 paired changes S2 and S3 crossed zero after excluding single countries: S2 ranged from −0.53 to +0.02 points (excluding AT) and S3 from −0.54 to +0.85 points (excluding AT).

**Panel B. Column codebook**

| Column | Definition |
|---|---|
| block | Analysis block: composition_D_GE4, composition_FAT, paired_FAT_minus_GE4, change_2014_2024_D_GE4 or change_2014_2024_FAT. |
| year_or_period | Reference year (2014 or 2024) or change period (2014-2024). |
| category | Working-environment category code. |
| n_units | Number of countries entering the leave-one-out analysis for that block. |
| baseline_pp | Baseline estimate (percentage points or share percentage) before excluding any country. |
| loo_min_pp | Minimum leave-one-out estimate. |
| loo_max_pp | Maximum leave-one-out estimate. |
| max_abs_shift_pp | Maximum absolute shift from baseline across leave-one-out estimates. |
| influential_unit | Country whose exclusion produces the maximum absolute shift. |
| sign_preserved | True when all leave-one-out estimates keep the baseline sign. |

---

## Table S25. Benjamini–Hochberg, Holm and Bonferroni adjustments for the four 13-category test families (52 rows)

**Note.** Table S25 reports raw p values and multiplicity-adjusted values for the four 13-category test families: 2024 within-country-year paired differences (paired_2024, n = 15 complete pairs), 2014 paired differences (paired_2014, n = 17), 2014 to 2024 D_GE4 paired changes (change_D_GE4, n = 22) and 2014 to 2024 FAT paired changes (change_FAT, n = 13). `raw_p` is the two-sided Wilcoxon signed-rank p value, `bh_q` is the Benjamini–Hochberg value within the 13 categories (identical to `bh_q_stored` to 0.0002 in the frozen recheck), `holm_p` is the Holm step-down adjusted p value and `bonferroni_p` is the Bonferroni adjusted p value. `*_sig_05` flags the adjusted p or q below 0.05. Machine-readable UTF-8 CSV: Table_S25_bh_holm_adjustment_2014_2024.csv (52 rows, 14 columns). Source: Eurostat ESAW hsw_ph3_02, extracted 2026-12-24. Derivation script: upgrade_U3_robustness.py, results in upgrade_U3_robustness.json.

**Panel A. Significant categories by family and procedure**

| Family | n units | Tests | Raw p < 0.05 | BH q < 0.05 | Holm p < 0.05 | Bonferroni p < 0.05 |
|---|---:|---:|---:|---:|---:|---:|
| 2024 paired difference (n = 15) | 15 | 13 | 9 | 9 | 6 | 6 |
| 2014 paired difference (n = 17) | 17 | 13 | 10 | 8 | 7 | 7 |
| 2014–2024 change, D_GE4 (n = 22) | 22 | 13 | 3 | 0 | 0 | 0 |
| 2014–2024 change, FAT (n = 13) | 13 | 13 | 0 | 0 | 0 | 0 |

P1 (PUB), P2 (CON) and P3 (IND) remained significant under all four procedures in both paired families. No change category was significant after correction in either change family (D_GE4 changes: 3 raw, 0 after correction; FAT changes: 0 raw).

**Panel B. Column codebook**

| Column | Definition |
|---|---|
| family | Test family: paired_2024, paired_2014, change_D_GE4 or change_FAT. |
| label | Description of the test family. |
| category | Working-environment category code. |
| n_units | Number of countries (complete pairs or change-panel units) in the family. |
| n_tests | Number of categories in the family (13). |
| raw_p | Two-sided Wilcoxon signed-rank p value. |
| bh_q | Benjamini–Hochberg adjusted q value within the 13 categories. |
| bh_q_stored | Benjamini–Hochberg q value stored in the frozen analysis file (recheck value, maximum difference at most 0.0002). |
| holm_p | Holm step-down adjusted p value. |
| bonferroni_p | Bonferroni adjusted p value. |
| raw_sig_05, bh_sig_05, holm_sig_05, bonf_sig_05 | True when the corresponding p value or q value is below 0.05. |

---

## Machine-readable files for Tables S21 to S25

| Table | File | Rows | Columns | SHA-256 (prefix) |
|---|---|---:|---:|---|
| S21 | Table_S21_country_level_wilson_2014_2024.csv | 1404 | 13 | 7a0f13bb0e94e083 |
| S22 | Table_S22_country_paired_diff_newcombe_2014_2024.csv | 1118 | 23 | 661f7ed8ac1a12ea |
| S23 | Table_S23_threshold_grid_2014_2024.csv | 60 | 28 | 3ea6ba802cd4a863 |
| S24 | Table_S24_leave_one_country_out_2014_2024.csv | 104 | 10 | f7e5f893c3a0f7d2 |
| S25 | Table_S25_bh_holm_adjustment_2014_2024.csv | 52 | 14 | a091449f4214bebf |

Tables S20 (this document) and S21 to S25 are part of the supplementary material cited in the manuscript. Table S20 has no separate machine-readable CSV and is reproduced in full from the values in upgrade_U1_external_validation.json and the F_external block of upgrade_U3_robustness.json.

# Supplementary Table S20. External validation of the Eurostat ESAW working-environment recomputation against published Eurostat values and cross-table totals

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

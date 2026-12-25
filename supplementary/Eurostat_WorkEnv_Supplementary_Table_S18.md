# Supplementary Table S18. Restricted complete-report paired panel: 2014 to 2024 change in working-environment shares for all 13 categories (% points)

**Note.** The paired change is the 2024 share minus the 2014 share within a country on the 13-category sum denominator, in percentage points. The primary 2014 to 2024 change analysis uses the restricted complete-report paired panel: countries meeting the complete-report criteria in both 2014 and 2024 (clean_ge4 for D_GE4, n = 22; clean_fat for FAT, n = 13). The D_GE4 panel excludes DK, FR and NO from the 25 countries valid in both years, and the FAT panel excludes CY, DK, EE, FR, HR, IE, IT, LU, MT, NO, SI and SK. Median, Q1 and Q3 use the index-based quartile method. The 95% and 90% intervals are whole-country bootstrap intervals (2,000 resamples, seed 20261224). Wilcoxon p is the two-sided Wilcoxon signed-rank test with normal approximation and tie correction, BH q is the Benjamini-Hochberg value within the 13 categories, and Sign-test p is the exact two-sided sign test on the non-zero paired changes (zero differences excluded, n_nonzero as in the analysis file). Observed median, 95% CI and 90% CI are shown to two decimals. s is the observed standard deviation of the paired changes. MDC_W is the minimum detectable change of the Wilcoxon signed-rank test from 2,000 simulations (seed 20261226) under Normal(delta, s) with the panel n, two-sided alpha = 0.05 and 80% power, MDC_W Bonferroni repeats this at alpha = 0.05/13, MDC_t is the paired t formula and MDC_sign is the exact two-sided sign test under the same design model. The 90% CI is an observed uncertainty interval and the last column of Panel A is its larger absolute endpoint with no equivalence interpretation and no formal equivalence test. The 25-country fixed-panel sensitivity estimates and minimum detectable changes are reported in Supplementary Table S16. A machine-readable CSV version of this table is provided as Table_S18_change_restricted_panel_2024.csv in long format with columns panel, row_id, row_label, severity, column and value. Source: Eurostat ESAW hsw_ph3_02, extracted 2026-12-24. Derivation script: analyze_change_restricted_v027.py.

**Panel A. Primary secondary outcomes S2 and S3 and the largest median changes**

| Outcome | Severity | Category | n | Observed median (points) | 95% CI | 90% CI | s | MDC_t | MDC_W | MDC_W Bonferroni | MDC_sign | Sign-test p | Larger absolute 90% CI endpoint |
|---|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| S2 non-fatal industrial premises change | D_GE4 | industrial premises (IND) | 22 | −0.26 | −2.51 to 2.05 | −2.14 to 1.34 | 4.13 | 2.47 | 2.63 | 3.91 | 9.60 | 1.0000 | 2.14 |
| Largest D_GE4 median change | D_GE4 | health and medical facilities (HLTH) | 22 | 1.12 | 0.17 to 1.90 | 0.38 to 1.76 | 2.35 | — | — | — | — | 0.0266 | — |
| S3 fatal construction sites change | FAT | construction sites (CON) | 13 | 0.25 | −4.95 to 4.15 | −4.95 to 4.15 | 5.54 | 4.30 | 4.80 | 8.06 | 11.74 | 1.0000 | 4.95 |
| Largest FAT median change | FAT | agricultural areas (AGR) | 13 | 3.31 | −1.46 to 6.56 | −1.46 to 6.56 | 6.60 | — | — | — | — | 0.5811 | — |

**Panel B. All 13 categories, non-fatal accidents (D_GE4), n = 22**

| Working-environment category | Code | Observed median (points) | Q1 to Q3 | 95% CI | 90% CI | Up / Down / Unchanged | s | Wilcoxon p | Sign-test p | BH q |
|---|---|---:|---|---|---|---|---:|---:|---:|---:|
| industrial premises | IND | −0.26 | −2.87 to 2.75 | −2.51 to 2.05 | −2.14 to 1.34 | 11/11/0 | 4.13 | 0.7332 | 1.0000 | 0.8519 |
| construction sites | CON | −0.49 | −1.63 to 0.21 | −1.44 to 0.21 | −1.30 to 0.21 | 9/13/0 | 2.82 | 0.3896 | 0.5235 | 0.5628 |
| agricultural areas | AGR | −0.35 | −1.47 to 0.06 | −1.22 to 0.06 | −1.20 to 0.02 | 8/14/0 | 2.36 | 0.0459 | 0.2863 | 0.1989 |
| commercial services and office areas | SERV | 0.87 | −0.39 to 1.70 | 0.01 to 1.70 | 0.28 to 1.70 | 15/7/0 | 3.04 | 0.0883 | 0.1338 | 0.2870 |
| health and medical facilities | HLTH | 1.12 | 0.00 to 2.03 | 0.17 to 1.90 | 0.38 to 1.76 | 16/5/1 | 2.35 | 0.0457 | 0.0266 | 0.1989 |
| public areas | PUB | −0.55 | −1.44 to 0.89 | −1.31 to 0.50 | −1.19 to 0.12 | 8/14/0 | 3.10 | 0.3548 | 0.2863 | 0.5628 |
| residential areas | HOM_IN | 0.43 | 0.03 to 0.79 | 0.10 to 0.79 | 0.14 to 0.69 | 17/5/0 | 0.84 | 0.0309 | 0.0169 | 0.1989 |
| sports facilities | SPRT | 0.03 | −0.24 to 0.29 | −0.19 to 0.29 | −0.18 to 0.23 | 13/9/0 | 0.45 | 0.3548 | 0.5235 | 0.5628 |
| air or high altitude | AIR | −0.03 | −0.26 to 0.04 | −0.16 to 0.04 | −0.14 to 0.04 | 10/12/0 | 0.82 | 0.1579 | 0.8318 | 0.3421 |
| underground | UNDGRD | −0.02 | −0.31 to 0.01 | −0.24 to 0.01 | −0.17 to 0.01 | 9/13/0 | 0.84 | 0.1440 | 0.5235 | 0.3421 |
| water or water-related locations | WTR | −0.01 | −0.15 to 0.13 | −0.10 to 0.08 | −0.06 to 0.08 | 10/12/0 | 0.26 | 0.8076 | 0.8318 | 0.8519 |
| high-pressure environments | HPR | 0.00 | −0.01 to 0.00 | −0.00 to 0.00 | 0.00 to 0.00 | 8/7/7 | 0.13 | 0.7764 | 1.0000 | 0.8519 |
| other locations not elsewhere classified | OTH | −0.00 | −0.17 to 0.21 | −0.07 to 0.21 | −0.04 to 0.14 | 9/11/2 | 2.80 | 0.8519 | 0.8238 | 0.8519 |

**Panel C. All 13 categories, fatal accidents (FAT), n = 13**

| Working-environment category | Code | Observed median (points) | Q1 to Q3 | 95% CI | 90% CI | Up / Down / Unchanged | s | Wilcoxon p | Sign-test p | BH q |
|---|---|---:|---|---|---|---|---:|---:|---:|---:|
| industrial premises | IND | −2.29 | −4.58 to 1.99 | −4.58 to 1.99 | −4.58 to 1.99 | 6/7/0 | 9.20 | 0.5525 | 1.0000 | 0.7957 |
| construction sites | CON | 0.25 | −4.95 to 4.15 | −4.95 to 4.15 | −4.95 to 4.15 | 7/6/0 | 5.54 | 0.9165 | 1.0000 | 0.9165 |
| agricultural areas | AGR | 3.31 | −1.46 to 6.56 | −1.46 to 6.56 | −1.46 to 6.56 | 8/5/0 | 6.60 | 0.0869 | 0.5811 | 0.5649 |
| commercial services and office areas | SERV | −0.21 | −1.14 to 1.15 | −1.14 to 1.15 | −1.14 to 1.15 | 5/8/0 | 2.38 | 0.9165 | 0.5811 | 0.9165 |
| health and medical facilities | HLTH | 0.00 | −0.11 to 0.00 | −0.11 to 0.00 | −0.11 to 0.00 | 2/4/7 | 1.32 | 0.4631 | 0.6875 | 0.7957 |
| public areas | PUB | −1.25 | −3.74 to 2.14 | −3.74 to 2.14 | −3.74 to 2.14 | 5/8/0 | 6.02 | 0.5067 | 0.5811 | 0.7957 |
| residential areas | HOM_IN | 0.10 | −0.85 to 1.15 | −0.85 to 1.15 | −0.85 to 1.15 | 7/5/1 | 1.28 | 0.5303 | 0.7744 | 0.7957 |
| sports facilities | SPRT | 0.00 | 0.00 to 0.40 | 0.00 to 0.40 | 0.00 to 0.40 | 4/1/8 | 1.33 | 0.0796 | 0.3750 | 0.5649 |
| air or high altitude | AIR | −1.63 | −4.88 to 1.26 | −4.88 to 1.26 | −4.88 to 1.26 | 4/7/2 | 4.39 | 0.1549 | 0.5488 | 0.6712 |
| underground | UNDGRD | 0.00 | −1.71 to 0.05 | −1.71 to 0.05 | −1.71 to 0.05 | 4/4/5 | 2.06 | 0.3270 | 1.0000 | 0.7957 |
| water or water-related locations | WTR | 0.00 | −0.21 to 0.00 | −0.21 to 0.00 | −0.21 to 0.00 | 3/4/6 | 1.97 | 0.6121 | 1.0000 | 0.7957 |
| high-pressure environments | HPR | 0.00 | 0.00 to 0.00 | 0.00 to 0.00 | 0.00 to 0.00 | 1/2/10 | 0.32 | 0.2850 | 1.0000 | 0.7957 |
| other locations not elsewhere classified | OTH | 0.00 | −0.62 to 0.00 | −0.62 to 0.00 | −0.62 to 0.00 | 3/4/6 | 1.98 | 0.7353 | 1.0000 | 0.8690 |

**Panel D. 25-country fixed-panel sensitivity reference (all countries valid in both 2014 and 2024)**

| Outcome | Severity | n | Observed median (points) | 95% CI | Wilcoxon p | MDC_W (80% power) |
|---|---|---:|---:|---|---:|---:|
| S2 non-fatal industrial premises change | D_GE4 | 25 | −0.53 | −2.71 to 1.34 | 0.4751 | 2.42 |
| S3 fatal construction sites change | FAT | 25 | 1.50 | −2.05 to 10.23 | 0.0814 | 7.24 |

The 25-country fixed panel is retained as a sensitivity analysis. Its observed median changes and 95% CIs are shown above and its minimum detectable changes are 2.42 and 7.24 percentage points for S2 and S3, with the full table of 25-country fixed-panel changes reported in Supplementary Table S16. The fixed-panel estimates differ from the restricted complete-report panel estimates because the fixed panel includes country-years with a no-information share above 20% or, for fatal accidents, fewer than 20 classified fatal accidents. The 2024 fixed-panel median shares were 39.07% for industrial premises, 17.24% for commercial services and office areas, 13.21% for public areas, 9.81% for construction sites, 5.77% for health and medical facilities and 3.54% for agricultural areas in D_GE4, and 28.57% for public areas, 20.00% for construction sites, 21.88% for industrial premises, 9.17% for agricultural areas, 3.80% for commercial services and office areas and 0.00% for health and medical facilities in FAT. The 2014 and 2024 paired differences had the same sign in 10 of 13 categories (Spearman ρ = 0.962).


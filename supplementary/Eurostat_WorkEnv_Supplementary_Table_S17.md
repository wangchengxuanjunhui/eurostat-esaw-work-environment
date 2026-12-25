# Supplementary Table S17. 2024 EU27 aggregate and 2024 restricted main-sample country medians for all 13 working-environment categories (same extraction, 13-category sum denominator)

**Note.** All share values are percentages of the 13-category sum denominator (SUM13) unless a column is labelled as a TOTAL-denominator audit value. The EU27 aggregate is the EU27_2020 value from the same hsw_ph3_02 extraction (unit NR, sex TOTAL, age TOTAL, NACE Rev. 2 TOTAL) for 2024, and the country medians are the 2024 restricted main-sample medians (25 countries for non-fatal accidents with more than three days of absence, D_GE4, and 17 countries for fatal accidents, FAT). The EU27 aggregate includes all 27 member states without the completeness restrictions of the restricted main sample, whereas the restricted main sample includes non-EU countries (CH and IS for D_GE4, CH and NO for FAT) and excludes some EU27 member states (BE, DK, FR and SE for D_GE4, and BE, CY, DK, EE, FI, HR, IE, IT, LU, MT, SE and SI for FAT), and the two summaries weight countries differently. Difference = country median minus EU27 aggregate. Shifted CI = the country-level cluster bootstrap percentile 95% CI of the country median (2,000 country resamples, seed 20261224) shifted by minus the EU27 aggregate value; it describes the position of the country median relative to the fixed EU27 aggregate and is not a formal test. Differences and shifted intervals were computed from unrounded values and are displayed to two decimals, so a displayed difference can differ by 0.01 points from the difference of the two displayed values. The EU27 aggregate is a single count-weighted value without a reported sampling variance, so no formal country-level benchmark test was performed, no p value was computed and the contrasts are descriptive. Shifted intervals that include zero do not indicate equivalence or no difference; the shifted intervals are descriptive uncertainty summaries and are not a formal test. TOTAL-denominator audit columns differ from the SUM13 shares by construction and must not be mixed into the benchmark contrast. Panel E gives the 2024 no-information (NINFO) share for the EU27 aggregate, the restricted main-sample country median and the same restricted country set count-weighted aggregate. A machine-readable CSV version of this table is provided as Table_S17_eu27_benchmark_2024.csv in long format with columns panel, row_id, row_label, column and value. Source: Eurostat ESAW hsw_ph3_02, extracted 2026-12-24. Derivation script: analyze_benchmark_eu27_2024_v027.py.

**Panel A. 2024 EU27 aggregate counts and shares (%)**

| Working-environment category | Code | D_GE4 count | D_GE4 SUM13 share (%) | D_GE4 TOTAL share (%) | FAT count | FAT SUM13 share (%) | FAT TOTAL share (%) |
|---|---|---:|---:|---:|---:|---:|---:|
| industrial premises | IND | 864239 | 36.38 | 31.08 | 698 | 23.59 | 20.73 |
| construction sites | CON | 269451 | 11.34 | 9.69 | 556 | 18.79 | 16.51 |
| agricultural areas | AGR | 135292 | 5.69 | 4.86 | 319 | 10.78 | 9.47 |
| commercial services and office areas | SERV | 484771 | 20.40 | 17.43 | 242 | 8.18 | 7.19 |
| health and medical facilities | HLTH | 172646 | 7.27 | 6.21 | 31 | 1.05 | 0.92 |
| public areas | PUB | 275339 | 11.59 | 9.90 | 864 | 29.20 | 25.66 |
| residential areas | HOM_IN | 76845 | 3.23 | 2.76 | 83 | 2.81 | 2.47 |
| sports facilities | SPRT | 43235 | 1.82 | 1.55 | 12 | 0.41 | 0.36 |
| air or high altitude | AIR | 9321 | 0.39 | 0.34 | 61 | 2.06 | 1.81 |
| underground | UNDGRD | 4333 | 0.18 | 0.16 | 30 | 1.01 | 0.89 |
| water or water-related locations | WTR | 6684 | 0.28 | 0.24 | 42 | 1.42 | 1.25 |
| high-pressure environments | HPR | 516 | 0.02 | 0.02 | 3 | 0.10 | 0.09 |
| other locations not elsewhere classified | OTH | 33223 | 1.40 | 1.19 | 18 | 0.61 | 0.53 |
| 13-category sum | SUM13 | 2375895 | 100.00 | 85.43 | 2959 | 100.00 | 87.88 |
| Reported total | TOTAL | 2780969 | — | 100.00 | 3367 | — | 100.00 |
| No information | NINFO | 405075 | — | 14.57 | 407 | — | 12.09 |

2024 EU27 no-information share was 14.57% for D_GE4 and 12.09% for FAT and the coverage ratio (13-category sum divided by TOTAL) was 85.43% and 87.88%. The 2023 EU27 reference values were no-information share 12.06% and 11.83% and coverage ratio 87.94% and 88.11%. EU27_2020 counts were checked against the sum of the 27 member states: the largest absolute difference was 2 D_GE4 cases and 0 FAT cases, attributable to independent Eurostat rounding, and the residual (TOTAL minus 13-category sum minus NINFO) was -1 for D_GE4 and +1 for FAT.

**Panel B. Non-fatal accidents (D_GE4): 2024 restricted main-sample country median versus 2024 EU27 aggregate**

| Working-environment category | Code | 2024 country median (%) | median bootstrap 95% CI (%) | 2024 EU27 aggregate (%) | Difference (points) | Shifted CI (points) | Includes zero |
|---|---|---:|---|---:|---:|---|---|
| industrial premises | IND | 39.07 | 31.42 to 42.56 | 36.38 | 2.69 | −4.96 to 6.18 | yes |
| construction sites | CON | 9.81 | 6.77 to 13.16 | 11.34 | −1.53 | −4.57 to 1.82 | yes |
| agricultural areas | AGR | 3.25 | 2.36 to 4.50 | 5.69 | −2.44 | −3.34 to −1.19 | no |
| commercial services and office areas | SERV | 19.35 | 16.17 to 19.59 | 20.40 | −1.05 | −4.23 to −0.82 | no |
| health and medical facilities | HLTH | 5.77 | 4.84 to 7.06 | 7.27 | −1.49 | −2.43 to −0.21 | no |
| public areas | PUB | 13.21 | 11.05 to 17.58 | 11.59 | 1.63 | −0.54 to 5.99 | yes |
| residential areas | HOM_IN | 2.61 | 1.68 to 3.05 | 3.23 | −0.62 | −1.56 to −0.19 | no |
| sports facilities | SPRT | 0.77 | 0.63 to 1.78 | 1.82 | −1.05 | −1.19 to −0.04 | no |
| air or high altitude | AIR | 0.24 | 0.15 to 0.34 | 0.39 | −0.15 | −0.24 to −0.05 | no |
| underground | UNDGRD | 0.10 | 0.07 to 0.21 | 0.18 | −0.08 | −0.11 to 0.02 | yes |
| water or water-related locations | WTR | 0.47 | 0.12 to 0.66 | 0.28 | 0.18 | −0.16 to 0.38 | yes |
| high-pressure environments | HPR | 0.00 | 0.00 to 0.00 | 0.02 | −0.02 | −0.02 to −0.02 | no |
| other locations not elsewhere classified | OTH | 0.32 | 0.02 to 0.78 | 1.40 | −1.08 | −1.38 to −0.62 | no |

Shifted intervals included zero for 5 of 13 categories (IND, CON, PUB, UNDGRD, WTR) and excluded zero for 8. Spearman rank correlation between the 2024 country medians and the 2024 EU27 aggregate was 0.9835. The five leading categories were IND, SERV, PUB, CON, HLTH in the country medians and IND, SERV, PUB, CON, HLTH in the EU27 aggregate; the top-five set and order were identical. The same include-zero and exclude-zero category sets were obtained when the 2023 EU27 aggregate was used as the reference.

**Panel C. Fatal accidents (FAT): 2024 restricted main-sample country median versus 2024 EU27 aggregate**

| Working-environment category | Code | 2024 country median (%) | median bootstrap 95% CI (%) | 2024 EU27 aggregate (%) | Difference (points) | Shifted CI (points) | Includes zero |
|---|---|---:|---|---:|---:|---|---|
| industrial premises | IND | 22.50 | 14.81 to 26.27 | 23.59 | −1.09 | −8.77 to 2.68 | yes |
| construction sites | CON | 17.72 | 14.06 to 23.20 | 18.79 | −1.07 | −4.73 to 4.41 | yes |
| agricultural areas | AGR | 9.27 | 7.50 to 14.81 | 10.78 | −1.51 | −3.28 to 4.03 | yes |
| commercial services and office areas | SERV | 4.55 | 1.94 to 5.56 | 8.18 | −3.63 | −6.24 to −2.62 | no |
| health and medical facilities | HLTH | 0.00 | 0.00 to 0.25 | 1.05 | −1.05 | −1.05 to −0.80 | no |
| public areas | PUB | 29.63 | 24.40 to 32.50 | 29.20 | 0.43 | −4.80 to 3.30 | yes |
| residential areas | HOM_IN | 1.85 | 0.00 to 2.50 | 2.81 | −0.95 | −2.81 to −0.31 | no |
| sports facilities | SPRT | 0.00 | 0.00 to 0.40 | 0.41 | −0.41 | −0.41 to −0.01 | no |
| air or high altitude | AIR | 2.40 | 0.00 to 4.55 | 2.06 | 0.34 | −2.06 to 2.48 | yes |
| underground | UNDGRD | 0.00 | 0.00 to 0.83 | 1.01 | −1.01 | −1.01 to −0.18 | no |
| water or water-related locations | WTR | 1.20 | 0.00 to 2.00 | 1.42 | −0.22 | −1.42 to 0.59 | yes |
| high-pressure environments | HPR | 0.00 | 0.00 to 0.00 | 0.10 | −0.10 | −0.10 to −0.10 | no |
| other locations not elsewhere classified | OTH | 0.00 | 0.00 to 0.27 | 0.61 | −0.61 | −0.61 to −0.34 | no |

Shifted intervals included zero for 6 of 13 categories (IND, CON, AGR, PUB, AIR, WTR) and excluded zero for 7. Spearman rank correlation between the 2024 country medians and the 2024 EU27 aggregate was 0.9665. The five leading categories were PUB, IND, CON, AGR, SERV in the country medians and PUB, IND, CON, AGR, SERV in the EU27 aggregate; the top-five set and order were identical. The same include-zero and exclude-zero category sets were obtained when the 2023 EU27 aggregate was used as the reference.

**Panel D. Same restricted country set count-weighted aggregate versus 2024 EU27 aggregate (%)**

| Working-environment category | Code | D_GE4 restricted-country weighted (%) | D_GE4 EU27 (%) | D_GE4 difference (points) | FAT restricted-country weighted (%) | FAT EU27 (%) | FAT difference (points) |
|---|---|---:|---:|---:|---:|---:|---:|
| industrial premises | IND | 38.05 | 36.38 | 1.68 | 23.71 | 23.59 | 0.12 |
| construction sites | CON | 12.10 | 11.34 | 0.75 | 18.64 | 18.79 | −0.15 |
| agricultural areas | AGR | 5.95 | 5.69 | 0.25 | 11.57 | 10.78 | 0.79 |
| commercial services and office areas | SERV | 17.26 | 20.40 | −3.14 | 8.72 | 8.18 | 0.55 |
| health and medical facilities | HLTH | 6.79 | 7.27 | −0.47 | 1.08 | 1.05 | 0.03 |
| public areas | PUB | 12.63 | 11.59 | 1.04 | 27.36 | 29.20 | −1.84 |
| residential areas | HOM_IN | 2.87 | 3.23 | −0.36 | 3.00 | 2.81 | 0.19 |
| sports facilities | SPRT | 1.70 | 1.82 | −0.12 | 0.42 | 0.41 | 0.02 |
| air or high altitude | AIR | 0.43 | 0.39 | 0.04 | 2.19 | 2.06 | 0.13 |
| underground | UNDGRD | 0.21 | 0.18 | 0.03 | 1.00 | 1.01 | −0.01 |
| water or water-related locations | WTR | 0.31 | 0.28 | 0.03 | 1.61 | 1.42 | 0.19 |
| high-pressure environments | HPR | 0.02 | 0.02 | 0.00 | 0.08 | 0.10 | −0.02 |
| other locations not elsewhere classified | OTH | 1.68 | 1.40 | 0.28 | 0.61 | 0.61 | 0.01 |

D_GE4 same restricted country set: 13-category sum 2024226, reported total 2111452, no information 87232 (4.13%), coverage ratio 95.87%. EU27 2024: 13-category sum 2375895, reported total 2780969, no information 405075 (14.57%), coverage ratio 85.43%. The maximum absolute gap between EU27 SUM13 and TOTAL shares was 5.30 percentage points.
FAT same restricted country set: 13-category sum 2602, reported total 2699, no information 96 (3.56%), coverage ratio 96.41%. EU27 2024: 13-category sum 2959, reported total 3367, no information 407 (12.09%), coverage ratio 87.88%. The maximum absolute gap between EU27 SUM13 and TOTAL shares was 3.54 percentage points.

The comparison is descriptive only. The EU27 aggregate has no reported sampling variance, so no formal test, p value, significance statement or equivalence statement follows from it. The restricted main-sample median and the count-weighted aggregate answer different questions (equal-weight country median versus accident-count-weighted aggregate), and their difference is not a measure of a typical country's deviation from the EU. Shares describe the composition of recorded accidents on the 13-category sum denominator and are not incidence, risk or a causal quantity.

**Panel E. 2024 no-information (NINFO) share: EU27 aggregate, restricted main-sample country median and same-countries count-weighted aggregate (%)**

| Summary quantity | D_GE4 | FAT |
|---|---:|---:|
| 2024 EU27 aggregate NINFO share (%) | 14.57 | 12.09 |
| 2024 restricted main-sample country median NINFO share (%) | 0.32 | 0.00 |
| 2024 same restricted country set count-weighted NINFO share (%) | 4.13 | 3.56 |

Row 1 is the EU27_2020 NINFO count divided by the official reported total (405,075 of 2,780,969 for D_GE4 and 407 of 3,367 for FAT). Row 2 is the median over the 25 D_GE4 countries and 17 FAT countries of the restricted main sample of each country's NINFO count divided by its reported total. Row 3 is the summed NINFO count divided by the summed reported total over the same restricted country sets (87,232 of 2,111,452 for D_GE4 and 96 of 2,699 for FAT). The median and the count-weighted value are different summary quantities and are reported for comparability only; no formal test was performed.

# Table S1 codebook: column definitions for Table_S1_country_year_full.csv

Round-010 candidate 1 (Eurostat ESAW working environment, hsw_ph3_02). Supplementary codebook for Table S1, generated 2026-12-24 from the CSV header by `_src/round010_wrkenv/make_codebook_v012.py`.

## File and structure

- File: `Table_S1_country_year_full.csv`, 341 data rows (31 countries x 11 years, 2014-2024) and 162 columns, UTF-8 with BOM, sorted by country code then year. First row AT 2014, last row UK 2024.
- SHA-256 of the CSV: `4c49bbca961f53a71c84d1491a639330152615de9fe4966d5b56b9b01ce3b42f` (first 16 characters `4c49bbca961f53a7`).
- Column blocks: Identity 4 columns, D_GE4 block 78 columns, FAT block 80 columns (4 + 78 + 80 = 162).
- The Word version `Eurostat_WorkEnv_Table_S1.docx` abbreviates headers and prints the same definitions in its opening Columns note. This codebook defines every column of the full CSV one by one.
- Shares and interval limits are stored as fractions from 0 to 1. Multiply by 100 for percentages.
- Invalid country-years (valid = 0) have blank 13-category shares, Wilson limits and TOTAL-denominator shares. Counts, flags and completeness fields are kept as reported.

## Working-environment category suffixes

| CSV suffix | Short label | Category |
|---|---|---|
| `ind` | IND | industrial premises |
| `con` | CON | construction sites |
| `agr` | AGR | agricultural, forestry and fishery areas |
| `serv` | SERV | commercial services and office areas |
| `hlth` | HLTH | health and medical facilities |
| `pub` | PUB | public areas |
| `homin` | HOM_IN | residential areas |
| `sprt` | SPRT | sports facilities |
| `air` | AIR | air or high altitude |
| `undgrd` | UNDG | underground locations |
| `wtr` | WTR | water or water-related locations |
| `hpr` | HPR | high-pressure environments |
| `oth` | OTH | other locations not elsewhere classified |

## Identity columns (4)

| Column | Definition |
|---|---|
| `geo` | Two-letter country code (Eurostat geo), 31 countries, alphabetical then year ascending |
| `year` | Reference year, 2014 to 2024 inclusive |
| `flag_b_pair` | Break-in-series flag on any severity cell of the country-year (1 = present), equals flag_b_ge4 OR flag_b_fat |
| `complete_pair` | 1 if the country-year met the complete-report criteria in both severity categories (clean_ge4 = 1 and clean_fat = 1), else 0 |

## D_GE4 block (78 columns)

| Column | Definition |
|---|---|
| `valid_ge4` | 1 if the country-year is valid for this severity (reported total > 0 and 13-category sum > 0), else 0 (non-fatal accidents with more than three calendar days of absence (D_GE4)) |
| `main_ge4` | 1 if the country-year is in the main sample for this severity, which equals all valid country-years (non-fatal accidents with more than three calendar days of absence (D_GE4)) |
| `clean_ge4` | 1 if in the complete-report subset: main = 1 and no-information share <= 0.20 (non-fatal accidents with more than three calendar days of absence (D_GE4)) |
| `flag_b_ge4` | Break-in-series flag on this severity cell (1 = present) (non-fatal accidents with more than three calendar days of absence (D_GE4)) |
| `flag_u_ge4` | Low-reliability flag on this severity cell (1 = present) (non-fatal accidents with more than three calendar days of absence (D_GE4)) |
| `flag_e_ge4` | Estimated-value flag on this severity cell (1 = present) (non-fatal accidents with more than three calendar days of absence (D_GE4)) |
| `total_ge4` | Officially reported count for this severity (Eurostat TOTAL) (non-fatal accidents with more than three calendar days of absence (D_GE4)) |
| `sum13_ge4` | Sum of the 13 classified working-environment category counts (primary denominator) (non-fatal accidents with more than three calendar days of absence (D_GE4)) |
| `ninfo_ge4` | Count of accidents with unknown working environment (Eurostat NINFO) (non-fatal accidents with more than three calendar days of absence (D_GE4)) |
| `cov_ge4` | Coverage ratio, sum13 divided by total (blank when total = 0) (non-fatal accidents with more than three calendar days of absence (D_GE4)) |
| `ninfo_share_ge4` | No-information share, ninfo divided by total (blank when total = 0) (non-fatal accidents with more than three calendar days of absence (D_GE4)) |
| `resid_ge4` | Residual count, total minus sum13 minus ninfo (non-fatal accidents with more than three calendar days of absence (D_GE4)) |
| `resid_share_ge4` | Residual share, resid divided by total (blank when total = 0) (non-fatal accidents with more than three calendar days of absence (D_GE4)) |
| `n_ind_ge4` | Count in category IND (industrial premises), non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `n_con_ge4` | Count in category CON (construction sites), non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `n_agr_ge4` | Count in category AGR (agricultural, forestry and fishery areas), non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `n_serv_ge4` | Count in category SERV (commercial services and office areas), non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `n_hlth_ge4` | Count in category HLTH (health and medical facilities), non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `n_pub_ge4` | Count in category PUB (public areas), non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `n_homin_ge4` | Count in category HOM_IN (residential areas), non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `n_sprt_ge4` | Count in category SPRT (sports facilities), non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `n_air_ge4` | Count in category AIR (air or high altitude), non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `n_undgrd_ge4` | Count in category UNDG (underground locations), non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `n_wtr_ge4` | Count in category WTR (water or water-related locations), non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `n_hpr_ge4` | Count in category HPR (high-pressure environments), non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `n_oth_ge4` | Count in category OTH (other locations not elsewhere classified), non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `s13_ind_ge4` | Primary share, n_ind divided by sum13 (SUM13 denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `s13_con_ge4` | Primary share, n_con divided by sum13 (SUM13 denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `s13_agr_ge4` | Primary share, n_agr divided by sum13 (SUM13 denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `s13_serv_ge4` | Primary share, n_serv divided by sum13 (SUM13 denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `s13_hlth_ge4` | Primary share, n_hlth divided by sum13 (SUM13 denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `s13_pub_ge4` | Primary share, n_pub divided by sum13 (SUM13 denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `s13_homin_ge4` | Primary share, n_homin divided by sum13 (SUM13 denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `s13_sprt_ge4` | Primary share, n_sprt divided by sum13 (SUM13 denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `s13_air_ge4` | Primary share, n_air divided by sum13 (SUM13 denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `s13_undgrd_ge4` | Primary share, n_undgrd divided by sum13 (SUM13 denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `s13_wtr_ge4` | Primary share, n_wtr divided by sum13 (SUM13 denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `s13_hpr_ge4` | Primary share, n_hpr divided by sum13 (SUM13 denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `s13_oth_ge4` | Primary share, n_oth divided by sum13 (SUM13 denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `wlo_ind_ge4` | Wilson 95% lower limit for s13_ind, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `wlo_con_ge4` | Wilson 95% lower limit for s13_con, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `wlo_agr_ge4` | Wilson 95% lower limit for s13_agr, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `wlo_serv_ge4` | Wilson 95% lower limit for s13_serv, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `wlo_hlth_ge4` | Wilson 95% lower limit for s13_hlth, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `wlo_pub_ge4` | Wilson 95% lower limit for s13_pub, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `wlo_homin_ge4` | Wilson 95% lower limit for s13_homin, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `wlo_sprt_ge4` | Wilson 95% lower limit for s13_sprt, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `wlo_air_ge4` | Wilson 95% lower limit for s13_air, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `wlo_undgrd_ge4` | Wilson 95% lower limit for s13_undgrd, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `wlo_wtr_ge4` | Wilson 95% lower limit for s13_wtr, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `wlo_hpr_ge4` | Wilson 95% lower limit for s13_hpr, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `wlo_oth_ge4` | Wilson 95% lower limit for s13_oth, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `whi_ind_ge4` | Wilson 95% upper limit for s13_ind, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `whi_con_ge4` | Wilson 95% upper limit for s13_con, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `whi_agr_ge4` | Wilson 95% upper limit for s13_agr, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `whi_serv_ge4` | Wilson 95% upper limit for s13_serv, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `whi_hlth_ge4` | Wilson 95% upper limit for s13_hlth, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `whi_pub_ge4` | Wilson 95% upper limit for s13_pub, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `whi_homin_ge4` | Wilson 95% upper limit for s13_homin, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `whi_sprt_ge4` | Wilson 95% upper limit for s13_sprt, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `whi_air_ge4` | Wilson 95% upper limit for s13_air, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `whi_undgrd_ge4` | Wilson 95% upper limit for s13_undgrd, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `whi_wtr_ge4` | Wilson 95% upper limit for s13_wtr, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `whi_hpr_ge4` | Wilson 95% upper limit for s13_hpr, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `whi_oth_ge4` | Wilson 95% upper limit for s13_oth, fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `stot_ind_ge4` | Sensitivity share, n_ind divided by total (official TOTAL denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `stot_con_ge4` | Sensitivity share, n_con divided by total (official TOTAL denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `stot_agr_ge4` | Sensitivity share, n_agr divided by total (official TOTAL denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `stot_serv_ge4` | Sensitivity share, n_serv divided by total (official TOTAL denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `stot_hlth_ge4` | Sensitivity share, n_hlth divided by total (official TOTAL denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `stot_pub_ge4` | Sensitivity share, n_pub divided by total (official TOTAL denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `stot_homin_ge4` | Sensitivity share, n_homin divided by total (official TOTAL denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `stot_sprt_ge4` | Sensitivity share, n_sprt divided by total (official TOTAL denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `stot_air_ge4` | Sensitivity share, n_air divided by total (official TOTAL denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `stot_undgrd_ge4` | Sensitivity share, n_undgrd divided by total (official TOTAL denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `stot_wtr_ge4` | Sensitivity share, n_wtr divided by total (official TOTAL denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `stot_hpr_ge4` | Sensitivity share, n_hpr divided by total (official TOTAL denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |
| `stot_oth_ge4` | Sensitivity share, n_oth divided by total (official TOTAL denominator), fraction 0 to 1, non-fatal accidents with more than three calendar days of absence (D_GE4) |

## FAT block (80 columns)

| Column | Definition |
|---|---|
| `valid_fat` | 1 if the country-year is valid for this severity (reported total > 0 and 13-category sum > 0), else 0 (fatal accidents (FAT)) |
| `main_fat` | 1 if the country-year is in the main sample for this severity, which equals all valid country-years (fatal accidents (FAT)) |
| `clean_fat` | 1 if in the complete-report subset: main = 1 and no-information share <= 0.20 and reported fatal total >= 20 (fatal accidents (FAT)) |
| `fat_ge20` | 1 if main_fat = 1 and reported fatal total >= 20, else 0 (fatal accidents (FAT)) |
| `fat_ge10` | 1 if main_fat = 1 and reported fatal total >= 10, else 0 (fatal accidents (FAT)) |
| `flag_b_fat` | Break-in-series flag on this severity cell (1 = present) (fatal accidents (FAT)) |
| `flag_u_fat` | Low-reliability flag on this severity cell (1 = present) (fatal accidents (FAT)) |
| `flag_e_fat` | Estimated-value flag on this severity cell (1 = present) (fatal accidents (FAT)) |
| `total_fat` | Officially reported count for this severity (Eurostat TOTAL) (fatal accidents (FAT)) |
| `sum13_fat` | Sum of the 13 classified working-environment category counts (primary denominator) (fatal accidents (FAT)) |
| `ninfo_fat` | Count of accidents with unknown working environment (Eurostat NINFO) (fatal accidents (FAT)) |
| `cov_fat` | Coverage ratio, sum13 divided by total (blank when total = 0) (fatal accidents (FAT)) |
| `ninfo_share_fat` | No-information share, ninfo divided by total (blank when total = 0) (fatal accidents (FAT)) |
| `resid_fat` | Residual count, total minus sum13 minus ninfo (fatal accidents (FAT)) |
| `resid_share_fat` | Residual share, resid divided by total (blank when total = 0) (fatal accidents (FAT)) |
| `n_ind_fat` | Count in category IND (industrial premises), fatal accidents (FAT) |
| `n_con_fat` | Count in category CON (construction sites), fatal accidents (FAT) |
| `n_agr_fat` | Count in category AGR (agricultural, forestry and fishery areas), fatal accidents (FAT) |
| `n_serv_fat` | Count in category SERV (commercial services and office areas), fatal accidents (FAT) |
| `n_hlth_fat` | Count in category HLTH (health and medical facilities), fatal accidents (FAT) |
| `n_pub_fat` | Count in category PUB (public areas), fatal accidents (FAT) |
| `n_homin_fat` | Count in category HOM_IN (residential areas), fatal accidents (FAT) |
| `n_sprt_fat` | Count in category SPRT (sports facilities), fatal accidents (FAT) |
| `n_air_fat` | Count in category AIR (air or high altitude), fatal accidents (FAT) |
| `n_undgrd_fat` | Count in category UNDG (underground locations), fatal accidents (FAT) |
| `n_wtr_fat` | Count in category WTR (water or water-related locations), fatal accidents (FAT) |
| `n_hpr_fat` | Count in category HPR (high-pressure environments), fatal accidents (FAT) |
| `n_oth_fat` | Count in category OTH (other locations not elsewhere classified), fatal accidents (FAT) |
| `s13_ind_fat` | Primary share, n_ind divided by sum13 (SUM13 denominator), fraction 0 to 1, fatal accidents (FAT) |
| `s13_con_fat` | Primary share, n_con divided by sum13 (SUM13 denominator), fraction 0 to 1, fatal accidents (FAT) |
| `s13_agr_fat` | Primary share, n_agr divided by sum13 (SUM13 denominator), fraction 0 to 1, fatal accidents (FAT) |
| `s13_serv_fat` | Primary share, n_serv divided by sum13 (SUM13 denominator), fraction 0 to 1, fatal accidents (FAT) |
| `s13_hlth_fat` | Primary share, n_hlth divided by sum13 (SUM13 denominator), fraction 0 to 1, fatal accidents (FAT) |
| `s13_pub_fat` | Primary share, n_pub divided by sum13 (SUM13 denominator), fraction 0 to 1, fatal accidents (FAT) |
| `s13_homin_fat` | Primary share, n_homin divided by sum13 (SUM13 denominator), fraction 0 to 1, fatal accidents (FAT) |
| `s13_sprt_fat` | Primary share, n_sprt divided by sum13 (SUM13 denominator), fraction 0 to 1, fatal accidents (FAT) |
| `s13_air_fat` | Primary share, n_air divided by sum13 (SUM13 denominator), fraction 0 to 1, fatal accidents (FAT) |
| `s13_undgrd_fat` | Primary share, n_undgrd divided by sum13 (SUM13 denominator), fraction 0 to 1, fatal accidents (FAT) |
| `s13_wtr_fat` | Primary share, n_wtr divided by sum13 (SUM13 denominator), fraction 0 to 1, fatal accidents (FAT) |
| `s13_hpr_fat` | Primary share, n_hpr divided by sum13 (SUM13 denominator), fraction 0 to 1, fatal accidents (FAT) |
| `s13_oth_fat` | Primary share, n_oth divided by sum13 (SUM13 denominator), fraction 0 to 1, fatal accidents (FAT) |
| `wlo_ind_fat` | Wilson 95% lower limit for s13_ind, fraction 0 to 1, fatal accidents (FAT) |
| `wlo_con_fat` | Wilson 95% lower limit for s13_con, fraction 0 to 1, fatal accidents (FAT) |
| `wlo_agr_fat` | Wilson 95% lower limit for s13_agr, fraction 0 to 1, fatal accidents (FAT) |
| `wlo_serv_fat` | Wilson 95% lower limit for s13_serv, fraction 0 to 1, fatal accidents (FAT) |
| `wlo_hlth_fat` | Wilson 95% lower limit for s13_hlth, fraction 0 to 1, fatal accidents (FAT) |
| `wlo_pub_fat` | Wilson 95% lower limit for s13_pub, fraction 0 to 1, fatal accidents (FAT) |
| `wlo_homin_fat` | Wilson 95% lower limit for s13_homin, fraction 0 to 1, fatal accidents (FAT) |
| `wlo_sprt_fat` | Wilson 95% lower limit for s13_sprt, fraction 0 to 1, fatal accidents (FAT) |
| `wlo_air_fat` | Wilson 95% lower limit for s13_air, fraction 0 to 1, fatal accidents (FAT) |
| `wlo_undgrd_fat` | Wilson 95% lower limit for s13_undgrd, fraction 0 to 1, fatal accidents (FAT) |
| `wlo_wtr_fat` | Wilson 95% lower limit for s13_wtr, fraction 0 to 1, fatal accidents (FAT) |
| `wlo_hpr_fat` | Wilson 95% lower limit for s13_hpr, fraction 0 to 1, fatal accidents (FAT) |
| `wlo_oth_fat` | Wilson 95% lower limit for s13_oth, fraction 0 to 1, fatal accidents (FAT) |
| `whi_ind_fat` | Wilson 95% upper limit for s13_ind, fraction 0 to 1, fatal accidents (FAT) |
| `whi_con_fat` | Wilson 95% upper limit for s13_con, fraction 0 to 1, fatal accidents (FAT) |
| `whi_agr_fat` | Wilson 95% upper limit for s13_agr, fraction 0 to 1, fatal accidents (FAT) |
| `whi_serv_fat` | Wilson 95% upper limit for s13_serv, fraction 0 to 1, fatal accidents (FAT) |
| `whi_hlth_fat` | Wilson 95% upper limit for s13_hlth, fraction 0 to 1, fatal accidents (FAT) |
| `whi_pub_fat` | Wilson 95% upper limit for s13_pub, fraction 0 to 1, fatal accidents (FAT) |
| `whi_homin_fat` | Wilson 95% upper limit for s13_homin, fraction 0 to 1, fatal accidents (FAT) |
| `whi_sprt_fat` | Wilson 95% upper limit for s13_sprt, fraction 0 to 1, fatal accidents (FAT) |
| `whi_air_fat` | Wilson 95% upper limit for s13_air, fraction 0 to 1, fatal accidents (FAT) |
| `whi_undgrd_fat` | Wilson 95% upper limit for s13_undgrd, fraction 0 to 1, fatal accidents (FAT) |
| `whi_wtr_fat` | Wilson 95% upper limit for s13_wtr, fraction 0 to 1, fatal accidents (FAT) |
| `whi_hpr_fat` | Wilson 95% upper limit for s13_hpr, fraction 0 to 1, fatal accidents (FAT) |
| `whi_oth_fat` | Wilson 95% upper limit for s13_oth, fraction 0 to 1, fatal accidents (FAT) |
| `stot_ind_fat` | Sensitivity share, n_ind divided by total (official TOTAL denominator), fraction 0 to 1, fatal accidents (FAT) |
| `stot_con_fat` | Sensitivity share, n_con divided by total (official TOTAL denominator), fraction 0 to 1, fatal accidents (FAT) |
| `stot_agr_fat` | Sensitivity share, n_agr divided by total (official TOTAL denominator), fraction 0 to 1, fatal accidents (FAT) |
| `stot_serv_fat` | Sensitivity share, n_serv divided by total (official TOTAL denominator), fraction 0 to 1, fatal accidents (FAT) |
| `stot_hlth_fat` | Sensitivity share, n_hlth divided by total (official TOTAL denominator), fraction 0 to 1, fatal accidents (FAT) |
| `stot_pub_fat` | Sensitivity share, n_pub divided by total (official TOTAL denominator), fraction 0 to 1, fatal accidents (FAT) |
| `stot_homin_fat` | Sensitivity share, n_homin divided by total (official TOTAL denominator), fraction 0 to 1, fatal accidents (FAT) |
| `stot_sprt_fat` | Sensitivity share, n_sprt divided by total (official TOTAL denominator), fraction 0 to 1, fatal accidents (FAT) |
| `stot_air_fat` | Sensitivity share, n_air divided by total (official TOTAL denominator), fraction 0 to 1, fatal accidents (FAT) |
| `stot_undgrd_fat` | Sensitivity share, n_undgrd divided by total (official TOTAL denominator), fraction 0 to 1, fatal accidents (FAT) |
| `stot_wtr_fat` | Sensitivity share, n_wtr divided by total (official TOTAL denominator), fraction 0 to 1, fatal accidents (FAT) |
| `stot_hpr_fat` | Sensitivity share, n_hpr divided by total (official TOTAL denominator), fraction 0 to 1, fatal accidents (FAT) |
| `stot_oth_fat` | Sensitivity share, n_oth divided by total (official TOTAL denominator), fraction 0 to 1, fatal accidents (FAT) |

## Notes

- Flags follow Eurostat conventions: b = break in series, u = low reliability, e = estimated value, stored as 1 when present and 0 otherwise.
- Wilson 95% intervals use the score interval with z = 1.959963984540054, numerator n_c and denominator sum13. The formula is centre = (p + z^2 / (2n)) / (1 + z^2 / n) and half-width = z * sqrt(p(1-p)/n + z^2 / (4n^2)) / (1 + z^2 / n), with the lower limit truncated at 0 and the upper limit at 1.
- `clean_ge4` requires main_ge4 = 1 and no-information share <= 0.20. `clean_fat` requires main_fat = 1, no-information share <= 0.20 and reported fatal total >= 20. `complete_pair` requires both.
- Sample counts implied by the indicator columns: valid/main D_GE4 298 country-years, valid/main FAT 298, 2024 main 28 and 28, 2024 clean 25 and 17, 2024 complete pairs 15, 2014 main 26 and 26, 2014 clean 23 and 17, 2014 complete pairs 17.


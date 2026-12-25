# Supplementary Table S19. Country-year sample membership flags, Eurostat ESAW hsw_ph3_02, 31 countries, 2014–2024

**Note.** The machine-readable version of this table is Table_S19_sample_membership_country_year.csv, with one row per country-year (341 rows) and columns geo, country, year, full_valid_dge4, full_valid_fat, restricted_main_dge4, restricted_main_fat, complete_pair, fixed_panel_25, restricted_change_panel_dge4 and restricted_change_panel_fat. All flags are 1 (included) or 0 (not included). The flags valid_ge4, valid_fat, clean_ge4, clean_fat and complete_pair were copied from the country-year table Table_S1_country_year_full.csv (same source, Eurostat ESAW hsw_ph3_02, extracted 2026-12-24). The full valid sample comprises valid country-years with a reported total greater than zero and a 13-category sum greater than zero (Table S1 flags valid_ge4 and valid_fat). The restricted main sample comprises valid country-years with a no-information share of at most 20% and, for fatal accidents, a fatal 13-category sum of at least 20 (Table S1 flags clean_ge4 and clean_fat). Complete pairs are country-years in which both severity categories met the restricted main-sample criteria (clean_ge4 = 1 and clean_fat = 1). fixed_panel_25 marks the 25 countries valid for both severity categories in both 2014 and 2024. restricted_change_panel_dge4 marks the 22 countries meeting clean_ge4 in both 2014 and 2024 and restricted_change_panel_fat marks the 13 countries meeting clean_fat in both 2014 and 2024; these country panels define the primary 2014 to 2024 change analysis in Section 2.2. Derivation script: make_supp_s19_v032.py. Source table sha256 prefix: 4c49bbca961f53a7.

**Panel A. Sample sizes by year (counts of country-years with flag = 1)**

| Year | Full valid D_GE4 | Restricted main D_GE4 | Full valid FAT | Restricted main FAT | Complete pairs |
|---|---:|---:|---:|---:|---:|
| 2014 | 26 | 23 | 26 | 17 | 17 |
| 2015 | 26 | 23 | 26 | 18 | 18 |
| 2016 | 26 | 24 | 26 | 20 | 20 |
| 2017 | 26 | 23 | 26 | 16 | 16 |
| 2018 | 27 | 23 | 27 | 17 | 16 |
| 2019 | 27 | 25 | 27 | 17 | 17 |
| 2020 | 28 | 25 | 28 | 17 | 16 |
| 2021 | 28 | 25 | 28 | 17 | 16 |
| 2022 | 28 | 24 | 28 | 17 | 16 |
| 2023 | 28 | 26 | 28 | 18 | 18 |
| 2024 | 28 | 25 | 28 | 17 | 15 |

**Panel B. Totals across all 341 country-years and country panels**

| Flag | Country-years with flag = 1 |
|---|---:|
| full_valid_dge4 (full valid sample, D_GE4) | 298 |
| full_valid_fat (full valid sample, FAT) | 298 |
| restricted_main_dge4 (restricted main sample, D_GE4) | 266 |
| restricted_main_fat (restricted main sample, FAT) | 191 |
| complete_pair (complete pairs) | 185 |
| fixed_panel_25 (country-level panel flag, countries valid in both 2014 and 2024, repeated in all 11 year rows) | 275 |
| restricted_change_panel_dge4 (country-level panel flag, countries meeting clean_ge4 in both 2014 and 2024, repeated in all 11 year rows) | 242 |
| restricted_change_panel_fat (country-level panel flag, countries meeting clean_fat in both 2014 and 2024, repeated in all 11 year rows) | 143 |

**Panel C. Country panels**

Countries valid in both 2014 and 2024 (n = 25): AT, BG, CH, CY, CZ, DE, DK, EE, ES, FR, HR, HU, IE, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SI, SK.

Countries meeting clean_ge4 in both 2014 and 2024, restricted change panel for D_GE4 (n = 22): AT, BG, CH, CY, CZ, DE, EE, ES, HR, HU, IE, IT, LT, LU, LV, MT, NL, PL, PT, RO, SI, SK.

Countries meeting clean_fat in both 2014 and 2024, restricted change panel for FAT (n = 13): AT, BG, CH, CZ, DE, ES, HU, LT, LV, NL, PL, PT, RO.

**Panel D. Column definitions and correspondence with Section 2.2**

| Column | Definition | Section 2.2 term |
|---|---|---|
| geo | Eurostat country code (31 countries) | country |
| country | Country name | country |
| year | Calendar year, 2014 to 2024 | year |
| full_valid_dge4 | 1 if the country-year is in the full valid sample for D_GE4 (Table S1 flag valid_ge4) | full valid sample |
| full_valid_fat | 1 if the country-year is in the full valid sample for FAT (Table S1 flag valid_fat) | full valid sample |
| restricted_main_dge4 | 1 if the country-year is in the restricted main sample for D_GE4 (Table S1 flag clean_ge4) | restricted main sample |
| restricted_main_fat | 1 if the country-year is in the restricted main sample for FAT (Table S1 flag clean_fat) | restricted main sample |
| complete_pair | 1 if clean_ge4 = 1 and clean_fat = 1 | complete pairs |
| fixed_panel_25 | 1 for the 25 countries valid for both severity categories in both 2014 and 2024 (repeated in all year rows) | fixed panel of the 25 countries |
| restricted_change_panel_dge4 | 1 for the 22 countries meeting clean_ge4 in both 2014 and 2024 (repeated in all year rows) | restricted complete-report paired panel (D_GE4) |
| restricted_change_panel_fat | 1 for the 13 countries meeting clean_fat in both 2014 and 2024 (repeated in all year rows) | restricted complete-report paired panel (FAT) |

The country-year flags in Table_S19_sample_membership_country_year.csv are the same flags from which the 2024 sample counts in Table 1 (25 restricted main-sample countries for D_GE4, 17 for FAT and 15 complete pairs) and the 2014 counts (23, 17 and 17) are derived.


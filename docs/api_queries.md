# Eurostat API query and retrieval log

All requests were made on 24 December 2026 to the Eurostat dissemination API (JSON-stat 2.0):
`https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<dataset>?<parameters>`

Common parameters in all requests: `format=JSON`, `lang=EN`, `unit=NR`, `sex=T`, `age=TOTAL`, `nace_r2=TOTAL`.

## Dataset

- `hsw_ph3_02` — Accidents at work by sex, age, severity, NACE Rev. 2 activity and working environment; DOI `10.2908/HSW_PH3_02`; API last update 21 October 2026.
  - Parameters: `unit = NR` (counts), `sex = T`, `age = TOTAL`, `nace_r2 = TOTAL` (all economic activities), `severity = D_GE4` and `FAT`, `time = 2014` to `2024`. All categories returned by the API for `wrkenv` and `geo` were cached and the analysis selected the 31 countries and the 13 substantive working-environment categories plus `TOTAL` and `NINFO`.
  - Dimensions returned: `freq = 1`, `unit = 1`, `wrkenv = 15`, `severity = 12`, `nace_r2 = 1`, `sex = 1`, `age = 1`, `geo = 33` (31 countries plus aggregate codes EU and ZK), `time = 11` (2014–2024).
  - `wrkenv`: 13 substantive categories (`IND` industrial premises, `CON` construction sites, `AGR` agriculture/forestry/fishing, `SERV` commercial services and offices, `HLTH` health and medical facilities, `PUB` public areas, `HOM_IN` home/domestic, `SPRT` sports areas, `AIR` air, `UNDGRD` underground, `WTR` water, `HPR` high pressure, `OTH` other) plus `TOTAL` and `NINFO` (no information).
  - `severity`: 12 codes; the analysis used `D_GE4` (non-fatal accidents with more than three calendar days of absence) and `FAT` (fatal accidents).
  - `nace_r2`: single value `TOTAL`.
  - `geo`: the 31 two-letter country codes AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK, plus aggregate codes `EU` and `ZK`. Aggregates are excluded from the country-level analysis.
  - `time`: 2014–2024 (11 years).

## Request and cache

- Request 1 — `hsw_ph3_02` counts, cache `data_cache/hsw_ph3_02_NR_all.json` (size 1, 15, 12, 1, 1, 1, 1, 33, 11). Used by `code/stage1_wrkenv_check.py`, and required offline by `code/build_wrkenv_panel.py` and every later script.

## Flag and status handling

- Status flags recorded in the cache are break-in-series (`b`), low reliability (`u`) and estimated (`e`): 1,095 `b` flags, 5 `u` flags and 9 `e` flags in total. The `u` and `e` flags fall on aggregate geographic codes; at country level only `b` flags occur.
- Break-in-series (`b`) flags by severity (number of country-years): 2014: 0; 2015: 0; 2016: 0; 2017: 3 (both severities); 2018: 0; 2019: 1 (both); 2020: 29 (both); 2021: 0; 2022: 1 (both); 2023: 1 (D_GE4) and 2 (FAT); 2024: 0. In the paired country-year file, 36 country-year pairs carry a `b` flag, 29 of them in 2020. Neither 2014 nor 2024 carries a `b` flag, which supports their use as the paired endpoint years.

## Data-quality notes

- Valid country-years required a reported total above zero and a 13-category sum above zero: 298 country-years for D_GE4 and 298 for FAT, in 29 countries each. In 2024 the main sample comprised 28 countries for both severities (Belgium and Sweden had a 13-category sum of zero; the United Kingdom had no data from 2020 onward); in 2014 both severities covered 26 countries (Belgium, Greece, Finland, Iceland and Sweden not valid). The same 25 countries were valid in both 2014 and 2024.
- In 2024 the no-information (`NINFO`) share exceeded 20% in 3 countries for D_GE4 (DK, FR, NO) and in 5 countries for FAT (DK, FI, HR, IE, IT).
- In 2024 the fatal accident count (`FAT TOTAL`) had a median of 42 per country, with 6 countries below 20 and 4 below 10. Coverage ratios above 100% (maximum 1.04 for FAT in the Netherlands in 2021 and 1.000004 for D_GE4 in the United Kingdom in 2016) were retained as published and not truncated.
- The 13-category sum to reported tally ratio and the no-information share were tabulated for every country-year in `results/Table_S1_country_year_full.csv`.

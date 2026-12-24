> **DRAFT v0.16 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.15 re-review).** Prepared 2026-12-24 for round-010 candidate 1. v0.16 corrects the main-sample labels in Sections 3.2, 3.3, 3.4 and 3.5 (2024 main FAT n=17; 2014 main D_GE4 n=23 and FAT n=17; the pooled 298 country-years in 29 countries are the full valid sample), restores the pooled full-valid column of Table 3, adds exact sign-flip permutation p columns for the 2024 and 2014 main pairs, distinguishes the reported-total and fatal 13-category-sum thresholds in Tables 3 and 4, and harmonises rounding. Harvard author-date citations, 7 tables, 5 figure legends, 3 Safety Science self-citations. Descriptive ecological analysis; no causal claims.

# Working-environment composition of non-fatal and fatal occupational accidents in 29 European countries with valid data, 2014–2024: a descriptive ecological analysis

**Running title:** WORKING ENVIRONMENT IN EUROPEAN ACCIDENTS

**Authors and affiliations:** Chengxuan WANG1)

1) School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Correspondence:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. Telephone: +86 159 0521 3607; E-mail: 16263597@cumt.edu.cn; ORCID: 0009-0002-9609-2968

---

## Abstract

The working-environment profile of European occupational accidents is little described. We analysed Eurostat European Statistics on Accidents at Work (hsw_ph3_02; all industries), 29 countries with valid data, 2014–2024. Shares of the 13 classified working-environment categories used the 13-category sum denominator, with country medians as the primary summary; count-weighted aggregates were secondary. The 2024 main sample required a no-information share of at most 20% (and for fatal accidents at least 20 classified fatal accidents): 25 countries for non-fatal accidents with more than three days of absence (D_GE4), 17 for fatal accidents (FAT) and 15 complete pairs. Median D_GE4 shares were 39.07% for industrial premises, 19.35% for commercial services and office areas, 13.21% for public areas and 9.81% for construction sites; median FAT shares were 29.63% for public areas, 22.50% for industrial premises and 17.72% for construction sites. Within the 15 complete pairs, FAT exceeded D_GE4 by 15.50 points in public areas and 10.40 in construction sites and was 19.33 lower in industrial premises; across all 28 valid pairs the differences were 13.95, 10.86 and −16.70. Between 2014 and 2024, no change was detected after Benjamini–Hochberg correction. Fatal and non-fatal profiles differed.

**Key words:** Occupational accidents; Working environment; Severity; Eurostat; ESAW; Europe

---

## 1. Introduction

Occupational injuries remain a substantial component of the global burden of work-related disease and death. Global estimates for 2019 attributed 2.9 million deaths to work, including 0.32 million from occupational injuries (Takala et al., 2023). Information on where accidents occur is directly relevant to prevention, inspection and safety management, yet comparable cross-country descriptions of how recorded occupational accidents are distributed across the physical places where they happen are scarce.

National accident statistics in Europe are collected under the European Statistics on Accidents at Work (ESAW) framework, which records non-fatal accidents with more than three calendar days of absence and fatal accidents, and codes the working environment, that is the physical place where the accident occurred, alongside the workplace, the deviation, the contact mode, the body part injured and the type of injury (European Commission, Eurostat, 2013). Eurostat publishes the aggregate table hsw_ph3_02 on accidents at work by working environment and severity for 31 countries from 2014 onward, covering all economic activities (NACE Rev. 2 total) (Eurostat, 2022). The working-environment variable distinguishes 12 place categories, from industrial premises and construction sites to public areas and underground locations, plus other and unknown categories; it is distinct from the workstation variable (whether the worker was at a fixed or mobile workstation), from the deviation that preceded the accident, from the contact mode and from the type of injury.

The official Statistics Explained product on causes and circumstances of accidents at work reports a working-environment composition for the European Union aggregate in 2023 and for five selected activity sectors (Eurostat, 2025); it does not describe the country-level distribution of working-environment shares, the dispersion between countries, the paired contrast between fatal and non-fatal profiles within the same country-year, or changes over time at the country level. Analyses of European Union accident statistics have described overall counts, rates and their cross-country variation (Rađenović, 2023), the social and working conditions associated with fatal and non-fatal accidents (Coelho, 2017, 2020), the macro-level drivers of cross-country heterogeneity (Castaldo et al., 2023), and the reliability and validity of ESAW variable coding (Molinero-Ruiz et al., 2015), under-reporting of non-fatal injuries (Kreshpaj et al., 2021) and the information value of official accident investigation reports (Salguero-Caparrós et al., 2015).

Evidence on the physical circumstances of occupational accidents also comes from single-country and sector studies. Studies have compared fatal and non-fatal accidents in industrial maintenance (Lind, 2008) and their differential causation (Salminen et al., 1992), described fatal occupational accidents in Spain (Fuentes-Bargues et al., 2023) and in the Nordic countries (Gústafsson and Tómasson, 2011), evaluated Turkish accident statistics (Çınar and Şensöğüt, 2023), described accidents in Slovak military forests (Allman et al., 2024), analysed fatal fall-related accidents in the construction industry (Rafindadi et al., 2022), and profiled work-related head injuries by industry in Finland (Heimonen et al., 2023) and occupational burn injuries in Finland (Purola et al., 2022). These studies report place and circumstance patterns in particular countries or sectors, and we did not identify a cross-country description of the working-environment composition of recorded fatal and non-fatal accidents across all 13 available categories in Europe.

The present study describes the working-environment composition of recorded occupational accidents in 29 European countries with valid data during 2014–2024. It asked: (i) what share of recorded non-fatal and fatal accidents occurred in each of the 13 working-environment categories in 2024; (ii) how the composition changed between 2014 and 2024 within countries; (iii) whether the fatal and non-fatal working-environment profiles differed within the same country-year; and (iv) how the composition was sensitive to the choice of denominator, completeness thresholds, small fatal counts, break-in-series flags and 2020. The analysis is descriptive and ecological.

---

## 2. Methods

### 2.1 Data source and indicators

The analysis used published aggregate statistics from Eurostat, the statistical office of the European Union: the dataset `hsw_ph3_02`, "Accidents at work by sex, age, severity, NACE Rev. 2 activity and working environment" (DOI 10.2908/HSW_PH3_02), last updated on October 21, 2026 (Eurostat, 2022). Definitions and recording rules follow the ESAW summary methodology (European Commission, Eurostat, 2013). Data were retrieved from the Eurostat dissemination API (JSON-stat 2.0 format) on December 24, 2026, for 31 two-letter country codes: AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK. Aggregate codes were excluded.

The query used counts in `unit = NR`, with `nace_r2 = TOTAL`, `sex = T` and `age = TOTAL`, for the years 2014–2024. The main analysis used the all-industry total (`nace_r2 = TOTAL`) because the study questions concern the overall working-environment composition of recorded accidents across all economic activities; one-digit sector counts were retrieved only for the sector-composition adjustment sensitivity analysis reported in the Supplementary Material (Section 2.3; Supplementary Section S2), and no employment-structure adjustment was applied. The working-environment dimension has 15 codes: 12 place categories, other locations not elsewhere classified (OTH), total (TOTAL) and no information (NINFO). The 13 analysed categories were industrial premises (IND), construction sites (CON), agricultural, forestry and fishery areas (AGR), commercial services and office areas (SERV), health and medical facilities (HLTH), public areas (PUB), residential areas (HOM_IN), sports facilities (SPRT), air or high altitude (AIR), underground locations (UNDGRD), water or water-related locations (WTR), high-pressure environments (HPR) and other locations not elsewhere classified (OTH). Two severity categories were analysed: non-fatal accidents with more than three calendar days of absence (D_GE4) and fatal accidents (FAT).

For each category $c$ among the 13 categories, the main share was calculated with the 13-category sum as the denominator:

$$\text{Share}_{c} = \frac{N_{c}}{\sum_{k=1}^{13} N_{k}}$$

An alternative share used the official reported total as the denominator:

$$\text{Share}^{TOTAL}_{c} = \frac{N_{c}}{\text{TOTAL}}$$

Secondary indicators were the no-information share (NINFO divided by TOTAL), the coverage ratio (13-category sum divided by TOTAL), the residual share (one minus the coverage ratio minus the no-information share) and the within-country-year difference between the FAT share and the D_GE4 share for each category. Unless stated otherwise, shares describe the composition within the 13 classified working-environment categories of recorded accidents of the relevant severity and are not percentages of all reported accidents; shares under the reported-total denominator are reported separately.

### 2.2 Sample construction and definitions

A country-year was considered valid for calculating composition shares when its reported total was greater than zero and its 13-category sum was greater than zero. The main sample comprised valid country-years meeting the complete-report criteria: `clean_ge4` required a no-information share of at most 0.20, and `clean_fat` required a no-information share of at most 0.20 and a fatal 13-category sum of at least 20. Country-years in which both severity categories met these criteria were termed complete pairs and formed the main sample for paired contrasts. All valid country-years meeting the basic validity criteria alone constituted the full valid sample and were analysed as sensitivity analyses.

The dataset covered 2014–2024. The years 2014 and 2024 were selected for the paired within-country change because neither year carried a break-in-series flag; 2020, in which most country-years carried a break-in-series flag, was reported separately, and all other flagged country-years were retained in the main sample and examined in sensitivity analyses. Belgium and Sweden had a 13-category sum of zero throughout and did not enter the valid sample. The full valid sample is therefore an unbalanced country-year sample: a country contributes to a given year when its reported total and 13-category sum are both positive, so the 2014 and 2024 samples cover different country sets (26 and 28 countries, 25 valid in both years), and a fixed panel of the 25 countries valid in both years is analysed as a sensitivity analysis (Section 2.3). Coverage ratios above 100% (maximum 1.04 for FAT in the Netherlands in 2021 and 1.00 for D_GE4 in the United Kingdom in 2016) reflect rounding or coding discrepancies, were retained as published and were not truncated. Where the coverage ratio exceeded 100%, the residual share (one minus the coverage ratio minus the no-information share) was negative by construction; the residual was retained unchanged rather than truncated to zero. The complete country-year table (341 country-years; counts, shares with Wilson intervals, coverage and no-information share for all 13 categories) is provided as Table S1.

### 2.3 Statistical analysis

Composition shares were summarised across countries by the median and quartiles (Q1 and Q3, using the same index-based quartile method throughout), together with the number of country-years contributing (n). Percentile 95% confidence intervals (CIs) for medians and median differences were obtained by a nonparametric bootstrap that resampled countries with replacement within year (2,000 replicates, seed 20261224); the same replicates were used across severity categories.

Paired differences were tested with the Wilcoxon signed-rank test (normal approximation with tie correction), a paired sign-flip permutation test (20,000 permutations, or exact enumeration of all sign assignments for the complete-pair main samples in Table 3) and the sign test, all two-sided; for pooled paired differences the unit of testing was the country mean. The primary outcomes were the 2024 within-country-year FAT minus D_GE4 difference in the share of public areas (P1), construction sites (P2) and industrial premises (P3); the secondary outcomes were the 2014 repeat of P1 to P3 (S1), the 2014 to 2024 within-country change in the D_GE4 industrial premises share (S2) and the 2014 to 2024 change in the FAT construction site share (S3). All other category-level tests were exploratory, with Benjamini–Hochberg q values calculated within the 13 categories. One summary was primary for composition: the unweighted country median in the restricted main sample, computed with the 13-category sum as the primary denominator. For paired differences, one estimator was primary: the median difference in the complete-pair main sample (15 pairs in 2024 and 17 in 2014) (Table 3 Panel B). The full valid sample (28 countries and 28 pairs in 2024; 26 and 26 in 2014), the subset of pairs with a fatal 13-category sum of at least 20 (20 pairs; B1), the count-weighted contributing-country aggregate, count-weighted paired differences, the reported-total denominator and the further estimators were sensitivity analyses; their definitions and all sensitivity analyses are given in the Supplementary Material (Supplementary Section S3; Tables S2–S4 and S7–S9).

Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.

A sector-composition adjustment (Supplementary Material, Supplementary Section S2; Table S9) was examined as a sensitivity analysis only; it applied indirect standardisation for six broad sectors of recorded accidents with a regression sensitivity and is not part of the primary analysis.

### 2.4 Study size, bias and missing data

All country-years with a valid working-environment distribution were included; no a priori sample size or power calculation was performed. In 2024, the restricted main sample included 25 countries for D_GE4 and 17 countries for FAT (full valid sample: 28 and 28). Potential sources of bias include differences between national reporting systems in the recording and classification of the working environment, the proportion of accidents coded as no information, break-in-series flags, small fatal accident counts, changes in reporting practice over time, differences in self-employment coverage, and ecological confounding by national employment structure and activity composition. Missing values were not imputed. The study is reported in line with the STROBE statement (von Elm et al., 2007).

---

## 3. Results

### 3.1 Sample coverage and data quality

The country-year matrix contained 31 countries × 11 years = 341 potential country-years. A valid working-environment distribution was present in 298 country-years for D_GE4 and 298 for FAT, in 29 countries each. The United Kingdom had no data from 2020 onward. In 2024, the full valid sample comprised 28 countries for D_GE4 and 28 for FAT (Belgium and Sweden had a 13-category sum of zero, and the United Kingdom had no data); in 2014 both severity categories comprised 26 countries (Belgium, Greece, Finland, Iceland and Sweden were not valid). The same 25 countries were valid in both 2014 and 2024. The full country-year table is given as Table S1 (341 rows, 162 columns), with a column-by-column codebook defining all 162 columns (Table_S1_codebook.md). The restricted main sample comprised 25 countries for D_GE4 and 17 for FAT in 2024 (15 complete pairs), and 23, 17 and 17 countries in 2014; the full valid sample and the 20-pair fatal-count subset were analysed as sensitivity analyses.

Table 1 summarises coverage and data quality. For D_GE4, the coverage ratio (13-category sum divided by TOTAL) had a median of 99.28% (Q1 95.42%; Q3 99.94%) and was at least 0.95 in 75.84% of valid country-years; the no-information share had a median of 0.72% (Q3 4.54%) and exceeded 20% in 10.74% of valid country-years. For FAT, the median coverage ratio was 100.00% (Q1 90.62%; Q3 100.00%) and coverage was at least 0.95 in 69.46% of valid country-years; the no-information share had a median of 0.00% (Q3 9.25%) and exceeded 20% in 17.79% of valid country-years. The residual share had a median of 0% and was at most 20% in all valid country-years for both severity categories.

A break-in-series flag was present in 36 paired country-years in 2014–2024, concentrated in 2020 (29 country-years: 28 valid country-years plus Belgium); 3 countries were flagged in 2017, 1 in 2019, 1 in 2022 and 2 in 2023. Neither 2014 nor 2024 carried any flag. Across the 28 valid countries for FAT in 2024, the country-level fatal total had a median of 42 fatal accidents, a minimum of 4 and a maximum of 830; under the reported fatal total, fewer than 10 fatal accidents were recorded in four countries (CY, IS, LU, MT) and fewer than 20 in six (CY, EE, IS, LU, MT, SI), while under the 13-category fatal sum the corresponding counts were five countries (CY, IE, IS, LU, MT) and eight (CY, DK, EE, IE, IS, LU, MT, SI). In 2024, a no-information share above 20% was present in three countries for D_GE4 (DK, FR, NO) and in five countries for FAT (DK, FI, HR, IE, IT). Across all valid country-years, a no-information share above 20% occurred in 32 D_GE4 country-years (DK 2014–2024; FR 2014–2022, 2024; NO 2014, 2015, 2022–2024; IT 2017, 2018, 2020–2022; PT 2018) and in 53 FAT country-years (DK 2014–2024; FR 2014–2019; NO 2014, 2015, 2017–2023; IT 2014, 2016–2024; HR 2017–2024; FI 2020, 2021, 2023, 2024; SK 2014, 2015, 2022; EE 2017; IE 2024); all 341 values are listed in Table S1.

### 3.2 Working-environment composition in 2024

Table 2 shows the 2024 cross-section for the restricted main sample. In the main D_GE4 sample of 25 countries, the largest median shares under the 13-category denominator were industrial premises (IND) at 39.07% (Q1 31.15%; Q3 44.26%; bootstrap 95% CI 31.42–42.56), commercial services and office areas (SERV) at 19.35% (15.94–20.56; CI 16.17–19.59), public areas (PUB) at 13.21% (10.77–17.59; CI 11.05–17.58), construction sites (CON) at 9.81% (6.67–13.29; CI 6.77–13.16) and health and medical facilities (HLTH) at 5.77% (4.05–7.28; CI 4.84–7.06). Agricultural areas (AGR) accounted for 3.25% (2.17–4.54; CI 2.36–4.50) and residential areas (HOM_IN) for 2.61% (1.63–3.38; CI 1.68–3.05). The remaining six categories each had a median share at or below 0.77%: sports facilities 0.77%, water-related locations 0.47%, other locations 0.32%, air or high altitude 0.24%, underground locations 0.10% and high-pressure environments 0.00%.

For fatal accidents in the restricted main sample of 17 countries, the largest median shares were public areas (PUB) at 29.63% (Q1 24.40%; Q3 32.50%; bootstrap 95% CI 24.40–32.50), industrial premises (IND) at 22.50% (14.81–26.27; CI 14.81–26.27), construction sites (CON) at 17.72% (14.06–23.20; CI 14.06–23.20) and agricultural areas (AGR) at 9.27% (7.50–14.81; CI 7.50–14.81), followed by commercial services and office areas (SERV) at 4.55% (1.94–5.56; CI 1.94–5.56) and air or high altitude at 2.40% (0.00–4.55). Residential areas accounted for 1.85% (0.00–2.50) and water-related locations for 1.20% (0.00–2.00); the remaining five categories each had a median share of 0.00%. In the full valid sample of 28 countries (sensitivity analysis), the median D_GE4 shares were 37.95% for industrial premises, 19.28% for commercial services and office areas, 13.83% for public areas and 9.82% for construction sites, and the median FAT shares were 27.14% for public areas, 21.52% for industrial premises and 21.49% for construction sites; the rank correlation between the restricted main sample and the full valid sample was 1.000 for D_GE4 and 0.972 for FAT, with a maximum absolute median difference of 1.11 and 3.76 percentage points.

Country-specific D_GE4 shares in the full valid sample of 28 countries in 2024 ranged from 0.00% in Denmark to 55.75% in Lithuania for industrial premises; from 0.00% in Denmark to 37.57% in Greece for commercial services and office areas; from 2.09% in Ireland to 24.91% in Greece for public areas; from 2.94% in the Netherlands to 59.79% in Denmark for construction sites; and from 0.00% in Switzerland to 27.89% in Norway for health and medical facilities. Among the 17 countries in the 2024 restricted main FAT sample, public areas ranged from 12.00% in the Netherlands to 45.45% in Norway and Slovakia, industrial premises from 0.00% in Norway to 51.61% in Lithuania, construction sites from 8.00% in Latvia and the Netherlands to 33.33% in Greece, agricultural areas from 0.00% in the Netherlands to 48.54% in Austria and commercial services and office areas from 0.00% in Lithuania to 20.67% in France. With the official reported total as denominator in 2024, the median D_GE4 shares were 34.35% for industrial premises, 18.34% for commercial services and office areas, 11.39% for public areas, 8.47% for construction sites and 5.50% for health and medical facilities; the median FAT shares were 26.30%, 19.72%, 18.17%, 7.85% and 3.27% for public areas, construction sites, industrial premises, agricultural areas and commercial services and office areas, respectively. The rank order of the 13 categories under the two denominators was identical for D_GE4 (Spearman ρ = 1.000) and nearly identical for FAT (ρ = 0.988). Table 6 lists the country-level 2024 shares of public areas, construction sites and industrial premises with Wilson 95% intervals, fatal accident counts and the no-information share for all 28 countries in the full valid sample. Table 7 gives the country-level 2024 shares of the eight leading categories in both severity categories for all 28 countries in the full valid sample, with Wilson 95% intervals and denominators. Table S10 extends the country-level 2024 table to all 13 working-environment categories in both severity categories, with Wilson 95% intervals.

### 3.3 2014 composition, pooled composition and annual medians

In the 2014 restricted main sample, the median D_GE4 shares in 23 countries were 39.63% for industrial premises, 18.24% for commercial services and office areas, 13.24% for public areas, 8.56% for construction sites, 4.36% for health and medical facilities and 4.26% for agricultural areas; the median FAT shares in 17 countries were 31.71% for public areas, 21.28% for industrial premises, 17.49% for construction sites, 10.63% for agricultural areas and 3.31% for commercial services and office areas. In the 2014 full valid sample of 26 countries (sensitivity analysis), the median D_GE4 shares were 37.06% for industrial premises, 17.41% for commercial services and office areas, 13.10% for public areas, 9.48% for construction sites, 4.42% for health and medical facilities and 4.23% for agricultural areas; the median FAT shares were 34.75% for public areas, 19.46% for industrial premises, 18.63% for construction sites, 8.22% for agricultural areas and 3.77% for commercial services and office areas. The ordering of the 13 categories in the full valid sample was stable between 2014 and 2024: Spearman ρ = 0.978 for both D_GE4 and FAT, with the same three leading categories in both years (industrial premises, commercial services and office areas, public areas for D_GE4; public areas, industrial premises, construction sites for FAT).

Table S5 shows the pooled composition of the full valid sample over 2014–2024. Across 298 D_GE4 country-years in 29 countries, the median shares were 37.40% for industrial premises (Q1 26.36%; Q3 46.01%; CI 29.61–43.23), 16.78% for commercial services and office areas (13.91–21.04; CI 15.17–19.01), 12.81% for public areas (10.22–17.59; CI 11.16–16.30), 9.64% for construction sites (6.61–13.97; CI 7.63–12.53), 5.37% for health and medical facilities (3.37–8.00; CI 4.05–6.80), 3.51% for agricultural areas (2.50–4.57; CI 2.90–4.25) and 2.31% for residential areas (1.44–3.55; CI 1.70–3.14); the remaining categories each had a median at or below 0.83%. Across 298 FAT country-years, the median shares were 28.15% for public areas (Q1 20.00%; Q3 36.25%; CI 25.00–31.43), 21.18% for industrial premises (13.79–26.67; CI 18.12–23.15), 19.54% for construction sites (14.56–26.09; CI 17.17–22.14), 7.87% for agricultural areas (2.88–13.64; CI 6.12–10.13), 2.70% for commercial services and office areas (0.00–5.71; CI 1.85–3.85) and 0.62% for residential areas (0.00–2.50; CI 0.00–1.27); the remaining categories each had a median at or below 0.50%.

Table S6 reports the 2014 and 2024 median shares for the leading categories with break-flagged country-years excluded; the annual series is shown in Figure 3. For D_GE4, the median industrial premises share was 37.06% in 2014 (n = 26) and 37.95% in 2024 (n = 28), with intermediate values between 35.16% and 40.28%; the median commercial services and office area share was 17.41% and 19.28% and the median public area share 13.10% and 13.83%. For FAT, the median public area share was 34.75% in 2014 and 27.14% in 2024, the median construction site share 18.63% and 21.49%, the median industrial premises share 19.46% and 21.52% and the median agricultural area share 8.22% and 9.09%. In 2020, 27 of 28 valid country-years carried a break-in-series flag, leaving one country-year for each severity category, so the 2020 row is shown for completeness only and was not interpreted.

### 3.4 Fatal versus non-fatal working-environment profile within country-years

Table 3 shows the within-country-year difference between the FAT share and the D_GE4 share. In 2024, 15 country-years met the complete-report criteria for both severity categories and formed the primary paired sample. For the primary outcome P1, the FAT minus D_GE4 difference in the share of public areas was +15.50 percentage points (Q1 12.04; Q3 18.18; bootstrap 95% CI 12.04–18.18), with a higher FAT share in 14 of 15 pairs and a lower share in 1 (Wilcoxon p = 0.0008, BH q = 0.0033). For the primary outcome P2, the difference in the share of construction sites was +10.40 points (Q1 2.72; Q3 15.71; CI 2.72–18.78), with 13 of 15 pairs higher and 2 lower (Wilcoxon p = 0.0022, BH q = 0.0048). For the primary outcome P3, the difference in the share of industrial premises was −19.33 points (Q1 −28.81; Q3 −9.73; CI −28.81 to −9.15), with 1 of 15 pairs higher and 14 lower (Wilcoxon p = 0.0022, BH q = 0.0048). Across the full valid sample of 28 pairs (sensitivity estimator A), the median differences were +13.95 points for public areas (Q1 5.67; Q3 20.48; CI 10.69–17.61; 24 of 28 pairs; Wilcoxon p = 0.0003, BH q = 0.0006), +10.86 for construction sites (Q1 2.72; Q3 18.78; CI 5.28–15.56; 24 of 28; p = 0.0002, q = 0.0006) and −16.70 for industrial premises (Q1 −28.25; Q3 −8.99; CI −20.57 to −9.44; 2 of 28; p = 0.0003, q = 0.0006); among the 20 pairs with a fatal 13-category sum of at least 20 (sensitivity estimator B1), the differences were +15.07 (CI 12.37–19.33), +9.60 (CI 5.26–15.09) and −18.03 (CI −22.12 to −9.73). Further sensitivity estimators (reported-total threshold, Dirichlet-multinomial shrinkage and random-effects pooling) are reported in Table S4. In the primary paired sample, the FAT share was also higher for agricultural areas (+7.71 points; 14 of 15 pairs; q = 0.0033) and lower for commercial services and office areas (−14.23; 0 of 15; q = 0.0033), health and medical facilities (−5.17; 0 of 14; q = 0.0033), residential areas (−1.08; 3 of 12), sports facilities (−0.63; 3 of 11) and other locations (−0.35; 1 of 11; q = 0.0372). For air or high altitude the median difference was +2.29 points (10 of 15 pairs; p = 0.0106, q = 0.0197), for water-related locations +0.96 points (9 of 15; p = 0.0268, q = 0.0387), and for underground locations and high-pressure environments 0.00 points.

The 2014 complete-pair comparison (17 pairs) showed the same direction: +15.91 points for public areas (16 of 17 pairs higher; q = 0.0013), +8.25 for construction sites (14 of 17; q = 0.0048), +5.47 for agricultural areas (16 of 17; q = 0.0013), −18.71 for industrial premises (1 of 17; q = 0.0030), −14.24 for commercial services and office areas (0 of 17; q = 0.0013) and −4.36 for health and medical facilities (0 of 16; q = 0.0013). In the 2014 full valid sample of 26 pairs the corresponding differences were +17.60, +8.22 and −19.81 points for public areas, construction sites and industrial premises. Across the pooled full valid sample of 298 paired country-years in 29 countries, the median FAT minus D_GE4 difference was +15.28 points for public areas (Q1 6.03; Q3 21.74; CI 11.05–17.44; country-mean test q = 0.0002), +9.00 for construction sites (CI 7.15–11.17; 246 of 298; q = 0.0006), +3.84 for agricultural areas (220 of 298; q < 0.0001), −17.69 for industrial premises (CI −20.70 to −12.77; 31 of 298; q < 0.0001), −13.49 for commercial services and office areas (5 of 298; q < 0.0001), −5.16 for health and medical facilities (4 of 298; q < 0.0001), −1.15 for residential areas (58 of 298) and −0.68 for sports facilities (37 of 298); the remaining categories each had a median difference between −0.06 and +0.10 points.

### 3.5 Changes between 2014 and 2024 and sensitivity analyses

Table 4 shows the 2014 to 2024 paired within-country change for the 25 countries valid in both years. For D_GE4, the secondary outcome S2, the change in the industrial premises share, was −0.53 percentage points (Q1 −2.87; Q3 2.75; bootstrap 95% CI −2.71 to 1.34), with 11 countries increasing and 13 decreasing (Wilcoxon p = 0.4751, permutation p = 0.3010 for the mean and p = 0.5158 for the median, sign test p = 0.8388, BH q = 0.6547). The largest positive D_GE4 changes were +1.08 points for health and medical facilities (17 countries increasing, 6 decreasing; p = 0.0727, q = 0.2363), +0.79 for commercial services and office areas (16 increasing, 8 decreasing; p = 0.0719, q = 0.2363) and +0.37 for residential areas (19 increasing, 6 decreasing; p = 0.0615, q = 0.2363); negative changes were seen for industrial premises, construction sites (−0.53; 10 increasing, 15 decreasing), public areas (−0.50; 10 increasing, 15 decreasing) and agricultural areas (−0.31; 9 increasing, 15 decreasing). Between 2014 and 2024 no paired change was detected after Benjamini–Hochberg correction (all q ≥ 0.05): across the 13 categories the median change ranged from -0.53 to +1.08 percentage points for D_GE4 and from -1.25 to +1.50 points for FAT, with the largest changes for D_GE4 health and medical facilities (+1.08; bootstrap 95% CI 0.00 to 2.03) and FAT construction sites (+1.50; CI -2.05 to 10.23); the intervals of both secondary outcomes S2 and S3 included zero. For FAT, the secondary outcome S3, the change in the construction site share, was +1.50 points (Q1 −3.11; Q3 10.71; CI −2.05 to 10.23), with 15 countries increasing and 9 decreasing (Wilcoxon p = 0.0814, permutation p = 0.0285 for the mean and p = 0.3804 for the median, sign test p = 0.3075, BH q = 0.6269); public areas changed by −1.25 points (9 increasing, 14 decreasing) and agricultural areas by +0.89 (13 increasing, 11 decreasing), while all other FAT categories had a median change of 0.00 points.

The paired differences were stable across sensitivity analyses (Table 4). In the complete-pair main sample, the 2024 FAT minus D_GE4 differences were +15.50 points for public areas, +10.40 for construction sites and −19.33 for industrial premises (p = 0.0008, 0.0022 and 0.0022); the full valid sample gave +13.95, +10.86 and −16.70 points, the reported-total denominator +13.25, +9.02 and −16.41 points, the subset with a reported fatal total of at least 20 (22 pairs) +15.07, +9.60 and −16.70 points, and excluding all break-flagged country-years (264 pooled pairs) +15.33, +9.10 and −18.04 points. In 2020, reported separately (28 pairs, all break-flagged), the differences were +10.86, +7.04 and −14.80 points. In the fixed panel of 25 countries, the 2024 median D_GE4 shares were 39.07% for industrial premises, 17.24% for commercial services and office areas, 13.21% for public areas, 9.81% for construction sites, 5.77% for health and medical facilities and 3.54% for agricultural areas; the corresponding FAT shares were 28.57%, 20.00%, 21.88%, 9.17%, 3.80% and 0.00% for public areas, construction sites, industrial premises, agricultural areas, commercial services and office areas and health and medical facilities. The 2014 and 2024 paired differences had the same sign in 10 of 13 categories (Spearman ρ = 0.962). With the fatal total as weight in 2024, the count-weighted mean paired difference was +17.34 points for public areas, +8.30 for construction sites and −12.90 for industrial premises. Among the 28 FAT countries of the full valid sample in 2024, 5 countries had a public-area share of at least 40% and 4 of these had a Wilson lower limit below 40%; 8 countries had fewer than 20 fatal accidents in the 13 categories. The corresponding numbers were 4, 3 and 8 for construction sites and 3, 3 and 8 for industrial premises. After indirect standardisation for sector composition (Supplementary Table S9), the 2024 differences remained in the same direction with intervals excluding zero: +15.78 points for public areas (95% CI 11.44–19.30; 25 of 28 countries in the same direction), +7.23 for construction sites (5.76–13.71; 25 of 28) and −12.56 for industrial premises (−16.32 to −7.90; 26 of 28), against unadjusted full-sample +13.95, +10.86 and −16.70 points; the 2014 adjusted differences were +18.18, +8.54 and −15.89 points (Table 4).

### 3.6 Count-weighted contributing-country aggregates and dispersion around them

The count-weighted contributing-country aggregate for 2024 (summed category counts divided by the summed 13-category denominator) gave D_GE4 shares of 35.85% for industrial premises, 20.35% for commercial services and office areas, 11.84% for public areas and 11.92% for construction sites, against full-sample country medians of 37.95%, 19.28%, 13.83% and 9.82%. For fatal accidents the count-weighted shares were 29.28% for public areas, 23.26% for industrial premises and 18.98% for construction sites, against full-sample country medians of 27.14%, 21.52% and 21.49% (Table 5). The corresponding 2014 count-weighted aggregates were 35.27%, 21.11%, 12.30% and 11.13% for D_GE4, and 33.65%, 19.98% and 18.71% for FAT. Country shares were widely dispersed around the weighted aggregate: in 2024 the D_GE4 industrial premises share was above the weighted aggregate in 15 of 28 countries and the FAT public-area share in 11 of 28 countries. With the official reported total as an alternative denominator (sensitivity analysis), the 2024 median D_GE4 shares were 34.35% for industrial premises, 18.34% for commercial services and office areas, 11.39% for public areas, 8.47% for construction sites and 5.50% for health and medical facilities, and the median FAT shares were 26.30%, 19.72%, 18.17%, 7.85% and 3.27% for public areas, construction sites, industrial premises, agricultural areas and commercial services and office areas. Under the reported-total denominator the 2024 paired differences were +13.25 points for public areas, +9.02 for construction sites and −16.41 for industrial premises (Table 4). The count-weighted paired differences in 2024 were +17.34 points for public areas, +8.30 for construction sites and −12.90 for industrial premises; in 2014 they were +19.95, +8.16 and −17.42 points. Country-year data for all 341 cells are given in Table S1. Country shares were dispersed around the weighted aggregate (Table S3; Figure 5). In 2024 the median absolute deviation of country shares from the count-weighted aggregate was 5.9 percentage points for FAT public areas, 6.0 for construction sites and 8.2 for industrial premises (count-weighted absolute deviation 6.4, 4.5 and 4.8 points; mean absolute deviation 8.8, 12.8 and 10.8 points), and 3.4, 4.9 and 8.6 points for the corresponding D_GE4 categories. In 2024 the country share exceeded the aggregate in 11 of 28 countries for FAT public areas, 16 for construction sites and 10 for industrial premises, while 13, 12 and 11 countries lay within 5 points of the aggregate; for D_GE4 the counts above the aggregate were 16, 10 and 15 of 28. The count-weighted aggregate weights countries by recorded accident counts and not by employment or population, so it describes the combined accident mix of the reporting countries rather than a per-worker risk. Figure 5 plots the 28 country-level D_GE4 and FAT shares for public areas, construction sites and industrial premises, ordered by the fatal share, against the count-weighted aggregate for each severity, with Wilson 95% interval whiskers for each country share (D_GE4 above the row line, FAT below the row line).

### 3.7 Small fatal counts and complete-report subsets

In the 2024 full valid FAT sample of 28 countries, 8 had a 13-category sum below 20 (CY, DK, EE, IE, IS, LU, MT, SI; 4 to 15 recorded fatal accidents) and 5 had a no-information share above 20% (DK, FI, HR, IE, IT); their exclusion left 17 countries in the restricted main FAT sample. In 2014, 6 of 26 countries had a 13-category sum below 20 (CY, DK, EE, LU, MT, NO), and the main FAT sample comprised 17 countries; for D_GE4 the main sample comprised 25 countries in 2024 and 23 in 2014 after excluding country-years with a no-information share above 20%. Random-effects pooling of the 2024 fatal shares on the logit scale and Dirichlet-multinomial shrinkage of the country shares are reported as sensitivity analyses in the Supplementary Material (Supplementary Table S8). Table S2 summarises the restricted main sample and the complete pairs; in 2024 the median D_GE4 shares in the clean_ge4 subset of 25 countries and in the 15 complete pairs were 39.1% and 42.5% for industrial premises, 13.2% and 11.3% for public areas, and 9.8% and 7.6% for construction sites, and the corresponding FAT medians in the clean_fat subset of 17 countries and in the 15 complete pairs were 22.5% and 22.5% for industrial premises, 29.6% and 29.6% for public areas, and 17.7% and 18.8% for construction sites. Correlations of the 13-category ranking between the restricted main sample and the full valid sample were 1.000 for D_GE4 and 0.972 for FAT, with a maximum absolute median difference of 1.11 and 3.76 percentage points. Within the 15 complete pairs, the 2024 FAT minus D_GE4 difference was +15.50 points for public areas (p = 0.0008), +10.40 for construction sites (p = 0.0022) and −19.33 for industrial premises (p = 0.0022); the 2014 values in the 17 complete pairs were +15.91, +8.25 and −18.71 points.

---

## 4. Discussion

This descriptive ecological analysis of Eurostat ESAW data for 29 European countries with valid data found that the working-environment composition of recorded occupational injuries differed markedly by severity. In 2024, in the restricted main sample, non-fatal accidents were concentrated in industrial premises (median 39.07% of the 13-category sum), commercial services and office areas (19.35%), public areas (13.21%) and construction sites (9.81%). Fatal accidents were concentrated in public areas (29.63%), industrial premises (22.50%), construction sites (17.72%) and agricultural areas (9.27%). Within the same country-year, the primary paired estimator (complete pairs, 15 pairs in 2024) showed that the fatal profile exceeded the non-fatal profile by 15.50 percentage points for public areas and 10.40 points for construction sites, and was 19.33 points lower for industrial premises; in the full valid sample (28 pairs), the corresponding differences were +13.95 points for public areas, +10.86 for construction sites and −16.70 for industrial premises. Between 2014 and 2024, no paired change was detected after Benjamini–Hochberg correction; the largest median changes were +1.08 points (95% CI 0.00 to 2.03) for D_GE4 health and medical facilities and +1.50 points (95% CI −2.05 to 10.23) for FAT construction sites.

The official EU-level description of accidents at work reports a similar ranking: in its 2023 EU aggregate, non-fatal accidents were concentrated in industrial premises (32.0%), commercial services and office areas (17.8%), public areas (10.2%) and construction sites (10.2%), and fatal accidents in public areas (25.0%), industrial premises (19.8%), construction sites (16.9%) and agricultural areas (10.6%) (Eurostat, 2025). The present country-level analysis extends that product by quantifying the median share across 25 non-fatal and 17 fatal countries in 2024, its dispersion, the paired contrast between fatal and non-fatal profiles within the same country-year, and changes between 2014 and 2024. The paired contrast was large and consistent: public areas and construction sites had higher shares among fatal than among non-fatal accidents in 14 of 15 complete paired country-years in 2024, while industrial premises had lower shares in 14 of 15. This contrast is a difference in case composition. Because these shares describe the composition within the 13 classified working-environment categories of recorded accidents and carry no employment denominator, they cannot be read as the risk of an accident in a given working environment per worker; the contrast describes how the mix of places differs between accidents of different severity. Country shares were dispersed around the count-weighted contributing-country aggregate. In the 2024 full valid sample the country median exceeded the weighted share by 2.10 points for D_GE4 industrial premises (37.95% vs 35.85%) and was 2.14 points below it for FAT public areas (27.14% vs 29.28%); the D_GE4 industrial premises share ranged from 0.00% to 55.75% and the FAT public-area share from 0.00% to 47.84%. The count-weighted paired differences (+17.34, +8.30 and −12.90 points for public areas, construction sites and industrial premises) agreed in sign and were similar in size to the full-sample median estimator A (+13.95, +10.86 and −16.70 points), so the country-level and count-weighted summaries describe the same ordering and a wide country distribution rather than a homogeneous contributing-country profile. The paired differences were also concordant across the sensitivity estimators: the full valid sample, the 20 pairs with a fatal 13-category sum of at least 20, the Dirichlet-shrunk shares and random-effects pooling gave the same direction and intervals excluding zero for the three primary contrasts.

The findings are consistent with single-country and sector studies. Studies of fatal and severe non-fatal accidents in industrial maintenance (Lind, 2008) and of the differential causation of fatal and non-fatal accidents (Salminen et al., 1992) report that fatal events involve different circumstances from non-fatal events, and single-country analyses describe fatal accidents in Spain (Fuentes-Bargues et al., 2023) and the Nordic countries (Gústafsson and Tómasson, 2011), as well as national accident statistics in Turkey (Çınar and Şensöğüt, 2023) and accidents in Slovak military forests (Allman et al., 2024). The fatal fall analysis in construction (Rafindadi et al., 2022) and the industry profile of work-related head injuries in Finland (Heimonen et al., 2023) show how severe events concentrate in particular places and sectors. The present analysis differs in covering all 13 available categories, both severity categories and 31 countries within one harmonised framework. Public areas and construction sites carry a higher share among fatal than non-fatal accidents, and agricultural areas also show a consistent excess among fatal accidents; this pattern is consistent with the severity of events occurring in public spaces and in construction and agricultural activities.

The contrast between fatal and non-fatal working-environment profiles must be read alongside measurement features of the source. The reliability and validity of ESAW variable coding have been questioned (Molinero-Ruiz et al., 2015), the information value and coding limits of official accident investigation reports have been described (Salguero-Caparrós et al., 2015), under-reporting of non-fatal injuries varies with employment conditions (Kreshpaj et al., 2021), and cross-country differences in accident rates have been related to economic and working conditions (Castaldo et al., 2023; Coelho, 2020). Previous analyses of Eurostat accident statistics have described overall counts and rates (Rađenović, 2023) and the association between national social and working conditions and fatal and non-fatal accidents (Coelho, 2017, 2020); the present study describes the place composition of those recorded accidents rather than their rates. National reporting systems differ in how the working environment is recorded and classified, and the no-information share was above 20% in some countries, particularly for fatal accidents. The direction and statistical significance of the primary differences were unchanged across the full valid sample, the two denominators, the 20-fatal-accident threshold and the exclusion of break-flagged country-years, but the magnitude of the fatal composition estimates depends on which countries and denominators are used. In a sensitivity analysis adjusting for sector composition in the full valid sample (Supplementary Table S9), the three differences remained in the same direction with intervals excluding zero (+15.78, +7.23 and −12.56 points), narrowing the construction-site difference from 10.86 to 7.23 points and the industrial-premises deficit from 16.70 to 12.56 points; the remaining contrast cannot be separated from sector-level differences in reporting or in within-sector composition. The standardised estimates are unstable: the largest country shifts occurred where one-digit sector counts are small (up to 19.49 points in Iceland for fatal construction sites and 15.08 points in Malta for fatal public areas), the sector-specific working-environment distributions are pooled across countries with large recorded accident counts, and the regression-adjusted fatal construction-site median differed between ordinary (26.59%) and count-weighted (23.06%) least squares.

The 2014 to 2024 change in composition was small. For non-fatal accidents, the largest median change was +1.08 points for health and medical facilities with 17 of 25 countries increasing, and for fatal accidents +1.50 points for construction sites with 15 of 25 countries increasing; neither change was detected after Benjamini–Hochberg correction (q = 0.2363 and q = 0.6269). The 2014 and 2024 paired differences had the same sign in 10 of 13 categories, with a high rank correlation (ρ = 0.962), and the order of the 13 categories was stable between the two years (ρ = 0.978 for both severity categories). Several explanations are possible and cannot be distinguished with these data: changes in reporting and coding practice, changes in the activity composition of the covered economy, the 2020 break in series, and genuine changes in the distribution of accident locations could each produce a shift of this size. The change should therefore be read as a change in the recorded composition rather than as evidence of a change in accident risk. A joint test of year indicators in the repeated-measures model (Supplementary Table S7) was significant for construction sites (p = 0.0073), reflecting variation in the annual country means (6.32 points in 2014 and 6.65 in 2016 against 14.04 in 2022) rather than the 2014-to-2024 paired change, which was not detected.

Completeness of the working-environment variable was lower than that of the industry variable in the same data source, particularly for fatal accidents. Across all valid country-years, the median D_GE4 coverage ratio was 99.28% and the no-information share 0.72%, whereas for FAT the median coverage ratio was 100.00% and the no-information share 0.00%, with 17.79% of FAT country-years exceeding 20% and a maximum of 87.88% (Norway). In 2024, six valid FAT countries had a reported fatal total below 20 and eight had a 13-category fatal sum below 20, and the country-level fatal total had a median of 42. The country median FAT public-area share was 29.63% in the restricted main sample of 17 countries, 27.14% in the full valid sample of 28 countries and 28.57% in the fixed 25-country panel; the 2024 paired differences were +15.50, +13.95 and +15.07 points for public areas and +10.40, +10.86 and +9.60 points for construction sites in the complete-pair main, full-sample and fat_ge20 samples. Wilson intervals show that several country-level shares are estimated from small fatal counts. The direction and statistical significance of the primary differences were unchanged across these subsets and across the two denominators, while the magnitude of the fatal composition estimates depends on which countries and denominators are included. In sensitivity analyses, methods allowing for repeated country-years (Supplementary Table S7), random-effects logit pooling and Dirichlet-multinomial shrinkage of country shares (Supplementary Table S8) and the further paired-difference estimators (Table S4) gave estimates of the same sign and order as the primary summary. The restricted main sample reproduced the ranking of the full valid sample, with a rank correlation of at least 0.972.

Several aspects of measurement limit what can be concluded. First, working-environment codes reflect national recording and classification practice, and the no-information category was not imputed. Second, a break-in-series flag was present in 36 paired country-years, almost all in 2020, and the 2020 row was reported separately because only one country-year remained unflagged. Third, the main analysis covers all economic activities combined (NACE total), so sector-level working-environment shares were not estimated; the sector-composition sensitivity used recorded accident counts rather than employment. Fourth, the counts have no employment denominator, and the count-weighted aggregate weights countries by recorded accident counts rather than by employment or population; shares therefore describe the composition of recorded accidents and not accident risk or incidence per worker. Fifth, the data are published annual aggregates with a small number of qualifying countries in some years, including 25 non-fatal and 17 fatal countries in the 2024 main sample (28 valid countries for each severity in the full valid sample) and 23 non-fatal and 17 fatal countries in the 2014 main sample (26 valid countries for each severity in the 2014 full valid sample). Sixth, the fatal and non-fatal definitions refer to death within one year and more than three calendar days of absence, respectively, so the two severity categories are not interchangeable measures of severity.

### Limitations

This is an ecological analysis of published aggregate statistics and cannot estimate individual-level risk, occupational exposure or causal effects of national policies. The working-environment classification is limited to 13 categories and the activity dimension to the all-industry total, and no age, sex or occupation dimension was analysed. Coverage of the working-environment variable was incomplete in a minority of country-years, the main analysis used the 13-category sum as denominator and restricted the main sample to country-years with a no-information share of at most 20% (and, for fatal accidents, at least 20 classified fatal accidents), and the full valid sample was analysed as a sensitivity analysis. No information on reporting-system quality, employment structure, self-employment coverage or accident mechanism was included. STROBE reporting was followed where applicable (von Elm et al., 2007). The main analysis used the all-industry total (nace_r2 = TOTAL), and the sector-composition sensitivity analysis used one-digit sector counts of recorded accidents rather than employment, with sector-specific working-environment distributions pooled across countries; it adjusts for sector mix only as reflected in recorded accident counts, some one-digit sector counts are small and the standardised estimates shift most in small-count countries, and it does not separate employment structure, reporting practice or within-sector composition, nor does it estimate sector-level shares. Several fatal shares rest on small counts; random-effects logit pooling and Dirichlet-multinomial shrinkage of the country shares were therefore examined as sensitivity analyses alongside the unweighted country median and the count-weighted aggregate and gave shares of the same order (Supplementary Table S8). For paired differences, the primary estimator was the median over the complete-pair main sample (15 pairs in 2024 and 17 in 2014); the full-sample median, the 20-pair fatal-count subset and the further sensitivity estimators are reported in Table 3 Panel B and Table S4.

### Conclusions

Across 29 European countries with valid data in 2014–2024, recorded non-fatal occupational injuries were concentrated in industrial premises, commercial services and office areas and public areas, whereas fatal accidents were concentrated in public areas, industrial premises, construction sites and agricultural areas. Within the same country-year, the fatal working-environment profile differed markedly from the non-fatal profile in the same direction across countries and years; in the complete-pair main sample of 15 country-years, the fatal excess was 15.50 points in public areas and 10.40 points in construction sites and the deficit 19.33 points in industrial premises (all 28 valid pairs: 13.95, 10.86 and −16.70 points). In a sensitivity analysis adjusting for sector composition (Supplementary Table S9), these differences remained in the same direction and the construction-site contrast was attenuated from 10.86 to 7.23 points. The composition changed little between 2014 and 2024. Comparisons of occupational accidents by working environment should report the no-information share, small fatal counts and break-in-series flags on which composition shares rest.

---

## DECLARATIONS

- **Ethics approval and consent to participate:** Not applicable. This study analysed publicly available aggregate country-year statistics from the Eurostat European Statistics on Accidents at Work (ESAW) database (indicator hsw_ph3_02); no individual-level records were accessed or linked, and no human participants were involved.
- **Consent for publication:** Not applicable (no individual-level data).
- **Availability of data and materials:** Eurostat ESAW data are available from https://ec.europa.eu/eurostat/databrowser/ (indicator hsw_ph3_02). The complete country-year supplementary table is provided as Table S1 (Eurostat_WorkEnv_Table_S1.docx and .pdf), and its column-by-column codebook as Table_S1_codebook.md. Derived datasets, analysis scripts, result files, figure source data and the supplementary table are available in the public repository https://github.com/wangchengxuanjunhui/eurostat-esaw-work-environment.
- **Competing interests:** The author declares no competing interests.
- **Funding:** This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.
- **Authors' contributions:** C.W. designed the study, acquired and analysed the data, drafted the manuscript and approved the final version.
- **Acknowledgements:** None.
- **Use of artificial intelligence or AI-assisted technologies:** An AI-based assistant was used for language editing and for drafting parts of the analysis code. All estimates were checked and verified by the author, who takes responsibility for the content.
- **Reporting guideline:** STROBE (von Elm et al., 2007); the completed STROBE checklist is provided as a supplementary file with this submission.

---

## References

Allman, M., Dudáková, Z., Jankovský, M., 2024. Occupational accidents in Slovak Military Forests and Estates: incidence, timing, and trends over 10 years. Frontiers in Public Health 12, 1369948. https://doi.org/10.3389/fpubh.2024.1369948

Castaldo, A., Germani, A.R., Marrocco, A., Forti, M., Salustri, A., 2023. Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Applied Economics 56, 2931–2946. https://doi.org/10.1080/00036846.2023.2203458

Çınar, I., Şensöğüt, C., 2023. Evaluation of occupational accidents' statistics in Turkey. International Journal of Economic and Environmental Geology 14(1), 1–5. https://doi.org/10.46660/ijeeg.v14i1.117

Coelho, D.A., 2017. European countries social and working conditions association with fatal and non-fatal occupational accidents. In: Advances in Safety Management and Human Factors. Springer International Publishing, pp. 86–98. https://doi.org/10.1007/978-3-319-60525-8_10

Coelho, D.A., 2020. Social, cultural and working conditions determinants of fatal and non-fatal occupational accidents in Europe. Sigurnost 62(3). https://doi.org/10.31306/s.62.3.5

European Commission, Eurostat, 2013. European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. https://doi.org/10.2785/40882

Eurostat, 2022. Accidents at work by sex, age, severity, NACE Rev. 2 activity and working environment (hsw_ph3_02) [online database]. Data updated 21 October 2026; accessed 24 December 2026. https://doi.org/10.2908/HSW_PH3_02

Eurostat, 2025. Accidents at work - statistics on causes and circumstances. Statistics Explained. https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Accidents_at_work_-_statistics_on_causes_and_circumstances (accessed 24 December 2026).

Fuentes-Bargues, J.L., Sánchez-Lite, A., González-Gaya, C., Artacho-Ramírez, M.A., 2023. Descriptive analysis and a proposal for a predictive model of fatal occupational accidents in Spain. Heliyon 9, e22219. https://doi.org/10.1016/j.heliyon.2023.e22219

Gústafsson, L., Tómasson, K., 2011. Fatal occupational accidents in the Nordic countries 2003–2008. TemaNord. Nordic Council of Ministers. https://doi.org/10.6027/tn2011-501

Heimonen, A., Nousiainen, K., Lassila, H., Kaukiainen, A., 2023. Work-related head injury and industry sectors in Finland: causes and circumstances. International Archives of Occupational and Environmental Health 96, 577–586. https://doi.org/10.1007/s00420-022-01950-9

Kreshpaj, B., Bodin, T., Wegman, D.H., Matilla-Santander, N., Burström, B., Kjellberg, K., Davis, L.K., Hemmingsson, T., Jönsson, J., Håkansta, C., Orellana, C., 2021. Under-reporting of non-fatal occupational injuries among precarious and non-precarious workers in Sweden. Occupational and Environmental Medicine 79, 3–9. https://doi.org/10.1136/oemed-2021-107856

Lind, S., 2008. Types and sources of fatal and severe non-fatal accidents in industrial maintenance. International Journal of Industrial Ergonomics 38, 927–933. https://doi.org/10.1016/j.ergon.2008.03.002

Molinero-Ruiz, E., Pitarque, S., Fondevila-McDonald, Y., Martín-Bustamante, M., 2015. How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. Safety Science 79, 72–79. https://doi.org/10.1016/j.ssci.2015.05.005

Purola, L., Kavola, H., Vuola, J., 2022. Occupational burn injuries in Finland 2011–2015. Injury Epidemiology 9(1). https://doi.org/10.1186/s40621-022-00387-5

Rađenović, T., 2023. Analysis of the accidents at work in the European Union. Facta Universitatis, Series: Working and Living Environmental Protection, 157. https://doi.org/10.22190/fuwlep2303157r

Rafindadi, A.D., Napiah, M., Othman, I., Mikić, M., Haruna, A., Alarifi, H., Al-Ashmori, Y.Y., 2022. Analysis of the causes and preventive measures of fatal fall-related accidents in the construction industry. Ain Shams Engineering Journal 13(4), 101712. https://doi.org/10.1016/j.asej.2022.101712

Salguero-Caparrós, F., Suárez-Cebador, M., Rubio-Romero, J.C., 2015. Analysis of investigation reports on occupational accidents. Safety Science 72, 329–336. https://doi.org/10.1016/j.ssci.2014.10.005

Salminen, S., Saari, J., Saarela, K.L., Räsänen, T., 1992. Fatal and non-fatal occupational accidents: identical versus differential causation. Safety Science 15(2), 109–118. https://doi.org/10.1016/0925-7535(92)90011-N

Takala, J., Hämäläinen, P., Sauni, R., Nygård, C.H., Gagliardi, D., Neupane, S., 2023. Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scandinavian Journal of Work, Environment & Health 50, 73–82. https://doi.org/10.5271/sjweh.4132

von Elm, E., Altman, D.G., Egger, M., Pocock, S.J., Gøtzsche, P.C., Vandenbroucke, J.P., 2007. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. The Lancet 370, 1453–1457. https://doi.org/10.1016/S0140-6736(07)61602-X

---

## Tables

### Table 1. Sample construction, completeness of the working-environment variable and data quality, Eurostat ESAW hsw_ph3_02, 31 countries, 2014–2024

| Item | Value |
|---|---|
| Potential country-years (31 countries × 11 years) | 341 |
| Valid D_GE4 country-years (total > 0 and 13-category sum > 0) | 298 (29 countries; 2024: 28 countries) |
| Valid FAT country-years (total > 0 and 13-category sum > 0) | 298 (29 countries; 2024: 28 countries) |
| 2014 full valid sample (sensitivity) | D_GE4 26 countries; FAT 26 countries |
| 2024 full valid sample (sensitivity) | D_GE4 28 countries; FAT 28 countries |
| 2024 restricted main sample (primary) | clean_ge4 25 countries; clean_fat 17 countries; complete pairs 15 |
| 2014 restricted main sample (primary) | clean_ge4 23 countries; clean_fat 17 countries; complete pairs 17 |
| Countries valid in both 2014 and 2024 | 25 |
| D_GE4 coverage ratio (13-category sum / TOTAL), median (Q1–Q3) | 99.28% (95.42–99.94) |
| D_GE4 coverage ratio ≥ 0.95 | 75.84% of valid country-years |
| FAT coverage ratio (13-category sum / TOTAL), median (Q1–Q3) | 100.00% (90.62–100.00) |
| FAT coverage ratio ≥ 0.95 | 69.46% of valid country-years |
| No-information share, D_GE4 median (Q3); country-years > 20% | 0.72% (4.54%); 10.74% |
| No-information share, FAT median (Q3); maximum; country-years > 20% | 0.00% (9.25%); 87.88%; 17.79% |
| Residual share (TOTAL minus 13-category sum minus NINFO) ≤ 20% | 100% of valid country-years in both severity categories (median 0%) |
| Paired country-years with break-in-series flag (b) | 36 (2017: 3; 2019: 1; 2020: 29; 2022: 1; 2023: 2) |
| 2024 FAT count across 28 valid countries, median (minimum; maximum) | 42 (4; 830) fatal accidents |
| 2024 countries with reported fatal total <10 / <20 / <30 | 4 / 6 / 11 |
| 2024 countries with fatal 13-category sum <10 / <20 / <30 | 5 / 8 / 14 |
| 2024 countries with no-information share > 20% | D_GE4: DK, FR, NO; FAT: DK, FI, HR, IE, IT |

Coverage ratio = 13-category sum divided by the severity-specific total count. Valid country-years = total count reported and 13-category sum > 0. Complete-report subset = valid country-years with no-information share ≤ 20%; for FAT, additionally at least 20 fatal accidents. Complete pairs = country-years in which both severity categories met the complete-report criteria. Belgium and Sweden had a 13-category sum of zero throughout; the United Kingdom had no data from 2020 onward. Fatal count thresholds use the reported fatal total unless the row refers to the 13-category fatal sum; the two denominators differ because some fatal records carry no working-environment code (for example in Denmark and Ireland).

### Table 2. Working-environment composition in 2024, restricted main sample (13-category sum denominator)
**Panel A. Median percentage share (Q1–Q3) and 95% bootstrap CI (restricted main sample: D_GE4 n = 25, FAT n = 17)**

| Working environment | D_GE4 main (n = 25) | FAT main (n = 17) |
|---|---|---|
| IND Industrial premises | 39.07% (31.15–44.26), CI 31.42–42.56 | 22.50% (14.81–26.27), CI 14.81–26.27 |
| SERV Commercial services and office areas | 19.35% (15.94–20.56), CI 16.17–19.59 | 4.55% (1.94–5.56), CI 1.94–5.56 |
| PUB Public areas | 13.21% (10.77–17.59), CI 11.05–17.58 | 29.63% (24.40–32.50), CI 24.40–32.50 |
| CON Construction sites | 9.81% (6.67–13.29), CI 6.77–13.16 | 17.72% (14.06–23.20), CI 14.06–23.20 |
| HLTH Health and medical facilities | 5.77% (4.05–7.28), CI 4.84–7.06 | 0.00% (0.00–0.25), CI 0.00–0.25 |
| AGR Agricultural, forestry and fishery areas | 3.25% (2.17–4.54), CI 2.36–4.50 | 9.27% (7.50–14.81), CI 7.50–14.81 |
| HOM_IN Residential areas | 2.61% (1.63–3.38), CI 1.68–3.05 | 1.85% (0.00–2.50), CI 0.00–2.50 |
| SPRT Sports facilities | 0.77% (0.61–1.95), CI 0.63–1.78 | 0.00% (0.00–0.40), CI 0.00–0.40 |
| WTR Water or water-related locations | 0.47% (0.10–0.69), CI 0.12–0.66 | 1.20% (0.00–2.00), CI 0.00–2.00 |
| OTH Other locations not elsewhere classified | 0.32% (0.00–1.90), CI 0.02–0.78 | 0.00% (0.00–0.27), CI 0.00–0.27 |
| AIR Air or high altitude | 0.24% (0.11–0.39), CI 0.15–0.34 | 2.40% (0.00–4.55), CI 0.00–4.55 |
| UNDGRD Underground locations | 0.10% (0.06–0.30), CI 0.07–0.21 | 0.00% (0.00–0.83), CI 0.00–0.83 |
| HPR High-pressure environments | 0.00% (0.00–0.01), CI 0.00–0.00 | 0.00% (0.00–0.00), CI 0.00–0.00 |


**Panel B. Rank order under the main denominator and median share under the reported-total denominator (full valid sample, n = 28; sensitivity)**

| Working environment | D_GE4 rank | D_GE4 median, reported total | FAT rank | FAT median, reported total |
|---|---|---|---|---|
| IND | 1 | 34.35% | 2 | 18.17% |
| SERV | 2 | 18.34% | 5 | 3.27% |
| PUB | 3 | 11.39% | 1 | 26.30% |
| CON | 4 | 8.47% | 3 | 19.72% |
| HLTH | 5 | 5.50% | 8 | 0.00% |
| AGR | 6 | 3.13% | 4 | 7.85% |
| HOM_IN | 7 | 2.58% | 6 | 0.41% |
| SPRT | 8 | 0.73% | 9 | 0.00% |
| WTR | 9 | 0.42% | 11 | 0.00% |
| OTH | 10 | 0.33% | 13 | 0.00% |
| AIR | 11 | 0.22% | 7 | 0.42% |
| UNDGRD | 12 | 0.08% | 10 | 0.00% |
| HPR | 13 | 0.00% | 12 | 0.00% |

Rank order of the 13 categories under the main 13-category denominator (rank 1 = highest median share), with the median share under the official reported-total denominator; Panel B uses the full valid sample of 28 countries. Spearman ρ between main-denominator and reported-total rank orders: 1.000 (D_GE4), 0.988 (FAT). Main sample = valid country-years with a no-information share at most 20% (D_GE4) and, for FAT, additionally a 13-category fatal sum of at least 20. In the full valid sample of 28 countries (sensitivity), the median D_GE4 shares were 37.95% for industrial premises, 19.28% for commercial services and office areas, 13.83% for public areas and 9.82% for construction sites, and the median FAT shares were 27.14%, 21.52% and 21.49% for public areas, industrial premises and construction sites; rank correlation with the restricted main sample 1.000 (D_GE4) and 0.972 (FAT).

### Table 3. Within-country-year difference between FAT and D_GE4 shares (percentage points), 2024 and 2014 main samples and pooled full valid sample (13-category sum denominator)

| Working environment | 2024 main (n = 15): median (Q1–Q3), +/−, CI | 2024 p (q) | 2024 perm p | 2014 main (n = 17): median (Q1–Q3), +/−, CI | 2014 p (q) | 2014 perm p | Pooled full valid sample (n = 298): median (Q1–Q3), CI |
|---|---|---|---|---|---|---|---|
| PUB Public areas | +15.50 (12.04–18.18), 14/1, 12.04–18.18 | 0.0008 (0.0033) | 0.0078 | +15.91 (11.05–23.88), 16/1, 11.05–23.88 | 0.0004 (0.0013) | 0.0039 | +15.28 (6.03–21.74), 11.05–17.44 |
| CON Construction sites | +10.40 (2.72–15.71), 13/2, 2.72–18.78 | 0.0022 (0.0048) | 0.0078 | +8.25 (5.96–11.19), 14/3, 5.96–11.19 | 0.0026 (0.0048) | 0.0215 | +9.00 (3.08–14.75), 7.15–11.17 |
| IND Industrial premises | -19.33 (-28.81–-9.73), 1/14, -28.81 to -9.15 | 0.0022 (0.0048) | 0.0078 | -18.71 (-25.34–-9.80), 1/16, -25.34 to -9.80 | 0.0014 (0.0030) | 0.0215 | −17.69 (−25.11 to −8.06), −20.70 to −12.77 |
| AGR Agricultural, forestry and fishery areas | +7.71 (4.28–9.62), 14/1, 4.66–11.08 | 0.0008 (0.0033) | 0.0078 | +5.47 (2.32–10.61), 16/1, 2.32–10.61 | 0.0004 (0.0013) | 0.0039 | +3.84 (0.00–9.19), 2.32–5.50 |
| SERV Commercial services and office areas | -14.23 (-16.56–-11.91), 0/15, -16.56 to -11.75 | 0.0007 (0.0033) | 0.0078 | -14.24 (-18.07–-13.01), 0/17, -18.07 to -13.01 | 0.0003 (0.0013) | 0.0039 | −13.49 (−17.67 to −10.32), −14.83 to −12.47 |
| HLTH Health and medical facilities | -5.17 (-6.71–-4.05), 0/14, -6.31 to -4.05 | 0.0010 (0.0033) | 0.0078 | -4.36 (-6.54–-2.96), 0/16, -6.54 to -2.96 | 0.0004 (0.0013) | 0.0039 | −5.16 (−7.56 to −3.16), −6.11 to −3.79 |
| HOM_IN Residential areas | -1.08 (-1.63–-0.42), 3/12, -1.63 to -0.29 | 0.1118 (0.1453) | 0.1094 | -0.70 (-1.18–0.09), 6/11, -1.18 to 0.09 | 0.0191 (0.0310) | 0.0039 | −1.15 (−2.32 to −0.35), −1.80 to −0.98 |
| SPRT Sports facilities | -0.63 (-1.09–-0.16), 3/11, -1.09 to 0.00 | 0.1240 (0.1465) | 0.1094 | -0.82 (-1.92–-0.69), 1/16, -1.92 to -0.69 | 0.0005 (0.0013) | 0.0039 | −0.68 (−1.31 to −0.17), −0.88 to −0.46 |
| WTR Water or water-related locations | +0.96 (-0.14–1.44), 9/6, -0.06 to 1.49 | 0.0268 (0.0387) | 0.0078 | +0.17 (-0.08–3.31), 9/7, -0.08 to 3.31 | 0.0494 (0.0642) | 0.0654 | +0.10 (−0.14 to 2.58), −0.05 to 0.94 |
| AIR Air or high altitude | +2.29 (-0.25–3.76), 10/5, -0.10 to 4.45 | 0.0106 (0.0197) | 0.0078 | +0.76 (-0.22–4.53), 10/7, -0.22 to 4.53 | 0.0395 (0.0571) | 0.0039 | +0.01 (−0.20 to 2.40), −0.07 to 1.29 |
| UNDGRD Underground locations | +0.00 (-0.13–0.75), 6/7, -0.13 to 0.94 | 0.4216 (0.4216) | 1.0000 | -0.02 (-0.13–0.77), 6/10, -0.13 to 0.77 | 0.8361 (0.8361) | 0.6072 | −0.02 (−0.12 to 0.18), −0.06 to 0.00 |
| HPR High-pressure environments | +0.00 (-0.01–0.00), 1/7, -0.01 to 0.00 | 0.1609 (0.1743) | 1.0000 | +0.00 (-0.02–0.00), 2/8, -0.02 to 0.00 | 0.3329 (0.3606) | 1.0000 | 0.00 (−0.01 to 0.00), −0.00 to 0.00 |
| OTH Other locations not elsewhere classified | -0.35 (-0.69–-0.02), 1/11, -0.69 to 0.00 | 0.0229 (0.0372) | 0.0391 | -0.11 (-0.82–0.00), 3/12, -0.82 to 0.00 | 0.0691 (0.0817) | 0.1460 | −0.06 (−0.49 to 0.00), −0.27 to 0.00 |

+ / − = number of country pairs with a higher / lower FAT share; 2024 main n = 15 complete pairs, 2014 main n = 17 complete pairs, pooled full valid sample n = 298 pairs (country-mean tests for pooled, q based on country-mean Wilcoxon p). p = Wilcoxon signed-rank test (normal approximation with tie correction); perm p = exact two-sided paired sign-flip permutation p for the median difference (all 2^15 = 32,768 sign assignments in 2024 and 2^17 = 131,072 in 2014); q = Benjamini–Hochberg value within the 13 categories; CI = bootstrap 95% confidence interval for the median difference. Main samples are complete pairs meeting the restricted main-sample criteria (no-information share at most 20% for both severity categories and, for FAT, a 13-category fatal sum of at least 20). Panel B reports the primary complete-pair estimator alongside the full-sample (A) and 20-pair fatal-count (B1) sensitivity estimators for the three primary outcomes.

**Panel B. Primary complete-pair estimator and sensitivity estimators A and B1 for the three primary outcomes (percentage points)**

| Outcome | Year | Main: complete pairs (95% CI) | A: full valid sample (95% CI) | B1: fatal 13-category sum ≥ 20, 20 pairs (95% CI) |
|---|---|---|---|---|
| P1 Public areas | 2024 | +15.50 (12.04–18.18) | +13.95 (10.69–17.61) | +15.07 (12.37–19.33) |
| P2 Construction sites | 2024 | +10.40 (2.72–18.78) | +10.86 (5.28–15.56) | +9.60 (5.26–15.09) |
| P3 Industrial premises | 2024 | −19.33 (−28.81 to −9.15) | −16.70 (−20.57 to −9.44) | −18.03 (−22.12 to −9.73) |
| P1 Public areas | 2014 | +15.91 (11.05–23.88) | +17.60 (12.99–24.28) | +17.36 (12.66–23.21) |
| P2 Construction sites | 2014 | +8.25 (5.96–11.19) | +8.22 (5.78–9.84) | +8.34 (6.71–9.88) |
| P3 Industrial premises | 2014 | −18.71 (−25.34 to −9.80) | −19.81 (−25.34 to −13.59) | −18.63 (−23.88 to −11.19) |

Main = complete pairs meeting the restricted main-sample criteria (15 pairs in 2024, 17 pairs in 2014); A = all valid pairs (28 pairs in 2024, 26 in 2014); B1 = pairs with a fatal 13-category sum of at least 20 (20 pairs in both years). A and B1 are sensitivity estimators. The reported-total subset (reported fatal total ≥ 20, 22 pairs), Dirichlet-shrunk median and random-effects pooled sensitivity estimators are reported in Table S4.

### Table 4. Sensitivity analyses of the primary paired differences and of the 2014 to 2024 changes (percentage points)

| Analysis | n | PUB FAT−D_GE4 | CON FAT−D_GE4 | IND FAT−D_GE4 | p (PUB / CON / IND) |
|---|---|---|---|---|---|
| 2024 full valid sample (A), 13-category denominator | 28 | +13.95 | +10.86 | −16.70 | 0.0003 / 0.0002 / 0.0003 |
| 2024 reported-total denominator | 28 | +13.25 | +9.02 | −16.41 | <0.0001 / 0.0002 / <0.0001 |
| 2024 complete pairs (primary) | 15 | +15.50 | +10.40 | −19.33 | 0.0008 / 0.0022 / 0.0022 |
| 2024 FAT ≥ 20 (reported fatal total) | 22 | +15.07 | +9.60 | −16.70 | 0.0001 / 0.0007 / 0.0024 |
| 2024 count-weighted mean | 28 | +17.34 | +8.30 | −12.90 | — |
| 2014 full valid sample (A), 13-category denominator | 26 | +17.60 | +8.22 | −19.81 | 0.0001 / 0.0188 / 0.0001 |
| 2014 reported-total denominator | 26 | +15.73 | +7.03 | −18.59 | <0.0001 / <0.0001 / <0.0001 |
| 2014 complete pairs (primary) | 17 | +15.91 | +8.25 | −18.71 | 0.0004 / 0.0026 / 0.0014 |
| 2014 FAT ≥ 20 (reported fatal total) | 22 | +17.36 | +8.22 | −18.63 | 0.0001 / 0.0203 / 0.0003 |
| Pooled full valid sample, break flags excluded | 264 | +15.33 | +9.10 | −18.04 | — |
| 2020 only (all break-flagged) | 28 | +10.86 | +7.04 | −14.80 | — |
| 2014→2024 D_GE4 IND change | 25 | — | — | −0.53 | 0.4751 (Wilcoxon) |
| 2014→2024 FAT CON change | 25 | — | +1.50 | — | 0.0814 (Wilcoxon) |
| 2024 sector-composition adjusted | 28 | +15.78 | +7.23 | −12.56 | — |
| 2014 sector-composition adjusted | 26 | +18.18 | +8.54 | −15.89 | — |

Count-weighted values are means with the fatal total as weight. Complete-pair rows are the primary estimates; full valid sample rows are sensitivity analyses; 2024 values are medians from Table 3. 2014–2024 changes are from the 25 countries valid in both years. Sector-composition adjusted values are medians of indirectly standardised shares; bootstrap 95% CIs are given in Supplementary Table S9. The FAT ≥ 20 rows apply the threshold to the reported fatal total (22 pairs); the B1 estimator in Table 3 Panel B applies the threshold to the fatal 13-category sum (20 pairs).

### Table 5. Count-weighted contributing-country aggregate shares and unweighted country medians, 2024 and 2014 (full valid sample, sensitivity; 13-category sum denominator; %)

| Working environment | 2024 D_GE4 weighted | 2024 D_GE4 median | 2024 FAT weighted | 2024 FAT median | 2014 D_GE4 weighted | 2014 D_GE4 median | 2014 FAT weighted | 2014 FAT median |
|---|---|---|---|---|---|---|---|---|
| IND Industrial premises | 35.85 | 37.95 | 23.26 | 21.52 | 35.27 | 37.06 | 19.98 | 19.46 |
| CON Construction sites | 11.92 | 9.82 | 18.98 | 21.49 | 11.13 | 9.48 | 18.71 | 18.63 |
| AGR Agricultural, forestry and fishery areas | 5.69 | 3.13 | 10.82 | 9.09 | 4.42 | 4.23 | 11.34 | 8.22 |
| SERV Commercial services and office areas | 20.35 | 19.28 | 8.12 | 3.90 | 21.11 | 17.41 | 5.16 | 3.77 |
| HLTH Health and medical facilities | 7.00 | 5.83 | 1.02 | 0.00 | 8.87 | 4.42 | 0.56 | 0.00 |
| PUB Public areas | 11.84 | 13.83 | 29.28 | 27.14 | 12.30 | 13.10 | 33.65 | 34.75 |
| HOM_IN Residential areas | 3.22 | 2.61 | 2.76 | 0.62 | 2.67 | 2.26 | 1.68 | 1.17 |
| SPRT Sports facilities | 1.75 | 0.87 | 0.39 | 0.00 | 1.89 | 0.85 | 0.31 | 0.00 |
| AIR Air or high altitude | 0.40 | 0.26 | 2.07 | 0.47 | 0.58 | 0.36 | 2.98 | 0.42 |
| UNDGRD Underground locations | 0.18 | 0.09 | 0.99 | 0.00 | 0.23 | 0.10 | 1.43 | 0.00 |
| WTR Water or water-related locations | 0.28 | 0.49 | 1.51 | 0.00 | 0.34 | 0.27 | 2.86 | 0.37 |
| HPR High-pressure environments | 0.02 | 0.00 | 0.10 | 0.00 | 0.02 | 0.00 | 0.12 | 0.00 |
| OTH Other locations not elsewhere classified | 1.49 | 0.33 | 0.69 | 0.00 | 1.19 | 0.33 | 1.21 | 0.00 |

n = 28 countries in 2024 and 26 in 2014 for both severity categories (full valid sample, sensitivity). Weighted = count-weighted aggregate: category counts summed across countries divided by the 13-category sums summed across countries, so that countries contribute in proportion to their recorded accident counts of the relevant severity; the denominator is the 13-category sum and not the reported total. Median = unweighted country median; pooled medians over 2014–2024 are in Supplementary Table S5. Weighted sums over the 13 categories equal 100% by construction.

### Table 6. Country-level 2024 shares of the focus working-environment categories with Wilson 95% intervals, fatal counts and no-information share (full valid sample, sensitivity; 28 countries, 13-category sum denominator)

**Panel A. Fatal accidents (FAT)**

| Country | Fatal accidents, reported total | Fatal accidents, 13-category sum | No-information share (%) | PUB % (95% CI) | CON % (95% CI) | IND % (95% CI) |
|---|---|---|---|---|---|---|
| AT | 103 | 103 | 0.0 | 20.4 (13.7–29.2) | 14.6 (9.0–22.6) | 9.7 (5.4–17.0) |
| BG | 80 | 80 | 0.0 | 32.5 (23.2–43.4) | 28.7 (20.0–39.5) | 22.5 (14.7–32.8) |
| CH | 54 | 54 | 0.0 | 29.6 (19.1–42.8) | 25.9 (16.1–38.9) | 14.8 (7.7–26.6) |
| CY† | 5 | 5 | 0.0 | 40.0 (11.8–76.9) | 20.0 (3.6–62.4) | 0.0 (0.0–43.4) |
| CZ | 70 | 64 | 8.6 | 31.2 (21.2–43.4) | 14.1 (7.6–24.6) | 21.9 (13.5–33.4) |
| DE | 361 | 361 | 0.0 | 32.1 (27.5–37.1) | 16.3 (12.9–20.5) | 19.7 (15.9–24.1) |
| DK† | 32 | 15 | 53.1 | 26.7 (10.9–52.0) | 73.3 (48.0–89.1) | 0.0 (0.0–20.4) |
| EE† | 14 | 14 | 0.0 | 28.6 (11.7–54.6) | 35.7 (16.3–61.2) | 28.6 (11.7–54.6) |
| EL | 55 | 54 | 1.8 | 24.1 (14.6–36.9) | 33.3 (22.2–46.6) | 14.8 (7.7–26.6) |
| ES | 402 | 399 | 0.7 | 30.8 (26.5–35.5) | 18.8 (15.3–22.9) | 31.1 (26.7–35.8) |
| FI | 36 | 28 | 22.2 | 17.9 (7.9–35.6) | 25.0 (12.7–43.4) | 21.4 (10.2–39.5) |
| FR | 830 | 750 | 9.6 | 22.7 (19.8–25.8) | 15.2 (12.8–17.9) | 26.3 (23.2–29.5) |
| HR | 48 | 22 | 54.2 | 18.2 (7.3–38.5) | 22.7 (10.1–43.4) | 13.6 (4.7–33.3) |
| HU | 79 | 79 | 0.0 | 36.7 (26.9–47.7) | 17.7 (10.9–27.6) | 24.1 (16.0–34.5) |
| IE† | 29 | 4 | 86.2 | 25.0 (4.6–69.9) | 0.0 (0.0–49.0) | 75.0 (30.1–95.4) |
| IS† | 5 | 5 | 0.0 | 0.0 (0.0–43.4) | 80.0 (37.6–96.4) | 20.0 (3.6–62.4) |
| IT | 482 | 324 | 32.8 | 47.8 (42.5–53.3) | 15.1 (11.6–19.4) | 21.6 (17.5–26.4) |
| LT | 31 | 31 | 0.0 | 29.0 (16.1–46.6) | 12.9 (5.1–28.9) | 51.6 (34.8–68.0) |
| LU† | 4 | 4 | 0.0 | 25.0 (4.6–69.9) | 25.0 (4.6–69.9) | 25.0 (4.6–69.9) |
| LV | 25 | 25 | 0.0 | 40.0 (23.4–59.3) | 8.0 (2.2–25.0) | 32.0 (17.2–51.6) |
| MT† | 4 | 4 | 0.0 | 0.0 (0.0–49.0) | 75.0 (30.1–95.4) | 0.0 (0.0–49.0) |
| NL | 26 | 25 | 0.0 | 12.0 (4.2–30.0) | 8.0 (2.2–25.0) | 40.0 (23.4–59.3) |
| NO | 25 | 22 | 12.0 | 45.5 (26.9–65.3) | 13.6 (4.7–33.3) | 0.0 (0.0–14.9) |
| PL | 250 | 250 | 0.0 | 24.4 (19.5–30.1) | 23.2 (18.4–28.8) | 23.2 (18.4–28.8) |
| PT | 120 | 120 | 0.0 | 25.0 (18.1–33.4) | 30.8 (23.3–39.6) | 13.3 (8.4–20.6) |
| RO | 163 | 163 | 0.0 | 27.6 (21.3–34.9) | 20.2 (14.8–27.1) | 23.3 (17.5–30.4) |
| SI† | 13 | 13 | 0.0 | 15.4 (4.3–42.2) | 46.2 (23.2–70.9) | 15.4 (4.3–42.2) |
| SK | 25 | 22 | 12.0 | 45.5 (26.9–65.3) | 22.7 (10.1–43.4) | 9.1 (2.5–27.8) |

**Panel B. Non-fatal accidents with more than three days of absence (D_GE4)**

| Country | Non-fatal accidents, 13-category sum | No-information share (%) | PUB % (95% CI) | CON % (95% CI) | IND % (95% CI) |
|---|---|---|---|---|---|
| AT | 55824 | 0.4 | 11.1 (10.8–11.3) | 20.0 (19.6–20.3) | 38.5 (38.1–38.9) |
| BG | 2263 | 0.0 | 19.8 (18.2–21.5) | 7.6 (6.6–8.8) | 41.1 (39.1–43.1) |
| CH | 99261 | 0.0 | 17.6 (17.4–17.8) | 26.1 (25.8–26.4) | 24.0 (23.7–24.2) |
| CY | 1316 | 0.3 | 14.4 (12.6–16.4) | 19.1 (17.1–21.4) | 21.1 (19.0–23.4) |
| CZ | 34822 | 2.9 | 10.8 (10.5–11.1) | 3.7 (3.5–3.9) | 52.0 (51.5–52.5) |
| DE | 757272 | 0.5 | 11.3 (11.3–11.4) | 13.6 (13.5–13.7) | 39.7 (39.6–39.8) |
| DK | 11528 | 79.5 | 18.6 (17.9–19.3) | 59.8 (58.9–60.7) | 0.0 (0.0–0.0) |
| EE | 5111 | 0.2 | 15.6 (14.6–16.6) | 6.8 (6.1–7.5) | 40.4 (39.1–41.8) |
| EL | 5166 | 2.0 | 24.9 (23.8–26.1) | 7.9 (7.2–8.7) | 24.5 (23.4–25.7) |
| ES | 471410 | 1.0 | 13.2 (13.1–13.3) | 10.0 (9.9–10.1) | 37.4 (37.3–37.5) |
| FI | 28625 | 10.3 | 12.2 (11.8–12.6) | 13.3 (12.9–13.7) | 31.2 (30.6–31.7) |
| FR | 440868 | 26.9 | 8.0 (8.0–8.1) | 9.9 (9.9–10.0) | 26.8 (26.7–26.9) |
| HR | 7734 | 2.2 | 18.3 (17.5–19.2) | 7.3 (6.7–7.9) | 33.2 (32.2–34.3) |
| HU | 26176 | 0.0 | 21.2 (20.7–21.7) | 3.0 (2.8–3.2) | 48.3 (47.7–48.9) |
| IE | 18056 | 18.0 | 2.1 (1.9–2.3) | 12.9 (12.4–13.4) | 31.4 (30.7–32.1) |
| IS | 1459 | 0.0 | 22.4 (20.3–24.6) | 13.2 (11.5–15.0) | 29.0 (26.7–31.4) |
| IT | 214780 | 18.3 | 17.6 (17.4–17.7) | 9.8 (9.7–10.0) | 39.1 (38.9–39.3) |
| LT | 3225 | 0.3 | 10.9 (9.8–12.0) | 6.7 (5.9–7.6) | 55.8 (54.0–57.5) |
| LU | 5836 | 0.2 | 11.5 (10.7–12.4) | 33.8 (32.6–35.1) | 27.1 (26.0–28.3) |
| LV | 2291 | 0.0 | 15.6 (14.2–17.1) | 6.3 (5.4–7.4) | 44.3 (42.2–46.3) |
| MT | 1437 | 4.1 | 18.8 (16.9–20.9) | 11.5 (9.9–13.2) | 32.8 (30.4–35.2) |
| NL | 82651 | 3.0 | 9.6 (9.4–9.8) | 2.9 (2.8–3.1) | 24.1 (23.9–24.4) |
| NO | 3187 | 83.1 | 15.7 (14.5–17.0) | 4.8 (4.1–5.6) | 15.9 (14.7–17.3) |
| PL | 65517 | 0.0 | 10.0 (9.7–10.2) | 4.4 (4.3–4.6) | 42.5 (42.1–42.9) |
| PT | 108275 | 14.9 | 8.8 (8.6–9.0) | 15.1 (14.9–15.3) | 42.6 (42.3–42.9) |
| RO | 3751 | 0.3 | 14.7 (13.6–15.8) | 8.9 (8.1–9.9) | 51.6 (50.0–53.2) |
| SI | 13858 | 0.1 | 10.0 (9.5–10.5) | 9.8 (9.3–10.3) | 45.4 (44.6–46.3) |
| SK | 8110 | 0.3 | 10.5 (9.9–11.2) | 3.8 (3.4–4.3) | 53.7 (52.6–54.7) |

Note. Shares are percentages of the 13-category sum of the country (classified working-environment categories, main denominator). The 95% interval is the Wilson score interval for the country share on the 13-category sum. It describes binomial count uncertainty at the given denominator and does not cover reporting coverage, classification error or the no-information share. No-information share = accidents with unknown working environment (NINFO) divided by all reported accidents (TOTAL). Fatal accidents, reported total = all reported fatal accidents (TOTAL in Eurostat ESAW hsw_ph3_02). Fatal accidents, 13-category sum = fatal accidents with a classified working environment. † FAT 13-category sum below 20 accidents (8 countries: CY, DK, EE, IE, IS, LU, MT, SI). The reported fatal total is below 20 in 6 countries (CY, EE, IS, LU, MT, SI). Countries are listed alphabetically. Country-level 2024 shares for all 13 working-environment categories in both severity categories, with Wilson 95% intervals, are reported in Table S10. Source: Eurostat ESAW hsw_ph3_02, unit NR, sex TOTAL, age TOTAL, NACE Rev. 2 TOTAL, extracted 2026-12-24. Denmark (reported total 32, 13-category sum 15, no-information share 53.1%) and Ireland (reported total 29, 13-category sum 4, no-information share 86.2%) are the two countries whose 13-category sum is below 20 while the reported total is not; their fatal shares rest on 15 and 4 classified accidents.

### Table 7. Country-level 2024 shares of the eight leading working-environment categories with Wilson 95% intervals and denominators (full valid sample, sensitivity; 28 countries, 13-category sum denominator)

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

Note. Each cell gives the country share as a percentage of the 13-category sum (main denominator) with its Wilson 95% interval in parentheses. Reported total = all reported accidents (TOTAL); 13-cat sum = accidents with a classified working-environment category; No-information share = accidents with no working-environment information (NINFO) divided by TOTAL. Countries are listed alphabetically and the same 28 countries appear in both panels. The eight categories are the eight leading working-environment categories by their 2024 median share across both severity categories (IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT); the remaining five categories (WTR, OTH, AIR, UNDGRD and HPR) for both severities, with Wilson 95% intervals, are reported in Table S10, and the three focus categories with fatal counts are listed in Table 6. † Fatal 13-category sum below 20 accidents (8 countries: CY, DK, EE, IE, IS, LU, MT, SI). Source: Eurostat ESAW hsw_ph3_02, unit NR, sex TOTAL, age TOTAL, NACE Rev. 2 TOTAL, extracted 2026-12-24.

---

## Figure legends

**Figure 1.** Sample construction flow of country-years, Eurostat ESAW hsw_ph3_02, 31 countries, 2014–2024. The 341 country-year grid (31 countries × 11 years) was restricted to valid country-years (total > 0 and 13-category sum > 0; 298 each for D_GE4 and FAT), the restricted main sample (no-information share ≤ 20%; for FAT also ≥ 20 classified fatal accidents) and complete pairs; the 2024 FAT ≥ 20 branch (22 countries) is shown. Belgium and Sweden had a 13-category sum of zero throughout, and the United Kingdom had no data from 2020 onward.

**Figure 2.** Working-environment composition in 2024 (full valid sample, sensitivity; 28 countries; 13-category sum denominator). Median percentage shares with interquartile ranges and bootstrap 95% confidence intervals for the 13 categories, shown separately for non-fatal accidents with more than three days of absence (D_GE4) and fatal accidents (FAT).

**Figure 3.** Annual median shares of the leading working-environment categories, 2014–2024 (13-category sum denominator, break-flagged country-years excluded). D_GE4: industrial premises, commercial services and office areas, public areas and construction sites. FAT: public areas, construction sites, industrial premises and agricultural areas. 2020 is shown separately because 27 of 28 valid country-years carried a break-in-series flag; the values for 2020 are not connected to the series.

**Figure 4.** Within-country-year difference between FAT and D_GE4 working-environment shares (percentage points): 2024 (28 valid pairs, sensitivity) and the pooled full valid sample (298 pairs, 29 countries). Median differences with bootstrap 95% confidence intervals for the 13 categories; P1 (public areas), P2 (construction sites) and P3 (industrial premises) are marked.

**Figure 5.** Country-level shares of the three focus working-environment categories in 2024 (full valid sample, sensitivity; 28 countries; 13-category sum denominator). Each row is one country, ordered by the fatal share within each panel. Open blue circles show D_GE4 shares and filled orange circles show FAT shares for the same country-year, joined by a grey line. Horizontal whiskers show Wilson 95% intervals for each country share (D_GE4 above the row line, FAT below the row line). Dashed vertical lines mark the count-weighted aggregate share for each severity (blue for D_GE4, orange for FAT). A: public areas (PUB). B: construction sites (CON). C: industrial premises (IND).

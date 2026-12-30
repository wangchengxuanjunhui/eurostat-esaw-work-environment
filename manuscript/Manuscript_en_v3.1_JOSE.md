> **JOSE Research Article, manuscript file (double-anonymized).** Corresponding author details, affiliations, ORCID, acknowledgements, competing-interest statement and the public repository URL are provided on the separate title page. Numbered NLM-style references; 6 tables; 5 figure legends; main text within the 8,000-word limit. Descriptive ecological analysis of published aggregate statistics; no causal claims.

# Working-environment composition of non-fatal and fatal occupational accidents in 29 European countries with valid data, 2014–2024: a cross-country measurement audit

---

## Abstract

**Purpose:** To describe the working-environment composition of recorded non-fatal and fatal occupational accidents in Europe and quantify its uncertainty and robustness.

**Materials and methods:** Eurostat ESAW data (hsw_ph3_02; all industries), 29 countries, 2014–2024. Shares used the 13-category sum denominator; country medians were primary, count-weighted aggregates secondary. Wilson and Newcombe 95% intervals quantified uncertainty; robustness covered a 30-setting threshold grid, leave-one-country-out, both denominators, Benjamini–Hochberg correction and official EU27 benchmarks.

**Results:** In 2024 (25 countries for non-fatal accidents with over three days of absence [D_GE4]; 17 for fatal [FAT]; 15 complete pairs), median D_GE4 shares were 39.07% for industrial premises, 19.35% for commercial services and office areas, 13.21% for public areas and 9.81% for construction sites; median FAT shares were 29.63% for public areas, 22.50% for industrial premises and 17.72% for construction sites. Within complete pairs, FAT exceeded D_GE4 by 15.50 points in public areas and 10.40 in construction sites and was 19.33 lower in industrial premises (all q < 0.01). No change was detected between 2014 and 2024 (post hoc minimum detectable change 2.63 and 4.80 points).

**Conclusions:** Fatal and non-fatal recorded accidents differ in working-environment composition within country-years. Comparisons should report no-information shares, small fatal counts and break-in-series flags.

**Keywords:** Occupational accidents; Working environment; Severity; Eurostat; ESAW; Measurement audit; Europe

---

## 1. Introduction

Occupational injuries remain a substantial component of the global burden of work-related disease and death. Global estimates for 2019 attributed 2.9 million deaths to work, including 0.32 million from occupational injuries [1]. Information on where accidents occur is directly relevant to prevention, inspection and safety management, yet comparable cross-country descriptions of how recorded occupational accidents are distributed across the physical places where they happen are scarce.

National accident statistics in Europe are collected under the European Statistics on Accidents at Work (ESAW) framework, which records non-fatal accidents with more than three calendar days of absence and fatal accidents, and codes the working environment, that is the physical place where the accident occurred, alongside the workplace, the deviation, the contact mode, the body part injured and the type of injury [2]. Eurostat publishes the aggregate table hsw_ph3_02 on accidents at work by working environment and severity for 31 countries from 2014 onward, covering all economic activities (NACE Rev. 2 total) [3]. The working-environment variable distinguishes 12 place categories, from industrial premises and construction sites to public areas and underground locations, plus other and unknown categories; it is distinct from the workstation variable (whether the worker was at a fixed or mobile workstation), from the deviation that preceded the accident, from the contact mode and from the type of injury.

The official Eurostat news release on accidents at work reports a working-environment composition for the European Union aggregate in 2023 and for five selected activity sectors [4]; it does not describe the country-level distribution of working-environment shares, the dispersion between countries, the paired contrast between fatal and non-fatal profiles within the same country-year, or changes over time at the country level. Analyses of European Union accident statistics have described overall counts, rates and their cross-country variation [5], the social and working conditions associated with fatal and non-fatal accidents [6,7], the macro-level drivers of cross-country heterogeneity [8], and the reliability and validity of ESAW variable coding [9], under-reporting of non-fatal injuries [10] and the information value of official accident investigation reports [11]. Evidence from outside Europe shows that the prevalence of occupational injuries can be similar among formal and informal workers while the socio-economic consequences fall more heavily on informal workers and their families [12].

Evidence on the physical circumstances of occupational accidents also comes from single-country and sector studies. Studies have compared fatal and non-fatal accidents in industrial maintenance [13] and their differential causation [14], described fatal occupational accidents in Spain [15] and in the Nordic countries [16], evaluated Turkish accident statistics [17], described accidents in Slovak military forests [18], analysed fatal fall-related accidents in the construction industry [19], and profiled work-related head injuries by industry in Finland [20] and occupational burn injuries in Finland [21]. Studies from Turkey examined the working environments of 3,517 fatal construction accidents, of which 51% occurred in building construction and 41.6% of deaths involved falls from height [22], and the risk factors of 1,028 non-fatal accidents in Turkish shipyards, where inadequate safety equipment and non-compliance with occupational safety procedures were the most common [23]. In scrap-based steelmaking plants in India, fatal accidents accounted for around 13% of recorded accidents, lost-time injuries accounted for around 85% of non-fatal accidents, and non-fatal and fatal accidents decreased by 78% and 45% between 2017 and 2022 [24]. These studies report place and circumstance patterns in particular countries or sectors, and we did not identify a cross-country description of the working-environment composition of recorded fatal and non-fatal accidents across all 13 available categories in Europe.

The present study describes the working-environment composition of recorded occupational accidents in 29 European countries with valid data during 2014–2024 and audits the measurement on which cross-country comparisons of that composition rest. It asked: (i) what share of recorded non-fatal and fatal accidents occurred in each of the 13 working-environment categories in 2024; (ii) how the composition changed between 2014 and 2024 within countries; (iii) whether the fatal and non-fatal working-environment profiles differed within the same country-year; (iv) how uncertain the country-level shares and paired differences are; and (v) how the composition and the paired contrast were sensitive to the choice of denominator, completeness thresholds, small fatal counts, break-in-series flags, single countries, multiple-testing correction and external benchmark values. The analysis is descriptive and ecological, and it is written for occupational safety practice: it identifies where the recorded fatal accident mix is concentrated and which measurement features should be reported alongside working-environment comparisons.

---

## 2. Materials and methods

### 2.1 Data source and indicators

The analysis used published aggregate statistics from Eurostat, the statistical office of the European Union: the dataset `hsw_ph3_02`, "Accidents at work by sex, age, severity, NACE Rev. 2 activity and working environment" (DOI 10.2908/HSW_PH3_02), last updated on 21 October 2026 [3]. Definitions and recording rules follow the ESAW summary methodology [2]. Data were retrieved from the Eurostat dissemination API (JSON-stat 2.0 format) on 24 December 2026, for 31 two-letter country codes: AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK. Aggregate codes were excluded.

The query used counts in `unit = NR`, with `nace_r2 = TOTAL`, `sex = T` and `age = TOTAL`, for the years 2014–2024. The main analysis used the all-industry total (`nace_r2 = TOTAL`) because the study questions concern the overall working-environment composition of recorded accidents across all economic activities; one-digit sector counts were retrieved only for the sector-composition adjustment sensitivity analysis (Section 2.5; Supplementary Table S9), and no employment-structure adjustment was applied. The working-environment dimension has 15 codes: 12 place categories, other locations not elsewhere classified (OTH), total (TOTAL) and no information (NINFO). The 13 analysed categories were industrial premises (IND), construction sites (CON), agricultural, forestry and fishery areas (AGR), commercial services and office areas (SERV), health and medical facilities (HLTH), public areas (PUB), residential areas (HOM_IN), sports facilities (SPRT), air or high altitude (AIR), underground locations (UNDGRD), water or water-related locations (WTR), high-pressure environments (HPR) and other locations not elsewhere classified (OTH). Two severity categories were analysed: non-fatal accidents with more than three calendar days of absence (D_GE4) and fatal accidents (FAT).

For each category $c$ among the 13 categories, the main share was calculated with the 13-category sum as the denominator:

$$\text{Share}_{c} = \frac{N_{c}}{\sum_{k=1}^{13} N_{k}}$$

An alternative share used the official reported total as the denominator:

$$\text{Share}^{TOTAL}_{c} = \frac{N_{c}}{\text{TOTAL}}$$

Secondary indicators were the no-information share (NINFO divided by TOTAL), the coverage ratio (13-category sum divided by TOTAL), the residual share (one minus the coverage ratio minus the no-information share) and the within-country-year difference between the FAT share and the D_GE4 share for each category. Unless stated otherwise, shares describe the composition within the 13 classified working-environment categories of recorded accidents of the relevant severity and are not percentages of all reported accidents; shares under the reported-total denominator are reported separately.

### 2.2 Sample construction and definitions

A country-year was considered valid for calculating composition shares when its reported total was greater than zero and its 13-category sum was greater than zero. The rule was applied separately to D_GE4 and FAT; both categories yielded the same 298 valid country-years in 29 countries. The main sample comprised valid country-years meeting the complete-report criteria: `clean_ge4` required a no-information share of at most 0.20, and `clean_fat` required a no-information share of at most 0.20 and a fatal 13-category sum of at least 20. Thresholds of 20 on the fatal 13-category sum or on the reported fatal total selected the identical clean_fat set in all 341 country-years (17 countries in 2024), because Denmark and Ireland, the only countries with a reported fatal total of at least 20 but a 13-category sum below 20, already exceeded the no-information limit; the reported-fatal-total ≥ 20 subset (22 countries in 2024) is reported as a separate sensitivity analysis (Table 4). Country-years in which both severity categories met these criteria were termed complete pairs and formed the main sample for paired contrasts. All valid country-years meeting the basic validity criteria alone constituted the full valid sample and were analysed as sensitivity analyses.

The dataset covered 2014–2024. The years 2014 and 2024 were selected for the paired within-country change because neither year carried a break-in-series flag; 2020, in which most country-years carried a break-in-series flag, was reported separately, and all other flagged country-years were retained in the main sample and examined in sensitivity analyses. Belgium and Sweden had a 13-category sum of zero throughout and did not enter the valid sample. The full valid sample is therefore an unbalanced country-year sample: a country contributes to a given year when its reported total and 13-category sum are both positive, so the 2014 and 2024 samples cover different country sets (26 and 28 countries, 25 valid in both years). The primary 2014 to 2024 change analysis uses a restricted complete-report paired panel of countries meeting the complete-report criteria in both years (D_GE4 n = 22; FAT n = 13); a fixed panel of the 25 countries valid in both years is analysed as a sensitivity analysis. Coverage ratios above 100% (maximum 1.04 for FAT in the Netherlands in 2021 and 1.000004 for D_GE4 in the United Kingdom in 2016, displayed as 1.00) reflect rounding or coding discrepancies and were retained as published, not truncated; the residual share was therefore negative by construction and retained unchanged. Supplementary Table S1 provides the complete country-year table (341 country-years; counts, shares with Wilson intervals, coverage and no-information share) with a column-by-column codebook, and Supplementary Table S19 lists sample membership flags and the two restricted change-panel flags (Figure 1).

### 2.3 Composition summary, paired contrasts and sensitivity estimators

Composition shares were summarised across countries by the median and quartiles (Q1 and Q3, using the same index-based quartile method throughout), together with the number of country-years contributing (n). Percentile 95% confidence intervals (CIs) for medians and median differences were obtained by a nonparametric bootstrap that resampled countries with replacement within year (2,000 replicates, seed 20261224); the same replicates were used across severity categories.

Paired differences were tested with the Wilcoxon signed-rank test (normal approximation with tie correction), a paired sign-flip permutation test (20,000 random sign assignments, seeds 20261224 and 20261225, or exact enumeration of all sign assignments for the complete-pair main samples) and the sign test, all two-sided; for pooled paired differences the unit of testing was the country mean. The primary outcomes were the 2024 within-country-year FAT minus D_GE4 difference in the share of public areas (P1), construction sites (P2) and industrial premises (P3); the secondary outcomes were the 2014 repeat of P1 to P3 (S1), the 2014 to 2024 within-country change in the D_GE4 industrial premises share (S2) and the 2014 to 2024 change in the FAT construction site share (S3). All other category-level tests were exploratory, with Benjamini–Hochberg q values calculated within the 13 categories; because the 13 category shares sum to 100% within a country-year, the paired differences sum to zero and are negatively dependent, so these q values are descriptive and Holm- and Bonferroni-adjusted p values are reported alongside (Supplementary Table S25). One summary was primary for composition: the unweighted country median in the restricted main sample with the 13-category sum as denominator. For paired differences, one estimator was primary: the median difference in the complete-pair main sample (15 pairs in 2024 and 17 in 2014) (Table 3 Panel B). Sensitivity analyses were the full valid sample, the subset with a fatal 13-category sum of at least 20 (20 pairs), the count-weighted aggregate, the reported-total denominator and further estimators defined in the Supplementary Material.

For the two secondary changes, S2 and S3, the minimum detectable change of the 2014 to 2024 paired change was evaluated under a normal design model for the paired differences with mean δ and standard deviation s equal to the observed standard deviation of the paired changes in the restricted complete-report paired panel (n = 22 for D_GE4 and n = 13 for FAT), two-sided α = 0.05 and 80% power. The minimum detectable change of the Wilcoxon signed-rank test was obtained by simulating the test 2,000 times (seed 20261226) over a grid of δ and solving for 80% power; the paired t formula and the exact two-sided sign test were computed as alternatives, and α = 0.05/13 (Bonferroni) was used as the family-wise reference for the 13 categories. The 90% bootstrap interval (2,000 country resamples, seed 20261224) is an observed uncertainty interval around the paired median change, with no equivalence interpretation.

Country shares were additionally pooled on the logit scale with random effects: a DerSimonian–Laird random-effects logit model with a Haldane 0.5 correction for zero cells, and a binomial-normal random-intercept logistic model fitted by maximum likelihood with 80-node adaptive Gauss–Hermite quadrature. Paired FAT versus D_GE4 contrasts were pooled as log odds ratios with a DerSimonian–Laird model on the within-country 2×2 tables (all four cells corrected with 0.5) and with a paired random-intercept logistic model that assumes a common odds ratio across countries; the DerSimonian–Laird log odds ratio was the primary random-effects contrast (Supplementary Table S15). A sector-composition adjustment (Supplementary Table S9) applied indirect standardisation for six broad sectors of recorded accidents and is not part of the primary analysis. Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.

### 2.4 Uncertainty of country-level shares and paired differences

Country-level shares were reported with Wilson score 95% intervals (z = 1.959963984540054) for the proportion x/n (13-category sum x, denominator n), as a binomial approximation; Supplementary Table S21 gives intervals for both years, both severities and all 13 categories. Within-country-year FAT minus D_GE4 differences were reported with the Newcombe method 10 hybrid score 95% interval, which combines the two Wilson intervals of the severity-specific shares and treats them as two proportions on the same 13-category denominator; the interval is a descriptive approximation and ignores dependence across the 13 categories (Supplementary Table S22). Bootstrap intervals for medians and median differences followed the frozen design (2,000 country resamples, seed 20261224) and were checked against five alternative seeds (20261230 to 20261234) to quantify Monte Carlo stability. Five reporting rules were adopted: R1, every country-level share is accompanied by its Wilson 95% interval; R2, cells with a category count below 5 are flagged `sparse_lt5`, reported for completeness only and not used for country ranking or narrative claims; R3, country-years with a fatal 13-category sum below 20 are flagged `low_count_year` and excluded from the restricted main FAT sample; R4, no primary suppression is applied to the public aggregate data and uncertainty is expressed through intervals and flags; and R5, no ranking inference is made, since overlapping Wilson intervals are not interpreted as differences and no significance test is attached to country order.

### 2.5 Robustness analyses and external validation

Six robustness families were examined as sensitivity checks and are not interpreted as new inferential tests. First, a coverage threshold grid crossed six no-information limits (0.05, 0.10, 0.15, 0.20, 0.25 and 0.30) with five minimum fatal 13-category sum thresholds (10, 15, 20, 25 and 30), giving 30 settings evaluated for 2014 and 2024 (Supplementary Table S23). Second, break-in-series flags were examined: the 2014 and 2024 main years carried no flag, and the pooled 2014–2024 paired country-years (298 pairs) were re-estimated with flagged country-years excluded (264 pairs), with 2020 excluded (270 pairs) and with both exclusions applied (263 pairs). Third, leave-one-country-out analyses recomputed medians for 2014 and 2024 composition, complete-pair differences and 2014 to 2024 changes after excluding each country in turn (Supplementary Table S24). Fourth, the 13-category sum and the official reported-total denominator were compared on the restricted main samples and complete pairs. Fifth, Benjamini–Hochberg q values were reported alongside Holm-adjusted and Bonferroni-adjusted p values for the four 13-category test families (Supplementary Table S25). Sixth, external validation used two independent Eurostat products: the Eurostat news release "25% of fatal work accidents happened in public areas" (2 December 2025; 2023 data, reported-total denominator), which publishes percentages for the EU aggregate and for selected sectors, and the separate ESAW table `hsw_mi08`, which provides official EU27 totals for 2023 and 2024. Published percentages were compared with values recomputed from `hsw_ph3_02` at the same denominator scale, with tolerances set to the 21 October 2026 revision of 2023 fatal counts (0.05 points non-fatal, 0.25 fatal; 0.05 and 0.75 for sectors). The 13-category rank order was also compared with the official EU27 2024 aggregate (Supplementary Table S17) and threshold-grid medians. All external comparisons are descriptive (Supplementary Table S20).

### 2.6 Study size, bias and missing data

All country-years with a valid working-environment distribution were included; no a priori sample size or power calculation was performed, and minimum detectable changes for the two secondary changes were computed post hoc. In 2024, the restricted main sample included 25 countries for D_GE4 and 17 for FAT (full valid sample: 28 and 28). Potential sources of bias include differences between national reporting systems in recording and classifying the working environment, no-information proportions, break-in-series flags, small fatal counts, changes in reporting practice, self-employment coverage, and ecological confounding by national employment structure and activity composition. Missing values were not imputed. The study is reported in line with the STROBE statement [25]. Reporting follows pre-specified claim-strength rules: composition differences are described as composition differences, not causes, place effects or per-worker risks; non-detection is reported with the minimum detectable change and not read as equivalence; practical implications refer to practice and reporting content, not the effectiveness of any measure; magnitudes are given as ranges across specifications where direction is stable.

---

---

## 3. Results

### 3.1 Sample coverage and data quality

The country-year matrix contained 31 countries × 11 years = 341 potential country-years. A valid working-environment distribution was present in 298 country-years for D_GE4 and 298 for FAT, in 29 countries each; the United Kingdom had no data from 2020 onward. The 2024 full valid sample comprised 28 countries for D_GE4 and 28 for FAT, and 2014 comprised 26 for each severity (Belgium and Sweden had a 13-category sum of zero throughout). The same 25 countries were valid in both 2014 and 2024; of them, 22 met clean_ge4 and 13 met clean_fat in both years and formed the primary 2014 to 2024 change panel. The restricted main sample comprised 25 countries for D_GE4 and 17 for FAT in 2024 (15 complete pairs), and 23, 17 and 17 countries in 2014. The country-year table is Supplementary Table S1 (341 rows) and the membership flags are Supplementary Table S19.

Table 1 summarises coverage and data quality. For D_GE4, the coverage ratio (13-category sum divided by TOTAL) had a median of 99.28% (Q1 95.42%; Q3 99.94%) and was at least 0.95 in 75.84% of valid country-years; the no-information share had a median of 0.72% (Q3 4.54%) and exceeded 20% in 10.74% of valid country-years. For FAT, the median coverage ratio was 100.00% (Q1 90.62%; Q3 100.00%) and coverage was at least 0.95 in 69.46% of valid country-years; the no-information share had a median of 0.00% (Q3 9.25%) and exceeded 20% in 17.79% of valid country-years (maximum 87.88%). The residual share had a median of 0% and was at most 20% in all valid country-years for both severity categories.

A break-in-series flag was present in 36 country-years in 2014–2024, concentrated in 2020 (29); 3 were flagged in 2017, 1 in 2019, 1 in 2022 and 2 in 2023. Of the 298 valid paired country-years, 34 were flagged (27 in 2020, 7 in other years); BE and SE in 2020 were flagged outside that sample. Neither 2014 nor 2024 carried any flag. Across the 28 valid countries for FAT in 2024, the country-level fatal total had a median of 42 accidents (range 4 to 830); fewer than 20 fatal accidents were recorded in six countries on the reported total and in eight on the 13-category fatal sum (CY, DK, EE, IE, IS, LU, MT, SI). A no-information share above 20% was present in three countries for D_GE4 (DK, FR, NO) and in five for FAT (DK, FI, HR, IE, IT).

### 3.2 Working-environment composition in 2024

Table 2 shows the 2024 cross-section for the restricted main sample. All shares are percentages of the 13 classified working-environment categories and not population- or employment-based risks. In the main D_GE4 sample of 25 countries, the largest median shares were industrial premises (IND) at 39.07% (Q1 31.15%; Q3 44.26%; bootstrap 95% CI 31.42–42.56), commercial services and office areas (SERV) at 19.35% (15.94–20.56; CI 16.17–19.59), public areas (PUB) at 13.21% (10.77–17.59; CI 11.05–17.58), construction sites (CON) at 9.81% (6.67–13.29; CI 6.77–13.16) and health and medical facilities (HLTH) at 5.77% (4.05–7.28; CI 4.84–7.06). Agricultural areas (AGR) accounted for 3.25% (2.17–4.54; CI 2.36–4.50) and residential areas (HOM_IN) for 2.61% (1.63–3.38; CI 1.68–3.05). The remaining six categories each had a median share at or below 0.77%: sports facilities 0.77%, water-related locations 0.47%, other locations 0.32%, air or high altitude 0.24%, underground locations 0.10% and high-pressure environments 0.00%.

For fatal accidents in the restricted main sample of 17 countries, the largest median shares were public areas (PUB) at 29.63% (Q1 24.40%; Q3 32.50%; bootstrap 95% CI 24.40–32.50), industrial premises (IND) at 22.50% (14.81–26.27; CI 14.81–26.27), construction sites (CON) at 17.72% (14.06–23.20; CI 14.06–23.20) and agricultural areas (AGR) at 9.27% (7.50–14.81; CI 7.50–14.81), followed by commercial services and office areas (SERV) at 4.55% (1.94–5.56; CI 1.94–5.56) and air or high altitude at 2.40% (0.00–4.55). Residential areas accounted for 1.85% (0.00–2.50) and water-related locations for 1.20% (0.00–2.00); the remaining five categories each had a median share of 0.00%.

In the full valid sample of 28 countries (sensitivity analysis), the median D_GE4 shares were 37.95% for industrial premises, 19.28% for commercial services and office areas, 13.83% for public areas and 9.82% for construction sites, and the median FAT shares were 27.14% for public areas, 21.52% for industrial premises and 21.49% for construction sites; the rank correlation between the restricted main sample and the full valid sample was 1.000 for D_GE4 and 0.972 for FAT, with a maximum absolute median difference of 1.11 and 3.76 percentage points from unrounded medians (Figure 2). Country-level 2024 shares with Wilson 95% intervals are in Table 6 and Supplementary Tables S10 and S13. With the official reported total as denominator in 2024, median D_GE4 shares were 34.35% (industrial premises), 18.34% (commercial services and office areas), 11.39% (public areas) and 8.47% (construction sites), and median FAT shares were 26.30% (public areas), 19.72% (construction sites), 18.17% (industrial premises), 7.85% (agricultural areas) and 3.27% (commercial services and office areas); the 13-category rank order was identical under the two denominators for D_GE4 (Spearman ρ = 1.000) and nearly identical for FAT (ρ = 0.988). The 2024 EU27 aggregate on the same 13-category sum denominator had shares of 36.38% (industrial premises), 20.40% (commercial services and office areas), 11.59% (public areas) and 11.34% (construction sites) for non-fatal accidents, and 29.20% (public areas), 23.59% (industrial premises), 18.79% (construction sites) and 10.78% (agricultural areas) for fatal accidents (Supplementary Table S17 Panel A).

### 3.3 2014 composition, pooled composition and annual medians

In the 2014 restricted main sample (23 countries for D_GE4; 17 for FAT), the median D_GE4 shares were 39.63% for industrial premises, 18.24% for commercial services and office areas, 13.24% for public areas, 8.56% for construction sites, 4.36% for health and medical facilities and 4.26% for agricultural areas; the median FAT shares were 31.71% for public areas, 21.28% for industrial premises, 17.49% for construction sites, 10.62% for agricultural areas and 3.31% for commercial services and office areas. In the 2014 full valid sample of 26 countries, the median D_GE4 shares were 37.06%, 17.41%, 13.10%, 9.48%, 4.42% and 4.23% for the same six categories, and the median FAT shares were 34.75% for public areas, 19.46% for industrial premises and 18.63% for construction sites. The 13-category rank correlation between 2014 and 2024 was 0.978 for both severity categories, with the same three leading categories in both years.

Table S5 shows the pooled composition of the full valid sample over 2014–2024. Across 298 D_GE4 country-years in 29 countries, the median shares were 37.40% for industrial premises (Q1 26.36%; Q3 46.01%; CI 29.61–43.23), 16.78% for commercial services and office areas (CI 15.17–19.01), 12.81% for public areas (CI 11.16–16.30), 9.64% for construction sites (CI 7.63–12.53) and 5.37% for health and medical facilities (CI 4.05–6.80). Across 298 FAT country-years, the median shares were 28.15% for public areas (CI 25.00–31.43), 21.18% for industrial premises (CI 18.12–23.15), 19.54% for construction sites (CI 17.17–22.14), 7.87% for agricultural areas (CI 6.12–10.13) and 2.70% for commercial services and office areas (CI 1.85–3.85). Table S6 reports the 2014 and 2024 median shares for the leading categories with break-flagged country-years excluded, and the annual series is shown in Figure 3; for D_GE4, the median industrial premises share was 37.06% in 2014 (n = 26) and 37.95% in 2024 (n = 28), with intermediate values between 35.16% and 40.28%. In 2020, 27 of 28 valid country-years carried a break-in-series flag, so the 2020 row is shown for completeness only and was not interpreted.

### 3.4 Fatal versus non-fatal working-environment profile within country-years

Table 3 shows the within-country-year difference between the FAT share and the D_GE4 share. In 2024, 15 country-years met the complete-report criteria for both severity categories and formed the primary paired sample. For the primary outcome P1, the FAT minus D_GE4 difference in the share of public areas was +15.50 percentage points (Q1 12.04; Q3 18.18; bootstrap 95% CI 12.04–18.18), with a higher FAT share in 14 of 15 pairs and a lower share in 1 (Wilcoxon p = 0.0008, BH q = 0.0033). For the primary outcome P2, the difference in the share of construction sites was +10.40 points (Q1 2.72; Q3 15.71; CI 2.72–18.78), with 13 of 15 pairs higher and 2 lower (Wilcoxon p = 0.0022, BH q = 0.0048). For the primary outcome P3, the difference in the share of industrial premises was −19.33 points (Q1 −28.81; Q3 −9.73; CI −28.81 to −9.15), with 1 of 15 pairs higher and 14 lower (Wilcoxon p = 0.0022, BH q = 0.0048). In the primary paired sample, the FAT share was also higher for agricultural areas (+7.71 points; 14 of 15 pairs; q = 0.0033) and lower for commercial services and office areas (−14.23; 0 of 15; q = 0.0033) and health and medical facilities (−5.17; 0 of 14; q = 0.0033); for residential areas the difference was −1.08 points (3 of 15 pairs higher and 12 lower), for sports facilities −0.63 (3 of 15 higher and 11 lower) and for other locations −0.35 (1 of 15 higher and 11 lower; q = 0.0372). For air or high altitude the median difference was +2.29 points (10 of 15 pairs; p = 0.0106, q = 0.0197), for water-related locations +0.96 points (9 of 15; p = 0.0268, q = 0.0387), and for underground locations and high-pressure environments 0.00 points.

The 2014 complete-pair comparison (17 pairs) showed the same direction: +15.91 points for public areas (16 of 17 pairs higher; q = 0.0013), +8.25 for construction sites (14 of 17; q = 0.0048), +5.47 for agricultural areas (16 of 17; q = 0.0013), −18.71 for industrial premises (1 of 17; q = 0.0030), −14.24 for commercial services and office areas (0 of 17; q = 0.0013) and −4.36 for health and medical facilities (0 of 16). In the 2014 full valid sample of 26 pairs the corresponding differences were +17.60, +8.22 and −19.81 points. Sensitivity estimators for the 2024 contrast were the full valid sample (28 pairs: +13.95, +10.86 and −16.70 points; all q = 0.0006 in the 13-category Benjamini–Hochberg family) and the 20 pairs with a fatal 13-category sum of at least 20 (+15.07, +9.60 and −18.03 points) (Table 3 Panel B; Table 4). The pooled full valid sample of 298 pairs gave +15.28 (CI 11.05–17.44; q = 0.0002), +9.00 (CI 7.15–11.17; q = 0.0006) and −17.69 (CI −20.70 to −12.77; q < 0.0001) points for public areas, construction sites and industrial premises, and +3.84, −13.49 and −5.16 points (all q < 0.0001) for agricultural areas, commercial services and office areas and health and medical facilities (Figure 4). Random-effects pooling gave OR 2.69 (95% CI 2.25 to 3.22; I² 59.4%), 2.86 (1.94 to 4.21; I² 89.6%) and 0.42 (0.32 to 0.56; I² 81.5%) for the same three categories (Supplementary Table S15).

### 3.5 Changes between 2014 and 2024

Table 4 shows the 2014 to 2024 paired within-country change for the restricted complete-report paired panel (D_GE4 n = 22; FAT n = 13). For D_GE4, the secondary outcome S2, the change in the industrial premises share, was −0.26 percentage points (Q1 −2.87; Q3 2.75; bootstrap 95% CI −2.51 to 2.05), with 11 countries increasing and 11 decreasing (Wilcoxon p = 0.7332, BH q = 0.8519). The largest positive D_GE4 changes were +1.12 points for health and medical facilities (16 countries increasing; p = 0.0457, q = 0.1989), +0.87 for commercial services and office areas and +0.43 for residential areas (p = 0.0309, q = 0.1989). For FAT, the secondary outcome S3, the change in the construction site share, was +0.25 points (Q1 −4.95; Q3 4.15; CI −4.95 to 4.15), with 7 countries increasing and 6 decreasing (Wilcoxon p = 0.9165, BH q = 0.9165); public areas changed by −1.25 points and industrial premises by −2.29 points. Between 2014 and 2024 no paired change was detected after Benjamini–Hochberg correction (all q ≥ 0.05): the median change ranged from −0.55 to +1.12 percentage points for D_GE4 and from −2.29 to +3.31 points for FAT, with the largest changes for D_GE4 health and medical facilities (+1.12; CI 0.17 to 1.90) and FAT agricultural areas (+3.31; CI −1.46 to 6.56); the intervals of both secondary outcomes included zero.

In the normal design model with the restricted complete-report paired panel, the minimum detectable change at 80% power (two-sided α = 0.05, Wilcoxon signed-rank test) was 2.63 percentage points for S2 (n = 22) and 4.80 points for S3 (n = 13), rising to 3.91 and 8.06 points under the Bonferroni correction across the 13 categories; the paired t formula gave 2.47 and 4.30 points and the exact sign test 9.60 and 11.74 points (Supplementary Table S18). The 90% bootstrap intervals of the paired median changes were −2.14 to 1.34 points for S2 and −4.95 to 4.15 points for S3; for S3 the 90% and 95% bootstrap percentile endpoints coincided. The observed median changes (−0.26 and +0.25 points) therefore indicate that no change was detected, not that the composition was unchanged or equivalent to zero. In the 25-country fixed panel, the corresponding sensitivity estimates were −0.53 points for S2 (minimum detectable change 2.42 points) and +1.50 points for S3 (7.24 points).

### 3.6 Sensitivity analyses of paired differences

Paired differences remained in the same direction across sensitivity analyses (Table 4). Relative to the primary estimates, the reported-total denominator gave +13.25, +9.02 and −16.41 points, the subset with a reported fatal total of at least 20 (22 pairs) +15.07, +9.60 and −16.70 points, and excluding all break-flagged country-years (264 pooled pairs) +15.33, +9.09 and −18.04 points. In 2020 (28 pairs, 27 break-flagged) the differences were +10.86, +7.04 and −14.80 points. After indirect standardisation for sector composition (Supplementary Table S9), the 2024 differences remained in the same direction with intervals excluding zero: +15.78 points for public areas (95% CI 11.44–19.30; 25 of 28 countries in the same direction), +7.23 for construction sites (5.76–13.71; 25 of 28) and −12.56 for industrial premises (−16.32 to −7.90; 26 of 28); the 2014 adjusted differences were +18.18, +8.54 and −15.89 points. The count-weighted aggregate of the full valid sample for 2024 gave D_GE4 shares of 35.85% for industrial premises, 20.35% for commercial services and office areas, 11.84% for public areas and 11.92% for construction sites, against country medians of 37.95%, 19.28%, 13.83% and 9.82%; for fatal accidents the count-weighted shares were 29.28% for public areas, 23.26% for industrial premises and 18.98% for construction sites, against medians of 27.14%, 21.52% and 21.49% (Table 5; Figure 5). The count-weighted paired differences in 2024 were +17.34, +8.30 and −12.90 points. In the 2024 full valid FAT sample of 28 countries, 8 had a 13-category sum below 20 (CY, DK, EE, IE, IS, LU, MT, SI) and 5 had a no-information share above 20% (DK, FI, HR, IE, IT), leaving 17 countries in the restricted main FAT sample; pooled random-effects logit shares of the 2024 fatal composition in the 17-country main sample were 28.86% for public areas, 20.12% for construction sites and 22.83% for industrial premises (Supplementary Table S15).

### 3.7 Uncertainty of country-level shares and paired differences

Country-level Wilson intervals differed markedly between the two severity categories (Supplementary Table S21, 1,404 rows). In the 2024 restricted main sample, the median width across countries for the six leading categories ranged from 0.57 to 1.66 percentage points for D_GE4 (AGR 0.57, HLTH 0.77, CON 0.98, PUB 1.00, SERV 1.31, IND 1.66); for FAT it ranged from 4.64 to 20.80 points (HLTH 4.64, SERV 9.28, AGR 13.32, CON 17.04, IND 18.05, PUB 20.80). Of 221 FAT country-category cells in the 2024 restricted main sample, 145 (65.6%) had a count below 5, compared with 45 of 325 (13.8%) for D_GE4; in the 2014 main FAT sample the median widths were 3.20 to 17.04 points. In the full valid sample of 28 countries in 2024, median FAT widths were 11.54 to 26.75 points and 274 of 364 FAT cells (75.3%) were below 5. Across all 1,404 country-category cells in 2014 and 2024, median widths were 11.03, 4.27, 5.18, 1.38, 1.19, 0.95 and 0.42 points for counts of 0 to 4, 5 to 9, 10 to 19, 20 to 49, 50 to 99, 100 to 499 and 500 or more.

Newcombe intervals for the within-country-year differences (Supplementary Table S22, 1,118 rows) were consistent with the primary paired estimates. In the 15 complete pairs in 2024, the single-country interval excluded zero in the direction of the median difference in 13 of 15 countries for public areas, 10 of 15 for industrial premises, 9 of 15 for construction sites, 11 of 15 for agricultural areas, 13 of 15 for commercial services and office areas and 6 of 15 for health and medical facilities; median widths were 20.82, 18.60 and 17.04 points for public areas, industrial premises and construction sites. In 2014 (17 pairs), the corresponding counts were 13, 11, 10, 10, 16 and 9 of 17. Repeating the bootstrap with five alternative seeds (20261230 to 20261234) shifted composition endpoint estimates by at most 0.60 points and paired median endpoints by at most 3.07 points (CON 3.07, PUB 2.30, AGR 1.46); paired median endpoints from 15 pairs therefore carry Monte Carlo noise of that order.

### 3.8 Robustness and external validation

Across the 30 threshold settings, the three primary paired differences kept their sign and statistical support (Wilcoxon p < 0.05 in 30 of 30 settings in both years): in 2024 the median P1 ranged from +12.97 to +15.50 points, P2 from +7.51 to +11.51 and P3 from −19.68 to −15.43; in 2014 the corresponding ranges were +13.16 to +17.47, +8.25 to +8.44 and −20.92 to −17.38 (Supplementary Table S23). The rank order of the 13 categories was stable across the grid (Spearman ρ 1.000 for D_GE4 and 0.978 to 1.000 for FAT in 2024; 0.984 to 1.000 and 0.926 to 1.000 in 2014).

The 2014 and 2024 main years carried no break-in-series flag, so flag exclusion was a no-operation check for those years; in the pooled 2014–2024 sample the six focus differences changed by at most 0.35 points when flagged country-years, 2020 or both were excluded, with all signs unchanged (Table 4). Leave-one-country-out produced maximum shifts of 0.69 points (2024) and 1.43 points (2014) in composition medians and 0.81 and 1.11 points in the P1 to P3 paired differences (Supplementary Table S24); the P1 to P3 signs were unchanged, while the non-detected changes S2 and S3 crossed zero after excluding single countries (S2 −0.53 to +0.02; S3 −0.54 to +0.85). Excluding the countries flagged as low-count for FAT reduced the D_GE4 sample from 25 to 18 countries in 2024 and from 23 to 19 in 2014 and shifted medians by up to 2.35 points (2024 CON −2.05, IND +1.33); the top three remained IND, SERV and PUB. Under the reported-total denominator the 13-category rank correlation with the main-denominator order (Spearman ρ) was 1.000 (D_GE4) and 0.988 (FAT) in 2024, and 0.995 (D_GE4) and 1.000 (FAT) in 2014, and the P1 to P3 signs were unchanged; in the 15 complete pairs the maximum difference between denominators was 1.10 points (2024 CON 10.40 vs 9.30), and for the full valid sample of 28 pairs the reported-total estimate was +9.02 (Table 4).

Benjamini–Hochberg correction retained all nine originally significant 2024 paired categories and eight of ten in 2014 (AIR and WTR were dropped); with Holm and Bonferroni correction, six categories remained in 2024 and seven in 2014, with P1 to P3 significant under all four procedures (Supplementary Table S25). No change category was significant after correction in either change family (D_GE4 changes: 3 raw, 0 after correction; FAT changes: 0 raw).

External validation is summarised in Supplementary Table S20. Recomputed EU27 2023 percentages reproduced the 19 published percentages of the Eurostat news release within revision tolerances: the maximum difference among seven non-fatal percentages was 0.045 points (mean 0.018) and among four fatal percentages 0.228 points (mean 0.154), with identical leading orders; sector comparisons (three non-fatal and five fatal) differed by at most 0.035 and 0.625 points. The fatal total rose from 3,298 in the news release to 3,322 in the 21 October 2026 data revision (+0.73%), and the non-fatal total of 2,824,711 was unchanged. EU27 totals matched exactly between hsw_mi08 and hsw_ph3_02 for 2023 and 2024 (four comparisons: 2,824,711; 3,322; 2,780,969; 3,367). Against the official EU27 2024 aggregate, the rank correlations of the 13 categories were 0.9835 for D_GE4 and 0.9665 for FAT, with the same top three categories; the EU27 aggregate itself showed paired differences of +17.61, +7.45 and −12.79 points for public areas, construction sites and industrial premises.

### 3.9 Combined share of three fatal-heavy locations

Because public areas, construction sites and agricultural areas each showed a higher share among fatal than among non-fatal accidents, their combined share was quantified for practice as a post hoc summary, defined after observing the same direction for the three categories, and is descriptive only. In the 2024 restricted main sample, the combined median share of these three categories was 65.00% among fatal accidents (17 countries) and 28.48% among non-fatal accidents (25 countries); in 2014 the corresponding shares were 63.83% and 28.59%. In 15 complete pairs in 2024, the within-country-year difference in the combined share was +37.23 points (bootstrap 95% CI 29.56 to 40.92) and was positive in all 15 pairs (range +5.78 to +58.47); in 17 pairs in 2014 the difference was +36.38 points (CI 29.53 to 39.78) and positive in all 17. On the count-weighted aggregate of the restricted main sample, the same three categories accounted for 1,498 of 2,602 classified fatal accidents (57.57%) and 620,792 of 2,024,226 classified non-fatal accidents (30.67%) in 2024. The restricted main sample covered 81.63% of classified non-fatal and 85.59% of classified fatal accidents in the full valid sample in 2024 (80.28% and 74.49% in 2014). Because the 13 category differences sum to zero within a country-year (maximum absolute identity error 3.0 × 10⁻⁶ points), these differences describe a shift in the composition of the recorded accident mix and are not additive risk quantities.

---

## 4. Discussion

This cross-country measurement audit of Eurostat ESAW data for 29 European countries with valid data found that the working-environment composition of recorded occupational injuries differed markedly by severity. In 2024, in the restricted main sample, non-fatal accidents were concentrated in industrial premises (median 39.07% of the 13-category sum), commercial services and office areas (19.35%), public areas (13.21%) and construction sites (9.81%); fatal accidents were concentrated in public areas (29.63%), industrial premises (22.50%), construction sites (17.72%) and agricultural areas (9.27%). Within the same country-year, the primary paired estimator (complete pairs, 15 pairs in 2024) showed that the fatal profile exceeded the non-fatal profile for public areas and construction sites and was lower for industrial premises; the combined share of public areas, construction sites and agricultural areas was 37.23 points higher among fatal than among non-fatal accidents. Between 2014 and 2024, no paired change was detected after Benjamini–Hochberg correction.

The official EU-level description of accidents at work reports a similar ranking: in its 2023 EU aggregate, non-fatal accidents were concentrated in industrial premises (32.0%), commercial services and office areas (17.8%), public areas (10.2%) and construction sites (10.2%), and fatal accidents in public areas (25.0%), industrial premises (19.8%), construction sites (16.9%) and agricultural areas (10.6%) [4]. The present country-level analysis extends that product by quantifying the cross-country median, its dispersion, the within-country-year paired contrast and changes between 2014 and 2024. External validation supports comparability: recomputed percentages matched the Eurostat news release within 0.045 points for non-fatal and 0.228 points for fatal accidents, and the official EU27 totals matched the separate ESAW table hsw_mi08 exactly. The paired contrast was large and consistent: public areas had higher shares among fatal than among non-fatal accidents in 14 of 15 complete paired country-years in 2024 and construction sites in 13 of 15, while industrial premises had lower shares in 14 of 15. This is a difference in case composition; because these shares carry no employment denominator, they cannot be read as the risk of an accident in a given working environment per worker.

The findings are consistent with single-country and sector studies. Studies of fatal and severe non-fatal accidents in industrial maintenance [13] and of the differential causation of fatal and non-fatal accidents [14], together with single-country analyses of fatal accidents in Spain [15], the Nordic countries [16] and Turkey [17], show that fatal events involve different circumstances from non-fatal events. Sector studies from Turkey and India show a comparable severity contrast: fatal construction accidents in Turkey were concentrated in building construction and falls from height [22], non-fatal shipyard accidents in Turkey were attributed mainly to inadequate safety equipment and non-compliance with safety procedures [23], and about 13% of recorded accidents in scrap-based steelmaking plants in India were fatal [24]. The present analysis differs in covering all 13 available categories, both severity categories and 29 countries with valid data within one harmonised framework. This pattern is consistent with the severity of events occurring in public spaces and in construction and agricultural activities, and does not identify causes or place-specific risk.

These profiles must be read alongside measurement features of the source: ESAW variable coding has been questioned [9], investigation reports have coding limits [11], under-reporting of non-fatal injuries varies with employment conditions [10], and cross-country rate differences track economic and working conditions [7,8]. Occupational injuries also weigh more heavily on informal workers and their households even when prevalence is similar [12]. Previous analyses of Eurostat statistics have described overall counts and rates [5] and the association between national social and working conditions and fatal and non-fatal accidents [6,7]; the present study describes the place composition of recorded accidents rather than their rates. The direction and statistical significance of the primary differences were unchanged across the full valid sample, the two denominators, the 20-fatal-accident threshold, the threshold grid, leave-one-country-out and the exclusion of break-flagged country-years, but the magnitude depended on the specification: across five specifications the median share ranged from 26.30% to 29.63% for fatal public areas and from 34.35% to 39.07% for non-fatal industrial premises. Most fatal shares rest on small counts (median Wilson width up to 20.80 points in 2024), so fatal composition estimates are better read as intervals and ranges than as fixed points.

Between 2014 and 2024 no change in composition was detected in the restricted complete-report paired panel. For non-fatal accidents, the largest median change was +1.12 points for health and medical facilities with 16 of 22 countries increasing, and for fatal accidents +3.31 points for agricultural areas with 8 of 13 countries increasing; neither change was detected after Benjamini–Hochberg correction (q = 0.1989 and q = 0.5649). The order of the 13 categories had a rank correlation of ρ = 0.978 between the two years for both severity categories. Reporting and coding changes, activity-composition shifts, the 2020 break in series and genuine location changes could each produce such a change, which should be read as a change in recorded composition rather than in accident risk. Industry case studies can show declining counts over shorter periods, such as 78% and 45% decreases in non-fatal and fatal accidents in Indian scrap-based steelmaking, 2017–2022 [24]; the present analysis examined composition, not count trends. A joint test of year indicators in the repeated-measures model (Supplementary Table S7) gave p = 0.0073 for construction sites, reflecting variation in the annual country means rather than the 2014-to-2024 paired change, which was not detected.

Working-environment completeness was lower than industry completeness in the same source, particularly for fatal accidents. For FAT, 17.79% of valid country-years had a no-information share above 20% (maximum 87.88%, Norway); in 2024 eight valid FAT countries had a 13-category fatal sum below 20 and the median fatal total was 42. The country median FAT public-area share was 29.63% (restricted main sample, 17 countries), 27.14% (full valid sample, 28) and 28.57% (fixed 25-country panel); paired differences for the complete-pair, full-sample and fat_ge20 samples are in Section 3.4 and Table 4. Random-effects logit pooling and Dirichlet-multinomial shrinkage (Supplementary Table S8), further paired-difference estimators (Table S4) and repeated-measures models (Supplementary Table S7) gave estimates of the same sign and order as the primary summary. The restricted main sample reproduced the full-valid-sample ranking (rank correlation at least 0.972).

### Implications for occupational safety practice

These findings identify where the recorded fatal accident mix is concentrated and can inform the content of occupational safety practice. First, inspection checklists and workplace safety assessments for public areas, construction sites and agricultural areas could be reviewed for content relevance to fatal-event circumstances. Second, because the fatal and non-fatal profiles differ within the same country, indicators based on non-fatal accident counts alone may not reflect the places that dominate fatal events. Third, comparisons of working-environment shares should report the no-information share, small fatal counts and break-in-series flags, because the magnitude of fatal composition estimates varied across specifications. These are implications for the content of practice and reporting, not estimates of the effectiveness of any inspection or prevention measure.

### Limitations

This is an ecological analysis of published aggregate statistics and cannot estimate individual-level risk, occupational exposure or causal effects of national policies. Classification was limited to 13 categories and all-industry totals; no age, sex or occupation dimension was analysed. Coverage was incomplete in a minority of country-years; the main analysis used the 13-category sum denominator and a no-information share of at most 20% (for fatal accidents also at least 20 classified fatal accidents), with the full valid sample analysed as a sensitivity analysis. No information on reporting-system quality, employment structure, self-employment coverage or accident mechanism was included. STROBE reporting was followed where applicable [25]. The sector-composition sensitivity analysis used one-digit sector counts rather than employment, some counts are small, and it does not separate employment structure, reporting practice or within-sector composition. Several fatal shares rest on small counts; the Wilson and Newcombe intervals approximate the 13-category denominator as binomial and ignore dependence across categories, and bootstrap endpoints for paired medians carry Monte Carlo noise of up to about 3 points with 15 pairs. Threshold and leave-one-country-out analyses are post hoc robustness checks rather than pre-registered tests; the EU27 aggregate is count-weighted, distinct from the unweighted country median; the 13 category shares sum to 100% within a country-year, so paired differences are compositional, negatively dependent and not additive risks. The results neither evaluate an intervention nor attribute differences to a specific cause or national policy.

### Conclusions

Across 29 European countries with valid data in 2014–2024, recorded non-fatal occupational injuries were concentrated in industrial premises, commercial services and office areas and public areas, whereas fatal accidents were concentrated in public areas, industrial premises, construction sites and agricultural areas. Within the same country-year, the fatal working-environment profile differed from the non-fatal profile in the same direction across countries and years: in the complete-pair main sample of 15 country-years, fatal shares were higher for public areas and construction sites and lower for industrial premises, and the combined share of public areas, construction sites and agricultural areas was 37.23 percentage points higher among fatal than among non-fatal accidents (bootstrap 95% CI 29.56 to 40.92). These differences describe the composition of recorded accidents and do not identify causes or the effect of any prevention measure. No change in composition was detected between 2014 and 2024. Comparisons of occupational accidents by working environment should report the no-information share, small fatal counts and break-in-series flags on which the composition shares rest.

---

## Declarations

- **Ethics approval and consent to participate:** Not applicable. This study analysed publicly available aggregate country-year statistics from the Eurostat European Statistics on Accidents at Work (ESAW) database (indicator hsw_ph3_02); no individual-level records were accessed or linked, and no human participants were involved.
- **Consent for publication:** Not applicable (no individual-level data).
- **Data sharing policy / Availability of data and materials:** Eurostat ESAW data are available from https://ec.europa.eu/eurostat/databrowser/ (indicator hsw_ph3_02). The complete country-year supplementary table is provided as Supplementary Table S1, with a column-by-column codebook; derived datasets, analysis scripts, result files, figure source data and supplementary tables (S1 to S25) are available in a public repository whose URL is provided on the title page and is withheld from this anonymized manuscript for double-anonymized review. Supplementary material comprises: Table S1 and its codebook (Table_S1_country_year_full.csv, Table_S1_codebook.md); Tables S2 to S9 with Supplementary Sections S1 to S3; Tables S10 to S13; Tables S14 to S18; Table S19 (sample membership flags); Table S20 (external validation against Eurostat published values and cross-table totals); Table S21 (country-level Wilson 95% intervals, 2014 and 2024, 1,404 rows); Table S22 (country paired-difference Newcombe 95% intervals, 1,118 rows); Table S23 (coverage threshold grid, 60 rows); Table S24 (leave-one-country-out, 104 rows); and Table S25 (Benjamini–Hochberg, Holm and Bonferroni adjustments, 52 rows). Machine-readable UTF-8 CSV versions are provided for Tables S1, S10, S17, S18, S19, S21, S22, S23, S24 and S25. The completed STROBE checklist is provided as a supplementary file with this submission.
- **Declaration of interest:** The authors declare no competing interests.
- **Funding:** This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.
- **CRediT authorship contribution statement:** Conceptualization; Data curation; Formal analysis; Methodology; Writing – original draft: the first author (anonymized for review). Supervision; Writing – review & editing: the corresponding author (anonymized for review).
- **Acknowledgements:** None (anonymized for review).
- **Reporting guideline:** STROBE [25]; the completed checklist is provided as a supplementary file.

---

## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

During the preparation of this work the authors used an AI-based assistant to edit the language and to draft parts of the analysis code. After using this tool/service, the authors reviewed and edited the content as needed and take full responsibility for the content of the published article.

---

## References

1. Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S. Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health. 2023;50(2):73–82. doi:10.5271/sjweh.4132.

2. European Commission, Eurostat. European Statistics on Accidents at Work (ESAW): summary methodology. Luxembourg: Publications Office of the European Union; 2013. doi:10.2785/40882.

3. Eurostat. Accidents at work by sex, age, severity, NACE Rev. 2 activity and working environment (hsw_ph3_02) [online database]. 2022. Data updated 21 October 2026; accessed 24 December 2026. doi:10.2908/HSW_PH3_02.

4. Eurostat. 25% of fatal work accidents happened in public areas [news release]. 2 December 2025. Available from: https://ec.europa.eu/eurostat/web/products-eurostat-news/-/ddn-20251202-1 (accessed 30 December 2026).

5. Rađenović T. Analysis of the accidents at work in the European Union. Facta Univ Ser Work Living Environ Prot. 2023;20(3):157–166. doi:10.22190/fuwlep2303157r.

6. Coelho DA. European countries social and working conditions association with fatal and non-fatal occupational accidents. In: Advances in Safety Management and Human Factors. Cham: Springer; 2017. p. 86–98. doi:10.1007/978-3-319-60525-8_10.

7. Coelho DA. Social, cultural and working conditions determinants of fatal and non-fatal occupational accidents in Europe. Sigurnost. 2020;62(3). doi:10.31306/s.62.3.5.

8. Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A. Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Appl Econ. 2023;56(24):2931–2946. doi:10.1080/00036846.2023.2203458.

9. Molinero-Ruiz E, Pitarque S, Fondevila-McDonald Y, Martín-Bustamante M. How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. Saf Sci. 2015;79:72–79. doi:10.1016/j.ssci.2015.05.005.

10. Kreshpaj B, Bodin T, Wegman DH, Matilla-Santander N, Burström B, Kjellberg K, et al. Under-reporting of non-fatal occupational injuries among precarious and non-precarious workers in Sweden. Occup Environ Med. 2021;79(1):3–9. doi:10.1136/oemed-2021-107856.

11. Salguero-Caparrós F, Suárez-Cebador M, Rubio-Romero JC. Analysis of investigation reports on occupational accidents. Saf Sci. 2015;72:329–336. doi:10.1016/j.ssci.2014.10.005.

12. Ronconi L, Anchorena J, Paz J. The incidence and severe consequences of occupational injuries among informal workers in a developing country. Int J Occup Saf Ergon. 2025;31(2):560–567. doi:10.1080/10803548.2025.2454152.

13. Lind S. Types and sources of fatal and severe non-fatal accidents in industrial maintenance. Int J Ind Ergon. 2008;38(11-12):927–933. doi:10.1016/j.ergon.2008.03.002.

14. Salminen S, Saari J, Saarela KL, Räsänen T. Fatal and non-fatal occupational accidents: identical versus differential causation. Saf Sci. 1992;15(2):109–118. doi:10.1016/0925-7535(92)90011-N.

15. Fuentes-Bargues JL, Sánchez-Lite A, González-Gaya C, Artacho-Ramírez MA. Descriptive analysis and a proposal for a predictive model of fatal occupational accidents in Spain. Heliyon. 2023;9:e22219. doi:10.1016/j.heliyon.2023.e22219.

16. Gústafsson L, Tómasson K. Fatal occupational accidents in the Nordic countries 2003–2008. TemaNord. Copenhagen: Nordic Council of Ministers; 2011. doi:10.6027/tn2011-501.

17. Çınar I, Şensöğüt C. Evaluation of occupational accidents' statistics in Turkey. Int J Econ Environ Geol. 2023;14(1):1–5. doi:10.46660/ijeeg.v14i1.117.

18. Allman M, Dudáková Z, Jankovský M. Occupational accidents in Slovak Military Forests and Estates: incidence, timing, and trends over 10 years. Front Public Health. 2024;12:1369948. doi:10.3389/fpubh.2024.1369948.

19. Rafindadi AD, Napiah M, Othman I, Mikić M, Haruna A, Alarifi H, et al. Analysis of the causes and preventive measures of fatal fall-related accidents in the construction industry. Ain Shams Eng J. 2022;13(4):101712. doi:10.1016/j.asej.2022.101712.

20. Heimonen A, Nousiainen K, Lassila H, Kaukiainen A. Work-related head injury and industry sectors in Finland: causes and circumstances. Int Arch Occup Environ Health. 2023;96(4):577–586. doi:10.1007/s00420-022-01950-9.

21. Purola L, Kavola H, Vuola J. Occupational burn injuries in Finland 2011–2015. Inj Epidemiol. 2022;9(1):28. doi:10.1186/s40621-022-00387-5.

22. Olcay ZF, Sakalli AE, Temur S, Yazici A. A study of the shift in fatal construction work-related accidents during 2012–2019 in Turkey. Int J Occup Saf Ergon. 2022;28(3):1522–1532. doi:10.1080/10803548.2021.1900503.

23. Izci FB, Gökyay O, Barlas B. Investigation of non-fatal occupational accidents and their causes in Turkish shipyards. Int J Occup Saf Ergon. 2024;30(1):33–40. doi:10.1080/10803548.2022.2157545.

24. Goyal S, Singh SK, Bhunia H. Analysing accident trends and safety factors in scrap-based steelmaking plants: a case study from Punjab, India (2017–2022). Int J Occup Saf Ergon. 2025;31(4):1166–1177. doi:10.1080/10803548.2025.2480942.

25. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 2007;370(9596):1453–1457. doi:10.1016/S0140-6736(07)61602-X.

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
| No-information share, full valid sample, D_GE4 median (Q3); country-years > 20% | 0.72% (4.54%); 10.74% |
| No-information share, full valid sample, FAT median (Q3); maximum; country-years > 20% | 0.00% (9.25%); 87.88%; 17.79% |
| Residual share (TOTAL minus 13-category sum minus NINFO) ≤ 20% | 100% of valid country-years in both severity categories (median 0%) |
| Country-years with break-in-series flag (b) | 36 in 2014–2024 (2017: 3; 2019: 1; 2020: 29; 2022: 1; 2023: 2); 34 of the 298 valid paired country-years (2020: 27; other years: 7) |
| 2024 FAT count across 28 valid countries, median (minimum; maximum) | 42 (4; 830) fatal accidents |
| 2024 countries with reported fatal total <10 / <20 / <30 | 4 / 6 / 11 |
| 2024 countries with fatal 13-category sum <10 / <20 / <30 | 5 / 8 / 14 |
| 2024 countries with no-information share > 20% | D_GE4: DK, FR, NO; FAT: DK, FI, HR, IE, IT |

Coverage ratio = 13-category sum divided by the severity-specific total count. Valid country-years = total count reported and 13-category sum > 0. Complete-report subset = valid country-years with no-information share ≤ 20%; for FAT, additionally at least 20 classified fatal accidents (13-category fatal sum ≥ 20; identical 17 countries in 2024 under reported fatal total ≥ 20). Complete pairs = country-years in which both severity categories met the complete-report criteria. Belgium and Sweden had a 13-category sum of zero throughout; the United Kingdom had no data from 2020 onward. Fatal count thresholds use the reported fatal total unless the row refers to the 13-category fatal sum; the two denominators differ because some fatal records carry no working-environment code (for example in Denmark and Ireland). The two no-information share rows summarise the full valid sample. The 2024 restricted main-sample country medians are 0.32% for D_GE4 and 0.00% for FAT (Supplementary Table S17 Panel E). The country-year membership flags for the full valid, restricted main-sample and complete-pair samples are listed in Table S19.

### Table 2. Working-environment classified-category shares in 2024 (13-category sum denominator); Panel A: restricted main sample; Panel B: **full valid sample sensitivity analysis**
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

Rank order of the 13 categories under the main 13-category denominator (rank 1 = highest median share), with the median share under the official reported-total denominator; Panel A reports the restricted main sample and Panel B is a sensitivity analysis of the full valid sample of 28 countries. Spearman ρ between main-denominator and reported-total rank orders: 1.000 (D_GE4), 0.988 (FAT). Main sample = valid country-years with a no-information share at most 20% (D_GE4) and, for FAT, additionally a 13-category fatal sum of at least 20. In the full valid sample of 28 countries (sensitivity), the median D_GE4 shares were 37.95% for industrial premises, 19.28% for commercial services and office areas, 13.83% for public areas and 9.82% for construction sites, and the median FAT shares were 27.14%, 21.52% and 21.49% for public areas, industrial premises and construction sites; rank correlation with the restricted main sample 1.000 (D_GE4) and 0.972 (FAT).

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

+ / − = number of country pairs with a higher / lower FAT share; 2024 main n = 15 complete pairs, 2014 main n = 17 complete pairs, pooled full valid sample n = 298 pairs (country-mean tests for pooled, q based on country-mean Wilcoxon p). p = Wilcoxon signed-rank test (normal approximation with tie correction); perm p = exact two-sided paired sign-flip permutation p for the median paired difference (all 2^15 = 32,768 sign assignments in 2024 and 2^17 = 131,072 in 2014; exact tail counts, equality and strict tail components and zero-difference countries for all 13 categories are given in Supplementary Table S11); q = Benjamini–Hochberg value within the 13 categories; CI = bootstrap 95% confidence interval for the median difference. Main samples are complete pairs meeting the restricted main-sample criteria (no-information share at most 20% for both severity categories and, for FAT, a 13-category fatal sum of at least 20). Panel B reports the primary complete-pair estimator alongside the full-sample (A) and 20-pair fatal-count (B1) sensitivity estimators for the three primary outcomes.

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
| 2024 reported-total denominator | 28 | +13.25 | +9.02 | −16.41 | 0.0006 / 0.0002 / <0.0001 |
| 2024 complete pairs (primary) | 15 | +15.50 | +10.40 | −19.33 | 0.0008 / 0.0022 / 0.0022 |
| 2024 reported fatal total ≥ 20 (Table 3 B1 uses the 13-category fatal sum ≥ 20) | 22 | +15.07 | +9.60 | −16.70 | 0.0001 / 0.0007 / 0.0024 |
| 2024 count-weighted mean | 28 | +17.34 | +8.30 | −12.90 | — |
| 2014 count-weighted mean | 26 | +19.95 | +8.16 | −17.42 | — |
| 2014 full valid sample (A), 13-category denominator | 26 | +17.60 | +8.22 | −19.81 | 0.0001 / 0.0188 / 0.0001 |
| 2014 reported-total denominator | 26 | +15.73 | +7.03 | −18.59 | <0.0001 / 0.0020 / 0.0001 |
| 2014 complete pairs (primary) | 17 | +15.91 | +8.25 | −18.71 | 0.0004 / 0.0026 / 0.0014 |
| 2014 reported fatal total ≥ 20 (Table 3 B1 uses the 13-category fatal sum ≥ 20) | 22 | +17.36 | +8.22 | −18.63 | 0.0001 / 0.0203 / 0.0003 |
| Pooled full valid sample, break flags excluded | 264 | +15.33 | +9.09 | −18.04 | — |
| 2020 only (27 of 28 pairs break-flagged) | 28 | +10.86 | +7.04 | −14.80 | — |
| 2014→2024 D_GE4 IND change | 22 | — | — | −0.26 | 0.7332 (Wilcoxon) |
| 2014→2024 FAT CON change | 13 | — | +0.25 | — | 0.9165 (Wilcoxon) |
| 2024 sector-composition adjusted | 28 | +15.78 | +7.23 | −12.56 | — |
| 2014 sector-composition adjusted | 26 | +18.18 | +8.54 | −15.89 | — |

Count-weighted values are means with the fatal total as weight across the 28 contributing countries in 2024 and 26 in 2014; the count-weighted shares in Table 5 instead pool counts across countries with the 13-category sum as denominator. Complete-pair rows are the primary estimates; full valid sample rows are sensitivity analyses; 2024 values are medians from Table 3. 2014–2024 changes are from the restricted complete-report paired panel (D_GE4 n = 22, FAT n = 13), with the 25-country fixed-panel sensitivity estimates (−0.53 points for D_GE4 industrial premises, p = 0.4751, and +1.50 points for FAT construction sites, p = 0.0814) reported in Supplementary Table S18. Sector-composition adjusted values are medians of indirectly standardised shares; bootstrap 95% CIs are given in Supplementary Table S9. The reported-fatal-total ≥ 20 rows apply the threshold to the reported fatal total (TOTAL, all reported fatal accidents; 22 pairs); the B1 estimator in Table 3 Panel B applies the threshold to the fatal 13-category sum (SUM13, fatal accidents with a classified working environment; 20 pairs). Break-flag exclusions start from 298 valid paired country-years, of which 34 were flagged (27 in 2020, 7 in other years): 298 − 34 = 264 with flagged pairs excluded, 298 − 28 = 270 with 2020 excluded, and 298 − 28 − 7 = 263 with both exclusions.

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

### Table 6. Country-level 2024 shares of the focus working-environment categories with Wilson 95% intervals, fatal counts and no-information share (full valid sample, sensitivity; 28 countries, 13-category sum denominator; extract of Supplementary Tables S10 and S13)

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

Note. Table 6 is an extract that reports the three focus working-environment categories (public areas, construction sites and industrial premises) for all 28 countries in the full valid sample; the remaining ten categories for all 28 countries are reported in Supplementary Table S10, and the eight leading categories (the eight highest 2024 median shares in the full valid sample, taking the larger of the D_GE4 and FAT medians and excluding NINFO and TOTAL: IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT; including these three) in Supplementary Table S13. Shares are percentages of the 13-category sum of the country (classified working-environment categories, main denominator). The 95% interval is the Wilson score interval for the country share on the 13-category sum. It describes binomial count uncertainty at the given denominator and does not cover reporting coverage, classification error or the no-information share. No-information share = accidents with unknown working environment (NINFO) divided by all reported accidents (TOTAL). Fatal accidents, reported total = all reported fatal accidents (TOTAL in Eurostat ESAW hsw_ph3_02). Fatal accidents, 13-category sum = fatal accidents with a classified working environment. † FAT 13-category sum below 20 accidents (8 countries: CY, DK, EE, IE, IS, LU, MT, SI). The reported fatal total is below 20 in 6 countries (CY, EE, IS, LU, MT, SI). Countries are listed alphabetically. Country-level 2024 shares for all 13 working-environment categories in both severity categories, with Wilson 95% intervals, are reported in Table S10. Source: Eurostat ESAW hsw_ph3_02, unit NR, sex TOTAL, age TOTAL, NACE Rev. 2 TOTAL, extracted 2026-12-24. Denmark (reported total 32, 13-category sum 15, no-information share 53.1%) and Ireland (reported total 29, 13-category sum 4, no-information share 86.2%) are the two countries whose 13-category sum is below 20 while the reported total is not; their fatal shares rest on 15 and 4 classified accidents.

---

## Figure legends

**Figure 1.** Sample construction flow of country-years, Eurostat ESAW hsw_ph3_02, 31 countries, 2014–2024. The 341 country-year grid (31 countries × 11 years) was restricted to valid country-years (total > 0 and 13-category sum > 0; 298 each for D_GE4 and FAT, the same 298 country-years under the separate validity rule for each severity), the restricted main sample (no-information share ≤ 20%; for FAT also a 13-category fatal sum ≥ 20, which gave the same 17 countries in 2024 as a reported fatal total ≥ 20) and complete pairs. The 2024 reported-fatal-total (TOTAL) ≥ 20 sensitivity branch is shown (22 countries; 20 countries had a 13-category fatal sum ≥ 20 before the no-information criterion). Among the 298 valid paired country-years, 34 were break-in-series flagged (27 in 2020), of 36 flagged country-years in total. Belgium and Sweden had a 13-category sum of zero throughout, and the United Kingdom had no data from 2020 onward.

**Figure 2.** Working-environment classified-category shares in 2024 (**full valid sample, sensitivity**; 28 countries; 13-category sum denominator). Median classified-category shares, as percentages of the 13-category sum, with interquartile ranges and bootstrap 95% confidence intervals for the 13 categories, shown separately for non-fatal accidents with more than three days of absence (D_GE4) and fatal accidents (FAT).

**Figure 3.** Annual median shares of the leading working-environment categories, 2014–2024 (13-category sum denominator, break-flagged country-years excluded). D_GE4: industrial premises, commercial services and office areas, public areas and construction sites. FAT: public areas, construction sites, industrial premises and agricultural areas. 2020 is shown separately because 27 of 28 valid country-years carried a break-in-series flag; the values for 2020 are not connected to the series.

**Figure 4.** Within-country-year difference between FAT and D_GE4 classified-category shares (percentage points): 2024 (28 valid pairs, **sensitivity**) and the pooled full valid sample (298 pairs, 29 countries). The primary paired estimates (15 complete pairs in 2024) are reported in Table 3. Median differences with bootstrap 95% confidence intervals for the 13 categories; P1 (public areas), P2 (construction sites) and P3 (industrial premises) are marked.

**Figure 5.** Country-level shares of the three focus working-environment categories in 2024 (full valid sample, sensitivity; 28 countries; 13-category sum denominator), split by severity into six small-multiple panels. Left column: D_GE4 shares (blue). Right column: FAT shares (orange). Rows: A and B, public areas (PUB); C and D, construction sites (CON); E and F, industrial premises (IND). Within each panel, countries are ordered by the share shown in that panel. Filled circles show country shares and horizontal whiskers show Wilson 95% intervals. Dashed vertical lines mark the count-weighted aggregate share for that category and severity. Panels are titled A to F.

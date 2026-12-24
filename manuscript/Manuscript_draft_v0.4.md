> **DRAFT v0.4 — Safety Science (Elsevier) submission format (internal review draft; author block and declarations to be finalised).** Prepared 2026-12-24 for round-010 candidate 1; v0.4 revises v0.3 in response to the Gate B re-review (对抗自审_v02.md): pooled paired differences are re-estimated with models for repeated country-years (country-cluster CR1 OLS, exchangeable GEE and a random-intercept mixed model), dispersion metrics around the count-weighted aggregate and a complete-report subset table are added, and small fatal counts are addressed with Dirichlet-multinomial shrinkage and random-effects logit pooling as sensitivity analyses. Harvard author-date citations, 10 tables, 4 figure legends, 3 Safety Science self-citations. Descriptive ecological analysis; no causal claims.

# Working-environment composition of non-fatal and fatal occupational accidents in 31 European countries, 2014–2024: a descriptive ecological analysis

**Running title:** WORKING ENVIRONMENT IN EUROPEAN ACCIDENTS

**Authors and affiliations:** [To be confirmed]

**Correspondence:** [To be confirmed]

---

## Abstract

Information on where fatal and non-fatal occupational accidents occur across European countries is limited. We analysed Eurostat European Statistics on Accidents at Work data (hsw_ph3_02; all industries; age and sex totals) for 31 countries, 2014–2024. Shares of 13 working-environment categories used the 13-category sum as main denominator and the reported total as co-primary denominator. In 2024, 28 countries contributed non-fatal accidents with more than three days of absence (D_GE4) and 28 fatal accidents (FAT). Median D_GE4 shares were 37.95% for industrial premises, 19.28% for commercial services and office areas, 13.83% for public areas and 9.82% for construction sites; count-weighted shares were 35.85%, 20.35%, 11.84% and 11.92%. Median FAT shares were 27.14% for public areas, 21.52% for industrial premises and 21.49% for construction sites; count-weighted shares were 29.28%, 23.26% and 18.98%. Within the same country-year, FAT exceeded D_GE4 by 13.95 percentage points in public areas and 10.86 in construction sites (count-weighted 17.34 and 8.30), and was lower by 16.70 in industrial premises (count-weighted −12.90). Between 2014 and 2024, no category changed significantly after Benjamini–Hochberg correction. Results were consistent across denominators, completeness subsets and small fatal counts. The working-environment profile of recorded fatal accidents differs markedly from that of non-fatal accidents.

**Key words:** Occupational accidents; Working environment; Severity; Eurostat; ESAW; Europe

---

## 1. Introduction

Occupational injuries remain a substantial component of the global burden of work-related disease and death. Global estimates for 2019 attributed 2.9 million deaths to work, including 0.32 million from occupational injuries (Takala et al., 2023). Information on where accidents occur is directly relevant to prevention, inspection and safety management, yet comparable cross-country descriptions of how recorded occupational accidents are distributed across the physical places where they happen are scarce.

National accident statistics in Europe are collected under the European Statistics on Accidents at Work (ESAW) framework, which records non-fatal accidents with more than three calendar days of absence and fatal accidents, and codes the working environment, that is the physical place where the accident occurred, alongside the workplace, the deviation, the contact mode, the body part injured and the type of injury (European Commission, Eurostat, 2013). Eurostat publishes the aggregate table hsw_ph3_02 on accidents at work by working environment and severity for 31 countries from 2014 onward, covering all economic activities (NACE Rev. 2 total) (Eurostat, 2022). The working-environment variable distinguishes 12 place categories, from industrial premises and construction sites to public areas and underground locations, plus other and unknown categories; it is distinct from the workstation variable (whether the worker was at a fixed or mobile workstation), from the deviation that preceded the accident, from the contact mode and from the type of injury.

The official Statistics Explained product on causes and circumstances of accidents at work reports a working-environment composition for the European Union aggregate in 2023 and for five selected activity sectors (Eurostat, 2025); it does not describe the country-level distribution of working-environment shares, the dispersion between countries, the paired contrast between fatal and non-fatal profiles within the same country-year, or changes over time at the country level. Analyses of European Union accident statistics have described overall counts, rates and their cross-country variation (Rađenović, 2023), the social and working conditions associated with fatal and non-fatal accidents (Coelho, 2017, 2020), the macro-level drivers of cross-country heterogeneity (Castaldo et al., 2023), and the reliability and validity of ESAW variable coding (Molinero-Ruiz et al., 2015), under-reporting of non-fatal injuries (Kreshpaj et al., 2021) and the information value of official accident investigation reports (Salguero-Caparrós et al., 2015).

Evidence on the physical circumstances of occupational accidents also comes from single-country and sector studies. Studies have compared fatal and non-fatal accidents in industrial maintenance (Lind, 2008) and their differential causation (Salminen et al., 1992), described fatal occupational accidents in Spain (Fuentes-Bargues et al., 2023) and in the Nordic countries (Gústafsson and Tómasson, 2011), evaluated Turkish accident statistics (Çınar and Şensöğüt, 2023), described accidents in Slovak military forests (Allman et al., 2024), analysed fatal fall-related accidents in the construction industry (Rafindadi et al., 2022), and profiled work-related head injuries by industry in Finland (Heimonen et al., 2023) and occupational burn injuries in Finland (Purola et al., 2022). These studies report place and circumstance patterns in particular countries or sectors, while a cross-country description of the working-environment composition of recorded fatal and non-fatal accidents across all 13 available categories in Europe has not been reported.

The present study describes the working-environment composition of recorded occupational accidents in 31 European countries during 2014–2024. It asked: (i) what share of recorded non-fatal and fatal accidents occurred in each of the 13 working-environment categories in 2024; (ii) how the composition changed between 2014 and 2024 within countries; (iii) whether the fatal and non-fatal working-environment profiles differed within the same country-year; and (iv) how the composition was sensitive to the choice of denominator, completeness thresholds, small fatal counts, break-in-series flags and 2020. The analysis is descriptive and ecological.

---

## 2. Methods

### 2.1 Data source and indicators

The analysis used published aggregate statistics from Eurostat, the statistical office of the European Union: the dataset `hsw_ph3_02`, "Accidents at work by sex, age, severity, NACE Rev. 2 activity and working environment" (DOI 10.2908/HSW_PH3_02), last updated on October 21, 2026 (Eurostat, 2022). Definitions and recording rules follow the ESAW summary methodology (European Commission, Eurostat, 2013). Data were retrieved from the Eurostat dissemination API (JSON-stat 2.0 format) on December 24, 2026, for 31 two-letter country codes: AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK. Aggregate codes were excluded.

The query used counts in `unit = NR`, with `nace_r2 = TOTAL`, `sex = T` and `age = TOTAL`, for the years 2014–2024. The activity dimension was restricted to the all-industry total (`nace_r2 = TOTAL`) because the study questions concern the overall working-environment composition of recorded accidents across all economic activities; activity-stratified counts were not retrieved and no industry-sector or employment-structure adjustment was applied. The working-environment dimension has 15 codes: 12 place categories, other locations not elsewhere classified (OTH), total (TOTAL) and no information (NINFO). The 13 analysed categories were industrial premises (IND), construction sites (CON), agricultural, forestry and fishery areas (AGR), commercial services and office areas (SERV), health and medical facilities (HLTH), public areas (PUB), residential areas (HOM_IN), sports facilities (SPRT), air or high altitude (AIR), underground locations (UNDGRD), water or water-related locations (WTR), high-pressure environments (HPR) and other locations not elsewhere classified (OTH). Two severity categories were analysed: non-fatal accidents with more than three calendar days of absence (D_GE4) and fatal accidents (FAT).

For each category $c$ among the 13 categories, the main share was calculated with the 13-category sum as the denominator:

$$\text{Share}_{c} = \frac{N_{c}}{\sum_{k=1}^{13} N_{k}}$$

An alternative share used the official reported total as the denominator:

$$\text{Share}^{TOTAL}_{c} = \frac{N_{c}}{\text{TOTAL}}$$

Secondary indicators were the no-information share (NINFO divided by TOTAL), the coverage ratio (13-category sum divided by TOTAL), the residual share (one minus the coverage ratio minus the no-information share) and the within-country-year difference between the FAT share and the D_GE4 share for each category.

### 2.2 Sample construction and definitions

A country-year was considered valid for calculating composition shares when its reported total was greater than zero and its 13-category sum was greater than zero. The main sample comprised all valid country-years, with the 13-category sum as the main denominator and the no-information share reported in full rather than used as an inclusion criterion. A complete-report subset was defined for sensitivity analysis: `clean_ge4` required a no-information share of at most 0.20, and `clean_fat` required a no-information share of at most 0.20 and at least 20 fatal accidents. Country-years in which both severity categories met the complete-report criteria were termed complete pairs.

The dataset covered 2014–2024. The years 2014 and 2024 were selected for the paired within-country change because neither year carried a break-in-series flag; 2020, in which most country-years carried a break-in-series flag, was reported separately, and all other flagged country-years were retained in the main sample and examined in sensitivity analyses. Belgium and Sweden had a 13-category sum of zero throughout and did not enter the valid sample. Coverage ratios above 100% (maximum 1.04 for FAT in the Netherlands in 2021 and 1.000004 for D_GE4 in the United Kingdom in 2016) reflect rounding or coding discrepancies, were retained as published and were not truncated. Where the coverage ratio exceeded 100%, the residual share (one minus the coverage ratio minus the no-information share) was negative by construction; the residual was retained unchanged rather than truncated to zero. The complete country-year table (341 country-years; counts, shares with Wilson intervals, coverage and no-information share for all 13 categories) is provided as Table S1.

### 2.3 Statistical analysis

Composition shares were summarised across countries by the median and quartiles (Q1 and Q3, using the same index-based quartile method throughout), together with the number of country-years contributing (n). Percentile 95% confidence intervals (CIs) for medians and median differences were obtained by a nonparametric bootstrap that resampled countries with replacement within year (2,000 replicates, seed 20261224); the same replicates were used across severity categories.

Paired differences were tested with the Wilcoxon signed-rank test (normal approximation with tie correction), a paired sign-flip permutation test (20,000 permutations) and the sign test, all two-sided. For pooled paired differences, in which a country contributed several country-years, the unit of testing was the country mean. Three primary outcomes were defined in an internal analysis plan prepared before the main analysis and not publicly registered: the 2024 within-country-year FAT minus D_GE4 difference in the share of public areas (P1), construction sites (P2) and industrial premises (P3). Three secondary outcomes were the 2014 repeat of P1 to P3 (S1), the 2014 to 2024 within-country change in the D_GE4 industrial premises share (S2) and the 2014 to 2024 change in the FAT construction site share (S3). All other category-level tests were exploratory, and Benjamini–Hochberg q values were calculated within the family of 13 categories; statistical highlighting in the text rests on P1 to P3. Count-weighted European aggregates (summed category counts divided by the summed denominator across countries) and count-weighted paired differences (weighted by the national fatal total) were reported as co-primary alongside unweighted country medians; the reported-total denominator and the complete-report subsets were also co-primary rather than sensitivity-only analyses. Country shares were set against the count-weighted aggregate by the number of countries above it. Because a country contributed up to 11 country-years, the pooled paired difference across the 298 paired country-years was additionally estimated with methods that allow for within-country correlation: an ordinary least squares regression of the paired difference on an intercept with country-cluster CR1 standard errors (t distribution with 28 degrees of freedom), a Gaussian generalised estimating equation with an exchangeable working correlation clustered by country, and a linear mixed model with a country random intercept estimated by profile restricted maximum likelihood; a joint Wald test of year fixed effects and a re-estimate excluding the 36 break-flagged pairs were also run. Dispersion of the 2024 country shares around the count-weighted aggregate was summarised by the median absolute deviation, the count-weighted absolute deviation, the mean absolute deviation and the number of countries within 5 percentage points of the aggregate. Small fatal counts were addressed, as sensitivity analyses that did not replace the main medians and count-weighted aggregates, by a Dirichlet-multinomial empirical-Bayes shrinkage towards the count-weighted aggregate (concentration maximised by marginal likelihood, with a flat-prior variant as sensitivity) and by DerSimonian-Laird random-effects pooling on the logit scale with a 0.5 continuity correction for zero cells. The complete-report subsets (clean_ge4, clean_fat and complete pairs) were tabulated alongside the main sample as a parallel composition table.

Sensitivity analyses covered the alternative reported-total denominator, the complete-report subsets (`clean_ge4`, `clean_fat`), the complete-pair subset, a minimum of 20 fatal accidents without a no-information criterion (`fat_ge20`), exclusion of country-years with break-in-series flags, separate reporting of 2020, a fixed panel of the 25 countries valid in both 2014 and 2024, country count weighting of the 2024 paired differences by the fatal total, and Wilson binomial 95% intervals for country-level fatal shares. Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.

### 2.4 Study size, bias and missing data

All country-years with a valid working-environment distribution were included; no a priori sample size or power calculation was performed. In 2024, the main sample included 28 countries for D_GE4 and 28 countries for FAT. Potential sources of bias include differences between national reporting systems in the recording and classification of the working environment, the proportion of accidents coded as no information, break-in-series flags, small fatal accident counts, changes in reporting practice over time, differences in self-employment coverage, and ecological confounding by national employment structure and activity composition. Missing values were not imputed. The study is reported in line with the STROBE statement (von Elm et al., 2007).

---

## 3. Results

### 3.1 Sample coverage and data quality

The country-year matrix contained 31 countries × 11 years = 341 potential country-years. A valid working-environment distribution was present in 298 country-years for D_GE4 and 298 for FAT, in 29 countries each. The United Kingdom had no data from 2020 onward. In 2024, the main sample comprised 28 countries for D_GE4 and 28 for FAT (Belgium and Sweden had a 13-category sum of zero, and the United Kingdom had no data); in 2014 both severity categories comprised 26 countries (Belgium, Greece, Finland, Iceland and Sweden were not valid). The same 25 countries were valid in both 2014 and 2024. The full country-year table is given as Table S1 (341 rows, 162 columns). The complete-report subsets in 2024 comprised 25 countries for D_GE4, 17 for FAT and 15 complete pairs; in 2014 the corresponding numbers were 23, 17 and 17.

Table 1 summarises coverage and data quality. For D_GE4, the coverage ratio (13-category sum divided by TOTAL) had a median of 99.28% (Q1 95.42%; Q3 99.94%) and was at least 0.95 in 75.84% of valid country-years; the no-information share had a median of 0.72% (Q3 4.54%) and exceeded 20% in 10.74% of valid country-years. For FAT, the median coverage ratio was 100.00% (Q1 90.62%; Q3 100.00%) and coverage was at least 0.95 in 69.46% of valid country-years; the no-information share had a median of 0.00% (Q3 9.25%) and exceeded 20% in 17.79% of valid country-years. The residual share had a median of 0% and was at most 20% in all valid country-years for both severity categories.

A break-in-series flag was present in 36 paired country-years in 2014–2024, concentrated in 2020 (29 country-years: 28 valid country-years plus Belgium); 3 countries were flagged in 2017, 1 in 2019, 1 in 2022 and 2 in 2023. Neither 2014 nor 2024 carried any flag. Across the 28 valid countries for FAT in 2024, the country-level fatal total had a median of 42 fatal accidents, a minimum of 4 and a maximum of 830; fewer than 10 fatal accidents were recorded in four countries (CY, IS, LU, MT) and fewer than 20 in six (CY, EE, IS, LU, MT, SI). In 2024, a no-information share above 20% was present in three countries for D_GE4 (DK, FR, NO) and in five countries for FAT (DK, FI, HR, IE, IT).

### 3.2 Working-environment composition in 2024

Table 2 shows the 2024 cross-section. In the D_GE4 main sample of 28 countries, the largest median shares under the 13-category denominator were industrial premises (IND) at 37.95% (Q1 26.80%; Q3 42.56%; bootstrap 95% CI 30.07–41.81), commercial services and office areas (SERV) at 19.28% (15.54–20.56; CI 16.06–19.54), public areas (PUB) at 13.83% (10.53–17.59; CI 11.05–16.65), construction sites (CON) at 9.82% (6.33–13.29; CI 7.13–12.92) and health and medical facilities (HLTH) at 5.83% (3.81–7.39; CI 4.89–7.17). Agricultural areas (AGR) accounted for 3.13% (1.89–4.54; CI 2.30–4.43) and residential areas (HOM_IN) for 2.61% (1.52–3.63; CI 1.73–3.22). The remaining six categories each had a median share at or below 0.87%: sports facilities 0.87%, water-related locations 0.49%, other locations 0.33%, air or high altitude 0.26%, underground locations 0.09% and high-pressure environments 0.00%.

For fatal accidents in the main sample of 28 countries, the largest median shares were public areas (PUB) at 27.14% (Q1 20.39%; Q3 32.13%; bootstrap 95% CI 24.24–31.04), industrial premises (IND) at 21.52% (13.33–25.00; CI 14.81–23.68), construction sites (CON) at 21.49% (14.56–28.75; CI 15.77–25.46) and agricultural areas (AGR) at 9.09% (3.70–13.92; CI 6.16–12.82), followed by commercial services and office areas (SERV) at 3.90% (0.00–5.56; CI 1.45–5.23) and residential areas (HOM_IN) at 0.62% (0.00–2.00; CI 0.00–1.97). Air or high altitude accounted for 0.47% (0.00–3.01), and the remaining six categories each had a median share of 0.00%.

Country-specific D_GE4 shares in 2024 ranged from 0.00% in Denmark to 55.75% in Lithuania for industrial premises; from 0.00% in Denmark to 37.57% in Greece for commercial services and office areas; from 2.09% in Ireland to 24.91% in Greece for public areas; from 2.94% in the Netherlands to 59.79% in Denmark for construction sites; and from 0.00% in Switzerland to 27.89% in Norway for health and medical facilities. Among the FAT main-sample countries, public areas ranged from 0.00% in Iceland to 47.84% in Italy, industrial premises from 0.00% in Cyprus to 75.00% in Ireland, construction sites from 0.00% in Ireland to 80.00% in Iceland, agricultural areas from 0.00% in Denmark to 48.54% in Austria and commercial services and office areas from 0.00% in Cyprus to 20.67% in France. With the official reported total as denominator in 2024, the median D_GE4 shares were 34.35% for industrial premises, 18.34% for commercial services and office areas, 11.39% for public areas, 8.47% for construction sites and 5.50% for health and medical facilities; the median FAT shares were 26.30%, 19.72%, 18.17%, 7.85% and 3.27% for public areas, construction sites, industrial premises, agricultural areas and commercial services and office areas, respectively. The rank order of the 13 categories under the two denominators was identical for D_GE4 (Spearman ρ = 1.000) and nearly identical for FAT (ρ = 0.988).

### 3.3 2014 composition, pooled composition and annual medians

In the 2014 main sample of 26 countries, the median D_GE4 shares were 37.06% for industrial premises, 17.41% for commercial services and office areas, 13.10% for public areas, 9.48% for construction sites, 4.42% for health and medical facilities and 4.23% for agricultural areas; the median FAT shares were 34.75% for public areas, 19.46% for industrial premises, 18.63% for construction sites, 8.22% for agricultural areas and 3.77% for commercial services and office areas. The ordering of the 13 categories was stable between 2014 and 2024: Spearman ρ = 0.978 for both D_GE4 and FAT, with the same three leading categories in both years (industrial premises, commercial services and office areas, public areas for D_GE4; public areas, industrial premises, construction sites for FAT).

Table 3 shows the pooled main-sample composition over 2014–2024. Across 298 D_GE4 country-years in 29 countries, the median shares were 37.40% for industrial premises (Q1 26.36%; Q3 46.01%; CI 29.61–43.23), 16.78% for commercial services and office areas (13.91–21.04; CI 15.17–19.01), 12.81% for public areas (10.22–17.59; CI 11.16–16.30), 9.64% for construction sites (6.61–13.97; CI 7.63–12.53), 5.37% for health and medical facilities (3.37–8.00; CI 4.05–6.80), 3.51% for agricultural areas (2.50–4.57; CI 2.90–4.25) and 2.31% for residential areas (1.44–3.55; CI 1.70–3.14); the remaining categories each had a median at or below 0.83%. Across 298 FAT country-years, the median shares were 28.15% for public areas (Q1 20.00%; Q3 36.25%; CI 25.00–31.43), 21.18% for industrial premises (13.79–26.67; CI 18.12–23.15), 19.54% for construction sites (14.56–26.09; CI 17.17–22.14), 7.87% for agricultural areas (2.88–13.64; CI 6.12–10.13), 2.70% for commercial services and office areas (0.00–5.71; CI 1.85–3.85) and 0.62% for residential areas (0.00–2.50; CI 0.00–1.27); the remaining categories each had a median at or below 0.50%.

Table 4 shows the annual median shares with break-flagged country-years excluded. For D_GE4, the median industrial premises share was 37.06% in 2014 (n = 26) and 37.95% in 2024 (n = 28), with intermediate values between 35.16% and 40.28%; the median commercial services and office area share was 17.41% and 19.28% and the median public area share 13.10% and 13.83%. For FAT, the median public area share was 34.75% in 2014 and 27.14% in 2024, the median construction site share 18.63% and 21.49%, the median industrial premises share 19.46% and 21.52% and the median agricultural area share 8.22% and 9.09%. In 2020, 27 of 28 valid country-years carried a break-in-series flag, leaving one country-year for each severity category, so the 2020 row is shown for completeness only and was not interpreted.

### 3.4 Fatal versus non-fatal working-environment profile within country-years

Table 5 shows the within-country-year difference between the FAT share and the D_GE4 share. In 2024, 28 paired country-years were available. The pre-specified primary outcome P1, the FAT minus D_GE4 difference in the share of public areas, was +13.95 percentage points (Q1 5.67; Q3 20.48; bootstrap 95% CI 10.69–17.61), with a higher FAT share in 24 of 28 pairs and a lower share in 4 (Wilcoxon p = 0.0003, permutation p = 0.0001 for the mean and p = 0.0024 for the median, sign test p = 0.0002, BH q = 0.0006). The pre-specified primary outcome P2, the difference in the share of construction sites, was +10.86 points (Q1 2.72; Q3 18.78; CI 5.28–15.56), with 24 of 28 pairs higher and 4 lower (Wilcoxon p = 0.0002, permutation p < 0.0001 for the mean and p = 0.0005 for the median, sign test p = 0.0002, BH q = 0.0006). The pre-specified primary outcome P3, the difference in the share of industrial premises, was −16.70 points (Q1 −28.25; Q3 −8.99; CI −20.57 to −9.44), with 2 of 28 pairs higher, 25 lower and 1 tied (Wilcoxon p = 0.0003, permutation p = 0.0001 for the mean and p = 0.0005 for the median, sign test p < 0.0001, BH q = 0.0006). The FAT share was also higher for agricultural areas (+4.81 points; 22 of 28 pairs; q = 0.0004) and lower for commercial services and office areas (−14.25; 0 of 27; q < 0.0001), health and medical facilities (−5.69; 1 of 25; q = 0.0004), residential areas (−1.18; 6 of 22), sports facilities (−0.70; 3 of 22), other locations (−0.14; 2 of 18) and underground locations (−0.03; 7 of 16). For air or high altitude the median difference was +0.33 points (14 of 28 pairs; p = 0.0164, q = 0.0213), and for water-related locations −0.01 points (13 of 28; p = 0.2588).

The 2014 paired comparison (26 country-years) showed the same direction: +17.60 points for public areas (23 of 26 pairs higher; q = 0.0003), +8.22 for construction sites (20 of 26; q = 0.0306), +3.97 for agricultural areas (21 of 26; q = 0.0004), −19.81 for industrial premises (1 of 26; q = 0.0003), −13.51 for commercial services and office areas (1 of 26; q < 0.0001) and −4.34 for health and medical facilities (0 of 26; q < 0.0001). Across the pooled sample of 298 paired country-years in 29 countries, the median FAT minus D_GE4 difference was +15.28 points for public areas (Q1 6.03; Q3 21.74; CI 11.05–17.44; 255 of 298 pairs higher; country-mean test q = 0.0002), +9.00 for construction sites (CI 7.15–11.17; 246 of 298; q = 0.0006), +3.84 for agricultural areas (220 of 298; q < 0.0001), −17.69 for industrial premises (CI −20.70 to −12.77; 31 of 298; q < 0.0001), −13.49 for commercial services and office areas (5 of 298; q < 0.0001), −5.16 for health and medical facilities (4 of 298; q < 0.0001), −1.15 for residential areas (58 of 298) and −0.68 for sports facilities (37 of 298); the remaining categories each had a median difference between −0.06 and +0.10 points.

### 3.5 Changes between 2014 and 2024 and sensitivity analyses

Table 6 shows the 2014 to 2024 paired within-country change for the 25 countries valid in both years. For D_GE4, the pre-specified secondary outcome S2, the change in the industrial premises share, was −0.53 percentage points (Q1 −2.87; Q3 2.75; bootstrap 95% CI −2.71 to 1.34), with 11 countries increasing and 13 decreasing (Wilcoxon p = 0.4751, permutation p = 0.3010 for the mean and p = 0.5158 for the median, sign test p = 0.8388, BH q = 0.6547). The largest positive D_GE4 changes were +1.08 points for health and medical facilities (17 countries increasing, 6 decreasing; p = 0.0727, q = 0.2363), +0.79 for commercial services and office areas (16 increasing, 8 decreasing; p = 0.0719, q = 0.2363) and +0.37 for residential areas (19 increasing, 6 decreasing; p = 0.0615, q = 0.2363); negative changes were seen for industrial premises, construction sites (−0.53; 10 increasing, 15 decreasing), public areas (−0.50; 10 increasing, 15 decreasing) and agricultural areas (−0.31; 9 increasing, 15 decreasing). No category reached a BH q value below 0.05. For FAT, the pre-specified secondary outcome S3, the change in the construction site share, was +1.50 points (Q1 −3.11; Q3 10.71; CI −2.05 to 10.23), with 15 countries increasing and 9 decreasing (Wilcoxon p = 0.0814, permutation p = 0.0285 for the mean and p = 0.3804 for the median, sign test p = 0.3075, BH q = 0.6269); public areas changed by −1.25 points (9 increasing, 14 decreasing) and agricultural areas by +0.89 (13 increasing, 11 decreasing), while all other FAT categories had a median change of 0.00 points.

The primary paired differences were stable across sensitivity analyses. With the reported-total denominator in 2024 (28 pairs), the FAT minus D_GE4 difference was +13.25 points for public areas (24 of 28 pairs higher), +9.02 for construction sites (24 of 28) and −16.41 for industrial premises (2 of 28); in 2014 the corresponding values were +15.73 (23 of 26), +7.03 (21 of 26) and −18.59 (1 of 26). In the complete-pair subset of 2024 (15 pairs), the differences were +15.50 points for public areas (CI 12.04–18.18; 14 positive, 1 negative; p = 0.0008), +10.40 for construction sites (CI 2.72–18.78; p = 0.0022) and −19.33 for industrial premises (CI −28.81 to −9.15; p = 0.0022); in the 2014 complete-pair subset (17 pairs) the values were +15.91, +8.25 and −18.71 points. With a minimum of 20 fatal accidents in 2024 (22 countries), the differences were +15.07 points for public areas (CI 12.04–19.33; 20 positive, 2 negative; p = 0.0001), +9.60 for construction sites (CI 5.26–14.15; p = 0.0007) and −16.70 for industrial premises (p = 0.0024); the corresponding 2014 values (22 countries) were +17.36, +8.22 and −18.63 points. Excluding all break-flagged country-years left 264 pooled pairs, with differences of +15.33 points for public areas (226 of 264), +9.10 for construction sites (219 of 264), −18.04 for industrial premises (27 of 264) and −13.51 for commercial services and office areas. In 2020, reported separately (28 pairs, all break-flagged), the differences were +10.86 points for public areas (25 of 28), +7.04 for construction sites (22 of 28) and −14.80 for industrial premises (4 of 28). In the fixed panel of 25 countries, the 2024 median D_GE4 shares were 39.07% for industrial premises, 17.24% for commercial services and office areas, 13.21% for public areas, 9.81% for construction sites, 5.77% for health and medical facilities and 3.54% for agricultural areas; the corresponding FAT shares were 28.57%, 20.00%, 21.88%, 9.17%, 3.80% and 0.00% for public areas, construction sites, industrial premises, agricultural areas, commercial services and office areas and health and medical facilities. The 2014 and 2024 paired differences had the same sign in 10 of 13 categories (Spearman ρ = 0.962). With the fatal total as weight in 2024, the count-weighted mean paired difference was +17.34 points for public areas (CI 13.54–21.66), +8.30 for construction sites (CI 6.04–12.31), −12.90 for industrial premises (CI −20.37 to −7.06) and −13.81 for commercial services and office areas (CI −15.58 to −12.00). Among the 28 FAT main-sample countries in 2024, 5 countries had a public-area share of at least 40% and 4 of these had a Wilson lower limit below 40%; 8 countries had fewer than 20 fatal accidents in the 13 categories. The corresponding numbers were 4, 3 and 8 for construction sites and 3, 3 and 8 for industrial premises.

### 3.6 Count-weighted European aggregates and dispersion around them

The count-weighted European aggregate for 2024 (summed category counts divided by the summed 13-category denominator) gave D_GE4 shares of 35.85% for industrial premises, 20.35% for commercial services and office areas, 11.84% for public areas and 11.92% for construction sites, against country medians of 37.95%, 19.28%, 13.83% and 9.82%. For fatal accidents the count-weighted shares were 29.28% for public areas, 23.26% for industrial premises and 18.98% for construction sites, against country medians of 27.14%, 21.52% and 21.49% (Table 7). The corresponding 2014 count-weighted aggregates were 35.27%, 21.11%, 12.30% and 11.13% for D_GE4, and 33.65%, 19.98% and 18.71% for FAT. Country shares were widely dispersed around the weighted aggregate: in 2024 the D_GE4 industrial premises share was above the weighted aggregate in 15 of 28 countries and the FAT public-area share in 11 of 28 countries. With the official reported total as co-primary denominator, the 2024 median D_GE4 shares were 34.35% for industrial premises, 18.34% for commercial services and office areas, 11.39% for public areas, 8.47% for construction sites and 5.50% for health and medical facilities, and the median FAT shares were 26.30%, 19.72%, 18.17%, 7.85% and 3.27% for public areas, construction sites, industrial premises, agricultural areas and commercial services and office areas. Under the reported-total denominator the 2024 paired differences were +13.25 points for public areas, +9.02 for construction sites and −16.41 for industrial premises (Table 6). The count-weighted paired differences in 2024 were +17.34 points for public areas, +8.30 for construction sites and −12.90 for industrial premises; in 2014 they were +19.95, +8.16 and −17.42 points. Country-year data for all 341 cells are given in Table S1. Country shares were dispersed around the weighted aggregate (Table 8). In 2024 the median absolute deviation of country shares from the count-weighted aggregate was 5.9 percentage points for FAT public areas, 6.0 for construction sites and 8.2 for industrial premises (count-weighted absolute deviation 6.4, 4.5 and 4.8 points; mean absolute deviation 8.8, 12.8 and 10.8 points), and 3.4, 4.9 and 8.6 points for the corresponding D_GE4 categories. In 2024 the country share exceeded the aggregate in 11 of 28 countries for FAT public areas, 16 for construction sites and 10 for industrial premises, while 13, 12 and 11 countries lay within 5 points of the aggregate; for D_GE4 the counts above the aggregate were 16, 10 and 15 of 28.

### 3.7 Pooled paired differences accounting for repeated country-years

Table 9 reports the pooled FAT minus D_GE4 differences estimated with methods that allow for repeated country-years. For public areas the country-cluster mean difference with CR1 standard errors was +13.44 percentage points (95% CI 9.54–17.34; p < 0.0001), the exchangeable generalised estimating equation gave +12.86 points and the random-intercept mixed model +12.83 points (95% CI 8.66–16.99), with an intraclass correlation of 0.576. For construction sites the three estimates were +10.09 points (95% CI 4.86–15.31; p = 0.0005), +10.83 and +10.85 points (ICC 0.645); for industrial premises they were −15.61 points (95% CI −19.94 to −11.28; p < 0.0001), −15.09 and −15.09 points (ICC 0.521). Eight of the 13 categories (IND, CON, AGR, SERV, HLTH, PUB, HOM_IN and AIR) had 95% confidence intervals excluding zero in all three models. Excluding the 36 break-flagged pairs left 264 pairs and estimates of +13.66 points for public areas, +10.10 for construction sites and −15.69 for industrial premises, within 0.5 points of the main estimates. A joint test of ten year indicators was not significant for public areas (p = 0.0630) or industrial premises (p = 0.0785) but was for construction sites (p = 0.0073).

### 3.8 Small fatal counts and complete-report subsets

In the 2024 FAT main sample, 8 of 28 countries had a 13-category sum below 20 (CY, DK, EE, IE, IS, LU, MT, SI; 4 to 15 recorded fatal accidents). Under the Dirichlet-multinomial shrinkage model, with the concentration maximised by marginal likelihood at 38.15, the largest posterior shift was 0.5395, from 0.750 to 0.282 for industrial premises in Ireland and from 0.800 to 0.261 for construction sites in Iceland; zero-count cells received posterior means of 0.148–0.210 for industrial premises (4 countries), 0.172 for construction sites (1 country), 0.259–0.265 for public areas (2 countries), 0.065–0.098 for agricultural areas (5 countries) and 0.045–0.074 for commercial services and office areas (8 countries). The country median moved towards the weighted aggregate for fatal public areas (27.14% to 28.87%), construction sites (21.49% to 19.78%) and industrial premises (21.52% to 22.44%), and the ordering of the categories was unchanged. With a flat prior the public-area median fell to 24.27%, so the direction of shrinkage depends on the prior centre and the shrinkage is reported as a sensitivity check only. DerSimonian-Laird random-effects pooling on the logit scale gave 2024 fatal shares of 29.5% for public areas (95% CI 25.8–33.5; I² = 71.5%), 22.5% for construction sites (19.2–26.2; I² = 68.9%) and 22.7% for industrial premises (19.8–26.0; I² = 61.8%), of the same order as the count-weighted aggregates. D_GE4 contained no small-count country, and its largest shrinkage shift was 0.0024.

Table 10 summarises the complete-report subsets. In 2024, the median D_GE4 shares in the clean_ge4 subset of 25 countries and in the 15 complete pairs were 39.1% and 42.5% for industrial premises, 13.2% and 11.3% for public areas, and 9.8% and 7.6% for construction sites. The corresponding FAT medians in the clean_fat subset of 17 countries and in the 15 complete pairs were 22.5% and 22.5% for industrial premises, 29.6% and 29.6% for public areas, and 17.7% and 18.8% for construction sites. Rank correlations of the 13 categories with the main sample were 1.000 for D_GE4 clean_ge4, 0.995 for D_GE4 complete pairs and 0.972 for both FAT subsets, with a maximum absolute median difference of 4.6 points. Within the 15 complete pairs, the 2024 FAT minus D_GE4 difference was +15.5 points for public areas (p = 0.0008), +10.4 for construction sites (p = 0.0022) and −19.3 for industrial premises (p = 0.0022); the 2014 values in the 17 complete pairs were +15.9, +8.2 and −18.7 points.

---

## 4. Discussion

This descriptive ecological analysis of Eurostat ESAW data for 31 European countries found that the working-environment composition of recorded occupational injuries differed markedly by severity. In 2024, non-fatal accidents were concentrated in industrial premises (median 37.95% of the 13-category sum), commercial services and office areas (19.28%), public areas (13.83%) and construction sites (9.82%). Fatal accidents were concentrated in public areas (27.14%), industrial premises (21.52%), construction sites (21.49%) and agricultural areas (9.09%). Within the same country-year, the fatal profile exceeded the non-fatal profile by 13.95 percentage points for public areas and 10.86 points for construction sites, and was 16.70 points lower for industrial premises. Between 2014 and 2024, no category showed a BH-adjusted significant change; the largest median changes were +1.08 points for D_GE4 health and medical facilities and +1.50 points for FAT construction sites.

The official EU-level description of accidents at work reports a similar ranking: in its 2023 EU aggregate, non-fatal accidents were concentrated in industrial premises (32.0%), commercial services and office areas (17.8%), public areas (10.2%) and construction sites (10.2%), and fatal accidents in public areas (25.0%), industrial premises (19.8%), construction sites (16.9%) and agricultural areas (10.6%) (Eurostat, 2025). The present country-level analysis extends that product by quantifying the median share across 28 countries, its dispersion, the paired contrast between fatal and non-fatal profiles within the same country-year, and changes between 2014 and 2024. The paired contrast was large and consistent: public areas and construction sites had higher shares among fatal than among non-fatal accidents in 24 of 28 paired country-years in 2024, while industrial premises had lower shares in 25 of 28. This contrast is a difference in case composition. Because these shares are proportions of recorded accidents without an employment denominator, they cannot be read as the risk of an accident in a given working environment per worker; the contrast describes how the mix of places differs between accidents of different severity. Country shares were dispersed around the count-weighted European aggregate. In the 2024 main sample the country median exceeded the weighted share by 2.10 points for D_GE4 industrial premises (37.95% vs 35.85%) and was 2.14 points below it for FAT public areas (27.14% vs 29.28%); the D_GE4 industrial premises share ranged from 0.00% to 55.75% and the FAT public-area share from 0.00% to 47.84%. The count-weighted paired differences (+17.34, +8.30 and −12.90 points for public areas, construction sites and industrial premises) agreed in sign and were similar in size to the country medians (+13.95, +10.86 and −16.70 points), so the country-level and population-weighted summaries describe the same ordering and a wide country distribution rather than a homogeneous European profile.

The findings are consistent with single-country and sector studies. Studies of fatal and severe non-fatal accidents in industrial maintenance (Lind, 2008) and of the differential causation of fatal and non-fatal accidents (Salminen et al., 1992) report that fatal events involve different circumstances from non-fatal events, and single-country analyses describe fatal accidents in Spain (Fuentes-Bargues et al., 2023) and the Nordic countries (Gústafsson and Tómasson, 2011), as well as national accident statistics in Turkey (Çınar and Şensöğüt, 2023) and accidents in Slovak military forests (Allman et al., 2024). The fatal fall analysis in construction (Rafindadi et al., 2022) and the industry profile of work-related head injuries in Finland (Heimonen et al., 2023) show how severe events concentrate in particular places and sectors. The present analysis differs in covering all 13 available categories, both severity categories and 31 countries within one harmonised framework. Public areas and construction sites carry a higher share among fatal than non-fatal accidents, and agricultural areas also show a consistent excess among fatal accidents; this pattern is consistent with the severity of events occurring in public spaces and in construction and agricultural activities.

The contrast between fatal and non-fatal working-environment profiles must be read alongside measurement features of the source. The reliability and validity of ESAW variable coding have been questioned (Molinero-Ruiz et al., 2015), the information value and coding limits of official accident investigation reports have been described (Salguero-Caparrós et al., 2015), under-reporting of non-fatal injuries varies with employment conditions (Kreshpaj et al., 2021), and cross-country differences in accident rates have been related to economic and working conditions (Castaldo et al., 2023; Coelho, 2020). Previous analyses of Eurostat accident statistics have described overall counts and rates (Rađenović, 2023) and the association between national social and working conditions and fatal and non-fatal accidents (Coelho, 2017, 2020); the present study describes the place composition of those recorded accidents rather than their rates. National reporting systems differ in how the working environment is recorded and classified, and the no-information share was above 20% in some countries, particularly for fatal accidents. The direction and statistical significance of the primary differences were unchanged across the two denominators, the complete-report subsets, the 20-fatal-accident threshold and the exclusion of break-flagged country-years, but the magnitude of the fatal composition estimates depends on which countries and denominators are used.

The 2014 to 2024 change in composition was modest. For non-fatal accidents, the largest median change was +1.08 points for health and medical facilities with 17 of 25 countries increasing, and for fatal accidents +1.50 points for construction sites with 15 of 25 countries increasing; neither reached a BH-adjusted significance threshold. The 2014 and 2024 paired differences had the same sign in 10 of 13 categories, with a high rank correlation (ρ = 0.962), and the order of the 13 categories was stable between the two years (ρ = 0.978 for both severity categories). Several explanations are possible and cannot be distinguished with these data: changes in reporting and coding practice, changes in the activity composition of the covered economy, the 2020 break in series, and genuine changes in the distribution of accident locations could each produce a shift of this size. The change should therefore be read as a change in the recorded composition rather than as evidence of a change in accident risk.

Completeness of the working-environment variable was lower than that of the industry variable in the same data source, particularly for fatal accidents. Across all valid country-years, the median D_GE4 coverage ratio was 99.28% and the no-information share 0.72%, whereas for FAT the median coverage ratio was 100.00% and the no-information share 0.00%, with 17.79% of FAT country-years exceeding 20% and a maximum of 87.88% (Norway). In 2024, six valid FAT countries recorded fewer than 20 fatal accidents, and the country-level fatal total had a median of 42. The country median FAT public-area share was 27.14% in the main sample, 29.63% in the clean_fat subset of 17 countries and 28.57% in the fixed 25-country panel; the 2024 paired differences were +13.95, +15.50 and +15.07 points for public areas and +10.86, +10.40 and +9.60 points for construction sites in the main, complete-pair and fat_ge20 samples. Wilson intervals show that several country-level shares are estimated from small fatal counts. The direction and statistical significance of the primary differences were unchanged across these subsets and across the two denominators, while the magnitude of the fatal composition estimates depends on which countries and denominators are included. Accounting for repeated country-years within countries left the pooled contrast unchanged: the country-cluster CR1, generalised-estimating-equation and mixed-model estimates agreed within 0.6 points for public areas, construction sites and industrial premises, and the 95% confidence intervals excluded zero in all three models for eight of the 13 categories. A Dirichlet-multinomial shrinkage for the eight countries with small fatal counts and random-effects logit pooling gave shares of the same order as the count-weighted aggregates and did not reorder the leading categories, although the direction of shrinkage depended on the prior centre. The complete-report subsets reproduced the ranking of the main sample, with a rank correlation of at least 0.972.

Several aspects of measurement limit what can be concluded. First, working-environment codes reflect national recording and classification practice, and the no-information category was not imputed. Second, a break-in-series flag was present in 36 paired country-years, almost all in 2020, and the 2020 row was reported separately because only one country-year remained unflagged. Third, the dataset covers all economic activities combined (NACE total), so the composition cannot be separated by NACE sector. Fourth, the counts have no employment denominator, so shares describe the composition of recorded accidents and not accident risk or incidence per worker. Fifth, the data are published annual aggregates with a small number of qualifying countries in some years, including 28 countries for both severity categories in 2024 and 26 in 2014. Sixth, the fatal and non-fatal definitions refer to death within one year and more than three calendar days of absence, respectively, so the two severity categories are not interchangeable measures of severity.

### Limitations

This is an ecological analysis of published aggregate statistics and cannot estimate individual-level risk, occupational exposure or causal effects of national policies. The working-environment classification is limited to 13 categories and the activity dimension to the all-industry total, and no age, sex or occupation dimension was analysed. Coverage of the working-environment variable was incomplete in a minority of country-years, the main analysis used the 13-category sum as denominator without an inclusion threshold, and the complete-report subset was restricted to country-years with a no-information share of at most 20% and at least 20 fatal accidents. No information on reporting-system quality, employment structure, self-employment coverage or accident mechanism was included. The analysis plan was internal and was not publicly registered, and STROBE reporting was followed where applicable (von Elm et al., 2007). Because the extraction was restricted to the all-industry total (nace_r2 = TOTAL), the estimates do not adjust for national industry mix or employment structure, and sector-level composition cannot be derived from them; a sector-stratified extraction is a separate question outside the scope of this all-industry descriptive analysis. Several fatal shares rest on small counts; the Dirichlet-multinomial shrinkage and random-effects logit pooling reported above gave shares of the same order as the count-weighted aggregates but did not replace the main country medians and count-weighted aggregates.

### Conclusions

Across 31 European countries in 2014–2024, recorded non-fatal occupational injuries were concentrated in industrial premises, commercial services and office areas and public areas, whereas fatal accidents were concentrated in public areas, industrial premises, construction sites and agricultural areas. Within the same country-year, the fatal working-environment profile differed markedly from the non-fatal profile in the same direction across countries and years, and the composition changed little between 2014 and 2024. Comparisons of occupational accidents by working environment should report the no-information share, small fatal counts and break-in-series flags on which composition shares rest.

---

## DECLARATIONS

- **Ethics approval and consent to participate:** [To be completed in submission version: publicly available aggregate Eurostat statistics; no individual-level data.]
- **Consent for publication:** Not applicable (no individual-level data).
- **Availability of data and materials:** Eurostat ESAW data are available from https://ec.europa.eu/eurostat/databrowser/ (indicator hsw_ph3_02). The complete country-year supplementary table is provided as Table S1. Derived datasets, analysis scripts and results will be deposited in a public repository.
- **Competing interests:** [To be completed.]
- **Funding:** [To be completed.]
- **Authors' contributions:** [To be completed.]
- **Acknowledgements:** [To be completed.]
- **Use of artificial intelligence or AI-assisted technologies:** [To be completed.]
- **Reporting guideline:** STROBE (von Elm et al., 2007); a STROBE checklist will accompany the submission.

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
| 2014 main sample | D_GE4 26 countries; FAT 26 countries |
| 2024 main sample | D_GE4 28 countries; FAT 28 countries |
| 2024 complete-report subset | clean_ge4 25 countries; clean_fat 17 countries; complete pairs 15 |
| 2014 complete-report subset | clean_ge4 23 countries; clean_fat 17 countries; complete pairs 17 |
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
| 2024 countries with FAT count <10 / <20 / <30 | 4 / 6 / 11 |
| 2024 countries with no-information share > 20% | D_GE4: DK, FR, NO; FAT: DK, FI, HR, IE, IT |

Coverage ratio = 13-category sum divided by the severity-specific total count. Valid country-years = total count reported and 13-category sum > 0. Complete-report subset = valid country-years with no-information share ≤ 20%; for FAT, additionally at least 20 fatal accidents. Complete pairs = country-years in which both severity categories met the complete-report criteria. Belgium and Sweden had a 13-category sum of zero throughout; the United Kingdom had no data from 2020 onward.

### Table 2. Working-environment composition in 2024, main sample (13-category sum denominator)

**Panel A. Median percentage share (Q1–Q3) and 95% bootstrap CI**

| Working environment | D_GE4 main (n = 28) | FAT main (n = 28) |
|---|---|---|
| IND Industrial premises | 37.95% (26.80–42.56), CI 30.07–41.81 | 21.52% (13.33–25.00), CI 14.81–23.68 |
| SERV Commercial services and office areas | 19.28% (15.54–20.56), CI 16.06–19.54 | 3.90% (0.00–5.56), CI 1.45–5.23 |
| PUB Public areas | 13.83% (10.53–17.59), CI 11.05–16.65 | 27.14% (20.39–32.13), CI 24.24–31.04 |
| CON Construction sites | 9.82% (6.33–13.29), CI 7.13–12.92 | 21.49% (14.56–28.75), CI 15.77–25.46 |
| HLTH Health and medical facilities | 5.83% (3.81–7.39), CI 4.89–7.17 | 0.00% (0.00–0.00), CI 0.00–0.00 |
| AGR Agricultural, forestry and fishery areas | 3.13% (1.89–4.54), CI 2.30–4.43 | 9.09% (3.70–13.92), CI 6.16–12.82 |
| HOM_IN Residential areas | 2.61% (1.52–3.63), CI 1.73–3.22 | 0.62% (0.00–2.00), CI 0.00–1.97 |
| SPRT Sports facilities | 0.87% (0.57–1.95), CI 0.66–1.68 | 0.00% (0.00–0.00), CI 0.00–0.00 |
| WTR Water or water-related locations | 0.49% (0.07–0.83), CI 0.13–0.67 | 0.00% (0.00–1.56), CI 0.00–1.23 |
| OTH Other locations not elsewhere classified | 0.33% (0.00–1.90), CI 0.02–0.73 | 0.00% (0.00–0.00), CI 0.00–0.00 |
| AIR Air or high altitude | 0.26% (0.11–0.39), CI 0.17–0.33 | 0.47% (0.00–3.01), CI 0.00–2.58 |
| UNDGRD Underground locations | 0.09% (0.03–0.21), CI 0.05–0.13 | 0.00% (0.00–0.00), CI 0.00–0.00 |
| HPR High-pressure environments | 0.00% (0.00–0.01), CI 0.00–0.00 | 0.00% (0.00–0.00), CI 0.00–0.00 |

**Panel B. Rank order under the main denominator and median share under the reported-total denominator**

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

Rank order of the 13 categories under the main 13-category denominator (rank 1 = highest median share), with the median share under the official reported-total denominator. Spearman ρ between main-denominator and reported-total rank orders: 1.000 (D_GE4), 0.988 (FAT).

### Table 3. Composition of the 2014 main sample and of the pooled main sample, 13-category sum denominator

| Working environment | 2014 D_GE4 (n = 26) | 2014 FAT (n = 26) | Pooled D_GE4 (n = 298) | Pooled FAT (n = 298) |
|---|---|---|---|---|
| IND Industrial premises | 37.06% (26.85–44.56) | 19.46% (14.29–22.22) | 37.40% (26.36–46.01), CI 29.61–43.23 | 21.18% (13.79–26.67), CI 18.12–23.15 |
| SERV Commercial services and office areas | 17.41% (13.71–20.49) | 3.77% (1.79–6.08) | 16.78% (13.91–21.04), CI 15.17–19.01 | 2.70% (0.00–5.71), CI 1.85–3.85 |
| PUB Public areas | 13.10% (10.56–18.19) | 34.75% (25.68–38.46) | 12.81% (10.22–17.59), CI 11.16–16.30 | 28.15% (20.00–36.25), CI 25.00–31.43 |
| CON Construction sites | 9.48% (6.20–13.47) | 18.63% (14.63–21.30) | 9.64% (6.61–13.97), CI 7.63–12.53 | 19.54% (14.56–26.09), CI 17.17–22.14 |
| HLTH Health and medical facilities | 4.42% (3.37–6.62) | 0.00% (0.00–0.37) | 5.37% (3.37–8.00), CI 4.05–6.80 | 0.00% (0.00–0.38), CI 0.00–0.00 |
| AGR Agricultural, forestry and fishery areas | 4.23% (2.48–4.90) | 8.22% (3.04–13.60) | 3.51% (2.50–4.57), CI 2.90–4.25 | 7.87% (2.88–13.64), CI 6.12–10.13 |
| HOM_IN Residential areas | 2.26% (1.39–3.42) | 1.17% (0.00–2.44) | 2.31% (1.44–3.55), CI 1.70–3.14 | 0.62% (0.00–2.50), CI 0.00–1.27 |
| SPRT Sports facilities | 0.85% (0.63–1.83) | 0.00% (0.00–0.00) | 0.83% (0.50–1.75), CI 0.66–1.40 | 0.00% (0.00–0.34), CI 0.00–0.00 |
| WTR Water or water-related locations | 0.27% (0.12–0.85) | 0.37% (0.00–3.77) | 0.35% (0.10–0.78), CI 0.15–0.64 | 0.27% (0.00–3.32), CI 0.00–1.24 |
| OTH Other locations not elsewhere classified | 0.33% (0.06–1.46) | 0.00% (0.00–1.23) | 0.27% (0.01–1.15), CI 0.08–0.66 | 0.00% (0.00–0.62), CI 0.00–0.00 |
| AIR Air or high altitude | 0.36% (0.16–0.51) | 0.42% (0.00–4.40) | 0.25% (0.13–0.49), CI 0.18–0.36 | 0.50% (0.00–2.94), CI 0.00–1.69 |
| UNDGRD Underground locations | 0.10% (0.02–0.44) | 0.00% (0.00–0.37) | 0.09% (0.02–0.37), CI 0.05–0.17 | 0.00% (0.00–0.71), CI 0.00–0.00 |
| HPR High-pressure environments | 0.00% (0.00–0.02) | 0.00% (0.00–0.00) | 0.00% (0.00–0.02), CI 0.00–0.01 | 0.00% (0.00–0.00), CI 0.00–0.00 |

Values are median percentage share (Q1–Q3); pooled columns additionally give the bootstrap 95% CI.

### Table 4. Median annual shares of the leading working-environment categories, 2014–2024 (13-category sum denominator, break-flagged country-years excluded)

| Year | D_GE4 n | IND | SERV | PUB | CON | FAT n | PUB | CON | IND | AGR |
|---|---|---|---|---|---|---|---|---|---|---|
| 2014 | 26 | 37.06% | 17.41% | 13.10% | 9.48% | 26 | 34.75% | 18.63% | 19.46% | 8.22% |
| 2015 | 26 | 36.02% | 16.88% | 12.91% | 10.05% | 26 | 30.60% | 19.45% | 23.15% | 6.84% |
| 2016 | 26 | 37.01% | 17.34% | 13.49% | 8.54% | 26 | 32.67% | 17.60% | 19.23% | 11.21% |
| 2017 | 23 | 38.15% | 16.63% | 13.48% | 8.23% | 23 | 27.50% | 17.03% | 20.83% | 9.52% |
| 2018 | 27 | 39.81% | 17.40% | 12.96% | 8.56% | 27 | 27.49% | 18.39% | 23.08% | 8.57% |
| 2019 | 26 | 40.28% | 16.17% | 13.18% | 8.84% | 26 | 28.36% | 22.63% | 19.51% | 7.41% |
| 2020 | 1 | — | — | — | — | 1 | — | — | — | — |
| 2021 | 28 | 37.68% | 14.75% | 12.29% | 9.19% | 28 | 28.38% | 19.49% | 22.40% | 5.07% |
| 2022 | 27 | 35.16% | 15.21% | 11.97% | 9.82% | 27 | 25.56% | 22.22% | 20.00% | 8.00% |
| 2023 | 26 | 39.68% | 17.16% | 12.68% | 10.33% | 26 | 29.51% | 19.44% | 21.43% | 7.46% |
| 2024 | 28 | 37.95% | 19.28% | 13.83% | 9.82% | 28 | 27.14% | 21.49% | 21.52% | 9.09% |

In 2020, 27 of 28 valid country-years carried a break-in-series flag, leaving one unflagged country-year for each severity category; the 2020 row is shown for completeness only and was not interpreted.

### Table 5. Within-country-year difference between FAT and D_GE4 shares (percentage points), 2024, 2014 and pooled main sample (13-category sum denominator)

| Working environment | 2024 (n = 28): median (Q1–Q3), +/−, CI | 2024 p (q) | 2014 (n = 26): median (Q1–Q3), +/−, CI | 2014 p (q) | Pooled (n = 298): median (Q1–Q3), CI |
|---|---|---|---|---|---|
| PUB Public areas | +13.95 (5.67–20.48), 24/4, 10.69–17.61 | 0.0003 (0.0006) | +17.60 (11.05–25.36), 23/3, 12.99–24.28 | 0.0001 (0.0003) | +15.28 (6.03–21.74), 11.05–17.44 |
| CON Construction sites | +10.86 (2.72–18.78), 24/4, 5.28–15.56 | 0.0002 (0.0006) | +8.22 (4.06–9.96), 20/6, 5.78–9.84 | 0.0188 (0.0306) | +9.00 (3.08–14.75), 7.15–11.17 |
| IND Industrial premises | −16.70 (−28.25 to −8.99), 2/25, −20.57 to −9.44 | 0.0003 (0.0006) | −19.81 (−26.02 to −9.80), 1/24, −25.34 to −13.59 | 0.0001 (0.0003) | −17.69 (−25.11 to −8.06), −20.70 to −12.77 |
| AGR Agricultural, forestry and fishery areas | +4.81 (0.68–8.93), 22/5, 2.32–8.13 | 0.0001 (0.0004) | +3.97 (0.72–8.54), 21/4, 1.58–7.45 | 0.0002 (0.0004) | +3.84 (0.00–9.19), 2.32–5.50 |
| SERV Commercial services and office areas | −14.25 (−19.15 to −11.51), 0/27, −16.17 to −11.83 | <0.0001 (<0.0001) | −13.51 (−15.94 to −10.09), 1/24, −14.62 to −10.63 | <0.0001 (<0.0001) | −13.49 (−17.67 to −10.32), −14.83 to −12.47 |
| HLTH Health and medical facilities | −5.69 (−7.06 to −4.05), 1/25, −6.71 to −4.89 | 0.0001 (0.0004) | −4.34 (−7.62 to −3.37), 0/24, −6.24 to −3.39 | <0.0001 (<0.0001) | −5.16 (−7.56 to −3.16), −6.11 to −3.79 |
| HOM_IN Residential areas | −1.18 (−2.61 to −0.42), 6/22, −2.05 to −0.77 | 0.0101 (0.0146) | −0.96 (−1.85 to −0.38), 7/19, −1.47 to −0.39 | 0.0019 (0.0035) | −1.15 (−2.32 to −0.35), −1.80 to −0.98 |
| SPRT Sports facilities | −0.70 (−1.78 to −0.37), 3/22, −1.31 to −0.57 | 0.0017 (0.0032) | −0.82 (−1.83 to −0.57), 1/24, −1.52 to −0.60 | <0.0001 (<0.0001) | −0.68 (−1.31 to −0.17), −0.88 to −0.46 |
| WTR Water or water-related locations | −0.01 (−0.52 to 1.08), 13/14, −0.26 to 0.96 | 0.2588 (0.3059) | +0.09 (−0.12 to 3.31), 13/12, −0.09 to 2.29 | 0.0450 (0.0644) | +0.10 (−0.14 to 2.58), −0.05 to 0.94 |
| AIR Air or high altitude | +0.33 (−0.30 to 2.77), 14/12, −0.20 to 2.32 | 0.0164 (0.0213) | −0.04 (−0.34 to 1.69), 12/14, −0.22 to 1.31 | 0.1183 (0.1282) | +0.01 (−0.20 to 2.40), −0.07 to 1.29 |
| UNDGRD Underground locations | −0.03 (−0.13 to 0.00), 7/16, −0.10 to 0.00 | 0.8078 (0.8078) | −0.02 (−0.24 to 0.18), 9/14, −0.10 to 0.17 | 0.8078 (0.8078) | −0.02 (−0.12 to 0.18), −0.06 to 0.00 |
| HPR High-pressure environments | 0.00 (−0.00 to 0.00), 3/10, −0.00 to 0.00 | 0.5066 (0.5488) | 0.00 (−0.02 to 0.00), 2/12, −0.01 to 0.00 | 0.0962 (0.1137) | 0.00 (−0.01 to 0.00), −0.00 to 0.00 |
| OTH Other locations not elsewhere classified | −0.14 (−0.69 to 0.00), 2/18, −0.55 to 0.00 | 0.0090 (0.0146) | −0.10 (−0.85 to 0.00), 5/17, −0.57 to 0.00 | 0.0495 (0.0644) | −0.06 (−0.49 to 0.00), −0.27 to 0.00 |

+ / − = number of country pairs with a higher / lower FAT share; 2024 n = 28 pairs, 2014 n = 26 pairs, pooled n = 298 pairs (country-mean tests for pooled, q based on country-mean Wilcoxon p). p = Wilcoxon signed-rank test; q = Benjamini–Hochberg value within the 13 categories; CI = bootstrap 95% confidence interval for the median difference.

### Table 6. Sensitivity analyses of the primary paired differences and of the 2014 to 2024 changes (percentage points)

| Analysis | n | PUB FAT−D_GE4 | CON FAT−D_GE4 | IND FAT−D_GE4 | p (PUB / CON / IND) |
|---|---|---|---|---|---|
| 2024 main, 13-category denominator | 28 | +13.95 | +10.86 | −16.70 | 0.0003 / 0.0002 / 0.0003 |
| 2024 reported-total denominator | 28 | +13.25 | +9.02 | −16.41 | <0.0001 / 0.0002 / <0.0001 |
| 2024 complete pairs | 15 | +15.50 | +10.40 | −19.33 | 0.0008 / 0.0022 / 0.0022 |
| 2024 FAT ≥ 20 | 22 | +15.07 | +9.60 | −16.70 | 0.0001 / 0.0007 / 0.0024 |
| 2024 count-weighted mean | 28 | +17.34 | +8.30 | −12.90 | — |
| 2014 main, 13-category denominator | 26 | +17.60 | +8.22 | −19.81 | 0.0001 / 0.0188 / 0.0001 |
| 2014 reported-total denominator | 26 | +15.73 | +7.03 | −18.59 | <0.0001 / <0.0001 / <0.0001 |
| 2014 complete pairs | 17 | +15.91 | +8.25 | −18.71 | 0.0004 / 0.0026 / 0.0014 |
| 2014 FAT ≥ 20 | 22 | +17.36 | +8.22 | −18.63 | 0.0001 / 0.0203 / 0.0003 |
| Pooled main, break flags excluded | 264 | +15.33 | +9.10 | −18.04 | — |
| 2020 only (all break-flagged) | 28 | +10.86 | +7.04 | −14.80 | — |
| 2014→2024 D_GE4 IND change | 25 | — | — | −0.53 | 0.4751 (Wilcoxon) |
| 2014→2024 FAT CON change | 25 | — | +1.50 | — | 0.0814 (Wilcoxon) |

Count-weighted values are means with the fatal total as weight. Main 2024 values are medians from Table 5. 2014–2024 changes are from the 25 countries valid in both years.

### Table 7. Count-weighted European aggregate shares and unweighted country medians, 2024 and 2014 (main sample; 13-category sum denominator; %)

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

n = 28 countries in 2024 and 26 in 2014 for both severity categories. Weighted = summed category counts divided by the summed 13-category denominator across countries (official reported totals as weights); median = unweighted country median as in Tables 2 and 3. Weighted sums over the 13 categories equal 100% by construction.

### Table 8. Dispersion of 2024 country shares around the count-weighted European aggregate (percentage points; main sample; 13-category sum denominator)

| Working environment | D_GE4 MAD | D_GE4 meanAD | D_GE4 > aggregate | D_GE4 within 5 pp | FAT MAD | FAT meanAD | FAT > aggregate | FAT within 5 pp |
|---|---|---|---|---|---|---|---|---|
| IND Industrial premises | 8.6 | 10.0 | 15/28 | 9/28 | 8.2 | 10.8 | 10/28 | 11/28 |
| CON Construction sites | 4.9 | 7.0 | 10/28 | 14/28 | 6.0 | 12.8 | 16/28 | 12/28 |
| AGR Agricultural, forestry and fishery areas | 2.6 | 2.5 | 5/28 | 26/28 | 4.9 | 7.7 | 10/28 | 15/28 |
| SERV Commercial services and office areas | 4.2 | 5.5 | 8/28 | 19/28 | 5.4 | 5.3 | 5/28 | 13/28 |
| HLTH Health and medical facilities | 2.1 | 3.6 | 10/28 | 23/28 | 1.0 | 1.8 | 4/28 | 27/28 |
| PUB Public areas | 3.4 | 4.2 | 16/28 | 18/28 | 5.9 | 8.8 | 11/28 | 13/28 |
| HOM_IN Residential areas | 1.4 | 1.7 | 9/28 | 27/28 | 2.8 | 2.0 | 6/28 | 28/28 |
| SPRT Sports facilities | 1.0 | 0.9 | 9/28 | 28/28 | 0.4 | 0.5 | 6/28 | 28/28 |
| AIR Air or high altitude | 0.2 | 0.3 | 7/28 | 28/28 | 2.1 | 2.1 | 10/28 | 26/28 |
| UNDGRD Underground locations | 0.1 | 0.4 | 8/28 | 28/28 | 1.0 | 1.1 | 4/28 | 27/28 |
| WTR Water or water-related locations | 0.3 | 0.4 | 16/28 | 28/28 | 1.5 | 2.4 | 8/28 | 24/28 |
| HPR High-pressure environments | 0.0 | 0.0 | 5/28 | 28/28 | 0.1 | 0.3 | 3/28 | 28/28 |
| OTH Other locations not elsewhere classified | 1.5 | 2.9 | 8/28 | 24/28 | 0.7 | 2.2 | 5/28 | 26/28 |

MAD = median absolute deviation of country shares from the count-weighted aggregate; meanAD = mean absolute deviation; > aggregate = number of countries with a share above the aggregate; within 5 pp = number of countries within 5 percentage points of the aggregate. n = 28 countries in 2024 for both severity categories. Count-weighted absolute deviations for FAT public areas, construction sites and industrial premises were 6.4, 4.5 and 4.8 points and for D_GE4 2.4, 3.4 and 5.6 points.

### Table 9. Pooled FAT minus D_GE4 difference in working-environment shares (298 paired country-years, 29 countries, percentage points) with methods accounting for repeated observations

| Working environment | Mean difference | Country-cluster OLS (CR1) (95% CI), p | GEE beta | Mixed model (95% CI), ICC | Break-flagged pairs excluded (95% CI) |
|---|---|---|---|---|---|
| IND Industrial premises | -15.61 | -15.61 (-19.94 to -11.28), p < 0.0001 | -15.09 | -15.09 (-19.13 to -11.06), ICC 0.521 | -15.69 (-20.07 to -11.30) |
| CON Construction sites | +10.09 | +10.09 (+4.86 to +15.31), p = 0.0005 | +10.83 | +10.85 (+5.59 to +16.10), ICC 0.645 | +10.10 (+4.69 to +15.50) |
| AGR Agricultural, forestry and fishery areas | +6.76 | +6.76 (+3.45 to +10.06), p = 0.0003 | +6.49 | +6.49 (+3.45 to +9.53), ICC 0.621 | +7.00 (+3.63 to +10.38) |
| SERV Commercial services and office areas | -13.72 | -13.72 (-16.16 to -11.28), p < 0.0001 | -14.06 | -14.06 (-16.40 to -11.73), ICC 0.651 | -13.83 (-16.43 to -11.23) |
| HLTH Health and medical facilities | -5.88 | -5.88 (-7.61 to -4.15), p < 0.0001 | -6.09 | -6.10 (-7.79 to -4.40), ICC 0.671 | -5.77 (-7.47 to -4.07) |
| PUB Public areas | +13.44 | +13.44 (+9.54 to +17.34), p < 0.0001 | +12.86 | +12.83 (+8.66 to +16.99), ICC 0.576 | +13.66 (+9.72 to +17.60) |
| HOM_IN Residential areas | -1.37 | -1.37 (-2.42 to -0.32), p = 0.0121 | -1.39 | -1.39 (-2.34 to -0.43), ICC 0.471 | -1.35 (-2.36 to -0.33) |
| SPRT Sports facilities | -0.45 | -0.45 (-0.86 to -0.05), p = 0.0281 | -0.44 | -0.42 (-0.85 to +0.01), ICC 0.051 | -0.43 (-0.88 to +0.01) |
| AIR Air or high altitude | +2.07 | +2.07 (+1.18 to +2.96), p < 0.0001 | +2.08 | +2.08 (+1.23 to +2.93), ICC 0.201 | +2.06 (+1.09 to +3.04) |
| UNDGRD Underground locations | +0.45 | +0.45 (-0.02 to +0.92), p = 0.0612 | +0.43 | +0.43 (+0.00 to +0.86), ICC 0.337 | +0.46 (-0.03 to +0.96) |
| WTR Water or water-related locations | +4.36 | +4.36 (-1.08 to +9.80), p = 0.1118 | +4.13 | +4.13 (-0.76 to +9.02), ICC 0.826 | +4.03 (-0.67 to +8.74) |
| HPR High-pressure environments | +0.09 | +0.09 (-0.04 to +0.23), p = 0.1640 | +0.09 | +0.09 (-0.04 to +0.23), ICC 0.000 | +0.11 (-0.04 to +0.26) |
| OTH Other locations not elsewhere classified | -0.22 | -0.22 (-2.30 to +1.87), p = 0.8337 | +0.01 | +0.01 (-2.05 to +2.08), ICC 0.517 | -0.36 (-2.12 to +1.41) |

OLS = ordinary least squares with CR1 country-cluster standard errors and t distribution with 28 degrees of freedom; GEE = Gaussian generalised estimating equation with exchangeable working correlation clustered by country; mixed model = linear mixed model with country random intercept (profile REML); ICC = intraclass correlation. The mean difference is the unweighted mean over the 298 country-year pairs. Excluding break-flagged pairs leaves 264 pairs. Joint Wald p for year fixed effects: public areas 0.0630, construction sites 0.0073, industrial premises 0.0785.

### Table 10. Complete-report subsets: composition in 2024 and paired differences within complete pairs (13-category sum denominator)

**Panel A. Median percentage share in 2024, main sample, complete-report subset and complete pairs**

| Working environment | D_GE4 main (n = 28) | D_GE4 clean_ge4 (n = 25) | D_GE4 complete pair (n = 15) | FAT main (n = 28) | FAT clean_fat (n = 17) | FAT complete pair (n = 15) |
|---|---|---|---|---|---|---|
| PUB Public areas | 13.8% | 13.2% | 11.3% | 27.1% | 29.6% | 29.6% |
| CON Construction sites | 9.8% | 9.8% | 7.6% | 21.5% | 17.7% | 18.8% |
| IND Industrial premises | 38.0% | 39.1% | 42.5% | 21.5% | 22.5% | 22.5% |
| AGR Agricultural, forestry and fishery areas | 3.1% | 3.3% | 3.9% | 9.1% | 9.3% | 9.6% |
| SERV Commercial services and office areas | 19.3% | 19.4% | 16.8% | 3.9% | 4.5% | 4.0% |
| HLTH Health and medical facilities | 5.8% | 5.8% | 5.2% | 0.0% | 0.0% | 0.0% |

**Panel B. FAT minus D_GE4 paired difference within complete pairs, 2024 (n = 15) and 2014 (n = 17)**

| Working environment | 2024 median (Q1–Q3), +/-, CI | 2024 p (q) | 2014 median (Q1–Q3), +/-, CI | 2014 p (q) |
|---|---|---|---|---|
| PUB Public areas | +15.5 (+12.0 to +18.2), 14/1, +12.0 to +18.2 | 0.0008 (0.0033) | +15.9 (+11.0 to +23.9), 16/1, +11.0 to +23.9 | 0.0004 (0.0013) |
| CON Construction sites | +10.4 (+2.7 to +15.7), 13/2, +2.7 to +18.8 | 0.0022 (0.0048) | +8.2 (+6.0 to +11.2), 14/3, +6.0 to +11.2 | 0.0026 (0.0048) |
| IND Industrial premises | -19.3 (-28.8 to -9.7), 1/14, -28.8 to -9.1 | 0.0022 (0.0048) | -18.7 (-25.3 to -9.8), 1/16, -25.3 to -9.8 | 0.0014 (0.0030) |
| AGR Agricultural, forestry and fishery areas | +7.7 (+4.3 to +9.6), 14/1, +4.7 to +11.1 | 0.0008 (0.0033) | +5.5 (+2.3 to +10.6), 16/1, +2.3 to +10.6 | 0.0004 (0.0013) |
| SERV Commercial services and office areas | -14.2 (-16.6 to -11.9), 0/15, -16.6 to -11.7 | 0.0007 (0.0033) | -14.2 (-18.1 to -13.0), 0/17, -18.1 to -13.0 | 0.0003 (0.0013) |
| HLTH Health and medical facilities | -5.2 (-6.7 to -4.1), 0/14, -6.3 to -4.1 | 0.0010 (0.0033) | -4.4 (-6.5 to -3.0), 0/16, -6.5 to -3.0 | 0.0004 (0.0013) |

clean_ge4 = valid country-years with no-information share at most 20%; clean_fat additionally requires at least 20 fatal accidents; complete pair = both severity categories meeting the complete-report criteria. Panel B reports the within-country-year FAT minus D_GE4 difference (percentage points); + / - = number of pairs with a higher / lower FAT share; CI = bootstrap 95% confidence interval for the median difference; p = Wilcoxon signed-rank test; q = Benjamini–Hochberg value within the 13 categories. Rank correlation with the 2024 main sample across the 13 categories: D_GE4 clean_ge4 1.000, D_GE4 complete pairs 0.995, FAT clean_fat 0.972, FAT complete pairs 0.972.

---

## Figure legends

**Figure 1.** Sample construction flow of country-years, Eurostat ESAW hsw_ph3_02, 31 countries, 2014–2024. The 341 country-year grid (31 countries × 11 years) was restricted to valid country-years (total > 0 and 13-category sum > 0; 298 each for D_GE4 and FAT), the complete-report subsets (no-information share ≤ 20%; for FAT also ≥ 20 fatal accidents) and complete pairs; the 2024 FAT ≥ 20 branch (22 countries) is shown. Belgium and Sweden had a 13-category sum of zero throughout, and the United Kingdom had no data from 2020 onward.

**Figure 2.** Working-environment composition in 2024 (main sample, 28 countries; 13-category sum denominator). Median percentage shares with interquartile ranges and bootstrap 95% confidence intervals for the 13 categories, shown separately for non-fatal accidents with more than three days of absence (D_GE4) and fatal accidents (FAT).

**Figure 3.** Annual median shares of the leading working-environment categories, 2014–2024 (13-category sum denominator, break-flagged country-years excluded). D_GE4: industrial premises, commercial services and office areas, public areas and construction sites. FAT: public areas, construction sites, industrial premises and agricultural areas. 2020 is shown separately because 27 of 28 valid country-years carried a break-in-series flag; the values for 2020 are not connected to the series.

**Figure 4.** Within-country-year difference between FAT and D_GE4 working-environment shares (percentage points): 2024 (28 pairs) and the pooled main sample (298 pairs, 29 countries). Median differences with bootstrap 95% confidence intervals for the 13 categories; P1 (public areas), P2 (construction sites) and P3 (industrial premises) are marked.

# -*- coding: utf-8 -*-
"""Build STROBE_checklist_v3.2_JOSE.md and verify anchors against Manuscript_en_v3.2_JOSE.md."""
import hashlib
import io
import json
import re
import sys

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat作业环境"
MANU = BASE + r"\Manuscript_en_v3.2_JOSE.md"
OUT = BASE + r"\STROBE_checklist_v3.2_JOSE.md"
RES = BASE + r"\build_strobe_v3.2_JOSE_result.json"

checks = []
fails = []


def check(cond, msg):
    checks.append({"name": msg, "pass": bool(cond)})
    if not cond:
        fails.append(msg)


raw = open(MANU, "rb").read()
text = raw.replace(b"\r\n", b"\n").decode("utf-8")
lines = text.splitlines()
sha = hashlib.sha256(text.encode("utf-8")).hexdigest()
raw_sha = hashlib.sha256(raw).hexdigest()

H32 = "a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95"
check(sha == H32, "manuscript LF-normalized SHA-256 is the reconciled v3.2 value")
check(raw_sha == H32, "manuscript raw SHA-256 matches the on-disk v3.2 file")
check(len(lines) == 475, f"manuscript line count {len(lines)} == 475")
check(len(text) == 92021, f"manuscript character count {len(text)} == 92021")
check(lines[179] == "- **Declaration of interest:** The author declares no competing interests.",
      "L180 declaration of interest is singular")
check("the sole author (anonymized for review)" in lines[181], "L182 CRediT statement is sole-author")
check("the author used an AI-based assistant" in lines[189]
      and "takes full responsibility for the content of the published article" in lines[189],
      "L190 AI declaration is singular")
check("the authors" not in text and "The authors" not in text, "no plural author wording remains")

# structural counts
abs_text = " ".join(re.sub(r"\*\*", "", lines[i]) for i in range(8, 15))
abs_words = len(abs_text.split())
check(abs_words == 199, f"abstract word count {abs_words} == 199")
kw = [k.strip() for k in lines[16].replace("**Keywords:**", "").split(";") if k.strip()]
check(len(kw) == 7, f"keyword count {len(kw)} == 7")
refs = [l for l in lines[194:247] if re.match(r"^\d+\. ", l)]
check(len(refs) == 25, f"reference count {len(refs)} == 25")
check(refs[0].startswith("1. Takala") and refs[-1].startswith("25. von Elm"), "reference numbering 1 to 25")
tables = [i + 1 for i, l in enumerate(lines) if l.startswith("### Table ")]
figs = [i + 1 for i, l in enumerate(lines) if l.startswith("**Figure ")]
check(len(tables) == 6, f"table count {len(tables)} == 6")
check(len(figs) == 5, f"figure legend count {len(figs)} == 5")
check(tables == [250, 277, 317, 350, 373, 393], f"table start lines {tables}")
check(figs == [467, 469, 471, 473, 475], f"figure legend lines {figs}")

ANCHORS = {
    1: "Descriptive ecological analysis of published aggregate statistics",
    3: "a cross-country measurement audit",
    9: "**Purpose:**",
    11: "**Materials and methods:**",
    13: "**Results:**",
    15: "**Conclusions:**",
    17: "**Keywords:**",
    23: "2.9 million deaths",
    25: "hsw_ph3_02",
    27: "Eurostat news release",
    29: "single-country and sector studies",
    31: "The analysis is descriptive and ecological",
    39: "10.2908/HSW_PH3_02",
    41: "unit = NR",
    43: "For each category",
    45: "Share",
    51: "Secondary indicators",
    55: "clean_ge4",
    57: "341 country-years",
    61: "2,000 replicates, seed 20261224",
    63: "Wilcoxon signed-rank test",
    65: "minimum detectable change",
    67: "DerSimonian–Laird random-effects logit model",
    71: "Wilson score 95% intervals",
    75: "Six robustness families",
    79: "STROBE statement [25]",
    89: "31 countries × 11 years = 341",
    91: "99.28%",
    93: "36 country-years",
    97: "39.07%",
    99: "29.63%",
    101: "1.000 for D_GE4 and 0.972 for FAT",
    105: "39.63%",
    107: "37.40%",
    111: "+15.50 percentage points",
    113: "+15.91 points",
    117: "−0.26 percentage points",
    119: "2.63 percentage points",
    123: "+13.25, +9.02 and −16.41",
    127: "1,404 rows",
    129: "1,118 rows",
    133: "30 of 30 settings",
    135: "0.69 points",
    137: "all nine originally significant",
    139: "19 published percentages",
    143: "65.00%",
    149: "This cross-country measurement audit",
    151: "official EU-level description",
    153: "consistent with single-country and sector studies",
    155: "must be read alongside measurement features",
    157: "no change in composition was detected",
    159: "Working-environment completeness",
    161: "Implications for occupational safety practice",
    163: "These findings identify where",
    167: "This is an ecological analysis",
    171: "Across 29 European countries with valid data in 2014–2024",
    177: "Ethics approval and consent to participate",
    179: "Data sharing policy",
    180: "Declaration of interest",
    181: "Funding:",
    182: "CRediT authorship",
    184: "Reporting guideline",
    190: "AI-based assistant",
    250: "### Table 1.",
    275: "Coverage ratio = 13-category sum",
    277: "### Table 2.",
    315: "Rank order of the 13 categories",
    317: "### Table 3.",
    348: "Main = complete pairs meeting",
    350: "### Table 4.",
    371: "Count-weighted values",
    373: "### Table 5.",
    391: "n = 28 countries in 2024 and 26 in 2014",
    393: "### Table 6.",
    461: "Table 6 is an extract",
    467: "**Figure 1.**",
    469: "**Figure 2.**",
    471: "**Figure 3.**",
    473: "**Figure 4.**",
    475: "**Figure 5.**",
}
for ln, sub in ANCHORS.items():
    check(ln <= len(lines) and sub in lines[ln - 1], f"anchor L{ln} contains {sub!r}")

ROWS = [
    ("1a", "Indicate the study's design with a commonly used term in the title or the abstract",
     "Title L3; header L1; §1 L31", "Reported",
     "The title identifies the study as ‘a cross-country measurement audit’ (L3); the manuscript header states ‘Descriptive ecological analysis of published aggregate statistics; no causal claims’ (L1) and §1 closes with ‘The analysis is descriptive and ecological’ (L31). The abstract is structured under Purpose, Materials and methods, Results and Conclusions (L9–L15)."),
    ("1b", "Provide in the abstract an informative and balanced summary of what was done and what was found",
     "Abstract L7–L17", "Reported",
     "Structured abstract of 199 words in four labelled parts (Purpose L9, Materials and methods L11, Results L13, Conclusions L15) with 7 keywords (L17). It states the data source (Eurostat ESAW hsw_ph3_02), 29 countries, 2014–2024, the 13-category sum denominator, country medians as primary and count-weighted aggregates as secondary, Wilson and Newcombe intervals, robustness analyses (30-setting threshold grid, leave-one-country-out, both denominators, Benjamini–Hochberg correction, official EU27 benchmarks), the 2024 sample sizes (25 D_GE4, 17 FAT, 15 complete pairs), the leading median shares (D_GE4 39.07% IND, 19.35% SERV, 13.21% PUB, 9.81% CON; FAT 29.63% PUB, 22.50% IND, 17.72% CON), the paired differences within complete pairs (PUB +15.50, CON +10.40, IND −19.33 points; all q < 0.01), the absence of a detected change with minimum detectable changes of 2.63 and 4.80 points computed post hoc (L13), and the reporting recommendations (no-information shares, small fatal counts, break-in-series flags)."),
    ("2", "Explain the scientific background and rationale for the investigation being reported",
     "§1 L23–L31", "Reported",
     "Work-related burden (2.9 million deaths in 2019, 0.32 million from occupational injuries, L23), the ESAW framework, the 15 working-environment codes and hsw_ph3_02 coverage of 31 countries from 2014 onward (L25), the official Eurostat news release limited to the EU aggregate and five sectors in 2023 (L27), prior EU accident analyses and single-country and sector studies (L29), and the identified gap: no cross-country description of the working-environment composition across all 13 categories with a within-country-year fatal versus non-fatal contrast in Europe (L29–L31)."),
    ("3", "State specific objectives, including any prespecified hypotheses",
     "§1 L31", "Reported",
     "Five stated questions: (i) 2024 shares of the 13 categories in recorded non-fatal and fatal accidents; (ii) within-country change between 2014 and 2024; (iii) whether fatal and non-fatal working-environment profiles differ within the same country-year; (iv) how uncertain the country-level shares and paired differences are; (v) sensitivity to denominator, completeness thresholds, small fatal counts, break-in-series flags, single countries, multiple-testing correction and external benchmarks. The design is stated as descriptive and ecological (L31); no directional hypothesis is prespecified for a descriptive measurement audit."),
    ("4", "Present key elements of study design early in the paper",
     "Title L3; §1 L31; §2.1 L39–L51; §2.2 L55–L57; §2.3 L61–L67", "Reported",
     "Descriptive ecological cross-country audit of published Eurostat ESAW aggregate statistics (hsw_ph3_02) with the country-year as the unit of observation (31 countries × 2014–2024 = 341 potential country-years). Two severities: D_GE4 (non-fatal accidents with more than three calendar days of absence) and FAT. Primary denominator the 13-category sum (SUM13), official total denominator as sensitivity. The validity rule was applied separately to D_GE4 and FAT and both yielded the same 298 valid country-years in 29 countries (L55). Restricted main sample requires no-information share ≤ 0.20 (and, for FAT, a fatal 13-category sum ≥ 20; thresholds of 20 on the fatal 13-category sum or the reported fatal total selected the identical clean_fat set in all 341 country-years, 17 countries in 2024, with the reported-fatal-total ≥ 20 subset of 22 countries analysed separately; L55); country-years meeting both criteria form complete pairs. Unweighted country median and complete-pair median difference (15 pairs in 2024, 17 in 2014) are the primary summaries (L61–L63)."),
    ("5", "Describe the setting, locations, and relevant dates, including periods of recruitment, exposure, follow-up, and data collection",
     "§2.1 L39–L41; §2.3 L61; §2.4 L71; §2.5 L75", "Reported",
     "Eurostat dissemination API (JSON-stat 2.0) retrieved 24 December 2026; hsw_ph3_02 DOI 10.2908/HSW_PH3_02, last updated 21 October 2026; 31 two-letter country codes AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK, aggregate codes excluded; unit = NR, nace_r2 = TOTAL, sex = T, age = TOTAL, years 2014–2024; one-digit sector counts retrieved for the sector-composition sensitivity (Table S9). External benchmark products: Eurostat news release of 2 December 2025 (2023 data) and ESAW table hsw_mi08 (L75)."),
    ("6a", "Give the eligibility criteria, and the sources and methods of selection of participants",
     "§2.2 L55–L57; §3.1 L89–L93; Table 1 L250–L275; Figure 1 L467", "Reported",
     "A country-year is valid when its reported total is greater than zero and its 13-category sum is greater than zero; the rule was applied separately to D_GE4 and FAT and both yielded the same 298 valid country-years in 29 countries (L55). Restricted main sample: clean_ge4 requires a no-information share ≤ 0.20; clean_fat requires a no-information share ≤ 0.20 and a fatal 13-category sum ≥ 20; thresholds of 20 on the fatal 13-category sum or the reported fatal total selected the identical clean_fat set in all 341 country-years (17 countries in 2024) because Denmark and Ireland, the only countries with reported fatal total ≥ 20 but 13-category sum below 20, already exceeded the no-information limit; the reported-fatal-total ≥ 20 subset (22 countries in 2024) is reported as a separate sensitivity analysis; country-years meeting both criteria form complete pairs (L55). All valid country-years form the full valid sample analysed as sensitivity. Belgium and Sweden have a 13-category sum of zero throughout and the United Kingdom has no data from 2020 onward (L57). In 2024, 28 countries are valid for each severity; in 2014, 26; 25 countries are valid in both years; the 2024 restricted main sample contains 25 D_GE4 and 17 FAT countries (15 complete pairs) and 2014 contains 23, 17 and 17 (L89)."),
    ("6b", "Give the matching criteria and the number of exposed and unexposed subjects (matched studies)",
     "—", "N/A",
     "Not a matched case-control or cohort design. Paired contrasts compare the two severity categories within the same country-year (complete pairs) and the same country between 2014 and 2024 (restricted complete-report paired panel: D_GE4 n = 22, FAT n = 13; L57, L63, L117)."),
    ("7", "Clearly define all outcomes, exposures, predictors, potential confounders, and effect modifiers. Give diagnostic criteria, if applicable",
     "§2.1 L43–L51; §2.2 L55; §2.3 L61–L65; §2.4 L71; §2.6 L79", "Reported",
     "Outcome: share of each of the 13 working-environment categories, primary denominator the 13-category sum (formula L45), alternative denominator the official reported total (formula L49). Secondary indicators: no-information share (NINFO/TOTAL), coverage ratio (13-category sum/TOTAL), residual share and the within-country-year FAT minus D_GE4 difference (L51). Composition summary is the unweighted country median (L61); primary paired estimator is the median difference in complete pairs (L63); country shares carry Wilson 95% intervals and paired differences Newcombe method 10 95% intervals, the latter ignoring dependence across the 13 categories (L71). No exposure variable or individual-level confounder control; the ecological design is explicit (L31, L79)."),
    ("8", "Give diagnostic criteria, if applicable",
     "§2.1 L39–L51; §2.2 L55–L57; §2.3 L61–L67; §2.4 L71", "Reported",
     "D_GE4 denotes non-fatal accidents with more than three calendar days of absence; FAT denotes fatal accidents. The 13 categories (IND, CON, AGR, SERV, HLTH, PUB, HOM_IN, SPRT, AIR, UNDGRD, WTR, HPR, OTH) are listed at L41. Validity and completeness rules are at L55; coverage ratios above 100% are retained as published without truncation and residual shares are kept negative rather than truncated (L57). Wilson score intervals (z = 1.959963984540054) and Newcombe method 10 hybrid score intervals treat the 13-category sum as a binomial denominator (L71). No diagnostic validation applies to published aggregate statistics."),
    ("9", "Describe any efforts to address potential sources of bias",
     "§2.2 L55–L57; §2.3 L61–L67; §2.4 L71; §2.5 L75; §2.6 L79; §4 L155; Limitations L167", "Reported",
     "Potential sources of bias are listed at L79, L155 and L167: national differences in recording and classifying the working environment, no-information shares, break-in-series flags, small fatal counts, changes in reporting practice, self-employment coverage and ecological confounding by employment structure and activity composition. Countermeasures: completeness thresholds and restricted main sample (L55); full valid sample, total-denominator and threshold-grid sensitivity (L75); break-flag exclusion and separate 2020 reporting (L57, L135); leave-one-country-out (L75); Wilson and Newcombe intervals with small-count and suppression rules R1–R5 (L71); Benjamini–Hochberg q values reported as descriptive because the 13 category shares sum to 100% and paired differences sum to zero, with Holm- and Bonferroni-adjusted p values alongside (L63); sector-composition adjustment (L67); and external validation against published Eurostat values and hsw_mi08 (L75, L139)."),
    ("10", "Explain how the study size was arrived at",
     "§2.6 L79; §3.1 L89; Table 1 L250–L275; Figure 1 L467", "Reported",
     "No a priori sample size or power calculation; all country-years with a valid working-environment distribution were included (L79). Sample flow: 31 countries × 11 years = 341 potential country-years; 298 valid country-years each for D_GE4 and FAT in 29 countries; 2024 full valid 28 and 28 countries, restricted main 25 and 17 with 15 complete pairs; 2014 full valid 26 and 26, restricted main 23 and 17 with 17 complete pairs; 25 countries valid in both years, of which 22 met clean_ge4 and 13 met clean_fat in both years (L89). Minimum detectable changes for the two secondary changes were computed post hoc (L79, L119)."),
    ("11", "Explain how quantitative variables were handled in the analyses. If applicable, describe which groupings were chosen and why",
     "§2.1 L43–L51; §2.2 L55–L57; §2.3 L61–L67; §2.4 L71; §2.5 L75", "Reported",
     "Shares are computed from counts (formulas L45 and L49). Medians and quartiles use one index-based quartile method (L61). Bootstrap percentile 95% intervals resample countries with replacement within year (2,000 replicates, seed 20261224, shared across severities; five alternative seeds for Monte Carlo stability; L61, L71). Paired tests: Wilcoxon signed-rank (normal approximation with tie correction), paired sign-flip permutation (20,000 random assignments, seeds 20261224 and 20261225, or exact enumeration of all sign assignments for complete-pair main samples) and sign test, all two-sided (L63). Primary outcomes P1 to P3 and secondary outcomes S1 to S3 are defined at L63; Benjamini–Hochberg q values are computed within the 13 categories and reported as descriptive because the 13 category shares sum to 100% within a country-year and the paired differences sum to zero, with Holm- and Bonferroni-adjusted p values alongside (L63). Random-effects logit and binomial-normal models are described at L67 and the 30-setting threshold grid at L75."),
    ("12a", "Describe all statistical methods, including those used to control for confounding",
     "§2.3 L61–L67; §2.4 L71; §2.5 L75; §2.6 L79", "Reported",
     "All statistical methods are reported: descriptive medians, quartiles and bootstrap intervals; paired Wilcoxon, permutation and sign tests; Benjamini–Hochberg q values alongside Holm and Bonferroni p values, with the q values noted as descriptive because the 13 category shares sum to 100% within a country-year (L63, L75); minimum detectable change under a normal design model with simulation of the Wilcoxon test (2,000 runs, seed 20261226; L65); DerSimonian–Laird and binomial-normal random-effects pooling (L67); Wilson and Newcombe intervals (L71); one primary estimator fixed as the complete-pair median difference (L63). No individual-level confounder adjustment and no causal inference is claimed (L31, L79)."),
    ("12b", "Describe any methods used to examine subgroups and interactions",
     "§2.3 L63–L67; §2.5 L75; §3.4–§3.8 L123–L139; Tables 2–6; Supplementary Tables S2–S25", "Reported",
     "Subgroups and sensitivity analyses cover severity (D_GE4, FAT), year (2014, 2024), full valid sample, reported-total denominator, fatal 13-category sum ≥ 20 (20 pairs), reported fatal total ≥ 20 (22 pairs), break-flag exclusion and 2020, leave-one-country-out, low-count exclusion, sector-composition adjustment (Table S9), count-weighted aggregate (Table 5), random-effects logit and Dirichlet-multinomial shrinkage (Tables S7 and S8), external Eurostat benchmarks and hsw_mi08 (Table S20), four multiple-testing families (Table S25) and the combined share of three fatal-heavy categories (L143)."),
    ("12c", "Explain how missing data were addressed",
     "§2.2 L55–L57; §2.4 L71; §2.6 L79; §3.1 L89–L93; §3.7 L127", "Reported",
     "No imputation. Missingness is reflected in the no-information share NINFO/TOTAL: median 0.72% for D_GE4 and 0.00% for FAT; above 20% in 10.74% and 17.79% of valid country-years (maximum 87.88%; L91). Coverage ratio median 99.28% for D_GE4 and 100.00% for FAT; residual share median 0% and ≤ 20% in all valid country-years (L91). 36 country-years carry a break-in-series flag, concentrated in 2020 (29); 34 of the 298 valid paired country-years were flagged (27 in 2020, 7 in other years), while BE and SE in 2020 were flagged outside that sample (L93). Small fatal counts: 145 of 221 FAT country-category cells (65.6%) below 5 in the 2024 restricted main sample (L127); reporting rules R1–R5 at L71 (sparse_lt5 and low_count_year flags)."),
    ("12d", "Describe any methods used to account for sampling strategy and, if applicable, weighting",
     "§2.3 L61–L63; §2.4 L71; §3.2 L101; §3.6 L123; Table 5 L373–L391", "Reported",
     "Published aggregate counts with no individual sampling weights; each country-year contributes one composition and countries are weighted equally in the primary median (L61). The count-weighted contributing-country aggregate (summed category counts divided by summed denominator) is a secondary sensitivity weighted by recorded accidents, not by employment or population (L61, L101, Table 5 note L391). Pooled paired tests use the country mean as the unit of testing (L63). Bootstrap intervals resample countries within year (L61)."),
    ("12e", "Describe any sensitivity analyses",
     "§2.3 L63–L67; §2.5 L75; §3.4–§3.9 L123–L143; Table 4 L350–L371; Supplementary Tables S20–S25", "Reported",
     "Six robustness families and prespecified sensitivity analyses: 30-setting coverage threshold grid (Table S23); break-flag exclusion, 2020 exclusion and both exclusions (L135; Table 4); leave-one-country-out (Table S24); 13-category sum versus official total denominator; Benjamini–Hochberg alongside Holm and Bonferroni (Table S25); external validation against the Eurostat news release and hsw_mi08 (Table S20); low-count exclusion; sector-composition adjustment (Table S9); count-weighted aggregate (Table 5); random-effects models (Tables S7 and S8); and combined share of three fatal-heavy categories (L143)."),
    ("13a", "Report numbers of individuals at each stage of study, e.g. numbers potentially eligible, examined for eligibility, confirmed eligible, included in the study, completing follow-up, and analysed",
     "§2.2 L55–L57; §2.6 L79; §3.1 L89; Table 1 L250–L275; Figure 1 L467", "Reported",
     "Numbers at each stage are reported at L89 and in Table 1: 341 potential country-years; 298 valid country-years for D_GE4 and 298 for FAT in 29 countries; 2024 full valid 28 and 28; restricted main 25 and 17 with 15 complete pairs; 2014 full valid 26 and 26; restricted main 23 and 17 with 17 complete pairs; 25 countries valid in both years; 22 countries meeting clean_ge4 and 13 meeting clean_fat in both years; 298 pooled paired country-years in 29 countries; 28 valid FAT countries in 2024."),
    ("13b", "Give reasons for non-participation at each stage",
     "§2.2 L57; §3.1 L89–L93; Table 1 L250–L275", "Reported",
     "Reasons for exclusion are given: Belgium and Sweden have a 13-category sum of zero throughout and do not enter the valid sample; the United Kingdom has no data from 2020 onward (L57, L89); invalid country-years are those with reported total or 13-category sum not greater than zero (L55). In 2024 the restricted main sample excludes country-years with a no-information share above 20% (D_GE4: DK, FR, NO; FAT: DK, FI, HR, IE, IT) and fatal country-years with a 13-category sum below 20 (CY, DK, EE, IE, IS, LU, MT, SI; L91, L93). The 2014 and 2024 main years carry no break-in-series flag while 36 country-years overall are flagged; among the 298 valid paired country-years 34 are flagged (27 in 2020, 7 in other years), with BE and SE in 2020 flagged outside the paired sample (L93)."),
    ("13c", "Consider use of a flow diagram",
     "§2.2 L57; §3.1 L89; Figure 1 L467", "Reported",
     "Figure 1 presents the sample construction flow: 341 potential country-years, 298 valid country-years for each severity in 29 countries (the same 298 under the separate validity rule), the restricted main sample, complete pairs and the 2024 reported-fatal-total ≥ 20 sensitivity branch (22 countries; 20 countries had a 13-category fatal sum ≥ 20 before the no-information criterion, 17 after); the legend also notes 34 break-flagged pairs of 298. The legend is at L465–L467 and Table 1 L250–L275 gives the same counts; Figure 1 is cited in §2.2 (L57)."),
    ("14a", "Give characteristics of study participants and information on exposures and potential confounders",
     "§3.1 L91–L93; §3.2 L97–L101; §3.3 L105–L107; §3.7 L127; Tables 1–2; Supplementary Tables S21–S22", "Reported",
     "Coverage and no-information distributions at L91; break flags and fatal counts at L93. In the 2024 restricted main D_GE4 sample (25 countries): IND 39.07% (Q1 31.15, Q3 44.26; bootstrap 95% CI 31.42–42.56), SERV 19.35% (15.94–20.56; CI 16.17–19.59), PUB 13.21% (10.77–17.59; CI 11.05–17.58), CON 9.81% (6.67–13.29; CI 6.77–13.16), HLTH 5.77% (4.05–7.28; CI 4.84–7.06), AGR 3.25% (2.17–4.54; CI 2.36–4.50), HOM_IN 2.61% (1.63–3.38; CI 1.68–3.05). FAT (17 countries): PUB 29.63% (24.40–32.50; CI 24.40–32.50), IND 22.50% (14.81–26.27), CON 17.72% (14.06–23.20), AGR 9.27% (7.50–14.81), SERV 4.55% (1.94–5.56), AIR 2.40% (0.00–4.55), HOM_IN 1.85% (0.00–2.50), WTR 1.20% (0.00–2.00). 2014 medians at L105; full valid 2024 at L101; country-level Wilson intervals in Tables S21–S22 (L127–L129)."),
    ("14b", "Indicate the number of participants with missing data for each variable of interest",
     "§3.1 L91–L93; §3.7 L127; Table 1 L250–L275; Table 6 L393–L463", "Reported",
     "No missing values in category counts among valid country-years; the no-information share and coverage ratio are reported as measures of variable completeness (L91). In 2024 the 28 valid FAT countries had a median fatal total of 42 accidents (range 4–830; Table 1 L270); fewer than 20 fatal accidents occurred in 6 countries on the reported total and 8 on the 13-category sum (CY, DK, EE, IE, IS, LU, MT, SI; L93); a no-information share above 20% occurred in 3 countries for D_GE4 (DK, FR, NO) and 5 for FAT (DK, FI, HR, IE, IT; L273); 145 of 221 FAT country-category cells (65.6%) were below 5 in the 2024 restricted main sample and 274 of 364 (75.3%) in the full valid sample (L127)."),
    ("14c", "Summarise follow-up time, e.g. length of follow-up or time to outcome events",
     "§2.1 L41; §2.2 L57; §3.1 L89; §3.3 L107; Figure 3 L471", "Reported",
     "Eleven annual cross-sections, 2014–2024, for 31 countries in the source frame (341 potential country-years, 298 valid for each severity; L89); this is a repeated cross-sectional panel, not a follow-up cohort. The United Kingdom has no data from 2020 onward and Belgium and Sweden are absent throughout, producing an unbalanced panel; 2014 and 2024 were selected for the paired change because neither year carries a break-in-series flag; 2020 is reported separately because 27 of 28 valid country-years carry a flag (L57, L107; Figure 3 L471)."),
    ("15", "Report numbers of outcome events or summary measures over time",
     "§3.1–§3.9 L89–L143; Tables 1–6; Supplementary Tables S1–S25", "Reported",
     "Reports sample flow, coverage and no-information shares (L91–L93), 2024 and 2014 composition medians with intervals (L97–L107), within-country-year FAT minus D_GE4 differences with Wilcoxon p values, BH q values and pair counts (L111–L113), 2014 to 2024 changes with minimum detectable changes (L117–L119), sensitivity estimates (L123), Wilson and Newcombe intervals (L127–L129), robustness and external validation (L133–L139) and the combined share of three fatal-heavy categories (L143)."),
    ("16a", "Give unadjusted estimates and, if applicable, confounder-adjusted estimates and their precision (e.g. 95% confidence intervals). Make clear which confounders were adjusted for and why they were included",
     "Abstract L13; §3.2 L97–L99; §3.4 L111–L113; §3.5 L117–L119; §3.9 L143; Tables 2–4", "Reported",
     "Unadjusted primary estimates with precision: 2024 D_GE4 IND 39.07% (CI 31.42–42.56), SERV 19.35% (16.17–19.59), PUB 13.21% (11.05–17.58), CON 9.81% (6.77–13.16); FAT PUB 29.63% (24.40–32.50), IND 22.50% (14.81–26.27), CON 17.72% (14.06–23.20), AGR 9.27% (7.50–14.81). Complete pairs 2024 (15 pairs): PUB +15.50 points (CI 12.04–18.18; 14/15 pairs; Wilcoxon p = 0.0008; BH q = 0.0033), CON +10.40 (2.72–18.78; 13/15; p = 0.0022; q = 0.0048), IND −19.33 (−28.81 to −9.15; 1/15 higher, 14 lower; p = 0.0022; q = 0.0048). In 2014 (17 pairs): PUB +15.91, CON +8.25, IND −18.71 (L113). Changes 2014 to 2024: S2 D_GE4 IND −0.26 (CI −2.51 to 2.05; p = 0.7332; q = 0.8519) and S3 FAT CON +0.25 (CI −4.95 to 4.15; p = 0.9165; q = 0.9165); no change detected after BH correction (L117). Pair counts in §3.4 use the 15 complete pairs as denominator for all 13 categories (residential 3 of 15 higher and 12 lower, sports 3 of 15 higher and 11 lower, other 1 of 15 higher and 11 lower; L111); the 90% bootstrap intervals of the two changes were −2.14 to 1.34 points for S2 and −4.95 to 4.15 points for S3, coinciding with the 95% endpoints for S3 (L119)."),
    ("16b", "Report category boundaries",
     "§2.1 L43–L51; §2.2 L55–L57; §2.3 L61–L65; §2.4 L71; §2.5 L75; §2.6 L79; Table notes L348, L371", "Reported",
     "Category and threshold boundaries: 13 working-environment categories (12 place categories plus OTH), primary denominator the 13-category sum (L45), official total denominator (L49), definitions of no-information share, coverage ratio and residual share (L51); restricted main sample thresholds no-information share ≤ 0.20 and fatal 13-category sum ≥ 20 (L55), with the reported fatal total ≥ 20 threshold selecting the identical clean_fat set and the 22-country reported-total ≥ 20 branch analysed as sensitivity (L55); bootstrap 2,000 replicates (seed 20261224; L61); permutation 20,000 assignments (seeds 20261224 and 20261225) or exact enumeration (L63); BH q values within the 13-category family, described as descriptive because category shares sum to 100% and paired differences sum to zero, with Holm and Bonferroni alongside (L63); Wilson and Newcombe 95% intervals (L71); threshold grid 0.05 to 0.30 crossed with 10 to 30 fatal accidents (L75); minimum detectable change with two-sided α = 0.05, 80% power and Bonferroni 0.05/13 (L65). Table notes define signs and abbreviations (L348, L371)."),
    ("16c", "Report absolute risk or absolute measures, if applicable",
     "§2.1 L51; §3.2 L97–L99; §3.3 L105; §3.6 L123; §3.7 L127; §3.9 L143; §4 L149; Limitations L167; Table 6 L393–L463", "Reported",
     "Absolute shares and intervals are reported throughout, with the explicit statement that shares are percentages of the 13 classified working-environment categories and not population- or employment-based risks (L97). The count-weighted aggregate is weighted by recorded accidents, not employment (L123, Table 5 note L391). Paired differences are absolute differences in percentage points (L111–L119). The post hoc combined share of public areas, construction sites and agricultural areas, defined after observing the same direction in the three categories and presented as descriptive only, was 65.00% among fatal accidents versus 28.48% among non-fatal accidents in 2024 and the within-pair difference was +37.23 points (CI 29.56–40.92; L143). Wilson and Newcombe intervals are at L127–L129 and Table 6 L393–L463."),
    ("17", "Report other analyses done, e.g. analyses of subgroups and interactions, and sensitivity analyses",
     "§3.3 L101–L107; §3.4 L113; §3.5 L119; §3.6 L123; §3.7 L127–L129; §3.8 L133–L139; §3.9 L143; Tables 2–6; Supplementary Tables S2–S25", "Reported",
     "Other analyses reported: 2014 and pooled composition (L105–L107; Tables S5–S6; Figure 3), the 2014 paired repeat (L113), threshold grid and leave-one-country-out (L133–L135; Tables S23–S24), break-flag exclusion (L135; Table 4), total denominator and low-count exclusion (L135), Benjamini–Hochberg, Holm and Bonferroni adjustments (L137; Table S25), external validation against the Eurostat news release and hsw_mi08 (L139; Table S20), sector-composition adjustment (L123; Table S9), count-weighted aggregate (L123; Table 5), random-effects pooling (L123; Tables S7–S8), Wilson and Newcombe uncertainty quantification (L127–L129; Tables S21–S22) and the post hoc combined fatal-heavy share (L143), and rank correlations under the reported-total denominator of 1.000 (D_GE4) and 0.988 (FAT) in 2024 and 0.995 and 1.000 in 2014 (L135)."),
    ("18", "Summarise key results with reference to study objectives",
     "§4 Discussion L149", "Reported",
     "The Discussion summarises the 2024 restricted main-sample medians (D_GE4 IND 39.07%, SERV 19.35%, PUB 13.21%, CON 9.81%; FAT PUB 29.63%, IND 22.50%, CON 17.72%, AGR 9.27%), the complete-pair contrast in 15 pairs and the combined share being 37.23 points higher among fatal accidents, and the absence of a detected change between 2014 and 2024 after Benjamini–Hochberg correction (L149)."),
    ("19", "Discuss limitations of the study, taking into account sources of potential bias or imprecision",
     "§4 Limitations L167; §4 L155–L157", "Reported",
     "Limitations are concentrated in the Limitations subsection: ecological analysis of published aggregates cannot estimate individual-level risk, occupational exposure or causal effects; 13 categories and the all-industry total only; no age, sex or occupation dimension; incomplete coverage and main-sample thresholds; no data on reporting-system quality, employment structure, self-employment or mechanism; small fatal counts; Wilson and Newcombe intervals approximate the 13-category denominator as binomial and ignore cross-category dependence; bootstrap endpoints for paired medians carry Monte Carlo noise up to about 3 points with 15 pairs; threshold and leave-one-country-out analyses are post hoc; the EU27 aggregate is count-weighted and distinct from the unweighted country median; category shares sum to 100% within a country-year so paired differences are compositional, negatively dependent across categories and not additive risks; the results do not evaluate interventions or attribute causes (L167)."),
    ("20", "Give a cautious overall interpretation of results considering objectives, limitations, multiplicity of analyses, results from similar studies, and other relevant evidence",
     "§4 Discussion L151–L159", "Reported",
     "Cautious interpretation across L151–L159: comparison with the official EU-level description (L151), consistency with single-country and sector studies (L153), measurement features and specification dependence of magnitudes (L155), non-detection of change with minimum detectable change and the 2020 break flag (L157), and completeness differences with random-effects estimates of the same sign (L159). Design limitations and multiplicity are restated (L167); no causal or per-worker risk claims are made."),
    ("21", "Discuss the generalisability (external validity) of the study results",
     "§4 Discussion L149–L159; Limitations L167; Conclusions L171", "Reported",
     "Generalisability is bounded to 29 countries with valid data in 2014–2024 out of 31 in the source frame, all industries, 13 working-environment categories, and recorded non-fatal and fatal accidents; the ecological design cannot estimate individual risk or policy effects; restricted main samples contain 25 D_GE4 and 17 FAT countries in 2024 and 23 and 17 in 2014, with full valid samples of 28 and 28 in 2024 and 26 and 26 in 2014; conclusions refer to the composition of recorded accidents and to reporting recommendations (L167, L171)."),
    ("22", "Give the source of funding and the role of the funders for the present study and, if applicable, for the original study on which the present article is based",
     "Declarations L175–L184; AI declaration L188–L190; References L244", "Reported",
     "Ethics approval and consent not applicable (published aggregate statistics, no individual records; L177–L178); data sharing statement gives the Eurostat ESAW URL and hsw_ph3_02 and lists Supplementary Tables S1–S25 and the STROBE checklist (L179); competing interests: none (L180); funding: no specific grant (L181); CRediT: the sole author for conceptualization, data curation, formal analysis, methodology, writing – original draft and writing – review & editing, anonymized for review (L182); declaration of interest: the author declares no competing interests (L180); acknowledgements: none (L183); STROBE reporting guideline [25] (L184); generative AI declaration (L188–L190). Author identity, affiliation and repository URL are provided on the separate title page for double-anonymized review (L1)."),
]

# validate rows and all cited line numbers
ids = [r[0] for r in ROWS]
expected_ids = ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10", "11", "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c", "14a", "14b", "14c", "15", "16a", "16b", "16c", "17", "18", "19", "20", "21", "22"]
check(ids == expected_ids, "34 STROBE item ids in exact order")
check(len(ROWS) == 34, "34 rows")
statuses = [r[3] for r in ROWS]
check(statuses.count("Reported") == 33, "33 Reported")
check(statuses.count("N/A") == 1 and statuses.count("Partial") == 0 and statuses.count("Pending") == 0,
      "1 N/A, 0 Partial, 0 Pending")
cited = set()
for r in ROWS:
    for m in re.finditer(r"L(\d+)", r[2]):
        cited.add(int(m.group(1)))
for n in sorted(cited):
    check(1 <= n <= len(lines) and lines[n - 1].strip() != "", f"cited line L{n} exists and is non-empty")

doc = []
doc.append("# STROBE checklist · Manuscript_en_v3.2_JOSE.md (JOSE submission version)")
doc.append("")
doc.append("> Date: 2026-12-31 ｜ Target journal: International Journal of Occupational Safety and Ergonomics (JOSE) ｜ Manuscript: `Manuscript_en_v3.2_JOSE.md` (475 lines, 92,021 characters, SHA-256 a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95, LF-normalized; on-disk SHA-256 a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95, LF line endings; structured abstract 199 words in four labelled parts; 7 keywords; main text 7,990 words; 6 tables; 5 figure legends; 25 NLM references, including the STROBE statement as reference [25]).")
doc.append("> Basis: STROBE Statement (von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet 2007;370(9596):1453–1457), 22 items expanded to 34 sub-items. Study design: descriptive ecological cross-country measurement audit of published Eurostat ESAW hsw_ph3_02 aggregate statistics at country-year level (31 countries in the source frame, 29 with valid data, 2014–2024).")
doc.append("> v3.2 revision: single-author wording applied per the 2026-12-30 authorship rule while keeping the manuscript double-anonymized: declaration of interest singular (L180), CRediT statement for the sole author (L182), generative AI declaration singular (L190); all scientific content, numbers, structure, tables, figures and references unchanged from v3.1.")
doc.append("> Status: Reported = documented in the manuscript; Partial = partly documented; Pending = missing; N/A = not applicable to this design. This checklist checks reporting completeness only; numerical reconciliation and gate checks are reported separately. Locations use Markdown line numbers of `Manuscript_en_v3.2_JOSE.md` (L1–L475), checked by `build_strobe_v3.2_JOSE.py`.")
doc.append("")
doc.append("| # | STROBE item | Manuscript location | Status | Notes |")
doc.append("|---|---|---|---|---|")
for r in ROWS:
    doc.append("| " + " | ".join(r) + " |")
doc.append("")
doc.append("## Summary")
doc.append("")
doc.append("| Status | Count | Items |")
doc.append("|---|---:|---|")
doc.append("| Reported | 33 | 1a 1b 2 3 4 5 6a 7 8 9 10 11 12a 12b 12c 12d 12e 13a 13b 13c 14a 14b 14c 15 16a 16b 16c 17 18 19 20 21 22 |")
doc.append("| Partial | 0 | None |")
doc.append("| Pending | 0 | None |")
doc.append("| N/A | 1 | 6b (not a matched design) |")
doc.append("")
doc.append("Note. Of 34 sub-items, 33 are Reported, 0 Partial, 0 Pending and 1 N/A. Reported coverage is 33/33 = 100% of applicable sub-items and 33/34 = 97.1% of all sub-items, both above the 95% threshold. Anchors refer to `Manuscript_en_v3.2_JOSE.md` (475 lines, 92,021 characters, SHA-256 a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95, LF-normalized). All line anchors in this checklist are asserted against the manuscript text by `build_strobe_v3.2_JOSE.py`.")
doc.append("")
doc.append("## Anonymization check")
doc.append("")
doc.append("This submission file contains no author identifiers or repository URL; the manuscript is the double-anonymized version and author details are supplied on the separate title page.")
doc.append("")

out_text = "\n".join(doc) + "\n"

# residue and identity scan on generated checklist
for bad in ["Chengxuan", "cumt", "ORCID", "Xuzhou", "China University", "wangchengxuanjunhui",
            "16263597", "Safety Science", "SafetyScience", "v0.34", "Gate B", "round-010", "R-03",
            "the authors", "first author", "corresponding author"]:
    check(bad not in out_text, f"no residue {bad!r} in checklist")

io.open(OUT, "w", encoding="utf-8", newline="\n").write(out_text)

result = {
    "output": OUT,
    "output_bytes": len(out_text.encode("utf-8")),
    "output_lines": len(out_text.splitlines()),
    "manuscript_sha256": sha,
    "manuscript_lines": len(lines),
    "abstract_words": abs_words,
    "keywords": len(kw),
    "references": len(refs),
    "tables": len(tables),
    "figures": len(figs),
    "rows": len(ROWS),
    "status_counts": {"Reported": statuses.count("Reported"), "Partial": statuses.count("Partial"),
                      "Pending": statuses.count("Pending"), "N/A": statuses.count("N/A")},
    "applicable_reported_pct": round(100 * 33 / 33, 1),
    "all_items_reported_pct": round(100 * 33 / 34, 1),
    "assertions": {"total": len(checks), "failed": len(fails), "fails": fails, "checks": checks},
}
io.open(RES, "w", encoding="utf-8", newline="\n").write(json.dumps(result, ensure_ascii=False, indent=2))
print("STROBE v3.2 written", OUT, "checks", len(checks), "fails", len(fails))
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)

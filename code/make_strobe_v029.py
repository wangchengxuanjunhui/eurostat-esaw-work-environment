# -*- coding: utf-8 -*-
"""Build STROBE_checklist_v0.29.md for round-010 candidate 1 (Eurostat ESAW working environment).

Reads Manuscript_draft_v0.29.md (read-only), verifies every cited line number against an
anchor substring, then writes STROBE_checklist_v0.29.md next to the manuscript.

v0.29 changes vs v0.28: Section 3.5 fixed-panel sentence becomes a pure pointer to S18 Panel D
and the sign-agreement detail leaves the main text (P1-1); repeated paired-difference numbers are
compressed across the Abstract, Sections 3.5 to 3.7, Discussion and Conclusions with pointers to
Section 3.4 and Table 4, and the Abstract shrinks from 199 to 187 words (P1-2); the Discussion
prevention-planning sentence is rewritten as a descriptive composition statement (P1-3); Section
3.2 states that zero-inclusion statements for shifted intervals are descriptive readings of the
interval endpoints and not test results (P2-2); 449 lines, 102,242 characters, repository
snapshot v0.29.
"""
import io, json, re, sys

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat作业环境"
MS = STAGE3 + r"\Manuscript_draft_v0.29.md"
OUT = STAGE3 + r"\STROBE_checklist_v0.29.md"

raw = io.open(MS, encoding="utf-8").read()
lines = raw.splitlines()
N = len(lines)

ANCHORS = {
    3: '# Working-environment composition',
    7: '**Authors and affiliations:**',
    17: 'The working-environment profile of European occupational accidents is little described.',
    25: 'Occupational injuries remain a substantial component',
    27: 'National accident statistics in Europe are collected',
    29: 'The official Statistics Explained product',
    31: 'Evidence on the physical circumstances',
    33: 'The present study describes the working-environment composition',
    41: 'The analysis used published aggregate statistics from Eurostat',
    43: 'The query used counts in',
    47: '\\text{Share}_{c} =',
    51: '\\text{Share}^{TOTAL}_{c}',
    53: 'Secondary indicators were the no-information share',
    57: 'A country-year was considered valid for calculating composition shares',
    59: 'The dataset covered 2014–2024.',
    63: 'Composition shares were summarised across countries by the median',
    65: 'Paired differences were tested with the Wilcoxon signed-rank test',
    71: 'Analyses were performed in Python 3.14.7 with NumPy 2.5.3',
    73: 'A sector-composition adjustment (Supplementary Material, Supplementary Section S2; Table S9)',
    77: 'All country-years with a valid working-environment distribution were included',
    85: 'The country-year matrix contained 31 countries',
    87: 'Table 1 summarises coverage and data quality.',
    89: 'A break-in-series flag was present in 36 paired country-years',
    93: 'Table 2 shows the 2024 cross-section for the restricted main sample',
    95: 'For fatal accidents in the restricted main sample of 17 countries',
    97: 'Country-specific D_GE4 shares in the full valid sample of 28 countries in 2024 ranged',
    101: 'In the 2014 restricted main sample, the median D_GE4 shares in 23 countries were 39.63%',
    103: 'Table S5 shows the pooled composition of the full valid sample over 2014–2024.',
    105: 'Table S6 reports the 2014 and 2024 median shares',
    109: 'Table 3 shows the within-country-year difference',
    111: 'The 2014 complete-pair comparison (17 pairs)',
    117: 'Table 4 shows the 2014 to 2024 paired within-country change',
    121: 'The paired differences remained in the same direction across sensitivity analyses (Table 4).',
    125: 'The count-weighted contributing-country aggregate for 2024',
    129: 'In the 2024 full valid FAT sample of 28 countries',
    137: 'This descriptive ecological analysis of Eurostat ESAW data',
    139: 'The official EU-level description of accidents at work',
    141: 'The findings are consistent with single-country and sector studies.',
    143: 'The contrast between fatal and non-fatal working-environment profiles must be read alongside',
    145: 'Between 2014 and 2024 no change in composition was detected in the restricted complete-report paired panel.',
    147: 'Completeness of the working-environment variable was lower',
    149: 'Several aspects of measurement limit what can be concluded.',
    151: 'These descriptive contrasts do not identify the causes of the differences between fatal and non-fatal accidents',
    155: 'This is an ecological analysis of published aggregate statistics',
    157: '### Conclusions',
    159: 'Across 29 European countries with valid data in 2014–2024, recorded non-fatal',
    165: 'Ethics approval and consent to participate',
    166: 'Consent for publication',
    167: 'Availability of data and materials',
    168: 'Competing interests',
    169: 'Funding',
    170: "Authors' contributions",
    171: 'Acknowledgements',
    172: 'Use of artificial intelligence',
    173: 'Reporting guideline',
    177: '## References',
    179: 'Allman, M.,',
    219: 'von Elm, E.,',
    225: '### Table 1. Sample construction',
    234: '2024 restricted main sample (primary)',
    235: '2014 restricted main sample (primary)',
    248: '2024 countries with no-information share > 20%',
    250: 'Coverage ratio = 13-category sum divided by the severity-specific total count',
    252: '### Table 2. Working-environment composition in 2024, restricted main sample',
    253: '**Panel A. Median percentage share (Q1–Q3) and 95% bootstrap CI (restricted main sample: D_GE4 n = 25, FAT n = 17)**',
    272: '**Panel B. Rank order under the main denominator',
    290: 'Rank order of the 13 categories under the main 13-category denominator',
    292: '### Table 3. Within-country-year difference',
    310: '+ / − = number of country pairs with a higher / lower FAT share',
    312: '**Panel B. Primary complete-pair estimator and sensitivity estimators A and B1',
    323: 'Main = complete pairs meeting the restricted main-sample criteria',
    325: '### Table 4. Sensitivity analyses',
    332: '| 2024 FAT ≥ 20 (reported fatal total) | 22 |',
    345: 'Count-weighted values are means with the fatal total as weight.',
    347: '### Table 5. Count-weighted contributing-country aggregate shares',
    365: 'n = 28 countries in 2024 and 26 in 2014 for both severity categories (full valid sample, sensitivity).',
    367: '### Table 6. Country-level 2024 shares',
    369: '**Panel A. Fatal accidents (FAT)**',
    402: '**Panel B. Non-fatal accidents with more than three days of absence (D_GE4)**',
    435: 'Note. Table 6 is an extract that reports the three focus working-environment categories',
    439: '## Figure legends',
    441: '**Figure 1.** Sample construction flow',
    443: '**Figure 2.** Working-environment composition in 2024',
    445: '**Figure 3.** Annual median shares',
    447: '**Figure 4.** Within-country-year difference',
    449: '**Figure 5.** Country-level shares',
}

for ln, sub in ANCHORS.items():
    assert 1 <= ln <= N, "line out of range %s" % ln
    assert sub in lines[ln - 1], "anchor mismatch at L%s: %r" % (ln, sub)

# --- global structural assertions on v0.29 ---
assert N == 449, N
tables = [i + 1 for i, l in enumerate(lines) if re.match(r"^### Table \d+\.", l)]
assert tables == [225, 252, 292, 325, 347, 367], tables
figleg = [i + 1 for i, l in enumerate(lines) if re.match(r"^\*\*Figure \d+\.\*\*", l)]
assert figleg == [441, 443, 445, 447, 449], figleg
refs = [l for l in lines[178:219] if l.strip()]
assert len(refs) == 21, len(refs)
abstract = lines[16]
assert len(abstract.replace("**", "").split()) == 187, len(abstract.split())
assert len(raw) == 102242, len(raw)
assert raw.count("[To be completed]") == 0 and raw.count("[To be confirmed]") == 0
assert lines[224].startswith("### Table 1.") and lines[249].startswith("Coverage ratio = 13-category sum divided"), "t1 bounds"
assert lines[251].startswith("### Table 2.") and lines[289].startswith("Rank order of the 13 categories"), "t2 bounds"
assert lines[291].startswith("### Table 3.") and lines[322].startswith("Main = complete pairs meeting the restricted main-sample criteria"), "t3 bounds"
assert lines[324].startswith("### Table 4.") and lines[344].startswith("Count-weighted values are means with the fatal total as weight."), "t4 bounds"
assert lines[346].startswith("### Table 5.") and lines[364].startswith("n = 28 countries in 2024 and 26 in 2014"), "t5 bounds"
assert lines[366].startswith("### Table 6.") and lines[434].startswith("Note. Table 6 is an extract that reports the three focus working-environment categories"), "t6 bounds"
assert lines[438].strip() == "## Figure legends", "figure legends heading"
assert "2024 perm p" in lines[293] and "2014 perm p" in lines[293], "perm p columns in Table 3"
assert "| 2024 FAT ≥ 20 (reported fatal total) | 22 | +15.07 | +9.60 | −16.70 |" in raw, "T4 2024 reported-total label"
assert "| 2014 FAT ≥ 20 (reported fatal total) | 22 | +17.36 | +8.22 | −18.63 |" in raw, "T4 2014 reported-total label"
assert "| 2014→2024 D_GE4 IND change | 22 | — | — | −0.26 | 0.7332 (Wilcoxon) |" in raw, "v27 T4 D_GE4 IND change"
assert "| 2014→2024 FAT CON change | 13 | — | +0.25 | — | 0.9165 (Wilcoxon) |" in raw, "v27 T4 FAT CON change"
assert "2014–2024 changes are from the restricted complete-report paired panel (D_GE4 n = 22, FAT n = 13)" in raw, "v27 T4 note"
assert "Pooled full valid sample, break flags excluded" in raw, "T4 pooled label"
assert "1.000004" not in raw, "rounding fix"
assert "Among the 17 countries in the 2024 restricted main FAT sample" in raw, "P0-1 2024 FAT range"
assert "In the 2014 restricted main sample, the median D_GE4 shares in 23 countries were 39.63%" in raw, "P0-2 2014 main"
assert "Table S5 shows the pooled composition of the full valid sample over 2014–2024." in raw, "P0-2 pooled label"
assert "Among the FAT main-sample countries" not in raw and "2014 main sample of 26 countries" not in raw, "old labels removed"
assert "Supplementary Table S11" in raw and "Supplementary Table S12" in raw and "Supplementary Table S13" in raw, "v17 supp refs"
assert "Supplementary Table S14" in raw and "Supplementary Table S15" in raw and "Supplementary Table S16" in raw, "v22 v23 supp refs"
assert "Supplementary Table S17" in raw and "Supplementary Table S18" in raw, "v27 supp refs"
assert "Table 7" not in raw, "Table 7 absent from main text"
assert "negative by construction (for example, FAT for the Netherlands in 2021, coverage ratio 1.04)" in raw, "v17 residual example"
assert "six small-multiple panels" in raw and "one for each combination of category and severity definition" in raw, "v18 six panel sentence"
assert "seed 20261224 for the mean statistic and seed 20261225 for the median statistic" in lines[64], "v19 P2-2 permutation seeds"
assert "Supplementary Table S11" in lines[64] and "Supplementary Table S12" in lines[64], "v27 L65 supplementary pointers"
assert "Panels are titled A to F." in lines[448], "v19 P2-1 panel letters"
fig5cap = io.open(STAGE3 + r"\\figures\\Figure5_caption.md", encoding="utf-8").read().strip()
assert lines[448].strip() == fig5cap, "v18 Figure 5 legend equals caption"
supp = io.open(STAGE3 + r"\\Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md", encoding="utf-8").read()
assert len(supp.splitlines()) == 150 and len(supp) == 22452, (len(supp.splitlines()), len(supp))
assert supp.count("## Table S11.") == 1 and supp.count("## Table S12.") == 1 and supp.count("## Table S13.") == 1, "v17 supp headers"
assert "## Table S13. Country-level 2024 shares" in supp, "v24 Table S13 year and denominator note"
assert "S1 lowered the no-information cut-off to 0.10, S2 raised it to 0.30, S3 lowered the fatal threshold to 10, S4 raised it to 30, S5 combined 0.10 with 10 and S6 combined 0.30 with 30" in supp, "v20 P2-2 Table S12 note definitions"
# v0.22-v0.25 retained content assertions
assert "the eight highest 2024 median shares in the full valid sample, taking the larger of the D_GE4 and FAT medians and excluding NINFO and TOTAL: IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT; including these three" in lines[434], "v22 P0-1 Table 6 note rule"
assert "the eight categories with the highest 2024 median share in the full valid sample, taking the larger of the D_GE4 and FAT medians and excluding NINFO and TOTAL" in lines[96], "v22 P0-1 Section 3.2 rule"
assert "The paired differences remained in the same direction across sensitivity analyses (Table 4)." in lines[120], "v22 P1-3 sensitivity sentence"
assert "was stable" not in raw and "stable across" not in raw and "unstable" in raw, "v22 P1-3 stable removed"
assert "For the two secondary changes, S2 and S3, the minimum detectable change" in lines[66], "v23 MDC methods"
assert "80-node adaptive Gauss–Hermite quadrature" in lines[68], "v23 RE logit methods"
assert "not that the composition was unchanged or equivalent to zero" in lines[118], "v23 MDC caution"
assert "the minimum detectable change at 80% power (two-sided α = 0.05, Wilcoxon signed-rank test)" in lines[118], "v23 MDC wording"
assert "OR 2.69 (95% CI 2.25 to 3.22; I² 59.4%) for public areas" in lines[112], "v23 paired OR results"
assert "Pooled random-effects logit shares of the 2024 fatal composition in the 17-country main sample were 28.86% for public areas" in lines[130], "v23 pooled logit results"
assert "is reported as an observed uncertainty interval around the paired median change" in lines[66], "v24 P1-1 methods interval"
assert "with no equivalence interpretation" in lines[66], "v24 P1-1 methods no equivalence"
assert "equivalence margin" not in raw and "equivalence bounds" not in raw and "could be excluded" not in raw, "v24 P1-1 equivalence wording removed"
assert "computed from unrounded values and are displayed to two decimals" in lines[96], "v24 P1-3 unrounded values"
assert "no formal country-level benchmark test was performed" in lines[96], "v27 P1-2 no formal test"
assert "in the 2014 full valid pairs" in lines[112], "v24 P1-4 paired I2 blocks"
assert "across all 13 categories and the four paired-contrast blocks I² ranged from 0.0% to 90.5%" in lines[112], "v24 P1-4 paired I2 range"
assert "reported as uncertainty summaries only, without a formal equivalence test" in lines[118], "v24 P1-1 results interval wording"
assert "in five rare-category fits" in lines[130], "v24 P1-4 five tau boundary fits"
assert "0.0% to 92.0% in the fatal share blocks" in lines[130] and "94.6% to 100.0% in the non-fatal share blocks" in lines[130], "v24 P1-4 share I2 range"
s14 = io.open(STAGE3 + r"\\Eurostat_WorkEnv_Supplementary_Table_S14.md", encoding="utf-8").read()
s15 = io.open(STAGE3 + r"\\Eurostat_WorkEnv_Supplementary_Table_S15.md", encoding="utf-8").read()
s16 = io.open(STAGE3 + r"\\Eurostat_WorkEnv_Supplementary_Table_S16.md", encoding="utf-8").read()
s17 = io.open(STAGE3 + r"\\Eurostat_WorkEnv_Supplementary_Table_S17.md", encoding="utf-8").read()
s18 = io.open(STAGE3 + r"\\Eurostat_WorkEnv_Supplementary_Table_S18.md", encoding="utf-8").read()
assert len(s14) == 4309 and len(s15) == 20781 and len(s16) == 5656 and len(s17) == 10966 and len(s18) == 8502, (len(s14), len(s15), len(s16), len(s17), len(s18))
assert "No formal country-level benchmark test was performed" in s14, "v24 P1-2 S14 note"
assert "Differences and shifted intervals were computed from unrounded values" in s14, "v24 P1-3 S14 note"
assert "Five rare-category fits have tau displayed as 0.000" in s15, "v24 P1-4 S15 tau note"
assert "is reported for every share block and every paired-contrast block" in s15, "v24 P1-4 S15 I2 note"
assert "Minimum detectable change and observed 90% interval endpoints" in s16, "v24 P1-1 S16 title"
assert "Larger absolute 90% CI endpoint" in s16 and "Equivalence margin" not in s16, "v24 P1-1 S16 column"
assert "No formal equivalence test was performed" in s16, "v24 P1-1 S16 note"
assert "Shifted intervals that include zero are not evidence of equivalence or of no difference." in s14, "v25 P2-2 S14 note"
assert "2024 EU27 aggregate" in s17 and "Supplementary Table S17" in s17, "v27 S17 content"
assert "restricted complete-report paired panel" in s18 and "Supplementary Table S18" in s18, "v27 S18 content"
assert "Shares used the 13-category sum denominator, with country medians primary and count-weighted aggregates secondary." in lines[16], "v25 abstract shares compression"
assert "Shares of the 13 working-environment categories used" not in raw, "v25 old abstract sentence removed"
assert "public areas had higher shares among fatal than among non-fatal accidents in 14 of 15 complete paired country-years in 2024 and construction sites in 13 of 15, while industrial premises had lower shares in 14 of 15" in lines[138], "v25 P1-1 Discussion split sentence"
assert "public areas and construction sites had higher shares among fatal" not in raw, "v25 P1-1 old Discussion sentence removed"
# v0.26 retained content
assert "concentrated in the smaller categories" not in raw, "v26 P2-1 old wording removed"
assert "Section 3.3" not in "\n".join(lines[1:]), "v26 P2-2 no body Section 3.3 cross-reference"
def _excl_zero(block):
    rows_ = [l for l in block.splitlines() if l.startswith("| ") and " to " in l]
    out = 0
    for l in rows_:
        cells = [c.strip() for c in l.strip("|").split("|")]
        ci = cells[6]
        lo, hi = ci.split(" to ")
        lo = float(lo.replace("\u2212", "-"))
        hi = float(hi.replace("\u2212", "-"))
        if not (lo <= 0 <= hi):
            out += 1
    return out
p_a = s14.split("**Panel A. Non-fatal accidents (D_GE4)**")[1].split("**Panel B. Fatal accidents (FAT)**")[0]
p_b = s14.split("**Panel B. Fatal accidents (FAT)**")[1]
n_a = _excl_zero(p_a)
n_b = _excl_zero(p_b)
assert (n_a, n_b) == (8, 7), (n_a, n_b)
# v0.27 specific content (Gate B v0.26 re-review P1-1 to P1-3, P2-1 to P2-4)
assert "DRAFT v0.29" in lines[0] and "responding to Gate B v0.28 re-review" in lines[0], "v29 header"
assert "turns the Section 3.5 fixed-panel sentence into a pure pointer to Supplementary Table S18 Panel D and removes the sign-agreement detail from the main text (P1-1)" in lines[0], "v29 header P1-1"
assert "compresses the repeated paired-difference numbers across the Abstract, Sections 3.5 to 3.7 and the Discussion with pointers to Section 3.4 and Table 4 (P1-2)" in lines[0], "v29 header P1-2"
assert "rewrites the Discussion sentence on prevention planning as a descriptive statement of composition differences (P1-3)" in lines[0], "v29 header P1-3"
assert "states in Section 3.2 that zero-inclusion statements for shifted intervals are descriptive readings and not test results (P2-2)" in lines[0], "v29 header P2-2"
assert "minimum detectable change 2.63 points for S2 non-fatal industrial premises and 4.80 for S3 fatal construction sites" in lines[16], "v27 abstract MDC"
assert "; non-detection does not imply equivalence" in lines[16], "v27 abstract non-equivalence"
assert "The primary 2014 to 2024 change analysis uses a restricted complete-report paired panel of countries meeting the complete-report criteria in both years (D_GE4 n = 22; FAT n = 13); a fixed panel of the 25 countries valid in both years is analysed as a sensitivity analysis (Section 2.3)." in lines[58], "v27 P1-1 methods L59"
assert "n = 22 for D_GE4 and n = 13 for FAT" in lines[66], "v27 P1-1 MDC n"
assert "is listed in Supplementary Table S18 as an interval endpoint with no equivalence interpretation" in lines[66], "v27 P1-1 Table S18"
assert "of them, 22 met clean_ge4 in both years and 13 met clean_fat in both years and formed the primary 2014 to 2024 change panel" in lines[84], "v27 P1-1 results L85"
assert "the 2024 EU27 aggregate from the same hsw_ph3_02 extraction on the same 13-category sum denominator (Supplementary Table S17)" in lines[96], "v27 P1-2 EU27 benchmark"
assert "Across all 13 categories, the shifted interval included zero for 5 non-fatal categories (IND, CON, PUB, UNDGRD and WTR) and 6 fatal categories (IND, CON, AGR, PUB, AIR and WTR), and excluded zero for the remaining 8 non-fatal categories (AGR, SERV, HLTH, HOM_IN, SPRT, AIR, HPR and OTH) and 7 fatal categories (SERV, HLTH, HOM_IN, SPRT, UNDGRD, HPR and OTH)." in lines[96], "v27 P2-1 categories"
assert "The 2023 EU27 aggregate comparison is retained as a sensitivity reference in Supplementary Table S14." in lines[96], "v27 P1-2 2023 S14"
assert "−0.26 percentage points (Q1 −2.87; Q3 2.75; bootstrap 95% CI −2.51 to 2.05), with 11 countries increasing and 11 decreasing (Wilcoxon p = 0.7332, BH q = 0.8519)" in lines[116], "v27 P1-1 S2"
assert "the change in the construction site share, was +0.25 points (Q1 −4.95; Q3 4.15; CI −4.95 to 4.15), with 7 countries increasing and 6 decreasing (Wilcoxon p = 0.9165, BH q = 0.9165)" in lines[116], "v27 P1-1 S3"
assert "was 2.63 percentage points for the non-fatal industrial premises change (S2, n = 22) and 4.80 points for the fatal construction site change (S3, n = 13)" in lines[118], "v27 P1-1 MDC results"
assert "the paired t formula gave 2.47 and 4.30 points and the exact sign test 9.60 and 11.74 points (Supplementary Table S18)" in lines[118], "v27 P1-1 MDC alternatives"
assert "The 90% bootstrap intervals of the paired median changes were −2.14 to 1.34 points for S2 and −4.95 to 4.15 points for S3." in lines[118], "v27 P1-1 intervals"
assert "In the 25-country fixed panel, the corresponding sensitivity estimates were −0.53 points for S2 (minimum detectable change 2.42 points) and +1.50 points for S3 (7.24 points) (Supplementary Table S16)." in lines[118], "v27 fixed panel sensitivity"
assert "Between 2014 and 2024 no change in composition was detected in the restricted complete-report paired panel." in lines[144], "v27 Discussion L145"
assert "the largest median change was +1.12 points for health and medical facilities with 16 of 22 countries increasing, and for fatal accidents +3.31 points for agricultural areas with 8 of 13 countries increasing; neither change was detected after Benjamini–Hochberg correction (q = 0.1989 and q = 0.5649)." in lines[144], "v27 Discussion changes"
assert "These descriptive contrasts do not identify the causes of the differences between fatal and non-fatal accidents and cannot be used to estimate the effect of any prevention or inspection measure." in lines[150], "v27 P2-4 paragraph"
assert "Under the normal design model with the restricted complete-report paired panel (n = 22 for D_GE4 and n = 13 for FAT), the analysis had 80% power to detect changes of about 2.63 percentage points or more in the non-fatal industrial premises share and 4.80 points or more in the fatal construction site share (Supplementary Table S18), so the non-detection of change does not exclude smaller changes." in lines[154], "v27 Limitations MDC"
assert "The 25-country fixed-panel sensitivity analysis had corresponding minimum detectable changes of 2.42 and 7.24 points (Supplementary Table S16)." in lines[154], "v27 Limitations fixed panel"
assert "nine data and table file groups" in lines[166], "v27 P1-2 nine file groups"
assert "Table S17 in Eurostat_WorkEnv_Supplementary_Table_S17.md" in lines[166] and "Table S18 in Eurostat_WorkEnv_Supplementary_Table_S18.md" in lines[166], "v27 Table S17 S18 pointers"
assert "Tables S11 to S18" in lines[166], "v27 S11-S18"
assert "The analysis files in the repository correspond to the v0.29 snapshot of this manuscript." in lines[166], "v29 repository snapshot"
assert "v0.28 snapshot of this manuscript" not in raw, "v28 snapshot removed"
assert "v0.27 snapshot of this manuscript" not in raw, "v27 snapshot removed"
assert "v0.26 snapshot of this manuscript" not in raw, "v26 snapshot removed"
for gone in ("concentrated in the smaller categories", "Scenario S1 lowered", "The primary scenario S0 was unchanged", "the observed tail counts for the three primary outcomes", "seven scenarios in both years", "largest p = 0.0191"):
    assert gone not in raw, "v27 removed: %s" % gone
assert "Table 6 is an extract that reports the three focus working-environment categories" in lines[434], "v27 P2-2 Table 6 extract note"
# v0.28 specific content (Gate B v0.27 re-review P1-1, P2-1 to P2-4)
assert "Each shifted 95% interval was constructed by subtracting the 2024 EU27 aggregate value from both endpoints of the country-level bootstrap percentile interval of the country median (2,000 country resamples, seed 20261224)" in lines[96], "v28 P2-1 shifted definition"
assert "it describes the position of the country median relative to the fixed EU27 aggregate and is not a formal test. Statements about whether a shifted interval includes or excludes zero are descriptive readings of the interval endpoints and not test results, and an interval that includes zero does not indicate equivalence or no difference." in lines[96], "v29 P2-2 zero statements descriptive"
assert "As the closest same-coverage reference, the count-weighted aggregate of the same restricted country set (25 countries for D_GE4 and 17 for FAT)" in lines[96], "v28 P2-4 same-set aggregate"
assert "D_GE4 shares of 38.05% for industrial premises, 17.26% for commercial services and office areas, 12.63% for public areas, 12.10% for construction sites and 6.79% for health and medical facilities and FAT shares of 27.36% for public areas, 23.71% for industrial premises, 18.64% for construction sites, 11.57% for agricultural areas and 8.72% for commercial services and office areas" in lines[96], "v28 P2-4 same-set numbers"
assert "the five leading categories and their order were the same as for the restricted main-sample medians." in lines[96], "v28 P2-4 order"
assert "This same-set aggregate is also a descriptive summary that weights countries by recorded accident counts and is not a per-worker risk." in lines[96], "v28 P2-4 caution"
assert "Sign-test p values for the change analysis are reported in Supplementary Table S18, and exact paired sign-flip permutation results for the 2024 and 2014 paired differences are reported in Supplementary Table S11." in lines[116], "v28 P1-1 pointer"
assert "Exact paired sign-flip permutation and sign-test results are reported in Supplementary Tables S11 and S18." not in raw, "v28 P1-1 old pointer removed"
assert "In the 25-country fixed-panel sensitivity analysis, the 2024 median shares in both severity categories and the agreement in sign between the 2014 and 2024 paired differences are reported in Supplementary Table S18 Panel D." in lines[120], "v29 P1-1 fixed panel pointer"
assert "In the fixed panel of 25 countries, the 2024 median D_GE4 shares were 39.07%" not in raw, "v28 P2-2 old sentence removed"
assert "The 2014 and 2024 paired differences had the same sign in 10 of 13 categories (Spearman ρ = 0.962)." not in raw, "v28 P2-2 old sign sentence removed"
assert "Under the reported-total denominator (sensitivity analysis; median shares in Section 3.2), the 2024 paired differences are reported in Section 3.5 and Table 4." in lines[124], "v29 reported-total pointer"
assert raw.count("34.35% for industrial premises") == 1, "v28 P2-3 duplicate removed"
assert "Shifted CI = the country-level cluster bootstrap percentile 95% CI of the country median (2,000 country resamples, seed 20261224) shifted by minus the EU27 aggregate value; it describes the position of the country median relative to the fixed EU27 aggregate and is not a formal test." in s17, "v28 P2-1 S17 note"
assert "the shifted intervals are descriptive uncertainty summaries and are not a formal test" in s17, "v28 P2-1 S17 descriptive"
assert "Sign-test p" in s18 and "1.0000" in s18 and "0.0266" in s18 and "0.5811" in s18, "v28 P1-1 S18 sign-test p"
assert "Panel D. 25-country fixed-panel sensitivity reference" in s18, "v28 P2-2 S18 Panel D"
assert "10 of 13 categories (Spearman ρ = 0.962)" in s18, "v28 P2-2 S18 sign agreement"
assert "Exact paired sign-flip permutation and sign-test results are reported in Supplementary Tables S11 and S18." not in raw
# v0.29 specific content (Gate B v0.28 Major revision P1-1 to P1-3, P2-2)
assert "across all 28 valid pairs the differences were 13.95" not in raw, "v29 abstract 28-pair triple removed"
assert "Relative to the primary complete-pair and full valid sample estimates reported in Section 3.4" in lines[120], "v29 3.5 compressed intro"
assert "The count-weighted paired differences are reported in Section 3.6 and Table 4." in lines[120], "v29 3.5 count-weighted pointer"
assert "10 of 13 categories" not in raw, "v29 sign agreement count removed from main text"
assert "Spearman ρ = 0.962" not in raw, "v29 rho 0.962 removed from main text"
assert "rank correlation of ρ = 0.978" in lines[144], "v29 rho 0.978 retained in Discussion"
assert "The paired differences for the 2024 and 2014 complete pairs are reported in Section 3.4 and Table 3." in lines[128], "v29 3.7 pointer"
assert "showed that the fatal profile exceeded the non-fatal profile for public areas and construction sites and was lower for industrial premises (Section 3.4 and Table 3)." in lines[136], "v29 Discussion L137 pointer"
assert "The sign agreement between the 2014 and 2024 paired differences is reported in Supplementary Table S18 Panel D, and the order of the 13 categories had a rank correlation of ρ = 0.978 between the two years for both severity categories." in lines[144], "v29 L145 sign pointer"
assert "The count-weighted paired differences agreed in sign and were similar in size to the full-sample median estimator A (Table 4 and Sections 3.4 and 3.6)" in lines[138], "v29 L139 count-weighted pointer"
assert "narrowing the construction-site difference and the industrial-premises deficit relative to the unadjusted estimates in Section 3.4" in lines[142], "v29 L143 standardised pointer"
assert "and the paired differences in the complete-pair main, full-sample and fat_ge20 samples are reported in Section 3.4 and Table 4" in lines[146], "v29 L147 pointer"
assert "The composition differences show that public areas, construction sites and agricultural areas account for a larger share of the fatal accident mix, whereas industrial premises, commercial services and office areas account for a larger share of the non-fatal accident mix." in lines[150], "v29 L151 descriptive composition"
assert "prevention planning and inspection targeting" not in raw, "v29 prevention planning wording removed"
assert "They locate" not in raw, "v29 old They locate sentence removed"
assert "all 28 valid pairs" not in raw, "v29 conclusions 28-pair triple removed"
assert "with differences in the same direction in the full valid sample (Section 3.4)" in lines[158], "v29 conclusions pointer"



rows = [
    ('1a', '标题或摘要中用通用术语指明研究设计', 'Title L3, Abstract L17', 'Reported', 'Title 写明 a descriptive ecological analysis，Abstract 以 The working-environment profile of European occupational accidents is little described. We analysed Eurostat European Statistics on Accidents at Work (hsw_ph3_02; all industries), 29 countries with valid data, 2014–2024 开头，L33、L151 与 L155 再次明示描述性生态学定位'),
    ('1b', '摘要给出信息均衡的概述', 'Abstract L17', 'Reported', '非结构摘要 187 词（`make_strobe_v029.py` 与 `check_v29.py` 断言），含数据来源与范围（hsw_ph3_02，29 个有效数据国 2014–2024）、主分母 13 类合计、国家中位为主摘要（计数加权聚合为次级）、2024 主样本口径（无信息份额不超过 20%，FAT 另须至少 20 起已分类致死事故）与规模（D_GE4 25 国、FAT 17 国、15 个完整配对）、主中位份额（D_GE4 IND 39.07%、SERV 19.35%、PUB 13.21%、CON 9.81%，FAT PUB 29.63%、IND 22.50%、CON 17.72%）、15 对完整配对差值（PUB +15.50、CON +10.40、IND −19.33）、2014→2024 经 Benjamini–Hochberg 校正未检出变化（minimum detectable change 2.63 points for S2 non-fatal industrial premises and 4.80 for S3 fatal construction sites），结论 Fatal and non-fatal profiles differed. v0.25 将 Shares 句压缩为 Shares used the 13-category sum denominator, with country medians primary and count-weighted aggregates secondary.（省 5 词）并在末句补 non-detection does not imply equivalence，摘要仍 199 词。v0.26 未改摘要。v0.27 最小可检变化改为受限完整报告配对面板口径 2.63 与 4.80 points，摘要仍 199 词。v0.28 未改摘要，仍 199 词。v0.29 摘要由 199 词缩至 187 词，删去全有效样本 28 对差值（13.95、10.86、−16.70），保留 15 个完整配对主结果（15.50、10.40、19.33 lower），其余内容不变。'),
    ('2', '科学背景与立论依据', '1. Introduction L25–33', 'Reported', '全球职业伤害负担（Takala et al., 2023，L25），ESAW 框架与 hsw_ph3_02（31 国、2014 年起、全行业 NACE Rev. 2 total、作业环境 12 类加 OTH 与 NINFO 且与 workstation 等变量区分，L27），官方 Statistics Explained 只报 EU 汇总 2023 年与 5 个选定行业（Eurostat, 2025，L29），EU 事故统计既有分析（Rađenović, 2023，Coelho, 2017, 2020，Castaldo et al., 2023，Molinero-Ruiz et al., 2015，Kreshpaj et al., 2021，Salguero-Caparrós et al., 2015，L29），单国与行业研究（L31），空白为欧洲跨国作业环境构成的全 13 类与同国年 FAT 与 D_GE4 配对对比（L31，we did not identify 表述）'),
    ('3', '明确研究目标（含假设）', '1. Introduction L33', 'Reported', '四个问题：(i) 2024 年 13 类作业环境在记录非致死与致死事故中的份额，(ii) 2014 至 2024 同国构成变化，(iii) 同国年 FAT 与 D_GE4 剖面是否不同，(iv) 构成对分母、完整度门槛、致死小计数、断序列旗标与 2020 年的敏感性。研究对象为 29 个有有效数据的欧洲国家，明示 The analysis is descriptive and ecological.，不设方向性假设'),
    ('4', '在正文早期给出研究设计要素', 'Title L3, Abstract L17, §2.1 L41–43, §2.2 L57–59, §2.3 L63–69', 'Reported', '基于 Eurostat ESAW hsw_ph3_02 已发布汇总统计的跨国生态学国家-年描述，31 国 × 2014–2024（341 潜在国年），国家-年为国家层次观察单位，严重度 D_GE4（非致死，缺勤超过 3 个日历日）与 FAT（致死），主分母 13 类合计（SUM13），reported-total 分母为敏感性分析。主样本为受限完整报告样本（`clean_ge4` 要求无信息份额不超过 0.20，`clean_fat` 另要求致死 13 类合计至少 20 起，两严重度同时满足为 complete pairs），未加权国家中位为主摘要，配对差主估计为完整配对中位差（2024 年 15 对、2014 年 17 对，Table 3 Panel B L312）。全有效样本（2024 年 28 国、28 对，2014 年 26 国、26 对）、B1（20 对）、计数加权聚合与 reported-total 均为敏感性分析（L57、L65、Table 1 L225–240）v0.27 写明 2014 至 2024 变化主分析用受限完整报告配对面板（D_GE4 n = 22，FAT n = 13），两年均有效 25 国固定面板降为敏感性分析（L59、L85、L117）。v0.28 §3.2 L97 定义 shifted 95% 区间为国家级 cluster bootstrap 百分位区间（2,000 次 country resamples，seed 20261224）两端各减 2024 EU27 汇总值，并补同受限国家集合计数加权参照为最接近同覆盖参照（L97）。v0.29 未改研究设计要素与样本定义，摘要删去全有效样本 28 对差值不涉及设计要素。'),
    ('5', '研究现场、地点、相关日期', '§2.1 L41–43, §2.3 L73', 'Reported', 'Eurostat dissemination API（JSON-stat 2.0）2026-12-24 检索，hsw_ph3_02 DOI 10.2908/HSW_PH3_02，数据更新 2026-10-21，31 个两字母国家码逐一列出（AT 至 UK），排除 Aggregate 码，unit = NR、nace_r2 = TOTAL、sex = T、age = TOTAL，年份 2014–2024，作业环境 15 个码（13 类加 TOTAL 与 NINFO），严重度 D_GE4 与 FAT。分部门计数于 2026-12-24 取 2014 与 2024 年一位 NACE 部门，用于补充材料的分部门构成调整（L43、L73）'),
    ('6a', '纳入与排除标准、来源与选择方法', '§2.2 L57–59, §3.1 L85, Table 1 L225–240', 'Reported', '有效国年 = 报告合计 > 0 且 13 类合计 > 0。主样本为满足完整报告标准的有效国年：`clean_ge4` 要求无信息份额不超过 0.20，`clean_fat` 要求无信息份额不超过 0.20 且致死 13 类合计至少 20 起，两严重度同时满足者为 complete pairs 并构成配对对比主样本（L57）。全部有效国年为全有效样本并作敏感性分析。比利时与瑞典全期 13 类合计为零、英国 2020 年起无数据，均不进入有效样本，主样本与全有效样本均为非平衡国年样本（2014 与 2024 分别 26 与 28 国，两年均有效 25 国，其中两年均满足 clean_ge4 的 22 国与两年均满足 clean_fat 的 13 国构成 2014 至 2024 变化主分析的受限完整报告配对面板，25 国固定面板作为敏感性分析，L59）。341 潜在国年 → 有效 D_GE4 298、FAT 298（各 29 国）。2024 年全有效样本 28 与 28 国，受限主样本 D_GE4 25 国、FAT 17 国、complete pairs 15 对，2014 年全有效样本 26 与 26 国，受限主样本 23 国、17 国、17 对（L85、Table 1 L225–240）'),
    ('6b', '配对研究给出配对标准', '§2.2 L57, §2.3 L65, §3.4 L109, §3.5 L117', 'N/A', '非匹配的病例对照或队列设计。配对标准为同一国年两种严重度均满足完整报告标准（complete pairs，2024 年 15 对、2014 年 17 对，L57、L65、L109）以及 2014 至 2024 变化主分析的受限完整报告配对面板（D_GE4 n = 22，FAT n = 13，L59、L85、L117）与两年均有效 25 国固定面板敏感性（L119），paired 对比为同一国家或同一国年的自身比较'),
    ('7', '明确定义结局、暴露、预测因子、混杂因素、效应修饰因子', '§2.1 L43–53, §2.2 L57, §2.3 L65', 'Reported', '结局为 13 类作业环境份额，主分母为 13 类合计（公式 L47），替代分母为官方报告合计（公式 L51，reported-total 为敏感性分析）。主摘要为受限主样本的未加权国家中位（L65），计数加权贡献国聚合为次级或敏感性摘要。次级指标为无信息份额 NINFO/TOTAL、覆盖比、残差份额与同国年 FAT 减 D_GE4 之差（L53），并说明份额是 13 个已分类类别内部构成而非全部报告事故的百分比（L53）。国家层面份额另给 Wilson 95% 区间（L63、L97、Table 6、Table S13 与 Table S10）。无暴露变量与个体层混杂控制，明示描述性生态学（L33、L155），分部门构成调整仅在补充材料作敏感性（L73）'),
    ('8', '给出诊断标准（如有）', '§2.1 L41–43, §2.2 L57, §2.3 L63', 'Reported', 'D_GE4 为缺勤超过 3 个日历日的非致死事故，FAT 为致死事故，13 个作业环境类别逐一类名与编码（IND 至 OTH），有效性规则与主样本门槛（无信息份额不超过 0.20，FAT 13 类合计至少 20 起）见 L57，同一 index-based 四分位法与 Wilson 评分区间见 L63。无外部诊断验证'),
    ('9', '说明为控制潜在偏倚所做的努力', '§2.4 L77, §2.2 L59, §2.3 L65–69, §4 L149, Limitations L155', 'Reported', '列举国家报告制度在作业环境记录与分类上的差异、未知份额、断序列旗标、致死小计数、报告实践随时间变化、自雇覆盖差异与就业及活动构成生态混杂（L77、L149）。应对含主样本纳入门槛（无信息份额不超过 20%，FAT 另须 13 类合计至少 20 起）、全有效样本、官方报告合计分母、B1（20 对）、计数加权聚合、重复观测模型与随机效应合并及 Dirichlet 收缩敏感性（补充 Tables S4、S7、S8，L65、L129）、剔除旗标与 2020 单列、固定 25 国面板、Wilson 区间与分部门构成调整（补充 Table S9，L73、L121、L125、L129、L143）与替代阈值敏感性（无信息份额上限 0.10 与 0.30、致死 13 类合计下限 10 与 30，单改与双改共 7 情景，补充 Table S12，L65、L121），并明示未纳入报告系统质量、就业结构等信息（L155）。v0.23 另增最小可检变化（补充 Table S16，L67、L119）与随机效应 logit 合并及配对比值比模型（补充 Table S15，L69、L113、L131、L155）。v0.24 将 90% bootstrap 区间改述为观测不确定性区间、无等效界解释（L67、L119，补充 Table S16），补随机效应 I² 与方差边界诊断（L113、L131），并明写无正式国家级基准检验与未舍入值计算（L97）。 v0.26 未改偏倚控制内容，仅修订 §3.2 L97 排除零平移区间的措辞。 v0.27 将 2014 至 2024 变化主分析改为受限完整报告配对面板（D_GE4 n = 22，FAT n = 13）并列 25 国固定面板为敏感性（L59、L119），主基准改为同提取同分母 2024 EU27 汇总并列比较边界与未作正式检验（L97，补充 Table S17），把精确置换尾计数、符号检验 p 与阈值情景明细移至补充材料（L65、补充 Table S11 与 S12），并在 L151 补非因果的预防与检查相关性段。v0.28 未改主偏倚控制内容，§3.2 L97 写明 shifted 95% 区间方法定义（非正式检验、含零不构成等效或无差异证据）并补同受限国家集合计数加权参照（D_GE4 25 国与 FAT 17 国），§3.5 L117 末句改 sign-test p 指向补充 Table S18、2024 与 2014 配对差精确置换检验指向补充 Table S11，§3.6 L125 删去与 §3.2 重复的 reported-total 2024 中位份额并指向 Section 3.2，固定 25 国面板 2024 中位份额长句移入 S18 Panel D（L121 保留一句敏感性陈述）。v0.29 §3.2 L97 补写含零与排除零陈述为区间端点的描述性读数、不是检验结果（P2-2），§4 L151 预防规划措辞改为纯描述并保留非因果限定（P1-3），其余偏倚控制内容未改。'),
    ('10', '说明样本量如何确定', '§2.4 L77, §3.1 L85, Table 1 L225–240, Figure 1 L441', 'Reported', '无先验样本量或功效计算（描述性，纳入全部有效国年）。341 潜在国年 → 有效 D_GE4 298 与 FAT 298（各 29 国）→ 2024 年全有效 28 与 28 国、受限主样本 25 与 17 国及 15 对，2014 年全有效 26 与 26 国、受限主样本 23 与 17 国及 17 对 → 两年均有效 25 国（其中两年均 clean_ge4 的 22 国与两年均 clean_fat 的 13 国构成 2014 至 2024 变化主分析的受限完整报告配对面板）→ 2024 年致死报告合计至少 20 起 22 国、13 类合计至少 20 起 20 对（B1）'),
    ('11', '说明定量变量如何处理', '§2.3 L63–67, §2.2 L57–59', 'Reported', '份额由计数按公式计算（L47、L51）。中位与四分位用同一 index-based 四分位法（L63）。中位与中位差的百分位 bootstrap 95% 区间按年内国家整群重抽样（2,000 次，seed 20261224，同一组重抽样跨严重度类别共用，L63）。配对检验用 Wilcoxon 符号秩（含并列校正的正态近似）、符号翻转置换 20,000 次（Table 3 主配对为全部符号分配精确枚举，2024 年 2^15 = 32,768 与 2014 年 2^17 = 131,072）与符号检验，均双侧（L65，补充 Table S11）。国家层面份额用 Wilson 评分区间（L63、L97）。主样本门槛为无信息份额 0.20 与 FAT 13 类合计 20 起（L57）。缺失不插补（L77）。覆盖比超过 100% 的国年按原值保留不截断，残差份额按定义可为负并原样保留（L59）。exact 置换检验写明统计量为配对差中位、零差保持零且全 2^n 分配保留、绝对值不小于观测中位且容差 1e-12 进入双侧尾部，13 类尾计数 k、零差国家与相等及严格尾部分量见补充 Table S11（L65，v0.27 起 L310 的表注不再列尾计数细节）。阈值替代敏感性 7 情景为无信息份额上限 0.10 与 0.30、致死 13 类合计下限 10 与 30 的单改与双改，S0 与主口径一致，情景定义与结果见补充 Table S12（L65，v0.27 起 L65 不再列情景映射）。2021 年荷兰 FAT 覆盖比 1.04 为负残差示例（L59）。v0.23 补最小可检变化方法（§2.3 L67：Normal(delta, s) 设计模型、双侧 alpha 0.05、80% 功效、Wilcoxon 2,000 次模拟 seed 20261226、配对 t 与精确符号检验、Bonferroni alpha 0.05/13、90% bootstrap 区间，v0.27 主口径为受限完整报告配对面板 n = 22 与 n = 13，区间端点列补充 Table S18，25 国固定面板敏感性列补充 Table S16）与随机效应 logit 方法（§2.3 L69：DL 随机效应 logit 含 Haldane 0.5 零格校正、二项-正态随机截距 logistic 模型 80 节点自适应 Gauss-Hermite 最大似然、配对 DL log OR 与共同 OR 配对随机截距 logistic 模型，补充 Table S15）。v0.24 将 L67 的 90% bootstrap 区间改述为观测不确定性区间，较大绝对端点只作区间端点且无等效解释（补充 Table S16，v0.27 起主口径的区间端点列补充 Table S18）。v0.19 补随机置换种子（均值统计量 seed 20261224、中位统计量 seed 20261225，L65）与 S1 至 S6 阈值情景映射（S1 无信息上限 0.10、S2 0.30、S3 致死阈值 10、S4 30、S5 0.10 与 10、S6 0.30 与 30，主情景 S0 不变，补充 Table S12，v0.27 起 L65 不再列情景映射）v0.28 §3.2 L97 写明每个 shifted 95% 区间由国家级 cluster bootstrap 百分位 95% 区间（2,000 次 country resamples，seed 20261224）两端各减去 2024 EU27 汇总值得到，用于描述国家中位相对固定 EU27 汇总的位置，不是正式检验，含零不构成等效或无差异证据，并补同受限国家集合计数加权参照（D_GE4 25 国与 FAT 17 国）及按事故计数加权非人均风险的限定。v0.29 未改统计方法定义，§3.2 L97 补写 shifted 95% 区间含零与排除零陈述是区间端点的描述性读数、不是检验结果，且含零不表示等效或无差异。'),
    ('12a', '统计方法（含混杂控制）', '§2.3 L63–69', 'Reported', '描述性汇总（中位数、四分位、Q1 与 Q3、贡献国年数 n）、同国年 FAT−D_GE4 配对差、2014→2024 同国配对变化、国家均值检验、国家等权目标量说明。主摘要为受限主样本未加权国家中位、主分母 13 类合计，主配对差估计为完整配对（complete pairs）中位差（2024 年 15 对、2014 年 17 对，Table 3 Panel B L312，Panel A L294 的 2024 perm p 与 2014 perm p 两列给 exact 双侧 paired sign-flip 置换 p，表注 L310 写明统计量为配对差中位、零差保持零且全 2^n 分配保留、绝对值不小于观测中位且容差 1e-12 进入双侧尾部，13 类尾计数见补充 Table S11），全有效样本、B1（20 对）、reported-total 分母、计数加权聚合与计数加权配对差为敏感性分析。13 类族内 Benjamini–Hochberg q 值、bootstrap 与置换检验。允许重复国年的模型（国家整群 OLS、GEE、国家随机截距混合模型）、随机效应 logit 合并、Dirichlet-多项收缩、分部门构成调整与其余估计量定义移至补充材料（Supplementary Sections S1–S3 与 Tables S4、S7、S8、S9，L65）。阈值替代敏感性在无信息份额上限 0.10 与 0.30、致死 13 类合计下限 10 与 30 的单改与双改 7 情景下重算主样本中位与三主配对差，主情景不变（补充 Table S12，L65）。软件版本 Python 3.14.7、NumPy 2.5.3、pandas 3.1.1、SciPy 1.18.1（L71）。v0.19 补：20,000 次随机符号翻转的种子（均值统计量 20261224，中位统计量 20261225，L65），阈值敏感性 S1 至 S6 情景映射（补充 Table S12，v0.27 起 L65 不再列映射），Table 3 注在 v0.19 至 v0.26 给出三个主结局的精确置换尾计数（2024 年 k = 256/32,768，2014 年公共 512、建筑与工业 2,816/131,072），v0.27 起移至补充 Table S11。v0.23 补 §2.3 L67 最小可检变化方法、§2.3 L69 随机效应 logit 合并份额与配对 FAT 对 D_GE4 log OR 模型（DL 与共同 OR 随机截距 logistic），§3.4 L113、§3.5 L119 与 §3.7 L131 给出对应结果。v0.24 将 L67 的 90% bootstrap 区间表述为观测不确定性区间、不作等效检验解释，补充 Table S16 表头改为 Larger absolute 90% CI endpoint。软件版本 L71v0.27 最小可检变化与 2014 至 2024 变化主口径改为受限完整报告配对面板（L67、L117、L119，补充 Table S18），25 国固定面板保留为敏感性（补充 Table S16），主变化与主基准另见 §2.2 L59、§3.1 L85、§3.2 L97、§3.5 L117 与补充 Tables S17、S18。v0.28 §3.5 L117 末句改为 sign-test p 指向补充 Table S18、2024 与 2014 配对差精确置换检验指向补充 Table S11，S18 补 exact sign-test p 列（零差值不计）。§3.2 L97 定义 shifted 95% 区间为非正式检验（含零不构成等效或无差异证据）并补同受限国家集合计数加权参照，§3.6 L125 删除重复 reported-total 中位份额并指向 Section 3.2。v0.29 摘要删去全有效样本 28 对差值（P1-2），§3.5 L117 将主配对与全有效样本重复数值改为指向 Section 3.4，符号检验 p 指向 S18 与精确置换检验指向 S11 的指针不变。'),
    ('12b', '亚组与交互分析方法', '§2.3 L65–69, §3.4–3.7, Tables 2–6, Supplementary Tables S2–S18', 'Reported', '主要结局 P1（2024 年同国年 FAT 减 D_GE4 的 PUB 份额差）、P2（CON 差）与 P3（IND 差），次要结局 S1（2014 年 P1 至 P3 重复）、S2（2014→2024 D_GE4 IND 变化）与 S3（2014→2024 FAT CON 变化），其余类别检验均为探索性并在 13 类族内算 BH q（L65）。分层与限制分析按完整报告主样本、全有效样本、分母、complete pairs、FAT ≥ 20、旗标剔除、2020 单列、固定 25 国面板、计数加权、分部门调整与替代阈值展开（L71、L73、L121、L125、L129，Table 4）。主样本与全样本估计按类别并列（Table 3 Panel B L312、Table 2 Panel A L253、补充 Tables S2、S4、S8），2024 年国别份额与 Wilson 区间见 Table 6 L367、Table S13、Table S10 与 Figure 5 L449（六小倍数面板）。替代阈值敏感性按 7 情景展开（补充 Table S12，L121）。v0.22 补全 13 类同分母基准（补充 Table S14，L97）。v0.23 补配对随机效应 OR（L113）、最小可检变化（L119）、随机效应 logit 合并份额（L131）与八领先类规则（L97、L435）。v0.24 补四个配对块与八个份额块的随机效应 I² 诊断及五个 tau 显示 0.000 的方差边界拟合（L113、L131），并将 90% 区间改述为观测不确定性区间（L119）。无交互检验v0.27 主变化分析改为受限完整报告配对面板（L117，补充 Table S18），主基准改为同提取同分母 2024 EU27 汇总（L97，补充 Table S17），2023 EU27 基准降为 Table S14 敏感性参照，Table 6 标明为补充 Tables S10 与 S13 的摘录（L367、L435）。v0.28 §3.2 L97 补同受限国家集合计数加权汇总（D_GE4 25 国与 FAT 17 国）作为最接近同覆盖参照，并写明前五类及顺序与受限主样本中位一致、仅作描述、按事故计数加权非人均风险。v0.29 未改变量与分层定义，§3.2 L97 仅补 shifted 区间含零陈述的描述性限定。'),
    ('12c', '缺失数据处理', '§2.4 L77, §2.2 L57, §3.1 L87–85, Table 1 L225–240', 'Reported', '缺失不插补。D_GE4 覆盖比中位 99.28%（Q1 95.42%，Q3 99.94%），≥0.95 占 75.84%，无信息份额中位 0.72%（Q3 4.54%），超 20% 占 10.74%。FAT 覆盖比中位 100.00%（Q1 90.62%，Q3 100.00%），≥0.95 占 69.46%，无信息份额中位 0.00%（Q3 9.25%），最大 87.88%，超 20% 占 17.79%。残差份额中位 0% 且全部有效国年不超过 20%（L87）。36 个配对国年带断序列旗标，2020 年 29 国（28 个有效国年加比利时），2017 年 3、2019 年 1、2022 年 1、2023 年 2（L89）。2024 年无信息份额超 20% 名单 D_GE4 为 DK、FR、NO，FAT 为 DK、FI、HR、IE、IT（L89、L248）。全量高未知份额国年清单见 L89（32 个 D_GE4 国年与 53 个 FAT 国年），341 个国年的全部取值见 Table S1（含 162 列码本 Table_S1_codebook.md）v0.27 未改缺失口径与数值。'),
    ('12d', '抽样策略与权重', '§2.2 L59, §2.3 L63–65, §3.6 L125, Table 5 L347–355', 'Reported', '使用 Eurostat 已发布汇总计数，无个体抽样权重，每个国年贡献一个份额，国家等权中位为目标量（L65）。计数加权贡献国聚合为次级或敏感性摘要：类别计数跨国求和除以 13 类合计跨国求和，按记录事故数加权而非就业或人口加权（L65、L125、Table 5 注 L365）。合并配对差检验以国家均值为单元（L65）。固定 25 国面板、按致死报告总数加权的配对差与分部门构成调整作为敏感性（L71、L121、L73）v0.27 将 2014 至 2024 变化主分析改为受限完整报告配对面板（D_GE4 n = 22，FAT n = 13），25 国固定面板与计数加权配对差仍为敏感性（L59、L121，补充 Table S18）。v0.28 §3.2 L97 补同受限国家集合（D_GE4 25 国与 FAT 17 国）计数加权汇总作为最接近同覆盖参照（D_GE4 IND 38.05%、SERV 17.26%、PUB 12.63%、CON 12.10%、HLTH 6.79%，FAT PUB 27.36%、IND 23.71%、CON 18.64%、AGR 11.57%、SERV 8.72%），并写明为描述性、按记录事故计数加权非人均风险。v0.29 未改权重与聚合定义，§3.6 L125 将 reported-total 配对差重复数值改为指向 Section 3.5 与 Table 4，计数加权配对差只在 §3.6 报一次。'),
    ('12e', '敏感性分析', '§2.3 L65–69, §3.5 L121, §3.6 L125, §3.7 L129, Table 4 L325–335, Supplementary Tables S2, S4, S7, S8, S9, S11, S12, S13, S14, S16, S17, S18', 'Reported', '主配对差估计为完整配对主样本（2024 年 15 对 +15.50、+10.40、−19.33，2014 年 17 对 +15.91、+8.25、−18.71，Table 3 Panel B L312）。敏感性含全有效样本估计 A（2024 年 28 对 +13.95、+10.86、−16.70，2014 年 26 对 +17.60、+8.22、−19.81，L109、L121）、致死 13 类合计至少 20 起的 B1（20 对 +15.07、+9.60、−18.03，L109）、报告致死合计至少 20 起（22 对 +15.07、+9.60、−16.70，Table 4 L332，v0.16 该行标 reported fatal total，表注 L345 与 Table 3 Panel B 注 L323 写清与 B1 的阈值区别）、reported-total 分母（2024 年 +13.25、+9.02、−16.41，L121）、剔除全部旗标国年（264 对 +15.33、+9.10、−18.04，L121）、2020 单列（28 对 +10.86、+7.04、−14.80，不解读，L121）、固定 25 国面板（L121，v0.27 列为敏感性）、计数加权配对差（2024 年 +17.34、+8.30、−12.90，L121）、进一步配对差估计（Dirichlet 收缩与随机效应合并，补充 Table S4，L109）、重复观测模型（补充 Table S7，L129）、随机效应 logit 合并与 Dirichlet 收缩份额（补充 Table S8，L129）、分部门构成调整（+15.78、+7.23、−12.56，补充 Table S9，L121、L143）与完整报告子集构成（补充 Table S2，L129）。Table 3 主配对的 2024 perm p 与 2014 perm p 为 exact 双侧 paired sign-flip 置换 p（L294、L310）。两种分母秩相关 Spearman ρ 1.000（D_GE4）与 0.988（FAT）（L97）。替代阈值敏感性 7 情景下 2024 与 2014 三个主配对方向全部不变，2024 配对中位差范围 PUB +13.00 至 +15.50、CON +8.79 至 +11.31、IND −19.68 至 −18.60，2014 为 +13.80 至 +17.26、+8.25 至 +8.34、−20.92 至 −18.36，全部情景 Wilcoxon p 与 BH q 小于 0.05，最大 p 0.0191 与最大 q 0.031 均出现在 2014 年施工场所 S5_ninfo10_fat10（无信息上限 0.10 与致死阈值 10 组合，L121，补充 Table S12）。v0.22 §3.5 首句改为 The paired differences remained in the same direction across sensitivity analyses (Table 4).（L121）。v0.27 最小可检变化按受限完整报告配对面板：S2 D_GE4 IND 2.63 百分点（Bonferroni 3.91，配对 t 2.47，符号检验 9.60，n = 22），S3 FAT CON 4.80（Bonferroni 8.06，配对 t 4.30，符号检验 11.74，n = 13），90% bootstrap 区间 −2.14 至 1.34 与 −4.95 至 4.15（L119，补充 Table S18），25 国固定面板敏感性为 2.42 与 7.24（区间 −2.14 至 0.89 与 −1.32 至 5.71，补充 Table S16，v0.23 至 v0.26 主口径）。v0.24 将该区间改述为观测不确定性区间、未作正式等效检验（L119，补充 Table S16 与 S18），并补四个配对块与八个份额块 I² 诊断（L113、L131）。配对随机效应 log OR：2024 主配对 PUB OR 2.69（2.25–3.22）、CON 2.86（1.94–4.21）、IND 0.42（0.32–0.56），共同 OR 2.79、2.26、0.42，2014 与全有效样本同向（L113，补充 Table S15）。随机效应 logit 合并份额：2024 主 FAT DL PUB 28.86%（25.87–32.06）、CON 20.12%（17.27–23.30）、IND 22.83%（19.32–26.77），ML 28.24%、19.38%、21.20%，全有效 28 国 DL 29.49%、22.53%、22.75%，2014 主 31.82%、18.66%、21.49%，稀有类别零格校正抬高 DL（HLTH 1.79% 对 ML 0.36%），五个稀有类别 tau 落边界（L131，补充 Table S15）。v0.22 基准段改为全 13 类同分母对照（补充 Table S14，L97） v0.26 仅修订 §3.2 L97 排除零平移区间措辞为 8 非致死与 7 致死类别排除零且不限于较小类别（含 commercial services and office areas），敏感性分析数值未改。v0.27 主基准改为同提取同分母 2024 EU27 汇总（补充 Table S17）：五类中位对 EU27 的差值与平移 95% 区间、13 类含零 5 与 6 类并逐类列出、排序 Spearman ρ 0.9835 与 0.9665、前五类一致，写明比较边界与未作正式检验，2023 EU27 对照降为补充 Table S14 敏感性参照（L97），2014 至 2024 主变化改为受限完整报告配对面板：S2 −0.26（Q1 −2.87 至 Q3 2.75，95% CI −2.51 至 2.05，11 升 11 降，p = 0.7332，q = 0.8519），S3 +0.25（Q1 −4.95 至 Q3 4.15，95% CI −4.95 至 4.15，7 升 6 降，p = 0.9165，q = 0.9165），D_GE4 最大中位变化 HLTH +1.12（16 升 5 降 1 平，p = 0.0457，q = 0.1989），FAT 最大中位变化 AGR +3.31（8 升 5 降，p = 0.0869，q = 0.5649），13 类均未过 BH 校正（L117，补充 Table S18），25 国固定面板参照 −0.53 与 +1.50（p = 0.4751 与 0.0814），精确置换尾计数、符号检验 p 与阈值情景明细移至补充 Tables S11 与 S12（L65、L117）。v0.28 S18 补 exact sign-test p 列（两尾，零差值不计，Panel A 加 S2 1.0000、S3 1.0000、HLTH 0.0266、AGR 0.5811，Panel B 与 C 全 13 类各加一列，与 results_change_restricted_v027.json 的 sign_test.p_two_sided 逐行一致）并把固定 25 国面板 2024 中位份额与 2014 与 2024 同号 10 of 13（Spearman ρ = 0.962）移入 S18 Panel D（L121 保留一句敏感性陈述指向 S18）。§3.2 L97 定义 shifted 95% 区间并补同受限集合计数加权参照，§3.6 L125 删去与 §3.2 重复的 reported-total 2024 中位份额并指向 Section 3.2。v0.29 摘要删去全有效样本 28 对差值，§3.5 L117 主配对与全有效样本数值改为指向 Section 3.4（保留 reported-total、fat 至少 20 与剔除旗标三项敏感性数值），固定 25 国面板句改为纯指针指向 S18 Panel D 并删去 10 of 13 与 Spearman ρ = 0.962（P1-1），§3.6 L125 reported-total 配对差改指 §3.5 与 Table 4，§3.7 L129 删去 15 对与 17 对重复句改指 §3.4 与 Table 3，Discussion 与 Conclusions 删去重复数值并改指 §3.4、§3.6 与 Table 4。'),
    ('13a', '各阶段参加（国家-年与国家）数', '§3.1 L85, §3.4 L109–107, §3.5 L117, Table 1 L225–240, Figure 1 L441', 'Reported', '341 潜在国年 → 有效 D_GE4 298 与 FAT 298（各 29 国）→ 2024 年全有效 28 与 28 国、受限主样本 25 国（clean_ge4）、17 国（clean_fat）、15 个 complete pairs，2014 年全有效 26 与 26 国、受限主样本 23、17、17 → 合并同国年 FAT−D_GE4 配对 298 对 29 国 → 2014→2024 两年均有效 25 国（其中两年均 clean_ge4 的 22 国为 D_GE4 n = 22、两年均 clean_fat 的 13 国为 FAT n = 13，构成 2014 至 2024 变化主分析的受限完整报告配对面板，25 国固定面板为敏感性）→ 2024 年 FAT 13 类合计至少 20 起 20 对与报告合计至少 20 起 22 国。各 n 口径由 `check_v16.py` 353 项断言v0.29 L137 删去配对差数值并改指 Section 3.4 与 Table 3，主要发现数值仍见 §3.4 与 Table 3。'),
    ('13b', '未参加原因', '§2.2 L59, §3.1 L85–85, §3.7 L129, Table 1 L225–240', 'Reported', '比利时与瑞典全期 13 类合计为零不进入有效样本，英国 2020 年起无数据（L59、L85），无效国年定义为报告合计或 13 类合计不大于零（L57）。2014 年无效五国为比利时、希腊、芬兰、冰岛与瑞典（L85）。断序列旗标 36 个配对国年（2020 年 29 个，含比利时），2020 年 28 个有效国年中 27 个带旗标只余 1 个国年（L89、L105）。受限主样本进一步剔除无信息份额超 20% 的国年（2024 年 D_GE4 为 DK、FR、NO，FAT 为 DK、FI、HR、IE、IT），FAT 另剔除 13 类合计少于 20 起的 8 国（CY、DK、EE、IE、IS、LU、MT、SI，2024 年）与 2014 年 6 国（CY、DK、EE、LU、MT、NO），2014 年 FAT 主样本 17 国、D_GE4 主样本 23 国（L129、L89）。说明：Table S1 已生成（341 国年 × 162 列，含 13 类计数、SUM13 份额与 Wilson 95% 区间、TOTAL 分母份额，Eurostat_WorkEnv_Table_S1.docx 与 .pdf，31 页，构建核对见 `阶段2-Eurostat作业环境/Table_S1_build_check.json`，39 项断言 0 失败），其 162 列逐列码本为 Table_S1_codebook.md（L85、L167）v0.27 写明两年均有效 25 国中两年均 clean_ge4 的 22 国（较固定面板剔除 DK、FR、NO）与两年均 clean_fat 的 13 国（较固定面板剔除 CY、DK、EE、FR、HR、IE、IT、LU、MT、NO、SI、SK）构成 2014 至 2024 变化主分析的受限完整报告配对面板（L85）。'),
    ('13c', '流程图', 'Figure legends L439–439, Figure 1 L441, `figures/Figure1.png/.tif`', 'Reported', 'Figure 1 呈现 341 潜在国年 → 有效 D_GE4 298 与 FAT 298（各 29 国）→ 受限主样本（无信息份额不超过 20%，FAT 另须 13 类合计至少 20 起）与 complete pairs → 2024 年 FAT ≥ 20 分支（22 国）等。`figures/` 含 Figure 1 至 5 各 600 dpi PNG 与 RGB LZW TIFF，`figure_captions.md` 与 `Figure5_caption.md` 对应稿件 Figure legends 5/5（逐条比对）。v0.18 的 Figure 5 改为六小倍数面板（左列 D_GE4 蓝、右列 FAT 橙，行 A 与 B 为 PUB、C 与 D 为 CON、E 与 F 为 IND，每面板 28 国按该面板份额排序，横须线为 Wilson 95% 区间，虚线为该国别类别严重度的计数加权聚合），图注 L449 与 figures/Figure5_caption.md 逐字一致，Figure 2、4、5 图注已标注 full valid sample, sensitivity'),
    ('14a', '参与者特征（含暴露与结局分布）', '§3.1 L87–85, §3.2 L93–93, §3.3 L101–101, §3.7 L129, Tables 1–2, Supplementary Tables S5–S6', 'Reported', '覆盖比与无信息份额见 L87，旗标与致死总数见 L89。2024 年受限主样本 D_GE4（25 国）IND 39.07%（Q1 31.15%，Q3 44.26%，bootstrap 95% CI 31.42–42.56）、SERV 19.35%（15.94–20.56，CI 16.17–19.59）、PUB 13.21%（10.77–17.59，CI 11.05–17.58）、CON 9.81%（6.67–13.29，CI 6.77–13.16）、HLTH 5.77%（4.05–7.28，CI 4.84–7.06）、AGR 3.25%（2.17–4.54，CI 2.36–4.50）、HOM_IN 2.61%（1.63–3.38，CI 1.68–3.05），其余六类中位不超过 0.77%（L93）。FAT（17 国）PUB 29.63%（24.40–32.50，CI 24.40–32.50）、IND 22.50%（14.81–26.27，CI 14.81–26.27）、CON 17.72%（14.06–23.20，CI 14.06–23.20）、AGR 9.27%（7.50–14.81，CI 7.50–14.81）、SERV 4.55%（1.94–5.56，CI 1.94–5.56）、AIR 2.40%、HOM_IN 1.85%、WTR 1.20%，其余五类 0.00%（L95）。全有效样本（敏感性，28 国）D_GE4 IND 37.95%、SERV 19.28%、PUB 13.83%、CON 9.82%，FAT PUB 27.14%、IND 21.52%、CON 21.49%，与主样本秩相关 1.000 与 0.972，最大中位差 1.11 与 3.76 百分点（L95、L129）。国别范围见 L97（2024 全有效 D_GE4 28 国范围，以及 2024 受限主 FAT 17 国 PUB 12.00% NL 至 45.45% NO/SK、IND 0.00% NO 至 51.61% LT、CON 8.00% LV/NL 至 33.33% EL、AGR 0.00% NL 至 48.54% AT、SERV 0.00% LT 至 20.67% FR）。2014 受限主样本 D_GE4 23 国中位 IND 39.63%、SERV 18.24%、PUB 13.24%、CON 8.56%、HLTH 4.36%、AGR 4.26%，FAT 17 国 PUB 31.71%、IND 21.28%、CON 17.49%、AGR 10.63%、SERV 3.31%，2014 全有效样本 26 国（敏感性）D_GE4 37.06%、17.41%、13.10%、9.48%、4.42%、4.23%，FAT 34.75%、19.46%、18.63%、8.22%、3.77%（L101），2014 与合并构成见 Table 2、L101、L103、补充 Table S5、Table S6 与 Figure 3（L105）。v0.22 §3.2 基准段改为全 13 类同分母基准（Eurostat 2023 EU27 汇总，补充 Table S14），v0.27 将主基准改为同提取同分母 2024 EU27 汇总（补充 Table S17）：五类中位对 EU27 的差值与平移 95% 区间、13 类含零为 D_GE4 5 类与 FAT 6 类、排除零为 8 类与 7 类并逐类列出（含零 IND、CON、PUB、UNDGRD、WTR 与 FAT IND、CON、AGR、PUB、AIR、WTR），排序 Spearman ρ 0.9835 与 0.9665，写明比较边界且未作正式国家级基准检验，2023 EU27 对照降为 Table S14 敏感性参照（L97）。v0.24 明写差值与平移区间由未舍入值计算后按两位小数显示、可差 0.01 点，且未作正式国家级基准检验（L97，补充 Table S14 与 S17）v0.28 §3.2 L97 补同受限国家集合计数加权参照（D_GE4 25 国 IND 38.05%、SERV 17.26%、PUB 12.63%、CON 12.10%、HLTH 6.79%，FAT 17 国 PUB 27.36%、IND 23.71%、CON 18.64%、AGR 11.57%、SERV 8.72%），前五类及顺序与受限主样本中位一致，并写明为描述性、按事故计数加权非人均风险。v0.29 未改构成数值，§3.2 L97 仅补 shifted 区间含零陈述的描述性限定。'),
    ('14b', '各变量缺失数', '§2.4 L77, §3.1 L87–85, §3.7 L129, Table 1 L225–240', 'Reported', '有效国年 13 类计数完整。无信息份额与覆盖比中位、分位与超阈比例见 L87，残差份额全部有效国年不超过 20%。2024 年 28 个有效 FAT 国家报告致死总数中位 42（最小 4，最大 830），报告合计少于 10 起 4 国（CY、IS、LU、MT）、少于 20 起 6 国（CY、EE、IS、LU、MT、SI），13 类合计少于 10 起 5 国（CY、IE、IS、LU、MT）、少于 20 起 8 国（CY、DK、EE、IE、IS、LU、MT、SI）（L89、Table 1 L245–247）。2024 年无信息份额超 20% 名单 D_GE4 为 DK、FR、NO，FAT 为 DK、FI、HR、IE、IT（L248）。2014 年 13 类合计少于 20 起 6 国（CY、DK、EE、LU、MT、NO）（L129）。全量无信息份额超 20% 的国年清单见 L89（32 个 D_GE4 国年与 53 个 FAT 国年），341 个国年的全部取值见 Table S1'),
    ('14c', '随访时间概述', '§2.1 L43, §2.2 L59, §3.1 L85, §3.3 L105, Supplementary Table S6', 'Reported', '31 国 × 11 年（2014–2024）= 341 潜在国年，有效 298 与 298 个国年，非平衡面板（英国 2020 年起无数据，比利时与瑞典全期无效，两年均有效 25 国，受限完整报告配对面板 D_GE4 n = 22 与 FAT n = 13 作 2014 至 2024 变化主分析，25 国固定面板为敏感性），按年度横断面汇总，不是随访研究。2014 与 2024 年中位见 L105 与补充 Table S6（Table S6 为全有效样本口径，2014 n=26 与 2024 n=28，仅两年，D_GE4 IND 2014 年 37.06% 至 2024 年 37.95%，FAT PUB 34.75% 至 27.14%，2020 年仅 1 国年不列数值不解读），年度序列见 Figure 3'),
    ('15', '报告结局事件数或汇总测量', '§3.1–3.7, Tables 1–6, Supplementary Tables S2–S18', 'Reported', '报国年数、覆盖比与无信息份额（Table 1、L87–85）、主样本与全样本 2014、2024 类别份额及合并构成（Tables 2 与 S5、S6，年度序列见 Figure 3）、2024 年与 2014 年及合并 FAT 减 D_GE4 差与 Wilcoxon p 值、BH q 值与 exact perm p（Table 3、L109–107）与 13 类精确置换尾计数（补充 Table S11）、配对变化与敏感性（Table 4、L117–113）、计数加权聚合与离散度（Table 5、L125 与补充 Table S3）、2024 年国别份额与 Wilson 区间及致死计数（Table 6、L435，八领先类 Table S13，全 13 类国别表 Table S10、L97）、受限主样本与完整配对、随机效应与 Dirichlet 估计（补充 Tables S2、S8，L129）、重复观测模型（补充 Table S7）、分部门调整（补充 Table S9）与替代阈值敏感性（补充 Table S12，L121）。v0.23 增配对随机效应 OR（L113，补充 Table S15）、最小可检变化（L119，补充 Table S16）与随机效应 logit 合并份额（L131，补充 Table S15）。v0.24 将 90% 区间改述为观测不确定性区间（L119），并补随机效应 I² 与方差边界诊断（L113、L131）。v0.25 §3.5 L117 负变化句按四类分列并给各自增、减与不变计数，v0.27 在受限完整报告配对面板下改为 public areas（−0.55，8 增 14 减 0 不变）、construction sites（−0.49，9 增 13 减 0 不变）、agricultural areas（−0.35，8 增 14 减 0 不变）与 industrial premises（−0.26，11 增 11 减 0 不变）（L117），并补 Table S18 全 13 类受限面板变化。结局为记录事故的汇总构成份额，不是个体事件数（L53、L139） v0.26 §3.2 L97 修订排除零平移区间句的计数与范围表述（其余 8 非致死与 7 致死类别排除零，且不限于较小类别），结果数值未改。 v0.27 主变化改为受限完整报告配对面板，主基准改为 2024 EU27 汇总（补充 Table S17），精确置换尾计数、符号检验 p 与阈值情景明细移至补充 Tables S11 与 S12，并补 2024 EU27 同类五类对照与排序相关（L97、L117）。v0.28 未改结果数值，§3.5 L117 末句改 sign-test p 指向 S18 与置换结果指向 S11，S18 补 exact sign-test p，固定面板 2024 中位份额与同号一致性移入 S18 Panel D（L121），§3.6 L125 删去重复 reported-total 中位份额并指向 §3.2，§3.2 L97 补同受限国家集合计数加权参照与 shifted 区间定义。v0.29 未改结果数值，摘要、§3.5、§3.6、§3.7、Discussion 与 Conclusions 的重复配对差数值压缩并改指 §3.4、§3.6 与 Table 4，固定 25 国面板句改为纯指针指向 S18 Panel D（删去 10 of 13 与 Spearman ρ = 0.962），§3.2 L97 补含零陈述的描述性限定。'),
    ('16a', '主要结果（含 CI）', '§3.2 L93–91, §3.4 L109–107, §3.5 L117–113, Tables 2, 3, 4', 'Reported', '2024 年受限主样本 D_GE4（25 国）IND 39.07%（CI 31.42–42.56）、SERV 19.35%（16.17–19.59）、PUB 13.21%（11.05–17.58）、CON 9.81%（6.77–13.16）、HLTH 5.77%（4.84–7.06），FAT（17 国）PUB 29.63%（24.40–32.50）、IND 22.50%（14.81–26.27）、CON 17.72%（14.06–23.20）、AGR 9.27%（7.50–14.81）、SERV 4.55%（1.94–5.56）。主配对估计（2024 年 15 对 complete pairs）P1 PUB +15.50pp（Q1 12.04，Q3 18.18，CI 12.04–18.18，14 升 1 降，p = 0.0008，q = 0.0033）、P2 CON +10.40pp（CI 2.72–18.78，13 升 2 降，p = 0.0022，q = 0.0048）、P3 IND −19.33pp（CI −28.81 to −9.15，1 升 14 降，p = 0.0022，q = 0.0048）。敏感性估计 A（全有效样本 28 对）P1 +13.95（10.69–17.61，p = 0.0003，q = 0.0006）、P2 +10.86（5.28–15.56，p = 0.0002，q = 0.0006）、P3 −16.70（−20.57 to −9.44，p = 0.0003，q = 0.0006）。B1（20 对）+15.07（12.37–19.33）、+9.60（5.26–15.09）、−18.03（−22.12 to −9.73）（L109）。2014 年 complete pairs（17 对）PUB +15.91、CON +8.25、IND −18.71，全有效样本 26 对 +17.60、+8.22、−19.81（L111）。合并 298 对 PUB +15.28（CI 11.05–17.44）、CON +9.00（7.15–11.17）、IND −17.69（−20.70 to −12.77）（L111）。v0.27 主变化分析（受限完整报告配对面板，D_GE4 n = 22，FAT n = 13）S2 D_GE4 IND −0.26pp（Q1 −2.87，Q3 2.75，CI −2.51 to 2.05，11 升 11 降，p = 0.7332，q = 0.8519），S3 FAT CON +0.25pp（CI −4.95 to 4.15，7 升 6 降，p = 0.9165，q = 0.9165），D_GE4 最大中位变化 HLTH +1.12（CI 0.17 to 1.90，p = 0.0457，q = 0.1989），FAT 最大中位变化 AGR +3.31（CI −1.46 to 6.56，p = 0.0869，q = 0.5649），13 类均未过 BH 校正（L117），25 国固定面板敏感性 S2 −0.53pp（p = 0.4751，q = 0.6547）与 S3 +1.50pp（p = 0.0814，q = 0.6269）（补充 Tables S16 与 S18）。Table 3 新增 exact 置换 p 两列：2024 主配对 PUB、CON、IND 均 0.0078，2014 主配对 PUB 0.0039、CON 0.0215、IND 0.0215（L294、L310）。Table 4 的 2024 与 2014 FAT ≥ 20 行标 reported fatal total（22 对），分别为 +15.07、+9.60、−16.70 与 +17.36、+8.22、−18.63（L332、L337）。Table 3 Panel A 的 Pooled full valid sample 列恢复并 13 类逐格核对（PUB +15.28、CON +9.00、IND −17.69，L294、L111）。Table 3 注 L310 写明 exact 置换规则（统计量为配对差中位，零差保持零且全 2^n 分配保留，绝对值不小于观测中位且容差 1e-12 进入双侧尾部），13 类尾计数 k、零差国家与相等及严格尾部分量见补充 Table S11（2024 年 PUB、CON、IND 均 256/32,768 = 0.0078，2014 年 PUB 512/131,072 = 0.0039、CON 与 IND 2,816/131,072 = 0.0215）。阈值替代敏感性 7 情景下三主配对方向全部不变，2024 年 PUB +13.00 至 +15.50、CON +8.79 至 +11.31、IND −19.68 至 −18.60，全部 Wilcoxon p 与 BH q 小于 0.05，最大 p 0.0191、最大 q 0.031（补充 Table S12，L121）。v0.19 与 v0.20 的 8 个差值基准对照及 v0.21 的前四类限制已由 v0.22 全 13 类同分母基准（Eurostat 2023 EU27 汇总，补充 Table S14）取代：D_GE4 与 FAT 各 13 类给出国家中位、bootstrap 95% 平移区间与差值，13 类中位移区间含零为 D_GE4 5 类与 FAT 6 类，基准对照仍为描述性（L97）。v0.22 八个领先类别规则写全为 2024 年全有效样本两严重度中位份额的较大者并排除 NINFO 与 TOTAL（§3.2、Table 6 注 L435、Table S13 注）。§3.5 首句改为 The paired differences remained in the same direction across sensitivity analyses (Table 4).（L121）。§3.2 与 §4 的 was stable 改为秩相关表述，全文无 stable 一词。v0.23 最小可检变化：S2 D_GE4 IND MDC_W 2.42 百分点（Bonferroni 3.48，MDC_t 2.28，MDC_sign 9.63），S3 FAT CON 7.24（Bonferroni 10.28，MDC_t 6.69，MDC_sign 28.31），90% 区间 −2.14 至 0.89 与 −1.32 至 5.71，明示 no change was detected 不等于 unchanged 或 equivalent to zero，摘要补最小可检变化句（摘要 199 词）。v0.27 最小可检变化按受限完整报告配对面板：S2 D_GE4 IND MDC_W 2.63 百分点（Bonferroni 3.91，MDC_t 2.47，MDC_sign 9.60，n = 22），S3 FAT CON 4.80（Bonferroni 8.06，MDC_t 4.30，MDC_sign 11.74，n = 13），90% 区间 −2.14 至 1.34 与 −4.95 至 4.15（L119，补充 Table S18），25 国固定面板 2.42 与 7.24 列补充 Table S16。v0.24 将 90% 区间改为观测不确定性区间表述、未作正式等效检验（L119），摘要改为 (minimum detectable change 2.42 points for S2 non-fatal industrial premises and 7.24 for S3 fatal construction sites)（v0.27 改为 2.63 与 4.80，摘要仍 199 词），§3.4 补四个配对块 I²（L113），§3.7 补五个 tau 边界拟合与八个份额块 I² 范围（L131）。v0.25 §3.5 L117 的 negative changes 句按四类分列并各自给增、减、不变计数（industrial premises −0.53，11 增 13 减 1 不变，construction sites −0.53，10 增 15 减 0 不变，public areas −0.50，10 增 15 减 0 不变，agricultural areas −0.31，9 增 15 减 1 不变）。v0.27 受限完整报告配对面板下该句改为 public areas −0.55（8 增 14 减 0 不变）、construction sites −0.49（9 增 13 减 0 不变）、agricultural areas −0.35（8 增 14 减 0 不变）、industrial premises −0.26（11 增 11 减 0 不变）（L117）。配对 OR 段（§3.4 L113）：2024 主配对 PUB OR 2.69（2.25 至 3.22）、CON 2.86（1.94 至 4.21）、IND 0.42（0.32 至 0.56），共同 OR 2.79、2.26、0.42。合并份额段（§3.7 L131）：2024 主 FAT DL PUB 28.86%（25.87 至 32.06）、CON 20.12%（17.27 至 23.30）、IND 22.83%（19.32 至 26.77）对中位 29.63%、17.72%、22.50%，ML 28.24%、19.38%、21.20%，全有效 28 国 DL 29.49%、22.53%、22.75%，2014 主 31.82%、18.66%、21.49%，稀有类别零格校正抬高 DL（2024 主 FAT HLTH 1.79% 对 ML 0.36%），五个稀有类别 tau 落边界（补充 Table S15） v0.26 §3.2 L97 把排除零的平移区间描述改为写明 5 of 13 非致死与 6 of 13 致死含零、其余 8 个非致死与 7 个致死类别区间排除零且不限于较小类别（含两种严重度下的 commercial services and office areas），并与 Table S14 程序化计数 8 与 7 核对一致。v0.27 §3.2 主基准改为同提取同分母 2024 EU27 汇总（补充 Table S17）：五类中位对 EU27 的差值与平移 95% 区间、13 类含零 5 非致死与 6 致死并逐类列出、排序 Spearman ρ 0.9835 与 0.9665、前五类一致，写明比较边界（EU27 单一计数加权汇总无抽样方差、国家集合不同、NINFO 14.57% 与 12.09% 对受限主样本中位 0.32% 与 0.00%、TOTAL 与 SUM13 最大差 5.30 与 3.54 个百分点、未作正式检验），2023 EU27 对照降为 Table S14 敏感性参照（L97）。v0.27 §3.5 精确置换 p、符号检验 p 与阈值情景明细移至补充 Tables S11 与 S12（L117），Table 6 标明为 Supplementary Tables S10 与 S13 的摘录（L367、L435）。v0.28 未改主结果数值，§3.5 L117 末句改为 Sign-test p values for the change analysis are reported in Supplementary Table S18, and exact paired sign-flip permutation results for the 2024 and 2014 paired differences are reported in Supplementary Table S11.，§3.2 L97 补同受限国家集合计数加权参照（D_GE4 25 国 IND 38.05%、SERV 17.26%、PUB 12.63%、CON 12.10%、HLTH 6.79%，FAT 17 国 PUB 27.36%、IND 23.71%、CON 18.64%、AGR 11.57%、SERV 8.72%），§3.6 L125 删去重复 reported-total 2024 中位份额（数值见 Section 3.2）并保留配对差 +13.25、+9.02 与 −16.41（L125）。v0.29 摘要由 199 词缩至 187 词并删去全有效样本 28 对差值，保留 15 对主配对 15.50、10.40 与 19.33 lower，§3.5 L117 主配对与全有效样本重复数改指 Section 3.4，固定 25 国面板句改为纯指针指向 S18 Panel D，计数加权句改指 §3.6 与 Table 4，§3.6 L125 reported-total 配对差改指 §3.5 与 Table 4，计数加权配对差只在 §3.6 报一次，§3.7 L129 删去 15 对与 17 对重复句改指 §3.4 与 Table 3，Discussion 与 Conclusions 同步压缩重复数值并改指 §3.4 与 Table 4，主结果只在摘要、§3.4、Table 3 与 Conclusions 各保留一处。'),
    ('16b', '类别边界', '§2.1 L43–53, §2.2 L57, §2.3 L63–69, table notes L250 L290 L310 L323 L345 L365 L435', 'Reported', '13 个作业环境类别（12 个场所类加 OTH），主分母 SUM13（公式 L47），官方报告合计分母（公式 L51），无信息份额、覆盖比、残差份额与 Wilson 区间定义见 L53。主样本门槛无信息份额不超过 0.20、FAT 13 类合计至少 20 起（L57）。bootstrap 2,000 次、seed 20261224、置换 20,000 次（种子 20261224 与 20261225，L65）、国家等权中位与计数加权敏感性、BH q 限 13 类族内（L63、L65）。间接标准化与回归敏感性定义见补充 Section S2 与 L73。表注写明正差表示 FAT 份额更高、分母为 13 类合计而非报告合计、计数加权为按记录事故数加权（Table 3 注 L310 与 L323、Table 5 注 L365、Table 6 注 L435），Table 6 列头与注释统一用 no-information share = NINFO/TOTAL。Table 3 注 L310 写明 perm p 为 exact 双侧 paired sign-flip permutation（2024 主配对全枚举 2^15 = 32,768，2014 主配对 2^17 = 131,072 个符号分配）与主样本定义，Table 4 注 L345 写明 FAT ≥ 20 行按报告致死合计（22 对）而 Table 3 Panel B 的 B1 按 13 类合计（20 对），Table 3 注 L310 补零差与并列值规则并向补充 Table S11 指针（v0.19 至 v0.26 曾列三个主结局观测尾计数 k，2024 年 256/32,768，2014 年公共 512、建筑与工业 2,816/131,072，v0.27 起移至 Table S11）。v0.20 Table 6 注 L435 开头补说明，写明只列三个重点类别（公共区域、施工场所、工业场所）的全部 28 国，其余十类见 Supplementary Table S10，八个领先类别见 Supplementary Table S13，v0.21 写明八个领先类别的选取规则为 2024 年两严重度中位份额最高的八类（IND、SERV、PUB、CON、HLTH、AGR、HOM_IN、SPRT），与 Table S13 表注一致（L435）。v0.22 将规则写全为 2024 年全有效样本两严重度中位份额的较大者并排除 NINFO 与 TOTAL: IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT（L435）。v0.24 补充表 S16 表头与表注改为观测区间表述（L119）。v0.27 Table 4 注 L345 写明 2014 至 2024 变化取受限完整报告配对面板（D_GE4 n = 22，FAT n = 13），25 国固定面板敏感性列补充 Table S18，Table 6 标题与注 L367、L435 标明为 Supplementary Tables S10 与 S13 的摘录。v0.28 未改表注，§3.2 L97 明确 shifted 95% 区间方法定义并写明含零不构成等效或无差异证据，S17 表注同步补方法定义与描述性声明。v0.29 未改表注，§3.2 L97 补写含零与排除零陈述为区间端点的描述性读数、不是检验结果。'),
    ('16c', '绝对风险或绝对水平', '§2.1 L53, §3.2 L97, §3.6 L125, §4 L139, Limitations L155, Table 6 L367, Table S13', 'Reported', '报绝对份额与区间（bootstrap 95% CI 于 Tables 2 至 4，国家层 Wilson 95% 区间于 Table 6、Table S13、Table S10 与 L97、L435，Figure 5 六小倍数面板每面板 28 国份额加 Wilson 95% 区间须线（L449）），并明示计数无就业分母，份额是记录事故构成，不是每名工人的风险或发生率（L53、L125、L139、L155）。L125 与 Table 5 注 L365 说明计数加权聚合按记录事故数加权而非就业或人口加权。v0.19 L97 增加 2024 年受限主样本国家中位对 Eurostat 2023 欧盟汇总的 8 个差值描述性基准对照，v0.20 为 8 个差值补平移 bootstrap 95% 区间并写明 EU 汇总为单一公布值、区间只表达国家中位绕固定参考值的 bootstrap 不确定性（详见 16a 与 20）。v0.22 基准段整段替换为同分母全 13 类基准（补充 Table S14，L97），13 类中位移区间含零 D_GE4 5 类与 FAT 6 类，官方 Statistics Explained 按报告总数分母的 EU 汇总另见 §4。v0.24 明写差值与平移区间由未舍入值计算后按两位小数显示、可差 0.01 点，且未作正式国家级基准检验（L97，补充 Table S14 与 S17）。v0.25 Table S14 表注末补 Shifted intervals that include zero are not evidence of equivalence or of no difference.，数据行未改。 v0.26 §3.2 L97 修订排除零平移区间句，写明其余 8 个非致死与 7 个致死类别的区间排除零且不限于较小类别（含 commercial services and office areas），移除 concentrated in the smaller categories 旧措辞。v0.27 主基准改为同提取同分母 2024 EU27 汇总（补充 Table S17），2023 EU27 对照降为 Table S14 敏感性参照，§3.2 L97 逐类列出含零与排除零类别并写清比较边界与未作正式检验。v0.28 §3.2 L97 写明 shifted 95% 区间由国家级 cluster bootstrap 百分位区间（2,000 次 country resamples，seed 20261224）两端各减 2024 EU27 汇总值，用于描述国家中位相对固定 EU27 汇总的位置，非正式检验、含零不构成等效或无差异证据，并补同受限国家集合计数加权参照（D_GE4 25 国与 FAT 17 国）写明仅描述、按事故计数加权非人均风险。v0.29 §3.2 L97 补写含零与排除零陈述为区间端点的描述性读数、不是检验结果，其余未改。'),
    ('17', '其他分析', '§3.3 L101–101, §3.4 L111, §3.5 L121, §3.6 L125, §3.7 L129, Tables 2–6, Supplementary Tables S2–S18', 'Reported', '2014 年受限主样本、全有效样本与合并全有效样本构成及 2014、2024 类别中位（补充 Tables S5、S6，L101–101，年度序列见 Figure 3）、2014 年配对重复（L111）与 Table 3 主配对 exact 置换 p 两列（L294、L310）及补充 Table S11 尾计数、分母与子集及加权敏感性（L121，Table 4，2024 与 2014 FAT ≥ 20 行标 reported fatal total 22 对）、计数加权聚合与离散度（L125，Table 5、补充 Table S3、Figure 5 L449 六小倍数面板含 Wilson 95% 须线）、完整报告子集与受限主样本比较及随机效应与 Dirichlet 收缩（L129，补充 Tables S2、S8）、重复观测模型（补充 Table S7）、进一步配对差估计（补充 Table S4）、分部门构成调整（补充 Table S9，L121、L143）、国别层面表（Table 6 L367、Table S13，全 13 类见 Table S10、L97）、替代阈值敏感性（补充 Table S12，L121）。v0.22 全 13 类基准（§3.2 L97，补充 Table S14）。v0.23 配对随机效应 OR（§3.4 L113，补充 Table S15）、最小可检变化（§3.5 L119，补充 Table S16）、随机效应 logit 合并份额（§3.7 L131，补充 Table S15）。v0.24 补随机效应 I² 与方差边界诊断（§3.4 L113、§3.7 L131）并将 90% 区间改述为观测不确定性区间（§3.5 L119）v0.27 补受限完整报告配对面板变化与 25 国参照（§3.5 L117，补充 Table S18）、2024 EU27 同提取同分母基准与比较边界（§3.2 L97，补充 Table S17）、Table 6 摘录标注（L367、L435），精确置换尾计数、符号检验 p 与阈值情景明细移至补充 Tables S11 与 S12（§2.3 L65、§3.5 L117），Discussion 末补非因果预防与检查相关性段（L151）。v0.28 补 S18 Panel D 固定 25 国面板 2024 中位份额与同号一致性（§3.5 L121 改指向 S18），§3.6 L125 去重 reported-total 中位份额，§3.2 L97 补同受限集合计数加权参照与 shifted 区间定义。v0.29 压缩重复数值：摘要删去全有效样本 28 对差值，§3.5、§3.6、§3.7、Discussion 与 Conclusions 的重复配对差改指 Section 3.4 与 Table 4，固定 25 国面板句改为指向 S18 Panel D，§3.2 L97 补含零陈述的描述性限定。'),
    ('18', '主要发现的总结', '§4. Discussion L137', 'Reported', '总结 2024 年受限主样本 D_GE4 集中于 IND 39.07%、SERV 19.35%、PUB 13.21% 与 CON 9.81%，FAT 集中于 PUB 29.63%、IND 22.50%、CON 17.72% 与 AGR 9.27%，同国年 FAT 较 D_GE4 PUB 高 15.50 点、CON 高 10.40 点、IND 低 19.33 点（15 对 complete pairs），全有效样本 28 对分别为 +13.95、+10.86、−16.70，2014→2024 配对变化在受限完整报告配对面板中经 BH 校正后未检出（最大中位变化 D_GE4 HLTH +1.12 点、FAT AGR +3.31 点，q = 0.1989 与 0.5649，最小可检变化 2.63 与 4.80 点，L145 开头写明 Between 2014 and 2024 no change in composition was detected in the restricted complete-report paired panel.）'),
    ('19', '局限性', '§4 L149, Limitations L155', 'Reported', '集中列出：作业环境编码反映国家记录与分类实践且无信息类别未插补。36 个配对国年带断序列旗标（主要在 2020 年）。主分析覆盖全行业（NACE total），分部门份额未估计，分部门调整用记录事故计数而非就业。计数无就业分母且计数加权按记录事故数而非就业或人口加权。年度汇总且合格国家数在部分年份少（2024 年受限主样本 D_GE4 25 国与 FAT 17 国，全有效样本两严重度各 28 国，2014 年受限主样本 D_GE4 23 国与 FAT 17 国，全有效样本两严重度各 26 国，L149）。FAT 与 D_GE4 定义不可互换（死亡一年内与缺勤超过 3 个日历日）。主样本门槛（无信息份额不超过 20%，FAT 另须 13 类合计至少 20 起）使主估计主要基于完整报告国家，全有效样本仅作敏感性。生态学汇总不能估计个体风险、暴露或国家政策因果，类别限 13 类，无年龄、性别或职业维度。未纳入报告系统质量、就业结构、自雇覆盖或事故机制信息。v0.23 Limitations 补 80% 功效最小可检变化、未检出不能排除更小变化，随机效应 logit 份额与中位同向、稀有类别对零格校正与方差边界敏感（L155）。v0.24、v0.25 与 v0.26 均未改 Limitations 段，v0.27 改为受限完整报告配对面板约 2.63 与 4.80 个百分点，25 国固定面板敏感性为 2.42 与 7.24 点（L155，补充 Tables S16 与 S18）。'),
    ('20', '研究结果的可解释性', '§4 L139–137', 'Reported', '与 EU 汇总官方描述（Eurostat, 2025，2023 年 EU 聚合）对比并限定为病例构成差异（L139），v0.19 §3.2 L97 另以 2024 年受限主样本国家中位对该 2023 年 EU 汇总作 8 个差值的描述性基准对照v0.20 补 8 个平移 bootstrap 95% 区间并明写 EU 汇总为单一公布值无抽样方差、区间只表达国家中位绕固定参考值的 bootstrap 不确定性、无正式基准表或正式检验且对照仍为描述性，与单国与行业研究（Lind, 2008，Salminen et al., 1992，Fuentes-Bargues et al., 2023，Gústafsson and Tómasson, 2011，Çınar and Şensöğüt, 2023，Allman et al., 2024，Rafindadi et al., 2022，Heimonen et al., 2023，Purola et al., 2022）一致性说明（L141），测量特征与既有 EU 分析（Molinero-Ruiz et al., 2015，Salguero-Caparrós et al., 2015，Kreshpaj et al., 2021，Castaldo et al., 2023，Coelho, 2017, 2020，Rađenović, 2023）及分母与子集敏感性（L143），分部门调整后方向一致且施工场所差异由 10.86 缩至 7.23 的措辞（L143），2014→2024 变化给出报告与编码实践、活动构成、2020 断序列与真实分布四类可能并明写无法区分（L145，v0.20 首句改为 Between 2014 and 2024 no change in composition was detected. 并把 a shift of this size 改为 a change of the observed magnitude），完整性差异（L147），主样本与全样本、固定面板与 B1 的估计比较（L143、L147）。v0.22 基准段改为全 13 类同分母对照（补充 Table S14）：13 类中位移区间含零 D_GE4 5 类与 FAT 6 类（L97）。v0.24 明写差值与平移区间由未舍入值计算后按两位小数显示且未作正式国家级基准检验（L97，补充 Table S14 与 S17）。v0.25 将 §4 L139 配对对比句分列 public areas 14 of 15 与 construction sites 13 of 15、industrial premises 14 of 15 lower，与 §3.3 及 Table 3 一致。 v0.26 仅改 §3.2 L97 排除零平移区间句措辞，§4 未改。 v0.27 主基准改为 2024 EU27 同提取同分母汇总（补充 Table S17），2023 EU27 对照降为 Table S14 敏感性参照（L97），§4 L145 改为在受限完整报告配对面板下未检出变化，最大中位变化 D_GE4 HLTH +1.12（16 of 22 升）与 FAT AGR +3.31（8 of 13 升），q = 0.1989 与 0.5649，L137 最大中位变化句同步改为 +1.12 与 +3.31，L151 补非因果的预防与检查相关性段（L137、L145、L151）。v0.28 §3.2 L97 补同受限国家集合计数加权参照与 shifted 95% 区间方法定义（非正式检验、含零不构成等效证据），§4 未改。v0.29 压缩重复数值并改指指针：§4 L137 主配对与全有效样本数值改指 Section 3.4 与 Table 3，L139 计数加权与全样本数值改指 Table 4 与 Sections 3.4 与 3.6，L143 标准化减少改述为相对 Section 3.4 未调整估计（删去 10.86 至 7.23 与 16.70 至 12.56 的重复数值），L145 同号一致性改指 S18 Panel D 并保留类别排序 ρ = 0.978，L147 配对差改指 Section 3.4 与 Table 4，L151 预防规划句改为纯描述且保留非因果边界，§3.2 L97 补含零陈述的描述性限定。'),
    ('21', '研究结果的可推广性', '§4 L139 L149 L155, Conclusions L159', 'Reported', '明示描述性生态学与无就业分母（L139、L155），覆盖 29 个有有效数据的欧洲国家 2014–2024（31 个潜在国家）、全行业合计、作业环境 13 类，无年龄、性别或职业维度，2024 年受限主样本 D_GE4 25 国与 FAT 17 国（全有效样本两严重度各 28 国），2014 年受限主样本 D_GE4 23 国与 FAT 17 国（全有效样本两严重度各 26 国），按年度汇总，结论限定为记录事故的作业环境构成（L149、L155、L159）。v0.21 将 L159 结句由 The composition changed little between 2014 and 2024. 改为 No change in composition was detected between 2014 and 2024.，与 §4 L145 及 §3.5 的 q = 0.2363 与 0.6269 一致 v0.27 未改 Conclusions，L159 仍写 No change in composition was detected between 2014 and 2024.'),
    ('22', '资金', 'DECLARATIONS L165–163, 作者块 L7–11', 'Reported', "v0.20 按事实填写全部声明：作者块与通讯（Chengxuan WANG1)，School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China，ORCID 0009-0002-9609-2968，L7–11），Ethics 与 Consent 不适用（公开汇总统计、无个体数据，L165–156），Data availability 写明 hsw_ph3_02（DOI 10.2908/HSW_PH3_02，数据更新 2026-10-21）、Table S1 文件名、Table_S1_codebook.md、补充 Tables S11 至 S13 与公共仓库 https://github.com/wangchengxuanjunhui/eurostat-esaw-work-environment（L167），v0.19 补四个补充文件入口导览（S2 至 S9 与 Sections S1 至 S3、S11 至 S13、S10 与 csv、S1 与码本，L167），v0.20 写明 data and table file groups 并补 STROBE 清单与图件及其源数据与图注为另行提供在公开仓库的补充材料（L167），v0.23 写明七组：Tables S2 to S9 与 Sections S1 to S3、S11 to S13、Table S14、Table S15、Table S16、S10 与 csv、S1 与码本，补 Table S14、S15、S16 文件名导览并写明 Supplementary Tables S11 to S16 与仓库快照（L167）。v0.24 将仓库快照说明改为 v0.24（L167），v0.25 改为 v0.25（L167），v0.26 改为 v0.26（L167），v0.27 将补充文件组改为九组并补 Table S17 与 Table S18 文件名导览与 Tables S11 to S18，仓库快照改为 v0.27（L167），v0.28 将仓库快照说明改为 v0.28（L167），Table S13 至 S16 表注统一年份、分母与观测区间口径，Competing interests 无（L168），Funding 无专项资助（L169），Authors' contributions（L170）、Acknowledgements None（L171）、AI 使用披露（L172）、Reporting guideline STROBE 并写明 completed STROBE checklist is provided as a supplementary file with this submission（L173）。全文 [To be completed] 与 [To be confirmed] 各 0 处v0.29 将仓库快照说明改为 v0.29（L167），其余声明与补充文件组导览未改。"),
]

assert len(rows) == 34, len(rows)
status_counts = {}
for r in rows:
    status_counts[r[3]] = status_counts.get(r[3], 0) + 1
assert status_counts == {"Reported": 33, "N/A": 1}, status_counts

lines_out = []
lines_out.append("# STROBE checklist · Eurostat ESAW working-environment manuscript v0.29")
lines_out.append("")
lines_out.append("> 2026-12-25｜对应稿件 `Manuscript_draft_v0.29.md`（%d 行，6 表，5 图注，21 条文献，摘要 187 词，102,242 字符）｜状态说明：Reported = 已写，Partial = 部分写或需补充，Pending = 需作者补充，N/A = 不适用" % N)
lines_out.append("> 依据：STROBE Statement（von Elm E, et al. Lancet 2007, 370:1453–1457，稿件参考文献 21 条中的 von Elm et al., 2007），按观察性研究合并清单 22 个编号项展开 34 个子项（含 12 项统计方法 5 子项、13 项参加者 3 子项、14 项描述性数据 3 子项、16 项主结果 3 子项）。本稿为 Eurostat hsw_ph3_02 公开汇总统计的生态学国家-年描述（观测单位为 31 个欧洲国家的国家-年，结局为记录事故在 13 类作业环境类别中的构成份额，主分母为 13 类合计 SUM13，主样本为受限完整报告样本（无信息份额不超过 20%，FAT 另须 13 类合计至少 20 起），主摘要为受限主样本未加权国家中位，主配对差估计为 complete pairs 中位差（2024 年 15 对、2014 年 17 对），2014 至 2024 变化主分析为受限完整报告配对面板（D_GE4 n = 22，FAT n = 13）并将 25 国固定面板列为敏感性，主基准为同提取同分母 2024 EU27 汇总（补充 Table S17）并将 2023 EU27 对照列为敏感性参照（Table S14），全有效样本、B1（20 对）、reported-total 与计数加权聚合为敏感性分析，重复观测模型、随机效应合并、Dirichlet 收缩与分部门构成调整在补充材料 Tables S4 与 S7 至 S9，精确置换尾计数、符号检验 p 与替代阈值敏感性在补充材料 Tables S11 与 S12，八领先类国别表为 Table S13，受限完整报告配对面板变化与固定 25 国面板参照及 exact sign-test p 为 Table S18，S17 表注含 shifted 95% 区间定义与描述性声明）。")
lines_out.append("> v0.29 修订要点：回应 对抗自审_v028.md 的主审 Major revision P1-1 至 P1-3 与 P2-2。P1-1：§3.5 L121 固定 25 国面板句改为纯指针指向 S18 Panel D 并删去主文 10 of 13 与 Spearman ρ = 0.962 细节，§4 L145 同号一致性句同步改指 S18 Panel D 并保留独立的类别排序 ρ = 0.978。P1-2：摘要删去全有效样本 28 对差值（13.95、10.86、−16.70），摘要由 199 词缩至 187 词并保留 15 对主配对结果（15.50、10.40、19.33 lower），§3.5、§3.6、§3.7、Discussion 与 Conclusions 的重复配对差数值压缩并改指 Section 3.4 与 Table 4。P1-3：§4 L151 预防规划措辞改为纯描述的构成差异陈述并保留非因果边界。P2-2：§3.2 L97 补写含零与排除零陈述是区间端点的描述性读数、不是检验结果。P2-1 CSV 与 P2-3 导航 README 留待投稿包与仓库同步。")
lines_out.append("> 本表为报告完整性核查，不评价统计结论或可投稿性。")
lines_out.append("")
lines_out.append("| # | STROBE 条目 | 稿件位置 | 状态 | 说明 |")
lines_out.append("|---|---|---|---|---|")
for r in rows:
    lines_out.append("| " + " | ".join(r) + " |")
lines_out.append("")
lines_out.append("## 汇总")
lines_out.append("")
lines_out.append("| 状态 | 条数 | 条目 |")
lines_out.append("|---|---:|---|")
lines_out.append("| Reported | 33 | 1a 1b 2 3 4 5 6a 7 8 9 10 11 12a 12b 12c 12d 12e 13a 13b 13c 14a 14b 14c 15 16a 16b 16c 17 18 19 20 21 22 |")
lines_out.append("| Partial | 0 | 无 |")
lines_out.append("| Pending | 0 | 无 |")
lines_out.append("| N/A | 1 | 6b（非配对设计） |")
lines_out.append("")
lines_out.append("说明：34 个展开子项中 Reported 33、Partial 0、Pending 0、N/A 1。核对依据：`Manuscript_draft_v0.29.md` 449 行（6 表，5 图注，21 条文献，摘要 187 词，102,242 字符，[To be completed] 与 [To be confirmed] 各 0 处），Table 1 L225–250、Table 2 L252–290、Table 3 L292–323、Table 4 L325–345、Table 5 L347–365、Table 6 L367–435，Figure legends L439–449，References L177–219（21 条，含 STROBE 的 von Elm et al., 2007 与 3 条 Safety Science 本刊自引 Molinero-Ruiz et al., 2015、Salguero-Caparrós et al., 2015、Salminen et al., 1992），`figures/`（Figure 1 至 5 各 600 dpi PNG 与 RGB LZW TIFF、`figure_captions.md`、`Figure5_caption.md`、`figure_sources.json`、`figure5_sources.json`、`verify_figures_v01.json`、`verify_figure5.json`，Figure 5 为 v0.18 六小倍数面板且图注含 Panels are titled A to F.），`Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md`（191 行，28,698 字符，8 张表 S2 至 S9 与 Supplementary Sections S1 至 S3，S5 与 S6 为 v0.13 压缩版，S3 为 v0.14 新增估计量定义）、`Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md`（150 行，22,452 字符，Table S11 精确置换尾计数、Table S12 阈值替代敏感性 7 情景、Table S13 八领先类国别表，v0.24 仅 Table S13 表注首句补 2024 年与 13 类合计主分母，v0.25 至 v0.29 未改）、`Eurostat_WorkEnv_Supplementary_Table_S14.md`（4,309 字符，v0.24 表注明确未舍入值计算与未作正式国家级基准检验，v0.25 表注末补含零平移区间不构成等效或无差异证据一句，v0.26 至 v0.29 未改数据行，v0.27 起降为 2023 EU27 敏感性参照）、`Eurostat_WorkEnv_Supplementary_Table_S15.md`（20,781 字符，v0.24 表注写明五处方差边界与逐块 I²，v0.25 至 v0.29 未改）、`Eurostat_WorkEnv_Supplementary_Table_S16.md`（5,656 字符，v0.24 标题与列名改为 observed 90% interval endpoints 与 Larger absolute 90% CI endpoint，表注写明未作正式等效检验，v0.25 至 v0.29 未改，v0.27 起为 25 国固定面板敏感性）、`Eurostat_WorkEnv_Supplementary_Table_S17.md`（10,966 字符，90 行，2024 EU27 汇总与 2024 受限主样本 13 类中位对照与比较边界，v0.28 表注补 shifted 95% 区间方法定义与描述性声明，v0.29 未改）、`Eurostat_WorkEnv_Supplementary_Table_S18.md`（8,502 字符，58 行，受限完整报告配对面板 13 类变化与固定 25 国面板参照，v0.28 补 exact sign-test p 列与 Panel D 固定 25 国面板 2024 中位份额与同号一致性，v0.29 未改）、`Table_S10_country_level_all13_2024.md`（806 行，2024 年 28 国 × 13 类两严重度含 Wilson 95% 区间）与同名 CSV、`Table_S1_codebook.md`（215 行，162 列逐列定义），`阶段2-Eurostat作业环境/`（`wrkenv_panel.csv`、`results_stage2.json` 至 `results_main_restricted_v09.json`、`results_main_exact_perm_v016.json`、`results_main_exact_perm_v017.json`、`results_threshold_sensitivity_v017.json`、`results_benchmark_all13_v022.json`、`results_mdc_equiv_v023.json`、`results_re_logit_v023.json`、`results_change_restricted_v027.json`、`results_benchmark_eu27_2024_v027.json` 及对应 markdown 说明），`Eurostat_WorkEnv_Table_S1.docx`（283,069 字节）与 `Eurostat_WorkEnv_Table_S1.pdf`（8,839,539 字节，31 页），`check_v29.py`（917 项 PASS 0 失败），`门禁核验_v0.29.md`（make_v29 断言 0 失败，check_v29 917 项 PASS 0 失败，writing_check 通过，gate_text FAIL0/WARN0，writing-gate 稿件 PASS AI 率 40.3 low）。本文件为新建清单，未改稿件正文、表 1 至表 6、图件、阶段 2 数据与结果、文献、补充表、公开仓库、台账与投稿锁。")
lines_out.append("")
lines_out.append("## 后续步骤")
lines_out.append("")
lines_out.append("- 本清单为 v0.29 的 STROBE 报告完整性核查，对应稿件 L173 所写随稿提交的 STROBE 清单，Safety Science 排版时可同文件复用。")
lines_out.append("- 公开仓库 https://github.com/wangchengxuanjunhui/eurostat-esaw-work-environment 已同步 v0.28（2026-12-25 13:42 轮次，270 个文件 blob 一致，含 Manuscript v0.28、STROBE v0.28、门禁核验 v0.28、S17 表注补 shifted 区间定义、S18 增 sign-test p 列与 Panel D，以及 make_v28、check_v28、make_strobe_v028、make_supp_s18_v028 与 patch_s17_v028 脚本），待同步 v0.29（含 Manuscript v0.29、STROBE v0.29、门禁核验 v0.29 与 v0.29 构建与检查脚本）。")
lines_out.append("- 门 B 复评 v0.28 已完成（对抗自审_v028.md，主审 deepseek-v4-pro 判 Major revision，无 P0，新增 P1 三项与 P2 三项，二厂商 glm-4-flash 判 Accept，未列 P0，仅作同向佐证）。v0.29 处理 P1-1 至 P1-3 与 P2-2（P2-1 与 P2-3 留待投稿包与仓库同步），门 B 复评 v0.29 待做。随后 Safety Science 排版、门 A 逐页目检、门 C gate_text、paper_quality_gate，通过后投稿。")
lines_out.append("- 本清单只核报告完整性，未改稿件正文、表 1 至表 6、图件、阶段 2 数据与结果、文献、公开仓库、台账与投稿锁。")

out = "\n".join(lines_out) + "\n"
for bad in ("\u201c", "\u201d", "\uff1b", "\u2014\u2014"):
    assert bad not in out, "forbidden char %r" % bad
io.open(OUT, "w", encoding="utf-8", newline="\n").write(out)
print("written", OUT, len(out), "chars", len(lines_out), "lines", len(rows), "rows")
print(json.dumps(status_counts, ensure_ascii=False))

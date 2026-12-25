# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.27.md from v0.26.

Responds to Gate B v0.26 re-review (Major revision):
- P1-1: 2014-2024 change analysis reported on the restricted complete-report paired
  panel (D_GE4 n = 22; FAT n = 13); 25-country fixed panel retained as sensitivity.
- P1-2: same-extraction same-denominator 2024 EU27 aggregate benchmark and
  comparison boundaries (Supplementary Table S17).
- P1-3: exact permutation tail counts, sign-test p values and threshold scenario
  details moved to the Supplementary Material (S11, S12, S18).
- P2-1: all include-zero and exclude-zero categories listed explicitly.
- P2-2: Table 6 labelled as an extract of Tables S10 and S13.
- P2-3: category and value wording aligned one to one in Section 3.5.
- P2-4: non-causal prevention and inspection relevance paragraph added.
v0.26 is left untouched.
"""
import io
import json
import re as _re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
SRC = Path(__file__).resolve().parent

raw = io.open(S3 / "Manuscript_draft_v0.26.md", encoding="utf-8").read()
lines = raw.split("\n")
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


def rep_line(text, old, new, tag, count=1):
    n = text.count(old)
    need(n == count, f"{tag}: count={n}")
    if n == count:
        text = text.replace(old, new, count)
    return text


R = json.load(open(S2 / "results_change_restricted_v027.json", encoding="utf-8"))
B = json.load(open(S2 / "results_benchmark_eu27_2024_v027.json", encoding="utf-8"))
M2 = R["mdc_restricted"]["S2"]
M3 = R["mdc_restricted"]["S3"]

need(len(lines) == 448 and lines[-1] == "", f"v0.26 line count {len(lines)}")
need(lines[0].startswith("> **DRAFT v0.26"), "header anchor")

# ---------------------------------------------------------------- header
NEW_HEADER = (
    "> **DRAFT v0.27 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.26 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.27 reports the 2014 to 2024 change analysis on the restricted complete-report "
    "paired panel (D_GE4 n = 22; FAT n = 13) with the 25-country fixed panel as a sensitivity analysis (P1-1), adds the "
    "same-extraction same-denominator 2024 EU27 aggregate benchmark and its comparison boundaries (P1-2), moves exact permutation "
    "tail counts, sign-test p values and threshold scenario details to the Supplementary Material (P1-3), lists all include-zero and "
    "exclude-zero categories explicitly (P2-1), labels Table 6 as an extract of Supplementary Tables S10 and S13 (P2-2), aligns "
    "category and value wording one to one in Section 3.5 (P2-3) and adds a non-causal prevention and inspection relevance "
    "paragraph (P2-4). Harvard author-date citations, 6 tables, 5 figure legends, 3 Safety Science self-citations. Descriptive "
    "ecological analysis; no causal claims."
)
lines[0] = NEW_HEADER

# ---------------------------------------------------------------- abstract
lines[16] = rep_line(
    lines[16],
    "no change was detected after Benjamini–Hochberg correction (minimum detectable change 2.42 points for S2 non-fatal industrial premises and 7.24 for S3 fatal construction sites); non-detection does not imply equivalence.",
    "no change was detected after Benjamini–Hochberg correction (minimum detectable change 2.63 points for S2 non-fatal industrial premises and 4.80 for S3 fatal construction sites); non-detection does not imply equivalence.",
    "abstract MDC values",
)

# ---------------------------------------------------------------- 2.2 sample / change panel
lines[58] = rep_line(
    lines[58],
    "so the 2014 and 2024 samples cover different country sets (26 and 28 countries, 25 valid in both years), and a fixed panel of the 25 countries valid in both years is analysed as a sensitivity analysis (Section 2.3).",
    "so the 2014 and 2024 samples cover different country sets (26 and 28 countries, 25 valid in both years). The primary 2014 to 2024 change analysis uses a restricted complete-report paired panel of countries meeting the complete-report criteria in both years (D_GE4 n = 22; FAT n = 13); a fixed panel of the 25 countries valid in both years is analysed as a sensitivity analysis (Section 2.3).",
    "2.2 change panel definition",
)

# ---------------------------------------------------------------- 2.3 methods
lines[64] = rep_line(
    lines[64],
    "or exact enumeration of all sign assignments for the complete-pair main samples in Table 3)",
    "or exact enumeration of all sign assignments for the complete-pair main samples in Table S11)",
    "2.3 perm table pointer",
)
lines[64] = rep_line(
    lines[64],
    "Threshold sensitivity analyses recomputed the restricted main sample, its 13-category medians and the three primary paired differences under alternative no-information share cut-offs (0.10 and 0.30) and fatal 13-category sum thresholds (10 and 30), singly and combined (Supplementary Table S12). Scenario S1 lowered the no-information cut-off to 0.10, S2 raised it to 0.30, S3 lowered the fatal threshold to 10, S4 raised it to 30, S5 combined 0.10 with 10 and S6 combined 0.30 with 30. The primary scenario S0 was unchanged (no-information share of at most 0.20 and fatal 13-category sum of at least 20).",
    "Threshold sensitivity analyses recomputed the restricted main sample, its 13-category medians and the three primary paired differences under alternative no-information share cut-offs (0.10 and 0.30) and fatal 13-category sum thresholds (10 and 30), singly and combined. The scenario definitions, including the primary scenario S0 and the six alternative scenarios S1 to S6, and the scenario-level results are given in Supplementary Table S12.",
    "2.3 threshold scenarios moved",
)

lines[66] = rep_line(
    lines[66],
    "with mean δ and standard deviation s equal to the observed standard deviation of the 25 paired changes, n = 25, two-sided α = 0.05 and 80% power.",
    "with mean δ and standard deviation s equal to the observed standard deviation of the paired changes in the restricted complete-report paired panel, n = 22 for D_GE4 and n = 13 for FAT, two-sided α = 0.05 and 80% power.",
    "2.3 MDC panel n",
)
lines[66] = rep_line(
    lines[66],
    "listed in Supplementary Table S16 as an interval endpoint with no equivalence interpretation",
    "listed in Supplementary Table S18 as an interval endpoint with no equivalence interpretation",
    "2.3 MDC endpoint table pointer",
)

# ---------------------------------------------------------------- 3.1 sample sentence
lines[84] = rep_line(
    lines[84],
    "The same 25 countries were valid in both 2014 and 2024.",
    "The same 25 countries were valid in both 2014 and 2024; of them, 22 met clean_ge4 in both years and 13 met clean_fat in both years and formed the primary 2014 to 2024 change panel.",
    "3.1 restricted change panel",
)

# ---------------------------------------------------------------- 3.2 benchmark paragraph
s = lines[96]
a = s.find("As a descriptive reference, the 2024 country medians")
b_end = "The official Statistics Explained EU aggregate, which uses the reported total as denominator, is reported separately in Section 4 (Eurostat, 2025)."
b = s.find(b_end)
need(a > 0 and b > a, f"3.2 benchmark slice {a} {b}")
NEW_BENCH = (
    "As a descriptive benchmark, the 2024 country medians in the restricted main sample were compared with the 2024 EU27 aggregate from the same hsw_ph3_02 extraction on the same 13-category sum denominator (Supplementary Table S17). "
    "For the five categories with the largest non-fatal shares in the restricted main sample, the 2024 EU27 non-fatal shares were 36.38% for industrial premises (country median 39.07%, 2.69 points higher, shifted 95% CI \u22124.96 to 6.18), 20.40% for commercial services and office areas (19.35%, 1.05 points lower, \u22124.23 to \u22120.82), 11.59% for public areas (13.21%, 1.63 points higher, \u22120.54 to 5.99), 11.34% for construction sites (9.81%, 1.53 points lower, \u22124.57 to 1.82) and 7.27% for health and medical facilities (5.77%, 1.49 points lower, \u22122.43 to \u22120.21). "
    "For the five categories with the largest fatal shares, the 2024 EU27 fatal shares were 29.20% for public areas (country median 29.63%, 0.43 points higher, shifted 95% CI \u22124.80 to 3.30), 23.59% for industrial premises (22.50%, 1.09 points lower, \u22128.77 to 2.68), 18.79% for construction sites (17.72%, 1.07 points lower, \u22124.73 to 4.41), 10.78% for agricultural areas (9.27%, 1.51 points lower, \u22123.28 to 4.03) and 8.18% for commercial services and office areas (4.55%, 3.63 points lower, \u22126.24 to \u22122.62). "
    "Across all 13 categories, the shifted interval included zero for 5 non-fatal categories (IND, CON, PUB, UNDGRD and WTR) and 6 fatal categories (IND, CON, AGR, PUB, AIR and WTR), and excluded zero for the remaining 8 non-fatal categories (AGR, SERV, HLTH, HOM_IN, SPRT, AIR, HPR and OTH) and 7 fatal categories (SERV, HLTH, HOM_IN, SPRT, UNDGRD, HPR and OTH). "
    "The rank correlation between the 2024 country medians and the 2024 EU27 aggregate was 0.9835 for D_GE4 and 0.9665 for FAT, and the five leading categories and their order were identical in both severity categories. "
    "The EU27 aggregate is a single count-weighted value from the same extraction without a reported sampling variance. It includes all 27 member states without the completeness restrictions of the restricted main sample, which includes CH and IS for D_GE4 and CH and NO for FAT and excludes some EU member states, and its no-information share was higher (14.57% for D_GE4 and 12.09% for FAT against restricted main-sample medians of 0.32% and 0.00%). "
    "Because the country median and the EU27 count-weighted aggregate are different summary quantities and the country sets differ, these contrasts are descriptive only; no formal country-level benchmark test was performed and no p value, significance or equivalence statement follows. "
    "TOTAL-denominator shares differ from the 13-category-sum shares (maximum 5.30 and 3.54 percentage points) and were not mixed into this comparison. "
    "Differences and shifted intervals were computed from unrounded values and are displayed to two decimals. "
    "The 2023 EU27 aggregate comparison is retained as a sensitivity reference in Supplementary Table S14. "
)
s = s[:a] + NEW_BENCH + s[b:]
lines[96] = s

# ---------------------------------------------------------------- 3.5 change analysis (restricted panel)
NEW_3_5_A = (
    "Table 4 shows the 2014 to 2024 paired within-country change for the restricted complete-report paired panel (D_GE4 n = 22; FAT n = 13). "
    "For D_GE4, the secondary outcome S2, the change in the industrial premises share, was \u22120.26 percentage points (Q1 \u22122.87; Q3 2.75; bootstrap 95% CI \u22122.51 to 2.05), with 11 countries increasing and 11 decreasing (Wilcoxon p = 0.7332, BH q = 0.8519). "
    "The largest positive D_GE4 changes were +1.12 points for health and medical facilities (16 countries increasing, 5 decreasing and 1 unchanged; p = 0.0457, q = 0.1989), +0.87 for commercial services and office areas (15 increasing, 7 decreasing and 0 unchanged; p = 0.0883, q = 0.2870) and +0.43 for residential areas (17 increasing, 5 decreasing and 0 unchanged; p = 0.0309, q = 0.1989). "
    "Negative D_GE4 changes were seen for public areas (\u22120.55; 8 increasing, 14 decreasing and 0 unchanged), construction sites (\u22120.49; 9 increasing, 13 decreasing and 0 unchanged), agricultural areas (\u22120.35; 8 increasing, 14 decreasing and 0 unchanged) and industrial premises (\u22120.26; 11 increasing, 11 decreasing and 0 unchanged). "
    "Between 2014 and 2024 no paired change was detected after Benjamini\u2013Hochberg correction (all q \u2265 0.05): across the 13 categories the median change ranged from \u22120.55 to +1.12 percentage points for D_GE4 and from \u22122.29 to +3.31 points for FAT, with the largest changes for D_GE4 health and medical facilities (+1.12; bootstrap 95% CI 0.17 to 1.90) and FAT agricultural areas (+3.31; CI \u22121.46 to 6.56); the intervals of both secondary outcomes S2 and S3 included zero. "
    "For FAT, the secondary outcome S3, the change in the construction site share, was +0.25 points (Q1 \u22124.95; Q3 4.15; CI \u22124.95 to 4.15), with 7 countries increasing and 6 decreasing (Wilcoxon p = 0.9165, BH q = 0.9165); public areas changed by \u22121.25 points (5 increasing, 8 decreasing and 0 unchanged) and industrial premises by \u22122.29 points (6 increasing, 7 decreasing and 0 unchanged), while the median changes of the remaining FAT categories ranged from \u22121.63 to +3.31 points and no category passed the BH correction (smallest D_GE4 q = 0.1989 and smallest FAT q = 0.5649) (Supplementary Table S18). "
    "Exact paired sign-flip permutation and sign-test results are reported in Supplementary Tables S11 and S18."
)
lines[116] = NEW_3_5_A

NEW_3_5_B = (
    "In the normal design model with the restricted complete-report paired panel, the minimum detectable change at 80% power (two-sided \u03b1 = 0.05, Wilcoxon signed-rank test) was 2.63 percentage points for the non-fatal industrial premises change (S2, n = 22) and 4.80 points for the fatal construction site change (S3, n = 13), rising to 3.91 and 8.06 points under the Bonferroni correction across the 13 categories; the paired t formula gave 2.47 and 4.30 points and the exact sign test 9.60 and 11.74 points (Supplementary Table S18). "
    "The 90% bootstrap intervals of the paired median changes were \u22122.14 to 1.34 points for S2 and \u22124.95 to 4.15 points for S3. "
    "These observed intervals describe the bootstrap uncertainty around the observed median changes and are reported as uncertainty summaries only, without a formal equivalence test, so a change of the observed order remains compatible with the data and smaller changes cannot be excluded. "
    "The observed median changes (\u22120.26 and +0.25 points) therefore indicate that no change was detected, not that the composition was unchanged or equivalent to zero. "
    "In the 25-country fixed panel, the corresponding sensitivity estimates were \u22120.53 points for S2 (minimum detectable change 2.42 points) and +1.50 points for S3 (7.24 points) (Supplementary Table S16)."
)
lines[118] = NEW_3_5_B

# 3.5 sensitivity paragraph tail: move seven-scenario details to S12
s = lines[120]
marker = "Threshold sensitivity analyses gave the same direction in all seven scenarios in both years:"
i = s.find(marker)
need(i > 0, f"3.5 threshold marker {i}")
s = s[:i] + (
    "Threshold sensitivity analyses under the six alternative completeness scenarios gave median differences in the same direction for the three primary outcomes in both years, with scenario-level ranges, counts and test statistics reported in Supplementary Table S12."
)
lines[120] = s

# ---------------------------------------------------------------- Table 3 footnote
s = lines[307]
start_marker = "perm p = exact two-sided paired sign-flip permutation p for the median paired difference"
end_marker = "); q = Benjamini"
i = s.find(start_marker)
j = s.find(end_marker)
need(i > 0 and j > i, f"table3 note slice {i} {j}")
s = s[:i] + (
    "perm p = exact two-sided paired sign-flip permutation p for the median paired difference (all 2^15 = 32,768 sign assignments in 2024 and 2^17 = 131,072 in 2014; exact tail counts, equality and strict tail components and zero-difference countries for all 13 categories are given in Supplementary Table S11)"
) + s[j:]
lines[307] = s

# ---------------------------------------------------------------- Table 4 changes rows and note
lines[337] = "| 2014→2024 D_GE4 IND change | 22 | — | — | −0.26 | 0.7332 (Wilcoxon) |"
lines[338] = "| 2014→2024 FAT CON change | 13 | — | +0.25 | — | 0.9165 (Wilcoxon) |"
lines[342] = rep_line(
    lines[342],
    "2014–2024 changes are from the 25 countries valid in both years.",
    "2014–2024 changes are from the restricted complete-report paired panel (D_GE4 n = 22, FAT n = 13), with the 25-country fixed-panel sensitivity estimates (−0.53 points for D_GE4 industrial premises, p = 0.4751, and +1.50 points for FAT construction sites, p = 0.0814) reported in Supplementary Table S18.",
    "table4 note change panel",
)

# ---------------------------------------------------------------- Table 6 extract annotation (P2-2)
lines[364] = rep_line(
    lines[364],
    "(full valid sample, sensitivity; 28 countries, 13-category sum denominator)",
    "(full valid sample, sensitivity; 28 countries, 13-category sum denominator; extract of Supplementary Tables S10 and S13)",
    "table6 title extract",
)
lines[432] = rep_line(
    lines[432],
    "Note. Table 6 reports the three focus working-environment categories (public areas, construction sites and industrial premises) for all 28 countries in the full valid sample;",
    "Note. Table 6 is an extract that reports the three focus working-environment categories (public areas, construction sites and industrial premises) for all 28 countries in the full valid sample;",
    "table6 note extract",
)

# ---------------------------------------------------------------- Discussion L137
s = lines[136]
i = s.find("Between 2014 and 2024, no paired change was detected after Benjamini")
need(i > 0, f"L137 marker {i}")
s = s[:i] + (
    "Between 2014 and 2024, no paired change was detected after Benjamini–Hochberg correction in the restricted complete-report paired panel; the largest median changes were +1.12 points (95% CI 0.17 to 1.90) for D_GE4 health and medical facilities and +3.31 points (95% CI −1.46 to 6.56) for FAT agricultural areas."
)
lines[136] = s

# ---------------------------------------------------------------- Discussion L145 change paragraph
s = lines[144]
a = s.find("Between 2014 and 2024 no change in composition was detected.")
b = s.find("The 2014 and 2024 paired differences had the same sign")
need(a == 0 and b > 0, f"L145 slice {a} {b}")
NEW_DISC = (
    "Between 2014 and 2024 no change in composition was detected in the restricted complete-report paired panel. "
    "For non-fatal accidents, the largest median change was +1.12 points for health and medical facilities with 16 of 22 countries increasing, and for fatal accidents +3.31 points for agricultural areas with 8 of 13 countries increasing; neither change was detected after Benjamini–Hochberg correction (q = 0.1989 and q = 0.5649). "
)
s = NEW_DISC + s[b:]
lines[144] = s

# ---------------------------------------------------------------- Limitations L153
s = lines[152]
marker = "Under the normal design model with 25 pairs, the analysis had 80% power to detect changes of about 2.42 percentage points or more in the non-fatal industrial premises share and 7.24 points or more in the fatal construction site share (Supplementary Table S16), so the non-detection of change does not exclude smaller changes."
i = s.find(marker)
need(i > 0, f"L153 marker {i}")
s = s[:i] + (
    "Under the normal design model with the restricted complete-report paired panel (n = 22 for D_GE4 and n = 13 for FAT), the analysis had 80% power to detect changes of about 2.63 percentage points or more in the non-fatal industrial premises share and 4.80 points or more in the fatal construction site share (Supplementary Table S18), so the non-detection of change does not exclude smaller changes. "
    "The 25-country fixed-panel sensitivity analysis had corresponding minimum detectable changes of 2.42 and 7.24 points (Supplementary Table S16)."
)
lines[152] = s

# ---------------------------------------------------------------- Data availability L165
s = lines[164]
s = rep_line(s, "including Supplementary Tables S11 to S16", "including Supplementary Tables S11 to S18", "availability S11-S18")
s = rep_line(s, "Supplementary material comprises seven data and table file groups:",
             "Supplementary material comprises nine data and table file groups:", "availability nine groups")
s = rep_line(s,
             "Table S16 in Eurostat_WorkEnv_Supplementary_Table_S16.md, Table S10 in Table_S10_country_level_all13_2024.md and its csv version,",
             "Table S16 in Eurostat_WorkEnv_Supplementary_Table_S16.md, Table S17 in Eurostat_WorkEnv_Supplementary_Table_S17.md, Table S18 in Eurostat_WorkEnv_Supplementary_Table_S18.md, Table S10 in Table_S10_country_level_all13_2024.md and its csv version,",
             "availability S17 S18 files")
s = rep_line(s, "correspond to the v0.26 snapshot of this manuscript.", "correspond to the v0.27 snapshot of this manuscript.", "availability snapshot")
lines[164] = s

# ---------------------------------------------------------------- P2-4 prevention / inspection paragraph
P24 = (
    "These descriptive contrasts do not identify the causes of the differences between fatal and non-fatal accidents and cannot be used to estimate the effect of any prevention or inspection measure. "
    "They locate the working environments that account for a larger share of recorded fatal than of non-fatal accidents within the same country-year. "
    "For prevention planning and inspection targeting, that composition difference points to public areas, construction sites and agricultural areas as environments whose contribution to the fatal accident mix is relatively high, while industrial premises, commercial services and office areas account for a larger share of non-fatal accidents. "
    "Any review of place-specific prevention or inspection content would require accident mechanism, exposure and employment-denominator data that the present aggregated source does not provide, and the present results neither evaluate an intervention nor attribute differences to a specific cause or to national policy."
)
idx_lim = lines.index("### Limitations")
lines[idx_lim:idx_lim] = [P24, ""]

text = "\n".join(lines)

# ---------------------------------------------------------------- structural assertions
need("DRAFT v0.26" not in text, "stale v0.26 marker")
need("DRAFT v0.27" in text.split("\n")[0], "v0.27 header")
need(text.count("### Table ") == 6, "6 tables")
need(text.count("**Figure ") == 5, "5 figure legends")
need("v0.26 snapshot" not in text, "old snapshot gone")
need("v0.27 snapshot" in text, "v0.27 snapshot present")
# abstract word count
ic = text.find("## Abstract")
je = text.find("**Key words:**")
abs_para = [p.strip() for p in text[ic:je].split("\n") if p.strip() and not p.startswith("##") and not p.startswith("---")]
need(len(abs_para) == 1, f"abstract paragraphs {len(abs_para)}")
aw = len(abs_para[0].split())
need(150 <= aw <= 200, f"abstract words {aw}")
need(aw == 199, f"abstract words expected 199 got {aw}")
# key new values against JSON
need(M2["mdc_wilcoxon_80_pp"] == 2.63 and M3["mdc_wilcoxon_80_pp"] == 4.80, "mdc json")
need("minimum detectable change 2.63 points" in abs_para[0] and "4.80 for S3" in abs_para[0], "abstract new MDC")
need(abs(M2["observed_median_pp"] + 0.26) < 1e-9 and abs(M3["observed_median_pp"] - 0.25) < 1e-9, "changed medians json")
need("restricted complete-report paired panel" in text, "restricted panel wording")
need("25-country fixed-panel sensitivity" in text or "25-country fixed panel" in text, "fixed panel sensitivity wording")
# benchmark numbers vs JSON
brows = sorted(B["comparisons"]["main_vs_eu27|D_GE4"]["vs_eu27_2024_sum13"]["rows"],
               key=lambda r: -r["median_pct"])
for r in brows[:5]:
    need(f"{r['eu27_s13_pct_2dp']:.2f}%" in text, f"EU27 D_GE4 share {r['cat']}")
frows = sorted(B["comparisons"]["main_vs_eu27|FAT"]["vs_eu27_2024_sum13"]["rows"],
               key=lambda r: -r["median_pct"])
for r in frows[:5]:
    need(f"{r['eu27_s13_pct_2dp']:.2f}%" in text, f"EU27 FAT share {r['cat']}")
need(B["comparisons"]["main_vs_eu27|D_GE4"]["vs_eu27_2024_sum13"]["n_includes_zero"] == 5, "benchmark include zero D_GE4")
need(B["comparisons"]["main_vs_eu27|FAT"]["vs_eu27_2024_sum13"]["n_includes_zero"] == 6, "benchmark include zero FAT")
need("Supplementary Table S17" in text and "Supplementary Table S18" in text, "S17 S18 refs")
# P1-3 removals
need("the observed tail counts for the three primary outcomes were k = 256" not in text, "tail count details removed")
need("seven scenarios" not in text, "seven scenario details removed")
need("Scenario S1 lowered" not in text, "scenario mapping removed")
need("sign test p = " not in text, "sign test p values removed")
need("permutation p = " not in text, "permutation p prose removed")
# wording bans
import re as _re
need(not _re.search(r"\bstable\b", text, _re.I), "no stable wording")
need("concentrated in the smaller categories" not in text, "old concentrated wording removed")
need("no formal country-level benchmark test was performed" in text, "benchmark no-test statement")

chk.update({
    "chars": len(text), "lines": text.count("\n") + 1, "diff_chars_vs_v26": len(text) - len(raw),
    "abstract_words": aw, "fails": chk["fails"],
})
if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.27.md", "w", encoding="utf-8").write(text)
json.dump({"chars_ms": len(text), "lines_ms": text.count("\n") + 1, "abstract_words": aw,
           "diff_chars_vs_v26": len(text) - len(raw), "fails": chk["fails"]},
          open(S3 / "make_v27_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

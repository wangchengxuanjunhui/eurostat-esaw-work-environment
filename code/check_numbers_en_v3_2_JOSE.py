# -*- coding: utf-8 -*-
"""R-03 v3.2 JOSE 英文升级稿数字对账与结构核验（2026-12-31）。

Manuscript_en_v3.2_JOSE.md 与以下真源逐项对账：
  - 阶段2-Eurostat作业环境/results_main_restricted_v09.json
  - 阶段2-Eurostat作业环境/results_main_exact_perm_v017.json
  - 阶段2-Eurostat作业环境/results_stage2.json
  - 阶段2-Eurostat作业环境/results_change_restricted_v027.json
  - 阶段2-Eurostat作业环境/results_threshold_sensitivity_v017.json
  - 阶段2-Eurostat作业环境/results_weighted_v02.json
  - 阶段2-Eurostat作业环境/results_benchmark_eu27_2024_v027.json
  - 阶段2-Eurostat作业环境/results_sector_adjust_v08.json
  - 阶段2-Eurostat作业环境/results_mdc_equiv_v023.json
  - 阶段2-Eurostat作业环境/results_re_logit_v023.json
  - 阶段2-Eurostat作业环境/results_paired_smallcount_v07.json
  - 阶段3-Eurostat作业环境/upgrade_U1_external_validation.json
  - 阶段3-Eurostat作业环境/upgrade_U2_uncertainty.json
  - 阶段3-Eurostat作业环境/upgrade_U3_robustness.json
  - 阶段3-Eurostat作业环境/upgrade_U4_implications.json
  - 阶段3-Eurostat作业环境/Table_S1_country_year_full.csv（Table 6 与样本）
  - 阶段3-Eurostat作业环境/Table_S10_country_level_all13_2024.csv（Table 6）
  - 阶段3-Eurostat作业环境/Table_S21 至 S25（U2/U3 机读表）

输出：check_numbers_en_v3.2_JOSE_result.json；无失败退出 0，否则退出 1。
"""
import csv
import io
import json
import re
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-Eurostat作业环境"
S3 = BASE / "阶段3-Eurostat作业环境"
MS = S3 / "Manuscript_en_v3.2_JOSE.md"
OUT = S3 / "check_numbers_en_v3.2_JOSE_result.json"

T_raw = io.open(MS, encoding="utf-8").read()
# 统一负号（U+2212 → ASCII '-'）用于数值定位与解析
T = T_raw.replace("\u2212", "-")

fails = []
passes = [0]


def ck(cond, msg):
    if cond:
        passes[0] += 1
    else:
        fails.append(msg)


def pp(x):
    """proportion → 2dp string (ASCII minus)"""
    return f"{x * 100:.2f}"


def pps(x):
    """proportion → signed 2dp string (ASCII minus)"""
    return f"{x * 100:+.2f}"


def span(a, b):
    """two pp values → 'a–b' if both >= 0 else 'a to b'"""
    if a < 0 or b < 0:
        return f"{a:.2f} to {b:.2f}"
    return f"{a:.2f}–{b:.2f}"


def fnum(x):
    return float(str(x).replace(",", ""))


R = json.load(io.open(S2 / "results_main_restricted_v09.json", encoding="utf-8"))
P = json.load(io.open(S2 / "results_main_exact_perm_v017.json", encoding="utf-8"))
S2R = json.load(io.open(S2 / "results_stage2.json", encoding="utf-8"))
CR = json.load(io.open(S2 / "results_change_restricted_v027.json", encoding="utf-8"))
T17 = json.load(io.open(S2 / "results_threshold_sensitivity_v017.json", encoding="utf-8"))
W = json.load(io.open(S2 / "results_weighted_v02.json", encoding="utf-8"))
BE = json.load(io.open(S2 / "results_benchmark_eu27_2024_v027.json", encoding="utf-8"))
SA = json.load(io.open(S2 / "results_sector_adjust_v08.json", encoding="utf-8"))
MDC = json.load(io.open(S2 / "results_mdc_equiv_v023.json", encoding="utf-8"))
G = json.load(io.open(S2 / "results_re_logit_v023.json", encoding="utf-8"))
SC = json.load(io.open(S2 / "results_paired_smallcount_v07.json", encoding="utf-8"))
U1 = json.load(io.open(S3 / "upgrade_U1_external_validation.json", encoding="utf-8"))
U2 = json.load(io.open(S3 / "upgrade_U2_uncertainty.json", encoding="utf-8"))
U3 = json.load(io.open(S3 / "upgrade_U3_robustness.json", encoding="utf-8"))
U4 = json.load(io.open(S3 / "upgrade_U4_implications.json", encoding="utf-8"))

# S1 与 S10 CSV
S1 = list(csv.DictReader(io.open(S3 / "Table_S1_country_year_full.csv", encoding="utf-8-sig")))
S10 = list(csv.DictReader(io.open(S3 / "Table_S10_country_level_all13_2024.csv", encoding="utf-8-sig")))
S21 = list(csv.DictReader(io.open(S3 / "Table_S21_country_level_wilson_2014_2024.csv", encoding="utf-8-sig")))
S22 = list(csv.DictReader(io.open(S3 / "Table_S22_country_paired_diff_newcombe_2014_2024.csv", encoding="utf-8-sig")))
S23 = list(csv.DictReader(io.open(S3 / "Table_S23_threshold_grid_2014_2024.csv", encoding="utf-8-sig")))
S24 = list(csv.DictReader(io.open(S3 / "Table_S24_leave_one_country_out_2014_2024.csv", encoding="utf-8-sig")))
S25 = list(csv.DictReader(io.open(S3 / "Table_S25_bh_holm_adjustment_2014_2024.csv", encoding="utf-8-sig")))
PANEL = list(csv.DictReader(io.open(S2 / "wrkenv_panel.csv", encoding="utf-8-sig")))

CATS13 = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]

# =====================================================================
# 1. 结构、字数、引用与表图
# =====================================================================
ck(T.lstrip().startswith("> **JOSE Research Article, manuscript file (double-anonymized).**"), "title-block header")
ck("Working-environment composition of non-fatal and fatal occupational accidents in 29 European countries with valid data, 2014–2024: a cross-country measurement audit" in T, "title")
ck("double-anonymized" in T, "double-anonymized marker")
ck("Chengxuan" not in T and "Weihua" not in T and "cumt.edu.cn" not in T, "author identities absent (anonymized)")

m_abs = T.index("## Abstract")
m_kw = T.index("**Keywords:**")
abs_text = T[m_abs:m_kw].replace("## Abstract", "").strip()
abs_words = len(abs_text.split())
ck(abs_words <= 200, f"abstract words <= 200 (got {abs_words})")
ck(abs_words == 199, f"abstract words == 199 (got {abs_words})")
for lab in ["**Purpose:**", "**Materials and methods:**", "**Results:**", "**Conclusions:**"]:
    ck(lab in abs_text, f"abstract label missing {lab}")

kw_line = T[m_kw:T.index("---", m_kw)].strip()
kw = kw_line.replace("**Keywords:**", "").strip()
kws = [k.strip() for k in kw.split(";") if k.strip()]
ck(len(kws) == 7, f"keywords count 7 (got {len(kws)})")
ck(kws == ["Occupational accidents", "Working environment", "Severity", "Eurostat", "ESAW", "Measurement audit", "Europe"], "keyword list")
ck(3 <= len(kws) <= 8, "keywords within 3-8")


def word_tokens(txt):
    lines = []
    for ln in txt.splitlines():
        s = ln.strip()
        if not s or s.startswith("##") or s == "---":
            continue
        lines.append(s)
    return " ".join(lines).split()


def count_words(txt):
    return len(word_tokens(txt))


i_intro = T.index("## 1. Introduction")
i_meth = T.index("## 2. Materials and methods")
i_res = T.index("## 3. Results")
i_disc = T.index("## 4. Discussion")
i_decl = T.index("## Declarations")
i_refs = T.index("## References")
i_tab = T.index("## Tables")
i_fig = T.index("## Figure legends")

wc_main = count_words(T[i_intro:i_decl])
wc_intro = count_words(T[i_intro:i_meth])
wc_meth = count_words(T[i_meth:i_res])
wc_res = count_words(T[i_res:i_disc])
wc_disc = count_words(T[i_disc:i_decl])
ck(wc_main <= 8000, f"main text words <= 8000 (got {wc_main})")
ck(wc_main == 7990, f"main text words == 7990 (got {wc_main})")
ck(wc_intro == 736, f"introduction words == 736 (got {wc_intro})")
ck(wc_meth == 2123, f"methods words == 2123 (got {wc_meth})")
ck(wc_res == 3581, f"results words == 3581 (got {wc_res})")
ck(wc_disc == 1550, f"discussion+implications+limitations+conclusions words == 1550 (got {wc_disc})")

for h in ["## 1. Introduction", "## 2. Materials and methods", "### 2.1 Data source and indicators",
          "### 2.2 Sample construction and definitions", "### 2.3 Composition summary, paired contrasts and sensitivity estimators",
          "### 2.4 Uncertainty of country-level shares and paired differences",
          "### 2.5 Robustness analyses and external validation", "### 2.6 Study size, bias and missing data",
          "## 3. Results", "### 3.1 Sample coverage and data quality", "### 3.2 Working-environment composition in 2024",
          "### 3.3 2014 composition, pooled composition and annual medians",
          "### 3.4 Fatal versus non-fatal working-environment profile within country-years",
          "### 3.5 Changes between 2014 and 2024", "### 3.6 Sensitivity analyses of paired differences",
          "### 3.7 Uncertainty of country-level shares and paired differences", "### 3.8 Robustness and external validation",
          "### 3.9 Combined share of three fatal-heavy locations", "## 4. Discussion",
          "### Implications for occupational safety practice", "### Limitations", "### Conclusions",
          "## Declarations", "## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process",
          "## References", "## Tables", "## Figure legends"]:
    ck(h in T, f"heading missing: {h}")

order = ["## 1. Introduction", "## 2. Materials and methods", "## 3. Results", "## 4. Discussion",
         "## Declarations", "## References", "## Tables", "## Figure legends"]
pos = [T.index(x) for x in order]
ck(pos == sorted(pos), "section order")

# ---- 参考文献 25 条、NLM 编号、首现顺序 ----
refs_block = T[i_refs:i_tab]
ref_lines = [l.strip() for l in refs_block.splitlines() if re.match(r"^\d+\.\s", l.strip())]
ref_nums = [int(re.match(r"^(\d+)\.", l).group(1)) for l in ref_lines]
ck(len(ref_lines) == 25, f"reference count 25 (got {len(ref_lines)})")
ck(ref_nums == list(range(1, 26)), "reference numbering 1..25")
ck("doi:" in refs_block.lower() and refs_block.lower().count("doi:") >= 20, "DOI in reference entries")

body_before_refs = T[:i_refs]
cite_pat = re.compile(r"\[(\d+(?:\s*[,\-–]\s*\d+)*)\]")
cite_nums = []
for m in cite_pat.finditer(body_before_refs):
    for part in re.split(r",", m.group(1)):
        part = part.strip()
        if "–" in part or "-" in part:
            a, b = re.split(r"[-–]", part)
            cite_nums.extend(range(int(a), int(b) + 1))
        elif part:
            cite_nums.append(int(part))
first_seen = []
for n in cite_nums:
    if n not in first_seen:
        first_seen.append(n)
ck(first_seen == list(range(1, 26)), f"citation first appearance 1..25 (got {first_seen})")
ck(set(cite_nums) == set(range(1, 26)), "all 25 references cited")

jose_refs = [l for l in ref_lines if "Int J Occup Saf Ergon" in l]
ck(len(jose_refs) == 4, f"JOSE self-citations == 4 (got {len(jose_refs)})")
ck(len(jose_refs) >= 3, "JOSE self-citations >= 3")
for surname, num in [("Ronconi", 12), ("Olcay", 22), ("Izci", 23), ("Goyal", 24)]:
    hit = [l for l in jose_refs if surname in l]
    ck(len(hit) == 1, f"JOSE self-cite {surname} present once")
    if hit:
        n = int(re.match(r"^(\d+)\.", hit[0]).group(1))
        ck(n == num and n in set(cite_nums), f"JOSE self-cite {surname} is ref {num} and cited")

# ---- 表与图 ----
for i in range(1, 7):
    ck(f"### Table {i}." in T, f"table {i} present")
    ck(f"Table {i}" in T[i_intro:i_decl], f"table {i} cited in main text")
for i in range(1, 6):
    ck(f"**Figure {i}.**" in T, f"figure {i} legend present")
    ck(f"Figure {i}" in T[i_intro:i_decl], f"figure {i} cited in main text")

# ---- 补充表引用 ----
for st in ["S1", "S5", "S6", "S8", "S9", "S10", "S13", "S15", "S17", "S18", "S19", "S20", "S21", "S22", "S23", "S24", "S25"]:
    ck((f"Supplementary Table {st}") in body_before_refs or (f"Table {st}") in body_before_refs or f"Tables S10 and S13" in body_before_refs, f"Table {st} cited")
ck("Supplementary Table S20" in T and "Supplementary Table S24" in T, "S20/S24 cited in text")
for st in ["S21", "S22", "S23", "S24", "S25"]:
    ck(f"Table {st}" in T[i_intro:i_decl], f"{st} cited in main text")

# ---- 语言与禁用 ----
ck(len(re.findall(r"[\u4e00-\u9fff]", T)) == 0, "no Chinese characters")
for bad in ["Safety Science", "SAFETY-D-26-05713", "v0.34", "rejection-handling", "Gate B", "质量", "[To be completed]", "[To be confirmed]", "TODO"]:
    ck(bad not in T, f"forbidden internal marker: {bad}")
ck("causal effect of place" not in T, "no overclaim causal effect of place")
ck("no change was detected" in T, "non-detection wording present")
ck("not that the composition was unchanged or equivalent to zero" in T, "non-equivalence wording present")

# =====================================================================
# 2. 摘要数字
# =====================================================================
for s in ["29 countries, 2014–2024", "25 countries for non-fatal accidents", "17 for fatal", "15 complete pairs"]:
    ck(s in abs_text, f"abstract missing: {s}")
for cat, key in [("IND", "39.07%"), ("SERV", "19.35%"), ("PUB", "13.21%"), ("CON", "9.81%")]:
    x = R["main_composition"]["2024"]["D_GE4"][cat]
    ck(key == f"{pp(x['median'])}%", f"abstract D_GE4 {cat} {key} vs JSON {pp(x['median'])}%")
    ck(key in abs_text, f"abstract lacks D_GE4 {cat} {key}")
for cat, key in [("PUB", "29.63%"), ("IND", "22.50%"), ("CON", "17.72%")]:
    x = R["main_composition"]["2024"]["FAT"][cat]
    ck(key == f"{pp(x['median'])}%", f"abstract FAT {cat} {key} vs JSON {pp(x['median'])}%")
    ck(key in abs_text, f"abstract lacks FAT {cat} {key}")
for cat, txt in [("PUB", "15.50 points in public areas"), ("CON", "10.40 in construction sites"), ("IND", "19.33 lower in industrial premises")]:
    x = R["main_paired"]["2024"]["by_category"][cat]
    ck(txt in abs_text, f"abstract lacks paired clause {txt}")
    ck(abs(abs(fnum(pp(x["median"]))) - fnum(txt.split()[0].lstrip("+−-"))) < 0.005, f"abstract paired {cat} vs JSON {pp(x['median'])}")
ck("all q < 0.01" in abs_text, "abstract q<0.01 clause")
for cat in ("PUB", "CON", "IND"):
    ck(R["main_paired"]["2024"]["by_category"][cat]["bh_q"] < 0.01, f"paired {cat} bh_q < 0.01")
ck("2.63 and 4.80 points" in abs_text, "abstract MDC 2.63 and 4.80")
ck(abs(CR["mdc_restricted"]["S2"]["mdc_wilcoxon_80_pp"] - 2.63) < 0.005, "MDC S2 == 2.63 in JSON")
ck(abs(CR["mdc_restricted"]["S3"]["mdc_wilcoxon_80_pp"] - 4.80) < 0.005, "MDC S3 == 4.80 in JSON")

# =====================================================================
# 3. 方法（第 2 节）
# =====================================================================
ck("31 two-letter country codes" in T, "31 country codes")
codes = ["AT", "BE", "BG", "CH", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IS",
         "IT", "LT", "LU", "LV", "MT", "NL", "NO", "PL", "PT", "RO", "SE", "SI", "SK", "UK"]
ck(all(c in T for c in codes), "all 31 country codes listed")
ck("hsw_ph3_02" in T and "10.2908/HSW_PH3_02" in T, "hsw_ph3_02 and DOI")
ck("21 October 2026" in T and "24 December 2026" in T, "data update and access dates")
ck("15 codes: 12 place categories" in T and "13 analysed categories" in T, "15 codes / 13 categories")
for c in CATS13:
    ck(c in T, f"category code {c} present")
ck("non-fatal accidents with more than three calendar days of absence (D_GE4)" in T and "fatal accidents (FAT)" in T, "severity definitions")
ck("no-information share of at most 0.20" in T and "fatal 13-category sum of at least 20" in T, "complete-report thresholds")
ck("26 and 28 countries, 25 valid in both years" in T, "2014/2024 valid country counts")
v14 = set(U2["sample_sets"]["2014"]["valid_D_GE4"])
v24 = set(U2["sample_sets"]["2024"]["valid_D_GE4"])
ck(len(v14) == 26 and len(v24) == 28 and len(v14 & v24) == 25, f"valid sets 26/28/25 (got {len(v14)}/{len(v24)}/{len(v14 & v24)})")
ck("D_GE4 n = 22; FAT n = 13" in T, "restricted change panel n 22/13")
ck(CR["restricted_panel"]["D_GE4"]["n_pairs"] == 22 and CR["restricted_panel"]["FAT"]["n_pairs"] == 13, "CR panel n 22/13")
ck("maximum 1.04 for FAT in the Netherlands in 2021 and 1.000004 for D_GE4 in the United Kingdom in 2016, displayed as 1.00" in T, "coverage > 1 clause")
g_fat = W["coverage"]["FAT"]["cov_gt_1_geos"][0]
g_ge4 = W["coverage"]["D_GE4"]["cov_gt_1_geos"][0]
ck(g_fat["geo"] == "NL" and g_fat["year"] == 2021 and abs(g_fat["cov_fat"] - 1.04) < 0.001, "FAT cov>1 NL 2021 1.04")
ck(g_ge4["geo"] == "UK" and g_ge4["year"] == 2016 and abs(W["coverage"]["D_GE4"]["cov_max"] - 1.0) < 0.001, "D_GE4 cov max UK 2016 1.00")
ck(abs(W["coverage"]["D_GE4"]["cov_max"] - 1.000004) < 1e-6, "D_GE4 cov max exact 1.000004")
ck("341 country-years" in T, "341 country-years")
ck(S2R["sample_flow"]["grid"] == 341 and S2R["sample_flow"]["n_countries"] == 31, "grid 341 / 31 countries")
ck("2,000 replicates, seed 20261224" in T and S2R["bootstrap_B"] == 2000 and S2R["seed"] == 20261224, "bootstrap 2000/20261224")
ck("20,000 random sign assignments, seeds 20261224 and 20261225" in T and S2R["permutation_B"] == 20000, "permutation 20000 seeds")
ck("15 pairs in 2024 and 17 in 2014" in T and R["main_paired"]["2024"]["n_pairs"] == 15 and R["main_paired"]["2014"]["n_pairs"] == 17, "main pairs 15/17")
ck("(20 pairs)" in T and S2R["sensitivity"]["fat_ge20"]["2024"]["n_pairs"] == 22, "fat_ge20 block present")
ck("20 pairs" in T, "20 pairs mentioned")
ck("α = 0.05/13" in T, "Bonferroni alpha 0.05/13")
ck("simulating the test 2,000 times (seed 20261226)" in T, "MDC simulation 2000/20261226")
ck("80-node adaptive Gauss–Hermite quadrature" in T and "Haldane 0.5 correction" in T, "RE model details")
ck("Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1" in T, "software versions")
ck("z = 1.959963984540054" in T, "Wilson z constant")
ck("(0.05, 0.10, 0.15, 0.20, 0.25 and 0.30)" in T and "(10, 15, 20, 25 and 30)" in T, "threshold grid limits")
ck("giving 30 settings" in T and U3["A_threshold_grid"]["rows_s23"] == 60 and len(S23) == 60, "30 settings / S23 60 rows")
ck("(298 pairs)" in T and "excluded (264 pairs)" in T and "excluded (270 pairs)" in T and "applied (263 pairs)" in T, "flag exclusion pair counts text")
ck(U3["B_flags"]["pooled_2014_2024"]["all_valid_298"]["n_pairs"] == 298, "B flags 298")
ck(U3["B_flags"]["pooled_2014_2024"]["exclude_b_flagged_264"]["n_pairs"] == 264, "B flags 264")
ck(U3["B_flags"]["pooled_2014_2024"]["exclude_2020"]["n_pairs"] == 270, "B flags 270")
ck(U3["B_flags"]["pooled_2014_2024"]["exclude_b_and_2020"]["n_pairs"] == 263, "B flags 263")
ck("tolerances set to the 21 October 2026 revision of 2023 fatal counts (0.05 points non-fatal, 0.25 fatal; 0.05 and 0.75 for sectors)" in T, "revision tolerances in text")
tol = U1["tolerance"]
ck(abs(tol.get("overall_dge4_pp", 0.05) - 0.05) < 1e-9, "tolerance overall D_GE4 0.05")
ck(abs(tol.get("overall_fat_pp", 0.25) - 0.25) < 1e-9, "tolerance overall FAT 0.25")
ck(abs(tol.get("sector_dge4_pp", 0.05) - 0.05) < 1e-9, "tolerance sector D_GE4 0.05")
ck(abs(tol.get("sector_fat_pp", 0.75) - 0.75) < 1e-9, "tolerance sector FAT 0.75")
ck("2 December 2025" in T, "news release date 2 December 2025")
ck("In 2024, the restricted main sample included 25 countries for D_GE4 and 17 for FAT (full valid sample: 28 and 28)" in T, "2.6 sample sizes")
ck(R["main_composition"]["2024"]["D_GE4"]["n_country_years"] == 25 and R["main_composition"]["2024"]["FAT"]["n_country_years"] == 17, "main n 25/17")
ck(S2R["sample_flow"]["by_year"]["2024"]["valid_ge4"] == 28 and S2R["sample_flow"]["by_year"]["2024"]["valid_fat"] == 28, "2024 valid 28/28")

# =====================================================================
# 4. 第 3.1 节与 Table 1
# =====================================================================
sf = S2R["sample_flow"]["by_year"]
ck(sf["2014"]["valid_ge4"] == 26 and sf["2014"]["valid_fat"] == 26, "2014 valid 26/26")
ck(sf["2024"]["clean_ge4"] == 25 and sf["2024"]["clean_fat"] == 17 and sf["2024"]["complete_pair"] == 15, "2024 clean 25/17 pair 15")
ck(sf["2014"]["clean_ge4"] == 23 and sf["2014"]["clean_fat"] == 17 and sf["2014"]["complete_pair"] == 17, "2014 clean 23/17 pair 17")
ck(len(R["sets"]["2024"]["D_GE4"]) == 25 and len(R["sets"]["2024"]["FAT"]) == 17 and len(R["sets"]["2024"]["PAIR"]) == 15, "R sets 2024 25/17/15")
ck(len(R["sets"]["2014"]["D_GE4"]) == 23 and len(R["sets"]["2014"]["FAT"]) == 17 and len(R["sets"]["2014"]["PAIR"]) == 17, "R sets 2014 23/17/17")
ck("United Kingdom had no data from 2020 onward" in T and "UK" in v14 and "UK" not in v24, "UK no data from 2020")
ck("298 country-years for D_GE4 and 298 for FAT, in 29 countries each" in T, "298/298 29 countries")
ck(S2R["completeness"]["D_GE4"]["n_valid"] == 298 and S2R["completeness"]["FAT"]["n_valid"] == 298, "n_valid 298/298")
ck(len(v14) == 26 and len(v24) == 28, "valid 26/28")

# Table 1 逐行
t1_block = T[T.index("### Table 1."):T.index("### Table 2.")]
for s in [
    "| Potential country-years (31 countries × 11 years) | 341 |",
    "| Valid D_GE4 country-years (total > 0 and 13-category sum > 0) | 298 (29 countries; 2024: 28 countries) |",
    "| Valid FAT country-years (total > 0 and 13-category sum > 0) | 298 (29 countries; 2024: 28 countries) |",
    "| 2014 full valid sample (sensitivity) | D_GE4 26 countries; FAT 26 countries |",
    "| 2024 full valid sample (sensitivity) | D_GE4 28 countries; FAT 28 countries |",
    "| 2024 restricted main sample (primary) | clean_ge4 25 countries; clean_fat 17 countries; complete pairs 15 |",
    "| 2014 restricted main sample (primary) | clean_ge4 23 countries; clean_fat 17 countries; complete pairs 17 |",
    "| Countries valid in both 2014 and 2024 | 25 |",
    "| D_GE4 coverage ratio (13-category sum / TOTAL), median (Q1–Q3) | 99.28% (95.42–99.94) |",
    "| D_GE4 coverage ratio ≥ 0.95 | 75.84% of valid country-years |",
    "| FAT coverage ratio (13-category sum / TOTAL), median (Q1–Q3) | 100.00% (90.62–100.00) |",
    "| FAT coverage ratio ≥ 0.95 | 69.46% of valid country-years |",
    "| No-information share, full valid sample, D_GE4 median (Q3); country-years > 20% | 0.72% (4.54%); 10.74% |",
    "| No-information share, full valid sample, FAT median (Q3); maximum; country-years > 20% | 0.00% (9.25%); 87.88%; 17.79% |",
    "| Residual share (TOTAL minus 13-category sum minus NINFO) ≤ 20% | 100% of valid country-years in both severity categories (median 0%) |",
    "| Country-years with break-in-series flag (b) | 36 in 2014–2024 (2017: 3; 2019: 1; 2020: 29; 2022: 1; 2023: 2); 34 of the 298 valid paired country-years (2020: 27; other years: 7) |",
    "| 2024 FAT count across 28 valid countries, median (minimum; maximum) | 42 (4; 830) fatal accidents |",
    "| 2024 countries with reported fatal total <10 / <20 / <30 | 4 / 6 / 11 |",
    "| 2024 countries with fatal 13-category sum <10 / <20 / <30 | 5 / 8 / 14 |",
    "| 2024 countries with no-information share > 20% | D_GE4: DK, FR, NO; FAT: DK, FI, HR, IE, IT |",
]:
    ck(s in t1_block, f"Table 1 row missing: {s[:70]}")

# 从 JSON 计算并核对 Table 1 关键数
cD = S2R["completeness"]["D_GE4"]
cF = S2R["completeness"]["FAT"]
ck(f"{pp(cD['cov']['median'])}% ({pp(cD['cov']['q1'])}–{pp(cD['cov']['q3'])})" == "99.28% (95.42–99.94)", "D_GE4 cov median/q1/q3")
ck(abs(cD["cov"]["pct_ge_095"] * 100 - 75.84) < 0.005, "D_GE4 cov>=0.95 75.84")
ck(abs(cD["ninfo_share"]["median"] * 100 - 0.72) < 0.005 and abs(cD["ninfo_share"]["q3"] * 100 - 4.54) < 0.005 and abs(cD["ninfo_share"]["pct_gt_020"] * 100 - 10.74) < 0.005, "D_GE4 NINFO values")
ck(f"{pp(cF['cov']['median'])}% ({pp(cF['cov']['q1'])}–{pp(cF['cov']['q3'])})" == "100.00% (90.62–100.00)", "FAT cov median/q1/q3")
ck(abs(cF["cov"]["pct_ge_095"] * 100 - 69.46) < 0.005, "FAT cov>=0.95 69.46")
ck(abs(cF["ninfo_share"]["q3"] * 100 - 9.25) < 0.005 and abs(cF["ninfo_share"]["max"] * 100 - 87.88) < 0.005 and abs(cF["ninfo_share"]["pct_gt_020"] * 100 - 17.79) < 0.005, "FAT NINFO values")
ck(cD["resid_share"]["pct_le_020"] == 1.0 and cF["resid_share"]["pct_le_020"] == 1.0 and cD["resid_share"]["median"] == 0.0 and cF["resid_share"]["median"] == 0.0, "residual <=20 100% median 0")
bf = S2R["bflag_by_year"]
total_flag = sum(v["pair"] for v in bf.values())
ck(total_flag == 36, f"break flags total 36 (got {total_flag})")
ck(bf["2017"]["pair"] == 3 and bf["2019"]["pair"] == 1 and bf["2020"]["pair"] == 29 and bf["2022"]["pair"] == 1 and bf["2023"]["pair"] == 2, "bflag by year")
fc = S2R["fat_2024_counts"]
ck(fc["median"] == 42.0 and fc["min"] == 4.0 and fc["max"] == 830.0 and fc["n"] == 28, "2024 FAT median/min/max 42/4/830")
ck(fc["lt10"] == 4 and fc["lt20"] == 6 and fc["lt30"] == 11, "reported fatal total lt10/20/30 = 4/6/11")
ck(fc["lt20_geos"] == ["CY", "EE", "IS", "LU", "MT", "SI"], "reported total lt20 geos")
ck(S2R["unk_gt20"]["ge4"] == ["DK", "FR", "NO"] and S2R["unk_gt20"]["fat"] == ["DK", "FI", "HR", "IE", "IT"], "NINFO>20 geos")
# fatal 13-category sum <10 / <20 / <30 counts from S21 CSV (2024, FAT, full valid)
fat13_2024 = {}
for r in S21:
    if r["year"] == "2024" and r["severity"] == "FAT":
        x = fnum(r["x"])
        fat13_2024[r["geo"]] = fat13_2024.get(r["geo"], 0) + x
lt = [sum(1 for v in fat13_2024.values() if v < t) for t in (10, 20, 30)]
ck(lt == [5, 8, 14], f"fatal 13-cat sum lt10/20/30 = 5/8/14 (got {lt})")
sum13_lt20 = sorted([k for k, v in fat13_2024.items() if v < 20])
ck(sum13_lt20 == ["CY", "DK", "EE", "IE", "IS", "LU", "MT", "SI"], f"sum13 lt20 geos (got {sum13_lt20})")
# 2014 main FAT AGR median = 10.62（Python round-half-even；见 S24）
ck(R["main_composition"]["2014"]["FAT"]["AGR"]["median"] == 0.10625, "2014 FAT AGR median == 0.10625")

# 3.1 正文 coverage 句
ck("coverage ratio (13-category sum divided by TOTAL) had a median of 99.28% (Q1 95.42%; Q3 99.94%)" in T, "3.1 D_GE4 coverage sentence")
ck("was at least 0.95 in 75.84% of valid country-years" in T, "3.1 cov>=0.95 D_GE4")
ck("no-information share had a median of 0.72% (Q3 4.54%) and exceeded 20% in 10.74% of valid country-years" in T, "3.1 D_GE4 NINFO sentence")
ck("median coverage ratio was 100.00% (Q1 90.62%; Q3 100.00%) and coverage was at least 0.95 in 69.46% of valid country-years" in T, "3.1 FAT coverage sentence")
ck("no-information share had a median of 0.00% (Q3 9.25%) and exceeded 20% in 17.79% of valid country-years (maximum 87.88%)" in T, "3.1 FAT NINFO sentence")
ck("residual share had a median of 0% and was at most 20% in all valid country-years" in T, "3.1 residual sentence")
ck("A break-in-series flag was present in 36 country-years in 2014–2024, concentrated in 2020 (29); 3 were flagged in 2017, 1 in 2019, 1 in 2022 and 2 in 2023. Of the 298 valid paired country-years, 34 were flagged (27 in 2020, 7 in other years); BE and SE in 2020 were flagged outside that sample." in T, "3.1 flag sentence")
ck("country-level fatal total had a median of 42 accidents (range 4 to 830)" in T, "3.1 fatal total median 42 range 4-830")
ck("fewer than 20 fatal accidents were recorded in six countries on the reported total and in eight on the 13-category fatal sum (CY, DK, EE, IE, IS, LU, MT, SI)" in T, "3.1 <20 FAT counts")
ck("three countries for D_GE4 (DK, FR, NO) and in five for FAT (DK, FI, HR, IE, IT)" in T, "3.1 NINFO >20 countries")

# =====================================================================
# 5. 第 3.2 节与 Table 2
# =====================================================================
c24d = R["main_composition"]["2024"]["D_GE4"]
c24f = R["main_composition"]["2024"]["FAT"]


def rng(a, b):
    return span(a * 100, b * 100)


def tri(x):
    return (f"{pp(x['median'])}% (Q1 {pp(x['q1'])}%; Q3 {pp(x['q3'])}%; "
            f"bootstrap 95% CI {rng(x['ci95'][0], x['ci95'][1])})")


def zz(x):
    return f"{pp(x['median'])}% ({rng(x['q1'], x['q3'])}; CI {rng(x['ci95'][0], x['ci95'][1])})"


ck("In the main D_GE4 sample of 25 countries" in T, "3.2 main D_GE4 sample sentence")
ck("industrial premises (IND) at " + tri(c24d["IND"]) in T, "3.2 D_GE4 IND")
ck("commercial services and office areas (SERV) at " + zz(c24d["SERV"]) in T, "3.2 D_GE4 SERV")
ck("public areas (PUB) at " + zz(c24d["PUB"]) in T, "3.2 D_GE4 PUB")
ck("construction sites (CON) at " + zz(c24d["CON"]) in T, "3.2 D_GE4 CON")
ck("health and medical facilities (HLTH) at " + zz(c24d["HLTH"]) in T, "3.2 D_GE4 HLTH")
ck("Agricultural areas (AGR) accounted for " + zz(c24d["AGR"]) in T, "3.2 D_GE4 AGR")
ck("residential areas (HOM_IN) for " + zz(c24d["HOM_IN"]) in T, "3.2 D_GE4 HOM_IN")
tail6 = ("The remaining six categories each had a median share at or below "
         f"{pp(c24d['SPRT']['median'])}%: sports facilities {pp(c24d['SPRT']['median'])}%, "
         f"water-related locations {pp(c24d['WTR']['median'])}%, other locations {pp(c24d['OTH']['median'])}%, "
         f"air or high altitude {pp(c24d['AIR']['median'])}%, underground locations {pp(c24d['UNDGRD']['median'])}% "
         f"and high-pressure environments {pp(c24d['HPR']['median'])}%.")
ck(tail6 in T, "3.2 remaining six categories")
ck(max(c24d[c]["median"] for c in ["SPRT", "WTR", "OTH", "AIR", "UNDGRD", "HPR"]) == c24d["SPRT"]["median"], "remaining six max is SPRT")

ck("For fatal accidents in the restricted main sample of 17 countries" in T, "3.2 FAT main sentence")
ck("public areas (PUB) at " + tri(c24f["PUB"]) in T, "3.2 FAT PUB")
ck("industrial premises (IND) at " + zz(c24f["IND"]) in T, "3.2 FAT IND")
ck("construction sites (CON) at " + zz(c24f["CON"]) in T, "3.2 FAT CON")
ck("agricultural areas (AGR) at " + zz(c24f["AGR"]) in T, "3.2 FAT AGR")
ck("commercial services and office areas (SERV) at " + zz(c24f["SERV"]) in T, "3.2 FAT SERV")
ck(f"air or high altitude at {pp(c24f['AIR']['median'])}% ({rng(c24f['AIR']['q1'], c24f['AIR']['q3'])})" in T, "3.2 FAT AIR")
ck(f"Residential areas accounted for {pp(c24f['HOM_IN']['median'])}% ({rng(c24f['HOM_IN']['q1'], c24f['HOM_IN']['q3'])}) "
   f"and water-related locations for {pp(c24f['WTR']['median'])}% ({rng(c24f['WTR']['q1'], c24f['WTR']['q3'])})" in T, "3.2 FAT HOM_IN/WTR")
ck("the remaining five categories each had a median share of 0.00%" in T, "3.2 FAT remaining five zero")
ck(sum(1 for c in CATS13 if c24f[c]["median"] == 0.0) == 5, "FAT main five zero medians")

fv24d = S2R["composition_2024"]["SUM13"]["D_GE4"]
fv24f = S2R["composition_2024"]["SUM13"]["FAT"]
s_fv24 = (f"In the full valid sample of 28 countries (sensitivity analysis), the median D_GE4 shares were "
          f"{pp(fv24d['IND']['median'])}% for industrial premises, {pp(fv24d['SERV']['median'])}% for commercial services "
          f"and office areas, {pp(fv24d['PUB']['median'])}% for public areas and {pp(fv24d['CON']['median'])}% for construction "
          f"sites, and the median FAT shares were {pp(fv24f['PUB']['median'])}% for public areas, "
          f"{pp(fv24f['IND']['median'])}% for industrial premises and {pp(fv24f['CON']['median'])}% for construction sites")
ck(s_fv24 in T, "3.2 full valid 2024 sentence")
vs = R["vs_full_sample"]
ck(f"the rank correlation between the restricted main sample and the full valid sample was "
   f"{vs['2024|D_GE4|main_vs_full']['spearman_vs_full']:.3f} for D_GE4 and "
   f"{vs['2024|FAT|main_vs_full']['spearman_vs_full']:.3f} for FAT" in T, "3.2 main-vs-full rank correlation")
ck(f"a maximum absolute median difference of {vs['2024|D_GE4|main_vs_full']['max_abs_median_diff_pp']:.2f} and "
   f"{vs['2024|FAT|main_vs_full']['max_abs_median_diff_pp']:.2f} percentage points" in T, "3.2 main-vs-full max diff")

t24d = S2R["composition_2024"]["TOTAL"]["D_GE4"]
t24f = S2R["composition_2024"]["TOTAL"]["FAT"]
s_tot = (f"With the official reported total as denominator in 2024, median D_GE4 shares were "
         f"{pp(t24d['IND']['median'])}% (industrial premises), {pp(t24d['SERV']['median'])}% (commercial services and office areas), "
         f"{pp(t24d['PUB']['median'])}% (public areas) and {pp(t24d['CON']['median'])}% (construction sites), and median FAT shares "
         f"were {pp(t24f['PUB']['median'])}% (public areas), {pp(t24f['CON']['median'])}% (construction sites), "
         f"{pp(t24f['IND']['median'])}% (industrial premises), {pp(t24f['AGR']['median'])}% (agricultural areas) and "
         f"{pp(t24f['SERV']['median'])}% (commercial services and office areas)")
ck(s_tot in T, "3.2 reported-total sentence")
rc = S2R["rank_consistency"]
ck(f"the 13-category rank order was identical under the two denominators for D_GE4 (Spearman ρ = "
   f"{rc['2024_D_GE4']['spearman']:.3f}) and nearly identical for FAT (ρ = {rc['2024_FAT']['spearman']:.3f})" in T,
   "3.2 denominator rank consistency")

eud = BE["eu27"]["2024|D_GE4"]["share_sum13_pct_2dp"]
euf = BE["eu27"]["2024|FAT"]["share_sum13_pct_2dp"]
s_eu = (f"The 2024 EU27 aggregate on the same 13-category sum denominator had shares of {eud['IND']:.2f}% (industrial premises), "
        f"{eud['SERV']:.2f}% (commercial services and office areas), {eud['PUB']:.2f}% (public areas) and "
        f"{eud['CON']:.2f}% (construction sites) for non-fatal accidents, and {euf['PUB']:.2f}% (public areas), "
        f"{euf['IND']:.2f}% (industrial premises), {euf['CON']:.2f}% (construction sites) and {euf['AGR']:.2f}% "
        f"(agricultural areas) for fatal accidents (Supplementary Table S17 Panel A).")
ck(s_eu in T, "3.2 EU27 2024 sentence")

# Table 2 Panel A
t2 = T[T.index("### Table 2."):T.index("### Table 3.")]
pa = t2.split("**Panel A.")[1].split("**Panel B.")[0]
rows = [l for l in pa.split("\n") if l.startswith("| ") and not l.startswith("|---")][1:]
ck(len(rows) == 13, f"Table 2A rows 13 (got {len(rows)})")
order2 = ["IND", "SERV", "PUB", "CON", "HLTH", "AGR", "HOM_IN", "SPRT", "WTR", "OTH", "AIR", "UNDGRD", "HPR"]
for row, cat in zip(rows, order2):
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    ck(cells[0].split()[0] == cat, f"Table 2A order {cells[0]}")
    for sev, cell in (("D_GE4", cells[1]), ("FAT", cells[2])):
        x = R["main_composition"]["2024"][sev][cat]
        m = re.match(r"([\d.]+)% \(([\d.]+)–([\d.]+)\), CI ([\d.]+)–([\d.]+)", cell)
        ck(m is not None, f"Table 2A parse {cat} {sev}: {cell}")
        if m:
            vals = [float(v) for v in m.groups()]
            exp = [round(x["median"] * 100, 2), round(x["q1"] * 100, 2), round(x["q3"] * 100, 2),
                   round(x["ci95"][0] * 100, 2), round(x["ci95"][1] * 100, 2)]
            ck(all(abs(a - b) < 0.011 for a, b in zip(vals, exp)), f"Table 2A value {cat} {sev}: {vals} vs {exp}")

# Table 2 Panel B
pb = t2.split("**Panel B.")[1]
rowsb = [l for l in pb.split("\n") if l.startswith("| ") and not l.startswith("|---")][1:]
ck(len(rowsb) == 13, f"Table 2B rows 13 (got {len(rowsb)})")
comp24 = S2R["composition_2024"]


def rankmap(comp):
    order = sorted(CATS13, key=lambda c: -comp[c]["median"])
    return {c: i + 1 for i, c in enumerate(order)}


rm24d = rankmap(comp24["SUM13"]["D_GE4"])
rm24f = rankmap(comp24["SUM13"]["FAT"])
for row in rowsb:
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    cat = cells[0]
    ck(cat in CATS13, f"Table 2B cat {cat}")
    ck(int(cells[1]) == rm24d[cat], f"Table 2B D_GE4 rank {cat}: {cells[1]} vs {rm24d[cat]}")
    ck(abs(float(cells[2].strip("%")) - comp24["TOTAL"]["D_GE4"][cat]["median"] * 100) < 0.011,
       f"Table 2B D_GE4 reported-total median {cat}: {cells[2]} vs {comp24['TOTAL']['D_GE4'][cat]['median']*100:.2f}")
    ck(int(cells[3]) == rm24f[cat], f"Table 2B FAT rank {cat}: {cells[3]} vs {rm24f[cat]}")
    ck(abs(float(cells[4].strip("%")) - comp24["TOTAL"]["FAT"][cat]["median"] * 100) < 0.011,
       f"Table 2B FAT reported-total median {cat}: {cells[4]} vs {comp24['TOTAL']['FAT'][cat]['median']*100:.2f}")
ck(f"Spearman ρ between main-denominator and reported-total rank orders: {rc['2024_D_GE4']['spearman']:.3f} (D_GE4), "
   f"{rc['2024_FAT']['spearman']:.3f} (FAT)" in T, "Table 2 note Spearman")
ck("the median D_GE4 shares were 37.95% for industrial premises, 19.28% for commercial services and office areas, "
   "13.83% for public areas and 9.82% for construction sites, and the median FAT shares were 27.14%, 21.52% and 21.49%" in T,
   "Table 2 note full valid sample values")

# =====================================================================
# 6. 第 3.3 节（2014 与 pooled）
# =====================================================================
c14d = R["main_composition"]["2014"]["D_GE4"]
c14f = R["main_composition"]["2014"]["FAT"]
s_14d = (f"In the 2014 restricted main sample (23 countries for D_GE4; 17 for FAT), the median D_GE4 shares were "
         f"{pp(c14d['IND']['median'])}% for industrial premises, {pp(c14d['SERV']['median'])}% for commercial services and "
         f"office areas, {pp(c14d['PUB']['median'])}% for public areas, {pp(c14d['CON']['median'])}% for construction sites, "
         f"{pp(c14d['HLTH']['median'])}% for health and medical facilities and {pp(c14d['AGR']['median'])}% for agricultural areas")
ck(s_14d in T, "3.3 2014 restricted D_GE4 sentence")
s_14f = (f"the median FAT shares were {pp(c14f['PUB']['median'])}% for public areas, {pp(c14f['IND']['median'])}% for industrial "
         f"premises, {pp(c14f['CON']['median'])}% for construction sites, {pp(c14f['AGR']['median'])}% for agricultural areas and "
         f"{pp(c14f['SERV']['median'])}% for commercial services and office areas")
ck(s_14f in T, "3.3 2014 restricted FAT sentence (10.62)")
ck(f"{pp(c14f['AGR']['median'])}%" == "10.62%", "2014 FAT AGR formats to 10.62")

fv14d = S2R["composition_2014"]["SUM13"]["D_GE4"]
fv14f = S2R["composition_2014"]["SUM13"]["FAT"]
s_fv14 = (f"In the 2014 full valid sample of 26 countries, the median D_GE4 shares were {pp(fv14d['IND']['median'])}%, "
          f"{pp(fv14d['SERV']['median'])}%, {pp(fv14d['PUB']['median'])}%, {pp(fv14d['CON']['median'])}%, "
          f"{pp(fv14d['HLTH']['median'])}% and {pp(fv14d['AGR']['median'])}% for the same six categories, and the median FAT "
          f"shares were {pp(fv14f['PUB']['median'])}% for public areas, {pp(fv14f['IND']['median'])}% for industrial premises "
          f"and {pp(fv14f['CON']['median'])}% for construction sites")
ck(s_fv14 in T, "3.3 2014 full valid sentence")
st = S2R["stability_2014_2024"]
ck(f"The 13-category rank correlation between 2014 and 2024 was {st['D_GE4']['spearman']:.3f} for both severity categories" in T,
   "3.3 2014-2024 rank correlation 0.978")
ck(abs(st["D_GE4"]["spearman"] - 0.978) < 0.0005 and abs(st["FAT"]["spearman"] - 0.978) < 0.0005, "stability spearman 0.978 both")

pd_pool = S2R["composition_pooled"]["D_GE4"]
pf_pool = S2R["composition_pooled"]["FAT"]
ck("Table S5 shows the pooled composition of the full valid sample over 2014–2024." in T, "3.3 S5 sentence")
ck(f"Across {pd_pool['n_country_years']} D_GE4 country-years in {pd_pool['n_countries']} countries, the median shares were "
   f"{pp(pd_pool['IND']['median'])}% for industrial premises (Q1 {pp(pd_pool['IND']['q1'])}%; Q3 {pp(pd_pool['IND']['q3'])}%; "
   f"CI {rng(pd_pool['IND']['ci95'][0], pd_pool['IND']['ci95'][1])})" in T, "3.3 pooled D_GE4 IND")
for cat, nm in [("SERV", "commercial services and office areas"), ("PUB", "public areas"), ("CON", "construction sites"), ("HLTH", "health and medical facilities")]:
    ck(f"{pp(pd_pool[cat]['median'])}% for {nm} (CI {rng(pd_pool[cat]['ci95'][0], pd_pool[cat]['ci95'][1])})" in T, f"3.3 pooled D_GE4 {cat}")
ck(f"Across {pf_pool['n_country_years']} FAT country-years, the median shares were {pp(pf_pool['PUB']['median'])}% for public areas "
   f"(CI {rng(pf_pool['PUB']['ci95'][0], pf_pool['PUB']['ci95'][1])})" in T, "3.3 pooled FAT PUB")
for cat, nm in [("IND", "industrial premises"), ("CON", "construction sites"), ("AGR", "agricultural areas"), ("SERV", "commercial services and office areas")]:
    ck(f"{pp(pf_pool[cat]['median'])}% for {nm} (CI {rng(pf_pool[cat]['ci95'][0], pf_pool[cat]['ci95'][1])})" in T, f"3.3 pooled FAT {cat}")

tr = S2R["trajectory"]
ck(f"for D_GE4, the median industrial premises share was {pp(tr['2014']['D_GE4']['medians']['IND'])}% in 2014 "
   f"(n = {tr['2014']['D_GE4']['n_main']}) and {pp(tr['2024']['D_GE4']['medians']['IND'])}% in 2024 (n = {tr['2024']['D_GE4']['n_main']})" in T,
   "3.3 annual series endpoints")
inter = [tr[str(y)]["D_GE4"]["medians"]["IND"] for y in range(2015, 2024)]
ck(f"with intermediate values between {pp(min(inter))}% and {pp(max(inter))}%" in T, "3.3 intermediate annual range")
ck(f"In 2020, {tr['2020']['D_GE4']['n_flag_b']} of {tr['2020']['D_GE4']['n_main']} valid country-years carried a break-in-series flag" in T,
   "3.3 2020 flag 27 of 28")

# =====================================================================
# 7. 第 3.4 节与 Table 3
# =====================================================================
p24 = R["main_paired"]["2024"]["by_category"]
p14 = R["main_paired"]["2014"]["by_category"]
ck("In 2024, 15 country-years met the complete-report criteria for both severity categories and formed the primary paired sample." in T, "3.4 15 pairs sentence")


def qstr(q):
    return "q = 0.0033" if abs(q - 0.0033) < 1e-9 else None


ck(f"For the primary outcome P1, the FAT minus D_GE4 difference in the share of public areas was {pps(p24['PUB']['median'])} percentage "
   f"points (Q1 {pp(p24['PUB']['q1'])}; Q3 {pp(p24['PUB']['q3'])}; bootstrap 95% CI {rng(p24['PUB']['ci95'][0], p24['PUB']['ci95'][1])}), "
   f"with a higher FAT share in {p24['PUB']['n_pos']} of 15 pairs and a lower share in {p24['PUB']['n_neg']} "
   f"(Wilcoxon p = {p24['PUB']['wilcoxon_p']:.4f}, BH q = {p24['PUB']['bh_q']:.4f})." in T, "3.4 P1 sentence")
ck(f"For the primary outcome P2, the difference in the share of construction sites was {pps(p24['CON']['median'])} points "
   f"(Q1 {pp(p24['CON']['q1'])}; Q3 {pp(p24['CON']['q3'])}; CI {rng(p24['CON']['ci95'][0], p24['CON']['ci95'][1])}), "
   f"with {p24['CON']['n_pos']} of 15 pairs higher and {p24['CON']['n_neg']} lower (Wilcoxon p = {p24['CON']['wilcoxon_p']:.4f}, "
   f"BH q = {p24['CON']['bh_q']:.4f})." in T, "3.4 P2 sentence")
ck(f"For the primary outcome P3, the difference in the share of industrial premises was {pps(p24['IND']['median'])} points "
   f"(Q1 {pp(p24['IND']['q1'])}; Q3 {pp(p24['IND']['q3'])}; CI {rng(p24['IND']['ci95'][0], p24['IND']['ci95'][1])}), "
   f"with {p24['IND']['n_pos']} of 15 pairs higher and {p24['IND']['n_neg']} lower (Wilcoxon p = {p24['IND']['wilcoxon_p']:.4f}, "
   f"BH q = {p24['IND']['bh_q']:.4f})." in T, "3.4 P3 sentence")
ck(f"the FAT share was also higher for agricultural areas ({pps(p24['AGR']['median'])} points; {p24['AGR']['n_pos']} of 15 pairs; "
   f"q = {p24['AGR']['bh_q']:.4f})" in T, "3.4 AGR")
ck(f"and lower for commercial services and office areas ({pps(p24['SERV']['median'])}; {p24['SERV']['n_pos']} of 15; "
   f"q = {p24['SERV']['bh_q']:.4f})" in T, "3.4 SERV")
ck(f"and health and medical facilities ({pps(p24['HLTH']['median'])}; {p24['HLTH']['n_pos']} of {p24['HLTH']['n_neg']}; "
   f"q = {p24['HLTH']['bh_q']:.4f})" in T, "3.4 HLTH")
ck(p24['HOM_IN']['n'] == 15 and p24['SPRT']['n'] == 15 and p24['OTH']['n'] == 15, "3.4 n = 15 pairs for HOM_IN/SPRT/OTH")
ck(f"for residential areas the difference was {pps(p24['HOM_IN']['median'])} points ({p24['HOM_IN']['n_pos']} of 15 pairs higher and {p24['HOM_IN']['n_neg']} lower)" in T, "3.4 HOM_IN")
ck(f"for sports facilities {pps(p24['SPRT']['median'])} ({p24['SPRT']['n_pos']} of 15 higher and {p24['SPRT']['n_neg']} lower)" in T, "3.4 SPRT")
ck(f"and for other locations {pps(p24['OTH']['median'])} ({p24['OTH']['n_pos']} of 15 higher and {p24['OTH']['n_neg']} lower; q = {p24['OTH']['bh_q']:.4f})" in T, "3.4 OTH")
ck(f"For air or high altitude the median difference was {pps(p24['AIR']['median'])} points ({p24['AIR']['n_pos']} of 15 pairs; "
   f"p = {p24['AIR']['wilcoxon_p']:.4f}, q = {p24['AIR']['bh_q']:.4f})" in T, "3.4 AIR")
ck(f"for water-related locations {pps(p24['WTR']['median'])} points ({p24['WTR']['n_pos']} of 15; "
   f"p = {p24['WTR']['wilcoxon_p']:.4f}, q = {p24['WTR']['bh_q']:.4f})" in T, "3.4 WTR")
ck("for underground locations and high-pressure environments 0.00 points" in T and p24["UNDGRD"]["median"] == 0 and p24["HPR"]["median"] == 0, "3.4 UNDGRD/HPR zero")
ck(f"The 2014 complete-pair comparison (17 pairs) showed the same direction: {pps(p14['PUB']['median'])} points for public areas "
   f"({p14['PUB']['n_pos']} of 17 pairs higher; q = {p14['PUB']['bh_q']:.4f})" in T, "3.4 2014 PUB")
ck(f"{pps(p14['CON']['median'])} for construction sites ({p14['CON']['n_pos']} of 17; q = {p14['CON']['bh_q']:.4f})" in T, "3.4 2014 CON")
ck(f"{pps(p14['AGR']['median'])} for agricultural areas ({p14['AGR']['n_pos']} of 17; q = {p14['AGR']['bh_q']:.4f})" in T, "3.4 2014 AGR")
ck(f"{pps(p14['IND']['median'])} for industrial premises ({p14['IND']['n_pos']} of 17; q = {p14['IND']['bh_q']:.4f})" in T, "3.4 2014 IND")
ck(f"{pps(p14['SERV']['median'])} for commercial services and office areas ({p14['SERV']['n_pos']} of 17; q = {p14['SERV']['bh_q']:.4f})" in T, "3.4 2014 SERV")
ck(f"{pps(p14['HLTH']['median'])} for health and medical facilities ({p14['HLTH']['n_pos']} of {p14['HLTH']['n_neg']})" in T, "3.4 2014 HLTH")

d14full = S2R["diff_fat_minus_ge4"]["2014"]
d24full = S2R["diff_fat_minus_ge4"]["2024"]
ck(f"In the 2014 full valid sample of 26 pairs the corresponding differences were {pps(d14full['PUB']['median'])}, "
   f"{pps(d14full['CON']['median'])} and {pps(d14full['IND']['median'])} points" in T, "3.4 2014 full valid 26 pairs")
ck(f"Sensitivity estimators for the 2024 contrast were the full valid sample (28 pairs: {pps(d24full['PUB']['median'])}, "
   f"{pps(d24full['CON']['median'])} and {pps(d24full['IND']['median'])} points; all q = {d24full['PUB']['q_wilcoxon_bh']:.4f} in the 13-category Benjamini–Hochberg family)" in T, "3.4 2024 full valid 28 pairs")
sc24 = SC["paired"]["2024"]["cats"]
sc14 = SC["paired"]["2014"]["cats"]
ck(f"and the 20 pairs with a fatal 13-category sum of at least 20 ({pps(sc24['PUB']['fat_sum13_ge20']['median'])}, "
   f"{pps(sc24['CON']['fat_sum13_ge20']['median'])} and {pps(sc24['IND']['fat_sum13_ge20']['median'])} points)" in T, "3.4 B1 20 pairs")

pl = S2R["diff_fat_minus_ge4"]["pooled"]
ck(f"The pooled full valid sample of 298 pairs gave {pps(pl['PUB']['median'])} (CI {rng(pl['PUB']['ci95'][0], pl['PUB']['ci95'][1])}; "
   f"q = {pl['PUB']['q_wilcoxon_bh']:.4f}), {pps(pl['CON']['median'])} (CI {rng(pl['CON']['ci95'][0], pl['CON']['ci95'][1])}; "
   f"q = {pl['CON']['q_wilcoxon_bh']:.4f}) and {pps(pl['IND']['median'])} (CI {rng(pl['IND']['ci95'][0], pl['IND']['ci95'][1])}; "
   f"q < 0.0001) points for public areas, construction sites and industrial premises" in T, "3.4 pooled 298 first triple")
ck(f"and {pps(pl['AGR']['median'])}, {pps(pl['SERV']['median'])} and {pps(pl['HLTH']['median'])} points (all q < 0.0001) "
   f"for agricultural areas, commercial services and office areas and health and medical facilities" in T, "3.4 pooled 298 second triple")
ck(pl["IND"]["q_wilcoxon_bh"] < 0.0001 and pl["AGR"]["q_wilcoxon_bh"] < 0.0001 and pl["SERV"]["q_wilcoxon_bh"] < 0.0001 and pl["HLTH"]["q_wilcoxon_bh"] < 0.0001, "pooled q<0.0001 set")

g24 = G["paired_contrast"]["2024"]["main"]
for cat, nm in [("PUB", "public areas"), ("CON", "construction sites"), ("IND", "industrial premises")]:
    o = g24[cat]["dl_log_or"]
    ck(f"{o['ci_low']:.2f} to {o['ci_high']:.2f}" in T and f"I² {o['I2']:.1f}%" in T, f"3.4 RE OR {cat} CI/I2")
ck(f"OR {g24['PUB']['dl_log_or']['or']:.2f} (95% CI {g24['PUB']['dl_log_or']['ci_low']:.2f} to {g24['PUB']['dl_log_or']['ci_high']:.2f}; "
   f"I² {g24['PUB']['dl_log_or']['I2']:.1f}%), {g24['CON']['dl_log_or']['or']:.2f} ({g24['CON']['dl_log_or']['ci_low']:.2f} to "
   f"{g24['CON']['dl_log_or']['ci_high']:.2f}; I² {g24['CON']['dl_log_or']['I2']:.1f}%) and {g24['IND']['dl_log_or']['or']:.2f} "
   f"({g24['IND']['dl_log_or']['ci_low']:.2f} to {g24['IND']['dl_log_or']['ci_high']:.2f}; I² {g24['IND']['dl_log_or']['I2']:.1f}%) "
   f"for the same three categories (Supplementary Table S15)" in T, "3.4 RE OR sentence")

# Table 3 Panel A
t3 = T[T.index("### Table 3."):T.index("### Table 4.")]
ta = t3.split("**Panel B.")[0]
rows3 = [l for l in ta.split("\n") if l.startswith("| ") and not l.startswith("|---")][1:]
ck(len(rows3) == 13, f"Table 3A rows 13 (got {len(rows3)})")
order3 = ["PUB", "CON", "IND", "AGR", "SERV", "HLTH", "HOM_IN", "SPRT", "WTR", "AIR", "UNDGRD", "HPR", "OTH"]


def parse_num(s):
    return float(s.replace("−", "-").replace("+", ""))


for row, cat in zip(rows3, order3):
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    ck(len(cells) == 8, f"Table 3A cells {cat} {len(cells)}")
    ck(cells[0].split()[0] == cat, f"Table 3A order {cells[0]}")
    for yr, cell, pcell, permcell in (("2024", cells[1], cells[2], cells[3]), ("2014", cells[4], cells[5], cells[6])):
        x = R["main_paired"][yr]["by_category"][cat]
        m = re.match(r"([+−-]?[\d.]+) \(([−-]?[\d.]+)–([−-]?[\d.]+)\), (\d+)/(\d+), ([−-]?[\d.]+)(?:–| to )([−-]?[\d.]+)", cell)
        ck(m is not None, f"Table 3A parse {cat} {yr}: {cell}")
        if m:
            got = [parse_num(m.group(i)) for i in (1, 2, 3)] + [int(m.group(4)), int(m.group(5))] + [parse_num(m.group(6)), parse_num(m.group(7))]
            exp = [round(x["median"] * 100, 2), round(x["q1"] * 100, 2), round(x["q3"] * 100, 2), x["n_pos"], x["n_neg"],
                   round(x["ci95"][0] * 100, 2), round(x["ci95"][1] * 100, 2)]
            ck(all(abs(a - b) < 0.011 for a, b in zip(got, exp)), f"Table 3A value {cat} {yr}: {got} vs {exp}")
        pm = re.match(r"(<0\.0001|[\d.]+) \((<0\.0001|[\d.]+)\)", pcell)
        ck(pm is not None, f"Table 3A p parse {cat} {yr}: {pcell}")
        if pm:
            for got, key in ((pm.group(1), "wilcoxon_p"), (pm.group(2), "bh_q")):
                exp = x[key]
                ok = (abs(float(got) - exp) < 1e-4) if got != "<0.0001" else exp < 0.0001
                ck(ok, f"Table 3A p {cat} {yr} {key}: {got} vs {exp}")
        exp_perm = P["by_year"][yr]["by_category"][cat]["p_signflip_exact"]
        ck(abs(float(permcell) - exp_perm) < 1e-4, f"Table 3A perm {cat} {yr}: {permcell} vs {exp_perm}")
    poolcell = cells[7]
    mp = re.match(r"([+−-]?[\d.]+) \(([−-]?[\d.]+)(?:–| to )([−-]?[\d.]+)\), ([−-]?[\d.]+)(?:–| to )([−-]?[\d.]+)", poolcell)
    ck(mp is not None, f"Table 3A pooled parse {cat}: {poolcell}")
    if mp:
        gp = [parse_num(mp.group(i)) for i in range(1, 6)]
        xp = pl[cat]
        ep = [round(xp["median"] * 100, 2), round(xp["q1"] * 100, 2), round(xp["q3"] * 100, 2),
              round(xp["ci95"][0] * 100, 2), round(xp["ci95"][1] * 100, 2)]
        ck(all(abs(a - b) < 0.011 for a, b in zip(gp, ep)), f"Table 3A pooled value {cat}: {gp} vs {ep}")

# Table 3 Panel B
tb = t3.split("**Panel B.")[1]


def cellstr(x):
    return f"{pps(x['median'])} ({rng(x['ci95'][0], x['ci95'][1])})"


for yr, rrow, arow, brow in (("2024", R["main_paired"]["2024"]["by_category"], d24full, sc24),
                              ("2014", R["main_paired"]["2014"]["by_category"], d14full, sc14)):
    for cat in ("PUB", "CON", "IND"):
        ck(cellstr(rrow[cat]) in tb, f"Table 3B main {yr} {cat}: {cellstr(rrow[cat])}")
        ck(cellstr(arow[cat]) in tb, f"Table 3B A {yr} {cat}: {cellstr(arow[cat])}")
        ck(cellstr(brow[cat]["fat_sum13_ge20"]) in tb, f"Table 3B B1 {yr} {cat}: {cellstr(brow[cat]['fat_sum13_ge20'])}")
for s in [f"{pp(d14full['PUB']['median'])}% ..."]:
    pass
ck("32,768" in t3 and "131,072" in t3, "Table 3 note permutation counts")
ck("20 pairs" in t3 and "15 pairs in 2024, 17 pairs in 2014" in t3, "Table 3 note pairs")

# =====================================================================
# 8. 第 3.5 节与 Table 4
# =====================================================================
crd = CR["restricted_panel"]["D_GE4"]["categories"]
crf = CR["restricted_panel"]["FAT"]["categories"]
s2v = crd["IND"]
ck(f"was {pps(s2v['median'])} percentage points (Q1 {pp(s2v['q1'])}; Q3 {pp(s2v['q3'])}; bootstrap 95% CI "
   f"{rng(s2v['ci95'][0], s2v['ci95'][1])}), with {s2v['n_up']} countries increasing and {s2v['n_down']} decreasing "
   f"(Wilcoxon p = {s2v['wilcoxon']['p_two_sided']:.4f}, BH q = {s2v['q_wilcoxon_bh']:.4f})" in T, "3.5 S2 sentence")
ck(f"the change in the industrial premises share, was {pps(s2v['median'])} percentage points" in T, "3.5 S2 clause")
h = crd["HLTH"]
ck(f"The largest positive D_GE4 changes were {pps(h['median'])} points for health and medical facilities ({h['n_up']} countries "
   f"increasing; p = {h['wilcoxon']['p_two_sided']:.4f}, q = {h['q_wilcoxon_bh']:.4f})" in T, "3.5 HLTH change sentence")
ck(f"{pps(crd['SERV']['median'])} for commercial services and office areas and {pps(crd['HOM_IN']['median'])} for residential areas "
   f"(p = {crd['HOM_IN']['wilcoxon']['p_two_sided']:.4f}, q = {crd['HOM_IN']['q_wilcoxon_bh']:.4f})" in T, "3.5 SERV/HOM_IN changes")
s3v = crf["CON"]
ck(f"the change in the construction site share, was {pps(s3v['median'])} points (Q1 {pp(s3v['q1'])}; Q3 {pp(s3v['q3'])}; "
   f"CI {rng(s3v['ci95'][0], s3v['ci95'][1])}), with {s3v['n_up']} countries increasing and {s3v['n_down']} decreasing "
   f"(Wilcoxon p = {s3v['wilcoxon']['p_two_sided']:.4f}, BH q = {s3v['q_wilcoxon_bh']:.4f})" in T, "3.5 S3 sentence")
ck(f"public areas changed by {pps(crf['PUB']['median'])} points and industrial premises by {pps(crf['IND']['median'])} points" in T, "3.5 FAT PUB/IND changes")
dmed = [v["median"] for v in crd.values()]
fmed = [v["median"] for v in crf.values()]
ck(f"the median change ranged from {pp(min(dmed))} to {pps(max(dmed))} percentage points for D_GE4 and from {pp(min(fmed))} to "
   f"{pps(max(fmed))} points for FAT" in T, "3.5 median change ranges")
ck(f"the largest changes for D_GE4 health and medical facilities ({pps(h['median'])}; CI {h['ci95'][0]*100:.2f} to {h['ci95'][1]*100:.2f}) and "
   f"FAT agricultural areas ({pps(crf['AGR']['median'])}; CI {crf['AGR']['ci95'][0]*100:.2f} to {crf['AGR']['ci95'][1]*100:.2f})" in T, "3.5 largest changes CI")

m2 = CR["mdc_restricted"]["S2"]
m3 = CR["mdc_restricted"]["S3"]
ck(f"the minimum detectable change at 80% power (two-sided α = 0.05, Wilcoxon signed-rank test) was {m2['mdc_wilcoxon_80_pp']:.2f} "
   f"percentage points for S2 (n = {m2['n']}) and {m3['mdc_wilcoxon_80_pp']:.2f} points for S3 (n = {m3['n']}), rising to "
   f"{m2['mdc_wilcoxon_80_bonf_pp']:.2f} and {m3['mdc_wilcoxon_80_bonf_pp']:.2f} points under the Bonferroni correction across the 13 categories" in T,
   "3.5 MDC sentence")
ck(f"the paired t formula gave {m2['mdc_t_80_pp']:.2f} and {m3['mdc_t_80_pp']:.2f} points and the exact sign test "
   f"{m2['mdc_sign_80_pp']:.2f} and {m3['mdc_sign_80_pp']:.2f} points (Supplementary Table S18)" in T, "3.5 t/sign MDC")
ck(f"The 90% bootstrap intervals of the paired median changes were {rng(m2['ci90_pp'][0]/100, m2['ci90_pp'][1]/100)} points for S2 "
   f"and {rng(m3['ci90_pp'][0]/100, m3['ci90_pp'][1]/100)} points for S3; for S3 the 90% and 95% bootstrap percentile endpoints coincided." in T, "3.5 90% bootstrap intervals")
ck(f"The observed median changes ({pps(s2v['median'])} and {pps(s3v['median'])} points) therefore indicate that no change was detected" in T,
   "3.5 observed median changes sentence")
m_fix = MDC["change_2014_2024"]
fixd = m_fix["D_GE4"]["IND"]
fixf = m_fix["FAT"]["CON"]
ck(f"In the 25-country fixed panel, the corresponding sensitivity estimates were {pps(fixd['observed_median_pp']/100)} points for S2 "
   f"(minimum detectable change {fixd['mdc_wilcoxon_80_pp']:.2f} points) and {pps(fixf['observed_median_pp']/100)} points for S3 "
   f"({fixf['mdc_wilcoxon_80_pp']:.2f} points)." in T, "3.5 fixed25 sensitivity sentence")

# Table 4 rows
t4 = T[T.index("### Table 4."):T.index("### Table 5.")]
rows4 = dict()
for l in t4.split("\n"):
    if l.startswith("| ") and not l.startswith("|---"):
        parts = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(parts) == 6 and parts[0] not in ("Analysis",):
            rows4[parts[0]] = parts


def expect_row(label, n, a, b, c, p):
    ck(label in rows4, f"Table 4 row missing: {label[:50]}")
    if label in rows4:
        got = rows4[label]
        ck(got[1] == str(n) and got[2] == a and got[3] == b and got[4] == c and got[5] == p,
           f"Table 4 row {label[:40]}: {got[1:]} vs {[str(n), a, b, c, p]}")


expect_row("2024 full valid sample (A), 13-category denominator", 28, pps(d24full["PUB"]["median"]), pps(d24full["CON"]["median"]), pps(d24full["IND"]["median"]),
           f"{d24full['PUB']['wilcoxon']['p_two_sided']:.4f} / {d24full['CON']['wilcoxon']['p_two_sided']:.4f} / {d24full['IND']['wilcoxon']['p_two_sided']:.4f}")
td24 = S2R["sensitivity"]["total_diff_2024"]
expect_row("2024 reported-total denominator", 28, pps(td24["PUB"]["median"]), pps(td24["CON"]["median"]), pps(td24["IND"]["median"]),
           f"{td24['PUB']['wilcoxon']['p_two_sided']:.4f} / {td24['CON']['wilcoxon']['p_two_sided']:.4f} / "
           f"{'<0.0001' if td24['IND']['wilcoxon']['p_two_sided'] < 0.0001 else format(td24['IND']['wilcoxon']['p_two_sided'], '.4f')}")
expect_row("2024 complete pairs (primary)", 15, pps(p24["PUB"]["median"]), pps(p24["CON"]["median"]), pps(p24["IND"]["median"]),
           f"{p24['PUB']['wilcoxon_p']:.4f} / {p24['CON']['wilcoxon_p']:.4f} / {p24['IND']['wilcoxon_p']:.4f}")
ft24 = {c: sc24[c]["fat_total_ge20"] for c in ("PUB", "CON", "IND")}
expect_row("2024 reported fatal total ≥ 20 (Table 3 B1 uses the 13-category fatal sum ≥ 20)", 22,
           pps(ft24["PUB"]["median"]), pps(ft24["CON"]["median"]), pps(ft24["IND"]["median"]),
           f"{ft24['PUB']['wilcoxon_p']:.4f} / {ft24['CON']['wilcoxon_p']:.4f} / {ft24['IND']['wilcoxon_p']:.4f}")
wp24 = W["weighted_paired_diff"]["2024"]
expect_row("2024 count-weighted mean", 28, pps(wp24["PUB"]["weighted_mean_diff"]), pps(wp24["CON"]["weighted_mean_diff"]), pps(wp24["IND"]["weighted_mean_diff"]), "—")
wp14 = W["weighted_paired_diff"]["2014"]
expect_row("2014 count-weighted mean", 26, pps(wp14["PUB"]["weighted_mean_diff"]), pps(wp14["CON"]["weighted_mean_diff"]), pps(wp14["IND"]["weighted_mean_diff"]), "—")
expect_row("2014 full valid sample (A), 13-category denominator", 26, pps(d14full["PUB"]["median"]), pps(d14full["CON"]["median"]), pps(d14full["IND"]["median"]),
           f"{d14full['PUB']['wilcoxon']['p_two_sided']:.4f} / {d14full['CON']['wilcoxon']['p_two_sided']:.4f} / {d14full['IND']['wilcoxon']['p_two_sided']:.4f}")
td14 = S2R["sensitivity"]["total_diff_2014"]
expect_row("2014 reported-total denominator", 26, pps(td14["PUB"]["median"]), pps(td14["CON"]["median"]), pps(td14["IND"]["median"]),
           f"{'<0.0001' if td14['PUB']['wilcoxon']['p_two_sided'] < 0.0001 else format(td14['PUB']['wilcoxon']['p_two_sided'], '.4f')} / "
           f"{td14['CON']['wilcoxon']['p_two_sided']:.4f} / {'<0.0001' if td14['IND']['wilcoxon']['p_two_sided'] < 0.00005 else format(td14['IND']['wilcoxon']['p_two_sided'], '.4f')}")
expect_row("2014 complete pairs (primary)", 17, pps(p14["PUB"]["median"]), pps(p14["CON"]["median"]), pps(p14["IND"]["median"]),
           f"{p14['PUB']['wilcoxon_p']:.4f} / {p14['CON']['wilcoxon_p']:.4f} / {p14['IND']['wilcoxon_p']:.4f}")
ft14 = {c: sc14[c]["fat_total_ge20"] for c in ("PUB", "CON", "IND")}
expect_row("2014 reported fatal total ≥ 20 (Table 3 B1 uses the 13-category fatal sum ≥ 20)", 22,
           pps(ft14["PUB"]["median"]), pps(ft14["CON"]["median"]), pps(ft14["IND"]["median"]),
           f"{ft14['PUB']['wilcoxon_p']:.4f} / {ft14['CON']['wilcoxon_p']:.4f} / {ft14['IND']['wilcoxon_p']:.4f}")
eb = U3["B_flags"]["pooled_2014_2024"]["exclude_b_flagged_264"]
expect_row("Pooled full valid sample, break flags excluded", 264, f"{eb['median_diff_pp']['PUB']:+.2f}", f"{eb['median_diff_pp']['CON']:+.2f}",
           f"{eb['median_diff_pp']['IND']:+.2f}", "—")
y20 = S2R["sensitivity"]["year_2020"]
expect_row("2020 only (27 of 28 pairs break-flagged)", 28, pps(y20["PUB"]["median"]), pps(y20["CON"]["median"]), pps(y20["IND"]["median"]), "—")
expect_row("2014→2024 D_GE4 IND change", 22, "—", "—", pps(s2v["median"]), f"{s2v['wilcoxon']['p_two_sided']:.4f} (Wilcoxon)")
expect_row("2014→2024 FAT CON change", 13, "—", pps(s3v["median"]), "—", f"{s3v['wilcoxon']['p_two_sided']:.4f} (Wilcoxon)")
sa24 = SA["paired_diff"]["2024"]["adjusted"]
sa14 = SA["paired_diff"]["2014"]["adjusted"]
expect_row("2024 sector-composition adjusted", 28, pps(sa24["PUB"]["median"]), pps(sa24["CON"]["median"]), pps(sa24["IND"]["median"]), "—")
expect_row("2014 sector-composition adjusted", 26, pps(sa14["PUB"]["median"]), pps(sa14["CON"]["median"]), pps(sa14["IND"]["median"]), "—")

# =====================================================================
# 9. 第 3.6 节
# =====================================================================
ck(f"Relative to the primary estimates, the reported-total denominator gave {pps(td24['PUB']['median'])}, {pps(td24['CON']['median'])} "
   f"and {pps(td24['IND']['median'])} points" in T, "3.6 denominator values")
ck(f"the subset with a reported fatal total of at least 20 (22 pairs) {pps(ft24['PUB']['median'])}, {pps(ft24['CON']['median'])} and "
   f"{pps(ft24['IND']['median'])} points" in T, "3.6 reported fatal total >=20 values")
ebm = eb["median_diff_pp"]
ck(f"excluding all break-flagged country-years (264 pooled pairs) {ebm['PUB']:+.2f}, {ebm['CON']:+.2f} and {ebm['IND']:+.2f} points" in T, "3.6 break-flag exclusion values")
ck(f"In 2020 (28 pairs, 27 break-flagged) the differences were {pps(y20['PUB']['median'])}, {pps(y20['CON']['median'])} and "
   f"{pps(y20['IND']['median'])} points" in T, "3.6 2020 values")
ck(f"the 2024 differences remained in the same direction with intervals excluding zero: {pps(sa24['PUB']['median'])} points for "
   f"public areas (95% CI {rng(sa24['PUB']['ci95'][0], sa24['PUB']['ci95'][1])}; {sa24['PUB']['n_pos']} of 28 countries in the same direction), "
   f"{pps(sa24['CON']['median'])} for construction sites ({rng(sa24['CON']['ci95'][0], sa24['CON']['ci95'][1])}; {sa24['CON']['n_pos']} of 28) "
   f"and {pps(sa24['IND']['median'])} for industrial premises ({rng(sa24['IND']['ci95'][0], sa24['IND']['ci95'][1])}; {sa24['IND']['n_same_sign_as_unadj']} of 28)" in T,
   "3.6 sector adjusted sentence")
ck(f"the 2014 adjusted differences were {pps(sa14['PUB']['median'])}, {pps(sa14['CON']['median'])} and {pps(sa14['IND']['median'])} points" in T,
   "3.6 sector adjusted 2014")
w24d = W["by_year"]["2024"]["D_GE4"]["weighted_sum13_denominator"]
w24f = W["by_year"]["2024"]["FAT"]["weighted_sum13_denominator"]
ck(f"The count-weighted aggregate of the full valid sample for 2024 gave D_GE4 shares of {pp(w24d['IND'])}% for industrial premises, "
   f"{pp(w24d['SERV'])}% for commercial services and office areas, {pp(w24d['PUB'])}% for public areas and {pp(w24d['CON'])}% for "
   f"construction sites, against country medians of {pp(fv24d['IND']['median'])}%, {pp(fv24d['SERV']['median'])}%, "
   f"{pp(fv24d['PUB']['median'])}% and {pp(fv24d['CON']['median'])}%; for fatal accidents the count-weighted shares were "
   f"{pp(w24f['PUB'])}% for public areas, {pp(w24f['IND'])}% for industrial premises and {pp(w24f['CON'])}% for construction sites, "
   f"against medians of {pp(fv24f['PUB']['median'])}%, {pp(fv24f['IND']['median'])}% and {pp(fv24f['CON']['median'])}% (Table 5; Figure 5)." in T,
   "3.6 count-weighted sentence")
ck(f"The count-weighted paired differences in 2024 were {pps(wp24['PUB']['weighted_mean_diff'])}, {pps(wp24['CON']['weighted_mean_diff'])} "
   f"and {pps(wp24['IND']['weighted_mean_diff'])} points." in T, "3.6 count-weighted paired differences")
ck("In the 2024 full valid FAT sample of 28 countries, 8 had a 13-category sum below 20 (CY, DK, EE, IE, IS, LU, MT, SI) and 5 had a "
   "no-information share above 20% (DK, FI, HR, IE, IT), leaving 17 countries in the restricted main FAT sample" in T, "3.6 small-count sentence")
gl = G["re_logit_share"]["2024"]["FAT"]["main"]
ck(f"pooled random-effects logit shares of the 2024 fatal composition in the 17-country main sample were {gl['PUB']['dl']['pooled_share']*100:.2f}% "
   f"for public areas, {gl['CON']['dl']['pooled_share']*100:.2f}% for construction sites and {gl['IND']['dl']['pooled_share']*100:.2f}% "
   f"for industrial premises (Supplementary Table S15)" in T, "3.6 RE logit share triple")

# =====================================================================
# 10. 第 3.7 节（U2）
# =====================================================================
w = U2["country_level_wilson_summary"]
d24r = w["2024"]["D_GE4"]["restricted_main"]
d24f = w["2024"]["FAT"]["restricted_main"]
ck("Country-level Wilson intervals differed markedly between the two severity categories (Supplementary Table S21, 1,404 rows)." in T, "3.7 Wilson intro + 1404 rows")
ck(len(S21) == 1404, f"S21 rows 1404 (got {len(S21)})")
_d24min = min(v["median_width_pp"] for v in d24r["focus"].values())
_d24max = max(v["median_width_pp"] for v in d24r["focus"].values())
ck(f"the median width across countries for the six leading categories ranged from {_d24min:.2f} "
   f"to {_d24max:.2f} percentage points for D_GE4" in T, "3.7 D_GE4 width range")
ck("AGR 0.57, HLTH 0.77, CON 0.98, PUB 1.00, SERV 1.31, IND 1.66" ==
   f"AGR {d24r['focus']['AGR']['median_width_pp']:.2f}, HLTH {d24r['focus']['HLTH']['median_width_pp']:.2f}, "
   f"CON {d24r['focus']['CON']['median_width_pp']:.2f}, PUB {d24r['focus']['PUB']['median_width_pp']:.2f}, "
   f"SERV {d24r['focus']['SERV']['median_width_pp']:.2f}, IND {d24r['focus']['IND']['median_width_pp']:.2f}" and
   "AGR 0.57, HLTH 0.77, CON 0.98, PUB 1.00, SERV 1.31, IND 1.66" in T, "3.7 D_GE4 focus widths")
ck(f"for FAT it ranged from {min(v['median_width_pp'] for v in d24f['focus'].values()):.2f} to {max(v['median_width_pp'] for v in d24f['focus'].values()):.2f} points" in T, "3.7 FAT width range")
ck(f"HLTH {d24f['focus']['HLTH']['median_width_pp']:.2f}, SERV {d24f['focus']['SERV']['median_width_pp']:.2f}, AGR {d24f['focus']['AGR']['median_width_pp']:.2f}, "
   f"CON {d24f['focus']['CON']['median_width_pp']:.2f}, IND {d24f['focus']['IND']['median_width_pp']:.2f}, PUB {d24f['focus']['PUB']['median_width_pp']:.2f}" in T, "3.7 FAT focus widths")
ck(f"Of {d24f['n_cells']} FAT country-category cells in the 2024 restricted main sample, {d24f['n_sparse_lt5_cells']} "
   f"({d24f['n_sparse_lt5_cells']/d24f['n_cells']*100:.1f}%) had a count below 5, compared with {d24r['n_sparse_lt5_cells']} of "
   f"{d24r['n_cells']} ({d24r['n_sparse_lt5_cells']/d24r['n_cells']*100:.1f}%) for D_GE4" in T, "3.7 small-count cells sentence")
w14f = w["2014"]["FAT"]["restricted_main"]
ck(f"in the 2014 main FAT sample the median widths were {min(v['median_width_pp'] for v in w14f['focus'].values()):.2f} to "
   f"{max(v['median_width_pp'] for v in w14f['focus'].values()):.2f} points" in T, "3.7 2014 FAT widths")
w24fullf = w["2024"]["FAT"]["full_valid"]
ck(f"In the full valid sample of 28 countries in 2024, median FAT widths were {min(v['median_width_pp'] for v in w24fullf['focus'].values()):.2f} "
   f"to {max(v['median_width_pp'] for v in w24fullf['focus'].values()):.2f} points and {w24fullf['n_sparse_lt5_cells']} of "
   f"{w24fullf['n_cells']} FAT cells ({w24fullf['n_sparse_lt5_cells']/w24fullf['n_cells']*100:.1f}%) were below 5" in T, "3.7 full valid FAT widths")
band = U2["small_count"]["wilson_width_by_count_band"]
bands = ["0-4", "5-9", "10-19", "20-49", "50-99", "100-499", "500+"]
ck("median widths were 11.03, 4.27, 5.18, 1.38, 1.19, 0.95 and 0.42 points for counts of 0 to 4, 5 to 9, 10 to 19, 20 to 49, 50 to 99, 100 to 499 and 500 or more" in T,
   "3.7 Wilson width by count band")
ck([round(band[b]["median_width_pp"], 2) for b in bands] == [11.03, 4.27, 5.18, 1.38, 1.19, 0.95, 0.42], "band medians from JSON")

nc = U2["paired_diff_newcombe_summary"]
ck("Newcombe intervals for the within-country-year differences (Supplementary Table S22, 1,118 rows) were consistent with the primary paired estimates." in T, "3.7 Newcombe intro + 1118 rows")
ck(len(S22) == 1118, f"S22 rows 1118 (got {len(S22)})")
nf24 = nc["2024"]["complete_pair"]
ck(f"the single-country interval excluded zero in the direction of the median difference in {nf24['PUB']['n_ci_excl0_pos']} of 15 countries for public areas, "
   f"{nf24['IND']['n_ci_excl0_neg']} of 15 for industrial premises, {nf24['CON']['n_ci_excl0_pos']} of 15 for construction sites, "
   f"{nf24['AGR']['n_ci_excl0_pos']} of 15 for agricultural areas, {nf24['SERV']['n_ci_excl0_neg']} of 15 for commercial services and office areas "
   f"and {nf24['HLTH']['n_ci_excl0_neg']} of 15 for health and medical facilities" in T, "3.7 2024 Newcombe counts")
ck(f"median widths were {nf24['PUB']['median_ci_width_pp']:.2f}, {nf24['IND']['median_ci_width_pp']:.2f} and {nf24['CON']['median_ci_width_pp']:.2f} "
   f"points for public areas, industrial premises and construction sites" in T, "3.7 2024 Newcombe widths")
nf14 = nc["2014"]["complete_pair"]
ck(f"In 2014 (17 pairs), the corresponding counts were {nf14['PUB']['n_ci_excl0_pos']}, {nf14['IND']['n_ci_excl0_neg']}, {nf14['CON']['n_ci_excl0_pos']}, "
   f"{nf14['AGR']['n_ci_excl0_pos']}, {nf14['SERV']['n_ci_excl0_neg']} and {nf14['HLTH']['n_ci_excl0_neg']} of 17" in T, "3.7 2014 Newcombe counts")
bv = U2["bootstrap_verification"]
# 从 JSON 中读取备用种子位移（结构字段）
alt = None
for k in bv:
    if "seed" in k.lower() or "alt" in k.lower():
        alt = bv[k]
ck(alt is not None, "bootstrap alt-seed block exists")
ck("Repeating the bootstrap with five alternative seeds (20261230 to 20261234) shifted composition endpoint estimates by at most 0.60 points "
   "and paired median endpoints by at most 3.07 points (CON 3.07, PUB 2.30, AGR 1.46)" in T, "3.7 alt seed sentence")

# =====================================================================
# 11. 第 3.8 节（U3 + U1）
# =====================================================================
A3 = U3["A_threshold_grid"]["summary"]
ck(f"Wilcoxon p < 0.05 in 30 of 30 settings in both years" in T, "3.8 30/30 wording")
ck(f"in 2024 the median P1 ranged from {A3['2024']['pair_median_pp_range']['PUB'][0]:+.2f} to {A3['2024']['pair_median_pp_range']['PUB'][1]:+.2f} points, "
   f"P2 from {A3['2024']['pair_median_pp_range']['CON'][0]:+.2f} to {A3['2024']['pair_median_pp_range']['CON'][1]:+.2f} and "
   f"P3 from {A3['2024']['pair_median_pp_range']['IND'][0]:+.2f} to {A3['2024']['pair_median_pp_range']['IND'][1]:+.2f}" in T, "3.8 threshold ranges 2024")
ck(f"in 2014 the corresponding ranges were {A3['2014']['pair_median_pp_range']['PUB'][0]:+.2f} to {A3['2014']['pair_median_pp_range']['PUB'][1]:+.2f}, "
   f"{A3['2014']['pair_median_pp_range']['CON'][0]:+.2f} to {A3['2014']['pair_median_pp_range']['CON'][1]:+.2f} and "
   f"{A3['2014']['pair_median_pp_range']['IND'][0]:+.2f} to {A3['2014']['pair_median_pp_range']['IND'][1]:+.2f} (Supplementary Table S23)" in T, "3.8 threshold ranges 2014")
ck(len(S23) == 60, f"S23 rows 60 (got {len(S23)})")
for yr in ("2024", "2014"):
    for cat, lo, hi in [("PUB", None, None)]:
        pass
rk = U3["A_threshold_grid"]["summary"]
ck("Spearman ρ 1.000 for D_GE4 and 0.978 to 1.000 for FAT in 2024; 0.984 to 1.000 and 0.926 to 1.000 in 2014" in T, "3.8 rank stability across grid")

# B flags
b_main = U3["B_flags"]["main_years"]
ck("The 2014 and 2024 main years carried no break-in-series flag, so flag exclusion was a no-operation check for those years" in T, "3.8 no flag main years")
ck("in the pooled 2014–2024 sample the six focus differences changed by at most 0.35 points when flagged country-years, 2020 or both were excluded, with all signs unchanged (Table 4)" in T, "3.8 pooled flag exclusion sentence")

# leave-one-out (S24)
comp24_max = max(float(r["max_abs_shift_pp"]) for r in S24 if r["block"] in ("composition_D_GE4", "composition_FAT") and r["year_or_period"] == "2024")
comp14_max = max(float(r["max_abs_shift_pp"]) for r in S24 if r["block"] in ("composition_D_GE4", "composition_FAT") and r["year_or_period"] == "2014")
pair24 = [r for r in S24 if r["block"] == "paired_FAT_minus_GE4" and r["year_or_period"] == "2024"]
pair14 = [r for r in S24 if r["block"] == "paired_FAT_minus_GE4" and r["year_or_period"] == "2014"]
pair24_max = max(float(r["max_abs_shift_pp"]) for r in pair24)
pair14_max = max(float(r["max_abs_shift_pp"]) for r in pair14)
pair24_p13 = max(float(r["max_abs_shift_pp"]) for r in pair24 if r["category"] in ("PUB", "CON", "IND"))
pair14_p13 = max(float(r["max_abs_shift_pp"]) for r in pair14 if r["category"] in ("PUB", "CON", "IND"))
ck(abs(comp24_max - 0.69) < 0.005 and abs(comp14_max - 1.43) < 0.005, "S24 composition maxima 0.69/1.43")
ck(abs(pair24_max - 1.20) < 0.005 and abs(pair14_max - 1.11) < 0.005, "S24 paired maxima all-13 1.20/1.11")
ck(abs(pair24_p13 - 0.81) < 0.005 and abs(pair14_p13 - 1.11) < 0.005, "S24 P1-P3 paired maxima 0.81/1.11")
ck(len(S24) == 104, f"S24 rows 104 (got {len(S24)})")
# 第 135 行口径：必须写明 0.81 与 1.11 是 P1 至 P3 口径（或给出 1.20）
s135 = [l for l in T.splitlines() if "Leave-one-country-out produced maximum shifts" in l]
ck(len(s135) == 1, "line 135 LOO sentence unique")
if s135:
    line = s135[0]
    ck("0.69 points (2024) and 1.43 points (2014) in composition medians" in line, "LOO composition maxima clause")
    ck("0.81 and 1.11 points in the P1 to P3 paired differences" in line or "1.20" in line, "LOO paired maxima P1-P3 caliber")
ck("while the non-detected changes S2 and S3 crossed zero after excluding single countries (S2 -0.53 to +0.02; S3 -0.54 to +0.85)" in T, "LOO S2/S3 range")

# low-count exclusion / denominator / BH
lc = U3["summary"]["loo_focus_2024"] if "loo_focus_2024" in U3["summary"] else None
ck("Excluding the countries flagged as low-count for FAT reduced the D_GE4 sample from 25 to 18 countries in 2024 and from 23 to 19 in 2014" in T, "3.8 low-count sample reduction")
lcf = U3["B_flags"]["low_count_flag_D_GE4"]
ck(lcf["2024"]["n_ge4_after"] == 18 and lcf["2014"]["n_ge4_after"] == 19, "low-count n after 18/19")
ck(abs(lcf["2024"]["max_abs_shift_pp"] - 2.35) < 0.005 and abs(lcf["2024"]["shift_pp_focus"]["CON"] + 2.05) < 0.005 and abs(lcf["2024"]["shift_pp_focus"]["IND"] - 1.33) < 0.005, "low-count shift values from JSON")
ck("shifted medians by up to 2.35 points (2024 CON -2.05, IND +1.33); the top three remained IND, SERV and PUB" in T, "3.8 low-count shifts")
D3 = U3["D_denominator"]
rc = S2R["rank_consistency"]
ck(abs(rc["2024_D_GE4"]["spearman"] - 1.0) < 5e-4 and abs(rc["2024_FAT"]["spearman"] - 0.987842) < 5e-4
   and abs(rc["2014_D_GE4"]["spearman"] - 0.994505) < 5e-4 and abs(rc["2014_FAT"]["spearman"] - 1.0) < 5e-4,
   "stage2 rank_consistency four spearman values")
ck("Under the reported-total denominator the 13-category rank correlation with the main-denominator order (Spearman ρ) was 1.000 (D_GE4) and 0.988 (FAT) in 2024, and 0.995 (D_GE4) and 1.000 (FAT) in 2014, and the P1 to P3 signs were unchanged" in T,
   "3.8 denominator rank correlation four values")
ck("the P1 to P3 signs were unchanged; in the 15 complete pairs the maximum difference between denominators was 1.10 points (2024 CON 10.40 vs 9.30), and for the full valid sample of 28 pairs the reported-total estimate was +9.02 (Table 4)" in T, "3.8 denominator max diff 1.10")
ck(abs(U3["D_denominator"]["2024"]["paired_diff_total_vs_sum13_pp"]["CON"]["sum13_pp"] - 10.40) < 1e-9
   and abs(U3["D_denominator"]["2024"]["paired_diff_total_vs_sum13_pp"]["CON"]["total_pp"] - 9.30) < 1e-9
   and abs(U3["D_denominator"]["2024"]["paired_diff_total_vs_sum13_pp"]["CON"]["delta_pp"] + 1.10) < 1e-9, "D3 2024 CON 10.40 vs 9.30 delta -1.10")
E3 = U3["E_multiple_testing"]["families"]
ck("Benjamini–Hochberg correction retained all nine originally significant 2024 paired categories and eight of ten in 2014 (AIR and WTR were dropped); "
   "with Holm and Bonferroni correction, six categories remained in 2024 and seven in 2014, with P1 to P3 significant under all four procedures "
   "(Supplementary Table S25)" in T, "3.8 BH/Holm/Bonferroni sentence")
ck(E3["paired_2024"]["sig_counts"]["raw"] == 9 and E3["paired_2024"]["sig_counts"]["bh"] == 9 and E3["paired_2024"]["sig_counts"]["holm"] == 6 and E3["paired_2024"]["sig_counts"]["bonferroni"] == 6, "E paired_2024 counts")
ck(E3["paired_2014"]["sig_counts"]["raw"] == 10 and E3["paired_2014"]["sig_counts"]["bh"] == 8 and E3["paired_2014"]["sig_counts"]["holm"] == 7 and E3["paired_2014"]["sig_counts"]["bonferroni"] == 7, "E paired_2014 counts")
ck(len(S25) == 52, f"S25 rows 52 (got {len(S25)})")
ck("No change category was significant after correction in either change family (D_GE4 changes: 3 raw, 0 after correction; FAT changes: 0 raw)" in T, "3.8 change family correction sentence")

# external validation U1
u1 = U1["summary"]
ck(f"the maximum difference among seven non-fatal percentages was {u1['overall_dge4_max_abs_diff_pp']:.3f} points (mean {u1['overall_dge4_mad_pp']:.3f}) "
   f"and among four fatal percentages {u1['overall_fat_max_abs_diff_pp']:.3f} points (mean {u1['overall_fat_mad_pp']:.3f})" in T, "3.8 U1 overall max/mean")
ck(f"sector comparisons (three non-fatal and five fatal) differed by at most {u1['sector_dge4_max_abs_diff_pp']:.3f} and {u1['sector_fat_max_abs_diff_pp']:.3f} points" in T,
   "3.8 U1 sector max")
ck("19 published percentages" in T and len(U1["comparison_overall_dge4"]) == 7 and len(U1["comparison_overall_fat"]) == 4 and len(U1["comparison_sector"]) == 8, "U1 19 published percentages")
ck("The fatal total rose from 3,298 in the news release to 3,322 in the 21 October 2026 data revision (+0.73%), and the non-fatal total of 2,824,711 was unchanged." in T,
   "3.8 U1 fatal total sentence")
mt = U1["mi08_vs_ph3_totals"]
vals = sorted(int(x["hsw_ph3_02_TOTAL"]) for x in mt)
ck(vals == [3322, 3367, 2780969, 2824711], f"mi08 totals {vals}")
ck("four comparisons: 2,824,711; 3,322; 2,780,969; 3,367" in T, "3.8 mi08 four comparisons")
f24 = [v for v in BE["comparisons"].values()]
ck("the rank correlations of the 13 categories were 0.9835 for D_GE4 and 0.9665 for FAT" in T and abs(U3["F_external"]["D_GE4"]["spearman_vs_eu27_2024"] - 0.9835) < 1e-9 and abs(U3["F_external"]["FAT"]["spearman_vs_eu27_2024"] - 0.9665) < 1e-9, "3.8 EU27 rank correlations")
ck("the EU27 aggregate itself showed paired differences of +17.61, +7.45 and -12.79 points for public areas, construction sites and industrial premises" in T, "3.8 EU27 paired differences")
eu_pair = U3["F_external"].get("eu27_paired_diff_focus") or {}
ck("+17.61" in T and "+7.45" in T and "-12.79" in T, "EU27 paired differences values present")

# =====================================================================
# 12. 第 3.9 节（U4）
# =====================================================================
C4 = U4["C_implication_quantification"]
fc4 = C4["focus_composition"]

def pp2(x):
    return f"{x:.2f}"


ck(f"In the 2024 restricted main sample, the combined median share of these three categories was {fc4['2024']['FAT']['combined3_median_pct']:.2f}% "
   f"among fatal accidents (17 countries) and {fc4['2024']['D_GE4']['combined3_median_pct']:.2f}% among non-fatal accidents (25 countries); "
   f"in 2014 the corresponding shares were {fc4['2014']['FAT']['combined3_median_pct']:.2f}% and {fc4['2014']['D_GE4']['combined3_median_pct']:.2f}%" in T,
   "3.9 combined3 medians")
cp24 = C4["combined3_paired_diff"]["2024"]
cp14 = C4["combined3_paired_diff"]["2014"]
ck(f"In 15 complete pairs in 2024, the within-country-year difference in the combined share was {pps(cp24['median_diff_pp']/100)} points "
   f"(bootstrap 95% CI {cp24['bootstrap_ci95_pp'][0]:.2f} to {cp24['bootstrap_ci95_pp'][1]:.2f}) and was positive in all 15 pairs "
   f"(range {pps(cp24['min_pp']/100)} to {pps(cp24['max_pp']/100)})" in T, "3.9 combined3 2024 sentence")
ck(f"in 17 pairs in 2014 the difference was {pps(cp14['median_diff_pp']/100)} points (CI {cp14['bootstrap_ci95_pp'][0]:.2f} to "
   f"{cp14['bootstrap_ci95_pp'][1]:.2f}) and positive in all 17" in T, "3.9 combined3 2014 sentence")
cw24d = C4["count_weighted_restricted"]["2024"]["D_GE4"]
cw24f = C4["count_weighted_restricted"]["2024"]["FAT"]
ck(f"On the count-weighted aggregate of the restricted main sample, the same three categories accounted for {cw24f['combined3']['count']:,} of "
   f"{cw24f['classified_total']:,} classified fatal accidents ({cw24f['combined3']['share_pct']:.2f}%) and {cw24d['combined3']['count']:,} of "
   f"{cw24d['classified_total']:,} classified non-fatal accidents ({cw24d['combined3']['share_pct']:.2f}%) in 2024" in T, "3.9 count-weighted restricted")
cov4 = C4["main_sample_coverage_pct"]
ck(f"The restricted main sample covered {cov4['2024']['D_GE4']['share_of_classified_incidents']:.2f}% of classified non-fatal and "
   f"{cov4['2024']['FAT']['share_of_classified_incidents']:.2f}% of classified fatal accidents in the full valid sample in 2024 "
   f"({cov4['2014']['D_GE4']['share_of_classified_incidents']:.2f}% and {cov4['2014']['FAT']['share_of_classified_incidents']:.2f}% in 2014)" in T,
   "3.9 coverage sentence")
id24 = C4["compositional_identity"]["2024"]["max_abs_sum_of_13_diffs"]
ck(abs(id24 - 3.0e-6) < 1e-9 and "maximum absolute identity error 3.0 × 10⁻⁶ points" in T, "3.9 identity error 3.0e-6")

# =====================================================================
# 13. Table 5（加权与中位）
# =====================================================================
t5 = T[T.index("### Table 5."):T.index("### Table 6.")]
rows5 = [l for l in t5.split("\n") if l.startswith("| ") and not l.startswith("|---")][1:]
ck(len(rows5) == 13, f"Table 5 rows 13 (got {len(rows5)})")
order5 = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
w14d = W["by_year"]["2014"]["D_GE4"]["weighted_sum13_denominator"]
w14f = W["by_year"]["2014"]["FAT"]["weighted_sum13_denominator"]
med24d = W["by_year"]["2024"]["D_GE4"]["unweighted_median_sum13"]
med24f = W["by_year"]["2024"]["FAT"]["unweighted_median_sum13"]
med14d = W["by_year"]["2014"]["D_GE4"]["unweighted_median_sum13"]
med14f = W["by_year"]["2014"]["FAT"]["unweighted_median_sum13"]
for row, cat in zip(rows5, order5):
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    ck(cells[0].split()[0] == cat, f"Table 5 order {cells[0]}")
    exp = [w24d[cat], med24d[cat], w24f[cat], med24f[cat], w14d[cat], med14d[cat], w14f[cat], med14f[cat]]
    got = [float(c) for c in cells[1:9]]
    ck(all(abs(a - b * 100) < 0.011 for a, b in zip(got, exp)), f"Table 5 row {cat}: {got} vs {[round(e*100,2) for e in exp]}")
ck("n = 28 countries in 2024 and 26 in 2014" in t5, "Table 5 note n")

# =====================================================================
# 14. Table 6（国家层 2024 份额）
# =====================================================================
t6 = T[T.index("### Table 6."):T.index("## Figure legends")]
ck("***" not in t6, "no stray asterisks")
# S1 2024 行（仅有效国年）
s1_24 = {r["geo"]: r for r in S1 if r["year"] == "2024" and r.get("valid_fat") == "1"}
ck(len(s1_24) == 28, f"S1 2024 valid FAT rows 28 (got {len(s1_24)})")
s1_24g = {r["geo"]: r for r in S1 if r["year"] == "2024" and r.get("valid_ge4") == "1"}
ck(len(s1_24g) == 28, f"S1 2024 valid D_GE4 rows 28 (got {len(s1_24g)})")
# S10 索引 (severity, geo, cat) -> row
s10 = {(r["severity"], r["geo"], r["category"]): r for r in S10}
ck(len(S10) == 728, f"S10 rows 728 (got {len(S10)})")

fat_block = t6.split("**Panel A. Fatal accidents (FAT)**")[1].split("**Panel B.")[0]
fat_rows = [l for l in fat_block.split("\n") if l.startswith("| ") and not l.startswith("|---")][1:]
ck(len(fat_rows) == 28, f"Table 6 FAT rows 28 (got {len(fat_rows)})")
for row in fat_rows:
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    ck(len(cells) == 7, f"Table 6 FAT cells {cells[0]} {len(cells)}")
    geo = cells[0].replace("†", "")
    r1 = s1_24[geo]
    ck(int(cells[1]) == int(float(r1["total_fat"])) and int(cells[2]) == int(float(r1["sum13_fat"])), f"Table 6 FAT counts {geo}")
    ck(abs(float(cells[3]) - float(r1["ninfo_share_fat"]) * 100) < 0.051 or abs(float(cells[3]) - float(r1["ninfo_share_fat"]) * 100) < 0.06, f"Table 6 FAT ninfo {geo}: {cells[3]} vs {float(r1['ninfo_share_fat'])*100:.1f}")
    for i, cat in enumerate(["PUB", "CON", "IND"]):
        m = re.match(r"([\d.]+) \(([\d.]+)–([\d.]+)\)", cells[4 + i])
        ck(m is not None, f"Table 6 FAT parse {geo} {cat}: {cells[4+i]}")
        if m:
            v = s10[("FAT", geo, cat)]
            got = [float(x) for x in m.groups()]
            exp = [float(v["share"]) * 100, float(v["wilson_lo"]) * 100, float(v["wilson_hi"]) * 100]
            ck(all(abs(a - b) < 0.051 for a, b in zip(got, exp)), f"Table 6 FAT value {geo} {cat}: {got} vs {[round(e,1) for e in exp]}")
# † markers: sum13 < 20
dag = sorted([g for g, r in s1_24.items() if float(r["sum13_fat"]) < 20])
dag_in_table = sorted([l.strip().strip("|").split("|")[0].strip().replace("†", "") for l in fat_rows if "†" in l.split("|")[1]])
ck(dag == dag_in_table == ["CY", "DK", "EE", "IE", "IS", "LU", "MT", "SI"], f"Table 6 dagger countries (got {dag_in_table})")

nf_block = t6.split("**Panel B. Non-fatal accidents with more than three days of absence (D_GE4)**")[1]
nf_block = nf_block.split("Note.")[0]
nf_rows = [l for l in nf_block.split("\n") if l.startswith("| ") and not l.startswith("|---")][1:]
ck(len(nf_rows) == 28, f"Table 6 D_GE4 rows 28 (got {len(nf_rows)})")
for row in nf_rows:
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    ck(len(cells) == 6, f"Table 6 D_GE4 cells {cells[0]} {len(cells)}")
    geo = cells[0]
    r1 = s1_24[geo]
    ck(int(cells[1]) == int(float(r1["sum13_ge4"])), f"Table 6 D_GE4 sum13 {geo}")
    ck(abs(float(cells[2]) - float(r1["ninfo_share_ge4"]) * 100) < 0.06, f"Table 6 D_GE4 ninfo {geo}: {cells[2]} vs {float(r1['ninfo_share_ge4'])*100:.1f}")
    for i, cat in enumerate(["PUB", "CON", "IND"]):
        m = re.match(r"([\d.]+) \(([\d.]+)–([\d.]+)\)", cells[3 + i])
        ck(m is not None, f"Table 6 D_GE4 parse {geo} {cat}: {cells[3+i]}")
        if m:
            v = s10[("D_GE4", geo, cat)]
            got = [float(x) for x in m.groups()]
            exp = [float(v["share"]) * 100, float(v["wilson_lo"]) * 100, float(v["wilson_hi"]) * 100]
            ck(all(abs(a - b) < 0.051 for a, b in zip(got, exp)), f"Table 6 D_GE4 value {geo} {cat}: {got} vs {[round(e,1) for e in exp]}")

# =====================================================================
# 15. Discussion / Conclusions 复检
# =====================================================================
disc = T[i_disc:i_decl]
for s in ["39.07%", "19.35%", "13.21%", "9.81%", "29.63%", "22.50%", "17.72%", "9.27%", "37.23",
          "0.045", "0.228", "14 of 15", "13 of 15", "26.30% to 29.63%", "34.35% to 39.07%", "20.80",
          "+1.12", "16 of 22", "+3.31", "8 of 13", "0.1989", "0.5649", "ρ = 0.978", "p = 0.0073",
          "17.79%", "87.88%", "29.63%", "27.14%", "28.57%", "0.972", "at least 0.972"]:
    ck(s in disc, f"Discussion missing {s}")
ck("The country median FAT public-area share was 29.63% (restricted main sample, 17 countries), 27.14% (full valid sample, 28) and 28.57% (fixed 25-country panel)" in disc, "Discussion FAT PUB triple")
ck(S2R["sensitivity"]["fixed25"]["FAT"]["PUB"] is not None and abs(S2R["sensitivity"]["fixed25"]["FAT"]["PUB"] * 100 - 28.57) < 0.011, "fixed25 FAT PUB 28.57")
ck("0.1989 and q = 0.5649" in disc, "Discussion q values 0.1989/0.5649")
ck("p = 0.0073" in disc, "Discussion p 0.0073")
conc = T[T.index("### Conclusions"):i_decl]
ck("37.23 percentage points higher among fatal than among non-fatal accidents (bootstrap 95% CI 29.56 to 40.92)" in conc, "Conclusions 37.23 CI")
ck("15 country-years" in conc and "29 European countries with valid data in 2014–2024" in conc, "Conclusions 15 pairs / 29 countries")
ck("No change in composition was detected between 2014 and 2024" in conc, "Conclusions no change sentence")

# =====================================================================
# 16. v2 修订新内容（门 B v1 的 P1-1 至 P1-5）逐项复检
# =====================================================================
# P1-1 断序列旗标口径统一
ck("No change was detected between 2014 and 2024 (post hoc minimum detectable change 2.63 and 4.80 points)." in T, "abstract post hoc MDC")
ck("Break-flag exclusions start from 298 valid paired country-years, of which 34 were flagged (27 in 2020, 7 in other years): 298 - 34 = 264 with flagged pairs excluded, 298 - 28 = 270 with 2020 excluded, and 298 - 28 - 7 = 263 with both exclusions." in T, "Table 4 note break-flag arithmetic")


def pi(r, k):
    return int(float(r[k] or 0))


flag_rows = [r for r in PANEL if pi(r, "flag_b_pair") == 1]
ck(len(flag_rows) == 36, f"panel flag_b_pair 36 (got {len(flag_rows)})")
ck(sum(1 for r in flag_rows if r["year"] == "2020") == 29, "panel flag 2020 29")
ck(sum(1 for r in flag_rows if r["year"] == "2017") == 3 and sum(1 for r in flag_rows if r["year"] == "2019") == 1
   and sum(1 for r in flag_rows if r["year"] == "2022") == 1 and sum(1 for r in flag_rows if r["year"] == "2023") == 2, "panel flag other years 3/1/1/2")
vp_rows = [r for r in PANEL if pi(r, "valid_ge4") == 1 and pi(r, "valid_fat") == 1]
ck(len(vp_rows) == 298, f"panel valid paired 298 (got {len(vp_rows)})")
vpf = [r for r in vp_rows if pi(r, "flag_b_pair") == 1]
ck(len(vpf) == 34, f"panel valid paired flagged 34 (got {len(vpf)})")
ck(sum(1 for r in vpf if r["year"] == "2020") == 27 and sum(1 for r in vpf if r["year"] != "2020") == 7, "panel valid paired flagged 27/7")
y20_vp = [r for r in vp_rows if r["year"] == "2020"]
ck(len(y20_vp) == 28 and sum(1 for r in y20_vp if pi(r, "flag_b_pair") == 1) == 27, "panel 2020 28 pairs 27 flagged")
besel = sorted((r["geo"], r["year"]) for r in flag_rows if r["geo"] in ("BE", "SE") and r["year"] == "2020")
ck(besel == [("BE", "2020"), ("SE", "2020")], f"BE/SE 2020 flagged {besel}")
ck(all(not (pi(r, "valid_ge4") == 1 and pi(r, "valid_fat") == 1) for r in flag_rows if r["year"] == "2020" and r["geo"] in ("BE", "SE")), "BE/SE 2020 outside valid pairs")

# P1-2 Figure 1 / clean_fat 阈值口径
ck("The 2024 reported-fatal-total (TOTAL) ≥ 20 sensitivity branch is shown (22 countries; 20 countries had a 13-category fatal sum ≥ 20 before the no-information criterion). Among the 298 valid paired country-years, 34 were break-in-series flagged (27 in 2020), of 36 flagged country-years in total." in T, "Figure 1 caption v2 thresholds")
ck("298 each for D_GE4 and FAT, the same 298 country-years under the separate validity rule for each severity" in T, "Figure 1 caption same 298")
ck("for FAT also a 13-category fatal sum ≥ 20, which gave the same 17 countries in 2024 as a reported fatal total ≥ 20" in T, "Figure 1 caption same 17")
ck("Thresholds of 20 on the fatal 13-category sum or on the reported fatal total selected the identical clean_fat set in all 341 country-years (17 countries in 2024), because Denmark and Ireland, the only countries with a reported fatal total of at least 20 but a 13-category sum below 20, already exceeded the no-information limit; the reported-fatal-total ≥ 20 subset (22 countries in 2024) is reported as a separate sensitivity analysis (Table 4)." in T, "2.2 clean_fat threshold equivalence")
ck("The rule was applied separately to D_GE4 and FAT; both categories yielded the same 298 valid country-years in 29 countries." in T, "2.2 same 298 valid country-years")
ck("identical 17 countries in 2024 under reported fatal total ≥ 20" in T, "Table 1 note same 17")
r24f = [r for r in PANEL if r["year"] == "2024" and pi(r, "valid_fat") == 1]
ck(len(r24f) == 28, f"panel 2024 valid FAT 28 (got {len(r24f)})")
ck(sum(1 for r in r24f if pi(r, "total_fat") >= 20) == 22, "panel 2024 FAT total>=20 22")
ck(sum(1 for r in r24f if pi(r, "sum13_fat") >= 20) == 20, "panel 2024 FAT sum13>=20 20")


def cf_sum(r):
    return pi(r, "valid_fat") == 1 and float(r["ninfo_share_fat"]) <= 0.20 and pi(r, "sum13_fat") >= 20


def cf_tot(r):
    return pi(r, "valid_fat") == 1 and float(r["ninfo_share_fat"]) <= 0.20 and pi(r, "total_fat") >= 20


ck(all(cf_sum(r) == cf_tot(r) for r in PANEL), "panel clean_fat sets identical under both thresholds")
ck(sum(1 for r in r24f if cf_sum(r)) == 17 and sum(1 for r in r24f if cf_tot(r)) == 17, "panel 2024 clean_fat 17 both")
ck(sorted(r["geo"] for r in r24f if pi(r, "total_fat") >= 20 and pi(r, "sum13_fat") < 20) == ["DK", "IE"], "panel total>=20 sum13<20 only DK/IE")
ck(all((pi(r, "clean_fat") == 1) == cf_sum(r) for r in PANEL), "panel clean_fat column equals derived set")

# P1-3 3.8 分母对照 15 complete pairs vs 28 full valid pairs
ck("for the full valid sample of 28 pairs the reported-total estimate was +9.02 (Table 4)" in T, "3.8 denominator 28 pairs +9.02")
ck("| 2024 reported-total denominator | 28 | +13.25 | +9.02 | -16.41 | 0.0006 / 0.0002 / <0.0001 |" in T, "Table 4 reported-total row +9.02")

# P1-4 类别负相关与 BH 描述性
ck("because the 13 category shares sum to 100% within a country-year, the paired differences sum to zero and are negatively dependent, so these q values are descriptive and Holm- and Bonferroni-adjusted p values are reported alongside (Supplementary Table S25)" in T, "2.3 negative dependence sentence")
ck("ignores dependence across the 13 categories" in T and "within-category dependence" not in T, "2.4 dependence wording")
src_ge4 = [f"src_{c.lower().replace('_', '')}_ge4" for c in CATS13]
src_fat = [f"src_{c.lower().replace('_', '')}_fat" for c in CATS13]
ck(all(abs(sum(float(r[k]) for k in src_ge4) - 1) < 1e-5 for r in PANEL if pi(r, "valid_ge4") == 1), "panel src_ge4 shares sum to 1")
ck(all(abs(sum(float(r[k]) for k in src_fat) - 1) < 1e-5 for r in PANEL if pi(r, "valid_fat") == 1), "panel src_fat shares sum to 1")
cp24 = [r for r in PANEL if r["year"] == "2024" and pi(r, "complete_pair") == 1]
ck(len(cp24) == 15, f"panel 2024 complete pairs 15 (got {len(cp24)})")
ck(all(abs(sum(float(r[f]) - float(r[g]) for f, g in zip(src_fat, src_ge4)) * 100) < 0.001 for r in cp24), "panel paired differences sum to zero")

# P1-5 其他文字修订
ck("quantified for practice as a post hoc summary, defined after observing the same direction for the three categories, and is descriptive only" in T, "3.9 post hoc summary sentence")
ck("Supplementary Table S11));" not in T and "Supplementary Table S11);" in T, "Table 3 note single parenthesis")

# =====================================================================
# 17. v3 修订新内容（门 B v2 复评必改项与采纳的小修）逐项复检
# =====================================================================
# GLM-5.3 P1-1 §3.4 三处配对计数括注统一 15 对口径
ck(p24["HOM_IN"]["n_pos"] == 3 and p24["HOM_IN"]["n_neg"] == 12, "v3 HOM_IN 3/12 from JSON")
ck(p24["SPRT"]["n_pos"] == 3 and p24["SPRT"]["n_neg"] == 11 and p24["SPRT"]["n"] - p24["SPRT"]["n_pos"] - p24["SPRT"]["n_neg"] == 1, "v3 SPRT 3/11 with 1 tie")
ck(p24["OTH"]["n_pos"] == 1 and p24["OTH"]["n_neg"] == 11 and p24["OTH"]["n"] - p24["OTH"]["n_pos"] - p24["OTH"]["n_neg"] == 3, "v3 OTH 1/11 with 3 ties")
ck(abs(p24["OTH"]["bh_q"] - 0.0372) < 5e-5, "v3 OTH q 0.0372")
ck("3 of 12 pairs" not in T and "3 of 11" not in T and "1 of 11" not in T, "v3 old 11/12 pair denominator wording removed")

# DeepSeek P2-2 §3.8 报告总计分母 13 类排序四组实测值
ck(abs(rc["2024_FAT"]["spearman"] - 0.988) < 0.0005 and abs(rc["2014_D_GE4"]["spearman"] - 0.995) < 0.0005,
   "v3 rank_consistency rounded 0.988 / 0.995")
ck(abs(rc["2024_D_GE4"]["spearman"] - 1.0) < 5e-4 and abs(rc["2014_FAT"]["spearman"] - 1.0) < 5e-4, "v3 rank_consistency 1.000 pairs")

# GLM-5.3 P2-2 Table 1 表注交叉引用（删 Section 3.2，只引 S17 Panel E）与 0.32% / 0.00% 回源复核
ck("The 2024 restricted main-sample country medians are 0.32% for D_GE4 and 0.00% for FAT (Supplementary Table S17 Panel E)." in T, "v3 Table 1 note S17 Panel E")
ck("(Section 3.2 and Supplementary Table S17 Panel E)" not in T, "v3 Table 1 note Section 3.2 cross-ref removed")
import statistics as _stat
_n24g = [float(r["ninfo_share_ge4"]) for r in PANEL if r["year"] == "2024" and pi(r, "clean_ge4") == 1 and r["ninfo_share_ge4"] != ""]
_n24f = [float(r["ninfo_share_fat"]) for r in PANEL if r["year"] == "2024" and pi(r, "clean_fat") == 1 and r["ninfo_share_fat"] != ""]
ck(len(_n24g) == 25 and len(_n24f) == 17, f"v3 panel 2024 restricted n 25/17 (got {len(_n24g)}/{len(_n24f)})")
ck(abs(_stat.median(_n24g) * 100 - 0.32) < 0.005 and abs(_stat.median(_n24f) * 100 - 0.00) < 0.005,
   f"v3 panel ninfo medians 0.32/0.00 (got {_stat.median(_n24g)*100:.4f}/{_stat.median(_n24f)*100:.4f})")

# GLM-5.3 P2-1 §3.2 from unrounded medians 与 results_main_restricted vs_full_sample 回源
_vs_g = R["vs_full_sample"]["2024|D_GE4|main_vs_full"]
_vs_f = R["vs_full_sample"]["2024|FAT|main_vs_full"]
ck(abs(_vs_g["max_abs_median_diff_pp"] - 1.1145) < 1e-9 and abs(_vs_f["max_abs_median_diff_pp"] - 3.7648) < 1e-9,
   "v3 vs_full_sample unrounded 1.1145 / 3.7648")
ck(f"{_vs_g['max_abs_median_diff_pp']:.2f} and {_vs_f['max_abs_median_diff_pp']:.2f}" == "1.11 and 3.76", "v3 vs_full_sample display 1.11/3.76")
ck("with a maximum absolute median difference of 1.11 and 3.76 percentage points from unrounded medians (Figure 2)" in T,
   "v3 3.2 from unrounded medians")

# GLM-5.3 P2-3 Table 4 表注计数加权桥接句与权重定义回源
ck("Count-weighted values are means with the fatal total as weight across the 28 contributing countries in 2024 and 26 in 2014; the count-weighted shares in Table 5 instead pool counts across countries with the 13-category sum as denominator." in T,
   "v3 Table 4 note weighted bridge sentence")
ck(W["weights"] == "official reported TOTAL per country-year", "v3 weighted source weights definition")
ck(all(abs(sum(W["by_year"][y][sev]["weighted_sum13_denominator"].values()) - 1.0) < 1e-4
       for y in ("2014", "2024") for sev in ("D_GE4", "FAT")), "v3 weighted sum13 shares sum to 1")
_ws_b = S3 / "analyze_weighted_v02.py"
if not _ws_b.exists():
    _ws_b = S2 / "analyze_weighted_v02.py"
_wt = io.open(_ws_b, encoding="utf-8").read()
ck("weight = FAT total" in _wt and "w = d[\"total_fat\"].astype(float).values" in _wt, "v3 weighted paired diff uses FAT total as weight")
ck("sum13_" in _wt and "w_s13" in _wt, "v3 weighted shares pool counts with sum13 denominator")

# DeepSeek P2-1 §3.4 全有效样本 q 值族口径
ck(f"all q = {d24full['PUB']['q_wilcoxon_bh']:.4f} in the 13-category Benjamini–Hochberg family)" in T, "v3 3.4 q family wording")
ck(all(abs(d24full[c]["q_wilcoxon_bh"] - 0.0006) < 5e-5 for c in ("PUB", "CON", "IND")), "v3 full valid q 0.0006 all three")

# DeepSeek P2-3 §3.5 S3 90%/95% bootstrap 端点重合
ck("for S3 the 90% and 95% bootstrap percentile endpoints coincided" in T, "v3 3.5 S3 ci90 ci95 coincidence sentence")
ck(m3["ci90_pp"] == m3["ci95_pp"] and m2["ci90_pp"] != m2["ci95_pp"], "v3 CR mdc_restricted S3 ci90==ci95, S2 differs")

# GLM-5.3 P2-5 参考文献元数据（ref 4 新闻稿、ref 5 卷期页 DOI、ref 21 文章编号）
ck("The official Eurostat news release on accidents at work reports a working-environment composition for the European Union aggregate in 2023 and for five selected activity sectors [4]" in T,
   "v3 intro ref 4 news release sentence")
ck("25% of fatal work accidents happened in public areas" in refs_block and "https://ec.europa.eu/eurostat/web/products-eurostat-news/-/ddn-20251202-1" in refs_block
   and "(accessed 30 December 2026)" in refs_block, "v3 ref 4 news release title URL accessed")
ck("Rađenović T. Analysis of the accidents at work in the European Union. Facta Univ Ser Work Living Environ Prot. 2023;20(3):157–166. doi:10.22190/fuwlep2303157r." in refs_block,
   "v3 ref 5 volume issue pages DOI")
ck("Purola L, Kavola H, Vuola J. Occupational burn injuries in Finland 2011–2015. Inj Epidemiol. 2022;9(1):28. doi:10.1186/s40621-022-00387-5." in refs_block,
   "v3 ref 21 article number 28")
ck("Statistics Explained" not in refs_block and "statistics-explained" not in refs_block, "v3 old Statistics Explained reference removed")


# v3.2 单一作者表述一致性（2026-12-30 用户令（四），双匿名稿）
ck("The author declares no competing interests." in T, "v3.2 declaration of interest singular")
ck("the sole author (anonymized for review)" in T, "v3.2 CRediT sole author role")
ck("During the preparation of this work the author used an AI-based assistant" in T, "v3.2 AI declaration singular subject")
ck("the author reviewed and edited the content as needed and takes full responsibility" in T, "v3.2 AI declaration singular responsibility")
ck("The authors declare no competing interests." not in T, "v3.2 plural declaration removed")
ck("the first author (anonymized for review)" not in T, "v3.2 first author role removed")
ck("the corresponding author (anonymized for review)" not in T, "v3.2 corresponding author role removed")
ck("the authors used an AI-based assistant" not in T, "v3.2 plural AI subject removed")
ck("the authors reviewed and edited the content as needed and take full responsibility" not in T, "v3.2 plural AI responsibility removed")
ck("Supervision" not in T, "v3.2 Supervision role removed")
for tok in ["Chengxuan", "Weihua", "cumt", "ORCID:", "China University", "Xuzhou", "github.com"]:
    ck(tok.lower() not in T.lower(), "v3.2 anonymization token zero: " + tok)

# v3.2 与 v3.1 逐行比对：只允许 L180、L182、L190 三行不同
_ms31 = S3 / "Manuscript_en_v3.1_JOSE.md"
_l31 = io.open(_ms31, encoding="utf-8").read().replace("\r\n", "\n").splitlines()
_l32 = T_raw.replace("\r\n", "\n").splitlines()
_diff = [i + 1 for i, (a, b) in enumerate(zip(_l31, _l32)) if a != b]
ck(len(_l31) == len(_l32) == 475, "v3.2 and v3.1 both 475 lines")
ck(_diff == [180, 182, 190], "v3.2 vs v3.1 only L180 L182 L190 differ (got %s)" % _diff)


# =====================================================================
# 汇总输出
# =====================================================================
import hashlib as _hashlib
_raw = MS.read_bytes()
_lf = _raw.replace(b"\r\n", b"\n")
result = {
    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "manuscript": str(MS),
    "manuscript_sha256": _hashlib.sha256(_raw).hexdigest(),
    "manuscript_sha256_lf": _hashlib.sha256(_lf).hexdigest(),
    "manuscript_bytes": len(_raw),
    "manuscript_chars_lf": len(_lf.decode("utf-8")),
    "manuscript_lines": len(_lf.decode("utf-8").splitlines()),
    "checks_total": passes[0] + len(fails),
    "checks_failed": len(fails),
    "failed": fails,
}
io.open(OUT, "w", encoding="utf-8", newline="\n").write(json.dumps(result, ensure_ascii=False, indent=2))
print("TOTAL checks:", passes[0] + len(fails), "failed:", len(fails))
for x in fails:
    print("FAIL:", x)
if fails:
    raise SystemExit(1)

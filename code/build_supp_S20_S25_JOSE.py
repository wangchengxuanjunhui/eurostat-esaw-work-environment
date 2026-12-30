# -*- coding: utf-8 -*-
"""Build Supplementary Table S20 and the combined Supplementary Tables S20-S25 document (JOSE v1).

Inputs (all already verified and frozen):
  upgrade_U1_external_validation.json
  upgrade_U2_uncertainty.json
  upgrade_U3_robustness.json
  Table_S21_country_level_wilson_2014_2024.csv
  Table_S22_country_paired_diff_newcombe_2014_2024.csv
  Table_S23_threshold_grid_2014_2024.csv
  Table_S24_leave_one_country_out_2014_2024.csv
  Table_S25_bh_holm_adjustment_2014_2024.csv

Outputs (written next to this script):
  Eurostat_WorkEnv_Supplementary_Table_S20.md
  Eurostat_WorkEnv_Supplementary_Tables_S20_S25.md
  build_supp_S20_S25_result.json

This script is read-only with respect to the manuscript, data, repository, locks and the other
pipeline lanes. It only writes the three output files above.
"""
import datetime
import hashlib
import json
import math
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
U1_PATH = BASE / "upgrade_U1_external_validation.json"
U2_PATH = BASE / "upgrade_U2_uncertainty.json"
U3_PATH = BASE / "upgrade_U3_robustness.json"
S21_PATH = BASE / "Table_S21_country_level_wilson_2014_2024.csv"
S22_PATH = BASE / "Table_S22_country_paired_diff_newcombe_2014_2024.csv"
S23_PATH = BASE / "Table_S23_threshold_grid_2014_2024.csv"
S24_PATH = BASE / "Table_S24_leave_one_country_out_2014_2024.csv"
S25_PATH = BASE / "Table_S25_bh_holm_adjustment_2014_2024.csv"
S20_OUT = BASE / "Eurostat_WorkEnv_Supplementary_Table_S20.md"
COMBINED_OUT = BASE / "Eurostat_WorkEnv_Supplementary_Tables_S20_S25.md"
RESULT_OUT = BASE / "build_supp_S20_S25_result.json"

U1 = json.loads(U1_PATH.read_text(encoding="utf-8"))
U2 = json.loads(U2_PATH.read_text(encoding="utf-8"))
U3 = json.loads(U3_PATH.read_text(encoding="utf-8"))

S21 = pd.read_csv(S21_PATH)
S22 = pd.read_csv(S22_PATH)
S23 = pd.read_csv(S23_PATH)
S24 = pd.read_csv(S24_PATH)
S25 = pd.read_csv(S25_PATH)

CHECKS = []


def chk(name, cond, detail=""):
    CHECKS.append({"name": name, "ok": bool(cond), "detail": str(detail)})


def u(x, nd, plus=False):
    """Format number half-up with U+2212 minus; plus=True forces explicit sign."""
    from decimal import Decimal, ROUND_HALF_UP
    q = Decimal(1).scaleb(-nd)
    d = Decimal(str(x)).quantize(q, rounding=ROUND_HALF_UP)
    if d == 0:
        d = Decimal(0).quantize(q)
    s = format(d, "f")
    if plus and not s.startswith("-"):
        s = "+" + s
    return s.replace("-", "\u2212")


def ci(x):
    return f"{int(x):,}"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


LABEL = {
    "IND": "industrial premises",
    "CON": "construction sites",
    "AGR": "agricultural areas",
    "SERV": "commercial services and office areas",
    "HLTH": "health and medical facilities",
    "PUB": "public areas",
    "HOM_IN": "residential areas",
    "SPRT": "sports facilities",
    "AIR": "air or high altitude",
    "UNDGRD": "underground",
    "WTR": "water or water-related locations",
    "HPR": "high-pressure environments",
    "OTH": "other locations not elsewhere classified",
}
ORDER = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
FOCUS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB"]
FOCUS_ORDER = ["AGR", "CON", "HLTH", "IND", "PUB", "SERV"]


# ----------------------------------------------------------------------------------
# 1. Assertions on U1, U2, U3 and the five CSV tables
# ----------------------------------------------------------------------------------
chk("u1_summary_38_checks_0_failed", U1["summary"]["n_checks"] == 38 and U1["summary"]["n_failed"] == 0,
    f"{U1['summary']['n_checks']}/{U1['summary']['n_failed']}")
chk("u2_summary_36_checks_0_failed", U2["summary"]["n_checks"] == 36 and U2["summary"]["n_failed"] == 0,
    f"{U2['summary']['n_checks']}/{U2['summary']['n_failed']}")
chk("u3_summary_116_checks_0_failed", U3["summary"]["n_checks"] == 116 and U3["summary"]["n_failed"] == 0,
    f"{U3['summary']['n_checks']}/{U3['summary']['n_failed']}")

cmp_dge4 = U1["comparison_overall_dge4"]
cmp_fat = U1["comparison_overall_fat"]
cmp_sec = U1["comparison_sector"]
fat_counts = {r["category"]: r for r in U1["comparison_fat_counts"]}
pub2023 = U1["published_overall_2023"]
eu23 = U1["eu27_2023_total_denominator"]
mi08 = U1["mi08_vs_ph3_totals"]
v027 = U1["v027_2024_consistency"]
den23 = U1["denominator_demo_2023"]
fe = U3["F_external"]

chk("panelA_dge4_rows_7", len(cmp_dge4) == 7)
chk("panelA_fat_rows_4", len(cmp_fat) == 4)
chk("panelC_sector_rows_8", len(cmp_sec) == 8)
chk("published_percentages_19", len(cmp_dge4) + len(cmp_fat) + len(cmp_sec) == 19)
chk("overall_dge4_max_abs_0.045", math.isclose(max(r["abs_diff_pp"] for r in cmp_dge4), 0.045, abs_tol=1e-9))
chk("overall_fat_max_abs_0.2282", math.isclose(max(r["abs_diff_pp"] for r in cmp_fat), 0.2282, abs_tol=1e-9))
chk("overall_dge4_mean_0.018", math.isclose(U1["summary"]["overall_dge4_mad_pp"], 0.0176, abs_tol=1e-9))
chk("overall_fat_mean_0.154", math.isclose(U1["summary"]["overall_fat_mad_pp"], 0.154, abs_tol=1e-9))
sec_d = [r for r in cmp_sec if r["severity"] == "D_GE4"]
sec_f = [r for r in cmp_sec if r["severity"] == "FAT"]
chk("sector_n_dge4_3_fat_5", len(sec_d) == 3 and len(sec_f) == 5)
chk("sector_dge4_max_0.0346", math.isclose(max(r["abs_diff_pp"] for r in sec_d), 0.0346, abs_tol=1e-9))
chk("sector_fat_max_0.6245", math.isclose(max(r["abs_diff_pp"] for r in sec_f), 0.6245, abs_tol=1e-9))
chk("fat_counts_rows_4", len(fat_counts) == 4)
chk("fat_counts_pub_825", fat_counts["PUB"]["published"] == 825 and fat_counts["PUB"]["recomputed"] == 825)
chk("fat_counts_ind_654_662", fat_counts["IND"]["published"] == 654 and fat_counts["IND"]["recomputed"] == 662)
chk("fat_counts_con_556_569", fat_counts["CON"]["published"] == 556 and fat_counts["CON"]["recomputed"] == 569)
chk("fat_counts_agr_349", fat_counts["AGR"]["published"] == 349 and fat_counts["AGR"]["recomputed"] == 349)
chk("fat_total_3298_3322", pub2023["FAT_total"] == 3298 and eu23["FAT"]["total"] == 3322)
chk("fat_total_revision_0.73pct", math.isclose((3322 - 3298) / 3298 * 100, 0.7277, abs_tol=0.001))
chk("dge4_total_2824711", eu23["D_GE4"]["total"] == 2824711 and pub2023["D_GE4_total_text"] == "2.82 million")
chk("mi08_four_rows_all_equal", len(mi08) == 4 and all(r["equal"] for r in mi08))
chk("mi08_values", [r["hsw_mi08"] for r in mi08] == [2824711, 3322, 2780969, 3367])
chk("mi08_matches_ph3",
    all(r["hsw_mi08"] == r["hsw_ph3_02_TOTAL"] for r in mi08))
chk("v027_rows_26", len(v027) == 26)
chk("v027_max_abs_diff_0", max(abs(r["diff_pp"]) for r in v027) == 0.0)
cnt24 = fe["eu27_2024_aggregate_counts"]
chk("eu27_2024_dge4_counts", cnt24["D_GE4"]["total"] == 2780969 and cnt24["D_GE4"]["sum13"] == 2375895
    and cnt24["D_GE4"]["ninfo_share"] == 14.57)
chk("eu27_2024_fat_counts", cnt24["FAT"]["total"] == 3367 and cnt24["FAT"]["sum13"] == 2959
    and cnt24["FAT"]["ninfo_share"] == 12.09)
chk("denominator_demo_12_cells", len(den23["D_GE4"]) == 6 and len(den23["FAT"]) == 6)
chk("denominator_demo_dge4_ind", den23["D_GE4"]["IND"]["total_denom_pct"] == 32.04
    and den23["D_GE4"]["IND"]["sum13_denom_pct"] == 36.44)
chk("denominator_demo_fat_pub", den23["FAT"]["PUB"]["total_denom_pct"] == 24.83
    and den23["FAT"]["PUB"]["sum13_denom_pct"] == 28.19)
chk("eu27_2024_rank_dge4_0.9835", math.isclose(fe["D_GE4"]["spearman_vs_eu27_2024"], 0.9835, abs_tol=1e-9))
chk("eu27_2024_rank_fat_0.9665", math.isclose(fe["FAT"]["spearman_vs_eu27_2024"], 0.9665, abs_tol=1e-9))
chk("eu27_2024_top3_dge4", fe["D_GE4"]["top3_restricted_2024"] == ["IND", "SERV", "PUB"]
    and fe["D_GE4"]["top3_eu27_2024"] == ["IND", "SERV", "PUB"])
chk("eu27_2024_top3_fat", fe["FAT"]["top3_restricted_2024"] == ["PUB", "IND", "CON"]
    and fe["FAT"]["top3_eu27_2024"] == ["PUB", "IND", "CON"])
agg = fe["eu27_2024_aggregate_paired_diff_pp"]
chk("eu27_2024_paired_diff_focus",
    agg["PUB"] == 17.61 and agg["CON"] == 7.45 and agg["IND"] == -12.79
    and agg["AGR"] == 5.09 and agg["SERV"] == -12.23 and agg["HLTH"] == -6.22)
tgrid = fe["threshold_grid_vs_eu27_2024"]
chk("threshold_grid_ranges",
    tgrid["2014"]["D_GE4"] == [0.989, 1.0] and tgrid["2014"]["FAT"] == [0.9137, 0.9766]
    and tgrid["2024"]["D_GE4"] == [0.9835, 0.9835] and tgrid["2024"]["FAT"] == [0.9449, 0.9721])

# S21
chk("s21_rows_1404", len(S21) == 1404)
chk("s21_cols_13", S21.shape[1] == 13)
g21 = S21.groupby(["year", "severity"]).size().to_dict()
chk("s21_year_severity_counts", g21 == {(2014, "D_GE4"): 338, (2014, "FAT"): 338,
                                        (2024, "D_GE4"): 364, (2024, "FAT"): 364})
chk("s21_year_counts", S21.groupby("year").size().to_dict() == {2014: 676, 2024: 728})
chk("s21_countries_overall_29", S21.geo.nunique() == 29)
chk("s21_restricted_main_rows_1066", int(S21.in_restricted_main.sum()) == 1066)
chk("s21_sparse_rows_603", int(S21.sparse_lt5.sum()) == 603)
chk("s21_low_count_rows_182", int(S21.low_count_year.sum()) == 182)

med21 = (S21[S21.in_restricted_main]
         .groupby(["year", "severity", "category"])["width_pp"].median().round(2).to_dict())
exp21_2024_d = {"AGR": 0.57, "HLTH": 0.77, "CON": 0.98, "PUB": 1.00, "SERV": 1.31, "IND": 1.66}
exp21_2024_f = {"HLTH": 4.64, "SERV": 9.28, "AGR": 13.32, "CON": 17.04, "IND": 18.05, "PUB": 20.80}
exp21_2014_d = {"AGR": 0.73, "CON": 0.61, "HLTH": 0.72, "IND": 1.40, "PUB": 1.15, "SERV": 1.15}
exp21_2014_f = {"HLTH": 3.20, "CON": 13.59, "AGR": 11.17, "IND": 17.04, "PUB": 17.04, "SERV": 6.26}
for cat, v in exp21_2024_d.items():
    chk(f"s21_median_width_2024_dge4_{cat}", abs(med21[(2024, "D_GE4", cat)] - v) < 0.005, med21[(2024, "D_GE4", cat)])
for cat, v in exp21_2024_f.items():
    chk(f"s21_median_width_2024_fat_{cat}", abs(med21[(2024, "FAT", cat)] - v) < 0.005, med21[(2024, "FAT", cat)])
for cat, v in exp21_2014_d.items():
    chk(f"s21_median_width_2014_dge4_{cat}", abs(med21[(2014, "D_GE4", cat)] - v) < 0.005, med21[(2014, "D_GE4", cat)])
for cat, v in exp21_2014_f.items():
    chk(f"s21_median_width_2014_fat_{cat}", abs(med21[(2014, "FAT", cat)] - v) < 0.005, med21[(2014, "FAT", cat)])

# S22
chk("s22_rows_1118", len(S22) == 1118)
chk("s22_cols_23", S22.shape[1] == 23)
g22 = S22.groupby(["year", "sample"]).agg(geos=("geo", "nunique"), rows=("geo", "size"))
exp22 = {(2014, "complete_pair"): (17, 221), (2014, "full_valid_pair"): (26, 338),
         (2024, "complete_pair"): (15, 195), (2024, "full_valid_pair"): (28, 364)}
for key, expv in exp22.items():
    got = g22.loc[key]
    chk(f"s22_sample_{key[0]}_{key[1]}", (int(got["geos"]), int(got["rows"])) == expv, got.to_dict())
focus22 = S22[(S22.year == 2024) & (S22["sample"] == "complete_pair") & (S22.category.isin(FOCUS))]
pf24 = U2["paired_focus_2024"]
for cat in FOCUS:
    sub = focus22[focus22.category == cat]
    chk(f"s22_2024_complete_focus_{cat}_n", len(sub) == 15)
    chk(f"s22_2024_complete_focus_{cat}_median_diff",
        abs(sub.diff_pp.median() - pf24[cat]["median_diff_pp"]) < 0.005)
    chk(f"s22_2024_complete_focus_{cat}_excl0",
        int(sub.ci_excludes_zero_pos.sum()) == pf24[cat]["n_ci_excl0_pos"]
        and int(sub.ci_excludes_zero_neg.sum()) == pf24[cat]["n_ci_excl0_neg"])
    chk(f"s22_2024_complete_focus_{cat}_width",
        abs(sub.newcombe_width_pp.median() - pf24[cat]["median_ci_width_pp"]) < 0.005)
chk("s22_2024_complete_excl_total",
    int(S22[(S22.year == 2024) & (S22["sample"] == "complete_pair")].ci_excludes_zero.sum()) == 86)
chk("s22_2014_complete_excl_total",
    int(S22[(S22.year == 2014) & (S22["sample"] == "complete_pair")].ci_excludes_zero.sum()) == 97)

# S23
chk("s23_rows_60", len(S23) == 60)
chk("s23_cols_28", S23.shape[1] == 28)
chk("s23_each_year_30", S23.groupby("year").size().to_dict() == {2014: 30, 2024: 30})
chk("s23_ninfo_6", sorted(S23.ninfo_cut.unique().tolist()) == [0.05, 0.1, 0.15, 0.2, 0.25, 0.3])
chk("s23_fatmin_5", sorted(S23.fat_min.unique().tolist()) == [10, 15, 20, 25, 30])
chk("s23_sign_60_60_60",
    int((S23.pair_PUB_pp > 0).sum()) == 60 and int((S23.pair_CON_pp > 0).sum()) == 60
    and int((S23.pair_IND_pp < 0).sum()) == 60)
for yr in (2014, 2024):
    sub = S23[S23.year == yr]
    exp = U3["A_threshold_grid"]["summary"][str(yr)]
    chk(f"s23_{yr}_n_ge4_range", [int(sub.n_ge4.min()), int(sub.n_ge4.max())] == exp["n_ge4_range"])
    chk(f"s23_{yr}_n_fat_range", [int(sub.n_fat.min()), int(sub.n_fat.max())] == exp["n_fat_range"])
    chk(f"s23_{yr}_n_pair_range", [int(sub.n_pair.min()), int(sub.n_pair.max())] == exp["n_pair_range"])
    for cat in ("PUB", "CON", "IND"):
        got = [float(sub[f"pair_{cat}_pp"].min()), float(sub[f"pair_{cat}_pp"].max())]
        chk(f"s23_{yr}_pair_range_{cat}", got == exp["pair_median_pp_range"][cat], got)
        chk(f"s23_{yr}_p_lt_005_{cat}", int((sub[f"pair_{cat}_p"] < 0.05).sum()) == 30)
        chk(f"s23_{yr}_sign_match_{cat}", int((sub[f"pair_{cat}_pp"] > 0 if cat != "IND" else sub[f"pair_{cat}_pp"] < 0).sum()) == 30)

# S24
chk("s24_rows_104", len(S24) == 104)
chk("s24_cols_10", S24.shape[1] == 10)
blk = S24.groupby("block").size().to_dict()
chk("s24_block_counts", blk == {"composition_D_GE4": 26, "composition_FAT": 26,
                                "paired_FAT_minus_GE4": 26,
                                "change_2014_2024_D_GE4": 13, "change_2014_2024_FAT": 13})
loo = S24.groupby(["block", "year_or_period"])["max_abs_shift_pp"].max().round(2).to_dict()
exp_loo = {
    ("composition_D_GE4", "2014"): 1.24, ("composition_D_GE4", "2024"): 0.61,
    ("composition_FAT", "2014"): 1.43, ("composition_FAT", "2024"): 0.69,
    ("paired_FAT_minus_GE4", "2014"): 1.11, ("paired_FAT_minus_GE4", "2024"): 1.20,
    ("change_2014_2024_D_GE4", "2014-2024"): 0.28, ("change_2014_2024_FAT", "2014-2024"): 1.29,
}
for key, v in exp_loo.items():
    chk(f"s24_max_shift_{key[0]}_{key[1]}", abs(loo[key] - v) < 0.005, loo[key])
p24 = S24[(S24.block == "paired_FAT_minus_GE4") & (S24.year_or_period == "2024")]
p14 = S24[(S24.block == "paired_FAT_minus_GE4") & (S24.year_or_period == "2014")]
chk("s24_paired_2024_focus_max_0.81", p24[p24.category.isin(["PUB", "CON", "IND"])].max_abs_shift_pp.max() == 0.81)
chk("s24_paired_2014_focus_max_1.11", p14[p14.category.isin(["PUB", "CON", "IND"])].max_abs_shift_pp.max() == 1.11)
r_s2 = S24[(S24.block == "change_2014_2024_D_GE4") & (S24.category == "IND")].iloc[0]
r_s3 = S24[(S24.block == "change_2014_2024_FAT") & (S24.category == "CON")].iloc[0]
chk("s24_change_s2_range", r_s2.loo_min_pp == -0.53 and r_s2.loo_max_pp == 0.02)
chk("s24_change_s3_range", r_s3.loo_min_pp == -0.54 and r_s3.loo_max_pp == 0.85)

# S25
chk("s25_rows_52", len(S25) == 52)
chk("s25_cols_14", S25.shape[1] == 14)
f25 = S25.groupby("family").agg(rows=("category", "size"), n_units=("n_units", "first"),
                                n_tests=("n_tests", "first"),
                                raw=("raw_sig_05", "sum"), bh=("bh_sig_05", "sum"),
                                holm=("holm_sig_05", "sum"), bonf=("bonf_sig_05", "sum"))
exp25 = {
    "paired_2024": (13, 15, 13, 9, 9, 6, 6),
    "paired_2014": (13, 17, 13, 10, 8, 7, 7),
    "change_D_GE4": (13, 22, 13, 3, 0, 0, 0),
    "change_FAT": (13, 13, 13, 0, 0, 0, 0),
}
for fam, expv in exp25.items():
    got = f25.loc[fam]
    chk(f"s25_family_{fam}",
        (int(got["rows"]), int(got["n_units"]), int(got["n_tests"]), int(got["raw"]),
         int(got["bh"]), int(got["holm"]), int(got["bonf"])) == expv, got.to_dict())
    if fam in ("paired_2024", "paired_2014"):
        sub = S25[(S25.family == fam) & (S25.category.isin(["PUB", "CON", "IND"]))]
        chk(f"s25_{fam}_p1_p3_all_procedures",
            bool(sub.raw_sig_05.all() and sub.bh_sig_05.all() and sub.holm_sig_05.all() and sub.bonf_sig_05.all()))

# ----------------------------------------------------------------------------------
# 2. Build Supplementary Table S20 markdown
# ----------------------------------------------------------------------------------
s20 = []
s20.append("# Supplementary Table S20. External validation of the Eurostat ESAW working-environment recomputation against published Eurostat values and cross-table totals")
s20.append("")
s20.append(
    "**Note.** External validation of the frozen hsw_ph3_02 extraction (unit NR, sex TOTAL, age TOTAL, "
    "NACE Rev. 2 TOTAL, extracted 2026-12-24) against independent official Eurostat products. The reference "
    "products are the Eurostat news release \u201c25% of fatal work accidents happened in public areas\u201d "
    "(published 2 December 2025, data source hsw_ph3_02, 2023 data, retrieved 30 December 2026), the separate "
    "ESAW table hsw_mi08 (accidents at work by sex and severity, NACE total, updated 25 September 2026, "
    "extracted 30 December 2026) and a 30 December 2026 hsw_ph3_02 API extraction for five NACE sectors of "
    "EU27 in 2023. All external comparisons use the official reported-total (TOTAL) denominator so that they "
    "match the published products, whereas the main analysis uses the 13-category sum (SUM13) denominator and "
    "Panel F quantifies the difference between the two denominators. Because the news release was based on "
    "the 2025 data vintage and hsw_ph3_02 was updated on 21 October 2026, tolerances were set to the size of "
    "the 2023 fatal-count revision: 0.05 percentage points for overall D_GE4, 0.25 for overall FAT, 0.05 for "
    "sector D_GE4 and 0.75 for sector FAT. All comparisons are descriptive. Panels A to D and F to I "
    "reproduce values recorded in upgrade_U1_external_validation.json (38 assertions, 0 failed) and the "
    "F_external block of upgrade_U3_robustness.json (116 assertions, 0 failed). Derivation scripts: "
    "upgrade_U1_external_validation.py and upgrade_U3_robustness.py. Source: Eurostat ESAW hsw_ph3_02 and "
    "hsw_mi08 and Eurostat news release ddn-20251202-1, accessed 30 December 2026."
)
s20.append("")
s20.append(
    "**Summary of agreement.** All 19 published percentages (11 overall and 8 sector values) were reproduced "
    "within the pre-specified revision tolerances. Across the 7 overall non-fatal percentages the maximum "
    "absolute difference was 0.045 percentage points (mean 0.018) and across the 4 overall fatal percentages "
    "0.228 points (mean 0.154), with identical leading orders. Across the 3 non-fatal and 5 fatal sector "
    "percentages the maximum absolute differences were 0.035 and 0.625 points. The 2023 fatal total rose "
    "from 3,298 in the news release to 3,322 in the 21 October 2026 data vintage (+24, +0.73%), while the "
    "non-fatal total of 2,824,711 was unchanged and rounded to 2.82 million as published. EU27 totals matched "
    "exactly between hsw_mi08 and hsw_ph3_02 in four of four comparisons. The 26 recomputed 2024 EU27 "
    "category shares matched the frozen v027 analysis file with a maximum absolute difference of 0.000000 "
    "points. Against the same-extraction 2024 EU27 aggregate, the country-median rank correlations were "
    "0.9835 for D_GE4 and 0.9665 for FAT, with the same top three categories in both severity categories."
)
s20.append("")

# Panel A
s20.append("**Panel A. Overall shares in the 2023 EU27 news release against recomputation (TOTAL denominator, %)**")
s20.append("")
s20.append("| Severity | Category | Published (%) | Recomputed (%) | Difference (percentage points) |")
s20.append("|---|---|---:|---:|---:|")
for sev, rows in (("D_GE4", cmp_dge4), ("FAT", cmp_fat)):
    for r in rows:
        s20.append(f"| {sev} | {LABEL[r['category']]} ({r['category']}) | {r['published_pct']:.1f} | "
                   f"{u(r['recomputed_pct'], 3)} | {u(r['diff_pp'], 3, plus=True)} |")
s20.append("")

# Panel B
rec_fat_total = eu23["FAT"]["total"]
pub_fat_total = pub2023["FAT_total"]
fat_delta = rec_fat_total - pub_fat_total
fat_pct = fat_delta / pub_fat_total * 100
s20.append("**Panel B. Fatal counts and totals in the 2023 EU27 news release against recomputation**")
s20.append("")
s20.append("| Item | Published | Recomputed | Difference |")
s20.append("|---|---:|---:|---:|")
for r in U1["comparison_fat_counts"]:
    s20.append(f"| {LABEL[r['category']]} ({r['category']}) fatal count | {ci(r['published'])} | "
               f"{ci(r['recomputed'])} | {r['diff']:+d} |")
s20.append(f"| Fatal accidents, total | {ci(pub_fat_total)} | {ci(rec_fat_total)} | "
           f"+{fat_delta} (+{fat_pct:.2f}%) |")
s20.append(f"| Non-fatal accidents with more than three days of absence, total | "
           f"{pub2023['D_GE4_total_text']} | {ci(eu23['D_GE4']['total'])} | unchanged, rounded as published |")
s20.append("")
s20.append(
    f"The 2023 EU27 non-fatal total was 2,824,711 (no-information share 12.06%, 13-category sum 2,484,033, "
    f"coverage ratio 87.94%), and the fatal total was 3,322 (no-information share 11.83%, 13-category sum "
    f"2,927, coverage ratio 88.11%; the 13 categories fall short of the total by 2 accidents after rounding)."
)
s20.append("")

# Panel C
s20.append("**Panel C. Sector shares in the 2023 EU27 news release against recomputation (TOTAL denominator, %)**")
s20.append("")
s20.append("| Severity | NACE sector | Category | Count / sector total | Published (%) | Recomputed (%) | Difference (percentage points) |")
s20.append("|---|---|---|---:|---:|---:|---:|")
for sev in ("D_GE4", "FAT"):
    for r in [x for x in cmp_sec if x["severity"] == sev]:
        s20.append(f"| {sev} | {r['nace']} {r['nace_label']} | {LABEL[r['category']]} ({r['category']}) | "
                   f"{ci(r['count'])} / {ci(r['sector_total'])} | {r['published_pct']:.1f} | "
                   f"{u(r['recomputed_pct'], 3)} | {u(r['diff_pp'], 3, plus=True)} |")
s20.append("")

# Panel D
s20.append("**Panel D. Cross-table check of EU27 total counts, hsw_mi08 against hsw_ph3_02**")
s20.append("")
s20.append("| Year | Severity | hsw_mi08 | hsw_ph3_02 TOTAL | Equal |")
s20.append("|---|---|---:|---:|---|")
for r in mi08:
    s20.append(f"| {r['year']} | {r['severity']} | {ci(r['hsw_mi08'])} | {ci(r['hsw_ph3_02_TOTAL'])} | "
               + ("yes" if r["equal"] else "no") + " |")
s20.append("")

# Panel E
v027_map = {(r["severity"], r["category"]): r for r in v027}
v027_max = max(abs(r["diff_pp"]) for r in v027)
s20.append("**Panel E. 2024 EU27 category shares recomputed from hsw_ph3_02 against the frozen v027 file (SUM13 denominator, %)**")
s20.append("")
s20.append("| Category | D_GE4 recomputed | D_GE4 v027 | D_GE4 difference | FAT recomputed | FAT v027 | FAT difference |")
s20.append("|---|---:|---:|---:|---:|---:|---:|")
for cat in ORDER:
    a = v027_map[("D_GE4", cat)]
    b = v027_map[("FAT", cat)]
    s20.append(f"| {LABEL[cat]} ({cat}) | {u(a['recomputed_pct'], 3)} | {u(a['v027_pct'], 3)} | "
               f"{u(a['diff_pp'], 3)} | {u(b['recomputed_pct'], 3)} | {u(b['v027_pct'], 3)} | {u(b['diff_pp'], 3)} |")
s20.append("")
s20.append(
    f"Across all 26 category-severity cells the maximum absolute difference was {v027_max:.6f} percentage "
    f"points. The 2024 EU27 counts were identical to v027: D_GE4 total 2,780,969, 13-category sum 2,375,895, "
    f"no-information share 14.57%, and FAT total 3,367, 13-category sum 2,959, no-information share 12.09%."
)
s20.append("")

# Panel F
s20.append("**Panel F. Denominator comparison for the 2023 EU27 aggregate: TOTAL against SUM13 (%)**")
s20.append("")
s20.append("| Severity | Category | TOTAL denominator (%) | SUM13 denominator (%) | Difference (percentage points) |")
s20.append("|---|---|---:|---:|---:|")
for sev in ("D_GE4", "FAT"):
    for cat in ["IND", "SERV", "PUB", "CON", "HLTH", "AGR"]:
        r = den23[sev][cat]
        diff = round(r["sum13_denom_pct"] - r["total_denom_pct"], 2)
        s20.append(f"| {sev} | {LABEL[cat]} ({cat}) | {r['total_denom_pct']:.2f} | "
                   f"{r['sum13_denom_pct']:.2f} | {u(diff, 2, plus=True)} |")
s20.append("")

# Panel G
s20.append("**Panel G. 2024 EU27 aggregate against the 2024 restricted main-sample country medians (SUM13 denominator, %)**")
s20.append("")
s20.append("| Severity | Category | EU27 2024 aggregate (%) | Restricted main-sample median (%) | Median minus aggregate (percentage points) |")
s20.append("|---|---|---:|---:|---:|")
for sev in ("D_GE4", "FAT"):
    blk = fe[sev]
    for cat in FOCUS:
        s20.append(f"| {sev} | {LABEL[cat]} ({cat}) | {blk['eu27_2024_share_pp_focus'][cat]:.2f} | "
                   f"{blk['restricted_median_pp_focus'][cat]:.2f} | {u(blk['diff_pp_focus'][cat], 2, plus=True)} |")
s20.append("")
s20.append(
    "- Rank correlation across the 13 categories between the 2024 restricted main-sample country medians and the "
    "same-extraction EU27 2024 aggregate: D_GE4 0.9835, FAT 0.9665 (Spearman).\n"
    "- Top three categories, D_GE4: IND, SERV, PUB in both the EU27 aggregate and the restricted medians. "
    "Top three categories, FAT: PUB, IND, CON in both."
)
s20.append("")

# Panel H
s20.append("**Panel H. Within-EU27 aggregate paired differences, FAT minus D_GE4, 2024 (percentage points)**")
s20.append("")
s20.append("| Category | FAT minus D_GE4 (percentage points) |")
s20.append("|---|---:|")
for cat in ["PUB", "CON", "IND", "AGR", "SERV", "HLTH"]:
    s20.append(f"| {LABEL[cat]} ({cat}) | {u(agg[cat], 2, plus=True)} |")
s20.append("")
s20.append(
    "The EU27 aggregate contrast has the same sign as the within-country paired median differences for public "
    "areas, construction sites and industrial premises in both 2014 and 2024."
)
s20.append("")

# Panel I
s20.append("**Panel I. Rank correlation of the 13-category order across the 30 threshold settings with the 2024 EU27 aggregate**")
s20.append("")
s20.append("| Year | D_GE4 minimum | D_GE4 maximum | FAT minimum | FAT maximum |")
s20.append("|---|---:|---:|---:|---:|")
for yr in ("2014", "2024"):
    s20.append(f"| {yr} | {u(tgrid[yr]['D_GE4'][0], 4)} | {u(tgrid[yr]['D_GE4'][1], 4)} | "
               f"{u(tgrid[yr]['FAT'][0], 4)} | {u(tgrid[yr]['FAT'][1], 4)} |")
s20.append("")
s20.append(
    "Spearman rank correlations between the category medians under each of the 30 coverage-threshold settings "
    "(ninfo_cut 0.05 to 0.30 crossed with fatal 13-category sum thresholds 10 to 30) and the same-extraction "
    "2024 EU27 aggregate. Values are ranges across the 30 settings for each year."
)
S20_TEXT = "\n".join(s20) + "\n"

# ----------------------------------------------------------------------------------
# 3. Build the combined Supplementary Tables S20-S25 document
# ----------------------------------------------------------------------------------
comb = []
comb.append("# Supplementary Tables S20\u2013S25. External validation, country-level uncertainty, coverage threshold grid, leave-one-country-out and multiple-testing adjustments (JOSE v1)")
comb.append("")
comb.append(
    "**Overview.** This document consolidates Supplementary Tables S20 to S25 cited in the manuscript "
    "(Sections 2.4, 2.5 and 3.7 to 3.9). Table S20 is given in full below and is also provided as a "
    "standalone file Eurostat_WorkEnv_Supplementary_Table_S20.md. Tables S21 to S25 are provided as "
    "machine-readable UTF-8 CSV files and their column codebooks and summary panels are given below. All six "
    "tables are derived from the frozen Eurostat ESAW hsw_ph3_02 extraction (unit NR, sex TOTAL, age TOTAL, "
    "NACE Rev. 2 TOTAL, extracted 2026-12-24; cache sha256 prefix a26c7997c37e56af). Bootstrap intervals "
    "used 2,000 country resamples with seed 20261224, with five alternative seeds (20261230 to 20261234) "
    "used to quantify Monte Carlo stability. Table S20 derivation: upgrade_U1_external_validation.py; "
    "Tables S21 and S22 derivation: upgrade_U2_uncertainty.py; Tables S23 to S25 derivation: "
    "upgrade_U3_robustness.py. Machine-readable CSV files: Table_S21_country_level_wilson_2014_2024.csv, "
    "Table_S22_country_paired_diff_newcombe_2014_2024.csv, Table_S23_threshold_grid_2014_2024.csv, "
    "Table_S24_leave_one_country_out_2014_2024.csv and Table_S25_bh_holm_adjustment_2014_2024.csv."
)
comb.append("")
comb.append("---")
comb.append("")
comb.append("## Table S20. External validation against Eurostat published values and cross-table totals")
comb.append("")
comb.extend(s20[2:])  # note, summary and panels without the standalone H1 title
comb.append("")
comb.append("---")
comb.append("")

# Table S21 section
comb.append("## Table S21. Country-level working-environment shares with Wilson 95% intervals, 2014 and 2024 (1,404 rows)")
comb.append("")
comb.append(
    "**Note.** Table S21 reports the country-level share with its Wilson score 95% interval "
    "(z = 1.959963984540054) for both severity categories, all 13 working-environment categories and both "
    "years (2014 and 2024). The interval treats x/n as a binomial proportion on the 13-category sum "
    "denominator n and ignores the multinomial dependence across categories. It describes count uncertainty "
    "only and does not cover reporting coverage, classification error or the no-information share. Rows "
    "cover the 26 countries with valid distributions in 2014 and the 28 countries valid in 2024 (29 "
    "countries overall; 1,404 rows). `in_restricted_main` marks the restricted main sample (no-information "
    "share at most 20% and, for fatal accidents, a fatal 13-category sum of at least 20). `sparse_lt5` marks "
    "counts below 5 (reporting rule R2: retained for completeness only and not used for country ranking or "
    "narrative claims). `low_count_year` marks fatal country-years with a 13-category sum below 20 (reporting "
    "rule R3). No primary suppression is applied to these public aggregate data (R4), and country ranks are "
    "not interpreted (R5). Machine-readable UTF-8 CSV: Table_S21_country_level_wilson_2014_2024.csv "
    "(1,404 rows, 13 columns). Source: Eurostat ESAW hsw_ph3_02, extracted 2026-12-24. Derivation script: "
    "upgrade_U2_uncertainty.py, results in upgrade_U2_uncertainty.json."
)
comb.append("")
comb.append("**Panel A. Rows and flags by year and severity**")
comb.append("")
comb.append("| Year | Severity | Countries | Rows | Restricted-main rows | sparse_lt5 rows | low_count_year rows |")
comb.append("|---|---|---:|---:|---:|---:|---:|")
for yr in (2014, 2024):
    for sev in ("D_GE4", "FAT"):
        sub = S21[(S21.year == yr) & (S21.severity == sev)]
        comb.append(f"| {yr} | {sev} | {sub.geo.nunique()} | {len(sub)} | {int(sub.in_restricted_main.sum())} | "
                    f"{int(sub.sparse_lt5.sum())} | {int(sub.low_count_year.sum())} |")
comb.append(f"| 2014\u20132024 | both | {S21.geo.nunique()} (overall) | {len(S21):,} | {ci(S21.in_restricted_main.sum())} | "
            f"{ci(S21.sparse_lt5.sum())} | {ci(S21.low_count_year.sum())} |")
comb.append("")
comb.append("**Panel B. Median Wilson 95% interval width in the restricted main sample for the six leading categories (percentage points)**")
comb.append("")
comb.append("| Category | 2014 D_GE4 | 2024 D_GE4 | 2014 FAT | 2024 FAT |")
comb.append("|---|---:|---:|---:|---:|")
for cat in FOCUS_ORDER:
    comb.append(f"| {LABEL[cat]} ({cat}) | {med21[(2014, 'D_GE4', cat)]:.2f} | {med21[(2024, 'D_GE4', cat)]:.2f} | "
                f"{med21[(2014, 'FAT', cat)]:.2f} | {med21[(2024, 'FAT', cat)]:.2f} |")
comb.append("")
comb.append("**Panel C. Column codebook**")
comb.append("")
comb.append("| Column | Definition |")
comb.append("|---|---|")
cb21 = [
    ("year", "Reference year (2014 or 2024)."),
    ("severity", "D_GE4 = non-fatal accidents with more than three calendar days of absence; FAT = fatal accidents."),
    ("geo", "Eurostat two-letter country code (29 countries overall; 26 in 2014 and 28 in 2024)."),
    ("category", "Working-environment category code (IND, CON, AGR, SERV, HLTH, PUB, HOM_IN, SPRT, AIR, UNDGRD, WTR, HPR, OTH)."),
    ("in_restricted_main", "True when the country-year belongs to the restricted main sample for that severity (no-information share at most 20% and, for FAT, 13-category fatal sum at least 20)."),
    ("n_sum13", "13-category sum denominator of the country-year and severity (number of classified accidents)."),
    ("x", "Number of accidents in the category."),
    ("share", "x / n_sum13 as a proportion (0 to 1)."),
    ("wilson_lo", "Lower bound of the Wilson score 95% interval for share (proportion scale)."),
    ("wilson_hi", "Upper bound of the Wilson score 95% interval for share (proportion scale)."),
    ("width_pp", "(wilson_hi \u2212 wilson_lo) \u00d7 100 in percentage points."),
    ("sparse_lt5", "True when x < 5 (reporting rule R2 flag, reported for completeness only)."),
    ("low_count_year", "True when the fatal 13-category sum is below 20 (reporting rule R3 flag); False for D_GE4 rows."),
]
for name, desc in cb21:
    comb.append(f"| {name} | {desc} |")
comb.append("")
comb.append("---")
comb.append("")

# Table S22 section
comb.append("## Table S22. Within-country-year FAT minus D_GE4 paired differences with Newcombe 95% intervals, 2014 and 2024 (1,118 rows)")
comb.append("")
comb.append(
    "**Note.** Table S22 reports the within-country-year difference between the fatal share and the non-fatal "
    "(D_GE4) share for the same category (percentage points) with the Newcombe method 10 hybrid score 95% "
    "interval, which combines the two Wilson intervals of the severity-specific shares and treats them as "
    "proportions on the same 13-category sum denominator. The interval is a descriptive approximation and "
    "ignores within-category dependence across the 13 categories; it does not cover reporting coverage or "
    "classification error. `sample` distinguishes the primary complete-pair sample (complete_pair: both "
    "severity categories met the restricted main-sample criteria) from the full valid pair sensitivity "
    "sample (full_valid_pair). Rows cover 2014 complete pairs (17 countries, 221 rows), 2014 full valid "
    "pairs (26 countries, 338 rows), 2024 complete pairs (15 countries, 195 rows) and 2024 full valid pairs "
    "(28 countries, 364 rows), 1,118 rows in total. Machine-readable UTF-8 CSV: "
    "Table_S22_country_paired_diff_newcombe_2014_2024.csv (1,118 rows, 23 columns). Source: Eurostat ESAW "
    "hsw_ph3_02, extracted 2026-12-24. Derivation script: upgrade_U2_uncertainty.py, results in "
    "upgrade_U2_uncertainty.json."
)
comb.append("")
comb.append("**Panel A. Rows and countries by year and sample**")
comb.append("")
comb.append("| Year | Sample | Countries | Rows | Rows with CI excluding zero |")
comb.append("|---|---|---:|---:|---:|")
for yr in (2014, 2024):
    for smp in ("complete_pair", "full_valid_pair"):
        sub = S22[(S22.year == yr) & (S22["sample"] == smp)]
        comb.append(f"| {yr} | {smp} | {sub.geo.nunique()} | {len(sub)} | {int(sub.ci_excludes_zero.sum())} |")
comb.append(f"| 2014\u20132024 | both | {S22.geo.nunique()} (overall) | {len(S22):,} | {ci(S22.ci_excludes_zero.sum())} |")
comb.append("")
comb.append("**Panel B. Primary complete-pair sample, six leading categories: median difference, direction counts and interval width**")
comb.append("")
comb.append("| Year | Category | n pairs | Median difference (pp) | Countries higher / lower / equal | CI excludes zero positive / negative | Median CI width (pp) |")
comb.append("|---|---|---:|---:|---|---|---:|")
for yr, key in ((2024, "paired_focus_2024"), (2014, "paired_focus_2014")):
    for cat in FOCUS:
        r = U2[key][cat]
        comb.append(f"| {yr} | {LABEL[cat]} ({cat}) | {r['n_pairs']} | {u(r['median_diff_pp'], 2, plus=True)} | "
                    f"{r['n_pos']} / {r['n_neg']} / {r['n_zero']} | "
                    f"{r['n_ci_excl0_pos']} / {r['n_ci_excl0_neg']} | {r['median_ci_width_pp']:.2f} |")
comb.append("")
comb.append("**Panel C. Column codebook**")
comb.append("")
comb.append("| Column | Definition |")
comb.append("|---|---|")
cb22 = [
    ("year", "Reference year (2014 or 2024)."),
    ("sample", "complete_pair = primary complete-pair sample; full_valid_pair = full valid pair sensitivity sample."),
    ("geo", "Eurostat two-letter country code."),
    ("category", "Working-environment category code."),
    ("n_ge4", "13-category sum denominator for D_GE4 in the country-year."),
    ("x_ge4", "Number of D_GE4 accidents in the category."),
    ("share_ge4_pct", "D_GE4 category share, percentage of the 13-category sum."),
    ("wilson_ge4_lo_pct, wilson_ge4_hi_pct", "Wilson score 95% interval for the D_GE4 share (percentage points)."),
    ("n_fat", "13-category sum denominator for FAT in the country-year."),
    ("x_fat", "Number of FAT accidents in the category."),
    ("share_fat_pct", "FAT category share, percentage of the 13-category sum."),
    ("wilson_fat_lo_pct, wilson_fat_hi_pct", "Wilson score 95% interval for the FAT share (percentage points)."),
    ("diff_pp", "share_fat_pct minus share_ge4_pct in percentage points."),
    ("newcombe_lo_pp, newcombe_hi_pp", "Newcombe method 10 hybrid score 95% interval for diff_pp (percentage points)."),
    ("newcombe_width_pp", "newcombe_hi_pp minus newcombe_lo_pp in percentage points."),
    ("ci_excludes_zero", "True when the Newcombe interval excludes zero."),
    ("ci_excludes_zero_pos", "True when the interval lies entirely above zero."),
    ("ci_excludes_zero_neg", "True when the interval lies entirely below zero."),
    ("sparse_fat_lt5", "True when x_fat < 5 (reporting rule R2 flag)."),
    ("low_count_fat_year", "True when the fatal 13-category sum is below 20 (reporting rule R3 flag)."),
]
for name, desc in cb22:
    comb.append(f"| {name} | {desc} |")
comb.append("")
comb.append("---")
comb.append("")

# Table S23 section
s23_summary = U3["A_threshold_grid"]["summary"]
comb.append("## Table S23. Coverage threshold grid: 30 settings per year for 2014 and 2024 (60 rows)")
comb.append("")
comb.append(
    "**Note.** Table S23 reports a coverage threshold grid that crosses six no-information share limits "
    "(ninfo_cut = 0.05, 0.10, 0.15, 0.20, 0.25 and 0.30) with five minimum fatal 13-category sum thresholds "
    "(fat_min = 10, 15, 20, 25 and 30), giving 30 settings per year and 60 rows in total. The grid is a "
    "post hoc robustness check and is not interpreted as 30 inferential tests. `pair_PUB_pp`, "
    "`pair_CON_pp` and `pair_IND_pp` are the median within-country-year fatal minus non-fatal paired "
    "differences in percentage points under each setting, and `pair_*_p` are the corresponding two-sided "
    "Wilcoxon signed-rank p values. `spearman_vs_baseline_*` is the Spearman rank correlation of the 13 "
    "category medians under the setting with the baseline restricted main sample of the same year, and "
    "`spearman_vs_eu27_*` is the Spearman rank correlation with the same-extraction 2024 EU27 aggregate "
    "(Supplementary Table S17). Across all 30 settings in both years the three primary paired differences "
    "kept their sign and Wilcoxon p < 0.05 in 30 of 30 settings. Machine-readable UTF-8 CSV: "
    "Table_S23_threshold_grid_2014_2024.csv (60 rows, 28 columns). Source: Eurostat ESAW hsw_ph3_02, "
    "extracted 2026-12-24. Derivation script: upgrade_U3_robustness.py, results in upgrade_U3_robustness.json."
)
comb.append("")
comb.append("**Panel A. Sample-size and effect ranges across the 30 settings**")
comb.append("")
comb.append("| Year | n D_GE4 | n FAT | n pairs | P1 PUB median range (pp) | P2 CON median range (pp) | P3 IND median range (pp) | Wilcoxon p < 0.05 (settings per outcome) | Spearman vs baseline D_GE4 | Spearman vs baseline FAT | Spearman vs EU27 D_GE4 | Spearman vs EU27 FAT |")
comb.append("|---|---|---|---:|---|---|---:|---|---|---|---|")
for yr in (2014, 2024):
    sub = S23[S23.year == yr]
    ex = s23_summary[str(yr)]
    p1 = ex["pair_median_pp_range"]["PUB"]
    p2 = ex["pair_median_pp_range"]["CON"]
    p3 = ex["pair_median_pp_range"]["IND"]
    sig_counts = [int((sub[f"pair_{c}_p"] < 0.05).sum()) for c in ("PUB", "CON", "IND")]
    sig_label = f"{sig_counts[0]} / {sig_counts[1]} / {sig_counts[2]} of 30" if len(set(sig_counts)) > 1 else f"{sig_counts[0]} of 30 each"
    sb = ex["spearman_vs_baseline_range"]
    se = ex["spearman_vs_eu27_2024_range"]
    comb.append(
        f"| {yr} | {ex['n_ge4_range'][0]}\u2013{ex['n_ge4_range'][1]} | {ex['n_fat_range'][0]}\u2013{ex['n_fat_range'][1]} | "
        f"{ex['n_pair_range'][0]}\u2013{ex['n_pair_range'][1]} | "
        f"{u(p1[0], 2, plus=True)} to {u(p1[1], 2, plus=True)} | "
        f"{u(p2[0], 2, plus=True)} to {u(p2[1], 2, plus=True)} | "
        f"{u(p3[0], 2, plus=True)} to {u(p3[1], 2, plus=True)} | {sig_label} | "
        f"{u(sb['D_GE4'][0], 4)}\u2013{u(sb['D_GE4'][1], 4)} | {u(sb['FAT'][0], 4)}\u2013{u(sb['FAT'][1], 4)} | "
        f"{u(se['D_GE4'][0], 4)}\u2013{u(se['D_GE4'][1], 4)} | {u(se['FAT'][0], 4)}\u2013{u(se['FAT'][1], 4)} |"
    )
comb.append("")
comb.append("**Panel B. Column codebook**")
comb.append("")
comb.append("| Column | Definition |")
comb.append("|---|---|")
cb23 = [
    ("year", "Reference year (2014 or 2024)."),
    ("ninfo_cut", "Maximum no-information share threshold (0.05 to 0.30 in steps of 0.05)."),
    ("fat_min", "Minimum fatal 13-category sum threshold (10 to 30 in steps of 5)."),
    ("n_ge4, n_fat, n_pair", "Number of countries in the restricted main sample for D_GE4 and FAT and number of complete pairs under the setting."),
    ("median_ge4_IND_pp, median_ge4_SERV_pp, median_ge4_PUB_pp, median_ge4_CON_pp, median_ge4_HLTH_pp, median_ge4_AGR_pp", "Country median D_GE4 share (percentage points) for the six leading categories under the setting."),
    ("median_fat_PUB_pp, median_fat_CON_pp, median_fat_IND_pp, median_fat_AGR_pp, median_fat_SERV_pp, median_fat_HLTH_pp", "Country median FAT share (percentage points) for the six leading categories under the setting."),
    ("pair_PUB_pp, pair_CON_pp, pair_IND_pp", "Median within-country-year FAT minus D_GE4 paired difference (percentage points) for the three primary outcomes."),
    ("pair_PUB_p, pair_CON_p, pair_IND_p", "Two-sided Wilcoxon signed-rank p value for the paired difference."),
    ("spearman_vs_baseline_ge4, spearman_vs_baseline_fat", "Spearman rank correlation of the 13 category medians with the baseline restricted main sample of the same year."),
    ("spearman_vs_eu27_ge4, spearman_vs_eu27_fat", "Spearman rank correlation of the 13 category medians with the same-extraction 2024 EU27 aggregate."),
]
for name, desc in cb23:
    comb.append(f"| {name} | {desc} |")
comb.append("")
comb.append("---")
comb.append("")

# Table S24 section
s24_agg = S24.groupby(["block", "year_or_period"]).agg(
    rows=("category", "size"), max_shift=("max_abs_shift_pp", "max"), signs=("sign_preserved", "sum"))
comb.append("## Table S24. Leave-one-country-out sensitivity analysis (104 rows)")
comb.append("")
comb.append(
    "**Note.** Table S24 reports how country-level summary estimates change when each country is excluded in "
    "turn. Blocks cover 2014 and 2024 composition medians for D_GE4 and FAT (composition_D_GE4, "
    "composition_FAT), 2014 and 2024 within-country-year paired differences (paired_FAT_minus_GE4), and the "
    "2014 to 2024 paired change panels for D_GE4 and FAT (change_2014_2024_D_GE4, change_2014_2024_FAT). "
    "`baseline_pp` is the estimate before exclusion (percentage points), `loo_min_pp` and `loo_max_pp` are "
    "the minimum and maximum leave-one-out estimates, `max_abs_shift_pp` is the largest absolute shift from "
    "the baseline and `influential_unit` is the country producing that shift. `sign_preserved` is True when "
    "all leave-one-out estimates keep the baseline sign (categories with a zero baseline are flagged False "
    "where a leave-one-out estimate is non-zero). Leave-one-country-out is a post hoc influence check. "
    "Machine-readable UTF-8 CSV: Table_S24_leave_one_country_out_2014_2024.csv (104 rows, 10 columns). "
    "Source: Eurostat ESAW hsw_ph3_02, extracted 2026-12-24. Derivation script: upgrade_U3_robustness.py, "
    "results in upgrade_U3_robustness.json."
)
comb.append("")
comb.append("**Panel A. Rows, maximum absolute shift and sign preservation by block**")
comb.append("")
comb.append("| Block | Period | Rows | Max absolute shift (pp) | Rows with sign preserved |")
comb.append("|---|---|---:|---:|---:|")
block_order = [
    ("composition_D_GE4", "2014"), ("composition_D_GE4", "2024"),
    ("composition_FAT", "2014"), ("composition_FAT", "2024"),
    ("paired_FAT_minus_GE4", "2014"), ("paired_FAT_minus_GE4", "2024"),
    ("change_2014_2024_D_GE4", "2014-2024"), ("change_2014_2024_FAT", "2014-2024"),
]
for blk_name, per in block_order:
    r = s24_agg.loc[(blk_name, per)]
    comb.append(f"| {blk_name} | {per} | {int(r['rows'])} | {r['max_shift']:.2f} | {int(r['signs'])} |")
comb.append("")
comb.append(
    "Across the 26 paired-difference rows in 2024 the largest absolute shift was 1.20 points (AGR, excluding "
    "AT). Among the three primary outcomes P1 to P3 the largest shifts were 0.81 points (CON, excluding BG) "
    "in 2024 and 1.11 points (IND, excluding BG) in 2014. The 2014 to 2024 paired changes S2 and S3 crossed "
    "zero after excluding single countries: S2 ranged from \u22120.53 to +0.02 points (excluding AT) and S3 "
    "from \u22120.54 to +0.85 points (excluding AT)."
)
comb.append("")
comb.append("**Panel B. Column codebook**")
comb.append("")
comb.append("| Column | Definition |")
comb.append("|---|---|")
cb24 = [
    ("block", "Analysis block: composition_D_GE4, composition_FAT, paired_FAT_minus_GE4, change_2014_2024_D_GE4 or change_2014_2024_FAT."),
    ("year_or_period", "Reference year (2014 or 2024) or change period (2014-2024)."),
    ("category", "Working-environment category code."),
    ("n_units", "Number of countries entering the leave-one-out analysis for that block."),
    ("baseline_pp", "Baseline estimate (percentage points or share percentage) before excluding any country."),
    ("loo_min_pp", "Minimum leave-one-out estimate."),
    ("loo_max_pp", "Maximum leave-one-out estimate."),
    ("max_abs_shift_pp", "Maximum absolute shift from baseline across leave-one-out estimates."),
    ("influential_unit", "Country whose exclusion produces the maximum absolute shift."),
    ("sign_preserved", "True when all leave-one-out estimates keep the baseline sign."),
]
for name, desc in cb24:
    comb.append(f"| {name} | {desc} |")
comb.append("")
comb.append("---")
comb.append("")

# Table S25 section
comb.append("## Table S25. Benjamini\u2013Hochberg, Holm and Bonferroni adjustments for the four 13-category test families (52 rows)")
comb.append("")
comb.append(
    "**Note.** Table S25 reports raw p values and multiplicity-adjusted values for the four 13-category test "
    "families: 2024 within-country-year paired differences (paired_2024, n = 15 complete pairs), 2014 paired "
    "differences (paired_2014, n = 17), 2014 to 2024 D_GE4 paired changes (change_D_GE4, n = 22) and 2014 to "
    "2024 FAT paired changes (change_FAT, n = 13). `raw_p` is the two-sided Wilcoxon signed-rank p value, "
    "`bh_q` is the Benjamini\u2013Hochberg value within the 13 categories (identical to `bh_q_stored` to "
    "0.0002 in the frozen recheck), `holm_p` is the Holm step-down adjusted p value and `bonferroni_p` is "
    "the Bonferroni adjusted p value. `*_sig_05` flags the adjusted p or q below 0.05. Machine-readable "
    "UTF-8 CSV: Table_S25_bh_holm_adjustment_2014_2024.csv (52 rows, 14 columns). Source: Eurostat ESAW "
    "hsw_ph3_02, extracted 2026-12-24. Derivation script: upgrade_U3_robustness.py, results in "
    "upgrade_U3_robustness.json."
)
comb.append("")
comb.append("**Panel A. Significant categories by family and procedure**")
comb.append("")
comb.append("| Family | n units | Tests | Raw p < 0.05 | BH q < 0.05 | Holm p < 0.05 | Bonferroni p < 0.05 |")
comb.append("|---|---:|---:|---:|---:|---:|---:|")
fam_labels = [
    ("paired_2024", "2024 paired difference (n = 15)"),
    ("paired_2014", "2014 paired difference (n = 17)"),
    ("change_D_GE4", "2014\u20132024 change, D_GE4 (n = 22)"),
    ("change_FAT", "2014\u20132024 change, FAT (n = 13)"),
]
for fam, label in fam_labels:
    r = f25.loc[fam]
    comb.append(f"| {label} | {int(r['n_units'])} | {int(r['n_tests'])} | {int(r['raw'])} | {int(r['bh'])} | "
                f"{int(r['holm'])} | {int(r['bonf'])} |")
comb.append("")
comb.append(
    "P1 (PUB), P2 (CON) and P3 (IND) remained significant under all four procedures in both paired "
    "families. No change category was significant after correction in either change family (D_GE4 changes: "
    "3 raw, 0 after correction; FAT changes: 0 raw)."
)
comb.append("")
comb.append("**Panel B. Column codebook**")
comb.append("")
comb.append("| Column | Definition |")
comb.append("|---|---|")
cb25 = [
    ("family", "Test family: paired_2024, paired_2014, change_D_GE4 or change_FAT."),
    ("label", "Description of the test family."),
    ("category", "Working-environment category code."),
    ("n_units", "Number of countries (complete pairs or change-panel units) in the family."),
    ("n_tests", "Number of categories in the family (13)."),
    ("raw_p", "Two-sided Wilcoxon signed-rank p value."),
    ("bh_q", "Benjamini\u2013Hochberg adjusted q value within the 13 categories."),
    ("bh_q_stored", "Benjamini\u2013Hochberg q value stored in the frozen analysis file (recheck value, maximum difference at most 0.0002)."),
    ("holm_p", "Holm step-down adjusted p value."),
    ("bonferroni_p", "Bonferroni adjusted p value."),
    ("raw_sig_05, bh_sig_05, holm_sig_05, bonf_sig_05", "True when the corresponding p value or q value is below 0.05."),
]
for name, desc in cb25:
    comb.append(f"| {name} | {desc} |")
comb.append("")
comb.append("---")
comb.append("")

# Manifest table
comb.append("## Machine-readable files for Tables S21 to S25")
comb.append("")
comb.append("| Table | File | Rows | Columns | SHA-256 (prefix) |")
comb.append("|---|---|---:|---:|---|")
for tbl, path, df in (
    ("S21", S21_PATH, S21),
    ("S22", S22_PATH, S22),
    ("S23", S23_PATH, S23),
    ("S24", S24_PATH, S24),
    ("S25", S25_PATH, S25),
):
    comb.append(f"| {tbl} | {path.name} | {len(df)} | {df.shape[1]} | {sha256(path)[:16]} |")
comb.append("")
comb.append(
    "Tables S20 (this document) and S21 to S25 are part of the supplementary material cited in the "
    "manuscript. Table S20 has no separate machine-readable CSV and is reproduced in full from the values "
    "in upgrade_U1_external_validation.json and the F_external block of upgrade_U3_robustness.json."
)
COMBINED_TEXT = "\n".join(comb) + "\n"

# ----------------------------------------------------------------------------------
# 4. Write outputs, run final checks and save result JSON
# ----------------------------------------------------------------------------------
S20_OUT.write_text(S20_TEXT, encoding="utf-8", newline="\n")
COMBINED_OUT.write_text(COMBINED_TEXT, encoding="utf-8", newline="\n")

for name, path in (("s20", S20_OUT), ("combined", COMBINED_OUT)):
    t = path.read_text(encoding="utf-8")
    chk(f"{name}_no_todo", not any(x in t for x in ("TODO", "TBD", "FIXME", "???")))
    chk(f"{name}_no_double_em_dash", "——" not in t)
    chk(f"{name}_no_fullwidth_semicolon", "；" not in t)
    chk(f"{name}_nonempty", len(t) > 2000, len(t))
    chk(f"{name}_has_S20", "Table S20" in t)
chk("combined_has_S25", "Table S25" in COMBINED_TEXT)
chk("s20_is_table_S20_only", COMBINED_TEXT.count("Table S20") >= 2 and S20_TEXT.count("Table S20") >= 1)

chk("combined_mentions_1404", "1,404 rows" in COMBINED_TEXT)
chk("combined_mentions_1118", "1,118 rows" in COMBINED_TEXT)
chk("combined_mentions_60", "60 rows" in COMBINED_TEXT)
chk("combined_mentions_104", "104 rows" in COMBINED_TEXT)
chk("combined_mentions_52", "52 rows" in COMBINED_TEXT)
chk("s20_mentions_19_published", "19 published percentages" in S20_TEXT)
chk("s20_mentions_0.000000", "0.000000" in S20_TEXT)
chk("combined_s24_names_1.20_and_0.81",
    "1.20 points (AGR" in COMBINED_TEXT and "0.81 points (CON" in COMBINED_TEXT)

failed = [c for c in CHECKS if not c["ok"]]
result = {
    "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "script": str(Path(__file__).resolve()),
    "inputs": {
        "upgrade_U1_external_validation.json": sha256(U1_PATH),
        "upgrade_U2_uncertainty.json": sha256(U2_PATH),
        "upgrade_U3_robustness.json": sha256(U3_PATH),
        S21_PATH.name: sha256(S21_PATH),
        S22_PATH.name: sha256(S22_PATH),
        S23_PATH.name: sha256(S23_PATH),
        S24_PATH.name: sha256(S24_PATH),
        S25_PATH.name: sha256(S25_PATH),
    },
    "outputs": {
        S20_OUT.name: {"sha256": sha256(S20_OUT), "bytes": S20_OUT.stat().st_size,
                        "chars": len(S20_TEXT), "lines": len(S20_TEXT.splitlines())},
        COMBINED_OUT.name: {"sha256": sha256(COMBINED_OUT), "bytes": COMBINED_OUT.stat().st_size,
                             "chars": len(COMBINED_TEXT), "lines": len(COMBINED_TEXT.splitlines())},
    },
    "table_rows": {"S21": len(S21), "S22": len(S22), "S23": len(S23), "S24": len(S24), "S25": len(S25)},
    "checks_total": len(CHECKS),
    "checks_failed": len(failed),
    "failed": failed,
    "checks": CHECKS,
    "v1_wording_note": (
        "The v1 manuscript sentence on leave-one-country-out paired differences (0.81 and 1.11 points) "
        "matches the maximum shift among the three primary outcomes P1 to P3. Across all 13 paired-difference "
        "categories the 2024 maximum is 1.20 points (AGR); this should be qualified or updated during the v1 "
        "number reconciliation step."
    ),
}
RESULT_OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")

print("checks_total:", len(CHECKS), "checks_failed:", len(failed))
for f in failed:
    print("FAILED:", f)
print("S20:", S20_OUT.stat().st_size, "bytes, sha256", sha256(S20_OUT)[:16])
print("COMBINED:", COMBINED_OUT.stat().st_size, "bytes, sha256", sha256(COMBINED_OUT)[:16])
raise SystemExit(1 if failed else 0)

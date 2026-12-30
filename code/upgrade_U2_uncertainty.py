# -*- coding: utf-8 -*-
"""退稿处理车道 R-03 · 内容升级 U2：不确定性量化（JOSE 改投）。

只读输入（不联网、不改原始数据与既有稿件）：
  1) 阶段2 面板 wrkenv_panel.csv（341 行，13 类作业环境，2014-2024，31 国）
  2) 阶段2 冻结结果 results_main_restricted_v09.json（受限主样本构成与配对差、bootstrap CI）
  3) 阶段2 冻结结果 results_stage2.json（全有效样本敏感性结果）
  4) 阶段3 Table_S10_country_level_all13_2024.csv（2024 年全有效样本 13 类 Wilson 区间的既有表）

本脚本新增与核验：
  A. 国家层份额 Wilson 95% 区间：2014 与 2024、D_GE4 与 FAT、全 13 类、全有效样本与受限主样本；
     并与既有 2024 Table S10 逐行复算核对（728 行）。
  B. 同国同年 FAT 减 D_GE4 差的 Newcombe 混合得分 95% 区间（method 10）：2014 与 2024 complete pairs
     与全有效配对，13 类逐国；汇总方向与区间是否排除 0。
  C. 小计数行区间与抑制规则：按计数分层的 Wilson 宽度、FAT 低计数国家年清单、
     2024 年 40% 阈值与 Wilson 下限的既有陈述复核。
  D. bootstrap 区间复算核验与随机种子稳定性检查（同一设计 alt seeds）。

输出：
  upgrade_U2_uncertainty.json
  Table_S21_country_level_wilson_2014_2024.csv
  Table_S22_country_paired_diff_newcombe_2014_2024.csv
"""
import csv
import hashlib
import json
import math
import random
import statistics as st
from collections import defaultdict
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-Eurostat作业环境"
S3 = BASE / "阶段3-Eurostat作业环境"
PANEL = S2 / "wrkenv_panel.csv"
R09 = S2 / "results_main_restricted_v09.json"
R_STAGE2 = S2 / "results_stage2.json"
S10 = S3 / "Table_S10_country_level_all13_2024.csv"
OUT_JSON = S3 / "upgrade_U2_uncertainty.json"
OUT_S21 = S3 / "Table_S21_country_level_wilson_2014_2024.csv"
OUT_S22 = S3 / "Table_S22_country_paired_diff_newcombe_2014_2024.csv"

Z = 1.959963984540054
SEED = 20261224
B = 2000

CATS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT",
        "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
SHORT = {"IND": "ind", "CON": "con", "AGR": "agr", "SERV": "serv", "HLTH": "hlth",
         "PUB": "pub", "HOM_IN": "homin", "SPRT": "sprt", "AIR": "air",
         "UNDGRD": "undgrd", "WTR": "wtr", "HPR": "hpr", "OTH": "oth"}
FOCUS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB"]
SEV_TAG = {"D_GE4": "ge4", "FAT": "fat"}
NAME = {
    "IND": "Industrial premises", "CON": "Construction sites",
    "AGR": "Agricultural, forestry and fishery areas",
    "SERV": "Commercial services and office areas",
    "HLTH": "Health and medical facilities", "PUB": "Public areas",
    "HOM_IN": "Residential areas", "SPRT": "Sports facilities",
    "AIR": "Air or high altitude", "UNDGRD": "Underground locations",
    "WTR": "Water-related locations", "HPR": "High-pressure environments",
    "OTH": "Other locations n.e.c.",
}

checks = []


def check(name, cond, got=None, expected=None):
    rec = {"name": name, "pass": bool(cond), "got": got, "expected": expected}
    checks.append(rec)
    if not cond:
        print("FAIL:", name, got, expected)
    return bool(cond)


def sha256(path):
    h = hashlib.sha256(path.read_bytes()).hexdigest()
    return {"sha256": h, "sha256_16": h[:16], "bytes": path.stat().st_size}


def r6(x):
    return None if x is None else round(x, 6)


def r4(x):
    return None if x is None else round(x, 4)


def wilson(x, n, z=Z):
    if n <= 0:
        return None, None
    p = x / n
    z2 = z * z
    den = 1.0 + z2 / n
    center = (p + z2 / (2.0 * n)) / den
    half = z * math.sqrt(p * (1.0 - p) / n + z2 / (4.0 * n * n)) / den
    return max(0.0, center - half), min(1.0, center + half)


def newcombe_diff(x1, n1, x2, n2, z=Z):
    """Newcombe (1998) method 10 hybrid score interval for p1 - p2.

    p1 = x1/n1 (FAT), p2 = x2/n2 (D_GE4).
    """
    if n1 <= 0 or n2 <= 0:
        return None, None, None
    p1, p2 = x1 / n1, x2 / n2
    l1, u1 = wilson(x1, n1, z)
    l2, u2 = wilson(x2, n2, z)
    d = p1 - p2
    lo = d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2)
    hi = d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)
    return max(-1.0, lo), min(1.0, hi), d


def pctl(sv, p):
    sv = sorted(sv)
    return sv[int(p * (len(sv) - 1))]


def cluster_boot_median(groups, cats, seed=SEED, Bn=B):
    """Replicate stage2 cluster bootstrap (country resampling) exactly."""
    countries = sorted(groups)
    n = len(countries)
    out = {c: [] for c in cats}
    rng = random.Random(seed)
    for _ in range(Bn):
        pick = [countries[rng.randrange(n)] for _ in range(n)]
        for c in cats:
            vals = [groups[g][c] for g in pick if groups[g].get(c) is not None]
            out[c].append(st.median(vals) if vals else 0.0)
    return {c: (pctl(out[c], 0.025), pctl(out[c], 0.975)) for c in cats}


def load_panel():
    ints = {"year", "flag_b_pair", "main_ge4", "main_fat", "clean_ge4", "clean_fat",
            "complete_pair", "fat_ge20", "fat_ge10", "valid_ge4", "valid_fat",
            "flag_b_ge4", "flag_u_ge4", "flag_e_ge4", "flag_b_fat", "flag_u_fat", "flag_e_fat"}
    rows = []
    with open(PANEL, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            rr = {}
            for k, v in r.items():
                if k == "geo":
                    rr[k] = v
                elif k in ints:
                    rr[k] = int(float(v))
                else:
                    rr[k] = None if v in ("", None) else float(v)
            rows.append(rr)
    return rows


def main():
    rows = load_panel()
    r09 = json.loads(R09.read_text(encoding="utf-8"))
    r_s2 = json.loads(R_STAGE2.read_text(encoding="utf-8"))

    by_geo_year = {(r["geo"], r["year"]): r for r in rows}
    check("panel rows == 341", len(rows) == 341, len(rows), 341)
    check("countries == 31", len({r["geo"] for r in rows}) == 31, len({r["geo"] for r in rows}), 31)
    for sev, vf in (("D_GE4", "valid_ge4"), ("FAT", "valid_fat")):
        check(f"valid_{sev} == 298", sum(r[vf] for r in rows) == 298, sum(r[vf] for r in rows), 298)

    # ---------- sample sizes ----------
    def sample_flags(year):
        rs = [r for r in rows if r["year"] == year]
        return {
            "valid_D_GE4": sorted(r["geo"] for r in rs if r["valid_ge4"] == 1),
            "valid_FAT": sorted(r["geo"] for r in rs if r["valid_fat"] == 1),
            "clean_ge4": sorted(r["geo"] for r in rs if r["clean_ge4"] == 1),
            "clean_fat": sorted(r["geo"] for r in rs if r["clean_fat"] == 1),
            "complete_pair": sorted(r["geo"] for r in rs if r["complete_pair"] == 1),
            "fat_ge20": sorted(r["geo"] for r in rs if r["fat_ge20"] == 1),
        }

    sf = {yr: sample_flags(yr) for yr in (2014, 2024)}
    check("2024 valid D_GE4 = 28", len(sf[2024]["valid_D_GE4"]) == 28, len(sf[2024]["valid_D_GE4"]), 28)
    check("2024 valid FAT = 28", len(sf[2024]["valid_FAT"]) == 28, len(sf[2024]["valid_FAT"]), 28)
    check("2024 clean_ge4 = 25", len(sf[2024]["clean_ge4"]) == 25, len(sf[2024]["clean_ge4"]), 25)
    check("2024 clean_fat = 17", len(sf[2024]["clean_fat"]) == 17, len(sf[2024]["clean_fat"]), 17)
    check("2024 complete_pair = 15", len(sf[2024]["complete_pair"]) == 15, len(sf[2024]["complete_pair"]), 15)
    check("2014 valid = 26", len(sf[2014]["valid_D_GE4"]) == 26 and len(sf[2014]["valid_FAT"]) == 26,
          (len(sf[2014]["valid_D_GE4"]), len(sf[2014]["valid_FAT"])), (26, 26))
    check("2014 clean_ge4 = 23", len(sf[2014]["clean_ge4"]) == 23, len(sf[2014]["clean_ge4"]), 23)
    check("2014 clean_fat = 17", len(sf[2014]["clean_fat"]) == 17, len(sf[2014]["clean_fat"]), 17)
    check("2014 complete_pair = 17", len(sf[2014]["complete_pair"]) == 17, len(sf[2014]["complete_pair"]), 17)

    # ---------- A. country-level Wilson intervals, 2014 & 2024 ----------
    rows21 = []
    s10_index = {}
    if S10.exists():
        with open(S10, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                s10_index[(r["severity"], r["geo"], r["category"])] = r

    s10_cmp = {"rows": 0, "mismatch_x": 0, "mismatch_n": 0, "max_abs_share": 0.0,
               "max_abs_lo": 0.0, "max_abs_hi": 0.0}
    share_identity_max = 0.0
    wilson_contains = 0
    for year in (2014, 2024):
        rs = [r for r in rows if r["year"] == year]
        for sev in ("D_GE4", "FAT"):
            tag = SEV_TAG[sev]
            vf = "valid_ge4" if sev == "D_GE4" else "valid_fat"
            cf = "clean_ge4" if sev == "D_GE4" else "clean_fat"
            for r in sorted([x for x in rs if x[vf] == 1], key=lambda z: z["geo"]):
                n = int(r[f"sum13_{tag}"])
                for c in CATS:
                    x = int(r[f"n_{SHORT[c]}_{tag}"])
                    panel_share = r[f"src_{SHORT[c]}_{tag}"]
                    share = x / n
                    # panel src_* is stored rounded to 6 decimals; exact share is x/n
                    share_identity_max = max(share_identity_max, abs(panel_share - share))
                    if abs(panel_share - share) > 1e-6:
                        check(f"panel share=x/n {year} {sev} {r['geo']} {c}", False,
                              panel_share, share)
                    lo, hi = wilson(x, n)
                    if lo <= share + 1e-12 and share <= hi + 1e-12:
                        wilson_contains += 1
                    else:
                        check(f"wilson contains share {year} {sev} {r['geo']} {c}", False,
                              (lo, hi), share)
                    rec = {
                        "year": year, "severity": sev, "geo": r["geo"], "category": c,
                        "in_restricted_main": bool(r[cf] == 1),
                        "n_sum13": n, "x": x,
                        "share": round(share, 10),
                        "wilson_lo": round(lo, 10), "wilson_hi": round(hi, 10),
                        "width_pp": round((hi - lo) * 100, 4),
                        "sparse_lt5": bool(x < 5),
                        "low_count_year": bool(sev == "FAT" and n < 20),
                    }
                    rows21.append(rec)
                    if year == 2024:
                        ref = s10_index.get((sev, r["geo"], c))
                        if ref is not None:
                            s10_cmp["rows"] += 1
                            if int(float(ref["x"])) != x:
                                s10_cmp["mismatch_x"] += 1
                            if int(float(ref["n"])) != n:
                                s10_cmp["mismatch_n"] += 1
                            s10_cmp["max_abs_share"] = max(s10_cmp["max_abs_share"],
                                                           abs(float(ref["share"]) - share))
                            s10_cmp["max_abs_lo"] = max(s10_cmp["max_abs_lo"],
                                                        abs(float(ref["wilson_lo"]) - lo))
                            s10_cmp["max_abs_hi"] = max(s10_cmp["max_abs_hi"],
                                                        abs(float(ref["wilson_hi"]) - hi))

    check("Table S21 rows == 1404", len(rows21) == 1404, len(rows21), 1404)
    check("panel share rounding <= 1e-6", share_identity_max <= 1e-6, share_identity_max, 1e-6)
    check("Wilson contains share all cells", wilson_contains == len(rows21), wilson_contains, len(rows21))
    check("Table S10 rows compared == 728", s10_cmp["rows"] == 728, s10_cmp["rows"], 728)
    check("Table S10 mismatch x == 0", s10_cmp["mismatch_x"] == 0, s10_cmp["mismatch_x"], 0)
    check("Table S10 mismatch n == 0", s10_cmp["mismatch_n"] == 0, s10_cmp["mismatch_n"], 0)
    check("Table S10 max share diff < 1e-9", s10_cmp["max_abs_share"] < 1e-9, s10_cmp["max_abs_share"], 1e-9)
    check("Table S10 max wilson_lo diff < 1e-9", s10_cmp["max_abs_lo"] < 1e-9, s10_cmp["max_abs_lo"], 1e-9)
    check("Table S10 max wilson_hi diff < 1e-9", s10_cmp["max_abs_hi"] < 1e-9, s10_cmp["max_abs_hi"], 1e-9)

    # summary by year/severity/sample
    def summarize_wilson(sel):
        out = {}
        for c in CATS:
            ws = [r["width_pp"] for r in sel if r["category"] == c]
            out[c] = {
                "n": len(ws),
                "n_sparse_lt5": sum(1 for r in sel if r["category"] == c and r["sparse_lt5"]),
                "median_width_pp": round(st.median(ws), 2) if ws else None,
                "min_width_pp": round(min(ws), 2) if ws else None,
                "max_width_pp": round(max(ws), 2) if ws else None,
            }
        return out

    def summarize_wilson_focus(sel):
        out = {}
        for c in FOCUS:
            ws = [r["width_pp"] for r in sel if r["category"] == c]
            out[c] = {
                "n": len(ws),
                "n_sparse_lt5": sum(1 for r in sel if r["category"] == c and r["sparse_lt5"]),
                "median_width_pp": round(st.median(ws), 2) if ws else None,
                "min_width_pp": round(min(ws), 2) if ws else None,
                "max_width_pp": round(max(ws), 2) if ws else None,
            }
        return out

    wl_summary = {}
    for year in (2014, 2024):
        wl_summary[str(year)] = {}
        for sev in ("D_GE4", "FAT"):
            sel_valid = [r for r in rows21 if r["year"] == year and r["severity"] == sev]
            sel_rest = [r for r in sel_valid if r["in_restricted_main"]]
            wl_summary[str(year)][sev] = {
                "restricted_main": {
                    "n_countries": len({r["geo"] for r in sel_rest}),
                    "n_cells": len(sel_rest),
                    "n_sparse_lt5_cells": sum(1 for r in sel_rest if r["sparse_lt5"]),
                    "focus": summarize_wilson_focus(sel_rest),
                    "all_categories": summarize_wilson(sel_rest),
                },
                "full_valid": {
                    "n_countries": len({r["geo"] for r in sel_valid}),
                    "n_cells": len(sel_valid),
                    "n_sparse_lt5_cells": sum(1 for r in sel_valid if r["sparse_lt5"]),
                    "focus": summarize_wilson_focus(sel_valid),
                    "all_categories": summarize_wilson(sel_valid),
                },
            }

    # ---------- B. paired difference Newcombe intervals ----------
    rows22 = []
    newcombe_ok = 0
    rows22_meta = []
    for year in (2014, 2024):
        rs = [r for r in rows if r["year"] == year]
        for sample_name, flag, tag in (
            ("complete_pair", "complete_pair", "complete"),
            ("full_valid_pair", None, "full"),
        ):
            if flag is not None:
                sel = [r for r in rs if r[flag] == 1]
            else:
                sel = [r for r in rs if r["valid_ge4"] == 1 and r["valid_fat"] == 1]
            rows22_meta.append((year, sample_name, [r["geo"] for r in sorted(sel, key=lambda z: z["geo"])]))
            for r in sorted(sel, key=lambda z: z["geo"]):
                n_ge4 = int(r["sum13_ge4"])
                n_fat = int(r["sum13_fat"])
                for c in CATS:
                    x_ge4 = int(r[f"n_{SHORT[c]}_ge4"])
                    x_fat = int(r[f"n_{SHORT[c]}_fat"])
                    s_ge4 = r[f"src_{SHORT[c]}_ge4"]
                    s_fat = r[f"src_{SHORT[c]}_fat"]
                    lo, hi, d = newcombe_diff(x_fat, n_fat, x_ge4, n_ge4)
                    ok = (lo - 1e-12 <= d <= hi + 1e-12) and lo >= -1.0 and hi <= 1.0
                    if ok:
                        newcombe_ok += 1
                    else:
                        check(f"newcombe bounds {year} {sample_name} {r['geo']} {c}", False,
                              (lo, hi, d))
                    w_ge4_lo, w_ge4_hi = wilson(x_ge4, n_ge4)
                    w_fat_lo, w_fat_hi = wilson(x_fat, n_fat)
                    rec = {
                        "year": year, "sample": sample_name, "geo": r["geo"], "category": c,
                        "n_ge4": n_ge4, "x_ge4": x_ge4,
                        "share_ge4_pct": round(s_ge4 * 100, 6),
                        "wilson_ge4_lo_pct": round(w_ge4_lo * 100, 6),
                        "wilson_ge4_hi_pct": round(w_ge4_hi * 100, 6),
                        "n_fat": n_fat, "x_fat": x_fat,
                        "share_fat_pct": round(s_fat * 100, 6),
                        "wilson_fat_lo_pct": round(w_fat_lo * 100, 6),
                        "wilson_fat_hi_pct": round(w_fat_hi * 100, 6),
                        "diff_pp": round((s_fat - s_ge4) * 100, 6),
                        "newcombe_lo_pp": round(lo * 100, 6),
                        "newcombe_hi_pp": round(hi * 100, 6),
                        "newcombe_width_pp": round((hi - lo) * 100, 4),
                        "ci_excludes_zero": bool(lo > 0 or hi < 0),
                        "ci_excludes_zero_pos": bool(lo > 0),
                        "ci_excludes_zero_neg": bool(hi < 0),
                        "sparse_fat_lt5": bool(x_fat < 5),
                        "low_count_fat_year": bool(n_fat < 20),
                    }
                    rows22.append(rec)
    check("Newcombe bounds hold all cells", newcombe_ok == len(rows22), newcombe_ok, len(rows22))

    # paired summary + verify medians vs results_main_restricted_v09
    paired_summary = {}
    for year in (2014, 2024):
        paired_summary[str(year)] = {}
        for sample_name in ("complete_pair", "full_valid_pair"):
            sel = [r for r in rows22 if r["year"] == year and r["sample"] == sample_name]
            by_cat = {}
            for c in CATS:
                sub = [r for r in sel if r["category"] == c]
                diffs = [r["diff_pp"] for r in sub]
                by_cat[c] = {
                    "n_pairs": len(sub),
                    "median_diff_pp": round(st.median(diffs), 2),
                    "n_pos": sum(1 for r in sub if r["diff_pp"] > 0),
                    "n_neg": sum(1 for r in sub if r["diff_pp"] < 0),
                    "n_zero": sum(1 for r in sub if r["diff_pp"] == 0),
                    "n_ci_excl0_pos": sum(1 for r in sub if r["ci_excludes_zero_pos"]),
                    "n_ci_excl0_neg": sum(1 for r in sub if r["ci_excludes_zero_neg"]),
                    "n_ci_incl0": sum(1 for r in sub if not r["ci_excludes_zero"]),
                    "median_ci_width_pp": round(st.median([r["newcombe_width_pp"] for r in sub]), 2),
                    "min_ci_width_pp": round(min(r["newcombe_width_pp"] for r in sub), 2),
                    "max_ci_width_pp": round(max(r["newcombe_width_pp"] for r in sub), 2),
                    "n_low_count_fat_year": sum(1 for r in sub if r["low_count_fat_year"]),
                    "n_sparse_fat_lt5": sum(1 for r in sub if r["sparse_fat_lt5"]),
                }
            paired_summary[str(year)][sample_name] = by_cat

    # verify median diff complete pairs against results_main_restricted_v09.main_paired
    max_median_diff_err = 0.0
    for year in (2014, 2024):
        ref = r09["main_paired"][str(year)]["by_category"]
        for c in CATS:
            got = paired_summary[str(year)]["complete_pair"][c]["median_diff_pp"]
            exp = round(ref[c]["median"] * 100, 2)
            max_median_diff_err = max(max_median_diff_err, abs(got - exp))
            if abs(got - exp) > 0.011:
                check(f"paired median matches v09 {year} {c}", False, got, exp)
    check("paired median matches v09 all 26", max_median_diff_err <= 0.011, max_median_diff_err, 0.011)

    # ---------- C. small-count diagnostics and suppression ----------
    # 2024 full valid FAT <20 sum13 list and Wilson width
    valid_fat_2024 = [r for r in rows21 if r["year"] == 2024 and r["severity"] == "FAT"]
    low20 = sorted({r["geo"] for r in valid_fat_2024 if r["low_count_year"]})
    low10 = sorted({r["geo"] for r in rows if r["year"] == 2024 and r["valid_fat"] == 1 and r["sum13_fat"] < 10})
    check("2024 FAT sum13<20 == 8 countries",
          len(low20) == 8, len(low20), 8)
    check("2024 FAT sum13<20 list",
          low20 == ["CY", "DK", "EE", "IE", "IS", "LU", "MT", "SI"], low20,
          ["CY", "DK", "EE", "IE", "IS", "LU", "MT", "SI"])
    check("2024 FAT sum13<10 == 5 countries", len(low10) == 5, len(low10), 5)
    valid_fat_2014 = [r for r in rows21 if r["year"] == 2014 and r["severity"] == "FAT"]
    low20_14 = sorted({r["geo"] for r in valid_fat_2014 if r["low_count_year"]})
    check("2014 FAT sum13<20 == 6 countries", len(low20_14) == 6, len(low20_14), 6)
    check("2014 FAT sum13<20 list",
          low20_14 == ["CY", "DK", "EE", "LU", "MT", "NO"], low20_14,
          ["CY", "DK", "EE", "LU", "MT", "NO"])

    # Wilson width by count band (2014+2024 full valid cells, both severities)
    bands = [(0, 4, "0-4"), (5, 9, "5-9"), (10, 19, "10-19"), (20, 49, "20-49"),
             (50, 99, "50-99"), (100, 499, "100-499"), (500, 10**9, "500+")]
    band_summary = {}
    for lo_b, hi_b, label in bands:
        sel = [r for r in rows21 if lo_b <= r["x"] <= hi_b]
        ws = [r["width_pp"] for r in sel]
        band_summary[label] = {
            "n_cells": len(sel),
            "median_width_pp": round(st.median(ws), 2) if ws else None,
            "min_width_pp": round(min(ws), 2) if ws else None,
            "max_width_pp": round(max(ws), 2) if ws else None,
        }

    # FAT 2024 full valid focus categories widths against count class
    fat24_focus_widths = {}
    for c in FOCUS:
        sub = [r for r in valid_fat_2024 if r["category"] == c]
        fat24_focus_widths[c] = {
            "n": len(sub),
            "median_width_pp": round(st.median([r["width_pp"] for r in sub]), 2),
            "width_ge_20pp_countries": sum(1 for r in sub if r["width_pp"] >= 20.0),
            "n_sparse_lt5": sum(1 for r in sub if r["sparse_lt5"]),
        }

    # recheck v0.34 statements: 2024 full valid FAT 40% threshold and Wilson lower
    claims = {}
    for c in ("PUB", "CON", "IND"):
        sub = [r for r in valid_fat_2024 if r["category"] == c]
        n_ge40 = sum(1 for r in sub if r["share"] >= 0.40)
        n_ge40_lo_below = sum(1 for r in sub if r["share"] >= 0.40 and r["wilson_lo"] < 0.40)
        claims[c] = {"n_ge40": n_ge40, "n_ge40_wilson_lo_below_40": n_ge40_lo_below,
                     "n_sum13_lt20": sum(1 for r in sub if r["low_count_year"])}
    check("v0.34 claim PUB 5/4", claims["PUB"]["n_ge40"] == 5 and claims["PUB"]["n_ge40_wilson_lo_below_40"] == 4,
          claims["PUB"], {"n_ge40": 5, "lo_below": 4})
    check("v0.34 claim CON 4/3", claims["CON"]["n_ge40"] == 4 and claims["CON"]["n_ge40_wilson_lo_below_40"] == 3,
          claims["CON"], {"n_ge40": 4, "lo_below": 3})
    check("v0.34 claim IND 3/3", claims["IND"]["n_ge40"] == 3 and claims["IND"]["n_ge40_wilson_lo_below_40"] == 3,
          claims["IND"], {"n_ge40": 3, "lo_below": 3})

    # ---------- D. bootstrap verification and seed stability ----------
    # 1) composition main medians vs v09
    max_comp_median_err = 0.0
    for year in (2014, 2024):
        for sev in ("D_GE4", "FAT"):
            ref = r09["main_composition"][str(year)][sev]
            for c in CATS:
                got = wl_summary[str(year)][sev]["restricted_main"]["focus"].get(c)
                # compute median share from panel rows of restricted main
                tag = SEV_TAG[sev]
                cf = "clean_ge4" if sev == "D_GE4" else "clean_fat"
                vals = [r[f"src_{SHORT[c]}_{tag}"] for r in rows
                        if r["year"] == year and r[cf] == 1]
                med = st.median(vals)
                exp = ref[c]["median"]
                max_comp_median_err = max(max_comp_median_err, abs(med - exp))
                if abs(med - exp) > 1e-9:
                    check(f"composition median matches v09 {year} {sev} {c}", False, med, exp)
    check("composition medians match v09", max_comp_median_err < 1e-9, max_comp_median_err, 1e-9)

    # 2) recompute primary bootstrap CIs for composition (2024 D_GE4/FAT, 2014 D_GE4/FAT)
    boot_comp = {}
    max_boot_comp_err = 0.0
    for year in (2014, 2024):
        boot_comp[str(year)] = {}
        for sev in ("D_GE4", "FAT"):
            cf = "clean_ge4" if sev == "D_GE4" else "clean_fat"
            tag = SEV_TAG[sev]
            groups = {r["geo"]: {c: r[f"src_{SHORT[c]}_{tag}"] for c in CATS}
                      for r in rows if r["year"] == year and r[cf] == 1}
            ci = cluster_boot_median(groups, CATS)
            ref = r09["main_composition"][str(year)][sev]
            boot_comp[str(year)][sev] = {}
            for c in CATS:
                got = ci[c]
                exp = ref[c]["ci95"]
                # compare with small tolerance for 6-decimal rounding of reference
                err = max(abs(got[0] - exp[0]), abs(got[1] - exp[1]))
                max_boot_comp_err = max(max_boot_comp_err, err)
                boot_comp[str(year)][sev][c] = {
                    "ci95_recomputed": [r6(got[0]), r6(got[1])],
                    "ci95_v09": exp,
                    "max_abs_diff": round(err, 9),
                }
                if err > 1e-6:
                    check(f"bootstrap comp match v09 {year} {sev} {c}", False, got, exp)
    check("bootstrap composition matches v09", max_boot_comp_err <= 1e-6, max_boot_comp_err, 1e-6)

    # 3) recompute primary paired median bootstrap CIs
    boot_pair = {}
    max_boot_pair_err = 0.0
    for year in (2014, 2024):
        boot_pair[str(year)] = {}
        groups = {geo: {} for geo in sf[year]["complete_pair"]}
        for geo in sf[year]["complete_pair"]:
            r = by_geo_year[(geo, year)]
            for c in CATS:
                groups[geo][c] = r[f"src_{SHORT[c]}_fat"] - r[f"src_{SHORT[c]}_ge4"]
        ci = cluster_boot_median(groups, CATS)
        ref = r09["main_paired"][str(year)]["by_category"]
        for c in CATS:
            got = ci[c]
            exp = ref[c]["ci95"]
            err = max(abs(got[0] - exp[0]), abs(got[1] - exp[1]))
            max_boot_pair_err = max(max_boot_pair_err, err)
            boot_pair[str(year)][c] = {
                "ci95_recomputed": [r6(got[0]), r6(got[1])],
                "ci95_v09": exp,
                "max_abs_diff": round(err, 9),
            }
            if err > 1e-6:
                check(f"bootstrap pair match v09 {year} {c}", False, got, exp)
    check("bootstrap paired matches v09", max_boot_pair_err <= 1e-6, max_boot_pair_err, 1e-6)

    # 4) seed stability: alternative seeds for main composition 2024 D_GE4 & FAT and paired 2024
    alt_seeds = [20261230, 20261231, 20261232, 20261233, 20261234]
    seed_stab = {"alt_seeds": alt_seeds, "B": B, "max_abs_endpoint_shift_pp_composition": {},
                 "max_abs_endpoint_shift_pp_paired": {}}
    for sev in ("D_GE4", "FAT"):
        cf = "clean_ge4" if sev == "D_GE4" else "clean_fat"
        tag = SEV_TAG[sev]
        groups = {r["geo"]: {c: r[f"src_{SHORT[c]}_{tag}"] for c in CATS}
                  for r in rows if r["year"] == 2024 and r[cf] == 1}
        base = cluster_boot_median(groups, CATS, seed=SEED)
        shifts = {}
        for s in alt_seeds:
            ci = cluster_boot_median(groups, CATS, seed=s)
            for c in FOCUS:
                sh = max(abs(ci[c][0] - base[c][0]), abs(ci[c][1] - base[c][1])) * 100
                shifts[c] = max(shifts.get(c, 0.0), sh)
        seed_stab["max_abs_endpoint_shift_pp_composition"][sev] = {
            c: round(v, 2) for c, v in shifts.items()}
    groups = {geo: {} for geo in sf[2024]["complete_pair"]}
    for geo in sf[2024]["complete_pair"]:
        r = by_geo_year[(geo, 2024)]
        for c in CATS:
            groups[geo][c] = r[f"src_{SHORT[c]}_fat"] - r[f"src_{SHORT[c]}_ge4"]
    base = cluster_boot_median(groups, CATS, seed=SEED)
    shifts = {}
    for s in alt_seeds:
        ci = cluster_boot_median(groups, CATS, seed=s)
        for c in FOCUS:
            sh = max(abs(ci[c][0] - base[c][0]), abs(ci[c][1] - base[c][1])) * 100
            shifts[c] = max(shifts.get(c, 0.0), sh)
    seed_stab["max_abs_endpoint_shift_pp_paired"] = {c: round(v, 2) for c, v in shifts.items()}
    all_shifts = list(seed_stab["max_abs_endpoint_shift_pp_composition"]["D_GE4"].values()) + \
        list(seed_stab["max_abs_endpoint_shift_pp_composition"]["FAT"].values()) + \
        list(seed_stab["max_abs_endpoint_shift_pp_paired"].values())
    check("bootstrap seed stability max shift <= 4.0 pp", max(all_shifts) <= 4.0,
          round(max(all_shifts), 2), 4.0)

    # ---------- small-count suppression rules (formal text) ----------
    rules = [
        "R1 (all country-level shares): every country-level share is reported with its Wilson 95% score interval; intervals are binomial approximations on the 13-category denominator and are descriptive.",
        "R2 (sparse cell, count < 5): a category cell with fewer than 5 recorded accidents carries the flag sparse_lt5; its point share is shown for completeness but is not interpreted and does not support any ranking or narrative claim.",
        "R3 (low-count fatal country-year, FAT 13-category sum < 20): carries the flag low_count_year; such country-years are excluded from the restricted main FAT sample (clean_fat requires at least 20 fatal accidents and a no-information share of at most 20%) and appear only in the full-valid sensitivity tables with their Wilson intervals.",
        "R4 (no primary suppression): hsw_ph3_02 is published aggregate data, so counts are not suppressed; uncertainty is conveyed by intervals and interpretive flags rather than cell suppression.",
        "R5 (no rank inference): countries are ordered descriptively by point share only; overlapping Wilson intervals are not interpreted as differences, and no significance test is attached to country rankings.",
    ]

    # ---------- write CSV tables ----------
    with open(OUT_S21, "w", encoding="utf-8", newline="") as f:
        cols = ["year", "severity", "geo", "category", "in_restricted_main",
                "n_sum13", "x", "share", "wilson_lo", "wilson_hi", "width_pp",
                "sparse_lt5", "low_count_year"]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows21:
            w.writerow({k: r[k] for k in cols})

    with open(OUT_S22, "w", encoding="utf-8", newline="") as f:
        cols = list(rows22[0].keys())
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows22:
            w.writerow(r)

    # ---------- summary ----------
    def focus_summary_paired(year):
        out = {}
        for c in FOCUS:
            d = paired_summary[str(year)]["complete_pair"][c]
            out[c] = d
        return out

    summary = {
        "n_checks": len(checks),
        "n_failed": sum(1 for c in checks if not c["pass"]),
        "table_s21_rows": len(rows21),
        "table_s22_rows": len(rows22),
        "s10_2024_recheck": s10_cmp,
        "share_identity_max_abs": share_identity_max,
        "bootstrap_comp_max_err": round(max_boot_comp_err, 9),
        "bootstrap_pair_max_err": round(max_boot_pair_err, 9),
        "bootstrap_seed_stability_max_shift_pp": round(max(all_shifts), 2),
        "n_low_count_fat_2024": len(low20),
        "n_low_count_fat_2014": len(low20_14),
        "claims_2024_fat_40pct": claims,
    }

    out = {
        "task": "R-03 content upgrade U2: uncertainty quantification (JOSE resubmission)",
        "date": "2026-12-30",
        "script": str(Path(__file__).resolve()),
        "inputs": {
            "wrkenv_panel.csv": sha256(PANEL),
            "results_main_restricted_v09.json": sha256(R09),
            "results_stage2.json": sha256(R_STAGE2),
            "Table_S10_country_level_all13_2024.csv": sha256(S10) if S10.exists() else None,
        },
        "design": {
            "seed_bootstrap": SEED,
            "bootstrap_B": B,
            "wilson_z": Z,
            "newcombe_method": "Newcombe (1998) method 10 hybrid score interval for difference of two independent proportions",
            "primary_sample": "restricted main sample (clean_ge4 / clean_fat / complete_pair)",
            "sensitivity_sample": "full valid sample",
            "denominator": "13-category sum (SUM13, src_*)",
        },
        "sample_sets": sf,
        "country_level_wilson_summary": wl_summary,
        "country_level_wilson_recheck": s10_cmp,
        "paired_diff_newcombe_summary": paired_summary,
        "paired_focus_2024": focus_summary_paired(2024),
        "paired_focus_2014": focus_summary_paired(2014),
        "small_count": {
            "fat_sum13_lt20_2024_full_valid": low20,
            "fat_sum13_lt10_2024_full_valid": low10,
            "fat_sum13_lt20_2014_full_valid": low20_14,
            "wilson_width_by_count_band": band_summary,
            "fat_2024_focus_widths": fat24_focus_widths,
            "claims_2024_fat_40pct": claims,
            "suppression_rules": rules,
        },
        "bootstrap_verification": {
            "composition_max_abs_diff": round(max_boot_comp_err, 9),
            "paired_max_abs_diff": round(max_boot_pair_err, 9),
            "composition_detail": boot_comp,
            "paired_detail": boot_pair,
            "seed_stability": seed_stab,
        },
        "summary": summary,
        "checks": checks,
    }
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if summary["n_failed"]:
        for c in checks:
            if not c["pass"]:
                print("FAIL", c)
        raise SystemExit(1)


if __name__ == "__main__":
    main()

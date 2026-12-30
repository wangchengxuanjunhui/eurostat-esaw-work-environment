# -*- coding: utf-8 -*-
"""退稿处理车道 R-03 · 内容升级 U3：稳健性与敏感性（JOSE 改投）。

只读输入（不联网、不改原始数据与既有稿件）：
  1) 阶段2 面板 wrkenv_panel.csv（341 行，13 类作业环境，2014-2024，31 国）
  2) 阶段2 冻结结果 results_main_restricted_v09.json（受限主样本构成与配对差）
  3) 阶段2 冻结结果 results_stage2.json（全有效样本与合并敏感性结果）
  4) 阶段2 冻结结果 results_change_restricted_v027.json（2014-2024 配对变化）
  5) 阶段2 冻结结果 results_benchmark_eu27_2024_v027.json（EU27 2024 与 2023 官方汇总）
  6) 阶段3 upgrade_U1_external_validation.json（外部对照核验摘要）

本脚本新增与核验（六组稳健性）：
  A. 覆盖率阈值网格：NINFO 份额上限 0.05/0.10/0.15/0.20/0.25/0.30 与 FAT 13 类合计下限
     10/15/20/25/30 的 6x5 = 30 组合，分 2014 与 2024 年，重算 13 类国家中位、P1-P3 配对差、
     Wilcoxon p 与相对基线的秩相关。
  B. 旗标剔除：2014 与 2024 年 b 旗标数为 0（剔除不变，逐项核验）；合并 2014-2024 配对国年
     剔除 b 旗标与剔除 2020 年重算 P1-P3；按 U2 小计数旗标剔除 FAT 低计数国家后重算 D_GE4 构成。
  C. 留一国家影响（leave-one-country-out）：2014 与 2024 受限主样本构成、complete pairs 配对差、
     2014-2024 配对变化逐国剔一重算，报告范围、最大位移与影响最大国家。
  D. 分母对照：SUM13 与官方 TOTAL 分母的构成中位差、13 类排序 Spearman 相关、P1-P3 配对差对照。
  E. BH 校正前后并列：2024 配对差、2014 配对差、D_GE4 变化、FAT 变化四个检验族，
     并列原始 p、BH q、Holm 调整 p、Bonferroni p 与显著计数。
  F. 外部对照稳健性：EU27 2024 官方汇总（同提取同分母）与 EU27 2023 参照的排序相关、
     重点类别符号一致性，以及阈值网格全部 30 组下与 EU27 2024 汇总的秩相关与符号一致性。

输出：
  upgrade_U3_robustness.json
  Table_S23_threshold_grid_2014_2024.csv
  Table_S24_leave_one_country_out_2014_2024.csv
  Table_S25_bh_holm_adjustment_2014_2024.csv
"""
import csv
import hashlib
import json
import math
import statistics as st
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-Eurostat作业环境"
S3 = BASE / "阶段3-Eurostat作业环境"
PANEL = S2 / "wrkenv_panel.csv"
R09 = S2 / "results_main_restricted_v09.json"
R_STAGE2 = S2 / "results_stage2.json"
CHANGE = S2 / "results_change_restricted_v027.json"
BENCH = S2 / "results_benchmark_eu27_2024_v027.json"
U1 = S3 / "upgrade_U1_external_validation.json"
OUT_JSON = S3 / "upgrade_U3_robustness.json"
OUT_S23 = S3 / "Table_S23_threshold_grid_2014_2024.csv"
OUT_S24 = S3 / "Table_S24_leave_one_country_out_2014_2024.csv"
OUT_S25 = S3 / "Table_S25_bh_holm_adjustment_2014_2024.csv"

CATS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT",
        "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
SHORT = {"IND": "ind", "CON": "con", "AGR": "agr", "SERV": "serv", "HLTH": "hlth",
         "PUB": "pub", "HOM_IN": "homin", "SPRT": "sprt", "AIR": "air",
         "UNDGRD": "undgrd", "WTR": "wtr", "HPR": "hpr", "OTH": "oth"}
FOCUS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB"]
PRIMARY = ["PUB", "CON", "IND"]
SEV_TAG = {"D_GE4": "ge4", "FAT": "fat"}
NINFO_CUTS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30]
FAT_THRESHOLDS = [10, 15, 20, 25, 30]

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


def sign(x, eps=1e-12):
    if x > eps:
        return 1
    if x < -eps:
        return -1
    return 0


def wilcoxon_signed_rank(diffs):
    """Wilcoxon signed-rank, normal approximation with tie correction (stage2 convention)."""
    d = [x for x in diffs if abs(x) > 1e-12]
    n = len(d)
    if n == 0:
        return {"n_nonzero": 0, "W_plus": None, "z": None, "p_two_sided": None}
    absd = sorted((abs(x), i) for i, x in enumerate(d))
    ranks = {}
    ties = []
    i = 0
    while i < n:
        j = i
        while j + 1 < n and absd[j + 1][0] == absd[i][0]:
            j += 1
        avg = ((i + 1) + (j + 1)) / 2.0
        sz = j - i + 1
        if sz > 1:
            ties.append(sz)
        for k in range(i, j + 1):
            ranks[absd[k][1]] = avg
        i = j + 1
    W = sum(ranks[i] for i, x in enumerate(d) if x > 0)
    mu = n * (n + 1) / 4.0
    var = n * (n + 1) * (2 * n + 1) / 24.0 - sum(t * (t * t - 1) / 48.0 for t in ties)
    if var <= 0:
        z, p = 0.0, 1.0
    else:
        z = (W - mu) / math.sqrt(var)
        p = math.erfc(abs(z) / math.sqrt(2.0))
    return {"n_nonzero": n, "W_plus": round(W, 2), "n_ties": len(ties),
            "z": round(z, 3), "p_two_sided": round(min(1.0, p), 4)}


def bh_adjust(pvals):
    items = sorted([(k, p) for k, p in pvals.items() if p is not None], key=lambda t: t[1])
    m = len(items)
    out = {}
    prev = 1.0
    for i in range(m - 1, -1, -1):
        k, p = items[i]
        q = min(prev, p * m / (i + 1))
        prev = q
        out[k] = min(1.0, q)
    for k in pvals:
        if k not in out:
            out[k] = None
    return out


def holm_adjust(pvals):
    items = sorted([(k, p) for k, p in pvals.items() if p is not None], key=lambda t: t[1])
    m = len(items)
    out = {}
    prev = 0.0
    for i, (k, p) in enumerate(items, start=1):
        adj = min(1.0, (m - i + 1) * p)
        adj = max(prev, adj)
        prev = adj
        out[k] = adj
    for k in pvals:
        if k not in out:
            out[k] = None
    return out


def spearman(a, b):
    n = len(a)
    if n < 2:
        return None

    def rank(v):
        order = sorted(range(n), key=lambda i: v[i])
        rk = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and abs(v[order[j + 1]] - v[order[i]]) < 1e-15:
                j += 1
            avg = (i + 1 + j + 1) / 2.0
            for k in range(i, j + 1):
                rk[order[k]] = avg
            i = j + 1
        return rk

    ra, rb = rank(a), rank(b)
    ma, mb = sum(ra) / n, sum(rb) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = math.sqrt(sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb))
    return None if den == 0 else num / den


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


def share_sum13(r, cat, sev):
    tag = SEV_TAG[sev]
    return r[f"n_{SHORT[cat]}_{tag}"] / r[f"sum13_{tag}"]


def share_total(r, cat, sev):
    tag = SEV_TAG[sev]
    return r[f"n_{SHORT[cat]}_{tag}"] / r[f"total_{tag}"]


def main():
    rows = load_panel()
    r09 = json.loads(R09.read_text(encoding="utf-8"))
    r_s2 = json.loads(R_STAGE2.read_text(encoding="utf-8"))
    chg = json.loads(CHANGE.read_text(encoding="utf-8"))
    bench = json.loads(BENCH.read_text(encoding="utf-8"))
    u1 = json.loads(U1.read_text(encoding="utf-8"))

    by = {(r["geo"], r["year"]): r for r in rows}
    years = (2014, 2024)

    check("panel rows == 341", len(rows) == 341, len(rows), 341)
    check("countries == 31", len({r["geo"] for r in rows}) == 31, len({r["geo"] for r in rows}), 31)

    # ---------- baseline samples & reproducibility ----------
    base_sets = {}
    for y in years:
        rs = [r for r in rows if r["year"] == y]
        base_sets[y] = {
            "D_GE4": sorted(r["geo"] for r in rs if r["clean_ge4"] == 1),
            "FAT": sorted(r["geo"] for r in rs if r["clean_fat"] == 1),
            "PAIR": sorted(r["geo"] for r in rs if r["complete_pair"] == 1),
        }
        for sev, key in (("D_GE4", "D_GE4"), ("FAT", "FAT"), ("PAIR", "PAIR")):
            exp = sorted(r09["sets"][str(y)][key])
            check(f"baseline set {y} {key} matches r09", base_sets[y][sev] == exp,
                  len(base_sets[y][sev]), len(exp))

    base_comp = {}
    max_comp_err = 0.0
    for y in years:
        base_comp[str(y)] = {}
        for sev in ("D_GE4", "FAT"):
            meds = {}
            for c in CATS:
                vals = [share_sum13(by[(g, y)], c, sev) for g in base_sets[y][sev]]
                m = st.median(vals)
                meds[c] = m
                ref = r09["main_composition"][str(y)][sev][c]["median"]
                max_comp_err = max(max_comp_err, abs(m - ref))
            base_comp[str(y)][sev] = meds
    check("baseline composition medians reproduce r09 (max abs err <= 1e-6)", max_comp_err <= 1e-6,
          round(max_comp_err, 10), 1e-6)

    base_diff = {}
    max_pair_err = 0.0
    for y in years:
        base_diff[str(y)] = {}
        for c in CATS:
            diffs = [share_sum13(by[(g, y)], c, "FAT") - share_sum13(by[(g, y)], c, "D_GE4")
                     for g in base_sets[y]["PAIR"]]
            m = st.median(diffs)
            base_diff[str(y)][c] = m
            ref = r09["main_paired"][str(y)]["by_category"][c]["median"]
            max_pair_err = max(max_pair_err, abs(m - ref))
    check("baseline paired diff medians reproduce r09 (max abs err <= 1e-6)", max_pair_err <= 1e-6,
          round(max_pair_err, 10), 1e-6)

    # verify panel share_* (TOTAL denominator) identity
    max_share_tot_err = 0.0
    n_share_tot_checked = 0
    for r in rows:
        for sev in ("D_GE4", "FAT"):
            tag = SEV_TAG[sev]
            if r[f"total_{tag}"] and r[f"total_{tag}"] > 0 and r[f"n_ind_{tag}"] is not None:
                for c in CATS:
                    v = share_total(r, c, sev)
                    stored = r[f"share_{SHORT[c]}_{tag}"]
                    if stored is not None:
                        max_share_tot_err = max(max_share_tot_err, abs(v - stored))
                        n_share_tot_checked += 1
    check("panel share_* non-null cells checked > 7000", n_share_tot_checked > 7000, n_share_tot_checked, ">7000")
    check("panel share_* identity (TOTAL denominator) max abs err <= 1e-6", max_share_tot_err <= 1e-6,
          round(max_share_tot_err, 10), 1e-6)

    # ---------- external EU27 references ----------
    eu24 = {
        "D_GE4": {c: bench["eu27"]["2024|D_GE4"]["share_sum13_pct"][c] / 100.0 for c in CATS},
        "FAT": {c: bench["eu27"]["2024|FAT"]["share_sum13_pct"][c] / 100.0 for c in CATS},
    }
    eu23 = {
        "D_GE4": {c: bench["eu27_2023_reference_audit"]["2023|D_GE4"]["share_sum13_pct"][c] / 100.0 for c in CATS},
        "FAT": {c: bench["eu27_2023_reference_audit"]["2023|FAT"]["share_sum13_pct"][c] / 100.0 for c in CATS},
    }
    eu24_diff = {c: eu24["FAT"][c] - eu24["D_GE4"][c] for c in CATS}
    # U1 cross-check: 2023 TOTAL shares in U1 equal benchmark 2023 TOTAL shares
    u1_d = u1["eu27_2023_total_denominator"]["D_GE4"]["share_total_pct"]
    u1_f = u1["eu27_2023_total_denominator"]["FAT"]["share_total_pct"]
    b23_d = bench["eu27_2023_reference_audit"]["2023|D_GE4"]["share_total_pct"]
    b23_f = bench["eu27_2023_reference_audit"]["2023|FAT"]["share_total_pct"]
    u1_b_max = 0.0
    for c in CATS:
        u1_b_max = max(u1_b_max, abs(u1_d[c] / 100.0 - b23_d[c] / 100.0),
                       abs(u1_f[c] / 100.0 - b23_f[c] / 100.0))
    check("U1 2023 TOTAL shares equal benchmark 2023 TOTAL shares (max err <= 1e-6)", u1_b_max <= 1e-6,
          round(u1_b_max, 10), 1e-6)
    u1_sum = u1["summary"]
    check("U1 summary n_failed == 0 and n_checks == 38",
          u1_sum.get("n_failed") == 0 and u1_sum.get("n_checks") == 38,
          (u1_sum.get("n_checks"), u1_sum.get("n_failed")), (38, 0))

    # ---------- A. threshold grid ----------
    rows_s23 = []
    grid = {str(y): [] for y in years}
    grid_summary = {}
    for y in years:
        rs_all = [r for r in rows if r["year"] == y]
        # baseline p for primary outcomes
        base_p = {c: r09["main_paired"][str(y)]["by_category"][c]["wilcoxon_p"] for c in PRIMARY}
        base_spear = {}
        for sev in ("D_GE4", "FAT"):
            base_spear[sev] = {c: base_comp[str(y)][sev][c] for c in CATS}
        for cut in NINFO_CUTS:
            ge4 = sorted(r["geo"] for r in rs_all
                         if r["valid_ge4"] == 1 and r["ninfo_share_ge4"] <= cut + 1e-15)
            for fmin in FAT_THRESHOLDS:
                fat = sorted(r["geo"] for r in rs_all
                             if r["valid_fat"] == 1 and r["ninfo_share_fat"] <= cut + 1e-15
                             and r["sum13_fat"] >= fmin)
                pair = sorted(set(ge4) & set(fat))
                med_ge4 = {c: st.median([share_sum13(by[(g, y)], c, "D_GE4") for g in ge4]) for c in CATS} if ge4 else {c: None for c in CATS}
                med_fat = {c: st.median([share_sum13(by[(g, y)], c, "FAT") for g in fat]) for c in CATS} if fat else {c: None for c in CATS}
                pair_diff = {}
                pair_p = {}
                pair_pos = {}
                pair_neg = {}
                for c in FOCUS:
                    if pair:
                        ds = [share_sum13(by[(g, y)], c, "FAT") - share_sum13(by[(g, y)], c, "D_GE4") for g in pair]
                        pair_diff[c] = st.median(ds)
                        pair_p[c] = wilcoxon_signed_rank(ds)["p_two_sided"]
                        pair_pos[c] = sum(1 for d in ds if d > 1e-12)
                        pair_neg[c] = sum(1 for d in ds if d < -1e-12)
                    else:
                        pair_diff[c] = pair_p[c] = None
                        pair_pos[c] = pair_neg[c] = None
                sp_ge4 = spearman([med_ge4[c] for c in CATS], [base_spear["D_GE4"][c] for c in CATS]) if ge4 else None
                sp_fat = spearman([med_fat[c] for c in CATS], [base_spear["FAT"][c] for c in CATS]) if fat else None
                sp_eu_ge4 = spearman([med_ge4[c] for c in CATS], [eu24["D_GE4"][c] for c in CATS]) if ge4 else None
                sp_eu_fat = spearman([med_fat[c] for c in CATS], [eu24["FAT"][c] for c in CATS]) if fat else None
                cell = {
                    "ninfo_cut": cut, "fat_min": fmin,
                    "n_ge4": len(ge4), "n_fat": len(fat), "n_pair": len(pair),
                    "ge4_countries": ge4, "fat_countries": fat, "pair_countries": pair,
                    "med_ge4": med_ge4, "med_fat": med_fat,
                    "pair_diff": pair_diff, "pair_p": pair_p,
                    "pair_pos": pair_pos, "pair_neg": pair_neg,
                    "spearman_vs_baseline": {"D_GE4": sp_ge4, "FAT": sp_fat},
                    "spearman_vs_eu27_2024": {"D_GE4": sp_eu_ge4, "FAT": sp_eu_fat},
                }
                grid[str(y)].append(cell)
                rows_s23.append({
                    "year": y, "ninfo_cut": cut, "fat_min": fmin,
                    "n_ge4": len(ge4), "n_fat": len(fat), "n_pair": len(pair),
                    "median_ge4_IND_pp": round(med_ge4["IND"] * 100, 2) if med_ge4["IND"] is not None else None,
                    "median_ge4_SERV_pp": round(med_ge4["SERV"] * 100, 2) if med_ge4["SERV"] is not None else None,
                    "median_ge4_PUB_pp": round(med_ge4["PUB"] * 100, 2) if med_ge4["PUB"] is not None else None,
                    "median_ge4_CON_pp": round(med_ge4["CON"] * 100, 2) if med_ge4["CON"] is not None else None,
                    "median_ge4_HLTH_pp": round(med_ge4["HLTH"] * 100, 2) if med_ge4["HLTH"] is not None else None,
                    "median_ge4_AGR_pp": round(med_ge4["AGR"] * 100, 2) if med_ge4["AGR"] is not None else None,
                    "median_fat_PUB_pp": round(med_fat["PUB"] * 100, 2) if med_fat["PUB"] is not None else None,
                    "median_fat_CON_pp": round(med_fat["CON"] * 100, 2) if med_fat["CON"] is not None else None,
                    "median_fat_IND_pp": round(med_fat["IND"] * 100, 2) if med_fat["IND"] is not None else None,
                    "median_fat_AGR_pp": round(med_fat["AGR"] * 100, 2) if med_fat["AGR"] is not None else None,
                    "median_fat_SERV_pp": round(med_fat["SERV"] * 100, 2) if med_fat["SERV"] is not None else None,
                    "median_fat_HLTH_pp": round(med_fat["HLTH"] * 100, 2) if med_fat["HLTH"] is not None else None,
                    "pair_PUB_pp": round(pair_diff["PUB"] * 100, 2) if pair_diff["PUB"] is not None else None,
                    "pair_CON_pp": round(pair_diff["CON"] * 100, 2) if pair_diff["CON"] is not None else None,
                    "pair_IND_pp": round(pair_diff["IND"] * 100, 2) if pair_diff["IND"] is not None else None,
                    "pair_PUB_p": pair_p["PUB"], "pair_CON_p": pair_p["CON"], "pair_IND_p": pair_p["IND"],
                    "spearman_vs_baseline_ge4": r4(sp_ge4), "spearman_vs_baseline_fat": r4(sp_fat),
                    "spearman_vs_eu27_ge4": r4(sp_eu_ge4), "spearman_vs_eu27_fat": r4(sp_eu_fat),
                })

        # baseline cell check at (0.20, 20)
        cell0 = [g for g in grid[str(y)] if g["ninfo_cut"] == 0.20 and g["fat_min"] == 20][0]
        err_med = 0.0
        for sev in ("D_GE4", "FAT"):
            src = "med_ge4" if sev == "D_GE4" else "med_fat"
            for c in CATS:
                err_med = max(err_med, abs(cell0[src][c] - base_comp[str(y)][sev][c]))
        err_pair = 0.0
        for c in CATS:
            err_pair = max(err_pair, abs(cell0["pair_diff"].get(c, 0.0) - base_diff[str(y)][c])
                           if c in cell0["pair_diff"] else 0.0)
        # full 13 category pair diff not stored in cell; check primary only
        for c in PRIMARY:
            err_pair = max(err_pair, abs(cell0["pair_diff"][c] - base_diff[str(y)][c]))
        check(f"grid baseline cell {y} reproduces r09 medians and primary paired diffs", err_med <= 1e-6 and err_pair <= 1e-6,
              (round(err_med, 10), round(err_pair, 10)), 1e-6)
        for c in PRIMARY:
            check(f"grid baseline cell {y} {c} p matches r09", cell0["pair_p"][c] == base_p[c],
                  cell0["pair_p"][c], base_p[c])

        # monotonic sample-size checks
        def cell_of(cut, fmin):
            return [g for g in grid[str(y)] if g["ninfo_cut"] == cut and g["fat_min"] == fmin][0]
        mono_cut = all(cell_of(NINFO_CUTS[i], 20)["n_ge4"] <= cell_of(NINFO_CUTS[i + 1], 20)["n_ge4"]
                       for i in range(len(NINFO_CUTS) - 1))
        mono_min_ge4 = all(cell_of(0.20, FAT_THRESHOLDS[i])["n_pair"] >= cell_of(0.20, FAT_THRESHOLDS[i + 1])["n_pair"]
                           for i in range(len(FAT_THRESHOLDS) - 1))
        mono_min_fat = all(cell_of(0.20, FAT_THRESHOLDS[i])["n_fat"] >= cell_of(0.20, FAT_THRESHOLDS[i + 1])["n_fat"]
                           for i in range(len(FAT_THRESHOLDS) - 1))
        check(f"grid {y} n_ge4 nondecreasing with ninfo cutoff", mono_cut)
        check(f"grid {y} n_fat nonincreasing with fat_min threshold", mono_min_fat)
        check(f"grid {y} n_pair nonincreasing with fat_min threshold", mono_min_ge4)

        def rng(vals):
            vals = [v for v in vals if v is not None]
            return [round(min(vals) * 100, 2), round(max(vals) * 100, 2)] if vals else None

        gs = {
            "n_ge4_range": [min(g["n_ge4"] for g in grid[str(y)]), max(g["n_ge4"] for g in grid[str(y)])],
            "n_fat_range": [min(g["n_fat"] for g in grid[str(y)]), max(g["n_fat"] for g in grid[str(y)])],
            "n_pair_range": [min(g["n_pair"] for g in grid[str(y)]), max(g["n_pair"] for g in grid[str(y)])],
            "pair_median_pp_range": {c: rng([g["pair_diff"][c] for g in grid[str(y)]]) for c in FOCUS},
            "pair_sign_match_baseline_cells": {
                c: sum(1 for g in grid[str(y)] if sign(g["pair_diff"][c]) == sign(base_diff[str(y)][c]))
                for c in PRIMARY
            },
            "pair_p_lt_005_cells": {
                c: sum(1 for g in grid[str(y)] if g["pair_p"][c] is not None and g["pair_p"][c] < 0.05)
                for c in PRIMARY
            },
            "pair_p_max": {c: max(g["pair_p"][c] for g in grid[str(y)]) for c in PRIMARY},
            "composition_median_pp_range": {
                sev: {c: rng([g["med_ge4" if sev == "D_GE4" else "med_fat"][c] for g in grid[str(y)]]) for c in FOCUS}
                for sev in ("D_GE4", "FAT")
            },
            "spearman_vs_baseline_range": {
                sev: [r4(min(g["spearman_vs_baseline"][sev] for g in grid[str(y)] if g["spearman_vs_baseline"][sev] is not None)),
                      r4(max(g["spearman_vs_baseline"][sev] for g in grid[str(y)] if g["spearman_vs_baseline"][sev] is not None))]
                for sev in ("D_GE4", "FAT")
            },
            "spearman_vs_eu27_2024_range": {
                sev: [r4(min(g["spearman_vs_eu27_2024"][sev] for g in grid[str(y)] if g["spearman_vs_eu27_2024"][sev] is not None)),
                      r4(max(g["spearman_vs_eu27_2024"][sev] for g in grid[str(y)] if g["spearman_vs_eu27_2024"][sev] is not None))]
                for sev in ("D_GE4", "FAT")
            },
            "pair_sign_match_eu27_cells": {
                c: sum(1 for g in grid[str(y)] if sign(g["pair_diff"][c]) == sign(eu24_diff[c])) for c in PRIMARY
            },
        }
        grid_summary[str(y)] = gs
        for c in PRIMARY:
            check(f"grid {y} {c} sign matches baseline in all 30 cells",
                  gs["pair_sign_match_baseline_cells"][c] == 30, gs["pair_sign_match_baseline_cells"][c], 30)
            check(f"grid {y} {c} p<0.05 in all 30 cells",
                  gs["pair_p_lt_005_cells"][c] == 30, gs["pair_p_lt_005_cells"][c], 30)
            check(f"grid {y} {c} sign matches EU27 aggregate in all 30 cells",
                  gs["pair_sign_match_eu27_cells"][c] == 30, gs["pair_sign_match_eu27_cells"][c], 30)

    # ---------- B. flags ----------
    flag_out = {}
    for y in years:
        rs = [r for r in rows if r["year"] == y]
        flags = {sev: sum(r[f"flag_b_{SEV_TAG[sev]}"] for r in rs) for sev in ("D_GE4", "FAT")}
        check(f"flags {y} b-flagged country-years == 0 (D_GE4, FAT)", flags["D_GE4"] == 0 and flags["FAT"] == 0, flags, 0)
        # exclusion identical
        for sev in ("D_GE4", "FAT"):
            vf = "valid_ge4" if sev == "D_GE4" else "valid_fat"
            cf = "clean_ge4" if sev == "D_GE4" else "clean_fat"
            kept = sorted(r["geo"] for r in rs if r[cf] == 1 and r[f"flag_b_{SEV_TAG[sev]}"] == 0)
            check(f"flags exclusion {y} {sev} leaves restricted sample unchanged", kept == base_sets[y][sev],
                  len(kept), len(base_sets[y][sev]))
        flag_out[str(y)] = {"flag_b_ge4": flags["D_GE4"], "flag_b_fat": flags["FAT"], "exclusion_changes_sample": False}

    # pooled 2014-2024 paired country-years
    pooled = [(r["geo"], r["year"]) for r in rows if r["valid_ge4"] == 1 and r["valid_fat"] == 1]
    check("pooled valid paired country-years == 298", len(pooled) == 298, len(pooled), 298)
    pooled_clean = [p for p in pooled if (by[p]["flag_b_ge4"] == 0 and by[p]["flag_b_fat"] == 0)]
    check("pooled excluding b-flagged pairs == 264", len(pooled_clean) == 264, len(pooled_clean), 264)
    pooled_no2020 = [p for p in pooled if p[1] != 2020]
    pooled_clean_no2020 = [p for p in pooled_clean if p[1] != 2020]
    pooled_sets = {
        "all_valid_298": pooled,
        "exclude_b_flagged_264": pooled_clean,
        "exclude_2020": pooled_no2020,
        "exclude_b_and_2020": pooled_clean_no2020,
    }
    pooled_res = {}
    for name, plist in pooled_sets.items():
        n_countries = len({g for g, y in plist})
        meds = {}
        for c in FOCUS:
            ds = [share_sum13(by[p], c, "FAT") - share_sum13(by[p], c, "D_GE4") for p in plist]
            meds[c] = st.median(ds) if ds else None
        # country-mean median and sign count
        cm = {}
        for c in FOCUS:
            per = {}
            for p in plist:
                per.setdefault(p[0], []).append(share_sum13(by[p], c, "FAT") - share_sum13(by[p], c, "D_GE4"))
            cmeans = [sum(v) / len(v) for v in per.values()]
            cm[c] = {"median": st.median(cmeans) if cmeans else None,
                     "n_pos": sum(1 for v in cmeans if v > 1e-12),
                     "n_neg": sum(1 for v in cmeans if v < -1e-12), "n": len(cmeans)}
        pooled_res[name] = {"n_pairs": len(plist), "n_countries": n_countries,
                            "median_diff_raw": {c: meds[c] for c in FOCUS},
                            "median_diff_pp": {c: round(meds[c] * 100, 2) if meds[c] is not None else None for c in FOCUS},
                            "country_mean": {c: {"median_pp": round(cm[c]["median"] * 100, 2),
                                                 "n_pos": cm[c]["n_pos"], "n_neg": cm[c]["n_neg"], "n": cm[c]["n"]}
                                             for c in FOCUS}}
    # cross-check stage2 exclude_b_pooled
    s2_exb = r_s2["sensitivity"]["exclude_b_pooled"]
    eb_err = 0.0
    for c in FOCUS:
        if c in s2_exb:
            eb_err = max(eb_err, abs(pooled_res["exclude_b_flagged_264"]["median_diff_raw"][c]
                                     - s2_exb[c]["median"]))
    check("pooled exclude-b reproduction matches stage2 sensitivity.exclude_b_pooled (<=2e-6)", eb_err <= 2e-6,
          round(eb_err, 10), 2e-6)

    # low-count flag exclusion (U2 R3 low_count_year) from D_GE4 sample
    low_flag = {}
    for y in years:
        rs = [r for r in rows if r["year"] == y]
        low = sorted(r["geo"] for r in rs if r["valid_fat"] == 1 and r["sum13_fat"] < 20)
        low_in_ge4 = sorted(set(low) & set(base_sets[y]["D_GE4"]))
        ge4_after = sorted(set(base_sets[y]["D_GE4"]) - set(low))
        med_after = {c: st.median([share_sum13(by[(g, y)], c, "D_GE4") for g in ge4_after]) for c in CATS}
        med_before = base_comp[str(y)]["D_GE4"]
        shift_pp = {c: round((med_after[c] - med_before[c]) * 100, 2) for c in CATS}
        rank_before = sorted(CATS, key=lambda c: med_before[c], reverse=True)
        rank_after = sorted(CATS, key=lambda c: med_after[c], reverse=True)
        low_in_pair = sorted(set(low) & set(base_sets[y]["PAIR"]))
        check(f"low-count flag {y} no overlap with complete_pair", low_in_pair == [], low_in_pair, [])
        low_flag[str(y)] = {
            "fat_sum13_lt20_countries": low,
            "removed_from_D_GE4_restricted": low_in_ge4,
            "n_ge4_after": len(ge4_after),
            "shift_pp_focus": {c: shift_pp[c] for c in FOCUS},
            "max_abs_shift_pp": round(max(abs(v) for v in shift_pp.values()), 2),
            "top3_before": rank_before[:3], "top3_after": rank_after[:3],
            "paired_sample_unchanged": True,
        }

    # ---------- C. leave-one-country-out ----------
    rows_s24 = []
    loo_sum = {}

    def loo_block(tag, year_label, cats, units, vals_by_unit):
        out = {}
        for c in cats:
            base = st.median([vals_by_unit[u][c] for u in units])
            res = []
            for drop in units:
                res.append((drop, st.median([vals_by_unit[u][c] for u in units if u != drop])))
            vals = [v for _, v in res]
            mmax = max(res, key=lambda t: abs(t[1] - base))
            imin = min(res, key=lambda t: t[1])
            imax = max(res, key=lambda t: t[1])
            bsign = sign(base)
            sign_ok = all(sign(v) == bsign for v in vals)
            rec = {
                "baseline": r6(base), "loo_min": r6(min(vals)), "loo_max": r6(max(vals)),
                "max_abs_shift_pp": round(abs(mmax[1] - base) * 100, 2),
                "influential_unit": mmax[0],
                "min_unit": imin[0], "max_unit": imax[0],
                "sign_preserved": sign_ok,
                "n_units": len(units),
            }
            out[c] = rec
            rows_s24.append({
                "block": tag, "year_or_period": year_label, "category": c,
                "n_units": len(units),
                "baseline_pp": round(base * 100, 2),
                "loo_min_pp": round(min(vals) * 100, 2),
                "loo_max_pp": round(max(vals) * 100, 2),
                "max_abs_shift_pp": rec["max_abs_shift_pp"],
                "influential_unit": rec["influential_unit"],
                "sign_preserved": sign_ok,
            })
        return out

    for y in years:
        # composition D_GE4 & FAT
        for sev in ("D_GE4", "FAT"):
            units = base_sets[y][sev]
            vals_by_unit = {g: {c: share_sum13(by[(g, y)], c, sev) for c in CATS} for g in units}
            blk = loo_block(f"composition_{sev}", str(y), CATS, units, vals_by_unit)
            loo_sum[f"composition_{sev}_{y}"] = blk
            # check baseline equals base_comp
            m = max(abs(blk[c]["baseline"] - base_comp[str(y)][sev][c]) for c in CATS)
            check(f"LOO composition {y} {sev} baseline matches r09", m <= 1e-6, round(m, 10), 1e-6)
        # paired FAT - D_GE4
        units = base_sets[y]["PAIR"]
        vals_by_unit = {g: {c: share_sum13(by[(g, y)], c, "FAT") - share_sum13(by[(g, y)], c, "D_GE4")
                            for c in CATS} for g in units}
        blk = loo_block("paired_FAT_minus_GE4", str(y), CATS, units, vals_by_unit)
        loo_sum[f"paired_{y}"] = blk
        m = max(abs(blk[c]["baseline"] - base_diff[str(y)][c]) for c in CATS)
        check(f"LOO paired {y} baseline matches r09", m <= 1e-6, round(m, 10), 1e-6)
        for c in PRIMARY:
            check(f"LOO paired {y} {c} sign preserved in all leave-one-out samples",
                  blk[c]["sign_preserved"], blk[c]["sign_preserved"], True)

    # change 2014-2024 restricted panel
    for sev in ("D_GE4", "FAT"):
        units = chg["restricted_panel"][sev]["countries"]
        vals_by_unit = {}
        for g in units:
            r24, r14 = by[(g, 2024)], by[(g, 2014)]
            vals_by_unit[g] = {c: share_sum13(r24, c, sev) - share_sum13(r14, c, sev) for c in CATS}
        blk = loo_block(f"change_2014_2024_{sev}", "2014-2024", CATS, units, vals_by_unit)
        loo_sum[f"change_{sev}"] = blk
        m = max(abs(blk[c]["baseline"] - chg["restricted_panel"][sev]["categories"][c]["median"]) for c in CATS)
        check(f"LOO change {sev} baseline matches restricted_panel (<=2e-6)", m <= 2e-6, round(m, 10), 2e-6)

    # ---------- D. denominator TOTAL vs SUM13 ----------
    denom = {}
    for y in years:
        denom[str(y)] = {}
        for sev in ("D_GE4", "FAT"):
            units = base_sets[y][sev]
            m13 = base_comp[str(y)][sev]
            mtot = {c: st.median([share_total(by[(g, y)], c, sev) for g in units]) for c in CATS}
            diffs_pp = {c: round((mtot[c] - m13[c]) * 100, 2) for c in CATS}
            rho = spearman([m13[c] for c in CATS], [mtot[c] for c in CATS])
            rank13 = sorted(CATS, key=lambda c: m13[c], reverse=True)
            ranktot = sorted(CATS, key=lambda c: mtot[c], reverse=True)
            denom[str(y)][sev] = {
                "n": len(units),
                "median_sum13_pp": {c: round(m13[c] * 100, 2) for c in FOCUS},
                "median_total_pp": {c: round(mtot[c] * 100, 2) for c in FOCUS},
                "diff_total_minus_sum13_pp_focus": {c: diffs_pp[c] for c in FOCUS},
                "max_abs_diff_pp": round(max(abs(v) for v in diffs_pp.values()), 2),
                "spearman_rank": r4(rho),
                "top3_sum13": rank13[:3], "top3_total": ranktot[:3],
                "top3_set_equal": set(rank13[:3]) == set(ranktot[:3]),
                "top3_order_equal": rank13[:3] == ranktot[:3],
            }
            check(f"denominator {y} {sev} Spearman within [0.9,1]", 0.9 <= rho <= 1.0 + 1e-12, r4(rho), [0.9, 1.0])
        # paired diffs under TOTAL denominator
        units = base_sets[y]["PAIR"]
        pd_tot = {}
        pd_13 = base_diff[str(y)]
        for c in CATS:
            ds = [share_total(by[(g, y)], c, "FAT") - share_total(by[(g, y)], c, "D_GE4") for g in units]
            pd_tot[c] = st.median(ds)
        denom[str(y)]["paired_diff_total_vs_sum13_pp"] = {
            c: {
                "sum13_pp": round(pd_13[c] * 100, 2),
                "total_pp": round(pd_tot[c] * 100, 2),
                "delta_pp": round((pd_tot[c] - pd_13[c]) * 100, 2),
                "sign_same": sign(pd_tot[c]) == sign(pd_13[c]),
            } for c in FOCUS
        }
        for c in PRIMARY:
            check(f"denominator paired {y} {c} sign same under TOTAL and SUM13",
                  sign(pd_tot[c]) == sign(pd_13[c]), sign(pd_tot[c]), sign(pd_13[c]))

    # ---------- E. BH before/after side by side ----------
    families = {}
    rows_s25 = []
    def add_family(name, pvals, stored_q, n_units, label):
        pv = {c: pvals[c] for c in CATS}
        bh = bh_adjust(pv)
        holm = holm_adjust(pv)
        bonf = {c: min(1.0, len(CATS) * pv[c]) for c in CATS}
        m = len(CATS)
        max_q_err = 0.0
        for c in CATS:
            if stored_q.get(c) is not None:
                max_q_err = max(max_q_err, abs(round(bh[c], 4) - stored_q[c]))
        check(f"BH {name} recomputed q matches stored q (<=0.0002)", max_q_err <= 0.0002, round(max_q_err, 6), 0.0002)
        sig = {
            "raw": sorted([c for c in CATS if pv[c] < 0.05], key=lambda c: pv[c]),
            "bh": sorted([c for c in CATS if bh[c] < 0.05], key=lambda c: bh[c]),
            "holm": sorted([c for c in CATS if holm[c] < 0.05], key=lambda c: holm[c]),
            "bonferroni": sorted([c for c in CATS if bonf[c] < 0.05], key=lambda c: bonf[c]),
        }
        check(f"BH {name} sig counts raw >= bh >= holm >= bonferroni",
              len(sig["raw"]) >= len(sig["bh"]) >= len(sig["holm"]) >= len(sig["bonferroni"]),
              {k: len(v) for k, v in sig.items()}, "nonincreasing")
        for c in CATS:
            rows_s25.append({
                "family": name, "label": label, "category": c, "n_units": n_units, "n_tests": m,
                "raw_p": pv[c], "bh_q": round(bh[c], 4), "bh_q_stored": stored_q.get(c),
                "holm_p": round(holm[c], 4), "bonferroni_p": round(bonf[c], 4),
                "raw_sig_05": pv[c] < 0.05, "bh_sig_05": bh[c] < 0.05,
                "holm_sig_05": holm[c] < 0.05, "bonf_sig_05": bonf[c] < 0.05,
            })
        families[name] = {
            "label": label, "n_units": n_units, "n_tests": m,
            "sig_counts": {k: len(v) for k, v in sig.items()},
            "raw_sig_categories": sig["raw"], "bh_sig_categories": sig["bh"],
            "holm_sig_categories": sig["holm"],
            "raw_sig_only_dropped_by_bh": sorted(set(sig["raw"]) - set(sig["bh"])),
            "per_category": {c: {"raw_p": pv[c], "bh_q": round(bh[c], 4),
                                 "holm_p": round(holm[c], 4), "bonferroni_p": round(bonf[c], 4)}
                             for c in CATS},
        }

    p24 = {c: r09["main_paired"]["2024"]["by_category"][c]["wilcoxon_p"] for c in CATS}
    q24 = {c: r09["main_paired"]["2024"]["by_category"][c]["bh_q"] for c in CATS}
    add_family("paired_2024", p24, q24, 15, "2024 within-country-year FAT minus D_GE4 paired difference")
    p14 = {c: r09["main_paired"]["2014"]["by_category"][c]["wilcoxon_p"] for c in CATS}
    q14 = {c: r09["main_paired"]["2014"]["by_category"][c]["bh_q"] for c in CATS}
    add_family("paired_2014", p14, q14, 17, "2014 within-country-year FAT minus D_GE4 paired difference")
    for sev, tag in (("D_GE4", "change_D_GE4"), ("FAT", "change_FAT")):
        cats = chg["restricted_panel"][sev]["categories"]
        pv = {c: cats[c]["wilcoxon"]["p_two_sided"] for c in CATS}
        qv = {c: cats[c]["q_wilcoxon_bh"] for c in CATS}
        add_family(tag, pv, qv, chg["restricted_panel"][sev]["n_pairs"], f"2014-2024 paired change ({sev})")

    for fam_name in ("paired_2024", "paired_2014"):
        for c in PRIMARY:
            check(f"BH {fam_name} primary {c} significant after BH", families[fam_name]["per_category"][c]["bh_q"] < 0.05,
                  families[fam_name]["per_category"][c]["bh_q"], "<0.05")
    # checks of counts consistency
    check("BH paired_2024 primary outcomes P1-P3 all BH significant",
          all(c in families["paired_2024"]["bh_sig_categories"] for c in PRIMARY),
          families["paired_2024"]["bh_sig_categories"], PRIMARY)
    check("BH paired_2014 primary outcomes P1-P3 all BH significant",
          all(c in families["paired_2014"]["bh_sig_categories"] for c in PRIMARY),
          families["paired_2014"]["bh_sig_categories"], PRIMARY)
    check("BH change families have zero BH-significant categories",
          len(families["change_D_GE4"]["bh_sig_categories"]) == 0 and len(families["change_FAT"]["bh_sig_categories"]) == 0,
          (families["change_D_GE4"]["sig_counts"], families["change_FAT"]["sig_counts"]), 0)

    # ---------- F. external benchmark robustness ----------
    ext = {}
    for sev in ("D_GE4", "FAT"):
        med = [base_comp[str(2024)][sev][c] for c in CATS]
        e24 = [eu24[sev][c] for c in CATS]
        e23 = [eu23[sev][c] for c in CATS]
        rho24 = spearman(med, e24)
        rho23 = spearman(med, e23)
        top_med = sorted(CATS, key=lambda c: base_comp[str(2024)][sev][c], reverse=True)[:3]
        top_eu24 = sorted(CATS, key=lambda c: eu24[sev][c], reverse=True)[:3]
        top_eu23 = sorted(CATS, key=lambda c: eu23[sev][c], reverse=True)[:3]
        ext[sev] = {
            "spearman_vs_eu27_2024": r4(rho24),
            "spearman_vs_eu27_2023": r4(rho23),
            "top3_restricted_2024": top_med,
            "top3_eu27_2024": top_eu24,
            "top3_eu27_2023": top_eu23,
            "top3_set_equal_eu27_2024": set(top_med) == set(top_eu24),
            "top3_order_equal_eu27_2024": top_med == top_eu24,
            "eu27_2024_share_pp_focus": {c: round(eu24[sev][c] * 100, 2) for c in FOCUS},
            "restricted_median_pp_focus": {c: round(base_comp[str(2024)][sev][c] * 100, 2) for c in FOCUS},
            "diff_pp_focus": {c: round((base_comp[str(2024)][sev][c] - eu24[sev][c]) * 100, 2) for c in FOCUS},
        }
        check(f"external {sev} Spearman vs EU27 2024 > 0.85", rho24 > 0.85, r4(rho24), ">0.85")
        check(f"external {sev} Spearman vs EU27 2023 > 0.85", rho23 > 0.85, r4(rho23), ">0.85")
        check(f"external {sev} top3 set equals EU27 2024 top3", set(top_med) == set(top_eu24),
              (top_med, top_eu24), "equal sets")
        for c in PRIMARY:
            check(f"external paired sign 2024 {c} matches EU27 2024 aggregate sign",
                  sign(base_diff["2024"][c]) == sign(eu24_diff[c]),
                  sign(base_diff["2024"][c]), sign(eu24_diff[c]))
            check(f"external paired sign 2014 {c} matches EU27 2024 aggregate sign",
                  sign(base_diff["2014"][c]) == sign(eu24_diff[c]),
                  sign(base_diff["2014"][c]), sign(eu24_diff[c]))

    ext["eu27_2024_aggregate_paired_diff_pp"] = {c: round(eu24_diff[c] * 100, 2) for c in FOCUS}
    ext["eu27_2024_aggregate_counts"] = {
        "D_GE4": {"total": bench["eu27"]["2024|D_GE4"]["total"], "sum13": bench["eu27"]["2024|D_GE4"]["sum13"],
                  "ninfo_share": round(bench["eu27"]["2024|D_GE4"]["ninfo_share"] * 100, 2)},
        "FAT": {"total": bench["eu27"]["2024|FAT"]["total"], "sum13": bench["eu27"]["2024|FAT"]["sum13"],
                "ninfo_share": round(bench["eu27"]["2024|FAT"]["ninfo_share"] * 100, 2)},
    }
    ext["u1_external_reference"] = {
        "title": u1["external_reference"]["title"],
        "published": u1["external_reference"]["published"],
        "overall_dge4_max_abs_diff_pp": u1_sum.get("overall_dge4_max_abs_diff_pp"),
        "overall_fat_max_abs_diff_pp": u1_sum.get("overall_fat_max_abs_diff_pp"),
        "overall_max_abs_diff_pp": u1_sum.get("overall_max_abs_diff_pp"),
        "sector_max_abs_diff_pp": u1_sum.get("sector_max_abs_diff_pp"),
        "n_checks": u1_sum.get("n_checks"), "n_failed": u1_sum.get("n_failed"),
    }
    # grid vs EU27 summary
    ext["threshold_grid_vs_eu27_2024"] = {
        y: {
            sev: grid_summary[y]["spearman_vs_eu27_2024_range"][sev] for sev in ("D_GE4", "FAT")
        } for y in ("2014", "2024")
    }

    # ---------- write CSV tables ----------
    with open(OUT_S23, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_s23[0].keys()))
        w.writeheader()
        w.writerows(rows_s23)
    with open(OUT_S24, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_s24[0].keys()))
        w.writeheader()
        w.writerows(rows_s24)
    with open(OUT_S25, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_s25[0].keys()))
        w.writeheader()
        w.writerows(rows_s25)

    # ---------- summary ----------
    def focus_loo(blk):
        return {c: {k: blk[c][k] for k in ("baseline", "loo_min", "loo_max", "max_abs_shift_pp",
                                            "influential_unit", "sign_preserved")} for c in FOCUS}

    summary = {
        "n_checks": len(checks),
        "n_failed": sum(1 for c in checks if not c["pass"]),
        "table_s23_rows": len(rows_s23),
        "table_s24_rows": len(rows_s24),
        "table_s25_rows": len(rows_s25),
        "baseline_comp_max_err": round(max_comp_err, 10),
        "baseline_pair_max_err": round(max_pair_err, 10),
        "share_total_identity_max_err": round(max_share_tot_err, 10),
        "loo_focus_2024": {
            "composition_D_GE4": focus_loo(loo_sum["composition_D_GE4_2024"]),
            "composition_FAT": focus_loo(loo_sum["composition_FAT_2024"]),
            "paired": focus_loo(loo_sum["paired_2024"]),
        },
        "loo_focus_2014": {
            "composition_D_GE4": focus_loo(loo_sum["composition_D_GE4_2014"]),
            "composition_FAT": focus_loo(loo_sum["composition_FAT_2014"]),
            "paired": focus_loo(loo_sum["paired_2014"]),
        },
        "loo_change": {"D_GE4": focus_loo(loo_sum["change_D_GE4"]), "FAT": focus_loo(loo_sum["change_FAT"])},
    }

    out = {
        "task": "R-03 content upgrade U3: robustness and sensitivity analyses (JOSE resubmission)",
        "date": "2026-12-30",
        "script": str(Path(__file__).resolve()),
        "inputs": {
            "wrkenv_panel.csv": sha256(PANEL),
            "results_main_restricted_v09.json": sha256(R09),
            "results_stage2.json": sha256(R_STAGE2),
            "results_change_restricted_v027.json": sha256(CHANGE),
            "results_benchmark_eu27_2024_v027.json": sha256(BENCH),
            "upgrade_U1_external_validation.json": sha256(U1),
        },
        "design": {
            "denominator": "13-category sum (SUM13, src_*) for main; official reported TOTAL as comparison",
            "ninfo_cuts": NINFO_CUTS,
            "fat_sum13_thresholds": FAT_THRESHOLDS,
            "grid_cells_per_year": len(NINFO_CUTS) * len(FAT_THRESHOLDS),
            "paired_tests": "Wilcoxon signed-rank, normal approximation with tie correction (stage2 convention)",
            "multiple_testing": "BH q primary; Holm and Bonferroni as alternatives",
        },
        "baseline": {
            "samples": base_sets,
            "max_comp_err": round(max_comp_err, 10),
            "max_pair_err": round(max_pair_err, 10),
        },
        "A_threshold_grid": {
            "rows_s23": len(rows_s23),
            "summary": grid_summary,
            "cells": grid,
        },
        "B_flags": {
            "main_years": flag_out,
            "pooled_2014_2024": pooled_res,
            "low_count_flag_D_GE4": low_flag,
            "stage2_exclude_b_max_err": round(eb_err, 10),
        },
        "C_leave_one_out": {
            "summary_2024": summary["loo_focus_2024"],
            "summary_2014": summary["loo_focus_2014"],
            "summary_change": summary["loo_change"],
            "blocks": loo_sum,
            "rows_s24": len(rows_s24),
        },
        "D_denominator": denom,
        "E_multiple_testing": {
            "families": families,
            "rows_s25": len(rows_s25),
        },
        "F_external": ext,
        "summary": summary,
        "checks": checks,
    }
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print("grid summary:", json.dumps(grid_summary, ensure_ascii=False, indent=1)[:5000])
    print("flags low:", json.dumps(low_flag, ensure_ascii=False))
    print("pooled:", json.dumps(pooled_res, ensure_ascii=False)[:2500])
    print("denom:", json.dumps(denom, ensure_ascii=False, indent=1)[:4000])
    print("families sig:", json.dumps({k: {"sig_counts": v["sig_counts"], "raw": v["raw_sig_categories"],
                                            "bh": v["bh_sig_categories"], "dropped": v["raw_sig_only_dropped_by_bh"]}
                                       for k, v in families.items()}, ensure_ascii=False))
    print("external:", json.dumps(ext, ensure_ascii=False, indent=1))
    if summary["n_failed"]:
        for c in checks:
            if not c["pass"]:
                print("FAIL", c)
        raise SystemExit(1)


if __name__ == "__main__":
    main()

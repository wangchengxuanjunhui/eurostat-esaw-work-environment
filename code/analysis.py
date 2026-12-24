# -*- coding: utf-8 -*-
"""round-010 候选 1（Eurostat ESAW 作业环境构成与严重度梯度 hsw_ph3_02）阶段 2 主分析。

离线只读 `wrkenv_panel.csv`（阶段 2 面板，341 行 × 110 列），按 `分析计划.md` 计算：
  表 1 样本流与分类完整度
  表 2 2024 年主样本作业环境构成（13 类合计主分母与 TOTAL 敏感性分母）
  表 3 2014 年构成与两年排序稳定性
  表 4 合并主样本构成
  表 5 2014 → 2024 同国配对变化
  表 6 同国同年 FAT 减 D_GE4 配对差（2024、2014 与合并）
  表 7 年度轨迹
  表 8 敏感性汇总

输出：results_stage2.json、结果.md
随机种子 20261224，国家整群 bootstrap B=2000，符号翻转置换 20000 次。
不改稿件、台账或投稿锁，不联网。
"""
import csv
import json
import random
import statistics as st
from collections import defaultdict
from math import comb, erf, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
PANEL = HERE / "wrkenv_panel.csv"
OUT_JSON = HERE / "results_stage2.json"
OUT_MD = HERE / "结果.md"

SEED = 20261224
B = 2000
BP = 20000

CATS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT",
        "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
SHORT = {"IND": "ind", "CON": "con", "AGR": "agr", "SERV": "serv", "HLTH": "hlth",
         "PUB": "pub", "HOM_IN": "homin", "SPRT": "sprt", "AIR": "air",
         "UNDGRD": "undgrd", "WTR": "wtr", "HPR": "hpr", "OTH": "oth"}
CN = {
    "IND": "工业场地", "CON": "建筑工地", "AGR": "农林养殖林区",
    "SERV": "商业服务与办公区", "HLTH": "医疗场所", "PUB": "公共区域",
    "HOM_IN": "在住所", "SPRT": "运动场所", "AIR": "空中或高处",
    "UNDGRD": "地下", "WTR": "水面或水上", "HPR": "高压环境", "OTH": "其他未另列",
}
SEVS = ["D_GE4", "FAT"]
TAG = {"D_GE4": "ge4", "FAT": "fat"}
P1 = "PUB"
P2 = "CON"
P3 = "IND"
S2 = "IND"
S3 = "CON"
KEY = ["PUB", "CON", "IND", "AGR", "SERV", "HLTH"]
FOCUS_G = ["IND", "SERV", "PUB", "CON", "AGR", "HLTH"]
FOCUS_F = ["PUB", "CON", "IND", "AGR", "SERV", "HLTH"]


def r6(x):
    return round(x, 6) if x is not None else None


def med(v):
    return st.median(v) if v else None


def q1q3(v):
    if not v:
        return None, None
    sv = sorted(v)
    n = len(sv)
    return sv[int(0.25 * (n - 1))], sv[int(0.75 * (n - 1))]


def pctl(sv, p):
    sv = sorted(sv)
    return sv[int(p * (len(sv) - 1))]


def norm_cdf(z):
    return 0.5 * (1.0 + erf(z / sqrt(2.0)))


def bh_q(pvals):
    items = sorted([(k, p) for k, p in pvals.items() if p is not None], key=lambda t: t[1])
    m = len(items)
    out = {}
    prev = 1.0
    for i in range(m - 1, -1, -1):
        k, p = items[i]
        q = min(prev, p * m / (i + 1))
        prev = q
        out[k] = round(min(1.0, q), 4)
    for k in pvals:
        if k not in out:
            out[k] = None
    return out


def wilcoxon_signed_rank(diffs):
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
        z = (W - mu) / sqrt(var)
        p = 2.0 * (1.0 - norm_cdf(abs(z)))
    return {"n_nonzero": n, "W_plus": round(W, 2), "n_ties": len(ties),
            "z": round(z, 3), "p_two_sided": round(min(1.0, p), 4)}


def perm_mean(diffs, seed=SEED):
    if not diffs:
        return {"n": 0, "p_two_sided": None}
    obs = sum(diffs) / len(diffs)
    rng = random.Random(seed)
    n = len(diffs)
    ge = 0
    for _ in range(BP):
        s = 0.0
        for x in diffs:
            s += -x if rng.random() < 0.5 else x
        if abs(s / n) >= abs(obs) - 1e-15:
            ge += 1
    return {"n": n, "p_two_sided": round((ge + 1) / (BP + 1), 4)}


def perm_median(diffs, seed=SEED):
    if not diffs:
        return {"n": 0, "p_two_sided": None}
    obs = st.median(diffs)
    rng = random.Random(seed + 1)
    n = len(diffs)
    ge = 0
    for _ in range(BP):
        vals = [(-x if rng.random() < 0.5 else x) for x in diffs]
        if abs(st.median(vals)) >= abs(obs) - 1e-15:
            ge += 1
    return {"n": n, "p_two_sided": round((ge + 1) / (BP + 1), 4)}


def sign_test(diffs):
    pos = sum(1 for x in diffs if x > 1e-12)
    neg = sum(1 for x in diffs if x < -1e-12)
    n = pos + neg
    if n == 0:
        return {"n_nonzero": 0, "n_pos": 0, "n_neg": 0, "p_two_sided": None}
    p = 0.0
    for k in range(0, min(pos, neg) + 1):
        p += comb(n, k)
    p = min(1.0, 2.0 * p / (2 ** n))
    return {"n_nonzero": n, "n_pos": pos, "n_neg": neg, "p_two_sided": round(p, 4)}


def test_bundle(diffs, seed=SEED):
    return {
        "n": len(diffs),
        "median": r6(med(diffs)),
        "mean": r6(sum(diffs) / len(diffs)) if diffs else None,
        "wilcoxon": wilcoxon_signed_rank(diffs),
        "permutation": perm_mean(diffs, seed),
        "permutation_median": perm_median(diffs, seed),
        "sign_test": sign_test(diffs),
    }


def cluster_boot_groups(groups, cats, seed=SEED, Bn=B):
    """groups: country -> list[dict(cat -> value)]。整国重抽样，一次抽出的国家供所有 cat 复用。
    返回 {cat: [lo, hi, boot_median]}（原尺度）。"""
    countries = sorted(groups)
    n = len(countries)
    if n == 0:
        return {c: None for c in cats}
    out = {c: [] for c in cats}
    rng = random.Random(seed)
    for _ in range(Bn):
        pick = [countries[rng.randrange(n)] for _ in range(n)]
        for c in cats:
            vals = []
            for g in pick:
                for x in groups[g]:
                    v = x.get(c)
                    if v is not None:
                        vals.append(v)
            out[c].append(st.median(vals) if vals else 0.0)
    return {c: [r6(pctl(out[c], 0.025)), r6(pctl(out[c], 0.975)), r6(st.median(out[c]))] for c in cats}


def spearman(a, b):
    n = len(a)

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
    da = sqrt(sum((x - ma) ** 2 for x in ra))
    db = sqrt(sum((y - mb) ** 2 for y in rb))
    return num / (da * db) if da > 0 and db > 0 else None


def wilson_ci(x, n, z=1.959963984540054):
    if n <= 0:
        return None, None
    p = x / n
    z2 = z * z
    den = 1.0 + z2 / n
    center = (p + z2 / (2.0 * n)) / den
    half = z * sqrt(p * (1.0 - p) / n + z2 / (4.0 * n * n)) / den
    return max(0.0, center - half), min(1.0, center + half)


def load_panel():
    rows = []
    ints = {"year", "flag_b_pair", "main_ge4", "main_fat", "clean_ge4", "clean_fat",
            "complete_pair", "fat_ge20", "fat_ge10", "valid_ge4", "valid_fat",
            "flag_b_ge4", "flag_u_ge4", "flag_e_ge4", "flag_b_fat", "flag_u_fat", "flag_e_fat"}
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


def share_field(cat, sev, denom="sum13"):
    pref = "src" if denom == "sum13" else "share"
    return "%s_%s_%s" % (pref, SHORT[cat], TAG[sev])


def main_rows(rows, sev):
    key = "main_ge4" if sev == "D_GE4" else "main_fat"
    return [r for r in rows if r[key] == 1]


def rows_of(rows, year, sev=None):
    rs = [r for r in rows if r["year"] == year]
    return rs if sev is None else main_rows(rs, sev)


def comp_stats(rs, sev, denom="sum13", with_ci=True, seed=SEED, cat=None):
    cats = cat or CATS
    out = {}
    for c in cats:
        f = share_field(c, sev, denom)
        pairs = [(r["geo"], r[f]) for r in rs if r[f] is not None]
        vals = [v for _, v in pairs]
        q1, q3 = q1q3(vals)
        mn = min(pairs, key=lambda t: t[1]) if pairs else None
        mx = max(pairs, key=lambda t: t[1]) if pairs else None
        out[c] = {
            "n": len(vals), "median": r6(med(vals)), "q1": r6(q1), "q3": r6(q3),
            "min": r6(mn[1]) if mn else None, "min_geo": mn[0] if mn else None,
            "max": r6(mx[1]) if mx else None, "max_geo": mx[0] if mx else None,
        }
    groups = defaultdict(list)
    for r in rs:
        groups[r["geo"]].append({c: r[share_field(c, sev, denom)] for c in cats})
    if with_ci:
        ci = cluster_boot_groups(groups, cats, seed=seed)
        for c in cats:
            out[c]["ci95"] = ci[c][:2] if ci[c] else None
            out[c]["boot_median"] = ci[c][2] if ci[c] else None
    out["n_country_years"] = len(rs)
    out["n_countries"] = len({r["geo"] for r in rs})
    out["ranked"] = sorted(cats, key=lambda c: out[c]["median"] if out[c]["median"] is not None else -1, reverse=True)
    return out


def paired_stats(rows_base, rows_comp, sev, denom="sum13"):
    """同国配对差：comp − base（如 2014 → 2024）。返回每 cat 的差值中位、IQR、升/降数、
    整群 bootstrap、配对检验与 BH q。"""
    fb = share_field(CATS[0], sev, denom)
    fa = {r["geo"]: r for r in rows_base if r[fb] is not None}
    fc = {r["geo"]: r for r in rows_comp if r[fb] is not None}
    common = sorted(set(fa) & set(fc))
    out = {}
    for c in CATS:
        f = share_field(c, sev, denom)
        diffs = {}
        for g in common:
            vb, vc = fa[g][f], fc[g][f]
            if vb is not None and vc is not None:
                diffs[g] = vc - vb
        vals = list(diffs.values())
        q1, q3 = q1q3(vals)
        npos = sum(1 for x in vals if x > 1e-12)
        nneg = sum(1 for x in vals if x < -1e-12)
        nzero = len(vals) - npos - nneg
        groups = {g: [{c: diffs[g]}] for g in diffs}
        ci = cluster_boot_groups(groups, [c], seed=SEED)[c] if vals else None
        tb = test_bundle(vals)
        out[c] = {
            "n": len(vals), "median": r6(med(vals)), "q1": r6(q1), "q3": r6(q3),
            "n_up": npos, "n_down": nneg, "n_zero": nzero,
            "ci95": ci[:2] if ci else None, "boot_median": ci[2] if ci else None,
            "wilcoxon": tb["wilcoxon"], "permutation": tb["permutation"],
            "permutation_median": tb["permutation_median"], "sign_test": tb["sign_test"],
        }
    q = bh_q({c: out[c]["wilcoxon"]["p_two_sided"] for c in CATS})
    for c in CATS:
        out[c]["q_wilcoxon_bh"] = q[c]
    out["n_pairs"] = len(common)
    out["countries_dropped"] = sorted(set(fa) ^ set(fc))
    out["ranked_by_median"] = sorted(CATS, key=lambda c: out[c]["median"] if out[c]["median"] is not None else -1, reverse=True)
    return out


def cross_sev_diff(rs_g, rs_f, denom, seed=SEED):
    """同国同年 FAT 减 D_GE4 份额差（每国一行）。"""
    gm = {r["geo"]: r for r in rs_g}
    fm = {r["geo"]: r for r in rs_f}
    common = sorted(set(gm) & set(fm))
    out = {}
    for c in CATS:
        fg, ff = share_field(c, "D_GE4", denom), share_field(c, "FAT", denom)
        diffs = {}
        for g in common:
            vg, vf = gm[g][fg], fm[g][ff]
            if vg is not None and vf is not None:
                diffs[g] = vf - vg
        vals = list(diffs.values())
        q1, q3 = q1q3(vals)
        nup = sum(1 for x in vals if x > 1e-12)
        ndown = sum(1 for x in vals if x < -1e-12)
        groups = {g: [{c: diffs[g]}] for g in diffs}
        ci = cluster_boot_groups(groups, [c], seed=seed)[c] if vals else None
        tb = test_bundle(vals)
        out[c] = {"n": len(vals), "median": r6(med(vals)), "q1": r6(q1), "q3": r6(q3),
                  "n_up": nup, "n_down": ndown, "n_zero": len(vals) - nup - ndown,
                  "ci95": ci[:2] if ci else None, "boot_median": ci[2] if ci else None,
                  "wilcoxon": tb["wilcoxon"], "permutation": tb["permutation"],
                  "permutation_median": tb["permutation_median"], "sign_test": tb["sign_test"]}
    q = bh_q({c: out[c]["wilcoxon"]["p_two_sided"] for c in CATS})
    for c in CATS:
        out[c]["q_wilcoxon_bh"] = q[c]
    out["n_pairs"] = len(common)
    out["countries_dropped"] = sorted(set(gm) ^ set(fm))
    out["ranked_by_median"] = sorted(CATS, key=lambda c: out[c]["median"] if out[c]["median"] is not None else -1, reverse=True)
    return out


def pooled_cross_sev_diff(rows, denom, seed=SEED):
    """合并全部同国同年同时主样本的配对差（检验单元为国家均值）。"""
    pairs = [r for r in rows if r["main_ge4"] == 1 and r["main_fat"] == 1]
    out = {}
    for c in CATS:
        fg, ff = share_field(c, "D_GE4", denom), share_field(c, "FAT", denom)
        by_country = defaultdict(list)
        vals = []
        for r in pairs:
            vg, vf = r[fg], r[ff]
            if vg is not None and vf is not None:
                d = vf - vg
                vals.append(d)
                by_country[r["geo"]].append(d)
        q1, q3 = q1q3(vals)
        cmean = {g: st.mean(by_country[g]) for g in by_country}
        groups = {g: [{c: d} for d in by_country[g]] for g in sorted(by_country)}
        ci = cluster_boot_groups(groups, [c], seed=seed)[c] if vals else None
        cmv = [cmean[g] for g in sorted(cmean)]
        tb = test_bundle(cmv)
        out[c] = {"n_pairs": len(vals), "median": r6(med(vals)), "q1": r6(q1), "q3": r6(q3),
                  "n_pos": sum(1 for x in vals if x > 1e-12), "n_neg": sum(1 for x in vals if x < -1e-12),
                  "ci95": ci[:2] if ci else None, "boot_median": ci[2] if ci else None,
                  "n_country_units": len(cmv), "country_mean_median": r6(med(cmv)),
                  "country_mean_positive": sum(1 for x in cmv if x > 0),
                  "tests_on_country_means": tb}
    q = bh_q({c: out[c]["tests_on_country_means"]["wilcoxon"]["p_two_sided"] for c in CATS})
    for c in CATS:
        out[c]["q_wilcoxon_bh"] = q[c]
    out["n_pairs"] = len(pairs)
    out["n_countries"] = len({r["geo"] for r in pairs})
    return out


def pct(x, nd=2):
    return ("%." + str(nd) + "f%%") % (x * 100.0)


def pp(x, nd=2):
    return ("%+." + str(nd) + "f pp") % (x * 100.0)


def ci_txt(ci, as_pct=True):
    if not ci:
        return "—"
    lo, hi = ci
    if as_pct:
        return "%s–%s" % (pct(lo), pct(hi))
    return "%s–%s" % (pp(lo), pp(hi))


def fp(p):
    if p is None:
        return "—"
    if p < 0.0001:
        return "<0.0001"
    return ("%.4f" % p)


def fpe(p):
    if p is None:
        return "—"
    return "<0.0001" if p < 0.0001 else ("=%.4f" % p)


def fqe(q):
    if q is None:
        return "—"
    return "<0.0001" if q < 0.0001 else ("=%.4f" % q)


def fq(q):
    if q is None:
        return "—"
    return "<0.0001" if q < 0.0001 else ("%.4f" % q)


def main():
    rows = load_panel()
    years = sorted({r["year"] for r in rows})
    countries = sorted({r["geo"] for r in rows})
    assert len(rows) == 341 and len(countries) == 31 and len(years) == 11
    assert years[0] == 2014 and years[-1] == 2024

    A = []

    def chk(name, a, b=None, c=None):
        if c is not None:
            got, exp = b, c
        else:
            got, exp = a, b
        if exp is None:
            ok, expd = bool(got), True
        elif isinstance(exp, str):
            op = exp
            if op.startswith(">="):
                ok = got >= float(op[2:])
            elif op.startswith("<="):
                ok = got <= float(op[2:])
            elif op.startswith(">"):
                ok = got > float(op[1:])
            elif op.startswith("<"):
                ok = got < float(op[1:])
            else:
                raise ValueError(op)
            expd = op
        else:
            ok, expd = (got == exp), exp
        A.append({"assert": name, "ok": bool(ok), "got": got, "expected": expd})
        if not ok:
            raise AssertionError("%s got=%r exp=%r" % (name, got, expd))

    # ---------------- 1. 样本流与分类完整度
    flow = {"grid": len(rows), "years": [years[0], years[-1]], "n_countries": len(countries)}
    by_year = {}
    for y in years:
        rr = [r for r in rows if r["year"] == y]
        by_year[y] = {
            "total_gt0_ge4": sum(1 for r in rr if (r["total_ge4"] or 0) > 0),
            "total_gt0_fat": sum(1 for r in rr if (r["total_fat"] or 0) > 0),
            "valid_ge4": sum(r["valid_ge4"] for r in rr),
            "valid_fat": sum(r["valid_fat"] for r in rr),
            "clean_ge4": sum(r["clean_ge4"] for r in rr),
            "clean_fat": sum(r["clean_fat"] for r in rr),
            "complete_pair": sum(r["complete_pair"] for r in rr),
            "flag_b_pair": sum(r["flag_b_pair"] for r in rr),
            "flag_b_ge4": sum(r["flag_b_ge4"] for r in rr),
            "flag_b_fat": sum(r["flag_b_fat"] for r in rr),
            "fat_ge20": sum(r["fat_ge20"] for r in rr),
            "fat_ge10": sum(r["fat_ge10"] for r in rr),
        }
    flow["by_year"] = by_year

    def agg_flags(sev, year=None):
        rs = main_rows(rows, sev)
        if year is not None:
            rs = [r for r in rs if r["year"] == year]
        suff = TAG[sev]
        cov = [r["cov_" + suff] for r in rs if r["cov_" + suff] is not None]
        unk = [r["ninfo_share_" + suff] for r in rs if r["ninfo_share_" + suff] is not None]
        resid = [r["resid_share_" + suff] for r in rs if r["resid_share_" + suff] is not None]
        q1c, q3c = q1q3(cov)
        q1u, q3u = q1q3(unk)
        q1r, q3r = q1q3(resid)
        return {
            "n_valid": len(rs),
            "cov": {"median": r6(med(cov)), "q1": r6(q1c), "q3": r6(q3c),
                    "min": r6(min(cov)), "min_geo": min(rs, key=lambda r: r["cov_" + suff])["geo"],
                    "pct_ge_095": r6(sum(1 for x in cov if x >= 0.95) / len(cov))},
            "ninfo_share": {"median": r6(med(unk)), "q1": r6(q1u), "q3": r6(q3u),
                            "max": r6(max(unk)),
                            "max_geo": max(rs, key=lambda r: r["ninfo_share_" + suff])["geo"],
                            "pct_gt_020": r6(sum(1 for x in unk if x > 0.20) / len(unk))},
            "resid_share": {"median": r6(med(resid)), "q1": r6(q1r), "q3": r6(q3r),
                            "pct_le_020": r6(sum(1 for x in resid if x <= 0.20) / len(resid)),
                            "pct_zero": r6(sum(1 for x in resid if x == 0) / len(resid))},
        }

    complete = {sev: agg_flags(sev) for sev in SEVS}
    complete_2024 = {sev: agg_flags(sev, 2024) for sev in SEVS}
    complete_2014 = {sev: agg_flags(sev, 2014) for sev in SEVS}

    def fat_counts(year):
        rs = rows_of(rows, year, "FAT")
        tot = [r["total_fat"] for r in rs]
        return {"median": r6(med(tot)), "min": r6(min(tot)), "max": r6(max(tot)),
                "min_geo": min(rs, key=lambda r: r["total_fat"])["geo"],
                "max_geo": max(rs, key=lambda r: r["total_fat"])["geo"],
                "lt10": sum(1 for x in tot if x < 10), "lt20": sum(1 for x in tot if x < 20),
                "lt30": sum(1 for x in tot if x < 30), "n": len(tot),
                "lt20_geos": sorted(r["geo"] for r in rs if r["total_fat"] < 20),
                "lt10_geos": sorted(r["geo"] for r in rs if r["total_fat"] < 10)}

    fat24_stats = fat_counts(2024)
    fat14_stats = fat_counts(2014)
    unk_gt20 = {
        "ge4": sorted(r["geo"] for r in rows_of(rows, 2024, "D_GE4") if r["ninfo_share_ge4"] > 0.20),
        "fat": sorted(r["geo"] for r in rows_of(rows, 2024, "FAT") if r["ninfo_share_fat"] > 0.20),
        "ge4_2014": sorted(r["geo"] for r in rows_of(rows, 2014, "D_GE4") if r["ninfo_share_ge4"] > 0.20),
        "fat_2014": sorted(r["geo"] for r in rows_of(rows, 2014, "FAT") if r["ninfo_share_fat"] > 0.20),
    }
    bflag_by_year = {str(y): {"ge4": by_year[y]["flag_b_ge4"], "fat": by_year[y]["flag_b_fat"],
                              "pair": by_year[y]["flag_b_pair"]}
                     for y in years if by_year[y]["flag_b_pair"] > 0}

    chk("2024_main_ge4", by_year[2024]["valid_ge4"], 28)
    chk("2024_main_fat", by_year[2024]["valid_fat"], 28)
    chk("2014_main_ge4", by_year[2014]["valid_ge4"], 26)
    chk("2014_main_fat", by_year[2014]["valid_fat"], 26)
    chk("2024_clean_ge4", by_year[2024]["clean_ge4"], 25)
    chk("2024_clean_fat", by_year[2024]["clean_fat"], 17)
    chk("2024_complete_pair", by_year[2024]["complete_pair"], 15)
    chk("2014_clean_ge4", by_year[2014]["clean_ge4"], 23)
    chk("2014_clean_fat", by_year[2014]["clean_fat"], 17)
    chk("2014_complete_pair", by_year[2014]["complete_pair"], 17)
    chk("2020_flag_b", by_year[2020]["flag_b_pair"], 29)
    chk("2014_flag_b", by_year[2014]["flag_b_pair"], 0)
    chk("2024_flag_b", by_year[2024]["flag_b_pair"], 0)
    chk("2024_fat_ge20", by_year[2024]["fat_ge20"], 22)
    chk("2014_fat_ge20", by_year[2014]["fat_ge20"], 22)
    chk("fat24_median", fat24_stats["median"], 42.0)
    chk("fat24_min", fat24_stats["min"], 4.0)
    chk("fat24_max", fat24_stats["max"], 830.0)
    chk("fat24_lt20", fat24_stats["lt20"], 6)
    chk("fat24_lt10", fat24_stats["lt10"], 4)
    chk("fat24_lt20_geos", fat24_stats["lt20_geos"], ["CY", "EE", "IS", "LU", "MT", "SI"])
    chk("fat14_median", fat14_stats["median"], 67.5)
    chk("fat14_lt20", fat14_stats["lt20"], 4)
    chk("unk_gt20_ge4_2024", unk_gt20["ge4"], ["DK", "FR", "NO"])
    chk("unk_gt20_fat_2024", unk_gt20["fat"], ["DK", "FI", "HR", "IE", "IT"])
    chk("unk_gt20_ge4_2014", unk_gt20["ge4_2014"], ["DK", "FR", "NO"])
    chk("unk_gt20_fat_2014", unk_gt20["fat_2014"], ["DK", "FR", "IT", "NO", "SK"])
    chk("unk_2024_ge4_median", round(complete_2024["D_GE4"]["ninfo_share"]["median"], 4), 0.0047)
    chk("unk_2024_fat_median", round(complete_2024["FAT"]["ninfo_share"]["median"], 4), 0.0)
    chk("unk_2024_ge4_max", round(complete_2024["D_GE4"]["ninfo_share"]["max"], 4), 0.8313)
    chk("unk_2024_fat_max", round(complete_2024["FAT"]["ninfo_share"]["max"], 4), 0.8621)
    chk("unk_2014_ge4_max", round(complete_2014["D_GE4"]["ninfo_share"]["max"], 4), 0.8180)
    chk("unk_2014_fat_max", round(complete_2014["FAT"]["ninfo_share"]["max"], 4), 0.7049)

    # ---------------- 2. 2024 年主样本构成（13 类合计主分母与 TOTAL 敏感性分母）
    comp2024 = {"SUM13": {}, "TOTAL": {}}
    for sev in SEVS:
        rs = rows_of(rows, 2024, sev)
        comp2024["SUM13"][sev] = comp_stats(rs, sev, "sum13")
        comp2024["TOTAL"][sev] = comp_stats(rs, sev, "total", with_ci=False)
    rank_consistency = {}
    for tag, yr in (("2024", 2024), ("2014", 2014)):
        for sev in SEVS:
            cc = comp_stats(rows_of(rows, yr, sev), sev, "sum13", with_ci=False)
            tt = comp_stats(rows_of(rows, yr, sev), sev, "total", with_ci=False)
            agree = sum(1 for c in CATS if abs((cc[c]["median"] or 0) - (tt[c]["median"] or 0)) < 1e-12)
            rank_consistency["%s_%s" % (tag, sev)] = {
                "spearman": r6(spearman([cc[c]["median"] for c in CATS], [tt[c]["median"] for c in CATS])),
                "rank_sum13": cc["ranked"], "rank_total": tt["ranked"],
            }

    # ---------------- 3. 2014 年构成与两年排序稳定性
    comp2014 = {"SUM13": {}, "TOTAL": {}}
    for sev in SEVS:
        rs = rows_of(rows, 2014, sev)
        comp2014["SUM13"][sev] = comp_stats(rs, sev, "sum13", with_ci=False)
        comp2014["TOTAL"][sev] = comp_stats(rs, sev, "total", with_ci=False)
    stability = {}
    for sev in SEVS:
        a = comp2014["SUM13"][sev]
        b = comp2024["SUM13"][sev]
        rk14 = {c: i for i, c in enumerate(a["ranked"])}
        rk24 = {c: i for i, c in enumerate(b["ranked"])}
        stability[sev] = {
            "spearman": r6(spearman([a[c]["median"] for c in CATS], [b[c]["median"] for c in CATS])),
            "same_rank_cats": sum(1 for c in CATS if rk14[c] == rk24[c]),
            "max_shift": max(abs(rk14[c] - rk24[c]) for c in CATS),
            "top3_2014": a["ranked"][:3], "top3_2024": b["ranked"][:3],
        }
        chk("stability_spearman_%s" % sev, stability[sev]["spearman"], ">0.85")

    # ---------------- 4. 合并主样本构成
    pooled_comp = {}
    for sev in SEVS:
        rs = main_rows(rows, sev)
        pooled_comp[sev] = comp_stats(rs, sev, "sum13")
        pooled_comp[sev + "_TOTAL"] = comp_stats(rs, sev, "total", with_ci=False)
    chk("pooled_ge4_cy", pooled_comp["D_GE4"]["n_country_years"], 298)
    chk("pooled_fat_cy", pooled_comp["FAT"]["n_country_years"], 298)

    # ---------------- 5. 2014 → 2024 同国配对变化（13 类合计主分母）
    change = {}
    for sev in SEVS:
        b = rows_of(rows, 2014, sev)
        c = rows_of(rows, 2024, sev)
        change[sev] = paired_stats(b, c, sev, "sum13")
    chk("change_pairs_ge4", change["D_GE4"]["n_pairs"], 25)
    chk("change_pairs_fat", change["FAT"]["n_pairs"], 25)

    # ---------------- 6. 同国同年 FAT 减 D_GE4 配对差
    diff_2024 = cross_sev_diff(rows_of(rows, 2024, "D_GE4"), rows_of(rows, 2024, "FAT"), "sum13")
    diff_2014 = cross_sev_diff(rows_of(rows, 2014, "D_GE4"), rows_of(rows, 2014, "FAT"), "sum13")
    diff_pooled = pooled_cross_sev_diff(rows, "sum13")
    chk("diff2024_pairs", diff_2024["n_pairs"], 28)
    chk("diff2014_pairs", diff_2014["n_pairs"], 26)
    chk("diffpooled_pairs", diff_pooled["n_pairs"], 298)
    chk("diffpooled_countries", diff_pooled["n_countries"], 29)

    # ---------------- 7. 年度轨迹（13 类合计主分母，剔除 b 旗标国年，2020 单列）
    traj = {}
    for y in range(2014, 2025):
        yy = {}
        for sev in SEVS:
            rs_all = rows_of(rows, y, sev)
            rs = [r for r in rs_all if r["flag_b_pair"] == 0]
            meds = {}
            for c in CATS:
                f = share_field(c, sev, "sum13")
                v = [r[f] for r in rs if r[f] is not None]
                meds[c] = r6(med(v)) if v else None
            yy[sev] = {"n_main": len(rs_all), "n_flag_b": sum(1 for r in rs_all if r["flag_b_pair"] == 1),
                       "n_used": len(rs), "medians": meds}
        traj[str(y)] = yy
    chk("traj_2020_used_ge4", traj["2020"]["D_GE4"]["n_used"], 1)
    chk("traj_2014_used_ge4", traj["2014"]["D_GE4"]["n_used"], 26)
    chk("traj_2024_used_ge4", traj["2024"]["D_GE4"]["n_used"], 28)

    # ---------------- 8. 敏感性
    sens = {}

    # 8.1 官方上报 TOTAL 分母：2024 与 2014 配对差、2014→2024 配对变化
    sens["total_diff_2024"] = cross_sev_diff(rows_of(rows, 2024, "D_GE4"), rows_of(rows, 2024, "FAT"), "total")
    sens["total_diff_2014"] = cross_sev_diff(rows_of(rows, 2014, "D_GE4"), rows_of(rows, 2014, "FAT"), "total")
    sens["total_change"] = {}
    for sev in SEVS:
        sens["total_change"][sev] = paired_stats(rows_of(rows, 2014, sev), rows_of(rows, 2024, sev), sev, "total")
    chk("total_diff_2024_pairs", sens["total_diff_2024"]["n_pairs"], 28)
    chk("total_diff_2014_pairs", sens["total_diff_2014"]["n_pairs"], 26)

    # 8.2 完整报告子集 clean：2024 与 2014 构成
    sens["clean"] = {}
    for tag, yr in (("2024", 2024), ("2014", 2014)):
        sens["clean"][tag] = {}
        for sev, flag in (("D_GE4", "clean_ge4"), ("FAT", "clean_fat")):
            rs = [r for r in rows if r["year"] == yr and r[flag] == 1]
            sens["clean"][tag][sev] = {"n": len(rs), "n_countries": len({r["geo"] for r in rs})}
            for c in KEY:
                f = share_field(c, sev, "sum13")
                sens["clean"][tag][sev][c] = r6(med([r[f] for r in rs if r[f] is not None]))
    chk("clean_2024_ge4_n", sens["clean"]["2024"]["D_GE4"]["n"], 25)
    chk("clean_2024_fat_n", sens["clean"]["2024"]["FAT"]["n"], 17)
    chk("clean_2014_ge4_n", sens["clean"]["2014"]["D_GE4"]["n"], 23)
    chk("clean_2014_fat_n", sens["clean"]["2014"]["FAT"]["n"], 17)

    # 8.3 complete_pair 子集：2024 与 2014 重跑 P1 至 P3，两年均 complete 的配对变化
    sens["complete_pair"] = {}
    for tag, yr in (("2024", 2024), ("2014", 2014)):
        rs = {r["geo"]: r for r in rows if r["year"] == yr and r["complete_pair"] == 1}
        sens["complete_pair"][tag] = {"n": len(rs)}
        for c in (P1, P2, P3):
            fg, ff = share_field(c, "D_GE4", "sum13"), share_field(c, "FAT", "sum13")
            diffs = {g: rs[g][ff] - rs[g][fg] for g in rs
                     if rs[g][ff] is not None and rs[g][fg] is not None}
            vals = list(diffs.values())
            groups = {g: [{c: diffs[g]}] for g in diffs}
            ci = cluster_boot_groups(groups, [c], seed=SEED)[c] if vals else None
            sens["complete_pair"][tag][c] = {
                "n": len(vals), "median": r6(med(vals)),
                "n_pos": sum(1 for x in vals if x > 0), "n_neg": sum(1 for x in vals if x < 0),
                "ci95": ci[:2] if ci else None,
                "wilcoxon_p": wilcoxon_signed_rank(vals)["p_two_sided"]}
        chk("complete_pair_%s_n" % tag, sens["complete_pair"][tag]["n"], 15 if tag == "2024" else 17)
    cp14 = {r["geo"]: r for r in rows if r["year"] == 2014 and r["complete_pair"] == 1}
    cp24 = {r["geo"]: r for r in rows if r["year"] == 2024 and r["complete_pair"] == 1}
    cp_common = sorted(set(cp14) & set(cp24))
    sens["complete_pair_change"] = {"n_pairs": len(cp_common), "countries": cp_common}
    for sev, cat in (("D_GE4", S2), ("FAT", S3)):
        f = share_field(cat, sev, "sum13")
        vals = [cp24[g][f] - cp14[g][f] for g in cp_common if cp14[g][f] is not None and cp24[g][f] is not None]
        sens["complete_pair_change"]["%s_%s" % (sev, cat)] = {
            "n": len(vals), "median": r6(med(vals)) if vals else None,
            "n_up": sum(1 for x in vals if x > 0), "n_down": sum(1 for x in vals if x < 0),
        }
    chk("complete_pair_change_n", sens["complete_pair_change"]["n_pairs"], 13)

    # 8.4 fat_ge20 子集：2024 与 2014 重跑 P1 至 P3 配对差
    sens["fat_ge20"] = {}
    for tag, yr in (("2024", 2024), ("2014", 2014)):
        rs = rows_of(rows, yr, "D_GE4")
        rf = [r for r in rows if r["year"] == yr and r["fat_ge20"] == 1]
        gd = {r["geo"]: r for r in rs}
        fd = {r["geo"]: r for r in rf}
        common = sorted(set(gd) & set(fd))
        sens["fat_ge20"][tag] = {"n_fat": len(rf), "n_pairs": len(common)}
        for c in (P1, P2, P3):
            fg, ff = share_field(c, "D_GE4", "sum13"), share_field(c, "FAT", "sum13")
            diffs = {g: fd[g][ff] - gd[g][fg] for g in common if fd[g][ff] is not None and gd[g][fg] is not None}
            vals = list(diffs.values())
            groups = {g: [{c: diffs[g]}] for g in diffs}
            ci = cluster_boot_groups(groups, [c], seed=SEED)[c] if vals else None
            sens["fat_ge20"][tag][c] = {
                "n": len(vals), "median": r6(med(vals)),
                "n_pos": sum(1 for x in vals if x > 0), "n_neg": sum(1 for x in vals if x < 0),
                "ci95": ci[:2] if ci else None,
                "wilcoxon_p": wilcoxon_signed_rank(vals)["p_two_sided"]}
        chk("fat_ge20_%s_n" % tag, sens["fat_ge20"][tag]["n_fat"], 22)
        chk("fat_ge20_%s_pairs" % tag, sens["fat_ge20"][tag]["n_pairs"], 22)

    # 8.5 b 旗标：合并主样本剔除 b 旗标国年，2020 单列
    rows_nb = [r for r in rows if r["flag_b_pair"] == 0]
    sens["exclude_b_pooled"] = pooled_cross_sev_diff(rows_nb, "sum13")
    d2020 = cross_sev_diff(rows_of(rows, 2020, "D_GE4"), rows_of(rows, 2020, "FAT"), "sum13")
    sens["year_2020"] = {"n_pairs": d2020["n_pairs"],
                         P1: {"median": d2020[P1]["median"], "n_pos": d2020[P1]["n_up"], "n_neg": d2020[P1]["n_down"]},
                         P2: {"median": d2020[P2]["median"], "n_pos": d2020[P2]["n_up"], "n_neg": d2020[P2]["n_down"]},
                         P3: {"median": d2020[P3]["median"], "n_pos": d2020[P3]["n_up"], "n_neg": d2020[P3]["n_down"]}}
    chk("exclude_b_pairs", sens["exclude_b_pooled"]["n_pairs"], 264)

    # 8.6 固定 25 国共同面板：2024 构成、2024 配对差与 2014→2024 配对变化（变化本身即 25 国）
    common25 = sorted(set(r["geo"] for r in rows_of(rows, 2014, "D_GE4")) & set(r["geo"] for r in rows_of(rows, 2024, "D_GE4")))
    sens["fixed25"] = {"countries": common25, "n": len(common25)}
    for sev in SEVS:
        rs = [r for r in rows_of(rows, 2024, sev) if r["geo"] in common25]
        sens["fixed25"][sev] = {"n": len(rs)}
        for c in KEY:
            f = share_field(c, sev, "sum13")
            sens["fixed25"][sev][c] = r6(med([r[f] for r in rs if r[f] is not None]))
    chk("fixed25_n", sens["fixed25"]["n"], 25)

    # 8.7 2014 与 2024 配对差方向一致性（S1 重复 P1 至 P3）
    cats_med = {c: (diff_2014[c]["median"], diff_2024[c]["median"]) for c in CATS}
    agree = sum(1 for c in CATS if cats_med[c][0] is not None and cats_med[c][1] is not None
                and cats_med[c][0] * cats_med[c][1] > 0)
    sens["direction_consistency_2014_2024"] = {
        "sign_agree_cats": agree, "n_cats": len(CATS),
        "spearman": r6(spearman([cats_med[c][0] for c in CATS], [cats_med[c][1] for c in CATS])),
        "S1_2014": {c: {"median": diff_2014[c]["median"], "n_up": diff_2014[c]["n_up"],
                        "n_down": diff_2014[c]["n_down"],
                        "wilcoxon_p": diff_2014[c]["wilcoxon"]["p_two_sided"]} for c in (P1, P2, P3)},
    }
    chk("dir_sign_agree", agree, ">=10")

    # 8.8 计数加权（以 FAT TOTAL 为权）的 2024 年配对差均值与 bootstrap 区间
    r24f = {r["geo"]: r for r in rows_of(rows, 2024, "FAT")}
    r24g = {r["geo"]: r for r in rows_of(rows, 2024, "D_GE4")}
    sens["count_weighted_2024"] = {"n": 0}
    common = sorted(set(r24f) & set(r24g))
    sens["count_weighted_2024"]["n"] = len(common)
    for c in (P1, P2, P3, "SERV"):
        fg, ff = share_field(c, "D_GE4", "sum13"), share_field(c, "FAT", "sum13")
        vals, wts = [], []
        for g in common:
            if r24g[g][fg] is not None and r24f[g][ff] is not None:
                vals.append(r24f[g][ff] - r24g[g][fg])
                wts.append(r24f[g]["total_fat"])
        wmean = sum(w * v for w, v in zip(wts, vals)) / sum(wts) if vals else None
        rng = random.Random(SEED)
        boot = []
        for _ in range(B):
            idx = [rng.randrange(len(vals)) for _ in range(len(vals))]
            sw = sum(wts[i] for i in idx)
            boot.append(sum(wts[i] * vals[i] for i in idx) / sw if sw > 0 else 0.0)
        sens["count_weighted_2024"][c] = {
            "weighted_mean": r6(wmean),
            "ci95": [r6(pctl(boot, 0.025)), r6(pctl(boot, 0.975))],
            "unweighted_median": diff_2024[c]["median"],
        }
    chk("count_weighted_n", sens["count_weighted_2024"]["n"], 28)

    # 8.9 FAT 国家份额 Wilson 二项 95% 区间（2024 年，描述性）
    wil = {}
    for c in (P1, P2, P3):
        cnt_f = "n_%s_fat" % SHORT[c]
        rows_w = []
        for r in rows_of(rows, 2024, "FAT"):
            x = r[cnt_f]
            n = r["sum13_fat"]
            if x is None or n is None or n <= 0:
                continue
            lo, hi = wilson_ci(x, n)
            rows_w.append({"geo": r["geo"], "x": int(round(x)), "n": int(round(n)),
                           "share": r6(x / n), "lo": r6(lo), "hi": r6(hi)})
        ge40 = [w for w in rows_w if w["share"] >= 0.40]
        wil[c] = {
            "n_countries": len(rows_w),
            "n_ge_40": len(ge40),
            "n_ge_40_lo_below_40": sum(1 for w in ge40 if w["lo"] < 0.40),
            "min_n": min(w["n"] for w in rows_w) if rows_w else None,
            "n_n_lt_20": sum(1 for w in rows_w if w["n"] < 20),
            "countries": rows_w,
        }
    sens["wilson_2024"] = wil
    chk("wilson_pub_ge40", wil[P1]["n_ge_40"], 5)

    # ---------------- 组装结果
    res = {
        "generated": "2026-12-24",
        "dataset": "hsw_ph3_02 (Eurostat ESAW, NR, NACE TOTAL, 2014-2024, 31 countries)",
        "seed": SEED, "bootstrap_B": B, "permutation_B": BP,
        "spec": {
            "categories": CATS, "names_cn": CN,
            "main_denominator": "sum of 13 categories (src_*)",
            "sensitivity_denominator": "official reported TOTAL (share_*)",
            "valid": "TOTAL>0 and sum13>0",
            "clean_ge4": "valid and NINFO share<=0.20",
            "clean_fat": "valid and NINFO share<=0.20 and FAT TOTAL>=20",
            "prespecified": {
                "P1": "2024 FAT-D_GE4 PUB share diff",
                "P2": "2024 FAT-D_GE4 CON share diff",
                "P3": "2024 FAT-D_GE4 IND share diff",
                "S1": "2014 repeat of P1-P3",
                "S2": "2014-2024 D_GE4 IND paired change",
                "S3": "2014-2024 FAT CON paired change",
            },
            "bh_family": "13 categories per family, Wilcoxon p",
        },
        "sample_flow": flow,
        "completeness": complete,
        "completeness_2024": complete_2024,
        "completeness_2014": complete_2014,
        "fat_2024_counts": fat24_stats,
        "fat_2014_counts": fat14_stats,
        "unk_gt20": unk_gt20,
        "bflag_by_year": bflag_by_year,
        "composition_2024": comp2024,
        "composition_2014": comp2014,
        "rank_consistency": rank_consistency,
        "stability_2014_2024": stability,
        "composition_pooled": pooled_comp,
        "change_2014_2024": change,
        "diff_fat_minus_ge4": {"2024": diff_2024, "2014": diff_2014, "pooled": diff_pooled},
        "trajectory": traj,
        "sensitivity": sens,
    }

    # ---------------- 关键断言：与阶段 1 JSON 及数据字典 §7 数字逐项对账
    g24 = comp2024["SUM13"]["D_GE4"]
    f24 = comp2024["SUM13"]["FAT"]
    chk("2024_ge4_IND_med", round(g24["IND"]["median"], 4), 0.3795)
    chk("2024_ge4_SERV_med", round(g24["SERV"]["median"], 4), 0.1928)
    chk("2024_ge4_PUB_med", round(g24["PUB"]["median"], 4), 0.1383)
    chk("2024_fat_PUB_med", round(f24["PUB"]["median"], 4), 0.2714)
    chk("2024_fat_IND_med", round(f24["IND"]["median"], 4), 0.2152)
    chk("2024_fat_CON_med", round(f24["CON"]["median"], 4), 0.2149)
    chk("2024_fat_AGR_med", round(f24["AGR"]["median"], 4), 0.0909)
    chk("2014_ge4_IND_med", round(comp2014["SUM13"]["D_GE4"]["IND"]["median"], 4), 0.3706)
    chk("2014_fat_PUB_med", round(comp2014["SUM13"]["FAT"]["PUB"]["median"], 4), 0.3475)
    chk("2014_fat_CON_med", round(comp2014["SUM13"]["FAT"]["CON"]["median"], 4), 0.1863)
    chk("2024_diff_PUB_p1", round(diff_2024[P1]["median"], 4), 0.1395)
    chk("2024_diff_PUB_nup", diff_2024[P1]["n_up"], 24)
    chk("2024_diff_CON_p2", round(diff_2024[P2]["median"], 4), 0.1086)
    chk("2024_diff_CON_nup", diff_2024[P2]["n_up"], 24)
    chk("2024_diff_IND_p3", round(diff_2024[P3]["median"], 4), -0.1670)
    chk("2024_diff_IND_nup", diff_2024[P3]["n_up"], 2)
    chk("2024_diff_AGR", round(diff_2024["AGR"]["median"], 4), 0.0481)
    chk("2024_diff_SERV", round(diff_2024["SERV"]["median"], 4), -0.1425)
    chk("2024_diff_HLTH", round(diff_2024["HLTH"]["median"], 4), -0.0569)
    chk("2014_diff_PUB_s1", round(diff_2014[P1]["median"], 4), 0.1760)
    chk("2014_diff_PUB_nup", diff_2014[P1]["n_up"], 23)
    chk("2014_diff_CON_s1", round(diff_2014[P2]["median"], 4), 0.0822)
    chk("2014_diff_CON_nup", diff_2014[P2]["n_up"], 20)
    chk("2014_diff_IND_s1", round(diff_2014[P3]["median"], 4), -0.1981)
    chk("2014_diff_IND_nup", diff_2014[P3]["n_up"], 1)
    chk("change_ge4_IND_s2", round(change["D_GE4"][S2]["median"], 4), -0.0053)
    chk("change_ge4_IND_up", change["D_GE4"][S2]["n_up"], 11)
    chk("change_ge4_IND_down", change["D_GE4"][S2]["n_down"], 13)
    chk("change_ge4_CON", round(change["D_GE4"][P2]["median"], 4), -0.0053)
    chk("change_ge4_PUB", round(change["D_GE4"][P1]["median"], 4), -0.0050)
    chk("change_ge4_SERV", round(change["D_GE4"]["SERV"]["median"], 4), 0.0079)
    chk("change_ge4_HLTH", round(change["D_GE4"]["HLTH"]["median"], 4), 0.0108)
    chk("change_fat_CON_s3", round(change["FAT"][S3]["median"], 4), 0.0150)
    chk("change_fat_CON_up", change["FAT"][S3]["n_up"], 15)
    chk("change_fat_CON_down", change["FAT"][S3]["n_down"], 9)
    chk("change_fat_PUB", round(change["FAT"][P1]["median"], 4), -0.0125)
    chk("change_fat_AGR", round(change["FAT"]["AGR"]["median"], 4), 0.0089)

    s13 = sum(g24[c]["median"] for c in CATS)
    chk("sum_medians_sanity", 0.7 < s13 < 1.05)

    fails = [a for a in A if not a["ok"]]
    res["assertions"] = {"total": len(A), "failed": len(fails), "items": A}

    OUT_JSON.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")

    md = build_md(res, A)
    OUT_MD.write_text(md, encoding="utf-8")

    print("assertions total=%d failed=%d" % (len(A), len(fails)))
    print("wrote", OUT_JSON.name, "and", OUT_MD.name)
    print("2024 ge4 n=%d fat n=%d" % (comp2024["SUM13"]["D_GE4"]["n_country_years"], comp2024["SUM13"]["FAT"]["n_country_years"]))
    print("2024 ge4 top:", [(c, pct(g24[c]["median"])) for c in g24["ranked"][:5]])
    print("2024 fat top:", [(c, pct(f24[c]["median"])) for c in f24["ranked"][:5]])
    for c, nm in ((P1, "P1"), (P2, "P2"), (P3, "P3")):
        x = diff_2024[c]
        print("%s 2024 %s: %s %d/%d CI %s q %s" % (nm, c, pp(x["median"]), x["n_up"], x["n"], ci_txt(x["ci95"], False), fq(x["q_wilcoxon_bh"])))
    print("S2 D_GE4 IND change:", pp(change["D_GE4"][S2]["median"]), "%d/%d" % (change["D_GE4"][S2]["n_up"], change["D_GE4"][S2]["n_down"]),
          "CI", ci_txt(change["D_GE4"][S2]["ci95"], False), "p", fp(change["D_GE4"][S2]["wilcoxon"]["p_two_sided"]))
    print("S3 FAT CON change:", pp(change["FAT"][S3]["median"]), "%d/%d" % (change["FAT"][S3]["n_up"], change["FAT"][S3]["n_down"]),
          "CI", ci_txt(change["FAT"][S3]["ci95"], False), "p", fp(change["FAT"][S3]["wilcoxon"]["p_two_sided"]))
    print("pooled pairs:", diff_pooled["n_pairs"], "countries:", diff_pooled["n_countries"])


def build_md(res, A):
    F = res["sample_flow"]
    C = res["completeness"]
    comp = res["composition_2024"]["SUM13"]
    comp14 = res["composition_2014"]["SUM13"]
    pooled = res["composition_pooled"]
    ch = res["change_2014_2024"]
    df = res["diff_fat_minus_ge4"]
    traj = res["trajectory"]
    sens = res["sensitivity"]
    L = []
    A1 = L.append

    A1("# 阶段 2 · 结果：Eurostat ESAW 作业环境构成与严重度梯度（hsw_ph3_02）")
    A1("")
    A1("> 2026-12-24 ｜ 数据：Eurostat `hsw_ph3_02` NR，NACE TOTAL，2014–2024，31 国 ｜ 脚本：`analysis.py` ｜ 结果文件：`results_stage2.json` ｜ 面板：`wrkenv_panel.csv` ｜ 构建：`build_wrkenv_panel.py`")
    A1("> 口径：13 个作业环境（12 个场所类别加 OTH），13 类合计为主分母，官方上报 TOTAL 为敏感性分母。主样本 valid 为 TOTAL 大于 0 且 13 类合计大于 0，不设 NINFO 与计数硬门槛并全量报告 NINFO 份额。完整报告子集 clean_ge4 为 NINFO 不超过 20%，clean_fat 另需 FAT TOTAL 不少于 20 起。国家整群 bootstrap B=2000，seed=20261224，置换 20000 次。")
    A1("")

    A1("## 1. 样本流与分类完整度")
    A1("")
    A1("- 网格 31 国 × 11 年（2014–2024）= 341 个国年。")
    A1("")
    A1("| 年份 | main_ge4 | main_fat | clean_ge4 | clean_fat | complete_pair | flag_b_pair | fat_ge20 |")
    A1("|---|---|---|---|---|---|---|---|")
    for y in [2014, 2016, 2018, 2020, 2022, 2024]:
        b = F["by_year"][y]
        A1("| %d | %d | %d | %d | %d | %d | %d | %d |" % (y, b["valid_ge4"], b["valid_fat"], b["clean_ge4"],
                                                        b["clean_fat"], b["complete_pair"], b["flag_b_pair"], b["fat_ge20"]))
    A1("")
    A1("- 2014 年主样本 D_GE4 与 FAT 各 26 国（缺 BE、EL、FI、IS、SE），2024 年各 28 国（缺 BE、SE、UK）。BE 与 SE 全期为 TOTAL 等于 NINFO、13 类合计为零，不进 valid。两年均有效 25 国，与全期有效 25 国相同。")
    A1("- 覆盖比（13 类合计 / TOTAL）：D_GE4 中位 %s（Q1 %s，Q3 %s），最低 %s %s，不低于 0.95 的国年占 %s。FAT 中位 %s（Q1 %s，Q3 %s），最低 %s %s，不低于 0.95 占 %s。" % (
        pct(C["D_GE4"]["cov"]["median"]), pct(C["D_GE4"]["cov"]["q1"]), pct(C["D_GE4"]["cov"]["q3"]),
        C["D_GE4"]["cov"]["min_geo"], pct(C["D_GE4"]["cov"]["min"]), pct(C["D_GE4"]["cov"]["pct_ge_095"]),
        pct(C["FAT"]["cov"]["median"]), pct(C["FAT"]["cov"]["q1"]), pct(C["FAT"]["cov"]["q3"]),
        C["FAT"]["cov"]["min_geo"], pct(C["FAT"]["cov"]["min"]), pct(C["FAT"]["cov"]["pct_ge_095"])))
    A1("- NINFO 份额（全部主样本国年）：D_GE4 中位 %s（Q3 %s），超 20%% 占 %s。FAT 中位 %s（Q3 %s），超 20%% 占 %s。" % (
        pct(C["D_GE4"]["ninfo_share"]["median"]), pct(C["D_GE4"]["ninfo_share"]["q3"]),
        pct(C["D_GE4"]["ninfo_share"]["pct_gt_020"]), pct(C["FAT"]["ninfo_share"]["median"]),
        pct(C["FAT"]["ninfo_share"]["q3"]), pct(C["FAT"]["ninfo_share"]["pct_gt_020"])))
    C24 = res["completeness_2024"]
    C14 = res["completeness_2014"]
    A1("- 2024 年 NINFO 份额：D_GE4 中位 %s，最大 %s（%s），超 20%% 占 %s。FAT 中位 %s，最大 %s（%s），超 20%% 占 %s。2014 年最大值为 D_GE4 %s（%s）与 FAT %s（%s）。" % (
        pct(C24["D_GE4"]["ninfo_share"]["median"]), pct(C24["D_GE4"]["ninfo_share"]["max"]), C24["D_GE4"]["ninfo_share"]["max_geo"],
        pct(C24["D_GE4"]["ninfo_share"]["pct_gt_020"]), pct(C24["FAT"]["ninfo_share"]["median"]),
        pct(C24["FAT"]["ninfo_share"]["max"]), C24["FAT"]["ninfo_share"]["max_geo"],
        pct(C24["FAT"]["ninfo_share"]["pct_gt_020"]),
        pct(C14["D_GE4"]["ninfo_share"]["max"]), C14["D_GE4"]["ninfo_share"]["max_geo"],
        pct(C14["FAT"]["ninfo_share"]["max"]), C14["FAT"]["ninfo_share"]["max_geo"]))
    A1("- 残差份额（TOTAL 减 13 类合计减 NINFO）：D_GE4 中位 %s（Q3 %s），不超过 20%% 占 %s。FAT 中位 %s（Q3 %s），不超过 20%% 占 %s。" % (
        pct(C["D_GE4"]["resid_share"]["median"]), pct(C["D_GE4"]["resid_share"]["q3"]),
        pct(C["D_GE4"]["resid_share"]["pct_le_020"]), pct(C["FAT"]["resid_share"]["median"]),
        pct(C["FAT"]["resid_share"]["q3"]), pct(C["FAT"]["resid_share"]["pct_le_020"])))
    bf = res["bflag_by_year"]
    A1("- b 旗标国年（pair）：%s。2014 与 2024 无 b 旗标。" % "，".join("%s 年 %d 国" % (k, bf[k]["pair"]) for k in sorted(bf)))
    A1("- 2024 年 FAT 主样本计数（28 国）：中位 %d 起，最小 %d 起（%s），最大 %d 起（%s），低于 10 起 %d 国（%s），低于 20 起 %d 国（%s）。" % (
        res["fat_2024_counts"]["median"], res["fat_2024_counts"]["min"], res["fat_2024_counts"]["min_geo"],
        res["fat_2024_counts"]["max"], res["fat_2024_counts"]["max_geo"],
        res["fat_2024_counts"]["lt10"], "、".join(res["fat_2024_counts"]["lt10_geos"]),
        res["fat_2024_counts"]["lt20"], "、".join(res["fat_2024_counts"]["lt20_geos"])))
    A1("- 2014 年 FAT 主样本中位 %s 起，低于 20 起 %d 国。2024 年 NINFO 超过 20%% 的国家：D_GE4 %s，FAT %s。2014 年分别为 D_GE4 %s，FAT %s。" % (
        res["fat_2014_counts"]["median"], res["fat_2014_counts"]["lt20"],
        "、".join(res["unk_gt20"]["ge4"]), "、".join(res["unk_gt20"]["fat"]),
        "、".join(res["unk_gt20"]["ge4_2014"]), "、".join(res["unk_gt20"]["fat_2014"])))
    A1("")

    A1("## 2. 2024 年主样本作业环境构成（13 类合计主分母）")
    for sev, lab in (("D_GE4", "非致死 D_GE4（28 国）"), ("FAT", "致死 FAT（28 国）")):
        m = comp[sev]
        A1("")
        A1("### 2.%d %s" % (1 if sev == "D_GE4" else 2, lab))
        A1("")
        A1("| 作业环境 | 中位份额 | Q1–Q3 | bootstrap 95% CI | 最低国家 | 最高国家 |")
        A1("|---|---|---|---|---|---|")
        for c in m["ranked"]:
            x = m[c]
            A1("| %s %s | %s | %s–%s | %s | %s %s | %s %s |" % (
                c, CN[c], pct(x["median"]), pct(x["q1"]), pct(x["q3"]), ci_txt(x["ci95"]),
                x["min_geo"], pct(x["min"]), x["max_geo"], pct(x["max"])))
        A1("")
        A1("排序为 " + " > ".join(m["ranked"]) + "。")
    A1("")
    A1("- 官方上报 TOTAL 分母敏感性（2024 年）：D_GE4 中位 " + "，".join(
        "%s %s" % (c, pct(res["composition_2024"]["TOTAL"]["D_GE4"][c]["median"])) for c in res["composition_2024"]["TOTAL"]["D_GE4"]["ranked"][:5]) +
        "。FAT 中位 " + "，".join(
        "%s %s" % (c, pct(res["composition_2024"]["TOTAL"]["FAT"][c]["median"])) for c in res["composition_2024"]["TOTAL"]["FAT"]["ranked"][:5]) + "。")
    for sev in SEVS:
        rc = res["rank_consistency"]["2024_" + sev]
        A1("- 2024 年 %s 的 13 类合计主分母与 TOTAL 分母秩次：Spearman ρ=%s。" % (sev, "%.3f" % rc["spearman"]))
    A1("")

    A1("## 3. 2014 年构成与两年排序稳定性")
    A1("")
    for sev in SEVS:
        m = comp14[sev]
        A1("### 3.%d 2014 年 %s（%d 国，13 类合计主分母）" % (1 if sev == "D_GE4" else 2, sev, m["n_countries"]))
        A1("")
        A1("| 作业环境 | 中位份额 | Q1–Q3 | 最低国家 | 最高国家 |")
        A1("|---|---|---|---|---|")
        for c in m["ranked"]:
            x = m[c]
            A1("| %s %s | %s | %s–%s | %s %s | %s %s |" % (
                c, CN[c], pct(x["median"]), pct(x["q1"]), pct(x["q3"]),
                x["min_geo"], pct(x["min"]), x["max_geo"], pct(x["max"])))
        A1("")
    A1("- 两年中位份额排序稳定性（13 类合计主分母）：D_GE4 Spearman ρ=%s，2014 前三 %s，2024 前三 %s。FAT ρ=%s，2014 前三 %s，2024 前三 %s。" % (
        "%.3f" % res["stability_2014_2024"]["D_GE4"]["spearman"], "、".join(res["stability_2014_2024"]["D_GE4"]["top3_2014"]),
        "、".join(res["stability_2014_2024"]["D_GE4"]["top3_2024"]),
        "%.3f" % res["stability_2014_2024"]["FAT"]["spearman"], "、".join(res["stability_2014_2024"]["FAT"]["top3_2014"]),
        "、".join(res["stability_2014_2024"]["FAT"]["top3_2024"])))
    A1("")

    A1("## 4. 合并主样本构成")
    A1("")
    for sev in SEVS:
        m = pooled[sev]
        A1("### 4.%d 合并主样本 %s（%d 国年，%d 国，2014–2024，13 类合计主分母）" % (
            1 if sev == "D_GE4" else 2, sev, m["n_country_years"], m["n_countries"]))
        A1("")
        A1("| 作业环境 | 中位份额 | Q1–Q3 | bootstrap 95% CI |")
        A1("|---|---|---|---|")
        for c in m["ranked"]:
            x = m[c]
            A1("| %s %s | %s | %s–%s | %s |" % (c, CN[c], pct(x["median"]), pct(x["q1"]), pct(x["q3"]), ci_txt(x["ci95"])))
        A1("")
    A1("")

    A1("## 5. 2014 → 2024 同国配对变化（13 类合计主分母，25 对）")
    for sev, lab in (("D_GE4", "非致死 D_GE4"), ("FAT", "致死 FAT")):
        d = ch[sev]
        A1("")
        A1("### 5.%d %s" % (1 if sev == "D_GE4" else 2, lab))
        A1("")
        A1("| 作业环境 | 差值中位 | Q1–Q3 | 升 / 降 | bootstrap 95% CI | Wilcoxon p | BH q |")
        A1("|---|---|---|---|---|---|---|")
        for c in d["ranked_by_median"]:
            x = d[c]
            A1("| %s %s | %s | %s–%s | %d / %d | %s | %s | %s |" % (
                c, CN[c], pp(x["median"]), pp(x["q1"]), pp(x["q3"]), x["n_up"], x["n_down"],
                ci_txt(x["ci95"], False), fp(x["wilcoxon"]["p_two_sided"]), fq(x["q_wilcoxon_bh"])))
        A1("")
        if sev == "D_GE4":
            x = d[S2]
            A1("- 次要预指定 S2（D_GE4 工业场地 IND 2014 至 2024 变化）：中位 %s（CI %s），%d 国升、%d 国降，Wilcoxon p%s，置换均值 p%s，置换中位 p%s，符号检验 p%s，BH q %s。" % (
                pp(x["median"]), ci_txt(x["ci95"], False), x["n_up"], x["n_down"], fpe(x["wilcoxon"]["p_two_sided"]),
                fpe(x["permutation"]["p_two_sided"]), fpe(x["permutation_median"]["p_two_sided"]),
                fpe(x["sign_test"]["p_two_sided"]), fqe(x["q_wilcoxon_bh"])))
        else:
            x = d[S3]
            A1("- 次要预指定 S3（FAT 建筑工地 CON 2014 至 2024 变化）：中位 %s（CI %s），%d 国升、%d 国降，Wilcoxon p%s，置换均值 p%s，置换中位 p%s，符号检验 p%s，BH q %s。" % (
                pp(x["median"]), ci_txt(x["ci95"], False), x["n_up"], x["n_down"], fpe(x["wilcoxon"]["p_two_sided"]),
                fpe(x["permutation"]["p_two_sided"]), fpe(x["permutation_median"]["p_two_sided"]),
                fpe(x["sign_test"]["p_two_sided"]), fqe(x["q_wilcoxon_bh"])))
    A1("")
    A1("- TOTAL 分母敏感性：D_GE4 IND 变化 %s（%d 升 %d 降，p%s），FAT CON 变化 %s（%d 升 %d 降，p%s）。完整配对见第 8.1 节。" % (
        pp(sens["total_change"]["D_GE4"][S2]["median"]), sens["total_change"]["D_GE4"][S2]["n_up"],
        sens["total_change"]["D_GE4"][S2]["n_down"], fp(sens["total_change"]["D_GE4"][S2]["wilcoxon"]["p_two_sided"]),
        pp(sens["total_change"]["FAT"][S3]["median"]), sens["total_change"]["FAT"][S3]["n_up"],
        sens["total_change"]["FAT"][S3]["n_down"], fp(sens["total_change"]["FAT"][S3]["wilcoxon"]["p_two_sided"])))
    A1("")

    A1("## 6. 同国同年 FAT 减 D_GE4 配对差（13 类合计主分母）")
    for tag, lab in (("2024", "2024 年，28 对"), ("2014", "2014 年，26 对")):
        d = df[tag]
        A1("")
        A1("### 6.%s %s" % ("1" if tag == "2024" else "2", lab))
        A1("")
        A1("| 作业环境 | 差值中位 | Q1–Q3 | 致死高于非致死 / 低于 | bootstrap 95% CI | Wilcoxon p | BH q |")
        A1("|---|---|---|---|---|---|---|")
        for c in d["ranked_by_median"]:
            x = d[c]
            A1("| %s %s | %s | %s–%s | %d / %d | %s | %s | %s |" % (
                c, CN[c], pp(x["median"]), pp(x["q1"]), pp(x["q3"]), x["n_up"], x["n_down"],
                ci_txt(x["ci95"], False), fp(x["wilcoxon"]["p_two_sided"]), fq(x["q_wilcoxon_bh"])))
        A1("")
        if tag == "2024":
            for c, nm in ((P1, "P1"), (P2, "P2"), (P3, "P3")):
                x = d[c]
                A1("- 预指定 %s（%s %s）：差值中位 %s（CI %s），%d / %d 对为正，Wilcoxon p%s，置换均值 p%s，置换中位 p%s，符号检验 p%s，BH q %s。" % (
                    nm, c, CN[c], pp(x["median"]), ci_txt(x["ci95"], False), x["n_up"], x["n"], fpe(x["wilcoxon"]["p_two_sided"]),
                    fpe(x["permutation"]["p_two_sided"]), fpe(x["permutation_median"]["p_two_sided"]),
                    fpe(x["sign_test"]["p_two_sided"]), fqe(x["q_wilcoxon_bh"])))
        else:
            for c, nm in ((P1, "S1"), (P2, "S1"), (P3, "S1")):
                x = d[c]
                A1("- 次要预指定 %s 重复（2014 年 %s %s）：差值中位 %s，%d / %d 对为正，Wilcoxon p%s。" % (
                    nm, c, CN[c], pp(x["median"]), x["n_up"], x["n"], fp(x["wilcoxon"]["p_two_sided"])))
    dp = df["pooled"]
    A1("")
    A1("### 6.3 合并主样本全部配对国年（%d 对，%d 国）" % (dp["n_pairs"], dp["n_countries"]))
    A1("")
    A1("检验单元为国家均值，BH q 基于国家均值 Wilcoxon p。")
    A1("")
    A1("| 作业环境 | 差值中位 | Q1–Q3 | 为正 / 配对 | bootstrap 95% CI | 国家均值中位 | 国家均值 Wilcoxon p | BH q |")
    A1("|---|---|---|---|---|---|---|---|")
    for c in sorted(CATS, key=lambda c: dp[c]["median"] if dp[c]["median"] is not None else -1, reverse=True):
        x = dp[c]
        A1("| %s %s | %s | %s–%s | %d / %d | %s | %s | %s | %s |" % (
            c, CN[c], pp(x["median"]), pp(x["q1"]), pp(x["q3"]), x["n_pos"], x["n_pairs"],
            ci_txt(x["ci95"], False), pp(x["country_mean_median"]) if x["country_mean_median"] is not None else "—",
            fp(x["tests_on_country_means"]["wilcoxon"]["p_two_sided"]), fq(x["q_wilcoxon_bh"])))
    A1("")

    A1("## 7. 年度轨迹（13 类合计主分母，剔除 b 旗标国年后）")
    A1("")
    A1("| 年份 | D_GE4 主样本 n | D_GE4 可用 n | IND | SERV | PUB | CON | FAT 主样本 n | FAT 可用 n | PUB | CON | IND | AGR |")
    A1("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for y in range(2014, 2025):
        g = traj[str(y)]["D_GE4"]
        f = traj[str(y)]["FAT"]
        mark = "（b 旗标 %d 国）" % g["n_flag_b"] if g["n_flag_b"] else ""

        def pv(m, c):
            return pct(m[c]) if m[c] is not None else "—"
        A1("| %d%s | %d | %d | %s | %s | %s | %s | %d | %d | %s | %s | %s | %s |" % (
            y, mark, g["n_main"], g["n_used"], pv(g["medians"], "IND"), pv(g["medians"], "SERV"),
            pv(g["medians"], "PUB"), pv(g["medians"], "CON"),
            f["n_main"], f["n_used"], pv(f["medians"], "PUB"), pv(f["medians"], "CON"),
            pv(f["medians"], "IND"), pv(f["medians"], "AGR")))
    A1("")
    A1("- 2020 年 29 个国年带 b 旗标（28 个有效国年加无效国 BE），剔除后仅剩 1 个有效国 FI，年度轨迹该行不作解读，只作单列记录。2017、2019、2022 与 2023 年个别国家带 b 旗标已剔除。2014 与 2024 无 b 旗标，主比较不受影响。")
    A1("")

    A1("## 8. 敏感性分析")
    A1("")
    A1("### 8.1 官方上报 TOTAL 分母")
    for tag, lab in (("2024", "2024 年（28 对）"), ("2014", "2014 年（26 对）")):
        d = sens["total_diff_" + tag]
        A1("- %s：%s。" % (lab, "，".join("%s %s（%d/%d 为正）" % (c, pp(d[c]["median"]), d[c]["n_up"], d[c]["n"]) for c in (P1, P2, P3, "AGR", "SERV", "HLTH"))))
    A1("- 2014 至 2024 配对变化（25 对）：D_GE4 IND %s（%d 升 %d 降），D_GE4 SERV %s，FAT CON %s（%d 升 %d 降），FAT PUB %s。" % (
        pp(sens["total_change"]["D_GE4"][S2]["median"]), sens["total_change"]["D_GE4"][S2]["n_up"], sens["total_change"]["D_GE4"][S2]["n_down"],
        pp(sens["total_change"]["D_GE4"]["SERV"]["median"]),
        pp(sens["total_change"]["FAT"][S3]["median"]), sens["total_change"]["FAT"][S3]["n_up"], sens["total_change"]["FAT"][S3]["n_down"],
        pp(sens["total_change"]["FAT"][P1]["median"])))
    A1("")
    A1("### 8.2 完整报告子集 clean（13 类合计主分母）")
    for tag in ("2024", "2014"):
        A1("- %s 年 clean_ge4 %d 国、clean_fat %d 国。clean_ge4 中位：%s。clean_fat 中位：%s。" % (
            tag, sens["clean"][tag]["D_GE4"]["n"], sens["clean"][tag]["FAT"]["n"],
            "，".join("%s %s" % (c, pct(sens["clean"][tag]["D_GE4"][c])) for c in KEY),
            "，".join("%s %s" % (c, pct(sens["clean"][tag]["FAT"][c])) for c in KEY)))
    cc = sens["complete_pair_change"]
    A1("- 两年均 complete 的完整配对 %d 国：D_GE4 IND 变化中位 %s（%d 升 %d 降），FAT CON 变化中位 %s（%d 升 %d 降）。" % (
        cc["n_pairs"], pp(cc["D_GE4_" + S2]["median"]), cc["D_GE4_" + S2]["n_up"], cc["D_GE4_" + S2]["n_down"],
        pp(cc["FAT_" + S3]["median"]) if cc["FAT_" + S3]["median"] is not None else "—",
        cc["FAT_" + S3]["n_up"], cc["FAT_" + S3]["n_down"]))
    A1("")
    A1("### 8.3 complete_pair 子集重跑 P1 至 P3（2024 年 15 对与 2014 年 17 对）")
    for tag in ("2024", "2014"):
        cp = sens["complete_pair"][tag]
        A1("- %s 年 %d 对：%s。" % (tag, cp["n"], "，".join(
            "%s %s（CI %s，%d 正 %d 负，p%s）" % (c, pp(cp[c]["median"]), ci_txt(cp[c]["ci95"], False),
                                              cp[c]["n_pos"], cp[c]["n_neg"], fpe(cp[c]["wilcoxon_p"])) for c in (P1, P2, P3))))
    A1("")
    A1("### 8.4 FAT 计数门槛子集 fat_ge20（2024 年 22 国与 2014 年 22 国）重跑 P1 至 P3")
    for tag in ("2024", "2014"):
        fg = sens["fat_ge20"][tag]
        A1("- %s 年 %d 对：%s。" % (tag, fg["n_pairs"], "，".join(
            "%s %s（CI %s，%d 正 %d 负，p%s）" % (c, pp(fg[c]["median"]), ci_txt(fg[c]["ci95"], False),
                                              fg[c]["n_pos"], fg[c]["n_neg"], fpe(fg[c]["wilcoxon_p"])) for c in (P1, P2, P3))))
    A1("")
    A1("### 8.5 b 旗标剔除与 2020 单列")
    xb = sens["exclude_b_pooled"]
    A1("- 剔除 b 旗标国年后合并配对 %d 对（%d 国）：PUB %s（%d/%d 为正），CON %s（%d/%d），IND %s（%d/%d），AGR %s，SERV %s。" % (
        xb["n_pairs"], xb["n_countries"], pp(xb[P1]["median"]), xb[P1]["n_pos"], xb[P1]["n_pairs"],
        pp(xb[P2]["median"]), xb[P2]["n_pos"], xb[P2]["n_pairs"], pp(xb[P3]["median"]), xb[P3]["n_pos"], xb[P3]["n_pairs"],
        pp(xb["AGR"]["median"]), pp(xb["SERV"]["median"])))
    y20 = sens["year_2020"]
    A1("- 2020 年单列（%d 对，全部带 b 旗标）：PUB %s（%d 正 %d 负），CON %s（%d 正 %d 负），IND %s（%d 正 %d 负）。" % (
        y20["n_pairs"], pp(y20[P1]["median"]), y20[P1]["n_pos"], y20[P1]["n_neg"],
        pp(y20[P2]["median"]), y20[P2]["n_pos"], y20[P2]["n_neg"],
        pp(y20[P3]["median"]), y20[P3]["n_pos"], y20[P3]["n_neg"]))
    A1("")
    A1("### 8.6 固定 25 国共同面板（2024 年构成，13 类合计主分母）")
    fx = sens["fixed25"]
    A1("- 25 国共同面板 2024 年：D_GE4 %s。FAT %s。" % (
        "，".join("%s %s" % (c, pct(fx["D_GE4"][c])) for c in KEY),
        "，".join("%s %s" % (c, pct(fx["FAT"][c])) for c in KEY)))
    A1("- 2024 年 28 国全样本对照（13 类合计主分母）：D_GE4 %s。FAT %s。" % (
        "，".join("%s %s" % (c, pct(comp["D_GE4"][c]["median"])) for c in KEY),
        "，".join("%s %s" % (c, pct(comp["FAT"][c]["median"])) for c in KEY)))
    A1("")
    A1("### 8.7 2014 与 2024 配对差方向一致性（S1）")
    dc = sens["direction_consistency_2014_2024"]
    A1("- 13 类 2014 与 2024 配对差中位符号一致 %d 类，Spearman ρ=%s。2014 年重复：PUB %s（%d 正 %d 负，p%s），CON %s（%d 正 %d 负，p%s），IND %s（%d 正 %d 负，p%s）。" % (
        dc["sign_agree_cats"], "%.3f" % dc["spearman"] if dc["spearman"] is not None else "—",
        pp(dc["S1_2014"][P1]["median"]), dc["S1_2014"][P1]["n_up"], dc["S1_2014"][P1]["n_down"], fpe(dc["S1_2014"][P1]["wilcoxon_p"]),
        pp(dc["S1_2014"][P2]["median"]), dc["S1_2014"][P2]["n_up"], dc["S1_2014"][P2]["n_down"], fpe(dc["S1_2014"][P2]["wilcoxon_p"]),
        pp(dc["S1_2014"][P3]["median"]), dc["S1_2014"][P3]["n_up"], dc["S1_2014"][P3]["n_down"], fpe(dc["S1_2014"][P3]["wilcoxon_p"])))
    A1("")
    A1("### 8.8 计数加权（以 FAT TOTAL 为权）的 2024 年配对差均值")
    cw = sens["count_weighted_2024"]
    A1("- " + "，".join("%s 加权均值 %s（CI %s，等权中位 %s）" % (
        c, pp(cw[c]["weighted_mean"]), ci_txt(cw[c]["ci95"], False), pp(cw[c]["unweighted_median"])) for c in (P1, P2, P3, "SERV")) + "。")
    A1("")
    A1("### 8.9 FAT 国家的 Wilson 二项 95% 区间（2024 年，仅作描述）")
    wl = sens["wilson_2024"]
    for c in (P1, P2, P3):
        A1("- %s：%d 国中 FAT 份额不低于 40%% 的 %d 国，其中 Wilson 下限低于 40%% 的 %d 国，FAT 13 类合计计数不足 20 起的国家 %d 国。" % (
            c, wl[c]["n_countries"], wl[c]["n_ge_40"], wl[c]["n_ge_40_lo_below_40"], wl[c]["n_n_lt_20"]))
    A1("")

    A1("## 9. 对账与结论边界")
    A1("")
    A1("- 断言 %d 项，失败 %d 项，与阶段 1 JSON 的 2014 与 2024 中位、配对差与配对变化数字逐项一致。" % (res["assertions"]["total"], res["assertions"]["failed"]))
    A1("- 设计为探索性、生态学、描述性研究。份额差的解释限于记录事故的作业环境构成差异，不外推到个体致死风险，也不作因果解释。FAT 计数小（2024 年 6 国低于 20 起，4 国低于 10 起），相应中位差与区间须带不确定性解读。")
    A1("- 作业环境指事故发生时的物理场所类别，与事故前偏差经过、接触方式、伤害部位与工作站类型是不同变量，正文不得混称。全行业口径（NACE TOTAL），含公共行政、教育、卫生等行业。")
    A1("")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()

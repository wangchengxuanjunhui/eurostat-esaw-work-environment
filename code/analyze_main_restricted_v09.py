# -*- coding: utf-8 -*-
"""v0.9 addendum (Gate B v0.14 P0-1 / P0-2): pre-specified restricted main sample.

P0-1: fatal composition medians must not include small-count countries
      (fatal 13-category sum < 20).
P0-2: main D_GE4 and FAT composition medians must not include countries with a
      high no-information share; define the threshold in advance (<= 0.20) and
      make the complete-report subset the main analysis.

Definitions (pre-specified, fixed before v0.15):
  main D_GE4  = valid_ge4 & no-information share (ge4) <= 0.20          -> clean_ge4
  main FAT    = valid_fat & no-information share (fat) <= 0.20 & sum13_fat >= 20
  main PAIR   = main D_GE4 & main FAT (same country-year)                -> complete_pair

Offline: reads only wrkenv_panel.csv, results_stage2.json and the v0.6
complete-reporting results. Never modifies original data or results.
"""
import csv
import json
import random
import statistics as st
from collections import defaultdict
from math import erf, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
PANEL = HERE / "wrkenv_panel.csv"
SEED = 20261224
B = 2000

CATS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT",
        "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
SHORT = {"IND": "ind", "CON": "con", "AGR": "agr", "SERV": "serv", "HLTH": "hlth",
         "PUB": "pub", "HOM_IN": "homin", "SPRT": "sprt", "AIR": "air",
         "UNDGRD": "undgrd", "WTR": "wtr", "HPR": "hpr", "OTH": "oth"}
TAG = {"D_GE4": "ge4", "FAT": "fat"}
KEY = ["PUB", "CON", "IND", "AGR", "SERV", "HLTH"]

fails = []
checks = 0


def chk(name, cond, detail=""):
    global checks
    checks += 1
    if not cond:
        fails.append(name + " " + str(detail))
    return cond


def r6(x):
    return round(x, 6) if x is not None else None


def pctl(sv, p):
    sv = sorted(sv)
    return sv[int(p * (len(sv) - 1))]


def q1q3(v):
    sv = sorted(v)
    n = len(sv)
    return sv[int(0.25 * (n - 1))], sv[int(0.75 * (n - 1))]


def cluster_boot_groups(groups, cats, seed=SEED, Bn=B):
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
        p = 2.0 * (1.0 - 0.5 * (1.0 + erf(abs(z) / sqrt(2.0))))
    return {"n_nonzero": n, "W_plus": round(W, 2), "n_ties": len(ties),
            "z": round(z, 3), "p_two_sided": round(min(1.0, p), 4)}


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


def comp_stats(rs, sev, denom="sum13"):
    out = {}
    for c in CATS:
        f = share_field(c, sev, denom)
        pairs = [(r["geo"], r[f]) for r in rs if r[f] is not None]
        vals = [v for _, v in pairs]
        q1, q3 = q1q3(vals)
        mn = min(pairs, key=lambda t: t[1])
        mx = max(pairs, key=lambda t: t[1])
        out[c] = {"n": len(vals), "median": r6(st.median(vals)), "q1": r6(q1), "q3": r6(q3),
                  "min": r6(mn[1]), "min_geo": mn[0], "max": r6(mx[1]), "max_geo": mx[0]}
    groups = defaultdict(list)
    for r in rs:
        groups[r["geo"]].append({c: r[share_field(c, sev, denom)] for c in CATS})
    ci = cluster_boot_groups(groups, CATS)
    for c in CATS:
        out[c]["ci95"] = ci[c][:2] if ci[c] else None
        out[c]["boot_median"] = ci[c][2] if ci[c] else None
    out["n_country_years"] = len(rs)
    out["n_countries"] = len({r["geo"] for r in rs})
    out["countries"] = sorted({r["geo"] for r in rs})
    out["ranked"] = sorted(CATS, key=lambda c: out[c]["median"], reverse=True)
    return out


def is_main_ge4(r):
    return (r["valid_ge4"] == 1 and r["ninfo_share_ge4"] is not None
            and r["ninfo_share_ge4"] <= 0.20)


def is_main_fat(r):
    return (r["valid_fat"] == 1 and r["ninfo_share_fat"] is not None
            and r["ninfo_share_fat"] <= 0.20
            and r["sum13_fat"] is not None and r["sum13_fat"] >= 20)


rows = load_panel()
ref = json.load(open(HERE / "results_stage2.json", encoding="utf-8"))
v06 = json.load(open(HERE / "results_complete_reporting_v06.json", encoding="utf-8"))
chk("panel rows 341", len(rows) == 341)

out = {
    "source": "wrkenv_panel.csv",
    "date": "2026-12-24",
    "denominator": "SUM13 (13-category sum, src_*), main denominator of stage 2",
    "purpose": "Gate B v0.14 P0-1/P0-2: pre-specified restricted main sample",
    "definitions": {
        "main_ge4": "valid_ge4 and no-information share (ge4) <= 0.20 (== clean_ge4 flag)",
        "main_fat": "valid_fat and no-information share (fat) <= 0.20 and sum13_fat >= 20 (== clean_fat flag)",
        "main_pair": "main_ge4 and main_fat (== complete_pair flag)",
        "thresholds": {"ninfo_share_max": 0.20, "fatal_sum13_min": 20},
    },
    "flag_equivalence": {},
    "sets": {},
    "main_composition": {},
    "main_paired": {},
    "vs_full_sample": {},
    "checks_total": 0,
    "checks_failed": fails,
}

# 1) equivalence of the pre-specified criteria with the existing flags (all years)
eq_all = {"ge4": True, "fat": True, "pair": True}
for year in range(2014, 2025):
    rs = [r for r in rows if r["year"] == year]
    g = set(r["geo"] for r in rs if is_main_ge4(r))
    f = set(r["geo"] for r in rs if is_main_fat(r))
    p = g & f
    fg = set(r["geo"] for r in rs if r["clean_ge4"] == 1)
    ff = set(r["geo"] for r in rs if r["clean_fat"] == 1)
    fp = set(r["geo"] for r in rs if r["complete_pair"] == 1)
    eq_all["ge4"] &= (g == fg)
    eq_all["fat"] &= (f == ff)
    eq_all["pair"] &= (p == fp)
chk("main_ge4 criteria == clean_ge4 flag all years", eq_all["ge4"])
chk("main_fat criteria == clean_fat flag all years", eq_all["fat"])
chk("main_pair criteria == complete_pair flag all years", eq_all["pair"])
out["flag_equivalence"] = {"all_years": eq_all,
                          "note": "sum13_fat >= 20 and fat TOTAL >= 20 select the same complete-report countries in every year of this dataset because DK and IE (TOTAL >= 20, SUM13 < 20) already have no-information share > 0.20"}

# 2) main composition for 2024 and 2014
for year in (2024, 2014):
    tag = str(year)
    rs = [r for r in rows if r["year"] == year]
    g = [r for r in rs if is_main_ge4(r)]
    f = [r for r in rs if is_main_fat(r)]
    pr = [r for r in rs if is_main_ge4(r) and is_main_fat(r)]
    out["sets"][tag] = {"D_GE4": sorted(r["geo"] for r in g),
                        "FAT": sorted(r["geo"] for r in f),
                        "PAIR": sorted(r["geo"] for r in pr)}
    rec = {"D_GE4": comp_stats(g, "D_GE4"), "FAT": comp_stats(f, "FAT")}
    out["main_composition"][tag] = rec
    exp_n = {2024: (25, 17, 15), 2014: (23, 17, 17)}[year]
    chk(f"{year} main D_GE4 n == {exp_n[0]}", rec["D_GE4"]["n_countries"] == exp_n[0], rec["D_GE4"]["n_countries"])
    chk(f"{year} main FAT n == {exp_n[1]}", rec["FAT"]["n_countries"] == exp_n[1], rec["FAT"]["n_countries"])
    chk(f"{year} main PAIR n == {exp_n[2]}", len(pr) == exp_n[2], len(pr))
    chk(f"{year} main D_GE4 n_country_years == n_countries", rec["D_GE4"]["n_country_years"] == rec["D_GE4"]["n_countries"])
    chk(f"{year} main FAT n_country_years == n_countries", rec["FAT"]["n_country_years"] == rec["FAT"]["n_countries"])
    for sev in ("D_GE4", "FAT"):
        s = rec[sev]
        bad = []
        for r in (g if sev == "D_GE4" else f):
            tot = sum(r[share_field(c, sev)] for c in CATS if r[share_field(c, sev)] is not None)
            if abs(tot - 1.0) > 5e-6:
                bad.append((r["geo"], tot))
        chk(f"{year} {sev} main shares sum to 1", not bad, bad[:3])
        chk(f"{year} {sev} main ci ordered",
            all(s[c]["ci95"] is not None and s[c]["ci95"][0] <= s[c]["ci95"][1] for c in CATS))
        chk(f"{year} {sev} main all cats n rows", all(s[c]["n"] == s["n_countries"] for c in CATS))
    # reconcile with stage2 sensitivity.clean medians (KEY categories)
    for sev in ("D_GE4", "FAT"):
        for c in KEY:
            rv = ref["sensitivity"]["clean"][tag][sev][c] if isinstance(ref["sensitivity"]["clean"][tag][sev][c], (int, float)) else ref["sensitivity"]["clean"][tag][sev][c]["median"]
            chk(f"{year} {sev} main median {c} equals stage2 sensitivity.clean",
                abs(rec[sev][c]["median"] - rv) < 1e-9, f"{rec[sev][c]['median']} vs {rv}")
    # reconcile with v06 complete-reporting medians (all 13 categories)
    for sev, sub in (("D_GE4", "clean_ge4"), ("FAT", "clean_fat")):
        for c in CATS:
            rv = v06["by_year"][tag][sev][sub][c]["median"]
            chk(f"{year} {sev} main median {c} equals v06 {sub}",
                abs(rec[sev][c]["median"] - rv) < 1e-9, f"{rec[sev][c]['median']} vs {rv}")
        rci = v06["by_year"][tag][sev][sub]
        chk(f"{year} {sev} main ci equals v06",
            all(rec[sev][c]["ci95"] == rci[c]["ci95"] for c in CATS))

    # 3) paired FAT - D_GE4 within main pair set
    cp = {r["geo"]: r for r in pr}
    diffs = {}
    for c in CATS:
        fg_, ff_ = share_field(c, "D_GE4"), share_field(c, "FAT")
        diffs[c] = {g_: cp[g_][ff_] - cp[g_][fg_] for g_ in cp}
    groups = {c: {g_: [{c: diffs[c][g_]}] for g_ in diffs[c]} for c in CATS}
    pv = {}
    pair_out = {}
    for c in CATS:
        vals = list(diffs[c].values())
        q1, q3 = q1q3(vals)
        ci = cluster_boot_groups(groups[c], [c])[c]
        wil = wilcoxon_signed_rank(vals)
        pv[c] = wil["p_two_sided"]
        pair_out[c] = {"n": len(vals), "median": r6(st.median(vals)), "q1": r6(q1), "q3": r6(q3),
                       "n_pos": sum(1 for x in vals if x > 1e-12),
                       "n_neg": sum(1 for x in vals if x < -1e-12),
                       "ci95": ci[:2], "boot_median": ci[2],
                       "wilcoxon_p": wil["p_two_sided"]}
    qs = bh_q(pv)
    for c in CATS:
        pair_out[c]["bh_q"] = qs[c]
    out["main_paired"][tag] = {"n_pairs": len(cp), "countries": sorted(cp), "by_category": pair_out}
    # reconcile with v06 paired_complete_pair (all 13)
    von = v06["paired_complete_pair"][tag]
    chk(f"{year} main pair n == v06 complete_pair n", len(cp) == von["n_pairs"])
    for c in CATS:
        chk(f"{year} main paired {c} median equals v06",
            abs(pair_out[c]["median"] - von["by_category"][c]["median"]) < 1e-9)
        chk(f"{year} main paired {c} ci equals v06",
            pair_out[c]["ci95"] == von["by_category"][c]["ci95"])
    # reconcile paired KEY medians with stage2 sensitivity.complete_pair
    for c in ("PUB", "CON", "IND"):
        rv = ref["sensitivity"]["complete_pair"][tag][c]["median"]
        chk(f"{year} main paired {c} median equals stage2 complete_pair",
            abs(pair_out[c]["median"] - rv) < 1e-9, f"{pair_out[c]['median']} vs {rv}")

# 4) comparison of main restricted vs full sample (2024)
vm = {}
for sev in ("D_GE4", "FAT"):
    fullmed = [ref["composition_2024"]["SUM13"][sev][c]["median"] for c in CATS]
    mainmed = [out["main_composition"]["2024"][sev][c]["median"] for c in CATS]
    diff = [a - b for a, b in zip(mainmed, fullmed)]
    rho = spearman(mainmed, fullmed)
    vm[f"2024|{sev}|main_vs_full"] = {
        "max_abs_median_diff_pp": r6(max(abs(x) for x in diff) * 100),
        "median_abs_diff_pp": r6(st.median([abs(x) for x in diff]) * 100),
        "spearman_vs_full": r6(rho),
        "full_sample_n": ref["composition_2024"]["SUM13"][sev][CATS[0]]["n"],
        "main_n": out["main_composition"]["2024"][sev]["n_countries"],
    }
    chk(f"2024 {sev} main vs full Spearman >= 0.9", rho is not None and rho >= 0.9, rho)
# paired main vs full (stage2 diff_fat_minus_ge4) key outcomes
diffref = ref["diff_fat_minus_ge4"]
for c in ("PUB", "CON", "IND"):
    key = "2024|%s" % c if "2024|%s" % c in diffref else None
out["vs_full_sample"] = vm

out["checks_total"] = checks
out["checks_failed"] = fails
with open(HERE / "results_main_restricted_v09.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

print("checks:", checks, "fails:", len(fails), fails[:5])
for year in ("2024", "2014"):
    for sev in ("D_GE4", "FAT"):
        s = out["main_composition"][year][sev]
        print(year, sev, "n=%d" % s["n_countries"],
              " ".join("%s=%.2f(CI %.2f-%.2f)" % (c, s[c]["median"] * 100,
                                                   s[c]["ci95"][0] * 100, s[c]["ci95"][1] * 100)
                       for c in KEY))
    p = out["main_paired"][year]["by_category"]
    print(year, "paired n=%d" % out["main_paired"][year]["n_pairs"],
          " ".join("%s=%+.2f(CI %+.2f~%+.2f,p=%s,q=%s)" % (
              c, p[c]["median"] * 100, p[c]["ci95"][0] * 100, p[c]["ci95"][1] * 100,
              p[c]["wilcoxon_p"], p[c]["bh_q"]) for c in ("PUB", "CON", "IND")))
print("vs_full:", json.dumps(vm, ensure_ascii=False))

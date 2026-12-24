# -*- coding: utf-8 -*-
"""v0.6 addendum (Gate B P1-D): full composition of the complete-reporting
subset (clean_ge4 / clean_fat / complete_pair) for 2014 and 2024, to be placed
as a parallel main table in Manuscript v0.4. Offline: reads only
wrkenv_panel.csv and results_stage2.json.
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


rows = load_panel()
ref = json.load(open(HERE / "results_stage2.json", encoding="utf-8"))
chk("panel rows 341", len(rows) == 341)

out = {
    "source": "wrkenv_panel.csv",
    "date": "2026-12-24",
    "denominator": "SUM13 (13-category sum, src_*), main denominator of stage 2",
    "definitions": {
        "clean_ge4": "valid and NINFO share <= 0.20",
        "clean_fat": "valid and NINFO share <= 0.20 and FAT TOTAL >= 20",
        "complete_pair": "clean_ge4 and clean_fat simultaneously",
    },
    "purpose": "Gate B P1-D: complete-reporting subset composition as a parallel main table",
    "by_year": {},
    "paired_complete_pair": {},
    "vs_main": {},
}

for year in (2024, 2014):
    tag = str(year)
    rec = {"D_GE4": {}, "FAT": {}}
    # D_GE4: clean_ge4 and complete_pair; FAT: clean_fat and complete_pair
    for sev, subset, flag in (("D_GE4", "clean_ge4", "clean_ge4"),
                              ("D_GE4", "complete_pair", "complete_pair"),
                              ("FAT", "clean_fat", "clean_fat"),
                              ("FAT", "complete_pair", "complete_pair")):
        rs = [r for r in rows if r["year"] == year and r[flag] == 1]
        st_ = comp_stats(rs, sev)
        rec[sev][subset] = st_
        # share sums to 1 per country-year
        bad = []
        for r in rs:
            s = sum(r[share_field(c, sev)] for c in CATS if r[share_field(c, sev)] is not None)
            if abs(s - 1.0) > 5e-6:
                bad.append((r["geo"], s))
        chk(f"{year} {sev} {subset} shares sum to 1", not bad, bad[:3])
        chk(f"{year} {sev} {subset} n_country_years == n_countries",
            st_["n_country_years"] == st_["n_countries"])
        chk(f"{year} {sev} {subset} ci ordered", all(
            st_[c]["ci95"] is not None and st_[c]["ci95"][0] <= st_[c]["ci95"][1] for c in CATS))
        chk(f"{year} {sev} {subset} all cats have n rows", all(st_[c]["n"] == len(rs) for c in CATS))
    out["by_year"][tag] = rec
    # expected counts
    exp = {2024: (25, 17, 15), 2014: (23, 17, 17)}[year]
    chk(f"{year} clean_ge4 n", rec["D_GE4"]["clean_ge4"]["n_countries"] == exp[0],
        rec["D_GE4"]["clean_ge4"]["n_countries"])
    chk(f"{year} clean_fat n", rec["FAT"]["clean_fat"]["n_countries"] == exp[1],
        rec["FAT"]["clean_fat"]["n_countries"])
    chk(f"{year} complete_pair n", rec["D_GE4"]["complete_pair"]["n_countries"] == exp[2] and
        rec["FAT"]["complete_pair"]["n_countries"] == exp[2])
    # reconcile clean medians for KEY categories with results_stage2.json sensitivity.clean
    for sev, subset in (("D_GE4", "clean_ge4"), ("FAT", "clean_fat")):
        for c in KEY:
            rv = ref["sensitivity"]["clean"][tag][sev][c]
            chk(f"{year} {sev} clean median {c} equals stage2", abs(rec[sev][subset][c]["median"] - rv) < 1e-9,
                f"{rec[sev][subset][c]['median']} vs {rv}")
    # reconcile complete_pair composition n with sensitivity.complete_pair
    chk(f"{year} complete_pair n equals stage2",
        rec["D_GE4"]["complete_pair"]["n_countries"] == ref["sensitivity"]["complete_pair"][tag]["n"])

    # paired FAT - D_GE4 within complete_pair, all 13 categories
    cp = {r["geo"]: r for r in rows if r["year"] == year and r["complete_pair"] == 1}
    diffs = {}
    for c in CATS:
        fg, ff = share_field(c, "D_GE4"), share_field(c, "FAT")
        diffs[c] = {g: cp[g][ff] - cp[g][fg] for g in cp}
    groups = {c: {g: [{c: diffs[c][g]}] for g in diffs[c]} for c in CATS}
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
    out["paired_complete_pair"][tag] = {"n_pairs": len(cp), "countries": sorted(cp), "by_category": pair_out}
    # reconcile P1..P3 medians with stage2 sensitivity.complete_pair
    for c in ("PUB", "CON", "IND"):
        rv = ref["sensitivity"]["complete_pair"][tag][c]["median"]
        chk(f"{year} complete_pair paired {c} median equals stage2",
            abs(pair_out[c]["median"] - rv) < 1e-9, f"{pair_out[c]['median']} vs {rv}")

# comparison to main sample composition medians (2024)
vm = {}
for sev, main_key in (("D_GE4", "D_GE4"), ("FAT", "FAT")):
    mainmed = [ref["composition_2024"]["SUM13"][main_key][c]["median"] for c in CATS]
    for subset in (("clean_ge4" if sev == "D_GE4" else "clean_fat"), "complete_pair"):
        submed = [out["by_year"]["2024"][sev][subset][c]["median"] for c in CATS]
        diff = [a - b for a, b in zip(submed, mainmed)]
        rho = spearman(submed, mainmed)
        vm[f"2024|{sev}|{subset}"] = {
            "max_abs_median_diff": r6(max(abs(x) for x in diff)),
            "median_abs_diff": r6(st.median([abs(x) for x in diff])),
            "spearman_vs_main": r6(rho),
        }
        chk(f"2024 {sev} {subset} spearman vs main >= 0.9", rho is not None and rho >= 0.9, rho)
out["vs_main"] = vm

out["checks_total"] = checks
out["checks_failed"] = fails
json.dump(out, open(HERE / "results_complete_reporting_v06.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("checks:", checks, "fails:", len(fails), fails[:5])
for year in ("2024", "2014"):
    for sev in ("D_GE4", "FAT"):
        for subset in out["by_year"][year][sev]:
            s = out["by_year"][year][sev][subset]
            print(year, sev, subset, "n=%d" % s["n_countries"], "ranked:", ",".join(s["ranked"][:5]),
                  "medians:", " ".join("%s=%.1f" % (c, s[c]["median"] * 100) for c in KEY))
    p = out["paired_complete_pair"][year]["by_category"]
    print(year, "paired n=%d" % out["paired_complete_pair"][year]["n_pairs"],
          " ".join("%s=%.1f(p=%s)" % (c, p[c]["median"] * 100, p[c]["wilcoxon_p"]) for c in ("PUB", "CON", "IND")))
print("vs_main:", json.dumps(vm, ensure_ascii=False))

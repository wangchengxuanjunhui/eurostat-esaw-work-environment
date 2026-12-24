# -*- coding: utf-8 -*-
"""v0.17 addendum (Gate B v0.16 P1-1, P2-1, P2-2): exact paired sign-flip
permutation generator with tail counts and explicit zero/tie rules.

Recomputes from wrkenv_panel.csv the exact two-sided paired sign-flip
permutation p value for the median paired difference (FAT minus D_GE4
share) in the complete-pair main samples: 2024 n = 15 pairs (2^15 =
32,768 sign assignments), 2014 n = 17 pairs (2^17 = 131,072 sign
assignments).

Rules (recorded in the output JSON and in the audit markdown):
  statistic      = median of the n paired differences (standard order
                   statistic; n is odd in both years, so the median is
                   the middle value)
  null           = each paired difference is equally likely to keep or
                   reverse its sign; all 2^n sign assignments are
                   enumerated once
  two-sided p    = proportion of assignments with
                   |median(sign-flipped differences)| >= |observed median|
                   minus a numerical tolerance of 1e-12. Assignments
                   exactly equal to the observed absolute median are
                   therefore included in the tail (>= rule)
  zero pairs     = a zero difference is kept at zero under either sign.
                   The enumeration still covers all 2^n assignments, so a
                   zero pair doubles the multiplicity of every assignment
                   it appears in (full multiplicity, no dropping of zeros)
  ties in |median| = exact equality counts as in the tail; the JSON stores
                   the equal and strict components of the tail separately
  no Monte Carlo = deterministic full enumeration, no seed, no sampling

Offline: reads only wrkenv_panel.csv, results_main_restricted_v09.json
and results_main_exact_perm_v016.json. Never modifies the panel, the
stage-2 results or the v0.16 artefacts.
"""
import csv
import hashlib
import json
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
PANEL = HERE / "wrkenv_panel.csv"
V09 = HERE / "results_main_restricted_v09.json"
V016 = HERE / "results_main_exact_perm_v016.json"
OUT = HERE / "results_main_exact_perm_v017.json"
TOL = 1e-12

CATS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT",
        "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
SHORT = {"IND": "ind", "CON": "con", "AGR": "agr", "SERV": "serv", "HLTH": "hlth",
         "PUB": "pub", "HOM_IN": "homin", "SPRT": "sprt", "AIR": "air",
         "UNDGRD": "undgrd", "WTR": "wtr", "HPR": "hpr", "OTH": "oth"}
YEARS = (2024, 2014)
EXP_N = {2024: 15, 2014: 17}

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


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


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


def exact_signflip_median(diffs):
    """Full enumeration of all 2^n sign assignments.

    Returns tail_count_k, n_equal_abs, n_strict, n_pos, n_neg, n_zero,
    zero_geos (indices), total_assignments and the observed median.
    """
    n = len(diffs)
    med_obs = st.median(diffs)
    a_obs = abs(med_obs)
    mid = n // 2
    even = (n % 2 == 0)
    k = 0
    n_eq = 0
    n_strict = 0
    for mask in range(1 << n):
        vals = [-diffs[i] if (mask >> i) & 1 else diffs[i] for i in range(n)]
        vals.sort()
        m = (vals[mid - 1] + vals[mid]) / 2.0 if even else vals[mid]
        am = abs(m)
        if am >= a_obs - TOL:
            k += 1
            if abs(am - a_obs) <= TOL:
                n_eq += 1
            else:
                n_strict += 1
    return {
        "tail_count_k": k,
        "n_tail_equal_abs": n_eq,
        "n_tail_strict": n_strict,
        "n_pos": sum(1 for x in diffs if x > TOL),
        "n_neg": sum(1 for x in diffs if x < -TOL),
        "n_zero": sum(1 for x in diffs if abs(x) <= TOL),
        "total_assignments": 1 << n,
        "median": med_obs,
    }


rows = load_panel()
v09 = json.load(open(V09, encoding="utf-8"))
v016 = json.load(open(V016, encoding="utf-8"))
chk("panel rows 341", len(rows) == 341, len(rows))

out = {
    "source": "wrkenv_panel.csv",
    "date": "2026-12-25",
    "purpose": "Gate B v0.16 P1-1 / P2-1 / P2-2: exact paired sign-flip permutation generator with tail counts, zero-difference and tie rules",
    "script": "analyze_exact_perm_v017.py",
    "inputs": {
        "wrkenv_panel.csv": sha256(PANEL),
        "results_main_restricted_v09.json": sha256(V09),
        "results_main_exact_perm_v016.json": sha256(V016),
    },
    "method": {
        "statistic": "median of the paired differences (FAT minus D_GE4 share), standard order statistic",
        "alternative": "two-sided",
        "enumeration": "deterministic full enumeration of all 2^n sign assignments, no Monte Carlo, no seed",
        "p_definition": "proportion of sign assignments with |median(sign-flipped differences)| >= |observed median| minus 1e-12",
        "zero_difference_rule": "zero differences stay at zero under either sign. All 2^n assignments are enumerated, so a zero pair doubles the multiplicity of every assignment it appears in (full multiplicity, zeros are not dropped)",
        "tie_rule": "assignments whose absolute median equals the observed absolute median are included in the tail (>= rule). The tail is split into an equality component and a strict component",
        "tolerance": TOL,
        "n_pairs": {str(y): EXP_N[y] for y in YEARS},
    },
    "verification": {},
    "by_year": {},
    "checks_total": 0,
    "checks_failed": fails,
}

for year in YEARS:
    tag = str(year)
    pr = [r for r in rows if r["year"] == year and r["complete_pair"] == 1]
    geos = sorted(r["geo"] for r in pr)
    n = len(pr)
    chk(f"{year} main pair n == {EXP_N[year]}", n == EXP_N[year], n)
    chk(f"{year} main pair set equals v09",
        geos == v09["main_paired"][tag]["countries"], geos)
    N = 1 << n
    rec = {"n": n, "n_pairs": n, "countries": geos, "total_assignments": N, "by_category": {}}
    for c in CATS:
        diffs = [r["src_%s_fat" % SHORT[c]] - r["src_%s_ge4" % SHORT[c]] for r in pr]
        res = exact_signflip_median(diffs)
        zero_geos = [pr[i]["geo"] for i, x in enumerate(diffs) if abs(x) <= TOL]
        ref9 = v09["main_paired"][tag]["by_category"][c]
        ref16 = v016[tag][c]
        k = res["tail_count_k"]
        p_val = k / N
        p6 = round(p_val, 6)
        absd = [abs(x) for x in diffs]
        a_obs = abs(res["median"])
        n_abs_below = sum(1 for x in absd if x < a_obs - TOL)
        n_abs_equal = sum(1 for x in absd if abs(x - a_obs) <= TOL)
        n_abs_above = sum(1 for x in absd if x > a_obs + TOL)
        chk(f"{year} {c} abs-rank counts sum to n",
            n_abs_below + n_abs_equal + n_abs_above == n)

        chk(f"{year} {c} median equals v09", abs(res["median"] - ref9["median"]) < 1e-9,
            f"{res['median']} vs {ref9['median']}")
        chk(f"{year} {c} n_pos equals v09", res["n_pos"] == ref9["n_pos"], (res["n_pos"], ref9["n_pos"]))
        chk(f"{year} {c} n_neg equals v09", res["n_neg"] == ref9["n_neg"], (res["n_neg"], ref9["n_neg"]))
        chk(f"{year} {c} counts sum to n",
            res["n_pos"] + res["n_neg"] + res["n_zero"] == n)
        chk(f"{year} {c} tail components sum to k",
            res["n_tail_equal_abs"] + res["n_tail_strict"] == k,
            (res["n_tail_equal_abs"], res["n_tail_strict"], k))
        chk(f"{year} {c} tail within 0..N", 0 <= k <= N)
        chk(f"{year} {c} p at 6 decimals equals v0.16 stored p",
            abs(p6 - ref16["p_signflip_exact"]) < 1e-9,
            f"{p6} vs {ref16['p_signflip_exact']}")
        chk(f"{year} {c} total_assignments equals 2^n", N == ref16["total_assignments"])
        chk(f"{year} {c} wilcoxon p equals v09", abs(ref9["wilcoxon_p"] - ref16["wilcoxon_p"]) < 1e-9)
        chk(f"{year} {c} zero geos recorded", len(zero_geos) == res["n_zero"])

        rec["by_category"][c] = {
            "n": n,
            "median": r6(res["median"]),
            "n_pos": res["n_pos"],
            "n_neg": res["n_neg"],
            "n_zero": res["n_zero"],
            "zero_geos": zero_geos,
            "tail_count_k": k,
            "total_assignments": N,
            "p_signflip_exact": p6,
            "p_exact_fraction": "%d/%d" % (k, N),
            "p_exact_value": p_val,
            "n_tail_equal_abs": res["n_tail_equal_abs"],
            "n_tail_strict": res["n_tail_strict"],
            "n_abs_below_median": n_abs_below,
            "n_abs_equal_median": n_abs_equal,
            "n_abs_above_median": n_abs_above,
            "wilcoxon_p": ref9["wilcoxon_p"],
        }
    out["by_year"][tag] = rec

# verification summary: all 26 p values reproduce v0.16
total_cats = len(CATS) * len(YEARS)
matched = 0
for year in YEARS:
    for c in CATS:
        if abs(out["by_year"][str(year)]["by_category"][c]["p_signflip_exact"]
               - v016[str(year)][c]["p_signflip_exact"]) < 1e-9:
            matched += 1
chk("all 26 p values reproduce v0.16", matched == total_cats, matched)
# rank-pattern ties: the repeated minimum tail counts share one rank pattern
k256 = [c for c in CATS if out["by_year"]["2024"]["by_category"][c]["tail_count_k"] == 256]
chk("2024 eight categories with k=256", len(k256) == 8, k256)
chk("2024 k=256 categories have 7 below and strict 0",
    all(out["by_year"]["2024"]["by_category"][c]["n_abs_below_median"] == 7
        and out["by_year"]["2024"]["by_category"][c]["n_tail_strict"] == 0 for c in k256))
k512 = [c for c in CATS if out["by_year"]["2014"]["by_category"][c]["tail_count_k"] == 512]
chk("2014 seven categories with k=512", len(k512) == 7, k512)
chk("2014 k=512 categories have 8 below and strict 0",
    all(out["by_year"]["2014"]["by_category"][c]["n_abs_below_median"] == 8
        and out["by_year"]["2014"]["by_category"][c]["n_tail_strict"] == 0 for c in k512))
out["verification"] = {
    "categories_years_total": total_cats,
    "p_values_matched_v016": matched,
    "note": "for the median statistic on odd n the exact two-sided tail takes discrete values determined by the rank pattern of |paired differences| relative to the observed |median|, not by the count of positive and negative pairs. In 2024 the eight categories with k = 256 all have 7 values below, 1 equal to and 7 above the observed |median|; the 8 larger values must stay on the same side and the 7 smaller values flip freely, giving 2 * 2^7 = 256. In 2014 the seven categories with k = 512 have 8 values below and 8 above, giving 2 * 2^8 = 512. CON and IND in 2014 have k = 2816 (p = 0.021484) and the remaining four categories have their own tail counts. This is why WTR (9 positive, 6 negative) and AIR (10 positive, 5 negative) share p = 0.007812 with PUB (14 positive, 1 negative).",
}

chk("year 2024 k values recomputed for all 13 categories",
    all(out["by_year"]["2024"]["by_category"][c]["tail_count_k"] > 0 for c in CATS))
out["checks_total"] = checks
out["checks_failed"] = fails
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

print("checks:", checks, "fails:", len(fails), fails[:5])
for year in YEARS:
    tag = str(year)
    rec = out["by_year"][tag]
    print("== %d n=%d N=%d" % (year, rec["n"], rec["total_assignments"]))
    for c in CATS:
        b = rec["by_category"][c]
        print("  %-6s n=%d pos=%2d neg=%2d zero=%d k=%6d / %6d  p=%.6f  eq=%d strict=%d"
              % (c, b["n"], b["n_pos"], b["n_neg"], b["n_zero"], b["tail_count_k"],
                 b["total_assignments"], b["p_signflip_exact"], b["n_tail_equal_abs"],
                 b["n_tail_strict"]))
print("OUT:", OUT)

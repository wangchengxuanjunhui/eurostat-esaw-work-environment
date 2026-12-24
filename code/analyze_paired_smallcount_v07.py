# -*- coding: utf-8 -*-
"""v0.6 addendum (Gate B v0.5 P1-1 and P1-2): small-count paired difference
estimates for the 2024 and 2014 FAT minus D_GE4 comparisons, and reconciliation
of the small-count country lists under the TOTAL and 13-category-sum denominators.

Offline: reads only wrkenv_panel.csv, results_stage2.json and
results_smallcount_v04.json. No network. Does not modify source data, results,
manuscript, repository or ledgers.

Estimates per category, year 2024 (28 pairs) and 2014 (26 pairs):
  A. Raw paired difference (SUM13 shares), replicated from results_stage2.json
     as a cross-check.
  B. Co-primary restricted samples: pairs with FAT SUM13 count >= 20 (20 pairs
     in both years, aligned with the Gate B v0.5 P1-2 list) and, for continuity
     with results_stage2.json, the panel flag fat_ge20 (FAT TOTAL >= 20, 22 pairs).
  C. Co-primary shrinkage paired difference: Dirichlet-multinomial posterior
     means from results_smallcount_v04.json for both severities.
  D. DerSimonian-Laird random-effects pooling of the country paired differences
     with a binomial within-country variance approximation.
"""
import json
import math
import random
import statistics as st
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
panel = pd.read_csv(BASE / "wrkenv_panel.csv")
stage2 = json.load(open(BASE / "results_stage2.json", encoding="utf-8"))
sc4 = json.load(open(BASE / "results_smallcount_v04.json", encoding="utf-8"))

SEED = 20261224
B = 2000
CATS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
KEY = ["PUB", "CON", "IND"]
COL = {"IND": "ind", "CON": "con", "AGR": "agr", "SERV": "serv", "HLTH": "hlth", "PUB": "pub",
       "HOM_IN": "homin", "SPRT": "sprt", "AIR": "air", "UNDGRD": "undgrd", "WTR": "wtr",
       "HPR": "hpr", "OTH": "oth"}

fails = []
checks = 0


def chk(name, cond, detail=""):
    global checks
    checks += 1
    if not cond:
        fails.append(name + " " + str(detail))
    return cond


def r6(x):
    return None if x is None else round(float(x), 6)


def med(v):
    return float(st.median(v)) if v else None


def pctl(sv, p):
    sv = sorted(sv)
    return sv[int(p * (len(sv) - 1))]


def norm_cdf(z):
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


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
        z = (W - mu) / math.sqrt(var)
        p = 2.0 * (1.0 - norm_cdf(abs(z)))
    return {"n_nonzero": n, "W_plus": round(W, 2), "n_ties": len(ties),
            "z": round(z, 3), "p_two_sided": round(min(1.0, p), 4)}


def sign_test(diffs):
    d = [x for x in diffs if abs(x) > 1e-12]
    np_ = sum(1 for x in d if x > 0)
    nn_ = sum(1 for x in d if x < 0)
    n = np_ + nn_
    if n == 0:
        return {"n_pos": 0, "n_neg": 0, "p_two_sided": None}
    k = min(np_, nn_)
    tail = sum(math.comb(n, i) for i in range(0, k + 1)) / (2.0 ** n)
    return {"n_pos": np_, "n_neg": nn_, "p_two_sided": round(min(1.0, 2.0 * tail), 4)}


def boot_median_ci(diffs, seed=SEED, Bn=B):
    """Country bootstrap of the median, replicating the stage 2 algorithm."""
    countries = sorted(diffs)
    n = len(countries)
    if n == 0:
        return None
    rng = random.Random(seed)
    out = []
    for _ in range(Bn):
        pick = [countries[rng.randrange(n)] for _ in range(n)]
        out.append(med([diffs[g] for g in pick]))
    return [r6(pctl(out, 0.025)), r6(pctl(out, 0.975))]


def dl_random_effects(d, v):
    k = len(d)
    w = [1.0 / vi for vi in v]
    sw = sum(w)
    dbar = sum(wi * di for wi, di in zip(w, d)) / sw
    Q = sum(wi * (di - dbar) ** 2 for wi, di in zip(w, d))
    C = sw - sum(wi * wi for wi in w) / sw
    tau2 = max(0.0, (Q - (k - 1)) / C) if C > 0 else 0.0
    ws = [1.0 / (vi + tau2) for vi in v]
    sws = sum(ws)
    pooled = sum(wi * di for wi, di in zip(ws, d)) / sws
    se = math.sqrt(1.0 / sws)
    lo = pooled - 1.959963984540054 * se
    hi = pooled + 1.959963984540054 * se
    I2 = max(0.0, (Q - (k - 1)) / Q) * 100.0 if Q > 0 else 0.0
    z = pooled / se if se > 0 else 0.0
    p = 2.0 * (1.0 - norm_cdf(abs(z)))
    return {"k": k, "mean": r6(pooled), "se": r6(se), "ci95": [r6(lo), r6(hi)],
            "p": round(min(1.0, p), 6), "Q": r6(Q), "tau2": r6(tau2), "I2": r6(I2)}


# ---------------------------------------------------------------- P1-2 lists
lists = {}
for yr in (2024, 2014):
    dg = panel[(panel.year == yr) & (panel.main_ge4 == 1)]
    df = panel[(panel.year == yr) & (panel.main_fat == 1)]
    entry = {
        "main_ge4_n": int(len(dg)), "main_fat_n": int(len(df)),
        "FAT_total_lt20": sorted(df[df.total_fat < 20].geo.tolist()),
        "FAT_sum13_lt20": sorted(df[df.sum13_fat < 20].geo.tolist()),
        "FAT_total_lt10": sorted(df[df.total_fat < 10].geo.tolist()),
        "FAT_sum13_lt10": sorted(df[df.sum13_fat < 10].geo.tolist()),
        "D_GE4_total_lt20": sorted(dg[dg.total_ge4 < 20].geo.tolist()),
        "D_GE4_sum13_lt20": sorted(dg[dg.sum13_ge4 < 20].geo.tolist()),
    }
    entry["FAT_total_lt20_n"] = len(entry["FAT_total_lt20"])
    entry["FAT_sum13_lt20_n"] = len(entry["FAT_sum13_lt20"])
    entry["both_denominators_lt20"] = sorted(set(entry["FAT_total_lt20"]) & set(entry["FAT_sum13_lt20"]))
    entry["sum13_only_lt20"] = sorted(set(entry["FAT_sum13_lt20"]) - set(entry["FAT_total_lt20"]))
    entry["FAT_total_min_geo"] = str(df.loc[df.total_fat.idxmin(), "geo"])
    entry["FAT_total_min"] = r6(df.total_fat.min())
    entry["FAT_sum13_min_geo"] = str(df.loc[df.sum13_fat.idxmin(), "geo"])
    entry["FAT_sum13_min"] = r6(df.sum13_fat.min())
    lists[str(yr)] = entry

chk("2024_FAT_total_lt20_n", lists["2024"]["FAT_total_lt20_n"], stage2["fat_2024_counts"]["lt20"])
chk("2024_FAT_total_lt20_geos", lists["2024"]["FAT_total_lt20"], stage2["fat_2024_counts"]["lt20_geos"])
chk("2024_FAT_sum13_lt20_n", lists["2024"]["FAT_sum13_lt20_n"], 8)
chk("2024_FAT_sum13_lt20_geos", lists["2024"]["FAT_sum13_lt20"], ["CY", "DK", "EE", "IE", "IS", "LU", "MT", "SI"])
chk("2024_FAT_sum13_only", lists["2024"]["sum13_only_lt20"], ["DK", "IE"])
chk("2024_D_GE4_sum13_lt20_n", len(lists["2024"]["D_GE4_sum13_lt20"]) == 0, lists["2024"]["D_GE4_sum13_lt20"])
chk("2014_D_GE4_sum13_lt20_n", len(lists["2014"]["D_GE4_sum13_lt20"]) == 0, lists["2014"]["D_GE4_sum13_lt20"])
chk("2014_FAT_sum13_lt20_n", lists["2014"]["FAT_sum13_lt20_n"],
    sc4["by_year"]["2014"]["FAT"]["n_small_countries"])
chk("2014_sc4_small_list", lists["2014"]["FAT_sum13_lt20"], sorted(sc4["by_year"]["2014"]["FAT"]["small_countries"]))

# ------------------------------------------------- P1-1 paired small-count models
paired = {}
for yr in (2024, 2014):
    dg = {r.geo: r for r in panel[(panel.year == yr) & (panel.main_ge4 == 1)].itertuples()}
    df = {r.geo: r for r in panel[(panel.year == yr) & (panel.main_fat == 1)].itertuples()}
    common = sorted(set(dg) & set(df))
    fit = sorted([g for g in common if int(getattr(df[g], "sum13_fat")) >= 20])
    fit_t = sorted([g for g in common if int(getattr(df[g], "fat_ge20")) == 1])
    y = {"n_pairs": len(common), "n_pairs_fat_sum13_ge20": len(fit),
         "n_pairs_fat_total_ge20": len(fit_t), "countries_pairs": common,
         "countries_fat_sum13_ge20": fit, "countries_fat_total_ge20": fit_t, "cats": {}}
    sc_f = sc4["by_year"][str(yr)]["FAT"]["countries"]
    sc_g = sc4["by_year"][str(yr)]["D_GE4"]["countries"]
    for c in CATS:
        col = COL[c]
        sf = "src_%s_fat" % col
        sg = "src_%s_ge4" % col
        nf = "n_%s_fat" % col
        ng = "n_%s_ge4" % col
        raw = {g: getattr(df[g], sf) - getattr(dg[g], sg) for g in common}
        raw_vals = [raw[g] for g in common]
        entry = {
            "raw": {
                "n": len(raw_vals), "median": r6(med(raw_vals)), "q1": r6(pctl(raw_vals, 0.25)),
                "q3": r6(pctl(raw_vals, 0.75)), "ci95": boot_median_ci(raw),
                "n_pos": sum(1 for x in raw_vals if x > 0), "n_neg": sum(1 for x in raw_vals if x < 0),
                "n_zero": sum(1 for x in raw_vals if abs(x) <= 1e-12),
                "wilcoxon_p": wilcoxon_signed_rank(raw_vals)["p_two_sided"],
                "sign_p": sign_test(raw_vals)["p_two_sided"],
            },
        }
        # B1: FAT SUM13 >= 20 restricted pairs (aligned with P1-2 list)
        raw20 = {g: raw[g] for g in fit}
        v20 = [raw20[g] for g in fit]
        entry["fat_sum13_ge20"] = {
            "n": len(v20), "median": r6(med(v20)), "q1": r6(pctl(v20, 0.25)),
            "q3": r6(pctl(v20, 0.75)), "ci95": boot_median_ci(raw20),
            "n_pos": sum(1 for x in v20 if x > 0), "n_neg": sum(1 for x in v20 if x < 0),
            "wilcoxon_p": wilcoxon_signed_rank(v20)["p_two_sided"],
            "sign_p": sign_test(v20)["p_two_sided"],
        }
        # B2: panel flag fat_ge20 (FAT TOTAL >= 20), cross-check with results_stage2.json
        rawt = {g: raw[g] for g in fit_t}
        vt = [rawt[g] for g in fit_t]
        entry["fat_total_ge20"] = {
            "n": len(vt), "median": r6(med(vt)), "q1": r6(pctl(vt, 0.25)),
            "q3": r6(pctl(vt, 0.75)), "ci95": boot_median_ci(rawt),
            "n_pos": sum(1 for x in vt if x > 0), "n_neg": sum(1 for x in vt if x < 0),
            "wilcoxon_p": wilcoxon_signed_rank(vt)["p_two_sided"],
            "sign_p": sign_test(vt)["p_two_sided"],
        }
        # C: shrinkage posterior mean difference
        shr = {g: sc_f[g]["post_mean"][c] - sc_g[g]["post_mean"][c] for g in common}
        shr_vals = [shr[g] for g in common]
        entry["shrunk"] = {
            "n": len(shr_vals), "median": r6(med(shr_vals)), "q1": r6(pctl(shr_vals, 0.25)),
            "q3": r6(pctl(shr_vals, 0.75)), "ci95": boot_median_ci(shr),
            "mean": r6(sum(shr_vals) / len(shr_vals)),
            "n_pos": sum(1 for x in shr_vals if x > 0), "n_neg": sum(1 for x in shr_vals if x < 0),
            "wilcoxon_p": wilcoxon_signed_rank(shr_vals)["p_two_sided"],
            "sign_p": sign_test(shr_vals)["p_two_sided"],
        }
        # D: DerSimonian-Laird random effects on raw paired differences
        d_i, v_i = [], []
        for g in common:
            pf, pg = getattr(df[g], sf), getattr(dg[g], sg)
            nf_i, ng_i = float(getattr(df[g], nf)), float(getattr(dg[g], ng))
            vi = max(pf * (1 - pf) / max(nf_i, 1.0), 1e-9) + max(pg * (1 - pg) / max(ng_i, 1.0), 1e-9)
            d_i.append(raw[g])
            v_i.append(vi)
        entry["dl_raw"] = dl_random_effects(d_i, v_i)
        d_is, v_is = [], []
        for g in common:
            pfs, pgs = sc_f[g]["post_mean"][c], sc_g[g]["post_mean"][c]
            nf_i, ng_i = float(getattr(df[g], nf)), float(getattr(dg[g], ng))
            vi = max(pfs * (1 - pfs) / max(nf_i, 1.0), 1e-9) + max(pgs * (1 - pgs) / max(ng_i, 1.0), 1e-9)
            d_is.append(shr[g])
            v_is.append(vi)
        entry["dl_shrunk"] = dl_random_effects(d_is, v_is)
        entry["max_abs_shift_raw_to_shrunk"] = r6(max(abs(shr[g] - raw[g]) for g in common))
        y["cats"][c] = entry
    paired[str(yr)] = y

# ---------------------------------------------------------------- cross-checks
s24 = stage2["diff_fat_minus_ge4"]["2024"]
for c in KEY:
    chk("raw_2024_median_" + c, abs(paired["2024"]["cats"][c]["raw"]["median"] - s24[c]["median"]) < 1e-6,
        (paired["2024"]["cats"][c]["raw"]["median"], s24[c]["median"]))
    chk("raw_2024_ci_" + c, paired["2024"]["cats"][c]["raw"]["ci95"] == s24[c]["ci95"],
        (paired["2024"]["cats"][c]["raw"]["ci95"], s24[c]["ci95"]))
    fg = stage2["sensitivity"]["fat_ge20"]["2024"][c]
    chk("fat_total_ge20_2024_median_" + c, abs(paired["2024"]["cats"][c]["fat_total_ge20"]["median"] - fg["median"]) < 1e-6,
        (paired["2024"]["cats"][c]["fat_total_ge20"]["median"], fg["median"]))
    chk("fat_total_ge20_2024_ci_" + c, paired["2024"]["cats"][c]["fat_total_ge20"]["ci95"] == fg["ci95"],
        (paired["2024"]["cats"][c]["fat_total_ge20"]["ci95"], fg["ci95"]))
    chk("fat_total_ge20_2024_wilcoxon_" + c,
        paired["2024"]["cats"][c]["fat_total_ge20"]["wilcoxon_p"] == fg["wilcoxon_p"])

chk("pairs_2024_28", paired["2024"]["n_pairs"], 28)
chk("pairs_2014_26", paired["2014"]["n_pairs"], 26)
chk("fat_total_ge20_pairs_2024_22", paired["2024"]["n_pairs_fat_total_ge20"], 22)
chk("fat_total_ge20_pairs_2014_22", paired["2014"]["n_pairs_fat_total_ge20"], 22)
chk("fat_sum13_ge20_pairs_2024_20", paired["2024"]["n_pairs_fat_sum13_ge20"], 20)
chk("fat_sum13_ge20_pairs_2014_20", paired["2014"]["n_pairs_fat_sum13_ge20"], 20)

for yr in (2024, 2014):
    for sev in ("FAT", "D_GE4"):
        for g, rec in sc4["by_year"][str(yr)][sev]["countries"].items():
            tot = sum(rec["post_mean"][c] for c in CATS)
            chk("post_mean_sum1_%s_%s_%s" % (yr, sev, g), abs(tot - 1.0) < 1e-4, tot)

# Direction checks for the three primary outcomes
for yr in ("2024", "2014"):
    for c, sign in (("PUB", 1), ("CON", 1), ("IND", -1)):
        e = paired[yr]["cats"][c]
        chk("sign_raw_%s_%s" % (yr, c), sign * e["raw"]["median"] > 0)
        chk("sign_fat_sum13_ge20_%s_%s" % (yr, c), sign * e["fat_sum13_ge20"]["median"] > 0)
        chk("sign_fat_total_ge20_%s_%s" % (yr, c), sign * e["fat_total_ge20"]["median"] > 0)
        chk("sign_shrunk_%s_%s" % (yr, c), sign * e["shrunk"]["median"] > 0)
        chk("sign_dl_raw_%s_%s" % (yr, c), sign * e["dl_raw"]["mean"] > 0)
        lo, hi = e["dl_raw"]["ci95"]
        if yr == "2024":
            chk("dl_raw_ci_excl0_%s_%s" % (yr, c), (lo > 0 and sign > 0) or (hi < 0 and sign < 0), (lo, hi))
        for tag in ("fat_sum13_ge20", "fat_total_ge20", "shrunk"):
            lo2, hi2 = e[tag]["ci95"]
            chk("%s_ci_excl0_%s_%s" % (tag, yr, c), (lo2 > 0 and sign > 0) or (hi2 < 0 and sign < 0), (lo2, hi2))

out = {
    "generated": "2026-12-24",
    "purpose": "Gate B v0.5 P1-1 small-count paired differences and P1-2 small-count list reconciliation",
    "seed": SEED, "bootstrap_B": B,
    "denominator": "SUM13 (src_* shares)",
    "lists_small_counts": lists,
    "paired": paired,
    "checks_total": checks,
    "checks_failed": len(fails),
    "failures": fails,
}
with open(BASE / "results_paired_smallcount_v07.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

print("checks_total", checks, "failed", len(fails))
for x in fails[:20]:
    print("FAIL", x)
for yr in ("2024", "2014"):
    y = paired[yr]
    print("=== %s n=%d fat_sum13_ge20 n=%d fat_total_ge20 n=%d ===" % (yr, y["n_pairs"], y["n_pairs_fat_sum13_ge20"], y["n_pairs_fat_total_ge20"]))
    for c in ["PUB", "CON", "IND", "AGR", "SERV", "HLTH"]:
        e = y["cats"][c]
        print("%-6s raw %7.2f (%.2f..%.2f) | s13ge20 %7.2f (%.2f..%.2f) n=%d p=%.4f | tge20 %7.2f | shrunk %7.2f (%.2f..%.2f) | DL %7.2f (%.2f..%.2f) I2=%.0f" % (
            c, e["raw"]["median"] * 100, e["raw"]["ci95"][0] * 100, e["raw"]["ci95"][1] * 100,
            e["fat_sum13_ge20"]["median"] * 100, e["fat_sum13_ge20"]["ci95"][0] * 100, e["fat_sum13_ge20"]["ci95"][1] * 100,
            e["fat_sum13_ge20"]["n"], e["fat_sum13_ge20"]["wilcoxon_p"], e["fat_total_ge20"]["median"] * 100,
            e["shrunk"]["median"] * 100, e["shrunk"]["ci95"][0] * 100, e["shrunk"]["ci95"][1] * 100,
            e["dl_raw"]["mean"] * 100, e["dl_raw"]["ci95"][0] * 100, e["dl_raw"]["ci95"][1] * 100,
            e["dl_raw"]["I2"]))
print("lists 2024", json.dumps(lists["2024"], ensure_ascii=False))
print("lists 2014", json.dumps(lists["2014"], ensure_ascii=False))

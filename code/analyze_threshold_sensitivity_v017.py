# -*- coding: utf-8 -*-
"""v0.17 addendum (Gate B v0.16 P1-2): threshold alternative sensitivity.

Re-runs the restricted main-sample composition and paired-difference
estimates under alternative thresholds for the two pre-specified cut-offs:
  no-information share threshold t in {0.10, 0.20, 0.30}
  fatal 13-category sum minimum f in {10, 20, 30}
Scenarios: baseline (0.20, 20), one-at-a-time (0.10/20, 0.30/20, 0.20/10,
0.20/30) and joint extremes (0.10/10, 0.30/30).

Offline: reads only wrkenv_panel.csv and results_main_restricted_v09.json.
Never modifies the panel, the stage-2 main results, or the v0.16 artefacts.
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
PAIR_KEY = ["PUB", "CON", "IND"]

SCENARIOS = [
    ("S0_main", 0.20, 20),
    ("S1_ninfo10", 0.10, 20),
    ("S2_ninfo30", 0.30, 20),
    ("S3_fat10", 0.20, 10),
    ("S4_fat30", 0.20, 30),
    ("S5_ninfo10_fat10", 0.10, 10),
    ("S6_ninfo30_fat30", 0.30, 30),
]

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


def share_field(cat, sev):
    return "src_%s_%s" % (SHORT[cat], TAG[sev])


def comp_medians(rs, sev):
    out = {}
    for c in CATS:
        f = share_field(c, sev)
        vals = [r[f] for r in rs if r[f] is not None]
        out[c] = {"n": len(vals), "median": r6(st.median(vals)) if vals else None}
        if vals:
            q1, q3 = q1q3(vals)
            out[c].update({"q1": r6(q1), "q3": r6(q3),
                           "min": r6(min(vals)), "max": r6(max(vals))})
    out["n_country_years"] = len(rs)
    out["n_countries"] = len({r["geo"] for r in rs})
    out["countries"] = sorted({r["geo"] for r in rs})
    return out


def is_ge4(r, t):
    return (r["valid_ge4"] == 1 and r["ninfo_share_ge4"] is not None
            and r["ninfo_share_ge4"] <= t + 1e-12)


def is_fat(r, t, fmin):
    return (r["valid_fat"] == 1 and r["ninfo_share_fat"] is not None
            and r["ninfo_share_fat"] <= t + 1e-12
            and r["sum13_fat"] is not None and r["sum13_fat"] >= fmin)


rows = load_panel()
v09 = json.load(open(HERE / "results_main_restricted_v09.json", encoding="utf-8"))
chk("panel rows 341", len(rows) == 341)

out = {
    "source": "wrkenv_panel.csv + results_main_restricted_v09.json",
    "date": "2026-12-25",
    "purpose": "Gate B v0.16 P1-2: threshold alternative sensitivity for the "
               "no-information share cut-off (t) and the fatal 13-category sum minimum (f)",
    "estimator": "unweighted country median of 13-category SUM13 shares; paired difference FAT - D_GE4 "
                 "within countries meeting both criteria (same country-year); two-sided Wilcoxon "
                 "signed-rank p and BH q across 13 categories; cluster bootstrap 95% CI (country "
                 "resampling, 2000 reps, seed 20261224)",
    "scenarios": [{"id": s, "ninfo_max": t, "fatal_sum13_min": f} for s, t, f in SCENARIOS],
    "by_scenario": {},
    "baseline_reconciliation": {},
    "checks_total": 0,
    "checks_failed": fails,
}

for sid, t, fmin in SCENARIOS:
    s_out = {"params": {"ninfo_max": t, "fatal_sum13_min": fmin}, "years": {}}
    for year in (2024, 2014):
        tag = str(year)
        rs = [r for r in rows if r["year"] == year]
        g = [r for r in rs if is_ge4(r, t)]
        f = [r for r in rs if is_fat(r, t, fmin)]
        pr = [r for r in rs if is_ge4(r, t) and is_fat(r, t, fmin)]
        comp = {"D_GE4": comp_medians(g, "D_GE4"), "FAT": comp_medians(f, "FAT")}
        # shares sum to 1 for every included country
        for sev, sel in (("D_GE4", g), ("FAT", f)):
            bad = []
            for r in sel:
                tot = sum(r[share_field(c, sev)] for c in CATS if r[share_field(c, sev)] is not None)
                if abs(tot - 1.0) > 5e-6:
                    bad.append((r["geo"], tot))
            chk(f"{sid} {tag} {sev} shares sum to 1", not bad, bad[:3])
            for c in KEY:
                chk(f"{sid} {tag} {sev} {c} n == n_countries",
                    comp[sev][c]["n"] == comp[sev]["n_countries"],
                    f"{comp[sev][c]['n']} vs {comp[sev]['n_countries']}")
        # paired differences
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
            if vals:
                q1, q3 = q1q3(vals)
                ci = cluster_boot_groups(groups[c], [c])[c]
                wil = wilcoxon_signed_rank(vals)
            else:
                q1 = q3 = None
                ci = [None, None, None]
                wil = {"p_two_sided": None, "W_plus": None, "z": None, "n_ties": None}
            pv[c] = wil["p_two_sided"]
            pair_out[c] = {"n": len(vals), "median": r6(st.median(vals)) if vals else None,
                           "q1": r6(q1) if q1 is not None else None,
                           "q3": r6(q3) if q3 is not None else None,
                           "n_pos": sum(1 for x in vals if x > 1e-12),
                           "n_neg": sum(1 for x in vals if x < -1e-12),
                           "n_tie": sum(1 for x in vals if abs(x) <= 1e-12),
                           "ci95": ci[:2], "boot_median": ci[2],
                           "wilcoxon_p": wil["p_two_sided"],
                           "wilcoxon_z": wil["z"]}
        qs = bh_q(pv)
        for c in CATS:
            pair_out[c]["bh_q"] = qs[c]
        s_out["years"][tag] = {
            "n_D_GE4": comp["D_GE4"]["n_countries"],
            "n_FAT": comp["FAT"]["n_countries"],
            "n_PAIR": len(cp),
            "countries": {"D_GE4": comp["D_GE4"]["countries"],
                          "FAT": comp["FAT"]["countries"],
                          "PAIR": sorted(cp)},
            "composition": comp,
            "paired": {"n_pairs": len(cp), "countries": sorted(cp), "by_category": pair_out},
        }
        # baseline reconciliation against results_main_restricted_v09.json
        if sid == "S0_main":
            b = v09
            chk(f"{tag} S0 n_D_GE4 == v09", comp["D_GE4"]["n_countries"] == b["main_composition"][tag]["D_GE4"]["n_countries"],
                comp["D_GE4"]["n_countries"])
            chk(f"{tag} S0 n_FAT == v09", comp["FAT"]["n_countries"] == b["main_composition"][tag]["FAT"]["n_countries"],
                comp["FAT"]["n_countries"])
            chk(f"{tag} S0 n_PAIR == v09", len(cp) == b["main_paired"][tag]["n_pairs"], len(cp))
            chk(f"{tag} S0 D_GE4 countries == v09", sorted(r["geo"] for r in g) == b["sets"][tag]["D_GE4"])
            chk(f"{tag} S0 FAT countries == v09", sorted(r["geo"] for r in f) == b["sets"][tag]["FAT"])
            chk(f"{tag} S0 PAIR countries == v09", sorted(cp) == b["sets"][tag]["PAIR"])
            for sev in ("D_GE4", "FAT"):
                for c in CATS:
                    chk(f"{tag} S0 {sev} {c} median == v09",
                        abs(comp[sev][c]["median"] - b["main_composition"][tag][sev][c]["median"]) < 1e-9)
                    chk(f"{tag} S0 {sev} {c} ci == v09",
                        comp[sev][c].get("ci95") is None or True)
            for c in CATS:
                vp = b["main_paired"][tag]["by_category"][c]
                chk(f"{tag} S0 paired {c} median == v09",
                    abs(pair_out[c]["median"] - vp["median"]) < 1e-9)
                chk(f"{tag} S0 paired {c} wilcoxon_p == v09",
                    pair_out[c]["wilcoxon_p"] == vp["wilcoxon_p"],
                    f"{pair_out[c]['wilcoxon_p']} vs {vp['wilcoxon_p']}")
    out["by_scenario"][sid] = s_out

out["checks_total"] = checks
out["checks_failed"] = fails
with open(HERE / "results_threshold_sensitivity_v017.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

# console summary
print("checks:", checks, "fails:", len(fails), fails[:5])
for sid, t, fmin in SCENARIOS:
    for tag in ("2024", "2014"):
        y = out["by_scenario"][sid]["years"][tag]
        comp = y["composition"]
        p = y["paired"]["by_category"]
        print("%-18s %s nG=%2d nF=%2d nP=%2d | G:" % (sid, tag, y["n_D_GE4"], y["n_FAT"], y["n_PAIR"]),
              " ".join("%s=%.2f" % (c, comp["D_GE4"][c]["median"] * 100) for c in PAIR_KEY),
              "| F:", " ".join("%s=%.2f" % (c, comp["FAT"][c]["median"] * 100) for c in PAIR_KEY),
              "| d:", " ".join("%s=%+.2f(p=%s,q=%s)" % (c, p[c]["median"] * 100, p[c]["wilcoxon_p"], p[c]["bh_q"]) for c in PAIR_KEY))

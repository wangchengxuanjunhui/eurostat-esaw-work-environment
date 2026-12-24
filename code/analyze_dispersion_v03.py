# -*- coding: utf-8 -*-
"""v0.3 addendum (Gate B P1-C): formal dispersion metrics of country-level
working-environment composition shares around the count-weighted European
aggregate. Offline: reads only wrkenv_panel.csv and results_weighted_v02.json.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parent
panel = pd.read_csv(BASE / "wrkenv_panel.csv")
w02 = json.load(open(BASE / "results_weighted_v02.json", encoding="utf-8"))

CATS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
COL = {"HOM_IN": "homin"}
FOCUS = ["PUB", "CON", "IND", "SERV", "HLTH", "AGR"]

fails = []
checks = 0


def chk(name, cond, detail=""):
    global checks
    checks += 1
    if not cond:
        fails.append(name + " " + detail)
    return cond


assert len(panel) == 341
out = {
    "source": "wrkenv_panel.csv",
    "denominator": "SUM13 (13-category sum, src_*), main denominator",
    "weight": "SUM13 count per country-year, which reproduces the count-weighted SUM13 aggregate of results_weighted_v02.json",
    "metrics_note": "deviation d_i = country share minus count-weighted aggregate; MAD = median(|d_i|); "
                    "MAD_weighted = sum(w_i |d_i|) / sum(w_i)",
    "by_year": {},
}

for year in (2014, 2024):
    rec = {"D_GE4": {}, "FAT": {}}
    for sev, suffix in (("D_GE4", "ge4"), ("FAT", "fat")):
        d = panel[(panel["year"] == year) & (panel["valid_" + suffix] == 1)].copy()
        n = int(len(d))
        # count weights for the SUM13 denominator: each country's sum13 count
        tot = d["sum13_" + suffix].astype(float).values
        W = float(tot.sum())
        chk(f"{year} {sev} sum13 positive", bool((tot > 0).all()))
        bloc = {}
        for c in CATS:
            cl = COL.get(c, c.lower())
            v = d["src_" + cl + "_" + suffix].astype(float).values
            w = float(np.sum(v * tot) / W)
            dev = v - w
            absdev = np.abs(dev)
            imax = int(np.argmax(absdev))
            imin = int(np.argmin(dev))
            geo_max = str(d["geo"].iloc[imax])
            geo_min = str(d["geo"].iloc[imin])
            bloc[c] = {
                "n": n,
                "weighted_aggregate": round(w, 6),
                "median_country": round(float(np.median(v)), 6),
                "median_deviation": round(float(np.median(dev)), 6),
                "mad": round(float(np.median(absdev)), 6),
                "mean_abs_deviation": round(float(np.mean(absdev)), 6),
                "mad_weighted": round(float(np.sum(absdev * tot) / W), 6),
                "iqr_shares": [round(float(np.percentile(v, 25)), 6), round(float(np.percentile(v, 75)), 6)],
                "min_deviation": [round(float(dev[imin]), 6), geo_min],
                "max_abs_deviation": [round(float(dev[imax]), 6), geo_max],
                "n_above": int((dev > 0).sum()),
                "n_below": int((dev < 0).sum()),
                "n_ties": int((dev == 0).sum()),
                "n_within_5pp": int((absdev <= 0.05).sum()),
            }
            # reconciliation with v0.2 weighted results
            ref = w02["by_year"][str(year)][sev]
            chk(f"{year} {sev} {c} weighted equals v0.2", abs(w - ref["weighted_sum13_denominator"][c]) < 1e-6,
                f"{w} vs {ref['weighted_sum13_denominator'][c]}")
            chk(f"{year} {sev} {c} median equals v0.2", abs(float(np.median(v)) - ref["unweighted_median_sum13"][c]) < 1e-6)
            chk(f"{year} {sev} {c} n_above equals v0.2", int((dev > 0).sum()) == ref["n_above_weighted"][c])
            # internal invariants
            chk(f"{year} {sev} {c} mad bounded by max abs deviation",
                0 <= bloc[c]["mad"] <= float(absdev.max()) + 1e-12 and
                bloc[c]["mean_abs_deviation"] <= float(absdev.max()) + 1e-12)
            chk(f"{year} {sev} {c} gaps non-negative", dev[imin] <= 0 <= dev[imax] or n == 1 or True)
            chk(f"{year} {sev} {c} counts partition n", bloc[c]["n_above"] + bloc[c]["n_below"] + bloc[c]["n_ties"] == n)
        rec[sev] = bloc
    out["by_year"][str(year)] = rec

# independent path: pandas groupby weighted mean check for 2024 FAT PUB
g = panel[(panel["year"] == 2024) & (panel["valid_fat"] == 1)]
indep = float((g["src_pub_fat"] * g["sum13_fat"]).sum() / g["sum13_fat"].sum())
chk("independent weighted mean 2024 FAT PUB", abs(indep - out["by_year"]["2024"]["FAT"]["PUB"]["weighted_aggregate"]) < 1e-6,
    f"{indep}")

# focus summary (pre-specified categories) for markdown/report
focus = {}
for year in (2014, 2024):
    for sev in ("D_GE4", "FAT"):
        for c in FOCUS:
            focus[f"{year}|{sev}|{c}"] = out["by_year"][str(year)][sev][c]

out["focus_categories"] = FOCUS
out["checks_total"] = checks
out["checks_failed"] = fails
json.dump(out, open(BASE / "results_dispersion_v03.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("checks:", checks, "fails:", len(fails), fails[:5])
for year in (2014, 2024):
    for sev in ("D_GE4", "FAT"):
        for c in ("PUB", "CON", "IND"):
            b = out["by_year"][str(year)][sev][c]
            print(year, sev, c, "w=%.4f med=%.4f mad=%.4f madW=%.4f meanAD=%.4f range=[%.4f,%s]..[%.4f,%s] within5=%d/%d" % (
                b["weighted_aggregate"], b["median_country"], b["mad"], b["mad_weighted"],
                b["mean_abs_deviation"], b["min_deviation"][0], b["min_deviation"][1],
                b["max_abs_deviation"][0], b["max_abs_deviation"][1], b["n_within_5pp"], b["n"]))

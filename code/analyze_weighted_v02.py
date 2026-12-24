# -*- coding: utf-8 -*-
"""v0.2 co-primary addendum: count-weighted European aggregate composition shares
(weighted by the official reported TOTAL) and dispersion of country shares around it.
Offline, reads only wrkenv_panel.csv and results_stage2.json.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parent
panel = pd.read_csv(BASE / "wrkenv_panel.csv")
res = json.load(open(BASE / "results_stage2.json", encoding="utf-8"))
CATS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
COL = {"HOM_IN": "homin"}
assert len(panel) == 341

def q_idx(sorted_vals, q):
    # index-based quartile method consistent with stage 2 (linear interpolation on n-1? verify against json below)
    return float(np.quantile(sorted_vals, q, method="linear"))

out = {"source": "wrkenv_panel.csv", "weights": "official reported TOTAL per country-year", "by_year": {}}
fails = []
def chk(name, cond, detail=""):
    if not cond:
        fails.append(name + " " + detail)
    return cond

for year in (2014, 2024):
    rec = {"D_GE4": {}, "FAT": {}}
    for sev, suffix in (("D_GE4", "ge4"), ("FAT", "fat")):
        d = panel[(panel["year"] == year) & (panel["valid_" + suffix] == 1)].copy()
        rec[sev]["n"] = int(len(d))
        rec[sev]["n_countries"] = int(d["geo"].nunique())
        tot = float(d["total_" + suffix].sum())
        s13 = float(d["sum13_" + suffix].sum())
        rec[sev]["sum_total"] = tot
        rec[sev]["sum_sum13"] = s13
        rec[sev]["weighted_total_denominator"] = {}
        rec[sev]["weighted_sum13_denominator"] = {}
        rec[sev]["unweighted_median_sum13"] = {}
        rec[sev]["n_above_weighted"] = {}
        rec[sev]["iqr_sum13"] = {}
        for c in CATS:
            cl = COL.get(c, c.lower())
            w_tot = float(d["n_" + cl + "_" + suffix].sum()) / tot
            w_s13 = float(d["n_" + cl + "_" + suffix].sum()) / s13
            vals = d["src_" + cl + "_" + suffix].astype(float).values if ("src_" + cl + "_" + suffix) in d.columns else d["share_" + cl + "_" + suffix].astype(float).values
            rec[sev]["weighted_total_denominator"][c] = round(w_tot, 6)
            rec[sev]["weighted_sum13_denominator"][c] = round(w_s13, 6)
            rec[sev]["unweighted_median_sum13"][c] = round(float(np.median(vals)), 6)
            rec[sev]["n_above_weighted"][c] = int((vals > w_s13).sum())
            rec[sev]["iqr_sum13"][c] = [round(float(np.percentile(vals, 25)), 6), round(float(np.percentile(vals, 75)), 6)]
        # consistency: weighted SUM13 shares sum to 1; weighted TOTAL shares sum to sum13/total
        chk(f"{year} {sev} sum13 shares sum to 1",
            abs(sum(rec[sev]["weighted_sum13_denominator"].values()) - 1.0) < 1e-4,
            str(sum(rec[sev]["weighted_sum13_denominator"].values())))
        chk(f"{year} {sev} weighted TOTAL shares sum to coverage",
            abs(sum(rec[sev]["weighted_total_denominator"].values()) - s13 / tot) < 1e-4)
        # reconciliation with results_stage2.json medians
        comp = res[f"composition_{year}"]["SUM13"][sev]
        for c in CATS:
            if abs(comp[c]["median"] - rec[sev]["unweighted_median_sum13"][c]) > 1e-6:
                fails.append(f"median mismatch {year} {sev} {c}")
    out["by_year"][str(year)] = rec

# weighted paired differences 2024 and 2014 (weight = FAT total)
for year in (2014, 2024):
    d = panel[(panel["year"] == year) & (panel["valid_ge4"] == 1) & (panel["valid_fat"] == 1)].copy()
    w = d["total_fat"].astype(float).values
    rec = {"n_pairs": int(len(d))}
    for c in CATS:
        cl = COL.get(c, c.lower())
        diff = d["src_" + cl + "_fat"].astype(float).values - d["src_" + cl + "_ge4"].astype(float).values
        rec[c] = {"weighted_mean_diff": round(float(np.sum(diff * w) / np.sum(w)), 6),
                  "unweighted_median_diff": round(float(np.median(diff)), 6)}
    out.setdefault("weighted_paired_diff", {})[str(year)] = rec

# coverage > 100% frequency (P2.1)
cov = {}
for sev, suffix in (("D_GE4", "ge4"), ("FAT", "fat")):
    d = panel[panel["valid_" + suffix] == 1]
    cov[sev] = {"valid": int(len(d)), "cov_gt_1": int((d["cov_" + suffix] > 1.0000001).sum()),
                "cov_eq_1": int((d["cov_" + suffix].round(6) == 1.0).sum()),
                "cov_max": round(float(d["cov_" + suffix].max()), 6),
                "cov_gt_1_geos": d.loc[d["cov_" + suffix] > 1.0000001, ["geo", "year", "cov_" + suffix]].round(4).to_dict("records")}
out["coverage"] = cov
out["zero_sum13_countries"] = {}
for year in (2014, 2024):
    d = panel[panel["year"] == year]
    out["zero_sum13_countries"][str(year)] = {
        "ge4": sorted(d.loc[(d["total_ge4"] > 0) & (d["sum13_ge4"].fillna(0) == 0), "geo"].tolist()),
        "fat": sorted(d.loc[(d["total_fat"] > 0) & (d["sum13_fat"].fillna(0) == 0), "geo"].tolist()),
    }
out["checks_failed"] = fails
out["checks_total"] = 4 + 2 * 13 * 2
json.dump(out, open(BASE / "results_weighted_v02.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("fails:", fails)
print("2024 SUM13 weighted D_GE4 IND %.2f%% median %.2f%% | FAT PUB %.2f%% median %.2f%%" % (
    out["by_year"]["2024"]["D_GE4"]["weighted_sum13_denominator"]["IND"] * 100,
    out["by_year"]["2024"]["D_GE4"]["unweighted_median_sum13"]["IND"] * 100,
    out["by_year"]["2024"]["FAT"]["weighted_sum13_denominator"]["PUB"] * 100,
    out["by_year"]["2024"]["FAT"]["unweighted_median_sum13"]["PUB"] * 100))
print(json.dumps(out["weighted_paired_diff"]["2024"]["PUB"], ensure_ascii=False), json.dumps(out["weighted_paired_diff"]["2024"]["CON"], ensure_ascii=False), json.dumps(out["weighted_paired_diff"]["2024"]["IND"], ensure_ascii=False))
print(json.dumps(out["coverage"], ensure_ascii=False)[:500])


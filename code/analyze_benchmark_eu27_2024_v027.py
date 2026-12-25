# -*- coding: utf-8 -*-
"""Round-010 candidate 1 (Eurostat ESAW hsw_ph3_02) v0.27 P1-2 analysis.

Response to Gate B v0.26 P1-2: add the SAME-EXTRACTION, SAME-DENOMINATOR
2024 EU27 aggregate (hsw_ph3_02, unit NR, sex T, age TOTAL, NACE TOTAL,
geo EU27_2020, time 2024) on the 13-category sum denominator (SUM13) and
compare it with the 2024 restricted main-sample country medians and the 2024
full valid sample country medians already stored in stage 2.  Also computes
a count-weighted aggregate over the same restricted-main-sample countries
(from wrkenv_panel.csv), so the weighting and country-set components of the
difference can be described separately.

Offline only: reads the stage 1 cached JSON-stat, the stage 2 panel CSV and
the stage 2 JSON results.  No network, no change to previous outputs.
"""
import json
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

S1 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段1-Eurostat作业环境\_cache\hsw_ph3_02_NR_all.json")
S2 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat作业环境")
CATS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
TAG = {"D_GE4": "ge4", "FAT": "fat"}
EU27 = ["AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "EL", "HU", "IE", "IT",
        "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE"]


def sha_head(p, n=16):
    h = hashlib.sha256()
    h.update(p.read_bytes())
    return h.hexdigest()[:n]


def pct_col(cat):
    return "homin" if cat == "HOM_IN" else ("undgrd" if cat == "UNDGRD" else cat.lower())


cache = json.loads(S1.read_text(encoding="utf-8"))
dim, order, sizes, val = cache["dimension"], cache["id"], cache["size"], cache["value"]
status_all = cache.get("status", {})


def idx_pos(**kw):
    return [dim[name]["category"]["index"][kw[name]] if name in kw else 0 for name in order]


def cell(**kw):
    n = 0
    for s, i in zip(sizes, idx_pos(**kw)):
        n = n * s + i
    return n


def get(**kw):
    k = str(cell(**kw))
    return val.get(k), status_all.get(k)


R = json.loads((S2 / "results_main_restricted_v09.json").read_text(encoding="utf-8"))
RES = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
B22 = json.loads((S2 / "results_benchmark_all13_v022.json").read_text(encoding="utf-8"))
panel = pd.read_csv(S2 / "wrkenv_panel.csv", encoding="utf-8-sig")

chk = {"assertions": 0, "fails": []}


def need(cond, msg):
    chk["assertions"] += 1
    if not cond:
        chk["fails"].append(msg)
    return cond


def eu_aggregate(year, sev):
    counts = {}
    flags = {}
    for c in CATS:
        v, st = get(freq="A", wrkenv=c, severity=sev, nace_r2="TOTAL", sex="T", age="TOTAL",
                    unit="NR", geo="EU27_2020", time=str(year))
        need(v is not None, f"EU27 {year} {sev} {c} value present")
        if st:
            flags[c] = st
        counts[c] = int(v)
    total, st_t = get(freq="A", wrkenv="TOTAL", severity=sev, nace_r2="TOTAL", sex="T", age="TOTAL",
                      unit="NR", geo="EU27_2020", time=str(year))
    ninfo, st_n = get(freq="A", wrkenv="NINFO", severity=sev, nace_r2="TOTAL", sex="T", age="TOTAL",
                      unit="NR", geo="EU27_2020", time=str(year))
    need(total is not None and total > 0, f"EU27 {year} {sev} TOTAL present")
    need(ninfo is not None, f"EU27 {year} {sev} NINFO present")
    if st_t:
        flags["TOTAL"] = st_t
    if st_n:
        flags["NINFO"] = st_n
    total = int(total)
    ninfo = int(ninfo)
    s13 = int(sum(counts.values()))
    resid = total - s13 - ninfo
    return {
        "counts": counts,
        "total": total,
        "ninfo": ninfo,
        "sum13": s13,
        "residual_audit": resid,
        "coverage_sum13_over_total": s13 / total,
        "ninfo_share": ninfo / total,
        "residual_share": resid / total,
        "share_sum13": {c: counts[c] / s13 for c in CATS},
        "share_total": {c: counts[c] / total for c in CATS},
        "flags": flags,
    }


def country_sum_check(year, sev):
    """Compare EU27_2020 aggregate with the sum of the 27 member states (rounding audit)."""
    diffs = {}
    for c in CATS + ["TOTAL", "NINFO"]:
        v_eu, _ = get(freq="A", wrkenv=c, severity=sev, nace_r2="TOTAL", sex="T", age="TOTAL",
                      unit="NR", geo="EU27_2020", time=str(year))
        s = 0
        missing = []
        for g in EU27:
            v, _ = get(freq="A", wrkenv=c, severity=sev, nace_r2="TOTAL", sex="T", age="TOTAL",
                       unit="NR", geo=g, time=str(year))
            if v is None:
                missing.append(g)
            else:
                s += int(v)
        diffs[c] = {"eu27": int(v_eu), "sum27": int(s), "diff": int(v_eu) - int(s), "missing": missing}
    max_abs = max(abs(x["diff"]) for x in diffs.values())
    return {"max_abs_diff": max_abs, "any_missing": any(x["missing"] for x in diffs.values()), "cells": diffs}


def compare_rows(med_src, eu):
    rows = []
    for c in CATS:
        mc = med_src[c]
        med_pct = mc["median"] * 100
        lo_pct, hi_pct = [x * 100 for x in mc["ci95"]]
        eu_pct = eu["share_sum13"][c] * 100
        eu_tot_pct = eu["share_total"][c] * 100
        diff = med_pct - eu_pct
        shifted = [lo_pct - eu_pct, hi_pct - eu_pct]
        rows.append({
            "cat": c,
            "n": mc["n"],
            "median_pct": med_pct,
            "median_pct_2dp": round(med_pct, 2),
            "ci95_pct": [lo_pct, hi_pct],
            "ci95_pct_2dp": [round(lo_pct, 2), round(hi_pct, 2)],
            "eu27_s13_pct": eu_pct,
            "eu27_s13_pct_2dp": round(eu_pct, 2),
            "eu27_total_pct_audit": eu_tot_pct,
            "diff_pp": diff,
            "diff_pp_2dp": round(diff, 2),
            "shifted_ci95_pp": shifted,
            "shifted_ci95_pp_2dp": [round(shifted[0], 2), round(shifted[1], 2)],
            "includes_zero": bool(shifted[0] <= 0 <= shifted[1]),
        })
    n_inc = sum(1 for r in rows if r["includes_zero"])
    return {"rows": rows, "n_includes_zero": n_inc, "n_excludes_zero": 13 - n_inc}


def panel_aggregate(geos, year, sev):
    tag = TAG[sev]
    sub = panel[(panel["year"] == year) & (panel["geo"].isin(geos))]
    counts = {c: float(sub["n_%s_%s" % (pct_col(c), tag)].sum()) for c in CATS}
    s13 = float(sub["sum13_" + tag].sum())
    total = float(sub["total_" + tag].sum())
    ninfo = float(sub["ninfo_" + tag].sum())
    need(abs(sum(counts.values()) - s13) <= 1.0, f"panel aggregate counts sum {sev} {year} {sum(counts.values())} vs {s13}")
    need(len(sub) == len(geos), f"panel aggregate rows {sev} {year} {len(sub)} == {len(geos)}")
    return {
        "n_countries": len(geos),
        "countries": sorted(geos),
        "counts": counts,
        "sum13": s13,
        "total": total,
        "ninfo": ninfo,
        "coverage_sum13_over_total": s13 / total,
        "ninfo_share": ninfo / total,
        "share_sum13": {c: counts[c] / s13 for c in CATS},
        "share_total": {c: counts[c] / total for c in CATS},
        "ninfo_share_median": float(sub["ninfo_share_" + tag].median()),
        "coverage_median": float(sub["cov_" + tag].median()),
    }


out = {
    "purpose": "v0.27 P1-2 same-extraction same-denominator 2024 EU27 aggregate benchmark for hsw_ph3_02",
    "date": "2026-12-25",
    "sources": {
        "cache": {"path": str(S1), "sha256_head": sha_head(S1)},
        "results_main_restricted_v09.json": {"sha256_head": sha_head(S2 / "results_main_restricted_v09.json")},
        "results_stage2.json": {"sha256_head": sha_head(S2 / "results_stage2.json")},
        "results_benchmark_all13_v022.json": {"sha256_head": sha_head(S2 / "results_benchmark_all13_v022.json")},
        "wrkenv_panel.csv": {"sha256_head": sha_head(S2 / "wrkenv_panel.csv")},
    },
    "denominator": "SUM13 (13-category sum) for the EU27 2024 aggregate and the country medians; TOTAL-denominator shares stored as audit only",
    "eu27": {},
    "eu27_2023_reference_audit": {},
    "eu27_change_2023_2024_pp": {},
    "comparisons": {},
    "boundaries": {},
}

for sev in ("D_GE4", "FAT"):
    tag = TAG[sev]
    eu24 = eu_aggregate(2024, sev)
    eu23 = eu_aggregate(2023, sev)
    cs24 = country_sum_check(2024, sev)
    cs23 = country_sum_check(2023, sev)

    # flags must be empty for both years and both severities (no break/unreliable flags on the EU27 aggregate)
    need(len(eu24["flags"]) == 0, f"EU27 2024 {sev} flags {eu24['flags']}")
    need(len(eu23["flags"]) == 0, f"EU27 2023 {sev} flags {eu23['flags']}")
    # rounding audit: EU27 aggregate equals the sum of 27 member states within +/-1 (D_GE4 rounded by Eurostat)
    # Eurostat rounds aggregate and member cells independently, so D_GE4 cells can differ by up to 2
    need(cs24["max_abs_diff"] <= 2, f"EU27 2024 {sev} country sum max diff {cs24['max_abs_diff']}")
    need(cs23["max_abs_diff"] <= 2, f"EU27 2023 {sev} country sum max diff {cs23['max_abs_diff']}")
    need(not cs24["any_missing"] and not cs23["any_missing"], f"EU27 {sev} member cells missing")
    # residual is zero up to +/-1 rounding
    need(abs(eu24["residual_audit"]) <= 2, f"EU27 2024 {sev} residual {eu24['residual_audit']}")
    need(abs(eu23["residual_audit"]) <= 2, f"EU27 2023 {sev} residual {eu23['residual_audit']}")
    # shares sum to 1
    need(abs(sum(eu24["share_sum13"].values()) - 1) < 1e-12, f"EU27 2024 {sev} sum13 shares sum to 1")
    need(abs(sum(eu24["share_total"].values()) - eu24["sum13"] / eu24["total"]) < 1e-12,
         f"EU27 2024 {sev} total shares sum to coverage")

    # reproduce v0.22 2023 reference values (13 categories x 2 denominators)
    for r in B22["rows"][sev]["rows"]:
        c = r["cat"]
        need(round(eu23["share_sum13"][c] * 100, 2) == r["eu_s13"],
             f"v022 audit {sev} {c} s13 {round(eu23['share_sum13'][c] * 100, 2)} vs {r['eu_s13']}")
        need(round(eu23["share_total"][c] * 100, 2) == r["eu_total_audit"],
             f"v022 audit {sev} {c} total {round(eu23['share_total'][c] * 100, 2)} vs {r['eu_total_audit']}")
    need(eu23["total"] == B22["rows"][sev]["eu27_total"], f"v022 audit {sev} total")
    need(eu23["ninfo"] == B22["rows"][sev]["eu27_ninfo"], f"v022 audit {sev} ninfo")
    need(eu23["sum13"] == B22["rows"][sev]["eu27_s13"], f"v022 audit {sev} s13")

    out["eu27"]["2024|" + sev] = {
        "severity": sev, "year": 2024, "geo": "EU27_2020", "unit": "NR",
        "total": eu24["total"], "ninfo": eu24["ninfo"], "sum13": eu24["sum13"],
        "residual_audit": eu24["residual_audit"],
        "coverage_sum13_over_total": eu24["coverage_sum13_over_total"],
        "ninfo_share": eu24["ninfo_share"],
        "residual_share": eu24["residual_share"],
        "counts": eu24["counts"],
        "share_sum13_pct": {c: eu24["share_sum13"][c] * 100 for c in CATS},
        "share_sum13_pct_2dp": {c: round(eu24["share_sum13"][c] * 100, 2) for c in CATS},
        "share_total_pct": {c: eu24["share_total"][c] * 100 for c in CATS},
        "share_total_pct_2dp": {c: round(eu24["share_total"][c] * 100, 2) for c in CATS},
        "flags": eu24["flags"],
        "country_sum_check": {"max_abs_diff": cs24["max_abs_diff"], "any_missing": cs24["any_missing"]},
    }
    out["eu27_2023_reference_audit"]["2023|" + sev] = {
        "severity": sev, "year": 2023, "geo": "EU27_2020",
        "total": eu23["total"], "ninfo": eu23["ninfo"], "sum13": eu23["sum13"],
        "coverage_sum13_over_total": eu23["coverage_sum13_over_total"],
        "ninfo_share": eu23["ninfo_share"],
        "share_sum13_pct": {c: eu23["share_sum13"][c] * 100 for c in CATS},
        "share_total_pct": {c: eu23["share_total"][c] * 100 for c in CATS},
        "country_sum_check": {"max_abs_diff": cs23["max_abs_diff"], "any_missing": cs23["any_missing"]},
    }
    out["eu27_change_2023_2024_pp"]["sum13|" + sev] = {
        c: (eu24["share_sum13"][c] - eu23["share_sum13"][c]) * 100 for c in CATS
    }
    out["eu27_change_2023_2024_pp"]["total|" + sev] = {
        c: (eu24["share_total"][c] - eu23["share_total"][c]) * 100 for c in CATS
    }
    out["eu27_change_2023_2024_pp"]["ninfo_share|" + sev] = (eu24["ninfo_share"] - eu23["ninfo_share"])
    out["eu27_change_2023_2024_pp"]["coverage|" + sev] = (
        eu24["coverage_sum13_over_total"] - eu23["coverage_sum13_over_total"])

    # restricted main sample medians (stage 2 restricted main results) compared with 2024 EU27
    main24 = R["main_composition"]["2024"][sev]
    for c in CATS:
        need(main24[c]["n"] == len(R["sets"]["2024"][sev]), f"restricted n {sev} {c}")
    comp_main = compare_rows(main24, eu24)
    # cross-check the panel median for the same restricted set
    rset = R["sets"]["2024"][sev]
    sub = panel[(panel["year"] == 2024) & (panel["geo"].isin(rset))]
    for c in CATS:
        pmed = float(sub["src_%s_%s" % (pct_col(c), tag)].median())
        need(abs(pmed - main24[c]["median"]) < 1e-6,
             f"panel median cross-check {sev} {c}: {pmed} vs {main24[c]['median']}")

    # full valid sample 2024 medians from results_stage2 composition_2024 SUM13 vs 2024 EU27
    full24 = RES["composition_2024"]["SUM13"][sev]
    for c in CATS:
        need(full24[c]["n"] == 28, f"full valid n {sev} {c} = {full24[c]['n']}")
        pmed = float(panel[(panel["year"] == 2024) & (panel["valid_" + tag] == 1)]["src_%s_%s" % (pct_col(c), tag)].median())
        need(abs(pmed - full24[c]["median"]) < 1e-6,
             f"panel full median cross-check {sev} {c}: {pmed} vs {full24[c]['median']}")
    comp_full = compare_rows(full24, eu24)

    # count-weighted aggregate over the restricted main-sample countries (same country set as the median)
    agg_r = panel_aggregate(rset, 2024, sev)
    # count-weighted aggregate over the EU27 members inside the restricted set (drops non-EU countries)
    rset_eu = [g for g in rset if g in EU27]
    agg_r_eu = panel_aggregate(rset_eu, 2024, sev)
    # country set boundaries
    non_eu = sorted(g for g in rset if g not in EU27)
    eu_excluded = sorted(g for g in EU27 if g not in rset)
    need(len(rset) == (25 if sev == "D_GE4" else 17), f"restricted set size {sev} {len(rset)}")
    need(len(rset_eu) + len(non_eu) == len(rset), f"restricted subset partition {sev}")

    # ranking agreement between 2024 country medians and the 2024 EU27 SUM13 aggregate
    rho_main = stats.spearmanr([main24[c]["median"] for c in CATS], [eu24["share_sum13"][c] for c in CATS]).statistic
    rho_full = stats.spearmanr([full24[c]["median"] for c in CATS], [eu24["share_sum13"][c] for c in CATS]).statistic
    rho_eu_year = stats.spearmanr([eu23["share_sum13"][c] for c in CATS], [eu24["share_sum13"][c] for c in CATS]).statistic
    top_main = sorted(CATS, key=lambda c: -main24[c]["median"])[:5]
    top_full = sorted(CATS, key=lambda c: -full24[c]["median"])[:5]
    top_eu = sorted(CATS, key=lambda c: -eu24["share_sum13"][c])[:5]
    need(rho_eu_year > 0.95, f"EU27 2023 vs 2024 rank correlation {rho_eu_year}")
    need(len(set(top_eu)) == 5, f"top5 eu {sev}")

    # how the benchmark comparison changes when using the 2023 reference instead of 2024 (direction stability)
    sig24 = {r["cat"] for r in comp_main["rows"] if not r["includes_zero"]}
    comp_main_2023 = compare_rows(main24, eu23)
    sig23 = {r["cat"] for r in comp_main_2023["rows"] if not r["includes_zero"]}
    need(sig24 == sig23, f"including-zero category set differs between 2023 and 2024 reference {sev}: {sorted(sig24)} vs {sorted(sig23)}")
    out["comparisons"]["main_vs_eu27|" + sev] = {
        "sample": "restricted main sample country medians (stage 2 results_main_restricted_v09.json)",
        "n": len(rset),
        "n_eu27_members": len(rset_eu),
        "non_eu_countries": non_eu,
        "eu27_members_excluded": eu_excluded,
        "vs_eu27_2024_sum13": comp_main,
        "vs_eu27_2023_sum13_audit": comp_main_2023,
        "excluding_zero_cats_2024_ref": sorted(sig24),
        "excluding_zero_cats_2023_ref": sorted(sig23),
        "spearman_vs_eu27_2024": rho_main,
        "top5_main": top_main,
        "top5_eu27_2024": top_eu,
        "top5_same_set": bool(set(top_main) == set(top_eu)),
        "restricted_country_aggregate_2024": agg_r,
        "restricted_eu_members_aggregate_2024": agg_r_eu,
        "restricted_country_aggregate_vs_eu27": {
            c: (agg_r["share_sum13"][c] - eu24["share_sum13"][c]) * 100 for c in CATS
        },
        "restricted_country_aggregate_vs_median": {
            c: (agg_r["share_sum13"][c] - main24[c]["median"]) * 100 for c in CATS
        },
    }
    out["comparisons"]["full_valid_vs_eu27|" + sev] = {
        "sample": "full valid sample country medians 2024 (results_stage2 composition_2024 SUM13)",
        "n": 28,
        "vs_eu27_2024_sum13": comp_full,
        "spearman_vs_eu27_2024": rho_full,
        "top5_full": top_full,
    }
    out["boundaries"]["|" + sev] = {
        "eu27_2024_ninfo_share": eu24["ninfo_share"],
        "eu27_2023_ninfo_share": eu23["ninfo_share"],
        "eu27_2024_coverage": eu24["coverage_sum13_over_total"],
        "restricted_country_aggregate_ninfo_share": agg_r["ninfo_share"],
        "restricted_country_aggregate_coverage": agg_r["coverage_sum13_over_total"],
        "restricted_median_ninfo_share": agg_r["ninfo_share_median"],
        "restricted_median_coverage": agg_r["coverage_median"],
        "eu27_s13_vs_total_max_abs_diff_pp": max(
            abs(eu24["share_sum13"][c] - eu24["share_total"][c]) * 100 for c in CATS),
    }

# Global boundary statements (same for both severities, stored once)
out["boundaries"]["notes"] = [
    "EU27_2020 2024 is one count-weighted aggregate from the same hsw_ph3_02 extraction on the same SUM13 denominator, with no reported sampling variance.",
    "The restricted main-sample estimate is an equal-weight country median over 25 (D_GE4) or 17 (FAT) countries that include non-EU countries (CH, IS for D_GE4; CH, NO for FAT) and exclude some EU members.",
    "The EU27 aggregate includes all 27 EU member states without the NINFO<=20% or FAT SUM13>=20 restrictions, so differences reflect weighting, country set and reporting completeness as well as composition.",
    "The contrast is descriptive only: no formal test, no p value and no equivalence statement can follow from comparing a single aggregate with a median.",
    "TOTAL-denominator EU27 shares are stored for audit and differ from the SUM13 shares by construction, so they must not be mixed into the benchmark contrast.",
]

json.dump(out, open(S2 / "results_benchmark_eu27_2024_v027.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

summary = {
    "assertions_total": chk["assertions"],
    "assertions_failed": len(chk["fails"]),
    "fails": chk["fails"][:20],
    "D_GE4_eu27_2024": {
        "total": out["eu27"]["2024|D_GE4"]["total"],
        "ninfo": out["eu27"]["2024|D_GE4"]["ninfo"],
        "sum13": out["eu27"]["2024|D_GE4"]["sum13"],
        "ninfo_share": round(out["eu27"]["2024|D_GE4"]["ninfo_share"], 4),
        "top5": out["comparisons"]["main_vs_eu27|D_GE4"]["top5_eu27_2024"],
        "spearman_main": round(out["comparisons"]["main_vs_eu27|D_GE4"]["spearman_vs_eu27_2024"], 4),
    },
    "FAT_eu27_2024": {
        "total": out["eu27"]["2024|FAT"]["total"],
        "ninfo": out["eu27"]["2024|FAT"]["ninfo"],
        "sum13": out["eu27"]["2024|FAT"]["sum13"],
        "ninfo_share": round(out["eu27"]["2024|FAT"]["ninfo_share"], 4),
        "top5": out["comparisons"]["main_vs_eu27|FAT"]["top5_eu27_2024"],
        "spearman_main": round(out["comparisons"]["main_vs_eu27|FAT"]["spearman_vs_eu27_2024"], 4),
    },
}
json.dump(summary, open(S2 / "results_benchmark_eu27_2024_v027_check.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps(summary, ensure_ascii=False, indent=1))
if chk["fails"]:
    raise SystemExit(1)

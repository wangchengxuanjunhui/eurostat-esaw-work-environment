# -*- coding: utf-8 -*-
"""round-010 候选 1（Eurostat ESAW 作业环境构成与严重度梯度 hsw_ph3_02）阶段 1 数据核查。

离线只读 `_cache/hsw_ph3_02_NR_all.json`（Eurostat API 2026-12-24 取数，unit=NR, sex=T, age=TOTAL,
nace_r2=TOTAL, severity=D_GE4 与 FAT, time 2014-2024 全量）。
输出 stage1_wrkenv_check.json，不改任何稿件、台账或锁。
"""
import json
import statistics as st
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache" / "hsw_ph3_02_NR_all.json"
OUT = HERE / "stage1_wrkenv_check.json"

WRE = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT",
       "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
GEO_OK = lambda g: len(g) == 2 and g.isalpha() and g not in ("EU", "ZK")
SEVS = ["D_GE4", "FAT"]


def unpack(d):
    ids, sizes = d["id"], d["size"]
    strides, s = {}, 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cats = d["dimension"][dim]["category"]
        idx = cats.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    recs = {}
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
        key = (rec["severity"], rec["wrkenv"], rec["geo"], rec["time"])
        recs[key] = float(v)
    status = {}
    for k, sflag in d.get("status", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
        status[(rec["severity"], rec["wrkenv"], rec["geo"], rec["time"])] = sflag
    labs = {dim: d["dimension"][dim]["category"].get("label", {}) for dim in ids}
    return recs, status, labs


def med(vals):
    return round(st.median(vals), 4) if vals else None


def q1q3(vals):
    if not vals:
        return None, None
    sv = sorted(vals)
    n = len(sv)
    return round(sv[int(0.25 * (n - 1))], 4), round(sv[int(0.75 * (n - 1))], 4)


def main():
    d = json.loads(CACHE.read_text(encoding="utf-8"))
    recs, status, labs = unpack(d)
    wre_labs = labs.get("wrkenv", {})
    geo_labs = labs.get("geo", {})
    years = sorted(labs.get("time", {}).keys())
    out = {
        "dataset": "hsw_ph3_02",
        "label": d.get("label"),
        "updated": d.get("updated"),
        "dimensions": d.get("id"),
        "years": years,
        "wrkenv_labels": {c: wre_labs.get(c, c) for c in WRE + ["TOTAL", "NINFO"]},
        "severity_codes": sorted(labs.get("severity", {}).keys()),
        "n_geos": len([g for g in geo_labs if GEO_OK(g)]),
        "geo_codes": sorted(g for g in geo_labs if GEO_OK(g)),
        "status_flag_counts": dict(Counter(status.values())),
    }

    idx = {}
    status_geo_year = {}
    for (sev, w, g, y), v in recs.items():
        if not GEO_OK(g):
            continue
        idx.setdefault(sev, {}).setdefault(y, {}).setdefault(g, {})[w] = v
        status_geo_year.setdefault((sev, g, y), []).append(status.get((sev, w, g, y), ""))

    def shares_for(sev, y):
        out_s, ninfo, cov, tot, nonzero = {}, {}, {}, {}, {}
        for g, dd in idx.get(sev, {}).get(y, {}).items():
            cats = {c: dd.get(c, 0.0) for c in WRE}
            ssum = sum(cats.values())
            T = dd.get("TOTAL")
            if ssum <= 0 or T is None or T <= 0:
                continue
            out_s[g] = {c: cats[c] / ssum for c in WRE}
            ninfo[g] = round(dd.get("NINFO", 0.0) / T, 4)
            cov[g] = round(ssum / T, 4)
            tot[g] = int(T)
            nonzero[g] = sum(1 for c in WRE if cats[c] > 0)
        return out_s, ninfo, cov, tot, nonzero

    out["by_year"] = {}
    for y in years:
        yrec = {}
        for sev in SEVS:
            if y not in idx.get(sev, {}):
                yrec[sev] = {"n_countries": 0}
                continue
            sh, ninfo, cov, tot, nz = shares_for(sev, y)
            rows = []
            for c in WRE:
                vals = [s[c] for s in sh.values()]
                q1_, q3_ = q1q3(vals)
                rows.append({"cat": c, "label": wre_labs.get(c, c), "median": med(vals),
                             "q1": q1_, "q3": q3_, "n": len(vals)})
            ranked = sorted(rows, key=lambda r: (r["median"] or 0), reverse=True)
            nflag_b = sum(1 for (sv, g, yy), fls in status_geo_year.items()
                          if sv == sev and yy == y and "b" in fls)
            hi_ninfo = sorted([g for g in ninfo if ninfo[g] > 0.20])
            yrec[sev] = {
                "n_countries": len(sh),
                "countries": sorted(sh),
                "top": ranked[:6],
                "all_medians": {r["cat"]: r["median"] for r in rows},
                "ninfo_share_median": med(list(ninfo.values())),
                "ninfo_share_max": max(ninfo.values()) if ninfo else None,
                "ninfo_gt20_countries": hi_ninfo,
                "ninfo_by_country": {g: ninfo[g] for g in sorted(ninfo)},
                "coverage_median": med(list(cov.values())),
                "coverage_min": min(cov.values()) if cov else None,
                "total_median": med(list(tot.values())) if tot else None,
                "total_min": min(tot.values()) if tot else None,
                "total_max": max(tot.values()) if tot else None,
                "total_lt10": sum(1 for v in tot.values() if v < 10),
                "total_lt20": sum(1 for v in tot.values() if v < 20),
                "total_lt10_countries": sorted([g for g, v in tot.items() if v < 10]),
                "total_lt20_countries": sorted([g for g, v in tot.items() if v < 20]),
                "nonzero_cats_median": med([float(x) for x in nz.values()]) if nz else None,
                "flag_b_country_years": nflag_b,
            }
        out["by_year"][y] = yrec

    # 2014 & 2024 paired FAT - D_GE4（13 类合计分母为主口径）
    out["paired"] = {}
    for y in ["2014", "2024"]:
        shD, _, _, _, _ = shares_for("D_GE4", y)
        shF, _, _, _, _ = shares_for("FAT", y)
        common = sorted(set(shD) & set(shF))
        by_c = {}
        for c in WRE:
            diffs = [shF[g][c] - shD[g][c] for g in common]
            q1_, q3_ = q1q3(diffs)
            by_c[c] = {"median_diff": med(diffs), "q1": q1_, "q3": q3_,
                       "n_pos": sum(1 for x in diffs if x > 0),
                       "n_neg": sum(1 for x in diffs if x < 0), "n": len(diffs)}
        ranked_pos = sorted(WRE, key=lambda c: by_c[c]["median_diff"] or 0, reverse=True)
        out["paired"][y] = {"n_pairs": len(common), "countries": common,
                            "by_category": by_c,
                            "top_positive": ranked_pos[:5],
                            "top_negative": ranked_pos[-5:]}

    # 2014 -> 2024 paired change
    out["change_2014_2024"] = {}
    for sev in SEVS:
        sh14, _, _, _, _ = shares_for(sev, "2014")
        sh24, _, _, _, _ = shares_for(sev, "2024")
        common = sorted(set(sh14) & set(sh24))
        ch = {}
        for c in WRE:
            diffs = [sh24[g][c] - sh14[g][c] for g in common]
            ch[c] = {"median_change": med(diffs), "n": len(diffs),
                     "n_up": sum(1 for x in diffs if x > 0),
                     "n_down": sum(1 for x in diffs if x < 0)}
        out["change_2014_2024"][sev] = {"n_countries": len(common),
                                        "countries": common, "by_category": ch}

    # 旗标 b 按年（两严重度）
    out["flag_b_by_year"] = {}
    for y in years:
        n = sum(1 for (sv, g, yy), fls in status_geo_year.items()
                if sv == "D_GE4" and yy == y and "b" in fls)
        n2 = sum(1 for (sv, g, yy), fls in status_geo_year.items()
                 if sv == "FAT" and yy == y and "b" in fls)
        out["flag_b_by_year"][y] = {"D_GE4": n, "FAT": n2}

    # 2024 年 FAT TOTAL 国家计数明细
    fat24 = {}
    for g, dd in idx.get("FAT", {}).get("2024", {}).items():
        if dd.get("TOTAL"):
            fat24[g] = int(dd["TOTAL"])
    out["fat_total_2024"] = dict(sorted(fat24.items()))

    # 全部年份国家覆盖（每年 D_GE4 与 FAT 有份额国家数）
    out["coverage_by_year"] = {
        y: {sev: out["by_year"][y][sev].get("n_countries", 0) for sev in SEVS}
        for y in years
    }

    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("written", OUT.name, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()

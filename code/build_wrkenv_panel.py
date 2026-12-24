# -*- coding: utf-8 -*-
"""round-010 候选 1（Eurostat ESAW 作业环境构成与严重度梯度 hsw_ph3_02）阶段 2 面板构建。

离线只读 `../阶段1-Eurostat作业环境/_cache/hsw_ph3_02_NR_all.json`（Eurostat API 2026-12-24 取数，
unit=NR, sex=T, age=TOTAL, nace_r2=TOTAL, severity=D_GE4 与 FAT, time 2014-2024）。输出：
  wrkenv_panel.csv          31 国 × 2014–2024 国年面板（341 行）
  dict_meta.json            维度、编码、旗标与样本计数元数据（供数据字典引用）
  results_stage2_build.json 与阶段 1 对账的断言与样本计数
主分母为作业环境 13 类合计（字段 `src_*`），官方上报 TOTAL 为敏感性分母（字段 `share_*`）。
不改任何稿件、台账或锁。
"""
import csv
import json
import statistics as st
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
S1 = HERE.parent / "阶段1-Eurostat作业环境"
CACHE = S1 / "_cache" / "hsw_ph3_02_NR_all.json"
STAGE1_JSON = S1 / "stage1_wrkenv_check.json"
PANEL = HERE / "wrkenv_panel.csv"
META = HERE / "dict_meta.json"
OUT = HERE / "results_stage2_build.json"

WRE = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT",
       "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
SHORT = {"IND": "ind", "CON": "con", "AGR": "agr", "SERV": "serv", "HLTH": "hlth",
         "PUB": "pub", "HOM_IN": "homin", "SPRT": "sprt", "AIR": "air",
         "UNDGRD": "undgrd", "WTR": "wtr", "HPR": "hpr", "OTH": "oth"}
SEVS = ["D_GE4", "FAT"]
SEV_TAG = {"D_GE4": "ge4", "FAT": "fat"}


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
    recs, status = {}, {}
    for src, dst in ((d.get("value", {}), recs), (d.get("status", {}), status)):
        for k, v in src.items():
            pos = int(k)
            rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
            dst[(rec["severity"], rec["wrkenv"], rec["geo"], rec["time"])] = v
    labs = {dim: d["dimension"][dim]["category"].get("label", {}) for dim in ids}
    return recs, status, labs


def median(vals):
    return round(st.median(vals), 4) if vals else None


def main():
    d = json.loads(CACHE.read_text(encoding="utf-8"))
    recs, status, labs = unpack(d)
    geo_labs = labs["geo"]
    countries = sorted(g for g in geo_labs if len(g) == 2 and g.isalpha() and g not in ("EU", "ZK"))
    years = sorted(y for y in labs["time"] if y.isdigit())
    assert len(countries) == 31, len(countries)
    assert len(years) == 11 and years[0] == "2014" and years[-1] == "2024", years

    # 索引：sev -> year -> geo -> {wrkenv: value}
    idx = {}
    flag_by = {}
    for (sev, w, g, y) in recs:
        if g not in countries:
            continue
        idx.setdefault(sev, {}).setdefault(y, {}).setdefault(g, {})[w] = float(recs[(sev, w, g, y)])
        fl = status.get((sev, w, g, y), "")
        if fl:
            flag_by.setdefault((sev, g, y), set()).update(fl.split())

    rows = {}
    for y in years:
        for g in countries:
            rows[(g, y)] = {"geo": g, "year": int(y)}

    for sev in SEVS:
        tag = SEV_TAG[sev]
        for y in years:
            for g in countries:
                dd = idx.get(sev, {}).get(y, {}).get(g, {})
                T = dd.get("TOTAL")
                vals = {c: dd.get(c, 0.0) for c in WRE}
                s13 = sum(vals.values())
                ninfo = dd.get("NINFO", 0.0)
                row = rows[(g, y)]
                row[f"total_{tag}"] = int(T) if T is not None else None
                row[f"sum13_{tag}"] = int(round(s13)) if s13 > 0 else None
                row[f"ninfo_{tag}"] = int(round(ninfo)) if ninfo > 0 else 0
                valid = (T is not None and T > 0 and s13 > 0)
                row[f"valid_{tag}"] = int(valid)
                if valid:
                    row[f"cov_{tag}"] = round(s13 / T, 6)
                    row[f"ninfo_share_{tag}"] = round(ninfo / T, 6)
                    row[f"resid_{tag}"] = int(round(T - s13 - ninfo))
                    row[f"resid_share_{tag}"] = round((T - s13 - ninfo) / T, 6)
                else:
                    for k in ("cov", "ninfo_share", "resid", "resid_share"):
                        row[f"{k}_{tag}"] = None
                for c in WRE:
                    sc = SHORT[c]
                    row[f"n_{sc}_{tag}"] = int(round(vals[c])) if dd else None
                    if valid:
                        row[f"share_{sc}_{tag}"] = round(vals[c] / T, 6)
                        row[f"src_{sc}_{tag}"] = round(vals[c] / s13, 6)
                    else:
                        row[f"share_{sc}_{tag}"] = None
                        row[f"src_{sc}_{tag}"] = None
                fl = flag_by.get((sev, g, y), set())
                row[f"flag_b_{tag}"] = int("b" in fl)
                row[f"flag_u_{tag}"] = int("u" in fl)
                row[f"flag_e_{tag}"] = int("e" in fl)

    for (g, y), row in rows.items():
        row["flag_b_pair"] = int(row["flag_b_ge4"] or row["flag_b_fat"])
        vg, vf = row["valid_ge4"], row["valid_fat"]
        nsg, nsf, tf = row["ninfo_share_ge4"], row["ninfo_share_fat"], row["total_fat"]
        row["main_ge4"] = vg
        row["main_fat"] = vf
        row["clean_ge4"] = int(bool(vg) and nsg is not None and nsg <= 0.20)
        row["clean_fat"] = int(bool(vf) and nsf is not None and nsf <= 0.20 and (tf or 0) >= 20)
        row["complete_pair"] = int(row["clean_ge4"] and row["clean_fat"])
        row["fat_ge20"] = int(bool(vf) and (tf or 0) >= 20)
        row["fat_ge10"] = int(bool(vf) and (tf or 0) >= 10)

    base = ["geo", "year", "flag_b_pair", "main_ge4", "main_fat", "clean_ge4", "clean_fat",
            "complete_pair", "fat_ge20", "fat_ge10"]
    per = ["total", "sum13", "ninfo", "valid", "cov", "ninfo_share", "resid", "resid_share",
           "flag_b", "flag_u", "flag_e"]
    cols = base[:]
    for tag in ("ge4", "fat"):
        cols += [f"{k}_{tag}" for k in per]
        cols += [f"n_{SHORT[c]}_{tag}" for c in WRE]
        cols += [f"share_{SHORT[c]}_{tag}" for c in WRE]
        cols += [f"src_{SHORT[c]}_{tag}" for c in WRE]
    seen, ordered = set(), []
    for c in cols:
        if c not in seen:
            seen.add(c)
            ordered.append(c)
    ordered = [c for c in ordered if c in rows[(countries[0], years[0])]]

    with PANEL.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=ordered)
        w.writeheader()
        for y in years:
            for g in countries:
                w.writerow(rows[(g, y)])

    def med_src(y, sev, c):
        tag = SEV_TAG[sev]
        vals = [rows[(g, y)][f"src_{SHORT[c]}_{tag}"] for g in countries
                if rows[(g, y)][f"valid_{tag}"]]
        return median(vals)

    assertions = []
    def chk(name, got, want):
        ok = (got == want)
        assertions.append({"check": name, "got": got, "want": want, "ok": ok})
        assert ok, (name, got, want)

    def valid_list(y, sev):
        tag = SEV_TAG[sev]
        return sorted(g for g in countries if rows[(g, y)][f"valid_{tag}"])

    s1 = json.loads(STAGE1_JSON.read_text(encoding="utf-8"))

    # 网格与样本流
    chk("grid rows", len(rows), 341)
    chk("n countries", len(countries), 31)
    chk("years span", (years[0], years[-1], len(years)), ("2014", "2024", 11))
    for y in years:
        for sev in SEVS:
            chk(f"valid {y} {sev} vs stage1", len(valid_list(y, sev)),
                s1["coverage_by_year"][y][sev])
    chk("2014 valid D_GE4", len(valid_list("2014", "D_GE4")), 26)
    chk("2014 valid FAT", len(valid_list("2014", "FAT")), 26)
    chk("2024 valid D_GE4", len(valid_list("2024", "D_GE4")), 28)
    chk("2024 valid FAT", len(valid_list("2024", "FAT")), 28)
    chk("2014 missing", sorted(set(countries) - set(valid_list("2014", "D_GE4"))),
        ["BE", "EL", "FI", "IS", "SE"])
    chk("2024 missing", sorted(set(countries) - set(valid_list("2024", "D_GE4"))),
        ["BE", "SE", "UK"])
    chk("common 2014 & 2024 D_GE4",
        len(set(valid_list("2014", "D_GE4")) & set(valid_list("2024", "D_GE4"))), 25)
    chk("2024 D & FAT valid same", valid_list("2024", "D_GE4") == valid_list("2024", "FAT"), True)
    chk("2014 D & FAT valid same", valid_list("2014", "D_GE4") == valid_list("2014", "FAT"), True)

    # 旗标
    for y in years:
        for sev in SEVS:
            tag = SEV_TAG[sev]
            got = sum(rows[(g, y)][f"flag_b_{tag}"] for g in countries)
            chk(f"flag_b {y} {sev} vs stage1", got, s1["flag_b_by_year"][y][sev])
    chk("2020 flag_b_pair", sum(rows[(g, "2020")]["flag_b_pair"] for g in countries), 29)
    chk("2014 flag_b_pair", sum(rows[(g, "2014")]["flag_b_pair"] for g in countries), 0)
    chk("2024 flag_b_pair", sum(rows[(g, "2024")]["flag_b_pair"] for g in countries), 0)

    # 2024 完整度与计数
    chk("2024 D_GE4 NINFO>20",
        sorted(g for g in countries if rows[(g, "2024")]["valid_ge4"]
               and rows[(g, "2024")]["ninfo_share_ge4"] > 0.20), ["DK", "FR", "NO"])
    chk("2024 FAT NINFO>20",
        sorted(g for g in countries if rows[(g, "2024")]["valid_fat"]
               and rows[(g, "2024")]["ninfo_share_fat"] > 0.20), ["DK", "FI", "HR", "IE", "IT"])
    chk("2024 FAT total<20",
        sum(1 for g in countries if rows[(g, "2024")]["valid_fat"]
            and rows[(g, "2024")]["total_fat"] < 20), 6)
    chk("2024 FAT total<10",
        sum(1 for g in countries if rows[(g, "2024")]["valid_fat"]
            and rows[(g, "2024")]["total_fat"] < 10), 4)
    fat24 = [rows[(g, "2024")]["total_fat"] for g in countries if rows[(g, "2024")]["valid_fat"]]
    chk("2024 FAT total median", int(st.median(fat24)), 42)
    chk("2024 FAT total min", min(fat24), 4)
    chk("2024 FAT total max", max(fat24), 830)
    for g, v in s1["fat_total_2024"].items():
        chk(f"fat total 2024 {g} vs stage1", rows[(g, "2024")]["total_fat"], v)

    # 与阶段 1 JSON 的中位份额对账（阶段 1 的 by_year 用 13 类合计分母，即 src_*）
    for y in ("2014", "2024"):
        for sev in SEVS:
            for c, m in s1["by_year"][y][sev]["all_medians"].items():
                chk(f"s1 {y} {sev} {c} median(src)", med_src(y, sev, c), m)

    # 与阶段 1 paired 中位配对差对账（src 口径）
    def paired_diffs(y):
        vD = set(valid_list(y, "D_GE4"))
        vF = set(valid_list(y, "FAT"))
        common = sorted(vD & vF)
        out = {}
        for c in WRE:
            sc = SHORT[c]
            out[c] = [rows[(g, y)][f"src_{sc}_fat"] - rows[(g, y)][f"src_{sc}_ge4"]
                      for g in common]
        return common, out

    for y in ("2014", "2024"):
        common, diffs = paired_diffs(y)
        chk(f"paired {y} n vs stage1", len(common), s1["paired"][y]["n_pairs"])
        for c in WRE:
            chk(f"paired {y} {c} median vs stage1", median(diffs[c]),
                s1["paired"][y]["by_category"][c]["median_diff"])
            chk(f"paired {y} {c} n_pos vs stage1",
                sum(1 for x in diffs[c] if x > 0), s1["paired"][y]["by_category"][c]["n_pos"])

    # 与阶段 1 change_2014_2024 对账
    for sev in SEVS:
        tag = SEV_TAG[sev]
        common = sorted(set(valid_list("2014", sev)) & set(valid_list("2024", sev)))
        chk(f"change {sev} n vs stage1", len(common), s1["change_2014_2024"][sev]["n_countries"])
        for c in WRE:
            sc = SHORT[c]
            vals = [rows[(g, "2024")][f"src_{sc}_{tag}"] - rows[(g, "2014")][f"src_{sc}_{tag}"]
                    for g in common]
            chk(f"change {sev} {c} median vs stage1", median(vals),
                s1["change_2014_2024"][sev]["by_category"][c]["median_change"])

    # 样本计数汇总
    def cnt(y, key):
        return sum(rows[(g, y)][key] for g in countries)

    summary = {}
    for y in years:
        summary[y] = {k: cnt(y, k) for k in
                      ("main_ge4", "main_fat", "clean_ge4", "clean_fat", "complete_pair",
                       "flag_b_pair", "fat_ge20", "fat_ge10")}

    meta = {
        "dataset": "hsw_ph3_02",
        "label": d.get("label"),
        "updated": d.get("updated"),
        "dimensions": d.get("id"),
        "sizes": d.get("size"),
        "years": years,
        "countries": countries,
        "country_labels": {g: geo_labs.get(g, g) for g in countries},
        "wrkenv_codes": WRE + ["TOTAL", "NINFO"],
        "wrkenv_labels": {c: labs["wrkenv"].get(c, c) for c in WRE + ["TOTAL", "NINFO"]},
        "short_codes": SHORT,
        "severity_codes": sorted(labs["severity"].keys()),
        "severity_labels": {c: labs["severity"].get(c, c) for c in sorted(labs["severity"].keys())},
        "nace_r2": {k: labs["nace_r2"].get(k, k) for k in labs["nace_r2"]},
        "sex": {k: labs["sex"].get(k, k) for k in labs["sex"]},
        "age": {k: labs["age"].get(k, k) for k in labs["age"]},
        "unit": {k: labs["unit"].get(k, k) for k in labs["unit"]},
        "status_flags": dict(Counter(d.get("status", {}).values())),
        "panel_rows": len(rows),
        "panel_cols": len(ordered),
        "columns": ordered,
    }
    META.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")

    flag_year = {y: {"D_GE4": sum(rows[(g, y)]["flag_b_ge4"] for g in countries),
                     "FAT": sum(rows[(g, y)]["flag_b_fat"] for g in countries)} for y in years}
    out = {"assertions": assertions, "n_assertions": len(assertions),
           "n_failed": sum(1 for a in assertions if not a["ok"]),
           "summary_by_year": summary, "flag_b_by_year": flag_year,
           "panel_rows": len(rows), "panel_cols": len(ordered)}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("panel", len(rows), "x", len(ordered), "| assertions", len(assertions),
          "failed", out["n_failed"])
    for y in ("2014", "2024"):
        print(y, summary[y])


if __name__ == "__main__":
    main()

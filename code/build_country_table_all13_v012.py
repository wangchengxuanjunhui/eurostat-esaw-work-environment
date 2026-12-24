# -*- coding: utf-8 -*-
"""round-010 候选 1（Eurostat ESAW 作业环境 hsw_ph3_02）Manuscript v0.12 前置：
2024 年国家层面全 13 类作业环境构成表（回应 对抗自审_v010.md P1-1：Table 6 只列
PUB/CON/IND 三类不足以为正文提供完整国家基准）。

离线只读 阶段2-Eurostat作业环境/wrkenv_panel.csv、results_stage2.json 与
阶段3-Eurostat作业环境/table10_data.json，不联网。

输出（阶段3-Eurostat作业环境/）：
- Table_S10_country_level_all13_2024.md   全 13 类紧凑国别表 + 长表 Wilson 区间
- Table_S10_country_level_all13_2024.csv  长表 CSV（severity, geo, cat, x, n, share, lo, hi）
- table_s10_all13_data.json               结构化数据
- table_s10_build_check.json              断言结果
不改稿件正文、表 1 至 6、图件、阶段 2 原数据与结果、文献、公开仓库、台账与投稿锁。
"""
import csv
import json
import math
from pathlib import Path

import pandas as pd

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D2 = ROOT / "阶段2-Eurostat作业环境"
D3 = ROOT / "阶段3-Eurostat作业环境"
PANEL = D2 / "wrkenv_panel.csv"
RES = D2 / "results_stage2.json"
T10 = D3 / "table10_data.json"

Z = 1.959963984540054
YEAR = 2024

# 顺序与 Manuscript Table 2 一致（按 2024 国家中位份额降序的 13 类）
CATS = [
    ("IND", "ind", "Industrial premises"),
    ("SERV", "serv", "Commercial services and office areas"),
    ("PUB", "pub", "Public areas"),
    ("CON", "con", "Construction sites"),
    ("HLTH", "hlth", "Health and medical facilities"),
    ("AGR", "agr", "Agricultural, forestry and fishery areas"),
    ("HOM_IN", "homin", "Residential areas"),
    ("SPRT", "sprt", "Sports facilities"),
    ("WTR", "wtr", "Water or water-related locations"),
    ("OTH", "oth", "Other locations not elsewhere classified"),
    ("AIR", "air", "Air or high altitude"),
    ("UNDGRD", "undgrd", "Underground locations"),
    ("HPR", "hpr", "High-pressure environments"),
]
FOCUS = {"PUB", "CON", "IND"}

checks = []


def chk(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)})


def wilson(x, n, z=Z):
    if n <= 0:
        return None
    p = x / n
    den = 1.0 + z * z / n
    centre = (p + z * z / (2.0 * n)) / den
    half = z * math.sqrt(p * (1.0 - p) / n + z * z / (4.0 * n * n)) / den
    lo = 0.0 if x == 0 else max(0.0, centre - half)
    hi = 1.0 if x == n else min(1.0, centre + half)
    return [lo, hi]


panel = pd.read_csv(PANEL)
ref = json.load(open(RES, encoding="utf-8"))
t10 = json.load(open(T10, encoding="utf-8"))

sevs = [("FAT", "fat", "main_fat"), ("D_GE4", "ge4", "main_ge4")]
data = {"source": "wrkenv_panel.csv", "year": YEAR, "denominator": "13-category sum",
        "interval": "Wilson 95%", "categories": [c[0] for c in CATS], "rows": {}}

for sev, suffix, flag in sevs:
    df = panel[(panel["year"] == YEAR) & (panel[flag] == 1)].copy()
    chk("main_%s_2024_n28" % sev, len(df) == 28, len(df))
    chk("main_%s_geos_unique" % sev, df["geo"].is_unique, df["geo"].nunique())
    data["rows"][sev] = {}
    for _, r in df.sort_values("geo").iterrows():
        geo = str(r["geo"])
        total = int(r["total_" + suffix])
        sum13 = int(r["sum13_" + suffix])
        ninfo = int(r["ninfo_" + suffix])
        chk("total_ge_sum13_%s_%s" % (sev, geo), total >= sum13 >= 0, (total, sum13))
        chk("valid_flag_%s_%s" % (sev, geo), int(r["valid_" + suffix]) == 1, r["valid_" + suffix])
        cat_rows = {}
        sum_share = 0.0
        sum_x = 0
        for code, col, label in CATS:
            x = int(r["n_%s_%s" % (col, suffix)])
            src = float(r["src_%s_%s" % (col, suffix)])
            sh = x / sum13 if sum13 > 0 else float("nan")
            lo, hi = wilson(x, sum13)
            chk("share_src_%s_%s_%s" % (sev, geo, code), abs(sh - src) <= 1e-6 + 1e-12,
                "%r vs %r" % (sh, src))
            chk("wilson_order_%s_%s_%s" % (sev, geo, code),
                0.0 <= lo <= sh <= hi <= 1.0 + 1e-12, (lo, sh, hi))
            cat_rows[code] = {"x": x, "n": sum13, "share": sh, "lo": lo, "hi": hi}
            sum_share += src
            sum_x += x
        chk("shares_sum_one_%s_%s" % (sev, geo), abs(sum_share - 1.0) < 5e-6, sum_share)
        chk("counts_sum_sum13_%s_%s" % (sev, geo), sum_x == sum13, (sum_x, sum13))
        data["rows"][sev][geo] = {
            "geo": geo, "total": total, "sum13": sum13, "ninfo": ninfo,
            "ninfo_share": ninfo / total if total > 0 else float("nan"),
            "categories": cat_rows,
        }

# ---- cross-check against Table 10 (3 focus categories, v0.9) ----
t10_rows = t10.get("rows", {})
for sev in ("FAT", "D_GE4"):
    block = t10_rows.get(sev, {})
    if isinstance(block, list):
        block = {d["geo"]: d for d in block}
    chk("t10_has_%s" % sev, bool(block), list(t10_rows.keys()))
    geos = sorted(data["rows"][sev].keys())
    chk("t10_geo_n_%s" % sev, len(block) == 28, len(block))
    for geo in geos:
        rec = block.get(geo, {})
        cats = rec.get("categories", {})
        for code in ("PUB", "CON", "IND"):
            ours = data["rows"][sev][geo]["categories"][code]
            if code in cats:
                c = cats[code]
                chk("t10_share_%s_%s_%s" % (sev, geo, code),
                    abs(float(c["share"]) - ours["share"]) <= 1e-9,
                    (c.get("share"), ours["share"]))
                chk("t10_lo_%s_%s_%s" % (sev, geo, code),
                    abs(float(c["lo"]) - ours["lo"]) <= 1e-9, (c.get("lo"), ours["lo"]))
                chk("t10_hi_%s_%s_%s" % (sev, geo, code),
                    abs(float(c["hi"]) - ours["hi"]) <= 1e-9, (c.get("hi"), ours["hi"]))
            else:
                chk("t10_missing_cat_%s_%s_%s" % (sev, geo, code), False, "missing in table10_data")

# ---- stage-2 wilson JSON for FAT 3 focus categories ----
wj = ref["sensitivity"]["wilson_2024"]
for code in ("PUB", "CON", "IND"):
    wmap = {d["geo"]: d for d in wj[code]["countries"]}
    for geo in sorted(data["rows"]["FAT"].keys()):
        ours = data["rows"]["FAT"][geo]["categories"][code]
        d = wmap[geo]
        chk("wjson_x_%s_%s" % (code, geo), int(d["x"]) == ours["x"], (d["x"], ours["x"]))
        chk("wjson_n_%s_%s" % (code, geo), int(d["n"]) == ours["n"], (d["n"], ours["n"]))
        chk("wjson_share_%s_%s" % (code, geo),
            abs(float(d["share"]) - round(ours["share"], 6)) < 1e-9, d["share"])

# ---- markdown output -------------------------------------------------------
def fmt_pct(v):
    return "%.1f" % (100.0 * v)


def fmt_ci(c):
    return "%.1f (%.1f-%.1f)" % (100.0 * c["share"], 100.0 * c["lo"], 100.0 * c["hi"])


md = []
md.append("# Table S10. Country-level 2024 shares of all 13 working-environment categories with Wilson 95% intervals (main sample, 28 countries, 13-category sum denominator)")
md.append("")
md.append("Companion to Table 6. Table 6 in the main text lists the three focus categories (PUB, CON, IND); this supplementary table gives the full 13-category country-level benchmark for 2024. Source: Eurostat ESAW hsw_ph3_02, extraction date 2026-12-24. Values are percentages of the 13-category sum within country-year; Wilson 95% intervals use the country-year 13-category sum as denominator. Countries are ordered alphabetically; category order follows Table 2.")
md.append("")
for sev, title in (("FAT", "Panel A. Fatal accidents (FAT)"), ("D_GE4", "Panel B. Non-fatal accidents with 4 or more days of absence (D_GE4)")):
    md.append("**%s: country-level shares (%%) — all 13 categories**" % title)
    md.append("")
    hdr = ["Country", "Reported total", "13-cat sum", "No-info share (%)"] + [c[0] for c in CATS]
    md.append("| " + " | ".join(hdr) + " |")
    md.append("|" + "---|" * len(hdr))
    for geo in sorted(data["rows"][sev].keys()):
        rec = data["rows"][sev][geo]
        vals = [geo, str(rec["total"]), str(rec["sum13"]),
                "%.1f" % (100.0 * rec["ninfo_share"])]
        vals += [fmt_pct(rec["categories"][c[0]]["share"]) for c in CATS]
        md.append("| " + " | ".join(vals) + " |")
    md.append("")
md.append("Category codes: " + "; ".join("%s = %s" % (c[0], c[2]) for c in CATS) + ".")
md.append("")
md.append("**Panel C. Long format with Wilson 95% intervals (all countries, all categories, both severities)**")
md.append("")
md.append("| Severity | Country | Category | Count (x) | Denominator (n) | Share % (95% CI) |")
md.append("|---|---|---|---|---|---|")
for sev in ("FAT", "D_GE4"):
    for geo in sorted(data["rows"][sev].keys()):
        rec = data["rows"][sev][geo]
        for code, _col, _label in CATS:
            c = rec["categories"][code]
            md.append("| %s | %s | %s | %d | %d | %s |" % (
                sev, geo, code, c["x"], c["n"], fmt_ci(c)))
md.append("")
md.append("CSV version with full-precision shares and interval bounds: `Table_S10_country_level_all13_2024.csv`. Machine-readable JSON: `table_s10_all13_data.json`. All cells are recomputed from `wrkenv_panel.csv`; assertions are recorded in `table_s10_build_check.json`.")

md_path = D3 / "Table_S10_country_level_all13_2024.md"
md_path.write_text("\n".join(md) + "\n", encoding="utf-8")

csv_path = D3 / "Table_S10_country_level_all13_2024.csv"
with open(csv_path, "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["severity", "geo", "category", "x", "n", "share", "wilson_lo", "wilson_hi"])
    for sev in ("FAT", "D_GE4"):
        for geo in sorted(data["rows"][sev].keys()):
            for code, _col, _label in CATS:
                c = data["rows"][sev][geo]["categories"][code]
                w.writerow([sev, geo, code, c["x"], c["n"], "%.10f" % c["share"],
                            "%.10f" % c["lo"], "%.10f" % c["hi"]])

json_path = D3 / "table_s10_all13_data.json"
with open(json_path, "w", encoding="utf-8") as fh:
    json.dump(data, fh, ensure_ascii=False, indent=1)

failed = [c for c in checks if not c["ok"]]
chk_path = D3 / "table_s10_build_check.json"
with open(chk_path, "w", encoding="utf-8") as fh:
    json.dump({"checks_total": len(checks), "checks_failed": len(failed),
               "failed": failed[:50], "outputs": [md_path.name, csv_path.name,
                                                   json_path.name]}, fh,
              ensure_ascii=False, indent=1)

print("checks_total", len(checks), "failed", len(failed))
if failed:
    for f in failed[:20]:
        print("FAIL", f)
print("rows FAT", len(data["rows"]["FAT"]), "D_GE4", len(data["rows"]["D_GE4"]))
print("md lines", len(md), "csv rows", 2 * 28 * 13)

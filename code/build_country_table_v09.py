# -*- coding: utf-8 -*-
"""round-010 候选 1（Eurostat ESAW 作业环境 hsw_ph3_02）Manuscript v0.9 前置：
2024 年国家层面紧凑表 Table 10（回应 对抗自审_v08.md P0-3）。

离线只读 阶段2-Eurostat作业环境/wrkenv_panel.csv 与 results_stage2.json，不联网。
输出 阶段3-Eurostat作业环境/Table_10_country_level_2024.md、table10_data.json、
table10_build_check.json。不改稿件正文、表 1 至 9、图件、阶段 2 原数据与结果、
文献、公开仓库、台账与投稿锁。
"""
import json
import math
from pathlib import Path

import pandas as pd

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D2 = ROOT / "阶段2-Eurostat作业环境"
D3 = ROOT / "阶段3-Eurostat作业环境"
PANEL = D2 / "wrkenv_panel.csv"
RES = D2 / "results_stage2.json"

Z = 1.959963984540054
FOCUS = ["PUB", "CON", "IND"]
COL = {"PUB": "pub", "CON": "con", "IND": "ind"}


def wilson(x, n, z=Z):
    if n <= 0:
        return None
    p = x / n
    den = 1.0 + z * z / n
    centre = (p + z * z / (2.0 * n)) / den
    half = z * math.sqrt(p * (1.0 - p) / n + z * z / (4.0 * n * n)) / den
    return [max(0.0, centre - half), min(1.0, centre + half)]


checks = []


def chk(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)})


panel = pd.read_csv(PANEL)
ref = json.load(open(RES, encoding="utf-8"))

y = 2024
m_fat = panel[(panel["year"] == y) & (panel["main_fat"] == 1)].copy()
m_ge4 = panel[(panel["year"] == y) & (panel["main_ge4"] == 1)].copy()
chk("main_fat_2024_n", len(m_fat) == 28, len(m_fat))
chk("main_ge4_2024_n", len(m_ge4) == 28, len(m_ge4))
chk("same_geo_set", sorted(m_fat["geo"]) == sorted(m_ge4["geo"]),
    set(m_fat["geo"]) ^ set(m_ge4["geo"]))

rows = {}
for sev, df, suffix in (("FAT", m_fat, "fat"), ("D_GE4", m_ge4, "ge4")):
    out = []
    for _, r in df.sort_values("geo").iterrows():
        geo = str(r["geo"])
        total = int(r["total_" + suffix])
        sum13 = int(r["sum13_" + suffix])
        ninfo = int(r["ninfo_" + suffix])
        ninfo_share = ninfo / total
        cats = {}
        shares_sum = 0.0
        for c in FOCUS:
            x = int(r["n_%s_%s" % (COL[c], suffix)])
            sh = x / sum13
            lo, hi = wilson(x, sum13)
            src = float(r["src_%s_%s" % (COL[c], suffix)])
            chk("share_matches_src_%s_%s_%s" % (sev, geo, c), abs(sh - src) <= 1e-6 + 1e-12,
                "%s vs %s" % (sh, src))
            chk("wilson_ordered_%s_%s_%s" % (sev, geo, c), 0.0 <= lo <= sh <= hi <= 1.0 + 1e-12,
                (lo, sh, hi))
            cats[c] = {"x": x, "n": sum13, "share": sh, "lo": lo, "hi": hi}
        for c in ["ind", "con", "agr", "serv", "hlth", "pub", "homin", "sprt", "air",
                  "undgrd", "wtr", "hpr", "oth"]:
            shares_sum += float(r["src_%s_%s" % (c, suffix)])
        chk("shares_sum_one_%s_%s" % (sev, geo), abs(shares_sum - 1.0) < 5e-6, shares_sum)
        out.append({
            "geo": geo,
            "total": total,
            "sum13": sum13,
            "ninfo": ninfo,
            "ninfo_share": ninfo_share,
            "categories": cats,
        })
    rows[sev] = out

# ---- cross-checks against stage-2 results --------------------------------
for c in FOCUS:
    w = ref["sensitivity"]["wilson_2024"][c]["countries"]
    wmap = {d["geo"]: d for d in w}
    chk("wilson_json_n_%s" % c, len(wmap) == 28, len(wmap))
    for rec in rows["FAT"]:
        d = wmap[rec["geo"]]
        cc = rec["categories"][c]
        chk("wilson_json_x_%s_%s" % (c, rec["geo"]), int(d["x"]) == cc["x"], (d["x"], cc["x"]))
        chk("wilson_json_n_%s_%s" % (c, rec["geo"]), int(d["n"]) == cc["n"], (d["n"], cc["n"]))
        chk("wilson_json_share_%s_%s" % (c, rec["geo"]), abs(d["share"] - round(cc["share"], 6)) < 1e-9)
        chk("wilson_json_lo_%s_%s" % (c, rec["geo"]), abs(d["lo"] - round(cc["lo"], 6)) < 1e-9,
            (d["lo"], cc["lo"]))
        chk("wilson_json_hi_%s_%s" % (c, rec["geo"]), abs(d["hi"] - round(cc["hi"], 6)) < 1e-9,
            (d["hi"], cc["hi"]))

import statistics as st
for sev, key in (("FAT", "FAT"), ("D_GE4", "D_GE4")):
    for c in FOCUS:
        med = st.median([r["categories"][c]["share"] for r in rows[sev]])
        ref_med = ref["composition_2024"]["SUM13"][key][c]["median"]
        chk("median_matches_stage2_%s_%s" % (sev, c), abs(med - ref_med) < 1e-6, (med, ref_med))

fat_totals = [r["total"] for r in rows["FAT"]]
chk("fat_total_median_42", st.median(fat_totals) == ref["fat_2024_counts"]["median"], st.median(fat_totals))
chk("fat_total_min", min(fat_totals) == ref["fat_2024_counts"]["min"], min(fat_totals))
chk("fat_total_max", max(fat_totals) == ref["fat_2024_counts"]["max"], max(fat_totals))
lt20_total = sorted([r["geo"] for r in rows["FAT"] if r["total"] < 20])
chk("lt20_total_list", lt20_total == sorted(ref["fat_2024_counts"]["lt20_geos"]), lt20_total)
lt20_sum13 = sorted([r["geo"] for r in rows["FAT"] if r["sum13"] < 20])
chk("lt20_sum13_list", lt20_sum13 == sorted(["CY", "DK", "EE", "IE", "IS", "LU", "MT", "SI"]), lt20_sum13)
# v0.6 稿 §3.1 的 6 国名单：CY EE IS LU MT SI（报告合计）与 8 国名单（13 类合计）
chk("lt20_reported_list_v06", sorted([r["geo"] for r in rows["FAT"] if r["total"] < 20]) ==
    sorted(["CY", "EE", "IS", "LU", "MT", "SI"]), sorted([r["geo"] for r in rows["FAT"] if r["total"] < 20]))
chk("ninfo_share_vs_ref_all", all(
    abs(r["ninfo_share"] - r["ninfo"] / r["total"]) < 1e-12 for r in rows["FAT"] + rows["D_GE4"]))

fails = [c for c in checks if not c["ok"]]
print("checks:", len(checks), "fails:", len(fails))
for c in fails[:20]:
    print("FAIL", c["name"], c["detail"])


def pct(v):
    return "%.1f" % (100.0 * v)


def pct_ci(sh, lo, hi):
    return "%s (%s–%s)" % (pct(sh), pct(lo), pct(hi))


def md_table(sev, include_total):
    if sev == "FAT":
        head = "| Country | Fatal accidents, reported total | Fatal accidents, 13-category sum | Uninformative share (%) | PUB % (95% CI) | CON % (95% CI) | IND % (95% CI) |"
        sep = "|---|---|---|---|---|---|---|"
    else:
        head = "| Country | Non-fatal accidents, 13-category sum | Uninformative share (%) | PUB % (95% CI) | CON % (95% CI) | IND % (95% CI) |"
        sep = "|---|---|---|---|---|---|"
    lines = [head, sep]
    for r in rows[sev]:
        dag = "†" if (sev == "FAT" and r["sum13"] < 20) else ""
        cells = [r["geo"] + dag]
        if include_total:
            cells.append(str(r["total"]))
            cells.append(str(r["sum13"]))
        else:
            cells.append(str(r["sum13"]))
        cells.append(pct(r["ninfo_share"]))
        for c in FOCUS:
            cc = r["categories"][c]
            cells.append(pct_ci(cc["share"], cc["lo"], cc["hi"]))
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


md = (
    "### Table 10. Country-level 2024 shares of the focus working-environment categories with Wilson 95% intervals, fatal counts and uninformative share (main sample, 28 countries, 13-category sum denominator)\n\n"
    "**Panel A. Fatal accidents (FAT)**\n\n" + md_table("FAT", True) + "\n\n"
    "**Panel B. Non-fatal accidents with more than three days of absence (D_GE4)**\n\n" + md_table("D_GE4", False) + "\n\n"
    "Note. Shares are percentages of the 13-category sum of the country (classified working-environment categories, main denominator). "
    "The 95% interval is the Wilson score interval for the country share on the 13-category sum. "
    "It describes binomial count uncertainty at the given denominator and does not cover reporting coverage, classification error or the uninformative share. "
    "Uninformative share = accidents with unknown working environment (NINFO) divided by all reported accidents (TOTAL). "
    "Fatal accidents, reported total = all reported fatal accidents (TOTAL in Eurostat ESAW hsw_ph3_02). Fatal accidents, 13-category sum = fatal accidents with a classified working environment. "
    "\u2020 FAT 13-category sum below 20 accidents (8 countries: CY, DK, EE, IE, IS, LU, MT, SI). The reported fatal total is below 20 in 6 countries (CY, EE, IS, LU, MT, SI). "
    "Countries are listed alphabetically. Source: Eurostat ESAW hsw_ph3_02, unit NR, sex TOTAL, age TOTAL, NACE Rev. 2 TOTAL, extracted 2026-12-21.\n"
)

(D3 / "Table_10_country_level_2024.md").write_text(md, encoding="utf-8")

data = {
    "source": "wrkenv_panel.csv",
    "year": 2024,
    "denominator": "SUM13 (13-category sum)",
    "interval": "Wilson score interval, z=1.959963984540054",
    "rows": {sev: rows[sev] for sev in ("FAT", "D_GE4")},
    "checks_total": len(checks),
    "checks_failed": len(fails),
    "failed": fails[:30],
}
json.dump(data, open(D3 / "table10_data.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({"checks_total": len(checks), "checks_failed": len(fails),
           "failed": fails[:30],
           "rows": {"FAT": len(rows["FAT"]), "D_GE4": len(rows["D_GE4"])}},
          open(D3 / "table10_build_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", D3 / "Table_10_country_level_2024.md")


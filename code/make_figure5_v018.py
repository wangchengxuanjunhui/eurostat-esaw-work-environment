# -*- coding: utf-8 -*-
"""Figure 5 v0.18 for Eurostat ESAW hsw_ph3_02 manuscript (Gate B v0.16 P1-4):
small-multiple redesign, split by severity.  Each of the six panels shows one
severity (D_GE4 or FAT) for one focus working-environment category (PUB, CON,
IND), with country shares in 2024 (main sample, 28 countries; 13-category sum
denominator), Wilson 95% interval whiskers, and the count-weighted aggregate
marked by a dashed vertical line.  One severity per panel removes the
overlapping paired whiskers of v0.13.

Data source (offline, read-only):
  阶段2-Eurostat作业环境/wrkenv_panel.csv
  阶段2-Eurostat作业环境/results_dispersion_v03.json
  阶段2-Eurostat作业环境/results_weighted_v02.json
  阶段3-Eurostat作业环境/table_s10_all13_data.json (Wilson 95% intervals, both severities)

Outputs: 阶段3-Eurostat作业环境/figures/Figure5.{png,tif},
         Figure5_caption.md, figure5_sources.json, verify_figure5.json
Old v0.13 outputs backed up under _src/round010_wrkenv/fig5_v013_backup/.
"""
import csv
import json
from pathlib import Path

import numpy as np
from PIL import Image

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ST3 = HERE.parent.parent / "论文流水线" / "阶段3-Eurostat作业环境"
ST2 = HERE.parent.parent / "论文流水线" / "阶段2-Eurostat作业环境"
OUT = ST3 / "figures"
OUT.mkdir(parents=True, exist_ok=True)

PANEL = ST2 / "wrkenv_panel.csv"
DISP = ST2 / "results_dispersion_v03.json"
WEI = ST2 / "results_weighted_v02.json"
S10 = ST3 / "table_s10_all13_data.json"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10.0,
    "axes.labelsize": 9.0,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

BLUE = "#0072B2"
ORANGE = "#D55E00"
GREY = "#7F7F7F"

COLOR = {"D_GE4": BLUE, "FAT": ORANGE}
SEV_LABEL = {"D_GE4": "D_GE4 (non-fatal, \u22654 days)", "FAT": "FAT (fatal)"}

CHECKS = []


def chk(cond, name):
    CHECKS.append({"name": name, "ok": bool(cond)})
    assert cond, name


def close(a, b, tol=1e-6):
    return abs(a - b) <= tol


rows = list(csv.DictReader(open(PANEL, encoding="utf-8-sig")))
chk(len(rows) == 341, "panel 341 country-years")
disp = json.loads(DISP.read_text(encoding="utf-8"))
wei = json.loads(WEI.read_text(encoding="utf-8"))
s10 = json.loads(S10.read_text(encoding="utf-8"))
chk(s10.get("interval") == "Wilson 95%", "S10 interval label Wilson 95%")
chk(s10.get("year") == 2024, "S10 year 2024")

FOCUS = ["PUB", "CON", "IND"]
NICE = {
    "PUB": "Public areas (PUB)",
    "CON": "Construction sites (CON)",
    "IND": "Industrial premises (IND)",
}

main24 = [r for r in rows if r["year"] == "2024" and r["main_ge4"] == "1" and r["main_fat"] == "1"]
chk(len(main24) == 28, "2024 main sample 28 countries")
geos = sorted(r["geo"] for r in main24)
chk(len(set(geos)) == 28, "28 distinct countries")
m24_ge4 = sorted(r["geo"] for r in rows if r["year"] == "2024" and r["main_ge4"] == "1")
m24_fat = sorted(r["geo"] for r in rows if r["year"] == "2024" and r["main_fat"] == "1")
chk(m24_ge4 == m24_fat == geos, "2024 main sets identical (28)")

data = {}
for sev in ("D_GE4", "FAT"):
    for c in FOCUS:
        col = "src_%s_%s" % (c.lower(), "ge4" if sev == "D_GE4" else "fat")
        vals = {}
        for r in main24:
            v = float(r[col])
            chk(0.0 <= v <= 1.0 + 1e-9, "%s %s in [0,1]" % (col, r["geo"]))
            vals[r["geo"]] = v
        agg = disp["by_year"]["2024"][sev][c]["weighted_aggregate"]
        agg2 = wei["by_year"]["2024"][sev]["weighted_sum13_denominator"][c]
        chk(close(agg, agg2, 1e-5), "aggregate %s %s dispersion vs weighted" % (sev, c))
        n_above = sum(1 for v in vals.values() if v > agg)
        chk(n_above == disp["by_year"]["2024"][sev][c]["n_above"],
            "n_above %s %s == %d" % (sev, c, n_above))
        med = float(np.median(list(vals.values())))
        chk(close(med, disp["by_year"]["2024"][sev][c]["median_country"], 2e-6),
            "median %s %s %.6f" % (sev, c, med))
        # Wilson 95% intervals from Table S10 data; cross-check shares and order
        block = s10["rows"][sev]
        chk(len(block) == 28 and sorted(block.keys()) == geos,
            "S10 geo set %s == 2024 main 28" % sev)
        los, his = {}, {}
        for g in geos:
            cat = block[g]["categories"][c]
            chk(abs(float(cat["share"]) - vals[g]) <= 1e-6,
                "S10 share %s %s %s" % (sev, c, g))
            lo, hi = float(cat["lo"]), float(cat["hi"])
            sh = float(cat["share"])
            chk(0.0 - 1e-12 <= lo <= sh <= hi <= 1.0 + 1e-12,
                "S10 wilson order %s %s %s" % (sev, c, g))
            chk(abs(float(cat["n"]) - float(block[g]["sum13"])) <= 1e-9,
                "S10 n == sum13 %s %s" % (sev, g))
            chk(abs(float(cat["share"]) - float(cat["x"]) / float(cat["n"])) <= 1e-9,
                "S10 share == x/n %s %s %s" % (sev, c, g))
            los[g], his[g] = lo, hi
        data[(sev, c)] = {"values": vals, "lo": los, "hi": his,
                          "agg": agg, "n_above": n_above}

# 3 rows (categories) x 2 columns (severities): small multiples, one severity per panel
fig, axes = plt.subplots(3, 2, figsize=(12.6, 15.4))
LETTERS = [["A", "B"], ["C", "D"], ["E", "F"]]
SEVS = ["D_GE4", "FAT"]

for ri, c in enumerate(FOCUS):
    for ci, sev in enumerate(SEVS):
        ax = axes[ri][ci]
        d = data[(sev, c)]
        color = COLOR[sev]
        vals = d["values"]
        # order countries by the share shown in this panel (small-multiple convention)
        order = sorted(geos, key=lambda g: vals[g])
        pos = {g: i for i, g in enumerate(order)}
        for g in order:
            y = pos[g]
            x = vals[g] * 100.0
            ax.errorbar([x], [y],
                        xerr=[[x - d["lo"][g] * 100.0], [d["hi"][g] * 100.0 - x]],
                        fmt="o", ms=4.2, mfc=color, mec=color,
                        ecolor=color, elinewidth=1.0, capsize=2.0, capthick=1.0,
                        zorder=3)
        agg_pct = d["agg"] * 100.0
        ax.axvline(agg_pct, color=color, ls=(0, (4, 2)), lw=1.1, zorder=2)
        ax.set_yticks(range(len(order)))
        ax.set_yticklabels(order, fontsize=6.9)
        ax.set_ylim(-0.8, len(order) - 0.2)
        top = max(d["hi"].values()) * 100.0
        ax.set_xlim(0, min(100.0, np.ceil(top / 10.0) * 10.0 + 4.0))
        ax.set_xlabel("Share of the 13-category sum in 2024 (%)" if ri == 2 else "")
        ax.tick_params(axis="x", labelsize=8.2)
        ax.grid(axis="x", color="#E3E3E3", lw=0.6, zorder=0)
        ax.set_axisbelow(True)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.set_title(
            "%s  %s \u2014 %s\nDashed: count-weighted aggregate %.2f%%"
            % (LETTERS[ri][ci], NICE[c], SEV_LABEL[sev], agg_pct),
            loc="left", fontsize=9.4)

handles = [
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=GREY,
               markeredgecolor=GREY, markersize=5.5,
               label="Country share in 2024 (panel ordered by the share shown)"),
    plt.Line2D([0], [0], color=GREY, lw=1.2, marker="|", markersize=7,
               label="Horizontal whiskers: Wilson 95% interval"),
    plt.Line2D([0], [0], color=GREY, lw=1.1, ls=(0, (4, 2)),
               label="Dashed vertical line: count-weighted aggregate"),
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=BLUE,
               markeredgecolor=BLUE, markersize=5.5, label="D_GE4 panels (left column)"),
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=ORANGE,
               markeredgecolor=ORANGE, markersize=5.5, label="FAT panels (right column)"),
]
fig.legend(handles=handles, loc="lower center", ncol=2, fontsize=8.1,
           frameon=False, bbox_to_anchor=(0.5, 0.006))
fig.suptitle(
    "Country-level 2024 shares of the three focus working-environment categories "
    "(28 countries, 13-category sum denominator; Wilson 95% intervals)",
    fontsize=10.8, y=0.994)
fig.subplots_adjust(left=0.045, right=0.99, top=0.948, bottom=0.09,
                    hspace=0.34, wspace=0.30)

for ext in ("png", "tif"):
    fig.savefig(OUT / ("Figure5." + ext), dpi=600, bbox_inches="tight",
                facecolor="white",
                pil_kwargs={"compression": "tiff_lzw"} if ext == "tif" else None)
plt.close(fig)
im = Image.open(OUT / "Figure5.png")
if im.mode != "RGB":
    im = im.convert("RGB")
    im.save(OUT / "Figure5.png", dpi=(600, 600))
im.save(OUT / "Figure5.tif", dpi=(600, 600), compression="tiff_lzw")
im = Image.open(OUT / "Figure5.tif")
chk(im.mode == "RGB" and im.info.get("compression") == "tiff_lzw", "Figure5 tif RGB LZW")
chk(im.size[0] >= 2400 and im.size[1] >= 1500, "Figure5 size >= 2400x1500")
dp = im.info.get("dpi")
chk(dp is not None and abs(dp[0] - 600) < 1, "Figure5 dpi 600")

caption = (
    "**Figure 5.** Country-level shares of the three focus working-environment categories in 2024 "
    "(full valid sample, sensitivity; 28 countries; 13-category sum denominator), split by severity "
    "into six small-multiple panels. Left column: D_GE4 shares (blue). Right column: FAT shares "
    "(orange). Rows: A and B, public areas (PUB); C and D, construction sites (CON); E and F, "
    "industrial premises (IND). Within each panel, countries are ordered by the share shown in that "
    "panel. Filled circles show country shares and horizontal whiskers show Wilson 95% intervals. "
    "Dashed vertical lines mark the count-weighted aggregate share for that category and severity."
)
(OUT / "Figure5_caption.md").write_text(caption + "\n", encoding="utf-8")

sources = {
    "figure": "Figure5",
    "version": "v0.18",
    "generated_by": "_src/round010_wrkenv/make_figure5_v018.py",
    "manuscript_target": "pending Manuscript v0.18 caption update (Gate B v0.16 P1-4)",
    "layout": "6 small-multiple panels: 3 category rows (PUB, CON, IND) x 2 severity columns (D_GE4, FAT)",
    "data_sources": {
        "panel": "阶段2-Eurostat作业环境/wrkenv_panel.csv",
        "dispersion": "阶段2-Eurostat作业环境/results_dispersion_v03.json",
        "weighted": "阶段2-Eurostat作业环境/results_weighted_v02.json",
        "wilson_intervals": "阶段3-Eurostat作业环境/table_s10_all13_data.json",
    },
    "denominator": "sum of 13 working-environment categories (SUM13)",
    "interval": "Wilson 95% score interval on the 13-category sum",
    "sample": {"year": 2024, "n_countries": 28, "geos": geos},
    "panels": {},
    "caption": caption,
}
for c in FOCUS:
    sources["panels"][c] = {}
    for sev in SEVS:
        d = data[(sev, c)]
        sources["panels"][c][sev] = {
            "weighted_aggregate": round(d["agg"], 6),
            "n_above": d["n_above"],
            "order_ascending": sorted(geos, key=lambda g: d["values"][g]),
            "shares": {g: round(d["values"][g], 6) for g in geos},
            "wilson_lo": {g: round(d["lo"][g], 6) for g in geos},
            "wilson_hi": {g: round(d["hi"][g], 6) for g in geos},
        }
(OUT / "figure5_sources.json").write_text(
    json.dumps(sources, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

failed = [c for c in CHECKS if not c["ok"]]
verify = {
    "figure": "Figure5",
    "version": "v0.18",
    "script": "_src/round010_wrkenv/make_figure5_v018.py",
    "redesign": "small multiples split by severity (6 panels; Gate B v0.16 P1-4)",
    "data_source": "阶段2-Eurostat作业环境/wrkenv_panel.csv + results_dispersion_v03.json + "
                   "results_weighted_v02.json + 阶段3 table_s10_all13_data.json (Wilson 95% intervals)",
    "assertions_total": len(CHECKS),
    "assertions_failed": len(failed),
    "failed": failed,
    "outputs": ["figures/Figure5.png", "figures/Figure5.tif",
                "figures/Figure5_caption.md", "figures/figure5_sources.json"],
    "weighted_aggregates_2024": {
        sev: {c: round(data[(sev, c)]["agg"], 6) for c in FOCUS} for sev in SEVS
    },
    "n_above_2024": {
        sev: {c: data[(sev, c)]["n_above"] for c in FOCUS} for sev in SEVS
    },
    "wilson_2024_examples": {
        "FAT_CON_IS": {"share": round(data[("FAT", "CON")]["values"]["IS"], 6),
                       "lo": round(data[("FAT", "CON")]["lo"]["IS"], 6),
                       "hi": round(data[("FAT", "CON")]["hi"]["IS"], 6)},
        "FAT_IND_IE": {"share": round(data[("FAT", "IND")]["values"]["IE"], 6),
                       "lo": round(data[("FAT", "IND")]["lo"]["IE"], 6),
                       "hi": round(data[("FAT", "IND")]["hi"]["IE"], 6)},
        "D_GE4_IND_AT": {"share": round(data[("D_GE4", "IND")]["values"]["AT"], 6),
                         "lo": round(data[("D_GE4", "IND")]["lo"]["AT"], 6),
                         "hi": round(data[("D_GE4", "IND")]["hi"]["AT"], 6)},
    },
}
(OUT / "verify_figure5.json").write_text(
    json.dumps(verify, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("Figure5", im.size, dp, im.mode, im.info.get("compression"))
print("assertions:", len(CHECKS), "failed:", len(failed))
print("aggregates D_GE4:", verify["weighted_aggregates_2024"]["D_GE4"])
print("aggregates FAT:", verify["weighted_aggregates_2024"]["FAT"])
print("wilson examples:", json.dumps(verify["wilson_2024_examples"], ensure_ascii=False))

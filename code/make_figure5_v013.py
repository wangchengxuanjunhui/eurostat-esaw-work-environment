# -*- coding: utf-8 -*-
"""Figure 5 v0.13 for Eurostat ESAW hsw_ph3_02 manuscript (Gate B v0.10 P1-3):
country-level 2024 shares of the three focus working-environment categories
(PUB, CON, IND) for D_GE4 and FAT, with Wilson 95% interval whiskers and the
count-weighted aggregate marked.

Data source (offline, read-only):
  阶段2-Eurostat作业环境/wrkenv_panel.csv
  阶段2-Eurostat作业环境/results_dispersion_v03.json
  阶段2-Eurostat作业环境/results_weighted_v02.json
  阶段3-Eurostat作业环境/table_s10_all13_data.json (Wilson 95% intervals, both severities)

Outputs: 阶段3-Eurostat作业环境/figures/Figure5.{png,tif},
         Figure5_caption.md, figure5_sources.json, verify_figure5.json
Old v0.7 outputs backed up under _src/round010_wrkenv/fig5_v07_backup/.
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
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

BLUE = "#0072B2"
ORANGE = "#D55E00"
GREY = "#7F7F7F"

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
LETTER = {"PUB": "A", "CON": "B", "IND": "C"}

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

fig, axes = plt.subplots(1, 3, figsize=(13.8, 10.4))
OFF = 0.17
for ax, c in zip(axes, FOCUS):
    d = data[("D_GE4", c)]
    f = data[("FAT", c)]
    dv, fv = d["values"], f["values"]
    agg_ge4 = d["agg"] * 100.0
    agg_fat = f["agg"] * 100.0
    order = sorted(geos, key=lambda g: fv[g])
    pos = {g: i for i, g in enumerate(order)}
    for g in order:
        y = pos[g]
        x1, x2 = dv[g] * 100.0, fv[g] * 100.0
        ax.plot([min(x1, x2), max(x1, x2)], [y, y], color="#BBBBBB", lw=1.2, zorder=1)
        # Wilson 95% interval whiskers: D_GE4 above the row line, FAT below
        ax.errorbar([x1], [y + OFF],
                    xerr=[[x1 - d["lo"][g] * 100.0], [d["hi"][g] * 100.0 - x1]],
                    fmt="o", ms=4.4, mfc="white", mec=BLUE, mew=1.25,
                    ecolor=BLUE, elinewidth=1.0, capsize=2.0, capthick=1.0,
                    zorder=3)
        ax.errorbar([x2], [y - OFF],
                    xerr=[[x2 - f["lo"][g] * 100.0], [f["hi"][g] * 100.0 - x2]],
                    fmt="o", ms=4.4, mfc=ORANGE, mec=ORANGE,
                    ecolor=ORANGE, elinewidth=1.0, capsize=2.0, capthick=1.0,
                    zorder=4)
    ax.axvline(agg_ge4, color=BLUE, ls=(0, (4, 2)), lw=1.1, zorder=2)
    ax.axvline(agg_fat, color=ORANGE, ls=(0, (4, 2)), lw=1.1, zorder=2)
    ax.set_yticks(range(len(order)))
    ax.set_yticklabels(order, fontsize=6.9)
    ax.set_ylim(-0.85, len(order) - 0.15)
    top = max(max(d["hi"].values()), max(f["hi"].values())) * 100.0
    ax.set_xlim(0, min(100.0, np.ceil(top / 10.0) * 10.0 + 4.0))
    ax.set_xlabel("Share of the 13-category sum in 2024 (%),\nwhiskers: Wilson 95% interval")
    ax.grid(axis="x", color="#E3E3E3", lw=0.6, zorder=0)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_title(
        "%s  %s\nDashed: count-weighted aggregate  D_GE4 %.1f%%,  FAT %.1f%%"
        % (LETTER[c], NICE[c], agg_ge4, agg_fat),
        loc="left", fontsize=9.4)

handles = [
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor="white",
               markeredgecolor=BLUE, markeredgewidth=1.3, markersize=6.5,
               label="D_GE4 share (open circle, whiskers above row)"),
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=ORANGE,
               markeredgecolor=ORANGE, markersize=6.5,
               label="FAT share (filled circle, whiskers below row)"),
    plt.Line2D([0], [0], color="#BBBBBB", lw=1.4, label="Same country-year (paired)"),
    plt.Line2D([0], [0], color="#444444", lw=1.1, ls=(0, (4, 2)),
               label="Count-weighted aggregate (dashed, colour matches severity)"),
    plt.Line2D([0], [0], color="#444444", lw=1.2, marker="|", markersize=7,
               label="Whiskers: Wilson 95% interval"),
]
fig.legend(handles=handles, loc="lower center", ncol=2, fontsize=8.1,
           frameon=False, bbox_to_anchor=(0.5, 0.005))
fig.suptitle(
    "Country-level 2024 shares of the three focus working-environment categories "
    "(28 countries, 13-category sum denominator; Wilson 95% intervals)",
    fontsize=11.1, y=0.995)
fig.subplots_adjust(left=0.055, right=0.99, top=0.895, bottom=0.125, wspace=0.38)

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
    "(main sample, 28 countries; 13-category sum denominator). Each row is one country, ordered by "
    "the fatal share within each panel. Open blue circles show D_GE4 shares and filled orange circles "
    "show FAT shares for the same country-year, joined by a grey line. Horizontal whiskers show Wilson "
    "95% intervals for each country share (D_GE4 above the row line, FAT below the row line). Dashed "
    "vertical lines mark the count-weighted aggregate share for each severity (blue for D_GE4, orange "
    "for FAT). A: public areas (PUB). B: construction sites (CON). C: industrial premises (IND)."
)
(OUT / "Figure5_caption.md").write_text(caption + "\n", encoding="utf-8")

sources = {
    "figure": "Figure5",
    "generated_by": "_src/round010_wrkenv/make_figure5_v013.py",
    "manuscript_target": "Manuscript_draft_v0.13.md (caption updated to Wilson 95% intervals, P1-3)",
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
    sources["panels"][c] = {
        "D_GE4": {
            "weighted_aggregate": round(data[("D_GE4", c)]["agg"], 6),
            "n_above": data[("D_GE4", c)]["n_above"],
            "shares": {g: round(data[("D_GE4", c)]["values"][g], 6) for g in geos},
            "wilson_lo": {g: round(data[("D_GE4", c)]["lo"][g], 6) for g in geos},
            "wilson_hi": {g: round(data[("D_GE4", c)]["hi"][g], 6) for g in geos},
        },
        "FAT": {
            "weighted_aggregate": round(data[("FAT", c)]["agg"], 6),
            "n_above": data[("FAT", c)]["n_above"],
            "shares": {g: round(data[("FAT", c)]["values"][g], 6) for g in geos},
            "wilson_lo": {g: round(data[("FAT", c)]["lo"][g], 6) for g in geos},
            "wilson_hi": {g: round(data[("FAT", c)]["hi"][g], 6) for g in geos},
        },
    }
(OUT / "figure5_sources.json").write_text(
    json.dumps(sources, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

failed = [c for c in CHECKS if not c["ok"]]
verify = {
    "figure": "Figure5",
    "version": "v0.13",
    "script": "_src/round010_wrkenv/make_figure5_v013.py",
    "data_source": "阶段2-Eurostat作业环境/wrkenv_panel.csv + results_dispersion_v03.json + "
                   "results_weighted_v02.json + 阶段3 table_s10_all13_data.json (Wilson 95% intervals)",
    "assertions_total": len(CHECKS),
    "assertions_failed": len(failed),
    "failed": failed,
    "outputs": ["figures/Figure5.png", "figures/Figure5.tif",
                "figures/Figure5_caption.md", "figures/figure5_sources.json"],
    "weighted_aggregates_2024": {
        "D_GE4": {c: round(data[("D_GE4", c)]["agg"], 6) for c in FOCUS},
        "FAT": {c: round(data[("FAT", c)]["agg"], 6) for c in FOCUS},
    },
    "n_above_2024": {
        "D_GE4": {c: data[("D_GE4", c)]["n_above"] for c in FOCUS},
        "FAT": {c: data[("FAT", c)]["n_above"] for c in FOCUS},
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

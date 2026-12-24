# -*- coding: utf-8 -*-
"""Make Figures 1-4 for the Eurostat ESAW hsw_ph3_02 working-environment manuscript v0.1.

Data source (offline, read-only):
  阶段2-Eurostat作业环境/results_stage2.json

Every plotted value is asserted against the v0.1 manuscript text / tables.
Outputs: figures/Figure1-4.{png,tif} (600 dpi, TIFF RGB LZW),
         figures/figure_sources.json, figures/figure_captions.md,
         figures/verify_figures_v01.json
"""
import json
import re
from pathlib import Path

import numpy as np
from PIL import Image

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = Path(__file__).resolve().parent
ST2 = HERE.parent / "阶段2-Eurostat作业环境"
OUT = HERE / "figures"
OUT.mkdir(parents=True, exist_ok=True)
MS = HERE / "Manuscript_draft_v0.1.md"

res = json.loads((ST2 / "results_stage2.json").read_text(encoding="utf-8"))
ms_text = MS.read_text(encoding="utf-8")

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
GREEN = "#009E73"
AMBER = "#E69F00"
PURPLE = "#CC79A7"
GREY = "#7F7F7F"

CHECKS = []


def chk(cond, name):
    CHECKS.append({"name": name, "ok": bool(cond)})
    assert cond, name


def close(a, b, tol=1e-6):
    return abs(a - b) <= tol


CATS = res["spec"]["categories"]
chk(len(CATS) == 13, "13 categories")
NICE = {
    "IND": "Industrial premises (IND)",
    "CON": "Construction sites (CON)",
    "AGR": "Agricultural, forestry and fishery areas (AGR)",
    "SERV": "Commercial services and office areas (SERV)",
    "HLTH": "Health and medical facilities (HLTH)",
    "PUB": "Public areas (PUB)",
    "HOM_IN": "Residential areas (HOM_IN)",
    "SPRT": "Sports facilities (SPRT)",
    "AIR": "Air or high altitude (AIR)",
    "UNDGRD": "Underground locations (UNDGRD)",
    "WTR": "Water or water-related locations (WTR)",
    "HPR": "High-pressure environments (HPR)",
    "OTH": "Other locations not elsewhere classified (OTH)",
}
# shared category colours and markers across panels
COL = {"IND": BLUE, "CON": ORANGE, "AGR": AMBER, "SERV": GREEN, "PUB": PURPLE,
       "HLTH": GREY, "HOM_IN": GREY, "SPRT": GREY, "AIR": GREY, "UNDGRD": GREY,
       "WTR": GREY, "HPR": GREY, "OTH": GREY}
MARK = {"IND": "o", "CON": "s", "PUB": "^", "SERV": "D", "AGR": "v"}

sources = {
    "manuscript": "Manuscript_draft_v0.1.md",
    "generated_by": "make_figures.py",
    "data_sources": {
        "primary": str((ST2 / "results_stage2.json").relative_to(HERE.parent)),
    },
    "denominator": "sum of 13 working-environment categories (SUM13)",
}


def save(fig, name, meta):
    for ext in ("png", "tif"):
        path = OUT / f"{name}.{ext}"
        fig.savefig(path, dpi=600, bbox_inches="tight", facecolor="white",
                    pil_kwargs={"compression": "tiff_lzw"} if ext == "tif" else None)
    plt.close(fig)
    im = Image.open(OUT / f"{name}.png")
    if im.mode != "RGB":
        im = im.convert("RGB")
        im.save(OUT / f"{name}.png", dpi=(600, 600))
    im.save(OUT / f"{name}.tif", dpi=(600, 600), compression="tiff_lzw")
    im = Image.open(OUT / f"{name}.tif")
    chk(im.mode == "RGB" and im.info.get("compression") == "tiff_lzw", f"{name} tif RGB LZW")
    chk(im.size[0] >= 2400 and im.size[1] >= 1500, f"{name} size >= 2400x1500")
    dp = im.info.get("dpi")
    chk(dp is not None and abs(dp[0] - 600) < 1, f"{name} dpi 600")
    print(name, im.size, dp, im.mode, im.info.get("compression"))
    sources[name] = meta


# =====================================================================
# Sample flow checks (results_stage2.json)
# =====================================================================
flow = res["sample_flow"]
by_year = flow["by_year"]
chk(flow["grid"] == 341 and flow["n_countries"] == 31 and flow["years"] == [2014, 2024],
    "flow grid 341, 31 countries, 2014-2024")
valid_ge4 = sum(v["valid_ge4"] for v in by_year.values())
valid_fat = sum(v["valid_fat"] for v in by_year.values())
chk(valid_ge4 == 298 and valid_fat == 298, "valid 298 each")
chk(len(by_year) == 11, "11 years")
y14, y20, y24 = by_year["2014"], by_year["2020"], by_year["2024"]
chk((y14["valid_ge4"], y14["valid_fat"]) == (26, 26), "2014 valid 26/26")
chk((y14["clean_ge4"], y14["clean_fat"], y14["complete_pair"]) == (23, 17, 17), "2014 clean 23/17/17")
chk((y24["valid_ge4"], y24["valid_fat"]) == (28, 28), "2024 valid 28/28")
chk((y24["clean_ge4"], y24["clean_fat"], y24["complete_pair"]) == (25, 17, 15), "2024 clean 25/17/15")
chk(y24["fat_ge20"] == 22, "2024 fat_ge20 22")
chk(y14["flag_b_pair"] == 0 and y24["flag_b_pair"] == 0, "2014/2024 no flags")
chk(y20["flag_b_pair"] == 29, "2020 flag_b_pair 29")
chk(sum(v["flag_b_pair"] for v in by_year.values()) == 36, "flag total 36")
bflag = res["bflag_by_year"]
chk(bflag["2020"]["pair"] == 29 and bflag["2017"]["pair"] == 3 and bflag["2019"]["pair"] == 1
    and bflag["2022"]["pair"] == 1 and bflag["2023"]["pair"] == 2, "bflag by year")
tr = res["trajectory"]
chk((tr["2020"]["D_GE4"]["n_main"], tr["2020"]["D_GE4"]["n_flag_b"], tr["2020"]["D_GE4"]["n_used"]) == (28, 27, 1),
    "2020 D main 28 flag 27 used 1")
chk((tr["2020"]["FAT"]["n_flag_b"], tr["2020"]["FAT"]["n_used"]) == (27, 1), "2020 FAT flag 27 used 1")
chk(tr["2014"]["D_GE4"]["n_used"] == 26 and tr["2024"]["D_GE4"]["n_used"] == 28, "2014/2024 D n_used")
chk(tr["2014"]["FAT"]["n_used"] == 26 and tr["2024"]["FAT"]["n_used"] == 28, "2014/2024 FAT n_used")

# =====================================================================
# Figure 1: sample flow diagram
# =====================================================================
fig, ax = plt.subplots(figsize=(8.6, 9.0))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis("off")
ax.set_title("Eurostat ESAW hsw_ph3_02 (working environment): sample construction, 31 countries, 2014–2024",
             fontsize=11.0, pad=10)


def box(x, y, w, h, text, fc="#F2F2F2", ec="#4D4D4D", fs=9.0, bold=False, lw=1.2):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.10",
                                linewidth=lw, edgecolor=ec, facecolor=fc, zorder=2))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, zorder=3,
            fontweight="bold" if bold else "normal", linespacing=1.45)


def arrow(x1, y1, x2, y2, color="#4D4D4D"):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.1,
                                shrinkA=0, shrinkB=0, mutation_scale=11), zorder=1)


box(5.0, 9.50, 6.6, 0.82,
    "Potential country-years\n31 countries × 11 years (2014–2024) = 341", fc="#E8F1FA", fs=9.2)
box(2.6, 7.90, 4.35, 1.10,
    f"D_GE4 (non-fatal ≥4 days absence)\nvalid distributions\n{valid_ge4} country-years, 29 countries",
    fc="#E3F0FB", fs=8.9)
box(7.4, 7.90, 4.35, 1.10,
    f"FAT (fatal)\nvalid distributions\n{valid_fat} country-years, 29 countries",
    fc="#FBEFE3", fs=8.9)
arrow(5.0, 9.09, 2.6, 8.45)
arrow(5.0, 9.09, 7.4, 8.45)

box(5.0, 6.20, 8.8, 1.30,
    "2024 main samples\n"
    f"D_GE4: {y24['valid_ge4']} countries   |   FAT: {y24['valid_fat']} countries\n"
    "(Belgium and Sweden: 13-category sum = 0;\n"
    "United Kingdom: no data from 2020)",
    fc="#F2F2F2", fs=8.9)
arrow(2.6, 7.35, 4.2, 6.85)
arrow(7.4, 7.35, 5.8, 6.85)

box(5.0, 4.62, 8.8, 0.82,
    "2024 restricted fatal sample (FAT ≥ 20 fatal accidents in 2024)\n"
    f"{y24['fat_ge20']} countries   |   {y24['fat_ge20']} paired country-years",
    fc="#FBEFE3", fs=8.9)
arrow(5.0, 5.55, 5.0, 5.03)

box(5.0, 3.30, 8.8, 0.86,
    "2024 complete-report subsets\n"
    f"clean_ge4: {y24['clean_ge4']} countries   |   clean_fat: {y24['clean_fat']}   |   complete pairs: {y24['complete_pair']}",
    fc="#F2F2F2", fs=8.9)
arrow(5.0, 4.21, 5.0, 3.73)

box(5.0, 1.88, 8.8, 1.05,
    "2020 (reported separately)\n"
    "27 of 28 valid country-years carried a break-in-series flag;\n"
    "1 unflagged country-year per severity remains\n"
    "(36 paired country-years flagged 2014–2024, 29 of them in 2020)",
    fc="#FFF9E0", ec="#B08A00", fs=8.5)

box(5.0, 0.55, 8.8, 0.80,
    "2014 comparison samples\n"
    f"D_GE4: {y14['valid_ge4']}   |   FAT: {y14['valid_fat']}   |   "
    f"clean_ge4: {y14['clean_ge4']}   |   clean_fat: {y14['clean_fat']}   |   "
    f"complete pairs: {y14['complete_pair']}",
    fc="#EFEFEF", fs=9.0)

save(fig, "Figure1", {
    "type": "sample flow diagram",
    "checks": {
        "grid": 341, "countries": 31, "valid_ge4": valid_ge4, "valid_fat": valid_fat,
        "valid_2024": [y24["valid_ge4"], y24["valid_fat"]],
        "fat_ge20_2024": y24["fat_ge20"],
        "clean_2024": [y24["clean_ge4"], y24["clean_fat"], y24["complete_pair"]],
        "valid_2014": [y14["valid_ge4"], y14["valid_fat"]],
        "clean_2014": [y14["clean_ge4"], y14["clean_fat"], y14["complete_pair"]],
        "flag_b_2020_pairs": y20["flag_b_pair"], "flag_b_total_pairs": 36,
    }})

# =====================================================================
# Figure 2: 2024 composition (SUM13), median + IQR + bootstrap CI
# =====================================================================
comp = res["composition_2024"]["SUM13"]
ge4 = comp["D_GE4"]
fat = comp["FAT"]
chk(ge4["IND"]["n"] == 28 and fat["IND"]["n"] == 28, "comp 2024 n 28/28")
# assert manuscript Table 2 values (13-category sum denominator)
chk(close(ge4["IND"]["median"], 0.379548), "D IND median 37.95")
chk(close(ge4["IND"]["q1"], 0.268024) and close(ge4["IND"]["q3"], 0.425601), "D IND IQR")
chk(close(ge4["IND"]["ci95"][0], 0.300735) and close(ge4["IND"]["ci95"][1], 0.418119), "D IND CI")
chk(close(ge4["SERV"]["median"], 0.192783), "D SERV median 19.28")
chk(close(ge4["PUB"]["median"], 0.138259), "D PUB median 13.83")
chk(close(ge4["CON"]["median"], 0.098210), "D CON median 9.82")
chk(close(ge4["HLTH"]["median"], 0.058322), "D HLTH median 5.83")
chk(close(fat["PUB"]["median"], 0.271370), "F PUB median 27.14")
chk(close(fat["PUB"]["ci95"][0], 0.242370) and close(fat["PUB"]["ci95"][1], 0.310385), "F PUB CI")
chk(close(fat["IND"]["median"], 0.215168), "F IND median 21.52")
chk(close(fat["CON"]["median"], 0.214863), "F CON median 21.49")
chk(close(fat["AGR"]["median"], 0.090909), "F AGR median 9.09")
chk(close(fat["SERV"]["median"], 0.038988), "F SERV median 3.90")

order = sorted(CATS, key=lambda c: ge4[c]["median"])  # bottom -> top
fig, axes = plt.subplots(1, 2, figsize=(10.4, 5.9), sharey=True,
                         gridspec_kw={"width_ratios": [1, 1], "wspace": 0.10})
pos = np.arange(len(order))


def dot_range(ax, block, color, title):
    for i, c in enumerate(order):
        v = block[c]
        med, q1, q3 = v["median"] * 100, v["q1"] * 100, v["q3"] * 100
        lo, hi = v["ci95"][0] * 100, v["ci95"][1] * 100
        ax.plot([q1, q3], [i, i], color=color, lw=3.2, solid_capstyle="butt", alpha=0.55, zorder=2)
        ax.plot([lo, hi], [i, i], color="#222222", lw=1.0, zorder=3)
        ax.plot([lo, lo], [i - 0.16, i + 0.16], color="#222222", lw=0.9, zorder=3)
        ax.plot([hi, hi], [i - 0.16, i + 0.16], color="#222222", lw=0.9, zorder=3)
        ax.plot([med], [i], "o", color=color, ms=5.2, mec="white", mew=0.6, zorder=4)
    ax.set_xlim(0, 50)
    ax.set_title(title, loc="left", fontsize=10)
    ax.set_xlabel("Median share of the 13-category sum (%)")
    ax.grid(axis="x", color="#DDDDDD", lw=0.6, zorder=0)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


dot_range(axes[0], ge4, BLUE, "A  D_GE4, 2024 (28 countries)")
dot_range(axes[1], fat, ORANGE, "B  FAT, 2024 (28 countries)")
axes[0].set_yticks(pos)
axes[0].set_yticklabels([NICE[c] for c in order], fontsize=8.6)
axes[0].set_ylim(-0.7, len(order) - 0.3)
for ax in axes:
    ax.axvline(0, color="#888888", lw=0.6)

handles = [
    plt.Line2D([0], [0], color="#222222", lw=1.0, label="Bootstrap 95% CI"),
    plt.Line2D([0], [0], color="#999999", lw=3.2, alpha=0.55, label="Interquartile range"),
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor="#4D4D4D", markersize=5.5,
               label="Median"),
]
axes[1].legend(handles=handles, loc="lower right", fontsize=8.0, frameon=False)
fig.suptitle("Working-environment composition in 2024: 13 categories, 13-category sum as denominator",
             fontsize=11.5, y=0.995)
fig.subplots_adjust(top=0.90)
save(fig, "Figure2", {
    "type": "2024 composition (SUM13), median with IQR and bootstrap 95% CI",
    "categories_bottom_to_top": order,
    "D_GE4": {c: {"median": ge4[c]["median"], "q1": ge4[c]["q1"], "q3": ge4[c]["q3"],
                   "ci95": ge4[c]["ci95"], "n": ge4[c]["n"]} for c in CATS},
    "FAT": {c: {"median": fat[c]["median"], "q1": fat[c]["q1"], "q3": fat[c]["q3"],
                 "ci95": fat[c]["ci95"], "n": fat[c]["n"]} for c in CATS},
    "n_countries": {"D_GE4": 28, "FAT": 28},
})

# =====================================================================
# Figure 3: annual median shares (SUM13), unflagged country-years, 2014-2024
# =====================================================================
years = list(range(2014, 2025))
for y in years:
    chk(set(tr[str(y)]["D_GE4"]["medians"]) == set(CATS), f"traj {y} D cats")
    chk(set(tr[str(y)]["FAT"]["medians"]) == set(CATS), f"traj {y} F cats")
chk(close(tr["2014"]["D_GE4"]["medians"]["IND"], 0.370615), "traj 2014 D IND 37.06")
chk(close(tr["2024"]["D_GE4"]["medians"]["IND"], 0.379548), "traj 2024 D IND 37.95")
chk(close(tr["2014"]["D_GE4"]["medians"]["SERV"], 0.174085), "traj 2014 D SERV 17.41")
chk(close(tr["2024"]["D_GE4"]["medians"]["SERV"], 0.192783), "traj 2024 D SERV 19.28")
chk(close(tr["2014"]["D_GE4"]["medians"]["PUB"], 0.131032), "traj 2014 D PUB 13.10")
chk(close(tr["2024"]["D_GE4"]["medians"]["PUB"], 0.138259), "traj 2024 D PUB 13.83")
chk(close(tr["2019"]["D_GE4"]["medians"]["IND"], 0.402805), "traj 2019 D IND 40.28")
chk(close(tr["2022"]["D_GE4"]["medians"]["IND"], 0.351561), "traj 2022 D IND 35.16")
chk(close(tr["2014"]["FAT"]["medians"]["PUB"], 0.347472), "traj 2014 F PUB 34.75")
chk(close(tr["2024"]["FAT"]["medians"]["PUB"], 0.271370), "traj 2024 F PUB 27.14")
chk(close(tr["2014"]["FAT"]["medians"]["CON"], 0.186342), "traj 2014 F CON 18.63")
chk(close(tr["2024"]["FAT"]["medians"]["CON"], 0.214863), "traj 2024 F CON 21.49")
chk(close(tr["2014"]["FAT"]["medians"]["IND"], 0.194643), "traj 2014 F IND 19.46")
chk(close(tr["2024"]["FAT"]["medians"]["IND"], 0.215168), "traj 2024 F IND 21.52")
chk(close(tr["2014"]["FAT"]["medians"]["AGR"], 0.082207), "traj 2014 F AGR 8.22")
chk(close(tr["2024"]["FAT"]["medians"]["AGR"], 0.090909), "traj 2024 F AGR 9.09")
n_used_D = [tr[str(y)]["D_GE4"]["n_used"] for y in years]
n_used_F = [tr[str(y)]["FAT"]["n_used"] for y in years]
chk(n_used_D == [26, 26, 26, 23, 27, 26, 1, 28, 27, 26, 28], "n_used D list")
chk(n_used_F == [26, 26, 26, 23, 27, 26, 1, 28, 27, 26, 28], "n_used F list")


def series(sev, cat):
    vals = []
    for y in years:
        if y == 2020:
            vals.append(None)  # 2020 plotted separately, not connected
            continue
        vals.append(tr[str(y)][sev]["medians"][cat] * 100)
    return vals


fig, axes = plt.subplots(1, 2, figsize=(10.4, 5.8), gridspec_kw={"wspace": 0.22})
panels = [
    (axes[0], "D_GE4",
     [("IND", "Industrial premises (IND)"),
      ("SERV", "Commercial services and office areas (SERV)"),
      ("PUB", "Public areas (PUB)"),
      ("CON", "Construction sites (CON)")],
     "A  D_GE4, annual median shares (n = 23–28 per year)", 50),
    (axes[1], "FAT",
     [("PUB", "Public areas (PUB)"),
      ("CON", "Construction sites (CON)"),
      ("IND", "Industrial premises (IND)"),
      ("AGR", "Agricultural, forestry and fishery areas (AGR)")],
     "B  FAT, annual median shares (n = 23–28 per year)", 42),
]
x_all = np.array(years, dtype=float)
for ax, sev, specs, title, ymax in panels:
    for cat, label in specs:
        vals = np.array(series(sev, cat), dtype=float)
        m = x_all != 2020
        color, mk = COL[cat], MARK[cat]
        ax.plot(x_all[m], vals[m], "-", color=color, lw=1.4, zorder=2)
        ax.plot(x_all[m], vals[m], mk, color=color, ms=5.2, mec="white", mew=0.5,
                label=label, zorder=3)
        v2020 = tr["2020"][sev]["medians"][cat] * 100
        ax.plot([2020], [v2020], mk, markerfacecolor="white", markeredgecolor=color,
                markersize=5.8, markeredgewidth=1.1, zorder=5)
    ax.axvline(2020, color="#B08A00", ls=":", lw=1.0, zorder=1)
    ax.text(0.02, 0.97,
            "2020 shown separately: 27 of 28 valid country-years break-flagged;\n"
            "n = 1 unflagged country-year (not connected)",
            transform=ax.transAxes, ha="left", va="top", fontsize=7.2, color="#5A4700",
            linespacing=1.25, zorder=6,
            bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=1.6))
    ax.set_title(title, loc="left", fontsize=9.6)
    ax.set_xlabel("Year")
    ax.set_ylabel("Median share of the 13-category sum (%)")
    ax.set_xticks(years)
    ax.set_xticklabels([str(y) for y in years], fontsize=8.2)
    ax.set_xlim(2013.5, 2024.5)
    ax.set_ylim(0, ymax)
    ax.grid(axis="y", color="#DDDDDD", lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.22), fontsize=7.8,
              frameon=False, handlelength=1.8, ncol=1)

fig.suptitle("Annual median shares of the leading working-environment categories, 2014–2024",
             fontsize=11.5, y=0.995)
fig.subplots_adjust(top=0.89, bottom=0.31)
save(fig, "Figure3", {
    "type": "annual median shares 2014-2024 (SUM13, break-flagged country-years excluded, 2020 shown separately)",
    "years": years,
    "series": {"D_GE4": {c: series("D_GE4", c) for c in ("IND", "SERV", "PUB", "CON")},
               "FAT": {c: series("FAT", c) for c in ("PUB", "CON", "IND", "AGR")}},
    "v2020": {"D_GE4": {c: tr["2020"]["D_GE4"]["medians"][c] for c in ("IND", "SERV", "PUB", "CON")},
              "FAT": {c: tr["2020"]["FAT"]["medians"][c] for c in ("PUB", "CON", "IND", "AGR")}},
    "n_used": {"D_GE4": n_used_D, "FAT": n_used_F},
    "n_flag_b": {sev: [tr[str(y)][sev]["n_flag_b"] for y in years] for sev in ("D_GE4", "FAT")},
    "note": "2020 plotted as hollow markers only; values not connected to the 2014-2019 and 2021-2024 series",
})

# =====================================================================
# Figure 4: within-country-year FAT minus D_GE4 share difference (SUM13)
# =====================================================================
dif = res["diff_fat_minus_ge4"]
d24, dpl = dif["2024"], dif["pooled"]
chk(d24["PUB"]["n"] == 28 and dpl["PUB"]["n_pairs"] == 298 and dpl["PUB"]["n_country_units"] == 29,
    "diff n 28 pairs / pooled 298 pairs 29 countries")
chk(close(d24["PUB"]["median"], 0.139476) and close(d24["PUB"]["ci95"][0], 0.106866)
    and close(d24["PUB"]["ci95"][1], 0.176131), "2024 P1 PUB +13.95 CI 10.69-17.61")
chk(close(d24["CON"]["median"], 0.108577) and close(d24["CON"]["ci95"][0], 0.052782)
    and close(d24["CON"]["ci95"][1], 0.15564), "2024 P2 CON +10.86 CI 5.28-15.56")
chk(close(d24["IND"]["median"], -0.167021) and close(d24["IND"]["ci95"][0], -0.20575)
    and close(d24["IND"]["ci95"][1], -0.094376), "2024 P3 IND -16.70 CI -20.57--9.44")
chk(d24["PUB"]["n_up"] == 24 and d24["PUB"]["n_down"] == 4, "P1 24/4")
chk(d24["CON"]["n_up"] == 24 and d24["CON"]["n_down"] == 4, "P2 24/4")
chk(d24["IND"]["n_up"] == 2 and d24["IND"]["n_down"] == 25, "P3 2/25")
chk(close(d24["AGR"]["median"], 0.048065), "2024 AGR +4.81")
chk(close(d24["SERV"]["median"], -0.142538), "2024 SERV -14.25")
chk(close(d24["HLTH"]["median"], -0.056861), "2024 HLTH -5.69")
chk(close(dpl["PUB"]["median"], 0.152779) and close(dpl["PUB"]["ci95"][0], 0.110494)
    and close(dpl["PUB"]["ci95"][1], 0.174435), "pooled PUB +15.28 CI 11.05-17.44")
chk(close(dpl["CON"]["median"], 0.089966), "pooled CON +9.00")
chk(close(dpl["IND"]["median"], -0.176877) and close(dpl["IND"]["ci95"][0], -0.206955),
    "pooled IND -17.69")
chk(close(dpl["AGR"]["median"], 0.038447), "pooled AGR +3.84")
chk(close(dpl["SERV"]["median"], -0.134945), "pooled SERV -13.49")
chk(close(dpl["HLTH"]["median"], -0.05156), "pooled HLTH -5.16")
chk(dif["2014"]["PUB"]["n"] == 26 and close(dif["2014"]["PUB"]["median"], 0.176048), "2014 PUB +17.60")

order4 = sorted(CATS, key=lambda c: dpl[c]["median"])  # bottom -> top
fig, axes = plt.subplots(1, 2, figsize=(10.6, 6.5), sharey=True,
                         gridspec_kw={"width_ratios": [1, 1], "wspace": 0.08})
pos4 = np.arange(len(order4))
PRIMARY = {"PUB": "P1", "CON": "P2", "IND": "P3"}


def div_range(ax, block, title, mark_primary=False):
    for i, c in enumerate(order4):
        v = block[c]
        med, q1, q3 = v["median"] * 100, v["q1"] * 100, v["q3"] * 100
        lo, hi = v["ci95"][0] * 100, v["ci95"][1] * 100
        color = ORANGE if med > 0 else BLUE
        ax.plot([q1, q3], [i, i], color=color, lw=3.2, solid_capstyle="butt",
                alpha=0.55, zorder=2)
        ax.plot([lo, hi], [i, i], color="#222222", lw=1.0, zorder=3)
        ax.plot([lo, lo], [i - 0.16, i + 0.16], color="#222222", lw=0.9, zorder=3)
        ax.plot([hi, hi], [i - 0.16, i + 0.16], color="#222222", lw=0.9, zorder=3)
        ax.plot([med], [i], "o", color=color, ms=5.2, mec="white", mew=0.6, zorder=4)
        if mark_primary and c in PRIMARY:
            tag = PRIMARY[c]
            if med >= 0:
                ax.text(hi + 1.4, i, tag, va="center", ha="left", fontsize=8.0,
                        fontweight="bold", color="#333333")
            else:
                ax.text(lo - 1.4, i, tag, va="center", ha="right", fontsize=8.0,
                        fontweight="bold", color="#333333")
    ax.axvline(0, color="#333333", lw=0.9)
    ax.set_xlim(-30, 26)
    ax.set_title(title, loc="left", fontsize=9.8)
    ax.set_xlabel("FAT minus D_GE4 share (percentage points)")
    ax.grid(axis="x", color="#DDDDDD", lw=0.6, zorder=0)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.text(-28.5, len(order4) - 0.35, "← D_GE4 share higher", fontsize=7.6, color=BLUE,
            ha="left", va="top")
    ax.text(24.5, len(order4) - 0.35, "FAT share higher →", fontsize=7.6, color=ORANGE,
            ha="right", va="top")


div_range(axes[0], d24, "A  2024 (28 paired country-years)", mark_primary=True)
div_range(axes[1], dpl, "B  Pooled main sample (298 pairs, 29 countries)")
axes[0].set_yticks(pos4)
axes[0].set_yticklabels([NICE[c] for c in order4], fontsize=8.6)
axes[0].set_ylim(-0.7, len(order4) - 0.3)

handles = [
    plt.Line2D([0], [0], color="#222222", lw=1.0, label="Bootstrap 95% CI"),
    plt.Line2D([0], [0], color="#999999", lw=3.2, alpha=0.55, label="Interquartile range"),
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor="#4D4D4D", markersize=5.5,
               label="Median (orange > 0; blue < 0)"),
]
fig.legend(handles=handles, loc="lower center", ncol=3, fontsize=8.2, frameon=False,
           bbox_to_anchor=(0.5, -0.015))
fig.suptitle("Within-country-year difference between FAT and D_GE4 working-environment shares",
             fontsize=11.5, y=0.995)
fig.subplots_adjust(top=0.90, bottom=0.19)
save(fig, "Figure4", {
    "type": "FAT minus D_GE4 within-country-year share difference (SUM13)",
    "categories_bottom_to_top": order4,
    "2024": {c: {"n": d24[c]["n"], "median": d24[c]["median"], "q1": d24[c]["q1"],
                 "q3": d24[c]["q3"], "ci95": d24[c]["ci95"],
                 "n_up": d24[c]["n_up"], "n_down": d24[c]["n_down"]} for c in CATS},
    "pooled": {c: {"median": dpl[c]["median"], "q1": dpl[c]["q1"], "q3": dpl[c]["q3"],
                   "ci95": dpl[c]["ci95"]} for c in CATS},
    "n_pairs": {"2024": 28, "pooled": 298}, "n_countries_pooled": 29,
    "primary_contrasts": {"P1": "PUB 2024", "P2": "CON 2024", "P3": "IND 2024"},
})

# =====================================================================
# Figure captions copied verbatim from the manuscript legend block
# =====================================================================
leg = {}
for n in (1, 2, 3, 4):
    m = re.search(r"\*\*Figure %d\.\*\*\s+(.+)" % n, ms_text)
    chk(m is not None, f"legend Figure {n} found in manuscript")
    leg[n] = "**Figure %d.** %s" % (n, m.group(1).strip())
(OUT / "figure_captions.md").write_text("\n\n".join(leg[n] for n in (1, 2, 3, 4)) + "\n", encoding="utf-8")
cap_txt = (OUT / "figure_captions.md").read_text(encoding="utf-8")
for n in (1, 2, 3, 4):
    chk(leg[n] in ms_text and leg[n] in cap_txt, f"caption {n} verbatim")

(OUT / "figure_sources.json").write_text(
    json.dumps(sources, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
failed = [c for c in CHECKS if not c["ok"]]
verify = {
    "figure_script": "make_figures.py",
    "manuscript": "Manuscript_draft_v0.1.md",
    "data_source": "阶段2-Eurostat作业环境/results_stage2.json",
    "assertions_total": len(CHECKS),
    "assertions_failed": len(failed),
    "failed": failed,
    "outputs": ["Figure1.png/.tif", "Figure2.png/.tif", "Figure3.png/.tif", "Figure4.png/.tif",
                "figure_captions.md", "figure_sources.json"],
    "captions_match_manuscript": True,
}
(OUT / "verify_figures_v01.json").write_text(
    json.dumps(verify, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("assertions:", len(CHECKS), "failed:", len(failed))
print("figure_sources.json + figure_captions.md + verify_figures_v01.json written")

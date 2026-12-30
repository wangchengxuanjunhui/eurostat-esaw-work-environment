# -*- coding: utf-8 -*-
"""Regenerate Figure 1 (sample flow) for the JOSE v2 manuscript (Gate B v1 P1-1, P1-2).

Fixes:
- The 2024 fatal >=20 sensitivity branch is labelled as the reported fatal total
  (TOTAL >= 20; 22 countries), and the 13-category fatal sum (SUM13 >= 20;
  20 countries, 17 after the no-information criterion) is shown explicitly.
- clean_fat is labelled with the 13-category fatal sum >= 20 rule and its
  identity with the reported-total >= 20 rule (same 17 countries in 2024).
- Break-in-series flag wording: 36 flagged country-years in 2014-2024 (29 in
  2020); 34 of 298 valid paired country-years flagged (27 in 2020).

Reads only 阶段2-Eurostat作业环境/wrkenv_panel.csv and results_stage2.json.
Backs up the previous Figure1.png/.tif once to _src/round010_wrkenv/fig1_v1_backup/.
Writes figures/Figure1.png and figures/Figure1.tif (600 dpi, RGB, TIFF LZW).
"""
import hashlib
import json
import shutil
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = Path(__file__).resolve().parent
PROJ = HERE.parent.parent / "论文流水线" / "阶段3-Eurostat作业环境"
ST2 = PROJ.parent / "阶段2-Eurostat作业环境"
OUT = PROJ / "figures"
BACKUP = HERE / "fig1_v1_backup"

res = json.loads((ST2 / "results_stage2.json").read_text(encoding="utf-8"))
df = pd.read_csv(ST2 / "wrkenv_panel.csv")
flow = res["sample_flow"]
by = flow["by_year"]
y14, y20, y24 = by["2014"], by["2020"], by["2024"]

checks = []
def chk(cond, name):
    checks.append({"name": name, "ok": bool(cond)})
    if not cond:
        raise SystemExit("FAILED: " + name)

# Values recomputed from the frozen panel and cross-checked against results_stage2
valid_ge4 = int(((df.valid_ge4 == 1)).sum())
valid_fat = int(((df.valid_fat == 1)).sum())
chk((valid_ge4, valid_fat) == (298, 298), "valid 298 each")
chk(bool((df.valid_ge4 == df.valid_fat).all()), "valid sets identical across severity")
chk(sum(v["valid_ge4"] for v in by.values()) == 298 and sum(v["valid_fat"] for v in by.values()) == 298, "flow valid total 298")
chk(flow["grid"] == 341 and flow["n_countries"] == 31, "grid 341, 31 countries")
chk((y24["valid_ge4"], y24["valid_fat"], y24["clean_ge4"], y24["clean_fat"], y24["complete_pair"]) == (28, 28, 25, 17, 15), "2024 flow")
chk((y14["valid_ge4"], y14["valid_fat"], y14["clean_ge4"], y14["clean_fat"], y14["complete_pair"]) == (26, 26, 23, 17, 17), "2014 flow")
chk(y24["fat_ge20"] == 22, "2024 fat_ge20 (reported total >= 20) 22")
y24df = df[df.year == 2024]
v24fat = y24df[y24df.valid_fat == 1]
chk(len(v24fat) == 28, "2024 valid FAT 28")
n_total20 = int((v24fat.total_fat >= 20).sum())
n_sum20 = int((v24fat.sum13_fat >= 20).sum())
n_sum20_clean = int(((v24fat.sum13_fat >= 20) & (v24fat.ninfo_share_fat <= 0.20)).sum())
n_total20_clean = int(((v24fat.total_fat >= 20) & (v24fat.ninfo_share_fat <= 0.20)).sum())
chk((n_total20, n_sum20, n_sum20_clean, n_total20_clean) == (22, 20, 17, 17), "2024 threshold branch counts")
cf_sum13 = (df.valid_fat == 1) & (df.ninfo_share_fat <= 0.20) & (df.sum13_fat >= 20)
cf_total = (df.valid_fat == 1) & (df.ninfo_share_fat <= 0.20) & (df.total_fat >= 20)
chk(bool((cf_sum13 == cf_total).all()), "clean_fat set identical under both thresholds (341 rows)")
chk(int((cf_sum13 & (df.year == 2024)).sum()) == 17, "2024 clean_fat 17")
# flags
chk(int(df.flag_b_pair.sum()) == 36, "flag total 36")
chk(df[df.flag_b_pair == 1].year.value_counts().to_dict() == {2020: 29, 2017: 3, 2019: 1, 2022: 1, 2023: 2}, "flag by year")
vpair = df[(df.valid_ge4 == 1) & (df.valid_fat == 1)]
chk(len(vpair) == 298, "valid pairs 298")
chk(int(vpair.flag_b_pair.sum()) == 34, "paired flags 34")
chk(int(vpair[vpair.year == 2020].flag_b_pair.sum()) == 27 and len(vpair[vpair.year == 2020]) == 28, "2020 pairs 28, flagged 27")
outside = df[(df.flag_b_pair == 1) & ~((df.valid_ge4 == 1) & (df.valid_fat == 1))]
chk(sorted(outside.geo.tolist()) == ["BE", "SE"] and set(outside.year) == {2020}, "flags outside valid pairs BE/SE 2020")

# Backup previous v1 figure once
BACKUP.mkdir(parents=True, exist_ok=True)
for ext in ("png", "tif"):
    prev = OUT / f"Figure1.{ext}"
    bkp = BACKUP / f"Figure1_v1.{ext}"
    if prev.exists() and not bkp.exists():
        shutil.copy2(prev, bkp)
chk((BACKUP / "Figure1_v1.png").exists() and (BACKUP / "Figure1_v1.tif").exists(), "v1 backup exists")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 11.0,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

fig, ax = plt.subplots(figsize=(8.8, 9.4))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis("off")
ax.set_title("Eurostat ESAW hsw_ph3_02 (working environment): sample construction, 31 countries, 2014–2024",
             fontsize=10.8, pad=8)


def box(x, y, w, h, text, fc="#F2F2F2", ec="#4D4D4D", fs=9.0, bold=False, lw=1.2):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.10",
                                linewidth=lw, edgecolor=ec, facecolor=fc, zorder=2))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, zorder=3,
            fontweight="bold" if bold else "normal", linespacing=1.42)


def arrow(x1, y1, x2, y2, color="#4D4D4D"):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.1,
                                shrinkA=0, shrinkB=0, mutation_scale=11), zorder=1)


box(5.0, 9.55, 6.8, 0.80,
    "Potential country-years\n31 countries × 11 years (2014–2024) = 341", fc="#E8F1FA", fs=9.2)
box(2.6, 8.00, 4.35, 1.08,
    "D_GE4 (non-fatal ≥4 days absence)\nvalid distributions\n298 country-years, 29 countries",
    fc="#E3F0FB", fs=8.9)
box(7.4, 8.00, 4.35, 1.08,
    "FAT (fatal)\nvalid distributions\n298 country-years, 29 countries",
    fc="#FBEFE3", fs=8.9)
arrow(5.0, 9.14, 2.6, 8.55)
arrow(5.0, 9.14, 7.4, 8.55)

box(5.0, 6.38, 8.9, 1.10,
    "2024 main samples\n"
    "D_GE4: 28 countries   |   FAT: 28 countries\n"
    "(Belgium and Sweden: 13-category sum = 0;\n"
    "United Kingdom: no data from 2020)",
    fc="#F2F2F2", fs=8.9)
arrow(2.6, 7.45, 4.2, 6.95)
arrow(7.4, 7.45, 5.8, 6.95)

box(5.0, 4.80, 8.9, 1.05,
    "2024 complete-report subsets (primary)\n"
    "clean_ge4: 25 countries   |   clean_fat: 17 countries   |   complete pairs: 15\n"
    "clean_fat: 13-category fatal sum ≥ 20 and no-information ≤ 20%;\n"
    "identical 17 countries under reported fatal total ≥ 20",
    fc="#F2F2F2", fs=8.6)
arrow(5.0, 5.82, 5.0, 5.34)

box(5.0, 3.35, 8.9, 0.92,
    "2024 FAT count-threshold subsets (sensitivity; of 28 valid FAT countries)\n"
    "Reported fatal total (TOTAL) ≥ 20: 22 countries (22 paired country-years)\n"
    "13-category fatal sum (SUM13) ≥ 20: 20 countries (17 after no-information ≤ 20%)",
    fc="#FBEFE3", fs=8.3)

box(5.0, 1.95, 8.9, 1.12,
    "2020 (reported separately)\n"
    "27 of 28 valid country-years carried a break-in-series flag;\n"
    "1 unflagged country-year per severity remains\n"
    "(36 flagged country-years 2014–2024, 29 in 2020; 34 of 298 valid paired\n"
    "country-years flagged, 27 in 2020)",
    fc="#FFF9E0", ec="#B08A00", fs=8.3)

box(5.0, 0.55, 8.9, 0.80,
    "2014 comparison samples\n"
    "D_GE4: 26   |   FAT: 26   |   clean_ge4: 23   |   clean_fat: 17   |   complete pairs: 17",
    fc="#EFEFEF", fs=8.8)

paths = {}
for ext in ("png", "tif"):
    p = OUT / f"Figure1.{ext}"
    fig.savefig(p, dpi=600, bbox_inches="tight", facecolor="white",
                pil_kwargs={"compression": "tiff_lzw"} if ext == "tif" else None)
plt.close(fig)
im = Image.open(OUT / "Figure1.png")
if im.mode != "RGB":
    im = im.convert("RGB")
im.save(OUT / "Figure1.png", dpi=(600, 600))
im.save(OUT / "Figure1.tif", dpi=(600, 600), compression="tiff_lzw")
im2 = Image.open(OUT / "Figure1.tif")
chk(im2.mode == "RGB" and im2.info.get("compression") == "tiff_lzw", "Figure1 tif RGB LZW")
chk(im2.size[0] >= 2400 and im2.size[1] >= 1500, "Figure1 size >= 2400x1500")
dp = im2.info.get("dpi")
chk(dp is not None and abs(dp[0] - 600) < 1 and abs(dp[1] - 600) < 1, "Figure1 dpi 600")
chk(im2.size == Image.open(OUT / "Figure1.png").size, "png/tif same size")
for ext in ("png", "tif"):
    p = OUT / f"Figure1.{ext}"
    paths[ext] = {"path": str(p), "bytes": p.stat().st_size,
                  "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}

# Update figure_sources.json Figure1 entry (provenance) without touching other figures
fsj = OUT / "figure_sources.json"
src = json.loads(fsj.read_text(encoding="utf-8"))
prev_entry = src.get("Figure1")
src["Figure1"] = {
    "type": "sample flow diagram",
    "generated_by": "make_figure1_v2_jose.py",
    "supersedes": "Figure1 v1 (2026-12-24)",
    "source_data": "阶段2-Eurostat作业环境/wrkenv_panel.csv; results_stage2.json",
    "checks": {
        "grid": 341, "countries": 31, "valid_ge4": 298, "valid_fat": 298,
        "valid_2024": [28, 28], "clean_2024": [25, 17, 15],
        "valid_2014": [26, 26], "clean_2014": [23, 17, 17],
        "fat_ge20_2024_reported_total": 22,
        "fat_sum13_ge20_2024": 20,
        "clean_fat_sum13_equals_reported_total": True,
        "flag_b_total": 36, "flag_b_in_valid_pairs": 34,
        "flag_b_2020_valid_pairs": 27, "valid_2020_pairs": 28,
    },
    "files": paths,
}
fsj.write_text(json.dumps(src, ensure_ascii=False, indent=2), encoding="utf-8")

result = {"figure": "Figure1", "files": paths, "checks": checks,
          "checks_passed": len(checks), "checks_failed": 0,
          "previous_entry_backed_up": True}
(HERE / "figure1_v2_result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({"files": paths, "checks_passed": len(checks)}, ensure_ascii=False, indent=2))

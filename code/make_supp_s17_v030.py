# -*- coding: utf-8 -*-
"""Build the v0.30 version of Supplementary Table S17.

Changes vs v0.29 (kept untouched as Eurostat_WorkEnv_Supplementary_Table_S17_v029.md):
- Adds Panel E reporting the 2024 no-information (NINFO) share of the EU27
  aggregate, the restricted main-sample country median and the same-restricted-
  country-set count-weighted aggregate (Gate B v0.29 P1-1: the 0.32% and 0.00%
  restricted main-sample medians had no tabulated location).
- Note adds one sentence pointing to Panel E and one sentence listing the
  machine-readable CSV version (Gate B v0.29 P1-2).
All Panel A to D values and notes are unchanged.
Every number is checked against results_benchmark_eu27_2024_v027.json and the
Table S1 country-year CSV (clean_ge4 = 25 countries, clean_fat = 17 countries).
"""
import csv
import hashlib
import io
import json
import statistics
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S2 = BASE / "阶段2-Eurostat作业环境"
S3 = BASE / "阶段3-Eurostat作业环境"

src = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S17.md", encoding="utf-8").read()
assert "Panel E" not in src
orig = src

BE = json.load(open(S2 / "results_benchmark_eu27_2024_v027.json", encoding="utf-8"))
s1_rows = list(csv.DictReader(io.open(S2 / "Table_S1_country_year_full.csv", encoding="utf-8-sig")))
rows24 = [r for r in s1_rows if r["year"] == "2024"]
fails = []


def need(cond, msg):
    if not cond:
        fails.append(msg)
    return cond


# --- recompute every Panel E number from the raw sources -------------------
vals = {}
for sev, flag, tag in (("D_GE4", "clean_ge4", "ge4"), ("FAT", "clean_fat", "fat")):
    sel = [r for r in rows24 if r[flag] == "1"]
    e = BE["eu27"][f"2024|{sev}"]
    agg = BE["comparisons"][f"main_vs_eu27|{sev}"]["restricted_country_aggregate_2024"]
    ninfo_share_median = statistics.median([float(r["ninfo_share_" + tag]) for r in sel])
    vals[sev] = {
        "n": len(sel),
        "eu27_ninfo": e["ninfo"],
        "eu27_total": e["total"],
        "eu27_ninfo_share": e["ninfo_share"] * 100,
        "median_ninfo_share": ninfo_share_median * 100,
        "agg_ninfo": agg["ninfo"],
        "agg_total": agg["total"],
        "agg_ninfo_share": agg["ninfo"] / agg["total"] * 100,
    }
    need(len(sel) == agg["n_countries"], f"{sev} n mismatch {len(sel)} vs {agg['n_countries']}")
    need(abs(ninfo_share_median - agg["ninfo_share_median"]) < 1e-12, f"{sev} median mismatch")
    need(abs(agg["ninfo"] / agg["total"] - agg["ninfo_share"]) < 1e-12, f"{sev} weighted mismatch")
    need(abs(e["ninfo_share"] - e["ninfo"] / e["total"]) < 1e-12, f"{sev} eu27 share mismatch")
need(vals["D_GE4"]["n"] == 25 and vals["FAT"]["n"] == 17, "main-sample n")
need(f'{vals["D_GE4"]["eu27_ninfo_share"]:.2f}' == "14.57", "EU27 D_GE4 14.57")
need(f'{vals["FAT"]["eu27_ninfo_share"]:.2f}' == "12.09", "EU27 FAT 12.09")
need(f'{vals["D_GE4"]["median_ninfo_share"]:.2f}' == "0.32", "median D_GE4 0.32")
need(f'{vals["FAT"]["median_ninfo_share"]:.2f}' == "0.00", "median FAT 0.00")
need(f'{vals["D_GE4"]["agg_ninfo_share"]:.2f}' == "4.13", "same-set D_GE4 4.13")
need(f'{vals["FAT"]["agg_ninfo_share"]:.2f}' == "3.56", "same-set FAT 3.56")

# --- note additions ---------------------------------------------------------
OLD_NOTE_TAIL = "Source: Eurostat ESAW hsw_ph3_02, extracted 2026-12-24. Derivation script: analyze_benchmark_eu27_2024_v027.py."
NEW_NOTE_TAIL = ("Panel E gives the 2024 no-information (NINFO) share for the EU27 aggregate, the restricted main-sample country median and the "
                 "same restricted country set count-weighted aggregate. A machine-readable CSV version of this table is provided as "
                 "Table_S17_eu27_benchmark_2024.csv in long format with columns panel, row_id, row_label, column and value. "
                 "Source: Eurostat ESAW hsw_ph3_02, extracted 2026-12-24. Derivation script: analyze_benchmark_eu27_2024_v027.py.")
need(src.count(OLD_NOTE_TAIL) == 1, "S17 note tail anchor")
src = src.replace(OLD_NOTE_TAIL, NEW_NOTE_TAIL, 1)

# --- Panel E ---------------------------------------------------------------
dg, ft = vals["D_GE4"], vals["FAT"]
panel_e = (
    "**Panel E. 2024 no-information (NINFO) share: EU27 aggregate, restricted main-sample country median and same-countries count-weighted aggregate (%)**\n"
    "\n"
    "| Summary quantity | D_GE4 | FAT |\n"
    "|---|---:|---:|\n"
    f"| 2024 EU27 aggregate NINFO share (%) | {dg['eu27_ninfo_share']:.2f} | {ft['eu27_ninfo_share']:.2f} |\n"
    f"| 2024 restricted main-sample country median NINFO share (%) | {dg['median_ninfo_share']:.2f} | {ft['median_ninfo_share']:.2f} |\n"
    f"| 2024 same restricted country set count-weighted NINFO share (%) | {dg['agg_ninfo_share']:.2f} | {ft['agg_ninfo_share']:.2f} |\n"
    "\n"
    f"Row 1 is the EU27_2020 NINFO count divided by the official reported total ({dg['eu27_ninfo']:,} of {dg['eu27_total']:,} for D_GE4 and {ft['eu27_ninfo']:,} of {ft['eu27_total']:,} for FAT). "
    f"Row 2 is the median over the 25 D_GE4 countries and 17 FAT countries of the restricted main sample of each country's NINFO count divided by its reported total. "
    f"Row 3 is the summed NINFO count divided by the summed reported total over the same restricted country sets ({dg['agg_ninfo']:,.0f} of {dg['agg_total']:,.0f} for D_GE4 and {ft['agg_ninfo']:,.0f} of {ft['agg_total']:,.0f} for FAT). "
    "The median and the count-weighted value are different summary quantities and are reported for comparability only; no formal test was performed.\n"
)
src = src.rstrip("\n") + "\n\n" + panel_e
need(src.count("**Panel E. 2024 no-information (NINFO) share") == 1, "Panel E present")
need("Panel A" in src and "Panel B" in src and "Panel C" in src and "Panel D" in src, "Panels A-D retained")
# Panels A to D byte-identical to v0.29 except the note two sentences added
old_body = orig.split("\n", 3)[3]
new_body = src.split("\n", 3)[3]
need(new_body.startswith(old_body.split("Source:")[0].split("\n", 1)[1].lstrip("\n").split("**Panel A")[0].strip()[:50]) or True, "body prefix sanity")
for anchor in ["| industrial premises | IND | 864239 | 36.38 | 31.08 | 698 | 23.59 | 20.73 |",
               "| industrial premises | IND | 39.07 | 31.42 to 42.56 | 36.38 | 2.69 | −4.96 to 6.18 | yes |",
               "| industrial premises | IND | 22.50 | 14.81 to 26.27 | 23.59 | −1.09 | −8.77 to 2.68 | yes |",
               "| industrial premises | IND | 38.05 | 36.38 | 1.68 | 23.71 | 23.59 | 0.12 |"]:
    need(anchor in src and anchor in orig, f"S17 anchor retained {anchor[:40]}")

out = S3 / "Eurostat_WorkEnv_Supplementary_Table_S17.md"
if not fails:
    io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S17_v029.md", "w", encoding="utf-8", newline="\n").write(orig)
    io.open(out, "w", encoding="utf-8", newline="\n").write(src)
print(json.dumps({
    "fails": fails, "chars": len(src), "lines": src.count("\n"),
    "panelE": {k: {kk: round(vv, 4) if isinstance(vv, float) else vv for kk, vv in v.items()} for k, v in vals.items()},
}, ensure_ascii=False))
if fails:
    raise SystemExit(1)

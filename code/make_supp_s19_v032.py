# -*- coding: utf-8 -*-
"""Gate B v0.31 P2-3: add a column-definition panel to Table S19 markdown.

Outputs (stage 3):
- Table_S19_sample_membership_country_year.csv (341 rows x 11 columns)
- Eurostat_WorkEnv_Supplementary_Table_S19.md (documentation, year-level counts
  and panel country lists, plus Panel D column definitions mapped to Section 2.2)

Every flag is copied or derived from the stage 2 country-year table
Table_S1_country_year_full.csv (valid_ge4, valid_fat, clean_ge4, clean_fat,
complete_pair) so the membership file and Table S1 cannot disagree. All counts
are asserted against the manuscript numbers in Sections 2.2 and 3.1 and Table 1.
"""
import csv
import hashlib
import io
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S2 = BASE / "阶段2-Eurostat作业环境"
S3 = BASE / "阶段3-Eurostat作业环境"

COUNTRY = {
    "AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CH": "Switzerland",
    "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany", "DK": "Denmark",
    "EE": "Estonia", "EL": "Greece", "ES": "Spain", "FI": "Finland",
    "FR": "France", "HR": "Croatia", "HU": "Hungary", "IE": "Ireland",
    "IS": "Iceland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg",
    "LV": "Latvia", "MT": "Malta", "NL": "Netherlands", "NO": "Norway",
    "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SE": "Sweden",
    "SI": "Slovenia", "SK": "Slovakia", "UK": "United Kingdom",
}

fails = []


def need(cond, msg):
    if not cond:
        fails.append(msg)
    return cond


src = S2 / "Table_S1_country_year_full.csv"
h = hashlib.sha256(src.read_bytes()).hexdigest()
need(h.startswith("4c49bbca961f53a7"), f"Table S1 sha256 {h[:16]}")
rows = list(csv.DictReader(io.open(src, encoding="utf-8-sig")))
need(len(rows) == 341, f"Table S1 rows {len(rows)}")
need(sorted(set(r["geo"] for r in rows)) == sorted(COUNTRY), "31 country codes")
by = {(r["geo"], r["year"]): r for r in rows}
geos = sorted(COUNTRY)
years = sorted(set(r["year"] for r in rows))
need(years == [str(y) for y in range(2014, 2025)], f"years {years}")

# country-level panel membership (identical flags in every year row of a country)
fixed25 = {g for g in geos if by[(g, "2014")]["valid_ge4"] == "1" and by[(g, "2024")]["valid_ge4"] == "1"}
need(len(fixed25) == 25, f"fixed panel {len(fixed25)}")
for g in geos:
    need(all(by[(g, y)]["valid_ge4"] == by[(g, y)]["valid_fat"] for y in years), f"valid flag differs by severity {g}")
    need(all((by[(g, y)]["valid_fat"] == "1") == (by[(g, y)]["valid_ge4"] == "1") for y in years), f"valid alignment {g}")
need({g for g in geos if by[(g, "2014")]["valid_fat"] == "1" and by[(g, "2024")]["valid_fat"] == "1"} == fixed25,
     "fixed panel identical across severities")
panel_ge4 = {g for g in geos if by[(g, "2014")]["clean_ge4"] == "1" and by[(g, "2024")]["clean_ge4"] == "1"}
panel_fat = {g for g in geos if by[(g, "2014")]["clean_fat"] == "1" and by[(g, "2024")]["clean_fat"] == "1"}
need(len(panel_ge4) == 22, f"restricted change panel D_GE4 {len(panel_ge4)}")
need(len(panel_fat) == 13, f"restricted change panel FAT {len(panel_fat)}")
need(panel_ge4 <= fixed25 and panel_fat <= fixed25, "change panels inside fixed panel")

OUT_COLS = [
    "geo", "country", "year",
    "full_valid_dge4", "full_valid_fat",
    "restricted_main_dge4", "restricted_main_fat",
    "complete_pair",
    "fixed_panel_25", "restricted_change_panel_dge4", "restricted_change_panel_fat",
]


def as01(x):
    need(x in ("0", "1"), f"flag value {x!r}")
    return x


out = []
for r in rows:
    g, y = r["geo"], r["year"]
    cp = "1" if (r["clean_ge4"] == "1" and r["clean_fat"] == "1") else "0"
    need(cp == as01(r["complete_pair"]), f"complete_pair mismatch {g} {y}")
    out.append({
        "geo": g, "country": COUNTRY[g], "year": y,
        "full_valid_dge4": as01(r["valid_ge4"]),
        "full_valid_fat": as01(r["valid_fat"]),
        "restricted_main_dge4": as01(r["clean_ge4"]),
        "restricted_main_fat": as01(r["clean_fat"]),
        "complete_pair": cp,
        "fixed_panel_25": "1" if g in fixed25 else "0",
        "restricted_change_panel_dge4": "1" if g in panel_ge4 else "0",
        "restricted_change_panel_fat": "1" if g in panel_fat else "0",
    })

out.sort(key=lambda d: (d["geo"], d["year"]))
need(len(out) == 341, "output rows")

# expected totals across all years (from Table S1 flag counts)
tot = {c: sum(int(d[c]) for d in out) for c in OUT_COLS[3:]}
need(tot["full_valid_dge4"] == 298 and tot["full_valid_fat"] == 298, f"valid totals {tot}")
need(tot["restricted_main_dge4"] == 266, f"restricted D_GE4 total {tot['restricted_main_dge4']}")
need(tot["restricted_main_fat"] == 191, f"restricted FAT total {tot['restricted_main_fat']}")
need(tot["complete_pair"] == 185, f"complete pair total {tot['complete_pair']}")

by_year = {}
for y in years:
    sel = [d for d in out if d["year"] == y]
    by_year[y] = {
        "full_valid_dge4": sum(int(d["full_valid_dge4"]) for d in sel),
        "restricted_main_dge4": sum(int(d["restricted_main_dge4"]) for d in sel),
        "full_valid_fat": sum(int(d["full_valid_fat"]) for d in sel),
        "restricted_main_fat": sum(int(d["restricted_main_fat"]) for d in sel),
        "complete_pair": sum(int(d["complete_pair"]) for d in sel),
    }
need(by_year["2024"] == {"full_valid_dge4": 28, "restricted_main_dge4": 25, "full_valid_fat": 28,
                         "restricted_main_fat": 17, "complete_pair": 15}, f"2024 counts {by_year['2024']}")
need(by_year["2014"] == {"full_valid_dge4": 26, "restricted_main_dge4": 23, "full_valid_fat": 26,
                         "restricted_main_fat": 17, "complete_pair": 17}, f"2014 counts {by_year['2014']}")
need(by_year["2020"]["full_valid_dge4"] == 28 and by_year["2020"]["full_valid_fat"] == 28, "2020 valid 28")

csv_path = S3 / "Table_S19_sample_membership_country_year.csv"
with io.open(csv_path, "w", encoding="utf-8", newline="") as fo:
    w = csv.DictWriter(fo, fieldnames=OUT_COLS, lineterminator="\n")
    w.writeheader()
    w.writerows(out)
need(csv_path.stat().st_size > 10000, f"S19 csv bytes {csv_path.stat().st_size}")

# readback
back = list(csv.DictReader(io.open(csv_path, encoding="utf-8")))
need(len(back) == 341 and list(back[0].keys()) == OUT_COLS, "S19 readback shape")
need(all(d["geo"] in COUNTRY for d in back), "S19 readback geo")
h19 = hashlib.sha256(csv_path.read_bytes()).hexdigest()

# ------------------------------------------------------------------ markdown doc
def lst(s):
    return ", ".join(sorted(s))


md = []
md.append("# Supplementary Table S19. Country-year sample membership flags, Eurostat ESAW hsw_ph3_02, 31 countries, 2014–2024")
md.append("")
md.append("**Note.** The machine-readable version of this table is Table_S19_sample_membership_country_year.csv, with one row per "
          "country-year (341 rows) and columns geo, country, year, full_valid_dge4, full_valid_fat, restricted_main_dge4, "
          "restricted_main_fat, complete_pair, fixed_panel_25, restricted_change_panel_dge4 and restricted_change_panel_fat. "
          "All flags are 1 (included) or 0 (not included). The flags valid_ge4, valid_fat, clean_ge4, clean_fat and complete_pair "
          "were copied from the country-year table Table_S1_country_year_full.csv (same source, Eurostat ESAW hsw_ph3_02, extracted "
          "2026-12-24). The full valid sample comprises valid country-years with a reported total greater than zero and a 13-category "
          "sum greater than zero (Table S1 flags valid_ge4 and valid_fat). The restricted main sample comprises valid country-years with "
          "a no-information share of at most 20% and, for fatal accidents, a fatal 13-category sum of at least 20 (Table S1 flags clean_ge4 "
          "and clean_fat). Complete pairs are country-years in which both severity categories met the restricted main-sample criteria "
          "(clean_ge4 = 1 and clean_fat = 1). fixed_panel_25 marks the 25 countries valid for both severity categories in both 2014 and "
          "2024. restricted_change_panel_dge4 marks the 22 countries meeting clean_ge4 in both 2014 and 2024 and "
          "restricted_change_panel_fat marks the 13 countries meeting clean_fat in both 2014 and 2024; these country panels define the "
          "primary 2014 to 2024 change analysis in Section 2.2. Derivation script: make_supp_s19_v032.py. Source table sha256 "
          f"prefix: {h[:16]}.")
md.append("")
md.append("**Panel A. Sample sizes by year (counts of country-years with flag = 1)**")
md.append("")
md.append("| Year | Full valid D_GE4 | Restricted main D_GE4 | Full valid FAT | Restricted main FAT | Complete pairs |")
md.append("|---|---:|---:|---:|---:|---:|")
for y in years:
    d = by_year[y]
    md.append(f"| {y} | {d['full_valid_dge4']} | {d['restricted_main_dge4']} | {d['full_valid_fat']} | "
              f"{d['restricted_main_fat']} | {d['complete_pair']} |")
md.append("")
md.append("**Panel B. Totals across all 341 country-years and country panels**")
md.append("")
md.append("| Flag | Country-years with flag = 1 |")
md.append("|---|---:|")
flag_desc = [
    ("full_valid_dge4", "full valid sample, D_GE4"),
    ("full_valid_fat", "full valid sample, FAT"),
    ("restricted_main_dge4", "restricted main sample, D_GE4"),
    ("restricted_main_fat", "restricted main sample, FAT"),
    ("complete_pair", "complete pairs"),
    ("fixed_panel_25", "country-level panel flag, countries valid in both 2014 and 2024, repeated in all 11 year rows"),
    ("restricted_change_panel_dge4", "country-level panel flag, countries meeting clean_ge4 in both 2014 and 2024, repeated in all 11 year rows"),
    ("restricted_change_panel_fat", "country-level panel flag, countries meeting clean_fat in both 2014 and 2024, repeated in all 11 year rows"),
]
for c, label in flag_desc:
    md.append(f"| {c} ({label}) | {tot[c]} |")
md.append("")
md.append("**Panel C. Country panels**")
md.append("")
md.append(f"Countries valid in both 2014 and 2024 (n = 25): {lst(fixed25)}.")
md.append("")
md.append(f"Countries meeting clean_ge4 in both 2014 and 2024, restricted change panel for D_GE4 (n = 22): {lst(panel_ge4)}.")
md.append("")
md.append(f"Countries meeting clean_fat in both 2014 and 2024, restricted change panel for FAT (n = 13): {lst(panel_fat)}.")
md.append("")
md.append("**Panel D. Column definitions and correspondence with Section 2.2**")
md.append("")
md.append("| Column | Definition | Section 2.2 term |")
md.append("|---|---|---|")
col_defs = [
    ("geo", "Eurostat country code (31 countries)", "country"),
    ("country", "Country name", "country"),
    ("year", "Calendar year, 2014 to 2024", "year"),
    ("full_valid_dge4", "1 if the country-year is in the full valid sample for D_GE4 (Table S1 flag valid_ge4)", "full valid sample"),
    ("full_valid_fat", "1 if the country-year is in the full valid sample for FAT (Table S1 flag valid_fat)", "full valid sample"),
    ("restricted_main_dge4", "1 if the country-year is in the restricted main sample for D_GE4 (Table S1 flag clean_ge4)", "restricted main sample"),
    ("restricted_main_fat", "1 if the country-year is in the restricted main sample for FAT (Table S1 flag clean_fat)", "restricted main sample"),
    ("complete_pair", "1 if clean_ge4 = 1 and clean_fat = 1", "complete pairs"),
    ("fixed_panel_25", "1 for the 25 countries valid for both severity categories in both 2014 and 2024 (repeated in all year rows)", "fixed panel of the 25 countries"),
    ("restricted_change_panel_dge4", "1 for the 22 countries meeting clean_ge4 in both 2014 and 2024 (repeated in all year rows)", "restricted complete-report paired panel (D_GE4)"),
    ("restricted_change_panel_fat", "1 for the 13 countries meeting clean_fat in both 2014 and 2024 (repeated in all year rows)", "restricted complete-report paired panel (FAT)"),
]
for c_, d_, t_ in col_defs:
    md.append(f"| {c_} | {d_} | {t_} |")
md.append("")
md.append("The country-year flags in Table_S19_sample_membership_country_year.csv are the same flags from which the 2024 sample "
          "counts in Table 1 (25 restricted main-sample countries for D_GE4, 17 for FAT and 15 complete pairs) and the 2014 counts "
          "(23, 17 and 17) are derived.")
md.append("")
md_text = "\n".join(md) + "\n"
S3.joinpath("Eurostat_WorkEnv_Supplementary_Table_S19.md").write_text(md_text, encoding="utf-8", newline="\n")
need(len(md_text) > 3000, "S19 md length")

res = {
    "fails": fails,
    "csv": str(csv_path),
    "csv_bytes": csv_path.stat().st_size,
    "csv_rows": len(out),
    "csv_sha256_16": h19[:16],
    "md_bytes": len(md_text.encode("utf-8")),
    "totals": tot,
    "by_year_2024": by_year["2024"],
    "by_year_2014": by_year["2014"],
    "fixed_panel_25": sorted(fixed25),
    "panel_ge4": sorted(panel_ge4),
    "panel_fat": sorted(panel_fat),
}
(S3 / "make_supp_s19_v032_result.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in res.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(fails), fails)
if fails:
    raise SystemExit(1)

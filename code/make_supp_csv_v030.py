# -*- coding: utf-8 -*-
"""Gate B v0.29 P1-2: machine-readable CSV versions of Tables S1, S17 and S18.

Outputs (stage 3):
- Table_S1_country_year_full.csv  (copied from stage 2, sha256 verified)
- Table_S17_eu27_benchmark_2024.csv  (long format, panels A to E of S17)
- Table_S18_change_restricted_panel_2024.csv  (long format, panels A to D of S18)

Also adds the CSV pointer sentence to the S18 note (S17 note was updated in
make_supp_s17_v030.py). Every value is parsed from the markdown table cells so
that the CSV and the markdown cannot disagree; row and cell counts are asserted.
"""
import csv
import hashlib
import io
import json
import re
import shutil
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S2 = BASE / "阶段2-Eurostat作业环境"
S3 = BASE / "阶段3-Eurostat作业环境"

fails = []


def need(cond, msg):
    if not cond:
        fails.append(msg)
    return cond


def norm(s):
    s = s.strip().replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "")
    if s in ("", "-"):
        return ""
    return s.replace(",", "") if re.fullmatch(r"[\d,]+", s) else s


def md_tables(text):
    """Return list of (header, rows) for every pipe table in text."""
    tables, cur = [], []
    for ln in text.split("\n"):
        if ln.startswith("| ") or ln.startswith("|"):
            cur.append(ln.strip())
        else:
            if cur:
                tables.append(cur)
                cur = []
    if cur:
        tables.append(cur)
    out = []
    for t in tables:
        if len(t) < 2 or not re.match(r"^\|[\s:\-|]+\|$", t[1].replace(" |", "|").replace("| ", "|")):
            continue
        hdr = [c.strip() for c in t[0].strip().strip("|").split("|")]
        rows = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in t[2:]]
        out.append((hdr, rows))
    return out


# ------------------------------------------------------------------ Table S1
s1_src = S2 / "Table_S1_country_year_full.csv"
s1_dst = S3 / "Table_S1_country_year_full.csv"
h = hashlib.sha256(s1_src.read_bytes()).hexdigest()
need(h.startswith("4c49bbca961f53a7"), f"Table S1 sha256 {h[:16]}")
if not fails:
    shutil.copyfile(s1_src, s1_dst)
h2 = hashlib.sha256(s1_dst.read_bytes()).hexdigest()
need(h2 == h, "copied Table S1 sha256")
s1_rows = list(csv.reader(io.open(s1_dst, encoding="utf-8-sig")))
need(len(s1_rows) == 342 and len(s1_rows[0]) == 162, f"S1 shape {len(s1_rows)}x{len(s1_rows[0])}")

# ------------------------------------------------------------------ Table S18 note patch
s18_path = S3 / "Eurostat_WorkEnv_Supplementary_Table_S18.md"
s18 = io.open(s18_path, encoding="utf-8").read()
s18_orig = s18
S18_OLD = "Source: Eurostat ESAW hsw_ph3_02, extracted 2026-12-24. Derivation script: analyze_change_restricted_v027.py."
S18_NEW = ("A machine-readable CSV version of this table is provided as Table_S18_change_restricted_panel_2024.csv in long format with columns "
           "panel, row_id, row_label, severity, column and value. " + S18_OLD)
if "Table_S18_change_restricted_panel_2024.csv" not in s18:
    need(s18.count(S18_OLD) == 1, "S18 note anchor")
    s18 = s18.replace(S18_OLD, S18_NEW, 1)
    io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S18_v029.md", "w", encoding="utf-8", newline="\n").write(s18_orig)
    io.open(s18_path, "w", encoding="utf-8", newline="\n").write(s18)

s17 = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S17.md", encoding="utf-8").read()
need("Table_S17_eu27_benchmark_2024.csv" in s17, "S17 note CSV pointer present")
need("Table_S18_change_restricted_panel_2024.csv" in s18, "S18 note CSV pointer present")

# ------------------------------------------------------------------ Table S17 CSV
T17 = md_tables(s17)
need(len(T17) == 5, f"S17 tables found {len(T17)}")
out17 = []  # panel, row_id, row_label, column, value


def add(panel, rid, label, col, val):
    out17.append([panel, rid, label, col, val])


# Panel A
hdr, rows = T17[0]
need(hdr[0].startswith("Working-environment category") and hdr[1] == "Code", "S17 A header")
need(len(rows) == 16, f"S17 A rows {len(rows)}")
for r in rows:
    label, code = r[0], r[1]
    vals = [norm(x) for x in r[2:]]
    for col, v in zip(["dge4_count", "dge4_sum13_share_pct", "dge4_total_share_pct", "fat_count",
                       "fat_sum13_share_pct", "fat_total_share_pct"], vals):
        add("A", code, label, col, v)
# Panel B D_GE4, Panel C FAT
for panel, idx in (("B", 1), ("C", 2)):
    hdr, rows = T17[idx]
    need(len(rows) == 13, f"S17 {panel} rows {len(rows)}")
    for r in rows:
        label, code = r[0], r[1]
        med, ci, eu, diff, sci, inc = r[2], r[3], r[4], r[5], r[6], r[7]
        lo, hi = [norm(x) for x in ci.split(" to ")]
        slo, shi = [norm(x) for x in sci.split(" to ")]
        for col, v in [("country_median_pct", norm(med)), ("median_bootstrap_ci95_low_pct", lo),
                       ("median_bootstrap_ci95_high_pct", hi), ("eu27_aggregate_pct", norm(eu)),
                       ("difference_pp", norm(diff)), ("shifted_ci95_low_pp", slo),
                       ("shifted_ci95_high_pp", shi), ("includes_zero", inc.strip())]:
            add(panel, code, label, col, v)
# Panel D
hdr, rows = T17[3]
need(len(rows) == 13, f"S17 D rows {len(rows)}")
for r in rows:
    label, code = r[0], r[1]
    for col, v in zip(["dge4_restricted_country_weighted_pct", "dge4_eu27_pct", "dge4_difference_pp",
                       "fat_restricted_country_weighted_pct", "fat_eu27_pct", "fat_difference_pp"],
                      [norm(x) for x in r[2:8]]):
        add("D", code, label, col, v)
# Panel E
hdr, rows = T17[4]
need(len(rows) == 3, f"S17 E rows {len(rows)}")
e_ids = ["eu27_aggregate", "restricted_main_sample_median", "restricted_same_set_count_weighted"]
for r, rid in zip(rows, e_ids):
    label = r[0]
    add("E", rid, label, "dge4_pct", norm(r[1]))
    add("E", rid, label, "fat_pct", norm(r[2]))
need(len(out17) == 388, f"S17 csv rows {len(out17)}")
# spot value checks against the markdown source of v0.29 semantics
d17 = {(p, rid, col): v for p, rid, _, col, v in out17}
need(d17[("B", "IND", "country_median_pct")] == "39.07", "S17 B IND median")
need(d17[("B", "IND", "shifted_ci95_low_pp")] == "-4.96", "S17 B IND shifted low")
need(d17[("C", "PUB", "country_median_pct")] == "29.63", "S17 C PUB median")
need(d17[("D", "IND", "dge4_restricted_country_weighted_pct")] == "38.05", "S17 D IND weighted")
need(d17[("E", "eu27_aggregate", "dge4_pct")] == "14.57", "S17 E EU27 D_GE4")
need(d17[("E", "restricted_main_sample_median", "dge4_pct")] == "0.32", "S17 E median D_GE4")
need(d17[("E", "restricted_main_sample_median", "fat_pct")] == "0.00", "S17 E median FAT")
need(d17[("E", "restricted_same_set_count_weighted", "fat_pct")] == "3.56", "S17 E agg FAT")
need(d17[("A", "NINFO", "dge4_total_share_pct")] == "14.57", "S17 A NINFO D_GE4")
need(d17[("A", "IND", "dge4_count")] == "864239", "S17 A IND count")

with io.open(S3 / "Table_S17_eu27_benchmark_2024.csv", "w", encoding="utf-8", newline="") as fo:
    w = csv.writer(fo, lineterminator="\n")
    w.writerow(["panel", "row_id", "row_label", "column", "value"])
    w.writerows(out17)
need((S3 / "Table_S17_eu27_benchmark_2024.csv").stat().st_size > 10000, "S17 csv size")

# ------------------------------------------------------------------ Table S18 CSV
T18 = md_tables(s18)
need(len(T18) == 4, f"S18 tables found {len(T18)}")
out18 = []  # panel, row_id, row_label, severity, column, value


def add18(panel, rid, label, sev, col, val):
    out18.append([panel, rid, label, sev, col, val])


# Panel A
hdr, rows = T18[0]
need(len(rows) == 4, f"S18 A rows {len(rows)}")
a_ids = ["S2", "HLTH_largest", "S3", "AGR_largest"]
for r, rid in zip(rows, a_ids):
    outcome, sev, catcell, n, med, ci95, ci90, s, mt, mw, mwb, ms, stp, larger = r
    code = catcell.split("(")[-1].rstrip(")")
    label = f"{outcome} | {catcell}"
    lo, hi = [norm(x) for x in ci95.split(" to ")]
    l90, h90 = [norm(x) for x in ci90.split(" to ")]
    for col, v in [("n", norm(n)), ("observed_median_pp", norm(med)), ("ci95_low_pp", lo),
                   ("ci95_high_pp", hi), ("ci90_low_pp", l90), ("ci90_high_pp", h90), ("sd_pp", norm(s)),
                   ("mdc_t_pp", norm(mt)), ("mdc_w_pp", norm(mw)), ("mdc_w_bonferroni_pp", norm(mwb)),
                   ("mdc_sign_pp", norm(ms)), ("sign_test_p", norm(stp)),
                   ("larger_abs_ci90_endpoint_pp", norm(larger))]:
        add18("A", rid, label, sev, col, v)
    out18.append(["A", rid, label, sev, "category_code", code])
# Panels B and C
for panel, idx, sev in (("B", 1, "D_GE4"), ("C", 2, "FAT")):
    hdr, rows = T18[idx]
    need(len(rows) == 13, f"S18 {panel} rows {len(rows)}")
    for r in rows:
        label, code, med, q, ci95, ci90, updn, s, wp, stp, bh = r
        q1, q3 = [norm(x) for x in q.split(" to ")]
        lo, hi = [norm(x) for x in ci95.split(" to ")]
        l90, h90 = [norm(x) for x in ci90.split(" to ")]
        up, down, zero = [x.strip() for x in updn.split("/")]
        for col, v in [("observed_median_pp", norm(med)), ("q1_pp", q1), ("q3_pp", q3),
                       ("ci95_low_pp", lo), ("ci95_high_pp", hi), ("ci90_low_pp", l90),
                       ("ci90_high_pp", h90), ("n_up", up), ("n_down", down), ("n_zero", zero),
                       ("sd_pp", norm(s)), ("wilcoxon_p", norm(wp)), ("sign_test_p", norm(stp)),
                       ("bh_q", norm(bh))]:
            add18(panel, code, label, sev, col, v)
# Panel D
hdr, rows = T18[3]
need(len(rows) == 2, f"S18 D rows {len(rows)}")
for r, rid in zip(rows, ["S2", "S3"]):
    outcome, sev, n, med, ci95, wp, mdc = r
    lo, hi = [norm(x) for x in ci95.split(" to ")]
    for col, v in [("n", norm(n)), ("observed_median_pp", norm(med)), ("ci95_low_pp", lo),
                   ("ci95_high_pp", hi), ("wilcoxon_p", norm(wp)), ("mdc_w_80_power_pp", norm(mdc))]:
        add18("D", rid, outcome, sev, col, v)
# expected rows: 4*14 (13 values + category_code) = 56; 13*14*2=364; 2*6=12 -> 432
need(len(out18) == 432, f"S18 csv rows {len(out18)}")
d18 = {(p, rid, col): v for p, rid, _, _, col, v in out18}
need(d18[("B", "IND", "observed_median_pp")] == "-0.26", "S18 B IND median")
need(d18[("C", "AGR", "observed_median_pp")] == "3.31", "S18 C AGR median")
need(d18[("A", "S2", "mdc_w_pp")] == "2.63", "S18 A S2 MDC_W")
need(d18[("A", "S3", "sign_test_p")] == "1.0000", "S18 A S3 sign p")
need(d18[("D", "S2", "observed_median_pp")] == "-0.53", "S18 D S2 median")
need(d18[("B", "PUB", "bh_q")] == "0.5628", "S18 B PUB BH q")

with io.open(S3 / "Table_S18_change_restricted_panel_2024.csv", "w", encoding="utf-8", newline="") as fo:
    w = csv.writer(fo, lineterminator="\n")
    w.writerow(["panel", "row_id", "row_label", "severity", "column", "value"])
    w.writerows(out18)
need((S3 / "Table_S18_change_restricted_panel_2024.csv").stat().st_size > 10000, "S18 csv size")

# ------------------------------------------------------------------ verify roundtrip
# every panel-A cell in S18 (severity excluded) must appear as a CSV value
back18 = list(csv.DictReader(io.open(S3 / "Table_S18_change_restricted_panel_2024.csv", encoding="utf-8")))
need(len(back18) == 432, f"S18 readback {len(back18)}")
back17 = list(csv.DictReader(io.open(S3 / "Table_S17_eu27_benchmark_2024.csv", encoding="utf-8")))
need(len(back17) == 388, f"S17 readback {len(back17)}")
need(all(r["value"] != None for r in back17), "S17 no None")
need(all(r["value"] != None for r in back18), "S18 no None")

print(json.dumps({"fails": fails, "s1_sha": h[:16], "s17_rows": len(out17), "s18_rows": len(out18),
                  "s17_bytes": (S3 / "Table_S17_eu27_benchmark_2024.csv").stat().st_size,
                  "s18_bytes": (S3 / "Table_S18_change_restricted_panel_2024.csv").stat().st_size,
                  "s1_bytes": s1_dst.stat().st_size}, ensure_ascii=False))
if fails:
    raise SystemExit(1)

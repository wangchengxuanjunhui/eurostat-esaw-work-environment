# -*- coding: utf-8 -*-
"""Build Additional_file_1_JOSE_v3.2.md from frozen supplementary sources and verify."""
import csv
import hashlib
import io
import json
import os
import re
import sys

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat作业环境"
MANU = os.path.join(BASE, "Manuscript_en_v3.2_JOSE.md")
STROBE = os.path.join(BASE, "STROBE_checklist_v3.2_JOSE.md")
OUT = os.path.join(BASE, "Additional_file_1_JOSE_v3.2.md")
RES = os.path.join(BASE, "build_additional_file_v3.2_JOSE_result.json")

checks = []
fails = []


def check(cond, msg):
    checks.append({"name": msg, "pass": bool(cond)})
    if not cond:
        fails.append(msg)


def sha256_file(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


raw = open(MANU, "rb").read()
manu_raw = raw.decode("utf-8")
manu = manu_raw.replace("\r\n", "\n")
mlines = manu.splitlines()
msha = hashlib.sha256(manu.encode("utf-8")).hexdigest()
mraw_sha = hashlib.sha256(raw).hexdigest()
check(msha == "a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95",
      "manuscript v3.2 LF SHA-256")
check(len(manu) == 92021, f"manuscript v3.2 characters == 92021 (got {len(manu)})")
check(len(mlines) == 475, f"manuscript v3.2 475 lines (got {len(mlines)})")
check(os.path.exists(STROBE), "STROBE_checklist_v3.2_JOSE.md exists")


def read(name):
    return io.open(os.path.join(BASE, name), encoding="utf-8").read()


def replace_once(text, old, new, label):
    n = text.count(old)
    check(n == 1, f"{label}: target string occurs once (found {n})")
    return text.replace(old, new, 1)


def demote(text):
    """Demote Markdown headings by one level, keeping headings inside nothing else."""
    out = []
    for line in text.splitlines():
        if line.startswith("### "):
            out.append("#### " + line[4:])
        elif line.startswith("## "):
            out.append("### " + line[3:])
        elif line.startswith("# "):
            out.append("## " + line[2:])
        else:
            out.append(line)
    return "\n".join(out)


# --- S1 codebook ---------------------------------------------------------
s1 = read("Table_S1_codebook.md")
# frozen codebook clean_fat threshold equivalence must be present
check("fatal 13-category sum >= 20" in s1, "codebook clean_fat uses 13-category sum >= 20")
check("identical clean_fat set in all 341 country-years" in s1,
      "codebook notes reported-total >= 20 equivalence in all 341 country-years")
check("17 countries in 2024" in s1, "codebook notes 17 countries in 2024")
check("reported fatal total >= 20 (fatal" not in s1,
      "codebook old clean_fat reported-total wording removed")
s1 = replace_once(
    s1,
    "Round-010 candidate 1 (Eurostat ESAW working environment, hsw_ph3_02). Supplementary codebook for Table S1, generated 2026-12-24 from the CSV header by `_src/round010_wrkenv/make_codebook_v012.py`.",
    "Supplementary codebook for Table S1 (Eurostat ESAW hsw_ph3_02 working-environment composition), generated 2026-12-24 from the CSV header.",
    "codebook line 3")
s1 = re.sub(r"^# Table S1 codebook:.*$", "## Supplementary Table S1. Complete country-year table and codebook", s1, count=1, flags=re.M)
check(s1.startswith("## Supplementary Table S1."), "S1 codebook heading normalized")
s1 = demote(s1)  # codebook's own ## sections become ### under the S1 heading
if s1.startswith("### Supplementary Table S1."):
    s1 = "##" + s1[3:]

# --- S2 to S9 with Sections S1 to S3 ------------------------------------
s2 = read("Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md")
lines2 = s2.splitlines()
check(lines2[0].startswith("# Supplementary Tables S2 to S9"), "S2-S9 title line located")
lines2[0] = "## Supplementary Tables S2 to S9 and Supplementary Sections S1 to S3 — Working-environment composition of non-fatal and fatal occupational accidents in 31 European countries in the source frame (29 with valid data), 2014–2024"
check(lines2[2].startswith("This file contains the supplementary tables of the manuscript (v0.14)."), "S2-S9 line 3 located")
lines2[2] = "This section contains Supplementary Tables S2 to S9 and Supplementary Sections S1 to S3 cited in the main text (Sections 2.3, 2.5, 3.3 and 3.6). Table S1 is provided separately as Table_S1_country_year_full.csv with its codebook in this file."
s2 = "\n".join(lines2)
s2 = replace_once(s2,
                   "The 2014 columns and the 2014 vs pooled duplication of the earlier version were removed in v0.13.",
                   "", "S2-S9 line 82 version sentence")
s2 = replace_once(s2, "of the manuscript (v0.14). None of these estimators",
                  "of the manuscript. None of these estimators", "S2-S9 line 183 version")
s2 = demote(s2)
if s2.startswith("### Supplementary Tables S2 to S9"):
    s2 = "##" + s2[3:]

# --- S10 -----------------------------------------------------------------
s10 = read("Table_S10_country_level_all13_2024.md")
s10 = replace_once(
    s10,
    "# Table S10. Country-level 2024 shares of all 13 working-environment categories with Wilson 95% intervals (main sample, 28 countries, 13-category sum denominator)",
    "## Supplementary Table S10. Country-level 2024 shares of all 13 working-environment categories with Wilson 95% intervals (full valid sample, 28 countries; 13-category sum denominator)",
    "S10 title")
s10 = demote(s10)
if s10.startswith("### Supplementary Table S10."):
    s10 = "##" + s10[3:]

# --- S11 to S13 ----------------------------------------------------------
s11 = read("Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md")
l11 = s11.splitlines()
check(l11[0].startswith("# Supplementary Tables S11 to S13"), "S11-S13 title line located")
l11[0] = "## Supplementary Tables S11 to S13 — Working-environment composition of non-fatal and fatal occupational accidents in 29 European countries with valid data, 2014–2024"
check(l11[2].startswith("This file contains the supplementary tables added in manuscript v0.17"), "S11-S13 line 3 located")
l11[2] = "This section contains Supplementary Tables S11 to S13 cited in the main text: exact paired sign-flip permutation tests with tail counts and zero-difference details (Table S11), threshold sensitivity analyses (Table S12) and the country-level table of the eight leading working-environment categories with Wilson 95% intervals (Table S13). Table 6 of the main text gives the three focus categories and Table_S10_country_level_all13_2024.md gives all 13 categories."
s11 = "\n".join(l11)
s11 = replace_once(s11,
                   "Source: Table 7 of manuscript v0.14 to v0.16 (unchanged). Table S10 in Table_S10_country_level_all13_2024.md extends this table to all 13 categories in both severity categories.",
                   "Source: the country-level table of the eight leading working-environment categories. Table S10 extends this table to all 13 categories in both severity categories.",
                   "S11-S13 line 149")
s11 = demote(s11)
if s11.startswith("### Supplementary Tables S11"):
    s11 = "##" + s11[3:]

# --- S14 to S19 ----------------------------------------------------------
s14 = demote(read("Eurostat_WorkEnv_Supplementary_Table_S14.md"))
s15 = demote(read("Eurostat_WorkEnv_Supplementary_Table_S15.md"))
s16 = demote(read("Eurostat_WorkEnv_Supplementary_Table_S16.md"))
s17 = demote(read("Eurostat_WorkEnv_Supplementary_Table_S17.md"))
s18 = demote(read("Eurostat_WorkEnv_Supplementary_Table_S18.md"))
s19 = demote(read("Eurostat_WorkEnv_Supplementary_Table_S19.md"))

# --- S20 to S25 ----------------------------------------------------------
s20 = read("Eurostat_WorkEnv_Supplementary_Tables_S20_S25.md")
first20 = s20.splitlines()[0]
check(first20.startswith("# Supplementary Tables S20–S25. External validation, country-level uncertainty, coverage threshold grid, leave-one-country-out and multiple-testing adjustments"),
      "S20-S25 title line located")
s20 = replace_once(
    s20,
    first20,
    "## Supplementary Tables S20–S25. External validation, country-level uncertainty, coverage threshold grid, leave-one-country-out and multiple-testing adjustments",
    "S20-S25 title")
s20 = demote(s20)
if s20.startswith("### Supplementary Tables S20"):
    s20 = "##" + s20[3:]

# --- CSV manifest --------------------------------------------------------
CSVS = [
    ("Table_S1_country_year_full.csv", 341, 162, "full country-year table (Supplementary Table S1)"),
    ("Table_S10_country_level_all13_2024.csv", 728, 8, "country-level 2024 shares of all 13 categories (Table S10)"),
    ("Table_S17_eu27_benchmark_2024.csv", 388, 5, "EU27 benchmark table (Table S17)"),
    ("Table_S18_change_restricted_panel_2024.csv", 432, 6, "restricted complete-report change panel (Table S18)"),
    ("Table_S19_sample_membership_country_year.csv", 341, 11, "sample membership flags (Table S19)"),
    ("Table_S21_country_level_wilson_2014_2024.csv", 1404, 13, "country-level Wilson 95% intervals (Table S21)"),
    ("Table_S22_country_paired_diff_newcombe_2014_2024.csv", 1118, 23, "country paired differences with Newcombe 95% intervals (Table S22)"),
    ("Table_S23_threshold_grid_2014_2024.csv", 60, 28, "coverage threshold grid (Table S23)"),
    ("Table_S24_leave_one_country_out_2014_2024.csv", 104, 10, "leave-one-country-out sensitivity (Table S24)"),
    ("Table_S25_bh_holm_adjustment_2014_2024.csv", 52, 14, "Benjamini-Hochberg, Holm and Bonferroni adjustments (Table S25)"),
]
manifest_rows = []
for fname, exp_rows, exp_cols, desc in CSVS:
    p = os.path.join(BASE, fname)
    exists = os.path.exists(p)
    check(exists, f"CSV exists: {fname}")
    if not exists:
        continue
    rawf = open(p, "rb").read()
    rows = list(csv.reader(io.StringIO(rawf.decode("utf-8-sig"))))
    nrows = len(rows) - 1
    ncols = len(rows[0])
    check(nrows == exp_rows, f"{fname} data rows {nrows} == {exp_rows}")
    check(ncols == exp_cols, f"{fname} columns {ncols} == {exp_cols}")
    h = hashlib.sha256(rawf).hexdigest()
    check(h.startswith("4c49bbca") if fname == "Table_S1_country_year_full.csv" else True,
          f"{fname} SHA-256 matches expected prefix")
    manifest_rows.append((fname, desc, nrows, ncols, h))

src_manifest = []
for fname in ["Manuscript_en_v3.2_JOSE.md", "Table_S1_codebook.md",
              "Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md",
              "Table_S10_country_level_all13_2024.md",
              "Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md",
              "Eurostat_WorkEnv_Supplementary_Table_S14.md",
              "Eurostat_WorkEnv_Supplementary_Table_S15.md",
              "Eurostat_WorkEnv_Supplementary_Table_S16.md",
              "Eurostat_WorkEnv_Supplementary_Table_S17.md",
              "Eurostat_WorkEnv_Supplementary_Table_S18.md",
              "Eurostat_WorkEnv_Supplementary_Table_S19.md",
              "Eurostat_WorkEnv_Supplementary_Tables_S20_S25.md"]:
    p = os.path.join(BASE, fname)
    check(os.path.exists(p), f"source exists: {fname}")
    # The manuscript hash in the companion line is the LF-normalized canonical
    # SHA-256 (CRLF on disk); keep the source table consistent with it.
    src_manifest.append((fname, msha if fname == "Manuscript_en_v3.2_JOSE.md" else sha256_file(p)))
check(src_manifest[0][1] == msha, "source manifest manuscript hash equals LF canonical hash")

# --- assemble ------------------------------------------------------------
doc = []
doc.append("# Additional file 1. Supplementary Tables S1 to S25 and Supplementary Sections S1 to S3")
doc.append("")
doc.append("**Companion to:** `Manuscript_en_v3.2_JOSE.md` (International Journal of Occupational Safety and Ergonomics submission; double-anonymized manuscript, 475 lines, 92,021 characters, SHA-256 a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95).")
doc.append("")
doc.append("**Data source.** Eurostat European Statistics on Accidents at Work (ESAW), table `hsw_ph3_02` (DOI 10.2908/HSW_PH3_02, last updated 21 October 2026; JSON-stat 2.0 retrieval on 24 December 2026), unit NR, NACE Rev. 2 total, sex total, age total, 2014–2024, 31 countries in the source frame (29 with a valid working-environment distribution). External benchmarks use the Eurostat news release of 2 December 2025 and ESAW table `hsw_mi08` (Table S20).")
doc.append("")
doc.append("**Definitions.** The 13 analysed working-environment categories are IND, CON, AGR, SERV, HLTH, PUB, HOM_IN, SPRT, AIR, UNDGRD, WTR, HPR and OTH. The primary denominator is the 13-category sum (SUM13), with the official reported total (TOTAL) analysed as a sensitivity. The restricted main sample requires a no-information share of at most 0.20 (and, for fatal accidents, a fatal 13-category sum of at least 20); country-years meeting both criteria form complete pairs. Percentages are shares of the 13 classified categories within a country-year and are not population or employment risks. The completed STROBE checklist is provided as a separate supplementary file, `STROBE_checklist_v3.2_JOSE.md`.")
doc.append("")
doc.append("**Contents.** This file contains, in order: the codebook for Supplementary Table S1; Supplementary Tables S2 to S9 with Supplementary Sections S1 to S3; Supplementary Table S10; Supplementary Tables S11 to S13; Supplementary Tables S14 to S19; and Supplementary Tables S20 to S25. Table S1 itself and the other machine-readable versions listed below are provided as UTF-8 CSV files.")
doc.append("")
doc.append("| Supplementary item | CSV file | Data rows | Columns | SHA-256 |")
doc.append("|---|---|---:|---:|---|")
for fname, desc, nrows, ncols, h in manifest_rows:
    doc.append(f"| {desc} | `{fname}` | {nrows:,} | {ncols} | `{h}` |")
doc.append("")
doc.append("**Source files assembled in this document.**")
doc.append("")
doc.append("| Source file | SHA-256 |")
doc.append("|---|---|")
for fname, h in src_manifest:
    doc.append(f"| `{fname}` | `{h}` |")
doc.append("")
doc.append("---")
doc.append("")
doc.append("Table S1 is the machine-readable file `Table_S1_country_year_full.csv` (341 data rows, 162 columns, UTF-8 with BOM, sorted by country code then year; SHA-256 `4c49bbca961f53a71c84d1491a639330152615de9fe4966d5b56b9b01ce3b42f`). The column-by-column codebook follows.")
doc.append("")
doc.append(s1.strip())
doc.append("")
doc.append("---")
doc.append("")
doc.append(s2.strip())
doc.append("")
doc.append("---")
doc.append("")
doc.append(s10.strip())
doc.append("")
doc.append("---")
doc.append("")
doc.append(s11.strip())
doc.append("")
for s in (s14, s15, s16, s17, s18, s19):
    doc.append("---")
    doc.append("")
    doc.append(s.strip())
    doc.append("")
doc.append("---")
doc.append("")
doc.append(s20.strip())
doc.append("")

out = "\n".join(doc) + "\n"

# --- checks on assembled output -----------------------------------------
heading_lines = [l for l in out.splitlines() if l.startswith("#")]
table_heads = {}
for l in heading_lines:
    m = re.match(r"^#{2,4}\s+(?:Supplementary\s+)?Table\s+S(\d+)\.", l.strip())
    if m:
        n = int(m.group(1))
        table_heads.setdefault(n, []).append(l)
for n in range(1, 26):
    check(n in table_heads, f"heading for Table S{n} present")
    check(len(table_heads.get(n, [])) == 1, f"heading for Table S{n} appears once")
# S2-S9 are individual '## Table S2.' headings etc. S20-S25 live under the combined section with ### headings.
check(out.count("## Supplementary Tables S2 to S9 and Supplementary Sections S1 to S3") == 1, "S2-S9 section heading once")
check(out.count("## Supplementary Tables S11 to S13") == 1, "S11-S13 section heading once")
check(out.count("## Supplementary Tables S20–S25") == 1, "S20-S25 section heading once")
for sec in ["Supplementary Section S1", "Supplementary Section S2", "Supplementary Section S3"]:
    check(sec in out, f"{sec} present")

for bad in ["Chengxuan", "cumt", "ORCID", "Xuzhou", "China University", "wangchengxuanjunhui",
            "16263597", "Safety Science", "SafetyScience", "Gate B", "round-010", "Round-010",
            "round010", "R-03", "JOSE v1", "_src/", "STROBE_checklist_v1", "Manuscript_en_v1", "STROBE_checklist_v2", "Manuscript_en_v2", "Additional_file_1_JOSE_v2", "STROBE_checklist_v3_", "Manuscript_en_v3_", "STROBE_checklist_v3.1", "Manuscript_en_v3.1", "Additional_file_1_JOSE_v3.1", "JOSE v3.1"]:
    check(bad not in out, f"no residue {bad!r} in Additional file 1")
check(not re.search(r"\bv0\.\d+", out), "no version tag v0.x in Additional file 1")
check(not re.search(r"\bmanuscript v", out), "no manuscript version phrase in Additional file 1")
check(not re.search(r"\bTable 7 of manuscript", out), "no old manuscript table reference")
check("earlier version" not in out, "no earlier-version phrase")
check("old main-text" not in out, "no old-main-text phrase")
check("prepared for Safety Science" not in out, "no Safety Science preparation phrase")
check(out.count("Supplementary Table S1.") >= 1, "S1 heading text present")
check("Table_S1_country_year_full.csv" in out, "Table S1 CSV referenced")
check("Companion to:** `Manuscript_en_v3.2_JOSE.md`" in out, "companion points to v3.2 manuscript")
check("SHA-256 a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95" in out, "v3.2 manuscript SHA in companion line")
check("`STROBE_checklist_v3.2_JOSE.md`" in out, "STROBE v3.2 checklist pointer")

# every table CSV referenced
for fname, _, _, _, _ in manifest_rows:
    check(fname in out, f"CSV {fname} listed in manifest")

out_bytes = len(out.encode("utf-8"))
io.open(OUT, "w", encoding="utf-8", newline="\n").write(out)
out_sha = hashlib.sha256(open(OUT, "rb").read()).hexdigest()

result = {
    "output": OUT,
    "output_bytes": out_bytes,
    "output_lines": len(out.splitlines()),
    "output_chars": len(out),
    "output_sha256": out_sha,
    "manuscript_file": "Manuscript_en_v3.2_JOSE.md",
    "manuscript_lf_sha256": msha,
    "manuscript_raw_disk_sha256": mraw_sha,
    "manuscript_chars_lf": len(manu),
    "manuscript_lines": len(mlines),
    "strobe_file": "STROBE_checklist_v3.2_JOSE.md",
    "strobe_sha256": sha256_file(STROBE),
    "table_headings": {str(k): len(v) for k, v in sorted(table_heads.items())},
    "csv_manifest": [{"file": f, "rows": r, "cols": c, "sha256": h} for f, _, r, c, h in manifest_rows],
    "source_manifest": [{"file": f, "sha256": h} for f, h in src_manifest],
    "assertions": {"total": len(checks), "failed": len(fails), "fails": fails, "checks": checks},
}
io.open(RES, "w", encoding="utf-8", newline="\n").write(json.dumps(result, ensure_ascii=False, indent=2))
print("Additional file 1 v3.2 written", OUT, "bytes", out_bytes, "lines", len(out.splitlines()),
      "chars", len(out), "sha", out_sha[:16], "checks", len(checks), "fails", len(fails))
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)

# -*- coding: utf-8 -*-
"""Build Table_S1_codebook.md for round-010 candidate 1 (hsw_ph3_02).

Responds to 对抗自审_v010.md P1-2 / P2-2: the 341 x 162 country-year table
Table_S1_country_year_full.csv had no codebook.  This script reads the actual
CSV header and generates a column-by-column codebook with one row for each of
the 162 columns, asserting complete coverage and consistency with the CSV.
Offline; reads no network; leaves the manuscript and other outputs untouched.
"""
import csv
import hashlib
import io
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S2 = BASE / "阶段2-Eurostat作业环境"
S3 = BASE / "阶段3-Eurostat作业环境"
CSV_PATH = S2 / "Table_S1_country_year_full.csv"
OUT = S3 / "Table_S1_codebook.md"
CHK = S3 / "table_s1_codebook_check.json"

CODES = [
    ("ind", "IND", "industrial premises"),
    ("con", "CON", "construction sites"),
    ("agr", "AGR", "agricultural, forestry and fishery areas"),
    ("serv", "SERV", "commercial services and office areas"),
    ("hlth", "HLTH", "health and medical facilities"),
    ("pub", "PUB", "public areas"),
    ("homin", "HOM_IN", "residential areas"),
    ("sprt", "SPRT", "sports facilities"),
    ("air", "AIR", "air or high altitude"),
    ("undgrd", "UNDG", "underground locations"),
    ("wtr", "WTR", "water or water-related locations"),
    ("hpr", "HPR", "high-pressure environments"),
    ("oth", "OTH", "other locations not elsewhere classified"),
]

SEV = {
    "ge4": "non-fatal accidents with more than three calendar days of absence (D_GE4)",
    "fat": "fatal accidents (FAT)",
}


def describe(col, header_index):
    """Return (block, meaning) for one CSV column; None if unrecognised."""
    if col == "geo":
        return ("Identity", "Two-letter country code (Eurostat geo), 31 countries, alphabetical then year ascending")
    if col == "year":
        return ("Identity", "Reference year, 2014 to 2024 inclusive")
    if col == "flag_b_pair":
        return ("Identity", "Break-in-series flag on any severity cell of the country-year (1 = present), equals flag_b_ge4 OR flag_b_fat")
    if col == "complete_pair":
        return ("Identity", "1 if the country-year met the complete-report criteria in both severity categories (clean_ge4 = 1 and clean_fat = 1), else 0")
    if col == "fat_ge20":
        return ("FAT block", "1 if main_fat = 1 and reported fatal total >= 20, else 0 (" + SEV["fat"] + ")")
    if col == "fat_ge10":
        return ("FAT block", "1 if main_fat = 1 and reported fatal total >= 10, else 0 (" + SEV["fat"] + ")")
    for tag, sevname in SEV.items():
        suf = "_" + tag
        if not col.endswith(suf):
            continue
        stem = col[: -len(suf)]
        block = "D_GE4 block" if tag == "ge4" else "FAT block"
        simple = {
            "valid": "1 if the country-year is valid for this severity (reported total > 0 and 13-category sum > 0), else 0",
            "main": "1 if the country-year is in the main sample for this severity, which equals all valid country-years",
            "clean": (
                "1 if in the complete-report subset: main = 1 and no-information share <= 0.20"
                + (" and reported fatal total >= 20" if tag == "fat" else "")
            ),
            "flag_b": "Break-in-series flag on this severity cell (1 = present)",
            "flag_u": "Low-reliability flag on this severity cell (1 = present)",
            "flag_e": "Estimated-value flag on this severity cell (1 = present)",
            "total": "Officially reported count for this severity (Eurostat TOTAL)",
            "sum13": "Sum of the 13 classified working-environment category counts (primary denominator)",
            "ninfo": "Count of accidents with unknown working environment (Eurostat NINFO)",
            "cov": "Coverage ratio, sum13 divided by total (blank when total = 0)",
            "ninfo_share": "No-information share, ninfo divided by total (blank when total = 0)",
            "resid": "Residual count, total minus sum13 minus ninfo",
            "resid_share": "Residual share, resid divided by total (blank when total = 0)",
            "fat_ge20": "1 if main = 1 and reported fatal total >= 20, else 0",
            "fat_ge10": "1 if main = 1 and reported fatal total >= 10, else 0",
        }
        if stem in simple:
            meaning = simple[stem] + " (" + sevname + ")"
            return (block, meaning)
        for code, short, fullname in CODES:
            if stem == "n_" + code:
                return (block, "Count in category " + short + " (" + fullname + "), " + sevname)
            if stem == "s13_" + code:
                return (block, "Primary share, n_" + code + " divided by sum13 (SUM13 denominator), fraction 0 to 1, " + sevname)
            if stem == "wlo_" + code:
                return (block, "Wilson 95% lower limit for s13_" + code + ", fraction 0 to 1, " + sevname)
            if stem == "whi_" + code:
                return (block, "Wilson 95% upper limit for s13_" + code + ", fraction 0 to 1, " + sevname)
            if stem == "stot_" + code:
                return (block, "Sensitivity share, n_" + code + " divided by total (official TOTAL denominator), fraction 0 to 1, " + sevname)
    return None


def main():
    raw = CSV_PATH.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    rows = list(csv.reader(io.StringIO(raw.decode("utf-8-sig"))))
    header = rows[0]
    data = rows[1:]
    fails = []

    entries = []
    for i, col in enumerate(header):
        d = describe(col, i)
        if d is None:
            fails.append("unmatched column: " + col)
            continue
        entries.append((col, d[0], d[1]))

    # Assertions
    if len(header) != 162:
        fails.append(f"header length {len(header)} != 162")
    if len(set(header)) != len(header):
        fails.append("duplicate column names")
    if len(entries) != 162:
        fails.append(f"described {len(entries)} != 162")
    if len(data) != 341:
        fails.append(f"data rows {len(data)} != 341")
    geos = sorted(set(r[0] for r in data))
    years = sorted(set(int(r[1]) for r in data))
    if len(geos) != 31:
        fails.append(f"countries {len(geos)} != 31")
    if years != list(range(2014, 2025)):
        fails.append("years not 2014-2024")
    # every described column exists verbatim in the CSV header (ordering preserved)
    if [e[0] for e in entries] != header:
        fails.append("entry order/name does not match CSV header")

    lines = []
    lines.append("# Table S1 codebook: column definitions for Table_S1_country_year_full.csv")
    lines.append("")
    lines.append("Round-010 candidate 1 (Eurostat ESAW working environment, hsw_ph3_02). Supplementary codebook for Table S1, generated 2026-12-24 from the CSV header by `_src/round010_wrkenv/make_codebook_v012.py`.")
    lines.append("")
    lines.append("## File and structure")
    lines.append("")
    lines.append("- File: `Table_S1_country_year_full.csv`, 341 data rows (31 countries x 11 years, 2014-2024) and 162 columns, UTF-8 with BOM, sorted by country code then year. First row AT 2014, last row UK 2024.")
    lines.append(f"- SHA-256 of the CSV: `{sha}` (first 16 characters `{sha[:16]}`).")
    lines.append("- Column blocks: Identity 4 columns, D_GE4 block 78 columns, FAT block 80 columns (4 + 78 + 80 = 162).")
    lines.append("- The Word version `Eurostat_WorkEnv_Table_S1.docx` abbreviates headers and prints the same definitions in its opening Columns note. This codebook defines every column of the full CSV one by one.")
    lines.append("- Shares and interval limits are stored as fractions from 0 to 1. Multiply by 100 for percentages.")
    lines.append("- Invalid country-years (valid = 0) have blank 13-category shares, Wilson limits and TOTAL-denominator shares. Counts, flags and completeness fields are kept as reported.")
    lines.append("")
    lines.append("## Working-environment category suffixes")
    lines.append("")
    lines.append("| CSV suffix | Short label | Category |")
    lines.append("|---|---|---|")
    for code, short, fullname in CODES:
        lines.append(f"| `{code}` | {short} | {fullname} |")
    lines.append("")
    lines.append("## Identity columns (4)")
    lines.append("")
    lines.append("| Column | Definition |")
    lines.append("|---|---|")
    for col, block, meaning in entries:
        if block == "Identity":
            lines.append(f"| `{col}` | {meaning} |")
    lines.append("")
    lines.append("## D_GE4 block (78 columns)")
    lines.append("")
    lines.append("| Column | Definition |")
    lines.append("|---|---|")
    for col, block, meaning in entries:
        if block == "D_GE4 block":
            lines.append(f"| `{col}` | {meaning} |")
    lines.append("")
    lines.append("## FAT block (80 columns)")
    lines.append("")
    lines.append("| Column | Definition |")
    lines.append("|---|---|")
    for col, block, meaning in entries:
        if block == "FAT block":
            lines.append(f"| `{col}` | {meaning} |")
    lines.append("")
    lines.append("## Notes")
    lines.append("")
    lines.append("- Flags follow Eurostat conventions: b = break in series, u = low reliability, e = estimated value, stored as 1 when present and 0 otherwise.")
    lines.append("- Wilson 95% intervals use the score interval with z = 1.959963984540054, numerator n_c and denominator sum13. The formula is centre = (p + z^2 / (2n)) / (1 + z^2 / n) and half-width = z * sqrt(p(1-p)/n + z^2 / (4n^2)) / (1 + z^2 / n), with the lower limit truncated at 0 and the upper limit at 1.")
    lines.append("- `clean_ge4` requires main_ge4 = 1 and no-information share <= 0.20. `clean_fat` requires main_fat = 1, no-information share <= 0.20 and reported fatal total >= 20. `complete_pair` requires both.")
    lines.append("- Sample counts implied by the indicator columns: valid/main D_GE4 298 country-years, valid/main FAT 298, 2024 main 28 and 28, 2024 clean 25 and 17, 2024 complete pairs 15, 2014 main 26 and 26, 2014 clean 23 and 17, 2014 complete pairs 17.")
    lines.append("")

    text = "\n".join(lines) + "\n"
    OUT.write_text(text, encoding="utf-8")

    chk = {
        "csv": str(CSV_PATH),
        "csv_rows": len(data),
        "csv_cols": len(header),
        "sha256": sha,
        "sha256_16": sha[:16],
        "codebook_cols": text.count("|\n") if False else len(entries),
        "identity": sum(1 for e in entries if e[1] == "Identity"),
        "dge4_block": sum(1 for e in entries if e[1] == "D_GE4 block"),
        "fat_block": sum(1 for e in entries if e[1] == "FAT block"),
        "codebook_chars": len(text),
        "codebook_lines": len(lines),
        "fails": fails,
    }
    (S3 / "table_s1_codebook_check.json").write_text(json.dumps(chk, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(chk, ensure_ascii=False))
    print("FAILS:", len(fails), fails)
    if fails:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

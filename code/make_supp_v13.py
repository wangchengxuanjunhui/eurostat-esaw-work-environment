# -*- coding: utf-8 -*-
"""Compress Supplementary Tables S5 and S6 of the Eurostat ESAW work-environment
supplementary file (round-010 candidate 1, hsw_ph3_02), responding to Gate B
v0.10 P2-2 ("compress the annual median material retained in S5 and S6").

S5: keep only the pooled main-sample composition (2014 columns are reported in
    Section 3.3 of the manuscript; 2024 medians are in Table 2).
S6: keep only the 2014 and 2024 rows (annual series is shown in Figure 3 and the
    country-year values are in Table S1); the 2014-2024 range of the D_GE4
    industrial-premises median is kept in the table note.

The pre-v0.13 file is backed up to supp_S2_S9_pre_v013.md before writing.
All retained numbers are asserted against results_stage2.json.
"""
import io
import json
import re
import shutil
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
SRC = Path(__file__).resolve().parent
SUPP = S3 / "Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md"
BACKUP = SRC / "supp_S2_S9_pre_v013.md"
RES = S2 / "results_stage2.json"

res = json.load(open(RES, encoding="utf-8"))
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


raw = io.open(SUPP, encoding="utf-8").read()
text = raw.replace("\u2212", "-").replace("\u2013", "-")


def pct(x):
    return f"{float(x) * 100:.2f}"


# ---- Table S5 ----
m5 = re.search(r"(?ms)^### Table S5\. .*?(?=^### Table S6\.)", raw)
need(m5 is not None, "S5 block found")
s5_block = m5.group(0)
s5_lines = s5_block.splitlines()
s5_rows = [l for l in s5_lines if l.startswith("| ") and not l.startswith("|---")]
need(s5_rows and s5_rows[0].startswith("| Working environment"), "S5 header row")
need(len(s5_rows) == 14, f"S5 data+header rows: {len(s5_rows)}")

cat_order = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
new_s5 = []
seen_codes = []
for i, line in enumerate(s5_rows[1:]):
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    need(len(cells) == 5, f"S5 row {i} cells: {len(cells)}")
    code = cells[0].split()[0]
    seen_codes.append(code)
    # pooled columns must match results_stage2 composition_pooled
    for sev, cell in (("D_GE4", cells[3]), ("FAT", cells[4])):
        r = res["composition_pooled"][sev][code]
        want = f"{pct(r['median'])}% ({pct(r['q1'])}-{pct(r['q3'])}), CI {pct(r['ci95'][0])}-{pct(r['ci95'][1])}".replace("-", "\u2013")
        got = cell.replace("\u2013", "-")
        need(got == want.replace("\u2013", "-"), f"S5 {code} {sev} mismatch: {got!r} vs {want!r}")
    new_s5.append(f"| {cells[0]} | {cells[3]} | {cells[4]} |")
need(sorted(seen_codes) == sorted(cat_order), f"S5 categories: {seen_codes}")

s5_new = (
    "### Table S5. Composition of the pooled main sample, 2014\u20132024 (13-category sum denominator)\n\n"
    "| Working environment | Pooled D_GE4 (n = 298) | Pooled FAT (n = 298) |\n"
    "|---|---|---|\n"
    + "\n".join(new_s5)
    + "\n\nValues are median percentage share (Q1\u2013Q3) with bootstrap 95% CI over 298 pooled country-years in 29 countries. "
      "Median shares for the 2014 main sample (n = 26) are reported in Section 3.3 of the manuscript, and 2024 main-sample medians are given in Table 2. "
      "The 2014 columns and the 2014 vs pooled duplication of the earlier version were removed in v0.13.\n\n"
)

# ---- Table S6 ----
m6 = re.search(r"(?ms)^### Table S6\. .*?(?=^## Supplementary Section S1\.)", raw)
need(m6 is not None, "S6 block found")
s6_block = m6.group(0)
s6_lines = s6_block.splitlines()
s6_rows = [l for l in s6_lines if l.startswith("| ") and not l.startswith("|---")]
need(s6_rows and s6_rows[0].startswith("| Year |"), "S6 header row")
by_year = {}
for line in s6_rows[1:]:
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    by_year[cells[0]] = cells
need("2014" in by_year and "2024" in by_year, "S6 2014/2024 rows present")

# assert the two retained rows against trajectory JSON
for year in ("2014", "2024"):
    cells = by_year[year]
    tr = res["trajectory"][year]
    need(int(cells[1]) == tr["D_GE4"]["n_used"], f"S6 {year} D_GE4 n")
    need(int(cells[6]) == tr["FAT"]["n_used"], f"S6 {year} FAT n")
    # column layout: 0 Year, 1 D n, 2 IND, 3 SERV, 4 PUB, 5 CON, 6 FAT n, 7 PUB, 8 CON, 9 IND, 10 AGR
    pairs = [(2, "D_GE4", "IND"), (3, "D_GE4", "SERV"), (4, "D_GE4", "PUB"), (5, "D_GE4", "CON"),
             (7, "FAT", "PUB"), (8, "FAT", "CON"), (9, "FAT", "IND"), (10, "FAT", "AGR")]
    for col, sev, code in pairs:
        got = cells[col].replace("%", "")
        want = pct(tr[sev]["medians"][code])
        need(got == want, f"S6 {year} {sev} {code}: {got} vs {want}")

s6_new = (
    "### Table S6. Median shares of the leading working-environment categories, 2014 and 2024 (13-category sum denominator, break-flagged country-years excluded)\n\n"
    + "\n".join([s6_rows[0], s6_rows[1], s6_rows[-1]])
    + "\n\nBreak-flagged country-years excluded. Only 2014 and 2024 are tabulated; the annual series for 2015\u20132023 is shown in Figure 3 and can be recomputed from the country-year values in Table S1. "
      "Across 2014\u20132024 the D_GE4 industrial premises median ranged from 35.16% (2022) to 40.28% (2019). "
      "In 2020, 27 of 28 valid country-years carried a break-in-series flag, leaving one unflagged country-year for each severity category; 2020 is therefore not tabulated or interpreted.\n\n"
)

# ---- intro line ----
old_intro_start = "This file contains the supplementary tables of the manuscript (v0.10)."
need(raw.count(old_intro_start) == 1, "intro anchor")
new_intro = (
    "This file contains the supplementary tables of the manuscript (v0.13). "
    "Tables S2 to S4 were moved out of the main text in v0.7 and are reproduced unchanged; "
    "Tables S5 and S6 (old main-text Tables 3 and 4) and Tables S7 to S9 (old Table 8, Table 2 Panel C and Table 9), "
    "together with Supplementary Sections S1 and S2, were moved out of the main text in v0.10. "
    "In v0.13, Table S5 was reduced to the pooled main-sample composition (2014 medians are reported in Section 3.3 of the manuscript) "
    "and Table S6 was reduced to the 2014 and 2024 rows (the annual series is shown in Figure 3 and the country-year values are given in Table S1). "
    "Table S1 (country-year full table) is provided separately as Eurostat_WorkEnv_Table_S1.docx and .pdf."
)

text = raw
text = text.replace(s5_block, s5_new, 1)
text = text.replace(s6_block, s6_new, 1)
text = text.replace(old_intro_start + " Tables S2 to S4 were moved out of the main text in v0.7 and are reproduced unchanged; Tables S5 and S6 (old main-text Tables 3 and 4) and Tables S7 to S9 (old Table 8, Table 2 Panel C and Table 9), together with Supplementary Sections S1 and S2, were moved out of the main text in v0.10. Table S1 (country-year full table) is provided separately as Eurostat_WorkEnv_Table_S1.docx and .pdf.", new_intro, 1)
need(text != raw, "file changed")
need("Table S5. Composition of the pooled main sample" in text, "S5 new heading")
need("2014 D_GE4 (n = 26)" not in text, "S5 2014 column removed")
need("Table S6. Median shares of the leading working-environment categories, 2014 and 2024" in text, "S6 new heading")
need("| 2015 |" not in text and "| 2016 |" not in text and "| 2017 |" not in text, "S6 intermediate rows removed")
need("35.16%" in text and "40.28%" in text, "S6 range note")
need("## Table S2. Complete-report subsets" in text and "## Table S3. Dispersion" in text and "## Supplementary Table S4. Sensitivity estimators" in text, "S2-S4 preserved")
need("### Table S7." in text and "### Table S8." in text and "### Table S9." in text and "## Supplementary Section S1." in text and "## Supplementary Section S2." in text, "S7-S9 and sections preserved")

if chk["fails"]:
    print("FAILS:", len(chk["fails"]), chk["fails"])
    raise SystemExit(1)

if not BACKUP.exists():
    shutil.copyfile(SUPP, BACKUP)
io.open(SUPP, "w", encoding="utf-8").write(text)

chk["s5_rows"] = 13
chk["s6_rows"] = 2
chk["chars_before"] = len(raw)
chk["chars_after"] = len(text)
chk["backup"] = str(BACKUP)
json.dump(chk, open(SRC / "make_supp_v13_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(chk, ensure_ascii=False))

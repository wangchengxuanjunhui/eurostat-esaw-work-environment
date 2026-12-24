# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.12.md from v0.11 (round-010 candidate 1, hsw_ph3_02).

Responds to the remaining data-level items of 对抗自审_v010.md:
  - P1-1: cite the all-13-category country-level table Table S10 in Section 3.2 and
          in the Table 6 note (Table 6 keeps the three focus categories as the compact
          in-text table, Table S10 carries all 13 categories with Wilson intervals).
  - P1-2: cite the Table S1 column codebook (Table_S1_codebook.md) in Section 3.1 and
          in the data availability statement.

v0.11 is left untouched.  Figure 5 Wilson intervals (P1-3) and compression of
Supplementary Tables S5/S6 (P2-2) are left for the next round.
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
v11 = io.open(S3 / "Manuscript_draft_v0.11.md", encoding="utf-8").read()
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


text = v11


def sub_once(old, new, label):
    global text
    n = text.count(old)
    need(n == 1, f"{label}: found {n}")
    if n == 1:
        text = text.replace(old, new, 1)


# 1. header
old_h = text.splitlines()[0]
new_h = (
    "> **DRAFT v0.12 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.10 re-review).** "
    "Prepared 2026-12-24 for round-010 candidate 1. v0.12 responds to the remaining data-level items of 对抗自审_v010.md: "
    "the country-level 2024 shares with Wilson 95% intervals for all 13 working-environment categories in both severity "
    "categories are reported in supplementary Table S10 and cited in Section 3.2 and in the Table 6 note (Table 6 keeps the "
    "three focus categories as the compact in-text table); the column-by-column codebook for Table S1 (all 162 columns) is "
    "provided as Table_S1_codebook.md and cited in Section 3.1 and in the data availability statement. "
    "Harvard author-date citations, 6 tables, 5 figure legends, 3 Safety Science self-citations. Descriptive ecological analysis; no causal claims."
)
need(text.startswith(old_h), "first line mismatch")
text = text.replace(old_h, new_h, 1)

# 2. Section 3.1 cite the codebook
sub_once(
    "The full country-year table is given as Table S1 (341 rows, 162 columns).",
    "The full country-year table is given as Table S1 (341 rows, 162 columns), with a column-by-column codebook defining all 162 columns (Table_S1_codebook.md).",
    "3.1 Table S1 codebook citation",
)

# 3. Section 3.2 cite Table S10
sub_once(
    "Table 6 lists the country-level 2024 shares of public areas, construction sites and industrial premises with Wilson 95% intervals, fatal accident counts and the no-information share for all 28 countries.",
    "Table 6 lists the country-level 2024 shares of public areas, construction sites and industrial premises with Wilson 95% intervals, fatal accident counts and the no-information share for all 28 countries. Table S10 extends the country-level 2024 table to all 13 working-environment categories in both severity categories, with Wilson 95% intervals.",
    "3.2 Table S10 citation",
)

# 4. Table 6 note cross-reference to Table S10
sub_once(
    "Countries are listed alphabetically. Source: Eurostat ESAW hsw_ph3_02, unit NR, sex TOTAL, age TOTAL, NACE Rev. 2 TOTAL, extracted 2026-12-24.",
    "Countries are listed alphabetically. Country-level 2024 shares for all 13 working-environment categories in both severity categories, with Wilson 95% intervals, are reported in Table S10. Source: Eurostat ESAW hsw_ph3_02, unit NR, sex TOTAL, age TOTAL, NACE Rev. 2 TOTAL, extracted 2026-12-24.",
    "Table 6 note Table S10 pointer",
)

# 5. Data availability statement names the codebook
sub_once(
    "The complete country-year supplementary table is provided as Table S1 (Eurostat_WorkEnv_Table_S1.docx and .pdf).",
    "The complete country-year supplementary table is provided as Table S1 (Eurostat_WorkEnv_Table_S1.docx and .pdf), and its column-by-column codebook as Table_S1_codebook.md.",
    "availability Table S1 codebook",
)

if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.12.md", "w", encoding="utf-8").write(text)

# checks
ab = re.search(r"## Abstract\s*\n(.+?)\n\n\*\*Key words", text, re.S).group(1).strip()
nwords = len(ab.split())
need(nwords == 200, f"abstract words not 200: {nwords}")
need("DRAFT v0.12" in text and "DRAFT v0.11" not in text, "draft marker")
need("Table S10" in text and text.count("Table S10") == 3, f"Table S10 citations: {text.count('Table S10')}")
need("Table_S1_codebook.md" in text and text.count("Table_S1_codebook.md") == 3, f"codebook citations: {text.count('Table_S1_codebook.md')}")
need("Table S1" in text, "Table S1 cited")
headings = re.findall(r"^### Table (\d+)\.", text, re.M)
need(headings == ["1", "2", "3", "4", "5", "6"], f"main table headings: {headings}")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
need("he primary estimator B1 gave +15.07" in text, "primary estimator kept")
chk["abstract_words"] = nwords
chk["chars"] = len(text)
chk["lines"] = text.count("\n") + 1
chk["tables"] = len(headings)
chk["figures"] = 5
chk["table_s1_count"] = text.count("Table S1")
chk["table_s10_count"] = text.count("Table S10")
chk["codebook_count"] = text.count("Table_S1_codebook.md")
chk["diff_chars_vs_v11"] = len(text) - len(v11)
json.dump(chk, open(S3 / "make_v12_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

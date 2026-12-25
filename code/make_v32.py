# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.32.md from v0.31.

Responds to Gate B v0.31 re-review (Minor revision, P2 only):
- P2-1: Discussion L141 changes 31 countries to 29 countries with valid data.
- P2-2: Section 3.2 same-coverage count-weighted aggregate values and the
  rank-correlation details are compressed to pointers to Supplementary Table S17
  Panels B, C and D (the full values remain in S17).
- P2-3: Table S19 markdown adds Panel D column definitions mapped to Section 2.2
  (built in make_supp_s19_v032.py; no change to the manuscript text).
v0.31 is left untouched.
"""
import io
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"

raw = io.open(S3 / "Manuscript_draft_v0.31.md", encoding="utf-8").read()
orig_raw = raw
lines = raw.split("\n")
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


def rep(text, old, new, tag, count=1):
    n = text.count(old)
    need(n == count, f"{tag}: count={n}")
    if n == count:
        text = text.replace(old, new, count)
    return text


need(lines[0].startswith("> **DRAFT v0.31"), "v0.31 header anchor")
need(len(lines) == 451, f"v0.31 line count {len(lines)}")
need(len(raw) == 102198, f"v0.31 chars {len(raw)}")

# ---------------------------------------------------------------- header
NEW_HEADER = (
    "> **DRAFT v0.32 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.31 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.32 corrects the Discussion sentence to 29 countries with valid data (P2-1) "
    "and compresses the Section 3.2 same-coverage count-weighted aggregate values and rank-correlation details to pointers to "
    "Supplementary Table S17 Panels B, C and D (P2-2). Harvard author-date citations, 6 tables, 5 figure legends, 3 Safety "
    "Science self-citations. Descriptive ecological analysis; no causal claims."
)
lines[0] = NEW_HEADER
text = "\n".join(lines)

# ---------------------------------------------------------------- P2-1: 31 -> 29 countries with valid data
OLD_P21 = ("The present analysis differs in covering all 13 available categories, both severity categories and 31 countries "
           "within one harmonised framework.")
NEW_P21 = ("The present analysis differs in covering all 13 available categories, both severity categories and 29 countries "
           "with valid data within one harmonised framework.")
text = rep(text, OLD_P21, NEW_P21, "P2-1 Discussion 29 countries with valid data")

# ---------------------------------------------------------------- P2-2: rank correlation details moved to S17
OLD_RANK = ("The rank correlation between the 2024 country medians and the 2024 EU27 aggregate was 0.9835 for D_GE4 and 0.9665 "
            "for FAT, and the five leading categories and their order were identical in both severity categories.")
NEW_RANK = ("The rank correlation between the 2024 country medians and the 2024 EU27 aggregate, and the agreement in the five "
            "leading categories and their order, are reported in Supplementary Table S17 Panels B and C.")
text = rep(text, OLD_RANK, NEW_RANK, "P2-2 rank correlation pointer to S17 Panels B and C")

# ---------------------------------------------------------------- P2-2: same-set aggregate details moved to S17 Panel D
OLD_SAME = ("As the closest same-coverage reference, the count-weighted aggregate of the same restricted country set (25 countries "
            "for D_GE4 and 17 for FAT) gave D_GE4 shares of 38.05% for industrial premises, 17.26% for commercial services and "
            "office areas, 12.63% for public areas, 12.10% for construction sites and 6.79% for health and medical facilities and "
            "FAT shares of 27.36% for public areas, 23.71% for industrial premises, 18.64% for construction sites, 11.57% for "
            "agricultural areas and 8.72% for commercial services and office areas; the five leading categories and their order "
            "were the same as for the restricted main-sample medians. This same-set aggregate is also a descriptive summary that "
            "weights countries by recorded accident counts and is not a per-worker risk.")
NEW_SAME = ("As the closest same-coverage reference, the count-weighted aggregate of the same restricted country set (25 countries "
            "for D_GE4 and 17 for FAT) is reported in Supplementary Table S17 Panel D; this same-set aggregate is also a "
            "descriptive summary that weights countries by recorded accident counts and is not a per-worker risk.")
text = rep(text, OLD_SAME, NEW_SAME, "P2-2 same-set aggregate pointer to S17 Panel D")

# ---------------------------------------------------------------- repository snapshot v0.32
text = rep(text, "v0.31 snapshot of this manuscript.", "v0.32 snapshot of this manuscript.", "snapshot v0.32")

# ---------------------------------------------------------------- structural assertions
need("DRAFT v0.31" not in text, "stale v0.31 marker")
need("DRAFT v0.32" in text.split("\n")[0], "v0.32 header")
need("DRAFT v0.32" in text.split("\n")[0] and "DRAFT v0.31" not in text.split("\n")[0], "header only v0.32")
need(text.count("### Table ") == 6, "6 tables")
need(text.count("**Figure ") == 5, "5 figure legends")
need("v0.31 snapshot" not in text and "v0.32 snapshot" in text, "v0.32 snapshot")
need(text.count("\n") + 1 == 451, f"line count {text.count(chr(10)) + 1}")

ic = text.find("## Abstract")
je = text.find("**Key words:**")
abs_para = [p.strip() for p in text[ic:je].split("\n") if p.strip() and not p.startswith("##") and not p.startswith("---")]
need(len(abs_para) == 1, f"abstract paragraphs {len(abs_para)}")
aw = len(abs_para[0].split())
need(aw <= 200, f"abstract words over 200: {aw}")
need(aw == 198, f"abstract words {aw} should be 198")

# P2-1
need(OLD_P21 not in text, "P2-1 old 31 countries sentence removed")
need("The present analysis differs in covering all 13 available categories, both severity categories and 29 countries with valid "
     "data within one harmonised framework." in text, "P2-1 new 29 countries sentence")
need(text.count("31 countries") == 6, f"31 countries occurrences {text.count('31 countries')} should be 6")
need("29 European countries with valid data" in text, "Discussion first paragraph 29 countries anchor")

# P2-2 rank correlation
need("0.9835 for D_GE4" not in text, "P2-2 old rank correlation removed from main text")
need("0.9665 for FAT" not in text, "P2-2 old rank correlation FAT removed from main text")
need("The rank correlation between the 2024 country medians and the 2024 EU27 aggregate, and the agreement in the five leading "
     "categories and their order, are reported in Supplementary Table S17 Panels B and C." in text,
     "P2-2 new rank correlation pointer")
s17 = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S17.md", encoding="utf-8").read()
need("Spearman rank correlation between the 2024 country medians and the 2024 EU27 aggregate was 0.9835." in s17,
     "S17 retains D_GE4 spearman")
need("Spearman rank correlation between the 2024 country medians and the 2024 EU27 aggregate was 0.9665." in s17,
     "S17 retains FAT spearman")

# P2-2 same-set aggregate
need("gave D_GE4 shares of 38.05%" not in text, "P2-2 old same-set values removed")
for v_ in ("38.05%", "17.26%", "12.63%", "12.10%", "6.79%", "27.36%", "23.71%", "18.64%", "11.57%", "8.72%"):
    need(v_ not in text, f"P2-2 same-set value {v_} removed from main text")
need("the five leading categories and their order were the same as for the restricted main-sample medians" not in text,
     "P2-2 same-set top5 clause removed")
need("As the closest same-coverage reference, the count-weighted aggregate of the same restricted country set (25 countries for "
     "D_GE4 and 17 for FAT) is reported in Supplementary Table S17 Panel D; this same-set aggregate is also a descriptive summary "
     "that weights countries by recorded accident counts and is not a per-worker risk." in text,
     "P2-2 new same-set pointer with descriptive boundary")
for v_ in ("38.05", "27.36", "17.26", "23.71"):
    need(v_ in s17, f"S17 retains same-set value {v_}")

# P2-3 Table S19 Panel D (in the regenerated markdown)
s19t = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S19.md", encoding="utf-8").read()
need("**Panel D. Column definitions and correspondence with Section 2.2**" in s19t, "P2-3 S19 Panel D title")
for col_ in ("geo", "country", "year", "full_valid_dge4", "full_valid_fat", "restricted_main_dge4", "restricted_main_fat",
             "complete_pair", "fixed_panel_25", "restricted_change_panel_dge4", "restricted_change_panel_fat"):
    need(f"| {col_} |" in s19t, f"P2-3 S19 Panel D row {col_}")
need("Section 2.2" in s19t and "restricted complete-report paired panel (D_GE4)" in s19t and
     "restricted complete-report paired panel (FAT)" in s19t, "P2-3 S19 Section 2.2 correspondence")
need("make_supp_s19_v032.py" in s19t, "P2-3 S19 derivation script v032")

chk.update({
    "chars": len(text), "lines": text.count("\n") + 1, "diff_chars_vs_v31": len(text) - len(orig_raw),
    "abstract_words": aw, "fails": chk["fails"], "count_31_countries": text.count("31 countries"),
})
if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.32.md", "w", encoding="utf-8", newline="\n").write(text)
json.dump({"chars_ms": len(text), "lines_ms": text.count("\n") + 1, "abstract_words": aw,
           "diff_chars_vs_v31": len(text) - len(orig_raw), "count_31_countries": text.count("31 countries"),
           "fails": chk["fails"]},
          open(S3 / "make_v32_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

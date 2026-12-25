# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.22.md from v0.21 and Supplementary Table S14.

Responds to Gate B v0.21 re-review (对抗自审_v021.md):
  P0-1 the eight-leading-categories rule is fully operationalised in Section
       3.2, the Table 6 note and the Table S13 note: the eight highest 2024
       median shares in the full valid sample, taking the larger of the D_GE4
       and FAT medians and excluding NINFO and TOTAL.
  P0-2 the mixed-denominator four-category benchmark paragraph is replaced by
       a same-denominator full 13-category benchmark (Supplementary Table S14,
       built from the same hsw_ph3_02 extraction, EU27_2020 2023, 13-category
       sum denominator), with a summary of the five largest categories in each
       severity and the count of shifted intervals that include zero.
  P1-3 the remaining "stable" sentence of Section 3.5 becomes a same-direction
       statement.
  P2-2 the availability statement names the v0.22 repository snapshot and
       points to Table S14.

Only lines 1, 93, 113, 155 and 423 change in the manuscript; v0.21 is left
untouched.  The S13 note in Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md
is updated with the same selection rule (pre-v0.22 backup kept in _src).
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
SRC = Path(__file__).resolve().parent
raw = io.open(S3 / "Manuscript_draft_v0.21.md", encoding="utf-8").read()
B = json.load(open(S2 / "results_benchmark_all13_v022.json", encoding="utf-8"))
R = json.load(open(S2 / "results_main_restricted_v09.json", encoding="utf-8"))
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


def rep(text, old, new, tag, count=1):
    need(text.count(old) == count, f"{tag}: count={text.count(old)}")
    return text.replace(old, new, count) if text.count(old) == count else text


def fneg(x):
    s = f"{x:.2f}"
    return s.replace("-", "\u2212")


CATNAME = {
    "IND": "industrial premises", "CON": "construction sites", "AGR": "agricultural areas",
    "SERV": "commercial services and office areas", "HLTH": "health and medical facilities",
    "PUB": "public areas", "HOM_IN": "in the home", "SPRT": "sports area",
    "AIR": "in the air", "UNDGRD": "underground", "WTR": "on or over water",
    "HPR": "in high pressure environments", "OTH": "other",
}
SEVNAME = {"D_GE4": "non-fatal", "FAT": "fatal"}

lines = raw.split("\n")
need(len(lines) == 438 and lines[-1] == "", f"v0.21 line count {len(lines)}")
need(lines[0].startswith("> **DRAFT v0.21"), "header v0.21 anchor")

# ---------------------------------------------------------------- header
NEW_HEADER = (
    "> **DRAFT v0.22 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.21 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.22 operationalises the eight-leading-categories rule in Section 3.2, the "
    "Table 6 note and the Table S13 note, replaces the mixed-denominator four-category benchmark paragraph with a same-denominator "
    "full 13-category benchmark reported in Supplementary Table S14 (with the five largest categories summarised in Section 3.2), "
    "replaces the remaining unqualified wording in Section 3.5 with a same-direction statement, and names the v0.22 repository snapshot "
    "in the availability statement. Harvard author-date citations, 6 tables, 5 figure legends, 3 Safety Science self-citations. "
    "Descriptive ecological analysis; no causal claims."
)
lines[0] = NEW_HEADER
text = "\n".join(lines)

# ---------------------------------------------------------------- P0-1 rule in 3.2
OLD_S13_SENT = ("Table S13 gives the country-level 2024 shares of the eight leading categories in both severity categories for all 28 "
                "countries in the full valid sample, with Wilson 95% intervals and denominators.")
NEW_S13_SENT = ("Table S13 gives the country-level 2024 shares of the eight leading categories in both severity categories for all 28 "
                "countries in the full valid sample (the eight categories with the highest 2024 median share in the full valid sample, "
                "taking the larger of the D_GE4 and FAT medians and excluding NINFO and TOTAL), with Wilson 95% intervals and "
                "denominators.")
text = rep(text, OLD_S13_SENT, NEW_S13_SENT, "3.2 S13 selection rule")

# ---------------------------------------------------------------- P0-2 benchmark paragraph
OLD_BENCH_START = "As a descriptive reference, restricted to the four leading categories"
i = text.find(OLD_BENCH_START)
j = text.find("\n", i)
need(i > 0 and j > i, "benchmark paragraph bounds")
OLD_BENCH = text[i:j]
need(OLD_BENCH.endswith("the contrasts remain descriptive."), "benchmark paragraph end anchor")


def phrase(r, sev, first):
    d = r["diff"]
    if d > 0:
        rel = f"{d:.2f} points higher"
    elif d < 0:
        rel = f"{abs(d):.2f} points lower"
    else:
        rel = "identical"
    lo, hi = r["shifted_ci"]
    if first:
        ci = f"bootstrap 95% CI of the median shifted by the reference value {fneg(lo)} to {fneg(hi)} points"
    else:
        ci = f"shifted CI {fneg(lo)} to {fneg(hi)} points"
    return f"{r['median']:.2f}% for {CATNAME[r['cat']]} (EU27 {r['eu_s13']:.2f}%; {rel}; {ci})"


def top5(sev):
    arr = sorted(B["rows"][sev]["rows"], key=lambda r: -r["median"])[:5]
    return arr


d5, f5 = top5("D_GE4"), top5("FAT")
need([r["cat"] for r in d5] == ["IND", "SERV", "PUB", "CON", "HLTH"], f"D_GE4 top5 {[r['cat'] for r in d5]}")
need([r["cat"] for r in f5] == ["PUB", "IND", "CON", "AGR", "SERV"], f"FAT top5 {[r['cat'] for r in f5]}")
nd_inc, nf_inc = B["rows"]["D_GE4"]["n_includes_zero"], B["rows"]["FAT"]["n_includes_zero"]
need((nd_inc, nf_inc) == (5, 6), f"include zero counts {nd_inc} {nf_inc}")
need(B["rows"]["D_GE4"]["n_excludes_zero"] == 8 and B["rows"]["FAT"]["n_excludes_zero"] == 7, "exclude zero counts")

NEW_BENCH = (
    "As a descriptive reference, the 2024 country medians in the restricted main sample can be compared with the 2023 EU27 "
    "aggregate computed from the same hsw_ph3_02 extraction on the same 13-category sum denominator. Supplementary Table S14 "
    "reports this contrast for all 13 working-environment categories in both severity categories. For the five categories with the "
    "largest non-fatal shares in the restricted main sample, the median non-fatal share was "
    + ", ".join(phrase(r, "D_GE4", k == 0) for k, r in enumerate(d5[:-1])) + " and " + phrase(d5[-1], "D_GE4", False) + ". "
    + "For the five categories with the largest fatal shares, the median fatal share was "
    + ", ".join(phrase(r, "FAT", k == 0) for k, r in enumerate(f5[:-1])) + " and " + phrase(f5[-1], "FAT", False) + ". "
    + f"Across all 13 categories, the shifted interval included zero for {nd_inc} of 13 non-fatal categories and {nf_inc} of 13 "
    "fatal categories, and the intervals excluding zero were concentrated in the smaller categories. The EU27 aggregate is a "
    "count-weighted value from a single extraction without a reported sampling variance and refers to 2023 while the country "
    "medians refer to 2024, so these intervals express only the bootstrap uncertainty of the country median around a fixed "
    "reference and the contrasts remain descriptive. The official Statistics Explained EU aggregate, which uses the reported "
    "total as denominator, is reported separately in Section 4 (Eurostat, 2025)."
)
text = rep(text, OLD_BENCH, NEW_BENCH, "3.2 full 13-category benchmark paragraph")

# ---------------------------------------------------------------- P1-3 stable wording
OLD_STABLE = "The paired differences were stable across sensitivity analyses (Table 4)."
NEW_STABLE = "The paired differences remained in the same direction across sensitivity analyses (Table 4)."
text = rep(text, OLD_STABLE, NEW_STABLE, "3.5 stable wording")
OLD_ORD = "The ordering of the 13 categories in the full valid sample was stable between 2014 and 2024: Spearman ρ = 0.978"
NEW_ORD = ("The ordering of the 13 categories in the full valid sample had a rank correlation of Spearman ρ = 0.978 between 2014 "
           "and 2024")
text = rep(text, OLD_ORD, NEW_ORD, "3.2 ordering stable wording")
OLD_ORD2 = ("and the order of the 13 categories was stable between the two years (ρ = 0.978 for both severity categories)")
NEW_ORD2 = ("and the order of the 13 categories had a rank correlation of ρ = 0.978 between the two years for both severity "
            "categories")
text = rep(text, OLD_ORD2, NEW_ORD2, "4 ordering stable wording")

# ---------------------------------------------------------------- P2-2 availability + S14 pointer
text = rep(text, "(including Supplementary Tables S11 to S13)", "(including Supplementary Tables S11 to S13 and Table S14)",
           "availability S14 mention")
text = rep(text,
           "Tables S11 to S13 in Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md,",
           "Tables S11 to S13 in Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md, Table S14 in "
           "Eurostat_WorkEnv_Supplementary_Table_S14.md,",
           "availability S14 file")
text = rep(text,
           "The STROBE checklist and the figure files with their source data and captions are supplementary items provided "
           "separately in the public repository.",
           "The STROBE checklist and the figure files with their source data and captions are supplementary items provided "
           "separately in the public repository. The analysis files in the repository correspond to the v0.22 snapshot of this "
           "manuscript.",
           "availability snapshot")

# ---------------------------------------------------------------- P0-1 rule in Table 6 note
OLD_NOTE = ("and the eight leading categories (the eight highest 2024 median shares across both severity categories: IND, SERV, "
            "PUB, CON, HLTH, AGR, HOM_IN and SPRT; including these three) in Supplementary Table S13.")
NEW_NOTE = ("and the eight leading categories (the eight highest 2024 median shares in the full valid sample, taking the larger of "
            "the D_GE4 and FAT medians and excluding NINFO and TOTAL: IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT; including "
            "these three) in Supplementary Table S13.")
text = rep(text, OLD_NOTE, NEW_NOTE, "Table 6 note selection rule v22")

a = raw.split("\n")
b = text.split("\n")
need(len(a) == len(b), "line count changed")
diff_idx = [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y]
need(diff_idx == [1, 93, 97, 113, 135, 155, 423], f"diff lines {diff_idx}")

# global assertions
need("DRAFT v0.21" not in text and "DRAFT v0.20" not in text, "stale draft marker")
need(text.count("DRAFT v0.22") == 1, "v0.22 marker count")
need(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "6 tables")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
need(not re.search(r"\bstable\b", text, re.I), "stable wording removed")
need("restricted to the four leading categories" not in text, "old mixed-denominator benchmark gone")
need("Supplementary Table S14" in text, "S14 pointer")
need("the eight categories with the highest 2024 median share in the full valid sample, taking the larger of the D_GE4 and FAT medians and excluding NINFO and TOTAL" in text, "3.2 rule")
need("the eight highest 2024 median shares in the full valid sample, taking the larger of the D_GE4 and FAT medians and excluding NINFO and TOTAL: IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT" in text, "Table 6 note rule")
need(text.count("(including Supplementary Tables S11 to S13 and Table S14)") == 1, "availability S14")
need(text.count("correspond to the v0.22 snapshot of this manuscript") == 1, "availability snapshot")
need("Table 7" not in text, "Table 7 remains")
chk.update({"chars": len(text), "lines": text.count("\n") + 1, "diff_chars_vs_v21": len(text) - len(raw),
            "diff_lines": diff_idx, "d_ge4_top5": [r["cat"] for r in d5], "fat_top5": [r["cat"] for r in f5],
            "fails": chk["fails"]})

if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.22.md", "w", encoding="utf-8").write(text)
json.dump(chk, open(S3 / "make_v22_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

# ================================================================ Supplementary Table S14
s14 = []
s14.append("# Supplementary Table S14. 2024 restricted main-sample country medians and 2023 EU27 aggregate shares "
           "for all 13 working-environment categories")
s14.append("")
s14.append("**Note.** All values are percentages of the 13-category sum. Country median is the median across the 2024 restricted "
           "main sample (25 countries for non-fatal accidents and 17 countries for fatal accidents). The 2023 EU27 aggregate is "
           "computed from the same hsw_ph3_02 extraction (EU27_2020, unit NR, sex TOTAL, age TOTAL, NACE Rev. 2 TOTAL) on the same "
           "13-category sum denominator. Difference = country median minus EU27 aggregate. Shifted CI = the median bootstrap 95% "
           "CI shifted by minus the aggregate value. It expresses the bootstrap uncertainty of the country median around a fixed "
           "reference and does not cover reporting coverage, classification error or the no-information share. The aggregate is a "
           "single value from one extraction without a reported sampling variance and refers to 2023 while the country medians "
           "refer to 2024. Source: Eurostat ESAW hsw_ph3_02, unit NR, sex TOTAL, age TOTAL, NACE Rev. 2 TOTAL, extracted "
           "2026-12-24.")
s14.append("")
for sev, panel in (("D_GE4", "Panel A. Non-fatal accidents (D_GE4)"), ("FAT", "Panel B. Fatal accidents (FAT)")):
    s14.append(f"**{panel}**")
    s14.append("")
    s14.append("| Working-environment category | Code | 2024 country median (%) | 2024 median bootstrap 95% CI (%) | "
               "2023 EU27 aggregate (%) | Difference (points) | Shifted CI (points) |")
    s14.append("|---|---|---|---|---|---|---|")
    for r in B["rows"][sev]["rows"]:
        lo, hi = r["shifted_ci"]
        s14.append(f"| {CATNAME[r['cat']]} | {r['cat']} | {r['median']:.2f} | {r['ci'][0]:.2f} to {r['ci'][1]:.2f} | "
                   f"{r['eu_s13']:.2f} | {fneg(r['diff'])} | {fneg(lo)} to {fneg(hi)} |")
    s14.append("")
s14.append("Country-level country-year data and the derivation script are provided in the public repository.")
supp_new = "\n".join(s14) + "\n"
io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S14.md", "w", encoding="utf-8").write(supp_new)

# ---------------------------------------------------------------- S13 note rule update
supp_file = S3 / "Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md"
supp = io.open(supp_file, encoding="utf-8").read()
OLD_S13_RULE = ("The eight categories are the eight leading working-environment categories by their 2024 median share across both "
                "severity categories (IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT)")
NEW_S13_RULE = ("The eight categories are the eight leading working-environment categories by their 2024 median share in the full valid "
                "sample, taking the larger of the D_GE4 and FAT medians and excluding NINFO and TOTAL (IND, SERV, PUB, CON, HLTH, "
                "AGR, HOM_IN and SPRT)")
bak = SRC / "supp_S11_S13_pre_v022.md"
if OLD_S13_RULE in supp:
    need(supp.count(OLD_S13_RULE) == 1, "S13 rule anchor")
    if not bak.exists():
        io.open(bak, "w", encoding="utf-8").write(supp)
    supp2 = supp.replace(OLD_S13_RULE, NEW_S13_RULE)
else:
    need(supp.count(NEW_S13_RULE) == 1, "S13 new rule anchor")
    supp2 = supp
io.open(supp_file, "w", encoding="utf-8").write(supp2)
need(supp2.count(NEW_S13_RULE) == 1, "S13 new rule written")
json.dump({"chars_ms": len(text), "chars_s14": len(supp_new), "chars_supp": len(supp2),
           "s13_rule_old_present_in_backup": OLD_S13_RULE in io.open(bak, encoding="utf-8").read()},
          open(S3 / "make_supp_s14_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("S14 written", len(supp_new), "chars; supp updated", len(supp2), "chars")

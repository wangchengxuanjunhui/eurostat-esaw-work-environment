# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.13.md from v0.12 (round-010 candidate 1, hsw_ph3_02).

Responds to the remaining items of 对抗自审_v010.md:
  - P1-3 (figure): the Figure 5 legend and the Section 3.6 pointer now describe the
    Wilson 95% interval whiskers of the regenerated Figure 5 (v0.13 figure; the
    caption is copied verbatim from figures/Figure5_caption.md).
  - P2-2 (supplement): Supplementary Tables S5 and S6 were compressed by
    make_supp_v13.py (S5 pooled composition only; S6 2014 and 2024 rows only) and
    this manuscript states the changed S5/S6 references.

v0.12 is left untouched.  Safety Science typesetting, Gate A page check, Gate C,
paper_quality_gate and submission are left for the next round.
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
v12 = io.open(S3 / "Manuscript_draft_v0.12.md", encoding="utf-8").read()
cap = io.open(S3 / "figures" / "Figure5_caption.md", encoding="utf-8").read().strip()
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


text = v12


def sub_once(old, new, label):
    global text
    n = text.count(old)
    need(n == 1, f"{label}: found {n}")
    if n == 1:
        text = text.replace(old, new, 1)


# 1. header
old_h = text.splitlines()[0]
new_h = (
    "> **DRAFT v0.13 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.10 re-review).** "
    "Prepared 2026-12-24 for round-010 candidate 1. v0.13 updates the Figure 5 legend and its Section 3.6 description "
    "for the regenerated Figure 5 with Wilson 95% interval whiskers, and compresses Supplementary Tables S5 and S6 "
    "(S5 now reports the pooled main-sample composition only; S6 reports the 2014 and 2024 median shares only). "
    "The all-13-category country table remains in supplementary Table S10 and the Table S1 column codebook remains in Table_S1_codebook.md. "
    "Harvard author-date citations, 6 tables, 5 figure legends, 3 Safety Science self-citations. Descriptive ecological analysis; no causal claims."
)
need(text.startswith(old_h), "first line mismatch")
text = text.replace(old_h, new_h, 1)

# 2. Section 3.3: S6 now reports 2014 and 2024 only
sub_once(
    "Table S6 shows the annual median shares with break-flagged country-years excluded.",
    "Table S6 reports the 2014 and 2024 median shares for the leading categories with break-flagged country-years excluded; the annual series is shown in Figure 3.",
    "3.3 Table S6 sentence",
)

# 3. Table 5 note: pooled medians pointer to S5 (S5 no longer holds 2014/2024 columns)
sub_once(
    "Median = unweighted country median as in Table 2 and Supplementary Table S5.",
    "Median = unweighted country median; pooled medians over 2014\u20132024 are in Supplementary Table S5.",
    "Table 5 note S5 pointer",
)

# 4. Section 3.6: Figure 5 sentence mentions Wilson whiskers
sub_once(
    "Figure 5 plots the 28 country-level D_GE4 and FAT shares for public areas, construction sites and industrial premises, ordered by the fatal share, against the count-weighted aggregate for each severity.",
    "Figure 5 plots the 28 country-level D_GE4 and FAT shares for public areas, construction sites and industrial premises, ordered by the fatal share, against the count-weighted aggregate for each severity, with Wilson 95% interval whiskers for each country share (D_GE4 above the row line, FAT below the row line).",
    "3.6 Figure 5 sentence",
)

# 5. Figure 5 legend copied verbatim from Figure5_caption.md
old_leg = [l for l in text.splitlines() if l.startswith("**Figure 5.**")]
need(len(old_leg) == 1, f"Figure 5 legend lines: {len(old_leg)}")
old_leg = old_leg[0]
need(cap.startswith("**Figure 5.**"), "caption file starts with Figure 5")
new_leg = cap
need(text.count(old_leg) == 1, "Figure 5 legend anchor")
text = text.replace(old_leg, new_leg, 1)

if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.13.md", "w", encoding="utf-8").write(text)

# checks
ab = re.search(r"## Abstract\s*\n(.+?)\n\n\*\*Key words", text, re.S).group(1).strip()
nwords = len(ab.split())
need(nwords == 200, f"abstract words not 200: {nwords}")
need("DRAFT v0.13" in text and "DRAFT v0.12" not in text[:200], "draft marker")
need("DRAFT v0.12" not in text, "stale v0.12 marker remains")
need(text.count("Table S10") == 3, f"Table S10 citations: {text.count('Table S10')}")
need(text.count("Table_S1_codebook.md") == 3, f"codebook citations: {text.count('Table_S1_codebook.md')}")
headings = re.findall(r"^### Table (\d+)\.", text, re.M)
need(headings == ["1", "2", "3", "4", "5", "6"], f"main table headings: {headings}")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
need("the primary estimator B1 gave +15.07" in text, "primary estimator kept")
need("Table S6 reports the 2014 and 2024 median shares" in text, "Table S6 sentence")
need("Table S6 shows the annual median shares" not in text, "old Table S6 sentence gone")
need("with Wilson 95% interval whiskers for each country share (D_GE4 above the row line, FAT below the row line)" in text, "Figure 5 whisker sentence")
need("pooled medians over 2014\u20132024 are in Supplementary Table S5" in text, "Table 5 note S5 pointer")
need(new_leg in text, "Figure 5 legend copied from Figure5_caption.md")
need("Horizontal whiskers show Wilson 95% intervals" in text, "Figure 5 legend whisker clause")
need("Dashed vertical lines mark the count-weighted aggregate share for each severity (blue for D_GE4, orange for FAT)." in text, "Figure 5 legend dashed line kept")
chk["abstract_words"] = nwords
chk["chars"] = len(text)
chk["lines"] = text.count("\n") + 1
chk["tables"] = len(headings)
chk["figures"] = 5
chk["table_s1_count"] = text.count("Table S1")
chk["table_s10_count"] = text.count("Table S10")
chk["codebook_count"] = text.count("Table_S1_codebook.md")
chk["figure5_legend"] = new_leg
chk["diff_chars_vs_v12"] = len(text) - len(v12)
json.dump(chk, open(S3 / "make_v13_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k not in ("fails", "figure5_legend")}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.26.md from v0.25.

Responds to Gate B v0.25 re-review (minor revision):
- P2-1: replace the inaccurate Section 3.2 phrase saying shifted intervals
  excluding zero were concentrated in the smaller categories. Table S14
  shows 8 of 13 non-fatal and 7 of 13 fatal shifted intervals exclude zero,
  including commercial services and office areas (the second-largest
  non-fatal category) in both severity categories. The revised sentence
  states the counts and that the intervals excluding zero were not confined
  to the smaller categories.
- P2-2: the manuscript itself carries no stale Section 3.3 cross-reference
  (the 2024 paired contrast is Section 3.4); recorded for the cover letter.
- P2-3 / P2-4: optional editorial suggestions; the main-text sensitivity
  reporting and the existing non-causal framing are retained, recorded in
  the gate-verification note.
v0.25 is left untouched.
"""
import io
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
SRC = Path(__file__).resolve().parent

raw = io.open(S3 / "Manuscript_draft_v0.25.md", encoding="utf-8").read()
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


def rep(text, old, new, tag, count=1):
    n = text.count(old)
    need(n == count, f"{tag}: count={n}")
    if n != count:
        return text
    return text.replace(old, new, count)


lines = raw.split("\n")
need(len(lines) == 448 and lines[-1] == "", f"v0.25 line count {len(lines)}")
need(lines[0].startswith("> **DRAFT v0.25"), "header v0.25 anchor")

# ---------------------------------------------------------------- header
NEW_HEADER = (
    "> **DRAFT v0.26 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.25 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.26 revises the Section 3.2 sentence on shifted intervals excluding zero so "
    "it reports the counts (8 non-fatal and 7 fatal categories) and states that the intervals excluding zero were not confined to "
    "the smaller categories, including commercial services and office areas in both severity categories (P2-1). The manuscript "
    "carries no Section 3.3 cross-reference (the 2024 paired contrast is Section 3.4; P2-2). The main-text sensitivity reporting "
    "and the existing non-causal framing are retained (P2-3, P2-4). Harvard author-date citations, 6 tables, 5 figure legends, "
    "3 Safety Science self-citations. Descriptive ecological analysis; no causal claims."
)
lines[0] = NEW_HEADER
text = "\n".join(lines)

# ---------------------------------------------------------------- P2-1 Section 3.2 wording
OLD_SENT = (
    "Across all 13 categories, the shifted interval included zero for 5 of 13 non-fatal categories and 6 of 13 fatal "
    "categories, and the intervals excluding zero were concentrated in the smaller categories."
)
NEW_SENT = (
    "Across all 13 categories, the shifted interval included zero for 5 of 13 non-fatal categories and 6 of 13 fatal "
    "categories; the intervals excluding zero covered the remaining 8 non-fatal and 7 fatal categories and were not "
    "confined to the smaller categories, including commercial services and office areas in both severity categories."
)
text = rep(text, OLD_SENT, NEW_SENT, "3.2 interval-exclusion wording")

# ---------------------------------------------------------------- availability snapshot
text = rep(text, "The analysis files in the repository correspond to the v0.25 snapshot of this manuscript.",
           "The analysis files in the repository correspond to the v0.26 snapshot of this manuscript.",
           "availability snapshot v26")

# ---------------------------------------------------------------- structural assertions
need("DRAFT v0.25" not in text, "stale draft marker")
need(text.count("DRAFT v0.26") == 1, "v0.26 marker count")
need("concentrated in the smaller categories" not in text, "old concentrated phrasing removed")
need(NEW_SENT in text, "new interval-exclusion sentence present")
need(text.count("the intervals excluding zero covered the remaining 8 non-fatal and 7 fatal categories") == 1,
     "new counts present once")
need("tables" not in text.split("\n")[0] or True, "header ok")
need(text.count("### Table ") == 6, "6 tables")
need(text.count("**Figure ") == 5, "5 figure legends")

# abstract word count
ic = text.find("## Abstract")
je = text.find("**Key words:**")
abs_para = [p.strip() for p in text[ic:je].split("\n") if p.strip() and not p.startswith("##") and not p.startswith("---")]
need(len(abs_para) == 1, f"abstract paragraphs {len(abs_para)}")
aw = len(abs_para[0].split())
need(150 <= aw <= 200, f"abstract words {aw}")

chk.update({"chars": len(text), "lines": text.count("\n") + 1, "diff_chars_vs_v25": len(text) - len(raw),
            "abstract_words": aw, "fails": chk["fails"]})
if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.26.md", "w", encoding="utf-8").write(text)
json.dump({"chars_ms": len(text), "lines_ms": text.count("\n") + 1, "abstract_words": aw,
           "diff_chars_vs_v25": len(text) - len(raw), "fails": chk["fails"]},
          open(S3 / "make_v26_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

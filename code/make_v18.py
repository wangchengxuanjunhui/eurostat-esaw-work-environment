# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.18.md from v0.17 (round-010 candidate 1, hsw_ph3_02).

Responds to Gate B v0.16 re-review P1-4 (Figure 5 part):
  - Figure 5 legend replaced by the six small-multiple panel caption
    (figures/Figure5_caption.md, generated with the v0.18 figure).
  - Section 3.6 final sentence replaced so the text matches the six-panel design
    (one panel per category and severity definition; ordering by the share shown
    in that panel; Wilson 95% interval whiskers; count-weighted aggregate line).
Only lines 1, 117 and 437 change. v0.17 is left untouched.
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
raw = io.open(S3 / "Manuscript_draft_v0.17.md", encoding="utf-8").read()
cap = io.open(S3 / "figures" / "Figure5_caption.md", encoding="utf-8").read().strip()
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


def rep(text, old, new, tag, count=1):
    need(text.count(old) == count, f"{tag}: count={text.count(old)}")
    return text.replace(old, new, count) if text.count(old) == count else text


lines = raw.split("\n")
need(len(lines) == 438 and lines[-1] == "", f"v0.17 line count {len(lines)}")
need(lines[0].startswith("> **DRAFT v0.17"), "header v0.17 anchor")

NEW_HEADER = (
    "> **DRAFT v0.18 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.16 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.18 replaces the Figure 5 legend and the Figure 5 sentence in Section 3.6 "
    "with the six small-multiple panel design (three categories by two severity definitions; 28 countries each; Wilson 95% interval "
    "whiskers; count-weighted aggregate per category and severity) and makes no other change. Harvard author-date citations, "
    "6 tables, 5 figure legends, 3 Safety Science self-citations. Descriptive ecological analysis; no causal claims."
)
lines[0] = NEW_HEADER
text = "\n".join(lines)

OLD_SENT = (
    "Figure 5 plots the 28 country-level D_GE4 and FAT shares for public areas, construction sites and industrial premises, "
    "ordered by the fatal share, against the count-weighted aggregate for each severity, with Wilson 95% interval whiskers "
    "for each country share (D_GE4 above the row line, FAT below the row line)."
)
NEW_SENT = (
    "Figure 5 plots the 28 country-level shares for public areas, construction sites and industrial premises in six "
    "small-multiple panels, one for each combination of category and severity definition. Within each panel countries are "
    "ordered by the share shown in that panel, horizontal whiskers give Wilson 95% intervals, and the dashed vertical line "
    "marks the count-weighted aggregate for that category and severity."
)
text = rep(text, OLD_SENT, NEW_SENT, "3.6 figure 5 sentence")

old_caps = [l for l in text.split("\n") if l.startswith("**Figure 5.**")]
need(len(old_caps) == 1, f"old figure5 legend count {len(old_caps)}")
text = rep(text, old_caps[0], cap, "figure5 legend")

# line diff vs v0.17: exactly 3 changed lines (1, 117, 437)
a = raw.split("\n")
b = text.split("\n")
need(len(a) == len(b), "line count changed")
diff_idx = [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y]
need(diff_idx == [1, 117, 437], f"diff lines {diff_idx}")

# global assertions
need("DRAFT v0.17" not in text and "DRAFT v0.16" not in text, "stale draft marker")
need(text.count("DRAFT v0.18") == 1, "v0.18 marker count")
need(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "6 tables")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
need(text.count("six small-multiple panels") == 2, "six-panel phrase x2")
need("Left column: D_GE4 shares (blue). Right column: FAT shares (orange)." in text, "caption columns")
need("Rows: A and B, public areas (PUB); C and D, construction sites (CON); E and F, industrial premises (IND)." in text, "caption rows")
need("D_GE4 above the row line" not in text and "Open blue circles" not in text and "ordered by the fatal share" not in text, "old figure5 wording remains")
need("Table 7" not in text, "Table 7 remains")
chk.update({
    "chars": len(text),
    "lines": text.count("\n") + 1,
    "diff_chars_vs_v17": len(text) - len(raw),
    "diff_lines": diff_idx,
    "caption_chars": len(cap),
    "fails": chk["fails"],
})

if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.18.md", "w", encoding="utf-8").write(text)
json.dump(chk, open(S3 / "make_v18_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

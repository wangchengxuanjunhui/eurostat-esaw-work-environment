# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.21.md from v0.20 (round-010 candidate 1, hsw_ph3_02).

Responds to Gate B v0.20 re-review (对抗自审_v020.md):
  P1-1 the closing sentence of Section 4 is changed from "The composition changed
       little between 2014 and 2024." to neutral no-detected-change wording.
  P1-2 Section 3.2 now states that the Eurostat 2023 EU aggregate benchmark is
       restricted to the four leading categories in each severity category and
       does not cover the remaining nine categories.
  P2-1 the Table 6 note states the selection rule of the eight leading categories
       (the eight highest 2024 median shares across both severity categories:
       IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT), matching the Table S13 note.
Only lines 1, 93, 147 and 423 change in the manuscript; v0.20 is left untouched.
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
raw = io.open(S3 / "Manuscript_draft_v0.20.md", encoding="utf-8").read()
R = json.load(open(S2 / "results_main_restricted_v09.json", encoding="utf-8"))
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


def rep(text, old, new, tag, count=1):
    need(text.count(old) == count, f"{tag}: count={text.count(old)}")
    return text.replace(old, new, count) if text.count(old) == count else text


lines = raw.split("\n")
need(len(lines) == 438 and lines[-1] == "", f"v0.20 line count {len(lines)}")
need(lines[0].startswith("> **DRAFT v0.20"), "header v0.20 anchor")

# verify the four leading categories in the restricted main sample (programmatic)
TOP = {}
for sev in ("D_GE4", "FAT"):
    d = R["main_composition"]["2024"][sev]
    arr = sorted(((v["median"] * 100, k) for k, v in d.items() if isinstance(v, dict) and "median" in v),
                 reverse=True)
    TOP[sev] = [k for _, k in arr[:4]]
    need(len(arr) == 13, f"13 categories {sev}: {len(arr)}")
need(TOP["D_GE4"] == ["IND", "SERV", "PUB", "CON"], f"top4 D_GE4 {TOP['D_GE4']}")
need(TOP["FAT"] == ["PUB", "IND", "CON", "AGR"], f"top4 FAT {TOP['FAT']}")

NEW_HEADER = (
    "> **DRAFT v0.21 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.20 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.21 states in Section 3.2 that the Eurostat 2023 EU aggregate benchmark is "
    "restricted to the four leading categories in each severity category and does not cover the remaining nine categories, replaces "
    "the closing composition sentence of Section 4 with neutral no-detected-change wording, and states the selection rule of the "
    "eight leading categories in the Table 6 note. Harvard author-date citations, 6 tables, 5 figure legends, 3 Safety Science "
    "self-citations. Descriptive ecological analysis; no causal claims."
)
lines[0] = NEW_HEADER
text = "\n".join(lines)

# ---- P1-2 benchmark category restriction, Section 3.2 (line 93) ----
OLD_INTRO = ("As a descriptive reference, the 2024 country medians in the restricted main sample were of the same order as the "
             "Eurostat 2023 EU aggregate: the median non-fatal share was ")
NEW_INTRO = ("As a descriptive reference, restricted to the four leading categories in each severity category (non-fatal: industrial "
             "premises, commercial services and office areas, public areas and construction sites; fatal: public areas, industrial "
             "premises, construction sites and agricultural areas), the 2024 country medians in the restricted main sample were of "
             "the same order as the Eurostat 2023 EU aggregate: the median non-fatal share was ")
text = rep(text, OLD_INTRO, NEW_INTRO, "3.2 benchmark restriction intro")

OLD_LIMIT = ("The EU aggregate is a single published value without a reported sampling variance and refers to 2023 while the "
             "country medians refer to 2024, so these intervals express only the bootstrap uncertainty of the country median "
             "around a fixed reference; there is no formal country-level benchmark table or formal test, and the contrasts "
             "remain descriptive.")
NEW_LIMIT = ("The benchmark contrasts cover only these four leading categories in each severity category and not the remaining "
             "nine categories. " + OLD_LIMIT)
text = rep(text, OLD_LIMIT, NEW_LIMIT, "3.2 benchmark restriction closing")

# ---- P1-1 closing sentence, Section 4 (line 147) ----
OLD_END = "The composition changed little between 2014 and 2024."
NEW_END = "No change in composition was detected between 2014 and 2024."
text = rep(text, OLD_END, NEW_END, "4 closing change wording")

# ---- P2-1 Table 6 note selection rule (line 423) ----
OLD_NOTE = "and the eight leading categories (including these three) in Supplementary Table S13."
NEW_NOTE = ("and the eight leading categories (the eight highest 2024 median shares across both severity categories: IND, SERV, "
            "PUB, CON, HLTH, AGR, HOM_IN and SPRT; including these three) in Supplementary Table S13.")
text = rep(text, OLD_NOTE, NEW_NOTE, "Table 6 note selection rule")

# line diff vs v0.20: exactly 4 changed lines (1, 93, 147, 423)
a = raw.split("\n")
b = text.split("\n")
need(len(a) == len(b), "line count changed")
diff_idx = [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y]
need(diff_idx == [1, 93, 147, 423], f"diff lines {diff_idx}")

# global assertions
need("DRAFT v0.20" not in text and "DRAFT v0.19" not in text, "stale draft marker")
need(text.count("DRAFT v0.21") == 1, "v0.21 marker count")
need(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "6 tables")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
need("The composition changed little between 2014 and 2024." not in text, "old closing wording absent")
need("No change in composition was detected between 2014 and 2024." in text, "new closing wording")
need("restricted to the four leading categories in each severity category" in text, "benchmark restriction intro")
need("The benchmark contrasts cover only these four leading categories in each severity category and not the remaining nine categories." in text,
     "benchmark restriction closing")
need("the eight highest 2024 median shares across both severity categories: IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT" in text,
     "Table 6 selection rule")
need("Table 7" not in text, "Table 7 remains")
chk.update({
    "chars": len(text),
    "lines": text.count("\n") + 1,
    "diff_chars_vs_v20": len(text) - len(raw),
    "diff_lines": diff_idx,
    "top4": TOP,
    "fails": chk["fails"],
})

if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.21.md", "w", encoding="utf-8").write(text)
json.dump(chk, open(S3 / "make_v21_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

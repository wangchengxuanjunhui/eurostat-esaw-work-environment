# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.25.md from v0.24 and tighten the Table S14 note.

Responds to Gate B v0.24 re-review (minor revision):
- P1-1: split the Discussion sentence so public areas (14 of 15) and
  construction sites (13 of 15) are reported separately and industrial
  premises (14 of 15 lower) stays unchanged.
- P1-2: in 3.5 write the industrial premises sign counts explicitly and
  separate them from the construction sites counts.
- P2-1: add a non-detection not equivalence clause in the abstract within
  the 200-word limit (trimming five words elsewhere so the abstract stays
  at 199 words).
- P2-2: tighten the Table S14 note so shifted intervals including zero
  are not read as a test-based statement.
- P2-3: re-check Table S14 and S16 notes against the revised text (no
  numerical changes; S16 already carries the no-equivalence note).
v0.24 is left untouched.
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
SRC = Path(__file__).resolve().parent

raw = io.open(S3 / "Manuscript_draft_v0.24.md", encoding="utf-8").read()
R9 = json.load(open(S2 / "results_main_restricted_v09.json", encoding="utf-8"))
S2R = json.load(open(S2 / "results_stage2.json", encoding="utf-8"))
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
need(len(lines) == 448 and lines[-1] == "", f"v0.24 line count {len(lines)}")
need(lines[0].startswith("> **DRAFT v0.24"), "header v0.24 anchor")

# ---------------------------------------------------------------- data lookups
MP = R9["main_paired"]["2024"]["by_category"]
need(MP["PUB"]["n"] == 15 and MP["PUB"]["n_pos"] == 14 and MP["PUB"]["n_neg"] == 1, "2024 main PUB 14/15")
need(MP["CON"]["n"] == 15 and MP["CON"]["n_pos"] == 13 and MP["CON"]["n_neg"] == 2, "2024 main CON 13/15")
need(MP["IND"]["n"] == 15 and MP["IND"]["n_pos"] == 1 and MP["IND"]["n_neg"] == 14, "2024 main IND 1/14")
need(round(MP["PUB"]["median"] * 100, 2) == 15.50, "2024 PUB median 15.50")
need(round(MP["CON"]["median"] * 100, 2) == 10.40, "2024 CON median 10.40")
need(round(MP["IND"]["median"] * 100, 2) == -19.33, "2024 IND median -19.33")

CH = S2R["change_2014_2024"]["D_GE4"]
need((CH["IND"]["n_up"], CH["IND"]["n_down"], CH["IND"]["n_zero"]) == (11, 13, 1), "D_GE4 IND counts")
need((CH["CON"]["n_up"], CH["CON"]["n_down"], CH["CON"]["n_zero"]) == (10, 15, 0), "D_GE4 CON counts")
need((CH["PUB"]["n_up"], CH["PUB"]["n_down"], CH["PUB"]["n_zero"]) == (10, 15, 0), "D_GE4 PUB counts")
need((CH["AGR"]["n_up"], CH["AGR"]["n_down"], CH["AGR"]["n_zero"]) == (9, 15, 1), "D_GE4 AGR counts")
need(round(CH["IND"]["median"] * 100, 2) == -0.53, "D_GE4 IND median -0.53")
need(round(CH["CON"]["median"] * 100, 2) == -0.53, "D_GE4 CON median -0.53")
need(round(CH["PUB"]["median"] * 100, 2) == -0.50, "D_GE4 PUB median -0.50")
need(round(CH["AGR"]["median"] * 100, 2) == -0.31, "D_GE4 AGR median -0.31")

# ---------------------------------------------------------------- header
NEW_HEADER = (
    "> **DRAFT v0.25 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.24 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.25 splits the Discussion paired-contrast sentence by category so public "
    "areas (14 of 15) and construction sites (13 of 15) are stated separately (P1-1), writes the industrial premises sign "
    "counts explicitly in Section 3.5 (P1-2), adds a non-detection not equivalence clause to the abstract within the 200-word "
    "limit (P2-1) and tightens the Table S14 note on intervals including zero (P2-2). Harvard author-date citations, 6 tables, "
    "5 figure legends, 3 Safety Science self-citations. Descriptive ecological analysis; no causal claims."
)
need("DRAFT v0.24" in lines[0], "header line old marker")
lines[0] = NEW_HEADER
text = "\n".join(lines)

# ---------------------------------------------------------------- abstract (P2-1)
OLD_A_SHARES = ("Shares of the 13 working-environment categories used the 13-category sum denominator, with country medians "
                "primary and count-weighted aggregates secondary.")
NEW_A_SHARES = ("Shares used the 13-category sum denominator, with country medians primary and count-weighted aggregates "
                "secondary.")
text = rep(text, OLD_A_SHARES, NEW_A_SHARES, "abstract shares sentence")

OLD_A_END = ("(minimum detectable change 2.42 points for S2 non-fatal industrial premises and 7.24 for S3 fatal construction "
             "sites). Fatal and non-fatal profiles differed.")
NEW_A_END = ("(minimum detectable change 2.42 points for S2 non-fatal industrial premises and 7.24 for S3 fatal construction "
             "sites); non-detection does not imply equivalence. Fatal and non-fatal profiles differed.")
text = rep(text, OLD_A_END, NEW_A_END, "abstract non-equivalence clause")

# ---------------------------------------------------------------- 3.5 sign counts (P1-2)
OLD_35_SIGN = ("negative changes were seen for industrial premises, construction sites (−0.53; 10 increasing, 15 decreasing and "
               "0 unchanged), public areas (−0.50; 10 increasing, 15 decreasing and 0 unchanged) and agricultural areas "
               "(−0.31; 9 increasing, 15 decreasing and 1 unchanged).")
NEW_35_SIGN = ("negative changes were seen for industrial premises (−0.53; 11 increasing, 13 decreasing and 1 unchanged), "
               "construction sites (−0.53; 10 increasing, 15 decreasing and 0 unchanged), public areas (−0.50; 10 increasing, "
               "15 decreasing and 0 unchanged) and agricultural areas (−0.31; 9 increasing, 15 decreasing and 1 unchanged).")
text = rep(text, OLD_35_SIGN, NEW_35_SIGN, "3.5 sign counts split")

# ---------------------------------------------------------------- Discussion paired contrast (P1-1)
OLD_DISC_PAIR = ("The paired contrast was large and consistent: public areas and construction sites had higher shares among "
                 "fatal than among non-fatal accidents in 14 of 15 complete paired country-years in 2024, while industrial "
                 "premises had lower shares in 14 of 15.")
NEW_DISC_PAIR = ("The paired contrast was large and consistent: public areas had higher shares among fatal than among "
                 "non-fatal accidents in 14 of 15 complete paired country-years in 2024 and construction sites in 13 of 15, "
                 "while industrial premises had lower shares in 14 of 15.")
text = rep(text, OLD_DISC_PAIR, NEW_DISC_PAIR, "discussion paired contrast split")

# ---------------------------------------------------------------- availability snapshot
text = rep(text, "The analysis files in the repository correspond to the v0.24 snapshot of this manuscript.",
           "The analysis files in the repository correspond to the v0.25 snapshot of this manuscript.", "availability snapshot v25")

# ---------------------------------------------------------------- structural assertions
need("DRAFT v0.24" not in text, "stale draft marker")
need(text.count("DRAFT v0.25") == 1, "v0.25 marker count")
need(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "6 tables")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
need("public areas and construction sites had higher shares" not in text, "ambiguous Discussion sentence removed")
need(NEW_DISC_PAIR in text, "Discussion split sentence present")
need(NEW_35_SIGN in text, "3.5 split sign counts present")
need("negative changes were seen for industrial premises, construction sites" not in text, "ambiguous 3.5 sentence removed")
need("non-detection does not imply equivalence" in text, "abstract non-equivalence clause present")

# abstract word count
ic = text.find("## Abstract")
je = text.find("**Key words:**")
abs_para = [p.strip() for p in text[ic:je].split("\n") if p.strip() and not p.startswith("##") and not p.startswith("---")]
need(len(abs_para) == 1, f"abstract paragraphs {len(abs_para)}")
aw = len(abs_para[0].split())
need(150 <= aw <= 200, f"abstract words {aw}")
need("(minimum detectable change 2.42 points for S2 non-fatal industrial premises and 7.24 for S3 fatal construction sites); "
     "non-detection does not imply equivalence." in abs_para[0], "abstract clause exact")

chk.update({"chars": len(text), "lines": text.count("\n") + 1, "diff_chars_vs_v24": len(text) - len(raw),
            "abstract_words": aw, "fails": chk["fails"]})
if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.25.md", "w", encoding="utf-8").write(text)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

# ================================================================ Patch Table S14 note (P2-2)
s14_path = S3 / "Eurostat_WorkEnv_Supplementary_Table_S14.md"
s14 = io.open(s14_path, encoding="utf-8").read()
if "Shifted intervals that include zero" not in s14:
    io.open(SRC / "Table_S14_pre_v025.md", "w", encoding="utf-8").write(s14)
OLD_S14_END = ("No formal country-level benchmark test was performed and the contrasts are descriptive. Source: Eurostat ESAW "
               "hsw_ph3_02")
NEW_S14_END = ("No formal country-level benchmark test was performed and the contrasts are descriptive. Shifted intervals that "
               "include zero are not evidence of equivalence or of no difference. Source: Eurostat ESAW hsw_ph3_02")
s14 = rep(s14, OLD_S14_END, NEW_S14_END, "S14 note zero-interval tightening")
io.open(s14_path, "w", encoding="utf-8").write(s14)

chk["s14_chars"] = len(s14)
chk["fails"] = chk["fails"]
json.dump({"chars_ms": len(text), "lines_ms": text.count("\n") + 1, "abstract_words": aw,
           "chars_s14": len(s14), "fails": chk["fails"]},
          open(S3 / "make_v25_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("S14", len(s14))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

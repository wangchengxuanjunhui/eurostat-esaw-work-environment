# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.19.md from v0.18 (round-010 candidate 1, hsw_ph3_02).

Responds to Gate B v0.18 re-review (对抗自审_v018.md):
  P1-1 scenario IDs S1-S6 mapped to threshold combinations in Section 2.3 and 3.5.
  P1-2 Eurostat 2023 EU aggregate benchmark added to Section 3.2 with differences.
  P1-3 Table 3 note gives the observed exact-permutation tail counts k for the
       three primary outcomes.
  P2-1 Figure 5 legend states that panels are titled A to F.
  P2-2 Section 2.3 gives the random seeds (20261224 mean, 20261225 median) for
       the 20,000 random sign assignments.
  P2-3 Availability statement lists the four supplementary files as an entry guide.
Only lines 1, 65, 93, 113, 155, 298 and 437 change. v0.18 is left untouched.
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
raw = io.open(S3 / "Manuscript_draft_v0.18.md", encoding="utf-8").read()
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
need(len(lines) == 438 and lines[-1] == "", f"v0.18 line count {len(lines)}")
need(lines[0].startswith("> **DRAFT v0.18"), "header v0.18 anchor")

NEW_HEADER = (
    "> **DRAFT v0.19 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.18 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.19 maps the threshold sensitivity scenario IDs S1 to S6 in Sections 2.3 and 3.5, "
    "adds a descriptive benchmark against the Eurostat 2023 EU aggregate in Section 3.2, gives the observed exact-permutation tail counts "
    "for the three primary outcomes in the Table 3 note, states the panel letters in the Figure 5 legend, reports the random seeds for the "
    "random permutation tests in Section 2.3 and lists the supplementary files in the availability statement. Harvard author-date citations, "
    "6 tables, 5 figure legends, 3 Safety Science self-citations. Descriptive ecological analysis; no causal claims."
)
lines[0] = NEW_HEADER
text = "\n".join(lines)

# ---- P2-2 and P1-1 (Methods, line 65) ----
OLD_PERM = (
    "a paired sign-flip permutation test (20,000 permutations, or exact enumeration of all sign assignments "
    "for the complete-pair main samples in Table 3)"
)
NEW_PERM = (
    "a paired sign-flip permutation test (20,000 random sign assignments with seed 20261224 for the mean "
    "statistic and seed 20261225 for the median statistic, or exact enumeration of all sign assignments "
    "for the complete-pair main samples in Table 3)"
)
text = rep(text, OLD_PERM, NEW_PERM, "2.3 permutation seeds")

OLD_THR = (
    "Threshold sensitivity analyses recomputed the restricted main sample, its 13-category medians and the three "
    "primary paired differences under alternative no-information share cut-offs (0.10 and 0.30) and fatal "
    "13-category sum thresholds (10 and 30), singly and combined (Supplementary Table S12); the primary scenario "
    "was unchanged (no-information share of at most 0.20 and fatal 13-category sum of at least 20)."
)
NEW_THR = (
    "Threshold sensitivity analyses recomputed the restricted main sample, its 13-category medians and the three "
    "primary paired differences under alternative no-information share cut-offs (0.10 and 0.30) and fatal "
    "13-category sum thresholds (10 and 30), singly and combined (Supplementary Table S12). Scenario S1 lowered the "
    "no-information cut-off to 0.10, S2 raised it to 0.30, S3 lowered the fatal threshold to 10, S4 raised it to 30, "
    "S5 combined 0.10 with 10 and S6 combined 0.30 with 30. The primary scenario S0 was unchanged (no-information "
    "share of at most 0.20 and fatal 13-category sum of at least 20)."
)
text = rep(text, OLD_THR, NEW_THR, "2.3 scenario mapping")

# ---- P1-2 benchmark in Section 3.2 (line 93) ----
OLD_S10 = (
    "Table S10 extends the country-level 2024 table to all 13 working-environment categories in both severity "
    "categories, with Wilson 95% intervals."
)
# differences: restricted main medians (2024) minus the Eurostat 2023 EU aggregate quoted in Section 4
EU = {("D_GE4", "IND"): 32.0, ("D_GE4", "SERV"): 17.8, ("D_GE4", "PUB"): 10.2, ("D_GE4", "CON"): 10.2,
      ("FAT", "PUB"): 25.0, ("FAT", "IND"): 19.8, ("FAT", "CON"): 16.9, ("FAT", "AGR"): 10.6}


def med(sev, cat):
    return R["main_composition"]["2024"][sev][cat]["median"] * 100


d = {(s, c): round(med(s, c) - EU[(s, c)], 2) for (s, c) in EU}
for (s, c), v in d.items():
    need(abs(med(s, c) - EU[(s, c)] - v) < 0.02, f"benchmark diff {s} {c}")
need(d[("D_GE4", "IND")] == 7.07 and d[("D_GE4", "SERV")] == 1.55 and d[("D_GE4", "PUB")] == 3.01
     and d[("D_GE4", "CON")] == -0.39, f"D_GE4 diffs {[(k, v) for k, v in d.items() if k[0] == 'D_GE4']}")
need(d[("FAT", "PUB")] == 4.63 and d[("FAT", "IND")] == 2.70 and d[("FAT", "CON")] == 0.82
     and d[("FAT", "AGR")] == -1.33, f"FAT diffs {[(k, v) for k, v in d.items() if k[0] == 'FAT']}")


def pct(x):
    return f"{x:.2f}%"


NEW_S10 = (
    "Table S10 extends the country-level 2024 table to all 13 working-environment categories in both severity "
    "categories, with Wilson 95% intervals. As a descriptive reference, the 2024 country medians in the restricted "
    "main sample were of the same order as the Eurostat 2023 EU aggregate: the median non-fatal share was 7.07 "
    "percentage points higher for industrial premises (39.07% vs 32.0%), 1.55 points higher for commercial services "
    "and office areas (19.35% vs 17.8%), 3.01 points higher for public areas (13.21% vs 10.2%) and 0.39 points lower "
    "for construction sites (9.81% vs 10.2%). The median fatal share was 4.63 points higher for public areas "
    "(29.63% vs 25.0%), 2.70 points higher for industrial premises (22.50% vs 19.8%), 0.82 points higher for "
    "construction sites (17.72% vs 16.9%) and 1.33 points lower for agricultural areas (9.27% vs 10.6%) (Eurostat, "
    "2025). The EU aggregate refers to 2023 and the country medians to 2024, so this benchmark is descriptive and "
    "not a formal contrast."
)
assert pct(med("D_GE4", "IND")) == "39.07%" and pct(med("D_GE4", "SERV")) == "19.35%" and pct(med("D_GE4", "PUB")) == "13.21%"
assert pct(med("D_GE4", "CON")) == "9.81%" and pct(med("FAT", "PUB")) == "29.63%" and pct(med("FAT", "IND")) == "22.50%"
assert pct(med("FAT", "CON")) == "17.72%" and pct(med("FAT", "AGR")) == "9.27%"
text = rep(text, OLD_S10, NEW_S10, "3.2 benchmark")

# ---- P1-1 reference in Section 3.5 (line 113) ----
OLD_S5 = "both for construction sites in 2014 under S5_ninfo10_fat10)"
NEW_S5 = (
    "both for construction sites in 2014 under S5_ninfo10_fat10, the scenario combining a no-information "
    "cut-off of 0.10 with a fatal threshold of 10)"
)
text = rep(text, OLD_S5, NEW_S5, "3.5 S5 mapping")

# ---- P2-3 supplementary guide in availability statement (line 155) ----
OLD_AV = (
    "Derived datasets, analysis scripts, result files, figure source data and the supplementary tables (including "
    "Supplementary Tables S11 to S13) are available in the public repository "
    "https://github.com/wangchengxuanjunhui/eurostat-esaw-work-environment."
)
NEW_AV = (
    OLD_AV + " Supplementary material comprises four files: Tables S2 to S9 with Supplementary Sections S1 to S3 in "
    "Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md, Tables S11 to S13 in "
    "Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md, Table S10 in Table_S10_country_level_all13_2024.md and its "
    "csv version, and Table S1 with its codebook in Eurostat_WorkEnv_Table_S1.docx and .pdf and "
    "Table_S1_codebook.md."
)
text = rep(text, OLD_AV, NEW_AV, "availability guide")

# ---- P1-3 Table 3 note (line 298) ----
OLD_K = "tail counts k and zero-difference countries for all 13 categories are given in Supplementary Table S11)"
NEW_K = (
    "the observed tail counts for the three primary outcomes were k = 256 of 32,768 in 2024, and in 2014 k = 512 "
    "for public areas and k = 2,816 for construction sites and industrial premises out of 131,072, and tail counts "
    "and zero-difference countries for all 13 categories are given in Supplementary Table S11)"
)
text = rep(text, OLD_K, NEW_K, "Table 3 note k")

# ---- P2-1 Figure 5 caption (line 437) ----
OLD_F5 = "Dashed vertical lines mark the count-weighted aggregate share for that category and severity."
NEW_F5 = OLD_F5 + " Panels are titled A to F."
text = rep(text, OLD_F5, NEW_F5, "Figure 5 caption panel letters")

# line diff vs v0.18: exactly 7 changed lines (1, 65, 93, 113, 155, 298, 437)
a = raw.split("\n")
b = text.split("\n")
need(len(a) == len(b), "line count changed")
diff_idx = [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y]
need(diff_idx == [1, 65, 93, 113, 155, 298, 437], f"diff lines {diff_idx}")

# global assertions
need("DRAFT v0.18" not in text and "DRAFT v0.17" not in text, "stale draft marker")
need(text.count("DRAFT v0.19") == 1, "v0.19 marker count")
need(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "6 tables")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
need("Scenario S1 lowered the no-information cut-off to 0.10" in text, "S1 map")
need("S6 combined 0.30 with 30" in text, "S6 map")
need("seed 20261224 for the mean statistic and seed 20261225 for the median statistic" in text, "perm seeds")
need("256 of 32,768 in 2024" in text and "512 for public areas" in text and "2,816 for construction sites" in text, "tail k note")
need("Panels are titled A to F." in text, "panel letters")
need("Supplementary material comprises four files" in text, "supp guide")
need("Table 7" not in text, "Table 7 remains")
chk.update({
    "chars": len(text),
    "lines": text.count("\n") + 1,
    "diff_chars_vs_v18": len(text) - len(raw),
    "diff_lines": diff_idx,
    "benchmark_diffs": {f"{s}_{c}": v for (s, c), v in d.items()},
    "fails": chk["fails"],
})

if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.19.md", "w", encoding="utf-8").write(text)
    capf = S3 / "figures" / "Figure5_caption.md"
    cap = io.open(capf, encoding="utf-8").read()
    if "Panels are titled A to F." not in cap:
        io.open(capf, "w", encoding="utf-8").write(cap.rstrip("\n") + " Panels are titled A to F.\n")
json.dump(chk, open(S3 / "make_v19_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

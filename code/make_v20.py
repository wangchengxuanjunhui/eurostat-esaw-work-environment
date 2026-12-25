# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.20.md from v0.19 (round-010 candidate 1, hsw_ph3_02).

Responds to Gate B v0.19 re-review (对抗自审_v019.md):
  P1-1 benchmark differences now carry shifted bootstrap 95% intervals and the
       limitation (fixed external reference, no formal benchmark table) is explicit.
  P1-2 Section 4 change wording softened to "no change in composition was detected".
  P2-1 Table 6 note states that only the three focus categories are tabulated and
       points to Supplementary Tables S10 and S13 for the remaining categories.
  P2-3 Availability statement separates the four data and table file groups from
       the STROBE checklist and the figure files.
P2-2 (Table S12 note repeats S0 to S6 definitions) is handled in the supplementary
file by make_supp_v20.py. Only lines 1, 93, 135, 155 and 423 change in the
manuscript; v0.19 is left untouched.
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
raw = io.open(S3 / "Manuscript_draft_v0.19.md", encoding="utf-8").read()
R = json.load(open(S2 / "results_main_restricted_v09.json", encoding="utf-8"))
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


def rep(text, old, new, tag, count=1):
    need(text.count(old) == count, f"{tag}: count={text.count(old)}")
    return text.replace(old, new, count) if text.count(old) == count else text


def fnum(x):
    """Two-decimal number with U+2212 for negatives and no plus sign."""
    s = f"{x:.2f}"
    return s.replace("-", "\u2212")


lines = raw.split("\n")
need(len(lines) == 438 and lines[-1] == "", f"v0.19 line count {len(lines)}")
need(lines[0].startswith("> **DRAFT v0.19"), "header v0.19 anchor")

NEW_HEADER = (
    "> **DRAFT v0.20 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.19 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.20 adds bootstrap-shifted intervals and an explicit benchmark limitation "
    "to the Eurostat 2023 EU aggregate reference in Section 3.2, softens the 2014 to 2024 change wording in Section 4 to no "
    "detected change, states in the Table 6 note that only the three focus categories are tabulated and points to Supplementary "
    "Tables S10 and S13 for the remaining categories, repeats the S0 to S6 scenario definitions in the note of Supplementary "
    "Table S12, and distinguishes the four data and table supplementary file groups from the STROBE checklist and the figure files "
    "in the availability statement. Harvard author-date citations, 6 tables, 5 figure legends, 3 Safety Science self-citations. "
    "Descriptive ecological analysis; no causal claims."
)
lines[0] = NEW_HEADER
text = "\n".join(lines)

# ---- P1-1 intervals and limitation in Section 3.2 (line 93) ----
EU = {("D_GE4", "IND"): 32.0, ("D_GE4", "SERV"): 17.8, ("D_GE4", "PUB"): 10.2, ("D_GE4", "CON"): 10.2,
      ("FAT", "PUB"): 25.0, ("FAT", "IND"): 19.8, ("FAT", "CON"): 16.9, ("FAT", "AGR"): 10.6}


def cell(sev, cat):
    c = R["main_composition"]["2024"][sev][cat]
    med = c["median"] * 100
    lo = c["ci95"][0] * 100 - EU[(sev, cat)]
    hi = c["ci95"][1] * 100 - EU[(sev, cat)]
    return med, lo, hi


iv = {}
for k in EU:
    med, lo, hi = cell(*k)
    iv[k] = (med, lo, hi)
    need(abs(med - round(med, 2)) < 0.005, f"median rounding {k} {med}")
    need(lo <= 0 <= hi if ("D_GE4", "PUB") != k else lo > 0, f"interval side {k} {lo} {hi}")

EXPECT = {
    ("D_GE4", "IND"): (39.07, -0.58, 10.56),
    ("D_GE4", "SERV"): (19.35, -1.63, 1.79),
    ("D_GE4", "PUB"): (13.21, 0.85, 7.38),
    ("D_GE4", "CON"): (9.81, -3.43, 2.96),
    ("FAT", "PUB"): (29.63, -0.60, 7.50),
    ("FAT", "IND"): (22.50, -4.99, 6.47),
    ("FAT", "CON"): (17.72, -2.84, 6.30),
    ("FAT", "AGR"): (9.27, -3.10, 4.21),
}
for k, (em, elo, ehi) in EXPECT.items():
    m, lo, hi = iv[k]
    need(abs(round(m, 2) - em) < 1e-9 and abs(round(lo, 2) - elo) < 1e-9 and abs(round(hi, 2) - ehi) < 1e-9,
         f"interval value {k}: {m:.2f} {lo:.2f} {hi:.2f}")

OLD_BENCH = (
    "As a descriptive reference, the 2024 country medians in the restricted main sample were of the same order as the "
    "Eurostat 2023 EU aggregate: the median non-fatal share was 7.07 percentage points higher for industrial premises "
    "(39.07% vs 32.0%), 1.55 points higher for commercial services and office areas (19.35% vs 17.8%), 3.01 points higher "
    "for public areas (13.21% vs 10.2%) and 0.39 points lower for construction sites (9.81% vs 10.2%). The median fatal "
    "share was 4.63 points higher for public areas (29.63% vs 25.0%), 2.70 points higher for industrial premises "
    "(22.50% vs 19.8%), 0.82 points higher for construction sites (17.72% vs 16.9%) and 1.33 points lower for agricultural "
    "areas (9.27% vs 10.6%) (Eurostat, 2025). The EU aggregate refers to 2023 and the country medians to 2024, so this "
    "benchmark is descriptive and not a formal contrast."
)

d = {
    ("D_GE4", "IND"): ("7.07 percentage points higher for industrial premises", "7.07", "32.0"),
    ("D_GE4", "SERV"): ("1.55 points higher for commercial services and office areas", "1.55", "17.8"),
    ("D_GE4", "PUB"): ("3.01 points higher for public areas", "3.01", "10.2"),
    ("D_GE4", "CON"): ("0.39 points lower for construction sites", "0.39", "10.2"),
    ("FAT", "PUB"): ("4.63 points higher for public areas", "4.63", "25.0"),
    ("FAT", "IND"): ("2.70 points higher for industrial premises", "2.70", "19.8"),
    ("FAT", "CON"): ("0.82 points higher for construction sites", "0.82", "16.9"),
    ("FAT", "AGR"): ("1.33 points lower for agricultural areas", "1.33", "10.6"),
}


def bench_phrase(k, first):
    med, lo, hi = iv[k]
    label = d[k][0]
    ev = EU[k]
    if first:
        tail = f"; bootstrap 95% CI of the median shifted by the reference value {fnum(lo)} to {fnum(hi)} points)"
    else:
        tail = f"; shifted CI {fnum(lo)} to {fnum(hi)} points)"
    return f"{label} ({fnum(med)}% vs {ev}%{tail}"


NEW_BENCH = (
    "As a descriptive reference, the 2024 country medians in the restricted main sample were of the same order as the "
    "Eurostat 2023 EU aggregate: the median non-fatal share was "
    + bench_phrase(("D_GE4", "IND"), True)
    + ", " + bench_phrase(("D_GE4", "SERV"), False)
    + ", " + bench_phrase(("D_GE4", "PUB"), False)
    + " and " + bench_phrase(("D_GE4", "CON"), False)
    + ". The median fatal share was "
    + bench_phrase(("FAT", "PUB"), False).replace("; shifted CI", "; shifted CI")
    + ", " + bench_phrase(("FAT", "IND"), False)
    + ", " + bench_phrase(("FAT", "CON"), False)
    + " and " + bench_phrase(("FAT", "AGR"), False)
    + " (Eurostat, 2025). Seven of the eight shifted intervals included zero; only the interval for public areas under "
    "D_GE4 lay entirely above the reference. The EU aggregate is a single published value without a reported sampling "
    "variance and refers to 2023 while the country medians refer to 2024, so these intervals express only the bootstrap "
    "uncertainty of the country median around a fixed reference; there is no formal country-level benchmark table or "
    "formal test, and the contrasts remain descriptive."
)
text = rep(text, OLD_BENCH, NEW_BENCH, "3.2 benchmark intervals")

# ---- P1-2 change wording in Section 4 (line 135) ----
OLD_CHG = "The 2014 to 2024 change in composition was small."
NEW_CHG = "Between 2014 and 2024 no change in composition was detected."
text = rep(text, OLD_CHG, NEW_CHG, "4 change wording")
OLD_SHIFT = "could each produce a shift of this size."
NEW_SHIFT = "could each produce a change of the observed magnitude."
text = rep(text, OLD_SHIFT, NEW_SHIFT, "4 shift wording")

# ---- P2-3 availability statement (line 155) ----
OLD_AV_HEAD = "Supplementary material comprises four files: Tables S2 to S9"
NEW_AV_HEAD = "Supplementary material comprises four data and table file groups: Tables S2 to S9"
text = rep(text, OLD_AV_HEAD, NEW_AV_HEAD, "availability four groups")
OLD_AV_TAIL = (
    "and Table S1 with its codebook in Eurostat_WorkEnv_Table_S1.docx and .pdf and Table_S1_codebook.md."
)
NEW_AV_TAIL = (
    OLD_AV_TAIL + " The STROBE checklist and the figure files with their source data and captions are supplementary "
    "items provided separately in the public repository."
)
text = rep(text, OLD_AV_TAIL, NEW_AV_TAIL, "availability separate items")

# ---- P2-1 Table 6 note (line 423) ----
OLD_NOTE6 = "Note. Shares are percentages of the 13-category sum of the country"
NEW_NOTE6 = (
    "Note. Table 6 reports the three focus working-environment categories (public areas, construction sites and "
    "industrial premises) for all 28 countries in the full valid sample; the remaining ten categories for all 28 "
    "countries are reported in Supplementary Table S10, and the eight leading categories (including these three) in "
    "Supplementary Table S13. Shares are percentages of the 13-category sum of the country"
)
text = rep(text, OLD_NOTE6, NEW_NOTE6, "Table 6 note pointer")

# line diff vs v0.19: exactly 5 changed lines (1, 93, 135, 155, 423)
a = raw.split("\n")
b = text.split("\n")
need(len(a) == len(b), "line count changed")
diff_idx = [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y]
need(diff_idx == [1, 93, 135, 155, 423], f"diff lines {diff_idx}")

# global assertions
need("DRAFT v0.19" not in text and "DRAFT v0.18" not in text and "DRAFT v0.17" not in text, "stale draft marker")
need(text.count("DRAFT v0.20") == 1, "v0.20 marker count")
need(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "6 tables")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
need("Seven of the eight shifted intervals included zero" in text, "interval count")
need("there is no formal country-level benchmark table or formal test" in text, "benchmark limitation")
need("The 2014 to 2024 change in composition was small." not in text, "old change wording")
need("could each produce a shift of this size" not in text, "old shift wording")
need("Supplementary material comprises four data and table file groups" in text, "availability groups")
need("The STROBE checklist and the figure files with their source data and captions are supplementary items provided separately in the public repository." in text, "availability separate")
need("Note. Table 6 reports the three focus working-environment categories" in text, "t6 note")
need("Table 7" not in text, "Table 7 remains")
chk.update({
    "chars": len(text),
    "lines": text.count("\n") + 1,
    "diff_chars_vs_v19": len(text) - len(raw),
    "diff_lines": diff_idx,
    "shifted_intervals": {f"{s}_{c}": [round(iv[(s, c)][1], 2), round(iv[(s, c)][2], 2)] for (s, c) in EU},
    "fails": chk["fails"],
})

if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.20.md", "w", encoding="utf-8").write(text)
json.dump(chk, open(S3 / "make_v20_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

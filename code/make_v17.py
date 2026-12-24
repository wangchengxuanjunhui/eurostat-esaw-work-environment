# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.17.md from v0.16 (round-010 candidate 1, hsw_ph3_02).

Responds to Gate B v0.16 re-review P1-1, P1-2, P1-3, P1-4 (Table 7 part), P2-1, P2-2, P2-3, P2-4:
  P1-1 / P2-1 / P2-2: Table 3 note states the permutation statistic (median paired
        difference), the zero-difference rule (zero stays zero, all 2^n assignments
        retained) and the tie rule (|median| >= |observed| enters the tail); Table S11
        in Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md gives tail counts k /
        32,768 (2024) and k / 131,072 (2014) for all 13 categories.
  P1-2: threshold sensitivity (7 scenarios; 10/20/30% no-information cut-off and
        10/20/30 fatal 13-category sum threshold) added to Methods Section 2.3,
        Results Section 3.5 and Supplementary Table S12.
  P1-3: Section 3.5 now states the number of tied countries for every 2014 to 2024
        change count (from results_stage2.json n_up / n_down / n_zero).
  P1-4 (Table 7 part): Table 7 (eight leading categories, 28 countries) is moved to
        the Supplementary Material as Table S13; main text keeps 6 tables.
  P2-4: Section 2.2 names an example of a negative residual share (Netherlands 2021).
v0.16 is left untouched.
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
raw = io.open(S3 / "Manuscript_draft_v0.16.md", encoding="utf-8").read()
text = raw
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


def rep(text, old, new, tag, count=1):
    need(text.count(old) == count, f"{tag}: count={text.count(old)}")
    return text.replace(old, new, count) if text.count(old) == count else text


R = json.load(open(S2 / "results_main_restricted_v09.json", encoding="utf-8"))
P = json.load(open(S2 / "results_main_exact_perm_v017.json", encoding="utf-8"))
T = json.load(open(S2 / "results_threshold_sensitivity_v017.json", encoding="utf-8"))
S2R = json.load(open(S2 / "results_stage2.json", encoding="utf-8"))

# ---------------- header ----------------
lines = raw.split("\n")
need(len(lines) == 508 and lines[-1] == "", f"v0.16 line count {len(lines)}")
need(lines[0].startswith("> **DRAFT v0.16"), "header v0.16 anchor")
lines[0] = (
    "> **DRAFT v0.17 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.16 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.17 adds the exact sign-flip permutation tail counts and the zero-difference and tie rules "
    "(Table 3 note; Supplementary Table S11), the threshold sensitivity analysis under alternative no-information and fatal-count thresholds "
    "(Supplementary Table S12), the number of tied countries for every 2014 to 2024 change count in Section 3.5, and moves the eight-category "
    "country-level table to the Supplementary Material as Table S13. Harvard author-date citations, 6 tables, 5 figure legends, "
    "3 Safety Science self-citations. Descriptive ecological analysis; no causal claims."
)
text = "\n".join(lines)

# ---------------- P2-4 residual negative example ----------------
text = rep(
    text,
    "Where the coverage ratio exceeded 100%, the residual share (one minus the coverage ratio minus the no-information share) was negative by construction; the residual was retained unchanged rather than truncated to zero.",
    "Where the coverage ratio exceeded 100%, the residual share (one minus the coverage ratio minus the no-information share) was negative by construction (for example, FAT for the Netherlands in 2021, coverage ratio 1.04); the residual was retained unchanged rather than truncated to zero.",
    "P2-4 residual example",
)

# ---------------- P1-1 / P2-2 methods: exact permutation rules ----------------
text = rep(
    text,
    "a paired sign-flip permutation test (20,000 permutations, or exact enumeration of all sign assignments for the complete-pair main samples in Table 3) and the sign test, all two-sided;",
    "a paired sign-flip permutation test (20,000 permutations, or exact enumeration of all sign assignments for the complete-pair main samples in Table 3) and the sign test, all two-sided; for the exact tests the statistic was the median of the paired differences, zero differences remained zero under either sign and all 2^n sign assignments were retained with full multiplicity, and assignments whose absolute median was at least the absolute observed median (tolerance 1e-12) were counted in the two-sided tail (Supplementary Table S11);",
    "P1-1 methods perm rules",
)

# ---------------- P1-2 methods: threshold sensitivity ----------------
text = rep(
    text,
    "their definitions and all sensitivity analyses are given in the Supplementary Material (Supplementary Section S3; Tables S2–S4 and S7–S9).",
    "their definitions and all sensitivity analyses are given in the Supplementary Material (Supplementary Section S3; Tables S2–S4 and S7–S9). "
    "Threshold sensitivity analyses recomputed the restricted main sample, its 13-category medians and the three primary paired differences under alternative no-information share cut-offs (0.10 and 0.30) and fatal 13-category sum thresholds (10 and 30), singly and combined (Supplementary Table S12); the primary scenario was unchanged (no-information share of at most 0.20 and fatal 13-category sum of at least 20).",
    "P1-2 methods threshold sensitivity",
)

# ---------------- P1-3 Section 3.5 tie counts ----------------
CH = S2R["change_2014_2024"]


def zero_of(sev, cat):
    return CH[sev][cat]["n_zero"]


need(zero_of("D_GE4", "IND") == 1, "tie D_GE4 IND")
need(zero_of("D_GE4", "HLTH") == 2, "tie D_GE4 HLTH")
need(zero_of("D_GE4", "SERV") == 1, "tie D_GE4 SERV")
need(zero_of("D_GE4", "HOM_IN") == 0, "tie D_GE4 HOM_IN")
need(zero_of("D_GE4", "CON") == 0 and zero_of("D_GE4", "PUB") == 0, "tie D_GE4 CON PUB")
need(zero_of("D_GE4", "AGR") == 1, "tie D_GE4 AGR")
need(zero_of("FAT", "CON") == 1, "tie FAT CON")
need(zero_of("FAT", "PUB") == 2 and zero_of("FAT", "AGR") == 1, "tie FAT PUB AGR")

text = rep(text, "11 countries increasing and 13 decreasing", "11 countries increasing, 13 decreasing and 1 unchanged", "tie IND D_GE4")
text = rep(text, "17 countries increasing, 6 decreasing;", "17 countries increasing, 6 decreasing and 2 unchanged;", "tie HLTH D_GE4")
text = rep(text, "16 increasing, 8 decreasing;", "16 increasing, 8 decreasing and 1 unchanged;", "tie SERV D_GE4")
text = rep(text, "19 increasing, 6 decreasing;", "19 increasing, 6 decreasing and 0 unchanged;", "tie HOM_IN D_GE4")
text = rep(
    text,
    "construction sites (−0.53; 10 increasing, 15 decreasing), public areas (−0.50; 10 increasing, 15 decreasing) and agricultural areas (−0.31; 9 increasing, 15 decreasing).",
    "construction sites (−0.53; 10 increasing, 15 decreasing and 0 unchanged), public areas (−0.50; 10 increasing, 15 decreasing and 0 unchanged) and agricultural areas (−0.31; 9 increasing, 15 decreasing and 1 unchanged).",
    "tie CON PUB AGR D_GE4",
)
text = rep(text, "with 15 countries increasing and 9 decreasing", "with 15 countries increasing, 9 decreasing and 1 unchanged", "tie CON FAT")
text = rep(
    text,
    "public areas changed by −1.25 points (9 increasing, 14 decreasing) and agricultural areas by +0.89 (13 increasing, 11 decreasing)",
    "public areas changed by −1.25 points (9 increasing, 14 decreasing and 2 unchanged) and agricultural areas by +0.89 (13 increasing, 11 decreasing and 1 unchanged)",
    "tie PUB AGR FAT",
)

# ---------------- P1-2 results: threshold sensitivity sentence ----------------
rng = {"2024": {"PUB": (13.00, 15.50), "CON": (8.79, 11.31), "IND": (-19.68, -18.60)},
       "2014": {"PUB": (13.80, 17.26), "CON": (8.25, 8.34), "IND": (-20.92, -18.36)}}
samp = {"2024": {"D_GE4": (21, 26), "FAT": (13, 19), "PAIR": (12, 17)},
        "2014": {"D_GE4": (21, 24), "FAT": (15, 19), "PAIR": (15, 19)}}
SIDS = [s["id"] for s in T["scenarios"]]
for yr in ("2024", "2014"):
    for cat, (lo, hi) in rng[yr].items():
        vals = [round(T["by_scenario"][sid]["years"][yr]["paired"]["by_category"][cat]["median"] * 100, 2) for sid in SIDS]
        need(abs(min(vals) - lo) < 0.011, f"thr range {yr} {cat} min {min(vals)}")
        need(abs(max(vals) - hi) < 0.011, f"thr range {yr} {cat} max {max(vals)}")
    for key, (lo, hi) in samp[yr].items():
        vals = [T["by_scenario"][sid]["years"][yr]["n_" + key] for sid in SIDS]
        need(min(vals) == lo and max(vals) == hi, f"thr sample {yr} {key}")

old_anchor = "the 2014 adjusted differences were +18.18, +8.54 and −15.89 points (Table 4)."
new_anchor = (
    old_anchor +
    " Threshold sensitivity analyses gave the same direction in all seven scenarios in both years: in 2024 the median differences ranged from +13.00 to +15.50 points for public areas, from +8.79 to +11.31 for construction sites and from −19.68 to −18.60 for industrial premises; in 2014 the corresponding ranges were +13.80 to +17.26, +8.25 to +8.34 and −20.92 to −18.36 points. "
    "All scenario-level Wilcoxon p values and BH q values for the three primary outcomes were below 0.05 (largest p = 0.0191 and largest q = 0.031, both for construction sites in 2014 under S5_ninfo10_fat10); the 2024 scenarios included 21 to 26 countries for D_GE4, 13 to 19 for FAT and 12 to 17 complete pairs, and the 2014 scenarios 21 to 24, 15 to 19 and 15 to 19 (Supplementary Table S12)."
)
text = rep(text, old_anchor, new_anchor, "P1-2 results threshold sensitivity")

# ---------------- P1-1 Table 3 note ----------------
old_note = "perm p = exact two-sided paired sign-flip permutation p for the median difference (all 2^15 = 32,768 sign assignments in 2024 and 2^17 = 131,072 in 2014); q = Benjamini–Hochberg value within the 13 categories; CI = bootstrap 95% confidence interval for the median difference."
new_note = "perm p = exact two-sided paired sign-flip permutation p for the median paired difference (all 2^15 = 32,768 sign assignments in 2024 and 2^17 = 131,072 in 2014; zero differences remained zero under either sign and all sign assignments were retained; assignments whose absolute median was at least the observed absolute median, tolerance 1e-12, entered the tail; tail counts k and zero-difference countries for all 13 categories are given in Supplementary Table S11); q = Benjamini–Hochberg value within the 13 categories; CI = bootstrap 95% confidence interval for the median difference."
text = rep(text, old_note, new_note, "P1-1 Table 3 note")

# verify Table 3 perm p cells match v0.17 JSON
t3 = text.split("### Table 3.")[1].split("### Table 4.")[0]
ta = t3.split("**Panel B.")[0]
rows = [l for l in ta.split("\n") if l.startswith("| ") and not l.startswith("|---")][1:]
order3 = ["PUB", "CON", "IND", "AGR", "SERV", "HLTH", "HOM_IN", "SPRT", "WTR", "AIR", "UNDGRD", "HPR", "OTH"]
need(len(rows) == 13, f"t3 rows {len(rows)}")
for row, cat in zip(rows, order3):
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    need(len(cells) == 8, f"t3 cells {cat}")
    for yr, col in (("2024", 3), ("2014", 6)):
        exp = P["by_year"][yr]["by_category"][cat]["p_signflip_exact"]
        need(abs(float(cells[col]) - exp) < 1e-4, f"t3 perm {cat} {yr} {cells[col]} vs {exp}")

# ---------------- P1-4 Table 7 -> Supplementary Table S13 ----------------
text = rep(
    text,
    "Table 7 gives the country-level 2024 shares of the eight leading categories in both severity categories for all 28 countries in the full valid sample, with Wilson 95% intervals and denominators.",
    "Supplementary Table S13 gives the country-level 2024 shares of the eight leading categories in both severity categories for all 28 countries in the full valid sample, with Wilson 95% intervals and denominators.",
    "Table 7 -> S13 sentence",
)
lines = text.split("\n")
i0 = next(i for i, s in enumerate(lines) if s.startswith("### Table 7."))
i1 = next(i for i, s in enumerate(lines) if i > i0 and s.strip() == "---")
removed = lines[i0:i1]
need(len(removed) > 60, f"removed table7 block {len(removed)}")
need(any(s.startswith("**Panel A. Fatal accidents") for s in removed), "table7 block content")
del lines[i0:i1]
text = "\n".join(lines)
need("Table 7" not in text, "Table 7 remains in main text")
need("### Table 6." in text and "## Figure legends" in text, "table6/figure legends")

# ---------------- data availability mention ----------------
text = rep(
    text,
    "figure source data and the supplementary table are available in the public repository",
    "figure source data and the supplementary tables (including Supplementary Tables S11 to S13) are available in the public repository",
    "data availability S11-S13",
)

# ---------------- global assertions ----------------
need("DRAFT v0.16" not in text, "stale v0.16 marker")
need(text.count("DRAFT v0.17") == 1, "v0.17 marker count")
need(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "6 tables")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
need("Supplementary Table S11" in text, "S11 cited")
need("Supplementary Table S12" in text, "S12 cited")
need("Supplementary Table S13" in text, "S13 cited")
need("and 1 unchanged" in text and "and 2 unchanged" in text and "and 0 unchanged" in text, "tie wording")
for tagname in ("Supplementary Table S11", "Supplementary Table S12"):
    need(text.count(tagname) >= 1, f"{tagname} ref")
chk.update({"chars": len(text), "lines": text.count("\n") + 1, "diff_chars_vs_v16": len(text) - len(raw), "removed_table7_lines": len(removed), "fails": chk["fails"]})

if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.17.md", "w", encoding="utf-8").write(text)
json.dump(chk, open(S3 / "make_v17_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.27.md from v0.27.

Responds to Gate B v0.27 re-review (Minor revision):
- P1-1: sign-test p values added to Supplementary Table S18; the Section 3.5 pointer
  now matches the supplementary table content (sign-test p in S18; exact paired
  sign-flip permutation results for the 2024 and 2014 paired differences in S11).
- P2-1: shifted 95% interval method defined in Section 3.2 and in the Table S17 note.
- P2-2: fixed 25-country panel 2024 median shares and direction agreement moved from
  Section 3.5 to Supplementary Table S18 Panel D; one short sensitivity sentence kept.
- P2-3: duplicated reported-total median shares removed from Section 3.6 (Section 3.2
  now holds the single report of those medians).
- P2-4: same restricted country set count-weighted aggregate added to Section 3.2 as
  the closest same-coverage descriptive reference.
v0.27 is left untouched.
"""
import io
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"

raw = io.open(S3 / "Manuscript_draft_v0.27.md", encoding="utf-8").read()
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


BE = json.load(open(S2 / "results_benchmark_eu27_2024_v027.json", encoding="utf-8"))
CR = json.load(open(S2 / "results_change_restricted_v027.json", encoding="utf-8"))

need(lines[0].startswith("> **DRAFT v0.27"), "v0.27 header anchor")
need(len(lines) == 450, f"v0.27 line count {len(lines)}")

# ---------------------------------------------------------------- header
NEW_HEADER = (
    "> **DRAFT v0.28 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.27 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.28 adds sign-test p values for the 2014 to 2024 change analysis to "
    "Supplementary Table S18 and corrects the Section 3.5 pointer (P1-1), defines the shifted 95% interval method and adds the "
    "same restricted country set count-weighted aggregate in Section 3.2 (P2-1, P2-4), moves the fixed 25-country panel 2024 "
    "median shares and direction agreement from Section 3.5 to Supplementary Table S18 Panel D (P2-2) and removes the duplicated "
    "reported-total median shares from Section 3.6 (P2-3). Harvard author-date citations, 6 tables, 5 figure legends, "
    "3 Safety Science self-citations. Descriptive ecological analysis; no causal claims."
)
lines[0] = NEW_HEADER
raw = "\n".join(lines)

# ---------------------------------------------------------------- 3.2 shifted CI definition + same-set aggregate
DEF = (
    "Each shifted 95% interval was constructed by subtracting the 2024 EU27 aggregate value from both endpoints of the "
    "country-level bootstrap percentile interval of the country median (2,000 country resamples, seed 20261224); it describes "
    "the position of the country median relative to the fixed EU27 aggregate and is not a formal test, so an interval that "
    "includes zero does not indicate equivalence or no difference."
)
# same restricted country set count-weighted aggregate from BE JSON
NAME = {"IND": "industrial premises", "CON": "construction sites", "AGR": "agricultural areas",
        "SERV": "commercial services and office areas", "HLTH": "health and medical facilities",
        "PUB": "public areas"}
parts = []
for sev, n_exp, order in (("D_GE4", 25, ["IND", "SERV", "PUB", "CON", "HLTH"]),
                          ("FAT", 17, ["PUB", "IND", "CON", "AGR", "SERV"])):
    comp = BE["comparisons"][f"main_vs_eu27|{sev}"]
    agg = comp["restricted_country_aggregate_2024"]
    need(agg["n_countries"] == n_exp, f"same-set n {sev}")
    sh = {k: v * 100 for k, v in agg["share_sum13"].items()}
    ranked = sorted(sh, key=lambda k: -sh[k])[:5]
    need(ranked == order, f"same-set top5 order {sev} {ranked}")
    need(comp.get("top5_same_set") is True, f"top5_same_set flag {sev}")
    phrase = ", ".join(f"{sh[c]:.2f}% for {NAME[c]}" for c in order[:-1]) + f" and {sh[order[-1]]:.2f}% for {NAME[order[-1]]}"
    parts.append(phrase)
SAME_SET = (
    "As the closest same-coverage reference, the count-weighted aggregate of the same restricted country set "
    "(25 countries for D_GE4 and 17 for FAT) gave D_GE4 shares of " + parts[0] + " and FAT shares of " + parts[1] +
    "; the five leading categories and their order were the same as for the restricted main-sample medians. "
    "This same-set aggregate is also a descriptive summary that weights countries by recorded accident counts and is not a "
    "per-worker risk."
)

OLD_ROUND = ("Differences and shifted intervals were computed from unrounded values and are displayed to two decimals. "
             "The 2023 EU27 aggregate comparison is retained as a sensitivity reference in Supplementary Table S14.")
NEW_ROUND = ("Differences and shifted intervals were computed from unrounded values and are displayed to two decimals. "
             + DEF + " " + SAME_SET + " "
             "The 2023 EU27 aggregate comparison is retained as a sensitivity reference in Supplementary Table S14.")
text = rep(raw, OLD_ROUND, NEW_ROUND, "3.2 definition and same-set aggregate")

# ---------------------------------------------------------------- 3.5 sign-test pointer (P1-1)
OLD_PTR = ("Exact paired sign-flip permutation and sign-test results are reported in Supplementary Tables S11 and S18.")
NEW_PTR = ("Sign-test p values for the change analysis are reported in Supplementary Table S18, and exact paired sign-flip "
           "permutation results for the 2024 and 2014 paired differences are reported in Supplementary Table S11.")
text = rep(text, OLD_PTR, NEW_PTR, "3.5 sign-test pointer")

# ---------------------------------------------------------------- 3.5 fixed panel long sentence moved (P2-2)
OLD_FIXED = (
    "In the fixed panel of 25 countries, the 2024 median D_GE4 shares were 39.07% for industrial premises, 17.24% for "
    "commercial services and office areas, 13.21% for public areas, 9.81% for construction sites, 5.77% for health and "
    "medical facilities and 3.54% for agricultural areas; the corresponding FAT shares were 28.57%, 20.00%, 21.88%, 9.17%, "
    "3.80% and 0.00% for public areas, construction sites, industrial premises, agricultural areas, commercial services and "
    "office areas and health and medical facilities. The 2014 and 2024 paired differences had the same sign in 10 of 13 "
    "categories (Spearman ρ = 0.962). "
)
NEW_FIXED = (
    "In the 25-country fixed-panel sensitivity analysis, the 2024 median shares in both severity categories and the agreement "
    "in sign between the 2014 and 2024 paired differences (10 of 13 categories; Spearman ρ = 0.962) are reported in "
    "Supplementary Table S18. "
)
text = rep(text, OLD_FIXED, NEW_FIXED, "3.5 fixed panel sentence moved")

# ---------------------------------------------------------------- 3.6 duplicated reported-total medians removed (P2-3)
OLD_REP = (
    "With the official reported total as an alternative denominator (sensitivity analysis), the 2024 median D_GE4 shares "
    "were 34.35% for industrial premises, 18.34% for commercial services and office areas, 11.39% for public areas, 8.47% "
    "for construction sites and 5.50% for health and medical facilities, and the median FAT shares were 26.30%, 19.72%, "
    "18.17%, 7.85% and 3.27% for public areas, construction sites, industrial premises, agricultural areas and commercial "
    "services and office areas. Under the reported-total denominator the 2024 paired differences were +13.25 points for "
    "public areas, +9.02 for construction sites and −16.41 for industrial premises (Table 4). "
)
NEW_REP = (
    "Under the reported-total denominator (sensitivity analysis; median shares in Section 3.2), the 2024 paired differences "
    "were +13.25 points for public areas, +9.02 for construction sites and −16.41 for industrial premises (Table 4). "
)
text = rep(text, OLD_REP, NEW_REP, "3.6 reported-total duplicate removed")

# ---------------------------------------------------------------- snapshot pointer
text = rep(text, "v0.27 snapshot of this manuscript.", "v0.28 snapshot of this manuscript.", "snapshot v0.28")

# ---------------------------------------------------------------- structural assertions
need("DRAFT v0.27" not in text, "stale v0.27 marker")
need("DRAFT v0.28" in text.split("\n")[0], "v0.28 header")
need(text.count("### Table ") == 6, "6 tables")
need(text.count("**Figure ") == 5, "5 figure legends")
need("v0.27 snapshot" not in text, "old snapshot gone")
need("v0.28 snapshot" in text, "v0.28 snapshot present")
ic = text.find("## Abstract")
je = text.find("**Key words:**")
abs_para = [p.strip() for p in text[ic:je].split("\n") if p.strip() and not p.startswith("##") and not p.startswith("---")]
need(len(abs_para) == 1, f"abstract paragraphs {len(abs_para)}")
aw = len(abs_para[0].split())
need(aw == 199, f"abstract words expected 199 got {aw}")
need("Each shifted 95% interval was constructed by subtracting the 2024 EU27 aggregate value" in text, "shifted CI definition")
need("is not a formal test, so an interval that includes zero does not indicate equivalence or no difference." in text, "shifted CI non-test")
need("the count-weighted aggregate of the same restricted country set (25 countries for D_GE4 and 17 for FAT)" in text, "same-set aggregate sentence")
need("38.05% for industrial premises" in text and "27.36% for public areas" in text, "same-set aggregate values")
need("Sign-test p values for the change analysis are reported in Supplementary Table S18" in text, "3.5 sign-test pointer")
need("exact paired sign-flip permutation results for the 2024 and 2014 paired differences are reported in Supplementary Table S11" in text, "3.5 permutation pointer")
need("In the fixed panel of 25 countries, the 2024 median D_GE4 shares were 39.07%" not in text, "old fixed panel long sentence removed")
need("In the 25-country fixed-panel sensitivity analysis, the 2024 median shares in both severity categories" in text, "new fixed panel one-liner")
need("With the official reported total as an alternative denominator (sensitivity analysis), the 2024 median D_GE4 shares were 34.35%" not in text, "duplicated reported-total medians removed")
need("Under the reported-total denominator (sensitivity analysis; median shares in Section 3.2)" in text, "reported-total pointer to 3.2")
# sign-test p values present in S18
s18 = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S18.md", encoding="utf-8").read()
need("| 1.0000 |" in s18 and "| 0.0266 |" in s18 and "| 0.5811 |" in s18, "S18 sign-test p values")
for sev in ("D_GE4", "FAT"):
    for cat, x in CR["restricted_panel"][sev]["categories"].items():
        pass  # row-level checks live in check_v28.py

chk.update({
    "chars": len(text), "lines": text.count("\n") + 1, "diff_chars_vs_v27": len(text) - len(orig_raw),
    "abstract_words": aw, "fails": chk["fails"],
})
if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.28.md", "w", encoding="utf-8").write(text)
json.dump({"chars_ms": len(text), "lines_ms": text.count("\n") + 1, "abstract_words": aw,
           "diff_chars_vs_v27": len(text) - len(orig_raw), "fails": chk["fails"]},
          open(S3 / "make_v28_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

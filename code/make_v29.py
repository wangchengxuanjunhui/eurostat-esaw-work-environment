# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.29.md from v0.28.

Responds to Gate B v0.28 re-review (Major revision):
- P1-1: complete P2-2 by making the Section 3.5 fixed-panel sentence a pure pointer
  to Supplementary Table S18 Panel D (sign agreement 10 of 13 categories and
  Spearman rho = 0.962 details removed from the main text; also removed from
  the Discussion sentence).
- P1-2: compress the repeated set of paired differences across the Abstract,
  Sections 3.5 to 3.7 and the Discussion; the primary estimates stay once in
  Section 3.4 and Table 3 and the key main result stays in the Abstract and
  Conclusions; the secondary numbers are removed or replaced by pointers.
- P1-3: rewrite the Discussion prevention-planning sentence as a descriptive
  statement of composition differences (no prevention/inspection prioritisation).
- P2-2: state in Section 3.2 that zero-inclusion statements for shifted
  intervals are descriptive readings of the interval endpoints and not test
  results.
P2-1 (CSV versions) and P2-3 (supplementary index README) are deferred to the
submission-package / repository-sync steps and recorded in the gate record.
v0.28 is left untouched.
"""
import io
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"

raw = io.open(S3 / "Manuscript_draft_v0.28.md", encoding="utf-8").read()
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


need(lines[0].startswith("> **DRAFT v0.28"), "v0.28 header anchor")
need(len(lines) == 450, f"v0.28 line count {len(lines)}")

# ---------------------------------------------------------------- header
NEW_HEADER = (
    "> **DRAFT v0.29 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.28 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.29 turns the Section 3.5 fixed-panel sentence into a pure pointer to "
    "Supplementary Table S18 Panel D and removes the sign-agreement detail from the main text (P1-1), compresses the repeated "
    "paired-difference numbers across the Abstract, Sections 3.5 to 3.7 and the Discussion with pointers to Section 3.4 and "
    "Table 4 (P1-2), rewrites the Discussion sentence on prevention planning as a descriptive statement of composition "
    "differences (P1-3) and states in Section 3.2 that zero-inclusion statements for shifted intervals are descriptive "
    "readings and not test results (P2-2). Harvard author-date citations, 6 tables, 5 figure legends, 3 Safety Science "
    "self-citations. Descriptive ecological analysis; no causal claims."
)
lines[0] = NEW_HEADER
text = "\n".join(lines)

# ---------------------------------------------------------------- Abstract (P1-2)
OLD_AB = ("Within the 15 complete pairs, FAT exceeded D_GE4 by 15.50 points in public areas and 10.40 in construction "
          "sites and was 19.33 lower in industrial premises; across all 28 valid pairs the differences were 13.95, 10.86 "
          "and −16.70.")
NEW_AB = ("Within the 15 complete pairs, FAT exceeded D_GE4 by 15.50 points in public areas and 10.40 in construction "
          "sites and was 19.33 lower in industrial premises.")
text = rep(text, OLD_AB, NEW_AB, "abstract secondary pair numbers removed")

# ---------------------------------------------------------------- 3.2 P2-2 zero-inclusion wording
OLD_Z = ("it describes the position of the country median relative to the fixed EU27 aggregate and is not a formal test, "
         "so an interval that includes zero does not indicate equivalence or no difference.")
NEW_Z = ("it describes the position of the country median relative to the fixed EU27 aggregate and is not a formal test. "
         "Statements about whether a shifted interval includes or excludes zero are descriptive readings of the interval "
         "endpoints and not test results, and an interval that includes zero does not indicate equivalence or no "
         "difference.")
text = rep(text, OLD_Z, NEW_Z, "3.2 zero-inclusion non-test wording")

# ---------------------------------------------------------------- 3.5 P1-2 compression (first pair block)
OLD_35A = ("In the complete-pair main sample, the 2024 FAT minus D_GE4 differences were +15.50 points for public areas, "
           "+10.40 for construction sites and −19.33 for industrial premises (p = 0.0008, 0.0022 and 0.0022); the full "
           "valid sample gave +13.95, +10.86 and −16.70 points, the reported-total denominator +13.25, +9.02 and −16.41 "
           "points, the subset with a reported fatal total of at least 20 (22 pairs) +15.07, +9.60 and −16.70 points, and "
           "excluding all break-flagged country-years (264 pooled pairs) +15.33, +9.10 and −18.04 points.")
NEW_35A = ("Relative to the primary complete-pair and full valid sample estimates reported in Section 3.4, the "
           "reported-total denominator gave +13.25, +9.02 and −16.41 points, the subset with a reported fatal total of at "
           "least 20 (22 pairs) +15.07, +9.60 and −16.70 points, and excluding all break-flagged country-years (264 "
           "pooled pairs) +15.33, +9.10 and −18.04 points.")
text = rep(text, OLD_35A, NEW_35A, "3.5 paired differences compressed")

# ---------------------------------------------------------------- 3.5 P1-1 pure pointer to S18 Panel D
OLD_FIX = ("In the 25-country fixed-panel sensitivity analysis, the 2024 median shares in both severity categories and the "
           "agreement in sign between the 2014 and 2024 paired differences (10 of 13 categories; Spearman ρ = 0.962) are "
           "reported in Supplementary Table S18.")
NEW_FIX = ("In the 25-country fixed-panel sensitivity analysis, the 2024 median shares in both severity categories and the "
           "agreement in sign between the 2014 and 2024 paired differences are reported in Supplementary Table S18 "
           "Panel D.")
text = rep(text, OLD_FIX, NEW_FIX, "3.5 fixed-panel pure pointer")

# ---------------------------------------------------------------- 3.5 count-weighted sentence to 3.6 pointer
OLD_CW = ("With the fatal total as weight in 2024, the count-weighted mean paired difference was +17.34 points for public "
          "areas, +8.30 for construction sites and −12.90 for industrial premises.")
NEW_CW = ("The count-weighted paired differences are reported in Section 3.6 and Table 4.")
text = rep(text, OLD_CW, NEW_CW, "3.5 count-weighted pointer")

# ---------------------------------------------------------------- 3.5 standardisation comparison pointer
OLD_STD = ("against unadjusted full-sample +13.95, +10.86 and −16.70 points; the 2014 adjusted differences were +18.18, "
           "+8.54 and −15.89 points (Table 4).")
NEW_STD = ("against the unadjusted full-sample estimates in Section 3.4; the 2014 adjusted differences were +18.18, "
           "+8.54 and −15.89 points (Table 4).")
text = rep(text, OLD_STD, NEW_STD, "3.5 standardised comparison pointer")

# ---------------------------------------------------------------- 3.6 reported-total pointer
OLD_36 = ("Under the reported-total denominator (sensitivity analysis; median shares in Section 3.2), the 2024 paired "
          "differences were +13.25 points for public areas, +9.02 for construction sites and −16.41 for industrial "
          "premises (Table 4).")
NEW_36 = ("Under the reported-total denominator (sensitivity analysis; median shares in Section 3.2), the 2024 paired "
          "differences are reported in Section 3.5 and Table 4.")
text = rep(text, OLD_36, NEW_36, "3.6 reported-total pointer")

# ---------------------------------------------------------------- 3.7 complete-pair sentence pointer
OLD_37 = ("Within the 15 complete pairs, the 2024 FAT minus D_GE4 difference was +15.50 points for public areas "
          "(p = 0.0008), +10.40 for construction sites (p = 0.0022) and −19.33 for industrial premises (p = 0.0022); the "
          "2014 values in the 17 complete pairs were +15.91, +8.25 and −18.71 points.")
NEW_37 = ("The paired differences for the 2024 and 2014 complete pairs are reported in Section 3.4 and Table 3.")
text = rep(text, OLD_37, NEW_37, "3.7 complete-pair pointer")

# ---------------------------------------------------------------- Discussion L137 compression
OLD_D1 = ("Within the same country-year, the primary paired estimator (complete pairs, 15 pairs in 2024) showed that the "
          "fatal profile exceeded the non-fatal profile by 15.50 percentage points for public areas and 10.40 points for "
          "construction sites, and was 19.33 points lower for industrial premises; in the full valid sample (28 pairs), "
          "the corresponding differences were +13.95 points for public areas, +10.86 for construction sites and −16.70 "
          "for industrial premises.")
NEW_D1 = ("Within the same country-year, the primary paired estimator (complete pairs, 15 pairs in 2024) showed that the "
          "fatal profile exceeded the non-fatal profile for public areas and construction sites and was lower for "
          "industrial premises (Section 3.4 and Table 3).")
text = rep(text, OLD_D1, NEW_D1, "discussion primary pair numbers compressed")

# ---------------------------------------------------------------- Discussion L139 compression
OLD_D2 = ("The count-weighted paired differences (+17.34, +8.30 and −12.90 points for public areas, construction sites "
          "and industrial premises) agreed in sign and were similar in size to the full-sample median estimator A "
          "(+13.95, +10.86 and −16.70 points), so the country-level and count-weighted summaries describe the same "
          "ordering and a wide country distribution rather than a homogeneous contributing-country profile.")
NEW_D2 = ("The count-weighted paired differences agreed in sign and were similar in size to the full-sample median "
          "estimator A (Table 4 and Sections 3.4 and 3.6), so the country-level and count-weighted summaries describe the "
          "same ordering and a wide country distribution rather than a homogeneous contributing-country profile.")
text = rep(text, OLD_D2, NEW_D2, "discussion count-weighted numbers compressed")

# ---------------------------------------------------------------- Discussion L143 standardised sentence
OLD_D3 = ("(+15.78, +7.23 and −12.56 points), narrowing the construction-site difference from 10.86 to 7.23 points and "
          "the industrial-premises deficit from 16.70 to 12.56 points; the remaining contrast cannot be separated from "
          "sector-level differences in reporting or in within-sector composition.")
NEW_D3 = ("(+15.78, +7.23 and −12.56 points), narrowing the construction-site difference and the industrial-premises "
          "deficit relative to the unadjusted estimates in Section 3.4; the remaining contrast cannot be separated from "
          "sector-level differences in reporting or in within-sector composition.")
text = rep(text, OLD_D3, NEW_D3, "discussion standardised numbers compressed")

# ---------------------------------------------------------------- Discussion L145 sign agreement pointer
OLD_D4 = ("The 2014 and 2024 paired differences had the same sign in 10 of 13 categories, with a high rank correlation "
          "(ρ = 0.962), and the order of the 13 categories had a rank correlation of ρ = 0.978 between the two years for "
          "both severity categories.")
NEW_D4 = ("The sign agreement between the 2014 and 2024 paired differences is reported in Supplementary Table S18 "
          "Panel D, and the order of the 13 categories had a rank correlation of ρ = 0.978 between the two years for "
          "both severity categories.")
text = rep(text, OLD_D4, NEW_D4, "discussion sign agreement pointer")

# ---------------------------------------------------------------- Discussion L147 paired differences pointer
OLD_D5 = ("The country median FAT public-area share was 29.63% in the restricted main sample of 17 countries, 27.14% in "
          "the full valid sample of 28 countries and 28.57% in the fixed 25-country panel; the 2024 paired differences "
          "were +15.50, +13.95 and +15.07 points for public areas and +10.40, +10.86 and +9.60 points for construction "
          "sites in the complete-pair main, full-sample and fat_ge20 samples.")
NEW_D5 = ("The country median FAT public-area share was 29.63% in the restricted main sample of 17 countries, 27.14% in "
          "the full valid sample of 28 countries and 28.57% in the fixed 25-country panel, and the paired differences in "
          "the complete-pair main, full-sample and fat_ge20 samples are reported in Section 3.4 and Table 4.")
text = rep(text, OLD_D5, NEW_D5, "discussion small-count pair numbers compressed")

# ---------------------------------------------------------------- Discussion L151 P1-3 descriptive wording
OLD_PREV = ("These descriptive contrasts do not identify the causes of the differences between fatal and non-fatal "
            "accidents and cannot be used to estimate the effect of any prevention or inspection measure. They locate the "
            "working environments that account for a larger share of recorded fatal than of non-fatal accidents within "
            "the same country-year. For prevention planning and inspection targeting, that composition difference "
            "points to public areas, construction sites and agricultural areas as environments whose contribution to "
            "the fatal accident mix is relatively high, while industrial premises, commercial services and office areas "
            "account for a larger share of non-fatal accidents. Any review of place-specific prevention or inspection "
            "content would require accident mechanism, exposure and employment-denominator data that the present "
            "aggregated source does not provide, and the present results neither evaluate an intervention nor "
            "attribute differences to a specific cause or to national policy.")
NEW_PREV = ("These descriptive contrasts do not identify the causes of the differences between fatal and non-fatal "
            "accidents and cannot be used to estimate the effect of any prevention or inspection measure. The "
            "composition differences show that public areas, construction sites and agricultural areas account for a "
            "larger share of the fatal accident mix, whereas industrial premises, commercial services and office areas "
            "account for a larger share of the non-fatal accident mix. Any review of place-specific prevention or "
            "inspection content would require accident mechanism, exposure and employment-denominator data that the "
            "present aggregated source does not provide, and the present results neither evaluate an intervention nor "
            "attribute differences to a specific cause or to national policy.")
text = rep(text, OLD_PREV, NEW_PREV, "discussion prevention sentence descriptive")

# ---------------------------------------------------------------- Conclusions L159 compression
OLD_CONC = ("in the complete-pair main sample of 15 country-years, the fatal excess was 15.50 points in public areas and "
            "10.40 points in construction sites and the deficit 19.33 points in industrial premises (all 28 valid pairs: "
            "13.95, 10.86 and −16.70 points). In a sensitivity analysis adjusting for sector composition (Supplementary "
            "Table S9), these differences remained in the same direction and the construction-site contrast was "
            "attenuated from 10.86 to 7.23 points.")
NEW_CONC = ("in the complete-pair main sample of 15 country-years, the fatal excess was 15.50 points in public areas and "
            "10.40 points in construction sites and the deficit 19.33 points in industrial premises, with differences in "
            "the same direction in the full valid sample (Section 3.4). In a sensitivity analysis adjusting for sector "
            "composition (Supplementary Table S9), these differences remained in the same direction and the "
            "construction-site contrast was attenuated.")
text = rep(text, OLD_CONC, NEW_CONC, "conclusions pair numbers compressed")

# ---------------------------------------------------------------- snapshot pointer
text = rep(text, "v0.28 snapshot of this manuscript.", "v0.29 snapshot of this manuscript.", "snapshot v0.29")

# ---------------------------------------------------------------- structural assertions
need("DRAFT v0.28" not in text, "stale v0.28 marker")
need("DRAFT v0.29" in text.split("\n")[0], "v0.29 header")
need(text.count("### Table ") == 6, "6 tables")
need(text.count("**Figure ") == 5, "5 figure legends")
need("v0.28 snapshot" not in text, "old snapshot gone")
need("v0.29 snapshot" in text, "v0.29 snapshot present")
ic = text.find("## Abstract")
je = text.find("**Key words:**")
abs_para = [p.strip() for p in text[ic:je].split("\n") if p.strip() and not p.startswith("##") and not p.startswith("---")]
need(len(abs_para) == 1, f"abstract paragraphs {len(abs_para)}")
aw = len(abs_para[0].split())
need(aw <= 200, f"abstract words over 200: {aw}")
AB = abs_para[0]
need("13.95" not in AB and "10.86" not in AB and "16.70" not in AB, "abstract secondary pair numbers removed")
need("15.50 points" in AB and "10.40 in construction" in AB and "19.33 lower" in AB, "abstract primary pair numbers kept")

# P1-1: sign agreement details leave the main text (remain in S18 Panel D)
need("10 of 13 categories" not in text, "sign agreement count removed from main text")
need("Spearman ρ = 0.962" not in text, "rho 0.962 removed from main text")
need("Spearman ρ = 0.978" in text, "rho 0.978 retained")
need("are reported in Supplementary Table S18 Panel D." in text, "S18 Panel D pointer")
s18 = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S18.md", encoding="utf-8").read()
need("The 2014 and 2024 paired differences had the same sign in 10 of 13 categories (Spearman ρ = 0.962)." in s18,
     "S18 Panel D sign agreement retained")

# P1-2: repeated pair numbers compressed
need(text.count("+15.50") <= 4, f"15.50 occurrences {text.count('+15.50')}")
need("across all 28 valid pairs the differences were 13.95" not in text, "abstract 28-pair numbers removed")
for s in ["+13.95, +10.86 and −16.70",
          "the 2024 paired differences were +15.50, +13.95 and +15.07"]:
    need(s not in text, f"repeated number block removed: {s[:40]}")
need(text.count("The count-weighted paired differences in 2024 were +17.34") == 1, "count-weighted pair numbers kept once")
need("The count-weighted paired differences are reported in Section 3.6 and Table 4." in text, "3.5 count-weighted pointer")
need("Relative to the primary complete-pair and full valid sample estimates reported in Section 3.4" in text,
     "3.5 compressed intro")
need("The paired differences for the 2024 and 2014 complete pairs are reported in Section 3.4 and Table 3." in text,
     "3.7 pointer sentence")
need("the paired differences in the complete-pair main, full-sample and fat_ge20 samples are reported in Section 3.4 and Table 4." in text,
     "discussion pointer sentence")
# primary blocks stay once in Section 3.4 and in the Abstract / Conclusions
need("For the primary outcome P1, the FAT minus D_GE4 difference in the share of public areas was +15.50 percentage points" in text,
     "3.4 primary block intact")
need("with differences in the same direction in the full valid sample (Section 3.4)" in text, "conclusions pointer")

# P1-3: descriptive sentence replaces prevention-planning wording
need("prevention planning and inspection targeting" not in text, "prevention planning wording removed")
need("The composition differences show that public areas, construction sites and agricultural areas account for a larger share of the fatal accident mix, whereas industrial premises, commercial services and office areas account for a larger share of the non-fatal accident mix." in text,
     "composition differences descriptive sentence")
need("These descriptive contrasts do not identify the causes of the differences between fatal and non-fatal accidents and cannot be used to estimate the effect of any prevention or inspection measure." in text,
     "non-causal sentence retained")
need("the present results neither evaluate an intervention nor attribute differences to a specific cause or to national policy." in text,
     "non-causal boundary retained")

# P2-2: explicit non-test reading of zero inclusion/exclusion
need("Statements about whether a shifted interval includes or excludes zero are descriptive readings of the interval endpoints and not test results, and an interval that includes zero does not indicate equivalence or no difference." in text,
     "3.2 zero inclusion non-test statement")

chk.update({
    "chars": len(text), "lines": text.count("\n") + 1, "diff_chars_vs_v28": len(text) - len(orig_raw),
    "abstract_words": aw, "fails": chk["fails"],
})
if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.29.md", "w", encoding="utf-8").write(text)
json.dump({"chars_ms": len(text), "lines_ms": text.count("\n") + 1, "abstract_words": aw,
           "diff_chars_vs_v28": len(text) - len(orig_raw), "fails": chk["fails"]},
          open(S3 / "make_v29_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

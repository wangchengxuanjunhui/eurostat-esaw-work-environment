# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.34.md from v0.33.

Responds to Gate B v0.33 re-review (Minor revision, no P0):
- P1-1: Section 3.2 replaces the three repeated S17 Panels B and C
  pointers by one precise panel mapping (Panel A EU27 aggregate, Panel B
  non-fatal, Panel C fatal; columns and summary statistics named) and
  compresses the EU27 benchmark paragraph (also P2-1).
- P1-2: Results reordered so the restricted main sample and complete-pair
  primary estimates come first and the full valid sample, reported-total
  denominator, count-weighted and random-effects sensitivity estimates sit
  in explicit sensitivity paragraphs/sections.
- P1-3: Figure 4 legend marks the sensitivity presentation and points to the
  primary paired estimates (15 complete pairs in 2024) in Table 3.
- P2-2: Table 4 note names the two fatal thresholds (TOTAL vs SUM13).
- P2-3: Discussion adds the same-denominator 2024 EU27 aggregate values
  with a Supplementary Table S17 Panel A pointer.
v0.33 is left untouched.
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"

raw = io.open(S3 / "Manuscript_draft_v0.33.md", encoding="utf-8").read()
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


need(lines[0].startswith("> **DRAFT v0.33"), "v0.33 header anchor")
need(len(lines) == 451, f"v0.33 line count {len(lines)}")
need(len(raw) == 101269, f"v0.33 chars {len(raw)}")

# ---------------------------------------------------------------- header
NEW_HEADER = (
    "> **DRAFT v0.34 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.33 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.34 maps the Section 3.2 EU27 benchmark pointers to precise Supplementary Table S17 panels "
    "and compresses that paragraph (P1-1, P2-1), reorders the Results so restricted main-sample and complete-pair primary estimates come first "
    "and sensitivity estimates sit in explicit sensitivity paragraphs or sections (P1-2), marks the Figure 4 legend as sensitivity and points "
    "to the primary 15 complete pairs in Table 3 (P1-3), names the two fatal thresholds in the Table 4 note (P2-2) and adds the same-denominator "
    "2024 EU27 aggregate values to the Discussion (P2-3). Harvard author-date citations, 6 tables, 5 figure legends, 3 Safety Science "
    "self-citations. Descriptive ecological analysis; no causal claims."
)
lines[0] = NEW_HEADER

# ---------------------------------------------------------------- P1-1/P2-1 and P1-2: Section 3.2
# line 95 (index 94): main FAT paragraph with the full-valid-sample sensitivity sentence at its tail
i95 = next(i for i, l in enumerate(lines) if l.startswith("For fatal accidents in the restricted main sample of 17 countries,"))
l95 = lines[i95]
SENS_FULL_MARK = " In the full valid sample of 28 countries (sensitivity analysis),"
need(SENS_FULL_MARK in l95, "3.2 L95 sensitivity sentence anchor")
i_sens_full = l95.index(SENS_FULL_MARK)
main_fat = l95[:i_sens_full].rstrip()
sens_full_sentence = l95[i_sens_full + 1:].strip()

# line 97 (index 96): country ranges (full valid D_GE4, then main FAT), reported-total sensitivity,
# table pointers, EU27 benchmark paragraph
i97 = next(i for i, l in enumerate(lines) if l.startswith("Country-specific D_GE4 shares in the full valid sample of 28 countries in 2024 ranged from"))
l97 = lines[i97]
a = l97.index("Country-specific D_GE4 shares in the full valid sample")
b = l97.index("Among the 17 countries in the 2024 restricted main FAT sample")
c = l97.index("With the official reported total as denominator in 2024")
d = l97.index("Table 6 lists the country-level 2024 shares")
e = l97.index("As a descriptive benchmark, the 2024 country medians")
need(0 == a < b < c < d < e, "3.2 L97 segment order")
main_fat_range = l97[b:c].strip()
full_country_range = l97[a:b].strip()
reported_total = l97[c:d].strip()
table_pointers = l97[d:e].strip()
benchmark_old = l97[e:].strip()
need(benchmark_old.startswith("As a descriptive benchmark") and benchmark_old.endswith("(Eurostat, 2025)."),
     "benchmark paragraph boundaries")
need(benchmark_old.count("Supplementary Table S17 Panels B and C") == 3,
     f"old repeated S17 pointer count {benchmark_old.count('Supplementary Table S17 Panels B and C')}")

NEW_BENCHMARK = (
    "As a descriptive benchmark, the 2024 country medians in the restricted main sample were compared with the 2024 EU27 aggregate from the "
    "same hsw_ph3_02 extraction on the same 13-category sum denominator (Supplementary Table S17). Supplementary Table S17 reports the EU27 "
    "aggregate for all 13 categories in Panel A. Panels B (non-fatal, D_GE4) and C (fatal, FAT) each list all 13 categories with the 2024 "
    "country median, its bootstrap 95% interval, the 2024 EU27 aggregate, the point difference, the shifted 95% interval and an "
    "includes-zero indicator, and each panel provides the Spearman rank correlation and the agreement in the five leading categories and "
    "their order. Because the country median and the EU27 count-weighted aggregate are different summary quantities and the country sets "
    "differ, these contrasts are descriptive only; no formal country-level benchmark test was performed and no p value, significance or "
    "equivalence statement follows. The EU27 aggregate is a single count-weighted value without a reported sampling variance; it includes "
    "all 27 member states, whereas the restricted main sample includes CH and IS for D_GE4 and CH and NO for FAT and excludes some EU "
    "member states, and its no-information share was higher (14.57% for D_GE4 and 12.09% for FAT against restricted main-sample country "
    "medians of 0.32% and 0.00%; Supplementary Table S17 Panel E). TOTAL-denominator shares differ from the 13-category-sum shares "
    "(maximum 5.30 and 3.54 percentage points) and were not mixed into this comparison. Differences and shifted intervals were computed "
    "from unrounded values and are displayed to two decimals. The shifted 95% intervals are the country-level bootstrap percentile "
    "intervals of the country median shifted by the fixed EU27 aggregate (2,000 resamples, seed 20261224; Supplementary Table S17) and are "
    "descriptive rather than a formal test, and an interval that includes zero does not indicate equivalence or no difference. As the "
    "closest same-coverage reference, the count-weighted aggregate of the same restricted country set (25 countries for D_GE4 and 17 for "
    "FAT) is reported in Supplementary Table S17 Panel D; this same-set aggregate is also a descriptive summary that weights countries by "
    "recorded accident counts and is not a per-worker risk. The 2023 EU27 aggregate comparison is retained as a sensitivity reference in "
    "Supplementary Table S14. The official Statistics Explained EU aggregate, which uses the reported total as denominator, is reported "
    "separately in Section 4 (Eurostat, 2025)."
)

SENS32_LEAD = "Sensitivity analyses for the 2024 composition use the full valid sample and the reported-total denominator."
sens32_para = " ".join([SENS32_LEAD, sens_full_sentence, full_country_range, reported_total, table_pointers])
need(sens32_para.endswith("Wilson 95% intervals."), "3.2 sensitivity paragraph ends with Table S10 sentence")

lines[i95] = main_fat + "\n\n" + main_fat_range
lines[i97] = sens32_para + "\n\n" + NEW_BENCHMARK

text = "\n".join(lines)

# ---------------------------------------------------------------- P1-2: Section 3.4 reordering
lines = text.split("\n")

i109 = next(i for i, l in enumerate(lines) if l.startswith("Table 3 shows the within-country-year difference between the FAT share"))
l109 = lines[i109]
j_sensA = l109.index("Across the full valid sample of 28 pairs (sensitivity estimator A)")
j_primary2 = l109.index("In the primary paired sample, the FAT share was also higher")
need(0 < j_sensA < j_primary2, "3.4 L109 segment order")
primary109 = (l109[:j_sensA].rstrip() + " " + l109[j_primary2:].strip())
sens109_inner = l109[j_sensA:j_primary2].strip()
SENS109 = ("Sensitivity estimators for the 2024 paired contrast were the full valid sample (estimator A), the 20 pairs with a fatal "
           "13-category sum of at least 20 (estimator B1) and the further estimators in Table S4. " + sens109_inner)

i111 = next(i for i, l in enumerate(lines) if l.startswith("The 2014 complete-pair comparison (17 pairs) showed the same direction"))
l111 = lines[i111]
k_2014full = l111.index("In the 2014 full valid sample of 26 pairs")
main2014 = l111[:k_2014full].rstrip()
sens2014_inner = l111[k_2014full:].strip()
SENS2014 = "Sensitivity analyses using the full valid samples gave results in the same direction. " + sens2014_inner

i113 = next(i for i, l in enumerate(lines) if l.startswith("Pooling the within-country-year FAT minus D_GE4 contrast as a random-effects odds ratio"))
RE_OR = "Random-effects odds ratios are a sensitivity analysis of the paired contrast. " + lines[i113]
need(i113 == i111 + 2, f"3.4 paragraph index layout {i109} {i111} {i113}")
lines[i109:i113 + 1] = [
    primary109, "",
    main2014, "",
    SENS109, "",
    SENS2014, "",
    RE_OR,
]

# Section 3.5 sensitivity paragraph lead
text = "\n".join(lines)
text = rep(
    text,
    "The paired differences remained in the same direction across sensitivity analyses (Table 4).",
    "Sensitivity analyses for paired differences and changes are reported separately. The paired differences remained in the same "
    "direction across sensitivity analyses (Table 4).",
    "3.5 sensitivity paragraph lead",
)

# ---------------------------------------------------------------- P1-2: sensitivity headings 3.6 / 3.7
text = rep(
    text,
    "### 3.6 Count-weighted contributing-country aggregates and dispersion around them",
    "### 3.6 Sensitivity analysis: count-weighted contributing-country aggregates and dispersion around them",
    "3.6 sensitivity heading",
)
text = rep(
    text,
    "### 3.7 Small fatal counts and complete-report subsets",
    "### 3.7 Sensitivity analysis: small fatal counts and complete-report subsets",
    "3.7 sensitivity heading",
)

# ---------------------------------------------------------------- P2-2: Table 4 threshold denominator note
text = rep(
    text,
    "The reported-fatal-total ≥ 20 rows apply the threshold to the reported fatal total (22 pairs); the B1 estimator in Table 3 Panel B "
    "applies the threshold to the fatal 13-category sum (20 pairs).",
    "The reported-fatal-total ≥ 20 rows apply the threshold to the reported fatal total (TOTAL, all reported fatal accidents; 22 pairs); "
    "the B1 estimator in Table 3 Panel B applies the threshold to the fatal 13-category sum (SUM13, fatal accidents with a classified "
    "working environment; 20 pairs).",
    "P2-2 Table 4 threshold denominators",
)

# ---------------------------------------------------------------- P2-3: Discussion same-denominator EU27 values
OLD_DISC_EU = (
    "and fatal accidents in public areas (25.0%), industrial premises (19.8%), construction sites (16.9%) and agricultural areas (10.6%) "
    "(Eurostat, 2025)."
)
NEW_DISC_EU = (
    OLD_DISC_EU + " On the same 13-category sum denominator as the country medians, the 2024 EU27 aggregate shares were 36.38% for "
    "industrial premises, 20.40% for commercial services and office areas, 11.59% for public areas and 11.34% for construction sites for "
    "non-fatal accidents, and 29.20% for public areas, 23.59% for industrial premises, 18.79% for construction sites and 10.78% for "
    "agricultural areas for fatal accidents (Supplementary Table S17 Panel A); these same-denominator EU27 values are the reference values "
    "for the comparison in Section 3.2."
)
text = rep(text, OLD_DISC_EU, NEW_DISC_EU, "P2-3 Discussion same-denominator EU27 values")

# ---------------------------------------------------------------- P1-3: Figure 4 legend
OLD_F4 = (
    "**Figure 4.** Within-country-year difference between FAT and D_GE4 classified-category shares (percentage points): 2024 (28 valid "
    "pairs, sensitivity) and the pooled full valid sample (298 pairs, 29 countries). Median differences with bootstrap 95% confidence "
    "intervals for the 13 categories; P1 (public areas), P2 (construction sites) and P3 (industrial premises) are marked."
)
NEW_F4 = (
    "**Figure 4.** Within-country-year difference between FAT and D_GE4 classified-category shares (percentage points): 2024 (28 valid "
    "pairs, **sensitivity**) and the pooled full valid sample (298 pairs, 29 countries). The primary paired estimates (15 complete pairs "
    "in 2024) are reported in Table 3. Median differences with bootstrap 95% confidence intervals for the 13 categories; P1 (public "
    "areas), P2 (construction sites) and P3 (industrial premises) are marked."
)
text = rep(text, OLD_F4, NEW_F4, "P1-3 Figure 4 legend sensitivity and Table 3 pointer")

# ---------------------------------------------------------------- repository snapshot v0.34
text = rep(text, "v0.33 snapshot of this manuscript.", "v0.34 snapshot of this manuscript.", "snapshot v0.34")

# ---------------------------------------------------------------- structural assertions
lines = text.split("\n")
need("DRAFT v0.33" not in text, "stale v0.33 marker")
need("DRAFT v0.34" in text.split("\n")[0], "v0.34 header")
need(text.count("### Table ") == 6, "6 tables")
need(text.count("**Figure ") == 5, "5 figure legends")
need("v0.33 snapshot" not in text and "v0.34 snapshot" in text, "v0.34 snapshot")

ic = text.find("## Abstract")
je = text.find("**Key words:**")
abs_para = [p.strip() for p in text[ic:je].split("\n") if p.strip() and not p.startswith("##") and not p.startswith("---")]
need(len(abs_para) == 1, f"abstract paragraphs {len(abs_para)}")
aw = len(abs_para[0].split())
need(aw <= 200, f"abstract words over 200: {aw}")
need(aw == 198, f"abstract words {aw} should be 198")

# P1-1 + P2-1
need("Supplementary Table S17 Panels B and C" not in text, "old repeated S17 Panels B and C pointer removed")
need(text.count("Supplementary Table S17 Panels B and C") == 0, "old S17 Panels B and C phrase absent")
need(text.count("Panels B (non-fatal, D_GE4) and C (fatal, FAT)") == 1,
     f"S17 Panel B/C mapping count {text.count('Panels B (non-fatal, D_GE4) and C (fatal, FAT)')}")
need("Panels B (non-fatal, D_GE4) and C (fatal, FAT) each list all 13 categories" in text, "P1-1 precise Panel B/C mapping")
need("Supplementary Table S17 reports the EU27 aggregate for all 13 categories in Panel A." in text, "P1-1 Panel A pointer")
need(text.count("no formal country-level benchmark test was performed and no p value, significance or equivalence statement follows.") == 1,
     "benchmark qualification once")
need(text.count("Differences and shifted intervals were computed from unrounded values and are displayed to two decimals") == 1,
     "rounding sentence once")
ob_words = len(benchmark_old.split())
nb_words = len(NEW_BENCHMARK.split())
need(nb_words < int(ob_words * 0.85), f"benchmark compression new {nb_words} old {ob_words}")
chk["benchmark_words_old"] = ob_words
chk["benchmark_words_new"] = nb_words

# P1-2 ordering in 3.2
idx_main_fat = text.index("For fatal accidents in the restricted main sample of 17 countries")
idx_main_fat_range = text.index("Among the 17 countries in the 2024 restricted main FAT sample")
idx_sens32 = text.index("Sensitivity analyses for the 2024 composition use the full valid sample")
idx_bench = text.index("As a descriptive benchmark, the 2024 country medians in the restricted main sample")
need(idx_main_fat < idx_main_fat_range < idx_sens32 < idx_bench, "3.2 main -> sensitivity -> benchmark order")
need(text.index("Country-specific D_GE4 shares in the full valid sample") > idx_sens32, "3.2 full valid country ranges in sensitivity paragraph")
need(text.index("With the official reported total as denominator in 2024") > idx_sens32, "3.2 reported-total in sensitivity paragraph")

# P1-2 ordering in 3.4
idx_p1 = text.index("For the primary outcome P1, the FAT minus D_GE4 difference in the share of public areas was +15.50 percentage points")
idx_prim2 = text.index("In the primary paired sample, the FAT share was also higher for agricultural areas")
idx_main2014 = text.index("The 2014 complete-pair comparison (17 pairs) showed the same direction")
idx_sens109 = text.index("Sensitivity estimators for the 2024 paired contrast were the full valid sample (estimator A)")
idx_sens2014 = text.index("Sensitivity analyses using the full valid samples gave results in the same direction.")
idx_re_or = text.index("Random-effects odds ratios are a sensitivity analysis of the paired contrast.")
need(idx_p1 < idx_prim2 < idx_main2014 < idx_sens109 < idx_sens2014 < idx_re_or,
     "3.4 primary 2024/2014 -> sensitivity 2024/2014 -> RE OR order")
idx_sens35 = text.index("Sensitivity analyses for paired differences and changes are reported separately.")
need(idx_sens35 > idx_sens2014, "3.5 sensitivity lead after 3.4")
need("### 3.6 Sensitivity analysis: count-weighted contributing-country aggregates" in text, "3.6 sensitivity heading")
need("### 3.7 Sensitivity analysis: small fatal counts and complete-report subsets" in text, "3.7 sensitivity heading")

# P1-3
need("**Figure 4.** Within-country-year difference between FAT and D_GE4 classified-category shares (percentage points): 2024 (28 valid "
     "pairs, **sensitivity**)" in text, "P1-3 Figure 4 bold sensitivity")
need("The primary paired estimates (15 complete pairs in 2024) are reported in Table 3." in text, "P1-3 Figure 4 Table 3 primary pointer")
need("2024 (28 valid pairs, sensitivity)" not in text, "P1-3 old Figure 4 sensitivity wording removed")

# P2-2
need("(TOTAL, all reported fatal accidents; 22 pairs)" in text, "P2-2 Table 4 TOTAL threshold definition")
need("(SUM13, fatal accidents with a classified working environment; 20 pairs)" in text, "P2-2 Table 4 SUM13 threshold definition")

# P2-3
need("36.38% for industrial premises, 20.40% for commercial services and office areas, 11.59% for public areas and 11.34% for construction sites" in text,
     "P2-3 same-denominator D_GE4 EU27 values in Discussion")
need("29.20% for public areas, 23.59% for industrial premises, 18.79% for construction sites and 10.78% for agricultural areas" in text,
     "P2-3 same-denominator FAT EU27 values in Discussion")
need("(Supplementary Table S17 Panel A); these same-denominator EU27 values are the reference values for the comparison in Section 3.2." in text,
     "P2-3 S17 Panel A pointer")

# section length guards (check_v33 bounds)
sec36 = text.split("### 3.6 ")[1].split("### 3.7 ")[0]
sec37 = text.split("### 3.7 ")[1].split("## 4.")[0]
chk["sec36_len"] = len(sec36)
chk["sec37_len"] = len(sec37)

chk.update({
    "chars": len(text), "lines": text.count("\n") + 1, "diff_chars_vs_v33": len(text) - len(orig_raw),
    "abstract_words": aw, "fails": chk["fails"],
})
if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.34.md", "w", encoding="utf-8", newline="\n").write(text)
json.dump({"chars_ms": len(text), "lines_ms": text.count("\n") + 1, "abstract_words": aw,
           "diff_chars_vs_v33": len(text) - len(orig_raw), "benchmark_words_old": chk["benchmark_words_old"],
           "benchmark_words_new": chk["benchmark_words_new"], "sec36_len": chk["sec36_len"], "sec37_len": chk["sec37_len"],
           "fails": chk["fails"]},
          open(S3 / "make_v34_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

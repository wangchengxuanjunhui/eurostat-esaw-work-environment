# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.30.md from v0.29.

Responds to Gate B v0.29 re-review (Minor revision):
- P1-1: give the restricted main-sample no-information medians a tabulated
  location: Section 3.2 now cites Supplementary Table S17 Panel E (new panel
  with 0.32% and 0.00% built in make_supp_s17_v030.py).
- P1-2: Data availability now lists the machine-readable CSV versions of
  Tables S1, S17 and S18 (built in make_supp_csv_v030.py) and their file names.
- P2-1: Conclusions no longer repeat the 15.50, 10.40 and -19.33 triple and
  point to Section 3.4 and Table 3; the Abstract keeps the numbers once.
- P2-2: Sections 3.6 and 3.7 are compressed; the 2014 count-weighted paired
  differences move to a new Table 4 row; dispersion and re-logit sensitivity
  numbers stay in Supplementary Tables S3 and S15.
- P2-3: Table 2 title and note state that Panel A is the restricted main
  sample and Panel B is a full valid sample sensitivity analysis.
- P2-4: the descriptive benchmark qualification sentence is moved before the
  EU27 interval comparisons in Section 3.2.
v0.29 is left untouched.
"""
import io
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"

raw = io.open(S3 / "Manuscript_draft_v0.29.md", encoding="utf-8").read()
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


need(lines[0].startswith("> **DRAFT v0.29"), "v0.29 header anchor")
need(len(lines) == 450, f"v0.29 line count {len(lines)}")

# ---------------------------------------------------------------- header
NEW_HEADER = (
    "> **DRAFT v0.30 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.29 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.30 adds the restricted main-sample no-information medians to "
    "Supplementary Table S17 Panel E and cites that panel in Section 3.2 (P1-1), lists the machine-readable CSV versions of "
    "Tables S1, S17 and S18 in Data availability (P1-2), replaces the repeated paired-difference triple in the Conclusions by a "
    "pointer to Section 3.4 and Table 3 (P2-1), compresses Sections 3.6 and 3.7 with the 2014 count-weighted paired differences "
    "moved to Table 4 and the dispersion and re-logit sensitivity numbers kept in Supplementary Tables S3 and S15 (P2-2), states "
    "in the Table 2 title and note that Panel B is a full valid sample sensitivity analysis (P2-3) and moves the descriptive "
    "benchmark qualification sentence before the EU27 interval comparisons in Section 3.2 (P2-4). Harvard author-date citations, "
    "6 tables, 5 figure legends, 3 Safety Science self-citations. Descriptive ecological analysis; no causal claims."
)
lines[0] = NEW_HEADER
text = "\n".join(lines)

# ---------------------------------------------------------------- 3.2 P2-4 move qualification first
OLD_BOUND = ("Because the country median and the EU27 count-weighted aggregate are different summary quantities and the country sets "
             "differ, these contrasts are descriptive only; no formal country-level benchmark test was performed and no p value, "
             "significance or equivalence statement follows. TOTAL-denominator shares differ")
NEW_BOUND = "TOTAL-denominator shares differ"
text = rep(text, OLD_BOUND, NEW_BOUND, "3.2 qualification sentence removed from old position")

OLD_BENCH = ("on the same 13-category sum denominator (Supplementary Table S17). For the five categories with the largest "
             "non-fatal shares in the restricted main sample")
NEW_BENCH = ("on the same 13-category sum denominator (Supplementary Table S17). Because the country median and the EU27 "
             "count-weighted aggregate are different summary quantities and the country sets differ, these contrasts are "
             "descriptive only; no formal country-level benchmark test was performed and no p value, significance or "
             "equivalence statement follows. For the five categories with the largest non-fatal shares in the restricted "
             "main sample")
text = rep(text, OLD_BENCH, NEW_BENCH, "3.2 qualification sentence moved before comparisons")

# ---------------------------------------------------------------- 3.2 P1-1 Panel E pointer
OLD_NINFO = ("its no-information share was higher (14.57% for D_GE4 and 12.09% for FAT against restricted main-sample "
             "medians of 0.32% and 0.00%).")
NEW_NINFO = ("its no-information share was higher (14.57% for D_GE4 and 12.09% for FAT against restricted main-sample "
             "country medians of 0.32% and 0.00%; Supplementary Table S17 Panel E).")
text = rep(text, OLD_NINFO, NEW_NINFO, "3.2 NINFO Panel E pointer")

# ---------------------------------------------------------------- Conclusions P2-1 pointer
OLD_CONC = ("Within the same country-year, the fatal working-environment profile differed markedly from the non-fatal profile "
            "in the same direction across countries and years; in the complete-pair main sample of 15 country-years, the "
            "fatal excess was 15.50 points in public areas and 10.40 points in construction sites and the deficit 19.33 "
            "points in industrial premises, with differences in the same direction in the full valid sample (Section 3.4).")
NEW_CONC = ("Within the same country-year, the fatal working-environment profile differed markedly from the non-fatal profile "
            "in the same direction across countries and years; in the complete-pair main sample of 15 country-years, fatal "
            "shares were higher for public areas and construction sites and lower for industrial premises, with differences "
            "in the same direction in the full valid sample (Section 3.4 and Table 3).")
text = rep(text, OLD_CONC, NEW_CONC, "conclusions paired-difference triple replaced by Table 3 pointer")

# ---------------------------------------------------------------- 3.6 P2-2 compression
lines = text.split("\n")
i36 = next(i for i, l in enumerate(lines) if l.startswith("The count-weighted contributing-country aggregate for 2024"))
need(lines[i36].startswith("The count-weighted contributing-country aggregate for 2024") and len(lines[i36]) == 2727,
     f"3.6 line anchor len={len(lines[i36])}")
NEW_36 = (
    "The count-weighted contributing-country aggregate for 2024 (summed category counts divided by the summed 13-category "
    "denominator) gave D_GE4 shares of 35.85% for industrial premises, 20.35% for commercial services and office areas, "
    "11.84% for public areas and 11.92% for construction sites, against full-sample country medians of 37.95%, 19.28%, "
    "13.83% and 9.82%; for fatal accidents the count-weighted shares were 29.28% for public areas, 23.26% for industrial "
    "premises and 18.98% for construction sites, against country medians of 27.14%, 21.52% and 21.49% (Table 5). The "
    "count-weighted paired differences in 2024 were +17.34 points for public areas, +8.30 for construction sites and "
    "−12.90 for industrial premises; the 2014 count-weighted aggregates and paired differences are given in Tables 5 and 4, "
    "and the dispersion measures of country shares around the weighted aggregate in Supplementary Table S3. Country-year "
    "data for all 341 cells are given in Table S1. Under the reported-total denominator (sensitivity analysis; median "
    "shares in Section 3.2), the 2024 paired differences are reported in Section 3.5 and Table 4. The count-weighted "
    "aggregate weights countries by recorded accident counts and not by employment or population, so it describes the "
    "combined accident mix of the reporting countries rather than a per-worker risk. Figure 5 plots the 28 country-level "
    "shares for public areas, construction sites and industrial premises in six small-multiple panels, one for each "
    "combination of category and severity definition. Within each panel countries are ordered by the share shown in that "
    "panel, horizontal whiskers give Wilson 95% intervals, and the dashed vertical line marks the count-weighted aggregate "
    "for that category and severity."
)
lines[i36] = NEW_36

# ---------------------------------------------------------------- 3.7 P2-2 compression
i37 = next(i for i, l in enumerate(lines) if l.startswith("Pooled random-effects logit shares of the 2024 fatal composition"))
need(len(lines[i37]) == 1444, f"3.7 paragraph len={len(lines[i37])}")
NEW_37 = (
    "Pooled random-effects logit shares of the 2024 fatal composition in the 17-country main sample were 28.86% for public "
    "areas, 20.12% for construction sites and 22.83% for industrial premises, against country medians of 29.63%, 17.72% "
    "and 22.50%. The 28-country full valid sample and 2014 main-sample estimates, the likelihood-based estimates, the "
    "zero-cell continuity-correction comparison, the variance-boundary diagnostics and the between-block heterogeneity "
    "statistics are reported in Supplementary Table S15."
)
lines[i37] = NEW_37
text = "\n".join(lines)

# ---------------------------------------------------------------- Table 2 P2-3 title and note
OLD_T2T = "### Table 2. Working-environment composition in 2024, restricted main sample (13-category sum denominator)"
NEW_T2T = ("### Table 2. Working-environment composition in 2024 (13-category sum denominator); Panel A: restricted main "
           "sample; Panel B: full valid sample sensitivity analysis")
text = rep(text, OLD_T2T, NEW_T2T, "Table 2 title Panel A/B")
OLD_T2N = ("with the median share under the official reported-total denominator; Panel B uses the full valid sample of 28 "
           "countries.")
NEW_T2N = ("with the median share under the official reported-total denominator; Panel A reports the restricted main "
           "sample and Panel B is a sensitivity analysis of the full valid sample of 28 countries.")
text = rep(text, OLD_T2N, NEW_T2N, "Table 2 note Panel A/B")

# ---------------------------------------------------------------- Table 4 2014 count-weighted row
OLD_T4 = "| 2024 count-weighted mean | 28 | +17.34 | +8.30 | −12.90 | — |"
NEW_T4 = ("| 2024 count-weighted mean | 28 | +17.34 | +8.30 | −12.90 | — |\n"
          "| 2014 count-weighted mean | 26 | +19.95 | +8.16 | −17.42 | — |")
text = rep(text, OLD_T4, NEW_T4, "Table 4 2014 count-weighted row")
text = rep(text, "Count-weighted values are means with the fatal total as weight. Complete-pair rows",
           "Count-weighted values are means with the fatal total as weight (28 pairs in 2024 and 26 in 2014). Complete-pair rows",
           "Table 4 note count-weighted n")

# ---------------------------------------------------------------- Data availability P1-2
OLD_DA = ("The complete country-year supplementary table is provided as Table S1 (Eurostat_WorkEnv_Table_S1.docx and .pdf), "
          "and its column-by-column codebook as Table_S1_codebook.md.")
NEW_DA = ("The complete country-year supplementary table is provided as Table S1 in three formats "
          "(Eurostat_WorkEnv_Table_S1.docx, Eurostat_WorkEnv_Table_S1.pdf and Table_S1_country_year_full.csv), and its "
          "column-by-column codebook as Table_S1_codebook.md.")
text = rep(text, OLD_DA, NEW_DA, "Data availability Table S1 CSV")
OLD_DA2 = ("Table S17 in Eurostat_WorkEnv_Supplementary_Table_S17.md, Table S18 in "
           "Eurostat_WorkEnv_Supplementary_Table_S18.md, Table S10 in Table_S10_country_level_all13_2024.md and its csv "
           "version, and Table S1 with its codebook in Eurostat_WorkEnv_Table_S1.docx and .pdf and Table_S1_codebook.md.")
NEW_DA2 = ("Table S17 in Eurostat_WorkEnv_Supplementary_Table_S17.md and its CSV version "
           "Table_S17_eu27_benchmark_2024.csv, Table S18 in Eurostat_WorkEnv_Supplementary_Table_S18.md and its CSV "
           "version Table_S18_change_restricted_panel_2024.csv, Table S10 in Table_S10_country_level_all13_2024.md and its "
           "CSV version Table_S10_country_level_all13_2024.csv, and Table S1 with its codebook in "
           "Eurostat_WorkEnv_Table_S1.docx, Eurostat_WorkEnv_Table_S1.pdf and Table_S1_country_year_full.csv and "
           "Table_S1_codebook.md. Tables S1, S10, S17 and S18 are additionally provided as machine-readable UTF-8 CSV "
           "files whose values equal the corresponding display versions.")
text = rep(text, OLD_DA2, NEW_DA2, "Data availability CSV list")
text = rep(text, "v0.29 snapshot of this manuscript.", "v0.30 snapshot of this manuscript.", "snapshot v0.30")

# ---------------------------------------------------------------- structural assertions
need("DRAFT v0.29" not in text, "stale v0.29 marker")
need("DRAFT v0.30" in text.split("\n")[0], "v0.30 header")
need(text.count("### Table ") == 6, "6 tables")
need(text.count("**Figure ") == 5, "5 figure legends")
need("v0.29 snapshot" not in text, "old snapshot gone")
need("v0.30 snapshot" in text, "v0.30 snapshot present")
ic = text.find("## Abstract")
je = text.find("**Key words:**")
abs_para = [p.strip() for p in text[ic:je].split("\n") if p.strip() and not p.startswith("##") and not p.startswith("---")]
need(len(abs_para) == 1, f"abstract paragraphs {len(abs_para)}")
aw = len(abs_para[0].split())
need(aw <= 200, f"abstract words over 200: {aw}")
need(aw == 187, f"abstract words {aw} should stay 187")

# P1-1: NINFO medians now cite Table S17 Panel E
need("against restricted main-sample country medians of 0.32% and 0.00%; Supplementary Table S17 Panel E" in text,
     "3.2 NINFO Panel E pointer present")
s17 = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S17.md", encoding="utf-8").read()
need("**Panel E. 2024 no-information (NINFO) share" in s17, "S17 Panel E present")
need("| 2024 restricted main-sample country median NINFO share (%) | 0.32 | 0.00 |" in s17, "S17 Panel E median row")
need("| 2024 EU27 aggregate NINFO share (%) | 14.57 | 12.09 |" in s17, "S17 Panel E EU27 row")
need("| 2024 same restricted country set count-weighted NINFO share (%) | 4.13 | 3.56 |" in s17, "S17 Panel E agg row")

# P1-2: CSV files exist and are named in Data availability
for fn in ("Table_S1_country_year_full.csv", "Table_S17_eu27_benchmark_2024.csv",
           "Table_S18_change_restricted_panel_2024.csv"):
    need((S3 / fn).exists(), f"missing {fn}")
    need(fn in text, f"Data availability names {fn}")
need("Tables S1, S10, S17 and S18 are additionally provided as machine-readable UTF-8 CSV files" in text,
     "Data availability CSV sentence")

# P2-1: Conclusions triple removed; Abstract keeps it once
conc = text.split("### Conclusions")[1].split("---")[0]
need("15.50" not in conc and "10.40" not in conc and "19.33" not in conc, "conclusions triple removed")
need("fatal shares were higher for public areas and construction sites and lower for industrial premises" in conc,
     "conclusions descriptive clause")
need("(Section 3.4 and Table 3)" in conc, "conclusions Table 3 pointer")
need("15.50 points" in abs_para[0] and "10.40 in construction" in abs_para[0] and "19.33 lower" in abs_para[0],
     "abstract keeps primary triple")

# P2-2: 3.6 and 3.7 compressed
need("5.9 percentage points for FAT public areas" not in text, "3.6 MAD detail removed from main text")
need("Country shares were widely dispersed around the weighted aggregate" not in text, "3.6 old dispersion sentence removed")
need("in 2014 they were +19.95, +8.16 and −17.42 points." not in text, "3.6 2014 count-weighted triple removed")
need("| 2014 count-weighted mean | 26 | +19.95 | +8.16 | −17.42 | — |" in text, "Table 4 2014 count-weighted row")
need(len(NEW_36) < 2727, "3.6 shrank")
need(len(NEW_37) < 1444, "3.7 shrank")
need("28.24%" not in text, "3.7 ML numbers moved to S15")
need("29.49%" not in text, "3.7 full-sample relogit moved to S15")
need("31.82%" not in text, "3.7 2014 relogit moved to S15")
need("1.79%" not in text, "3.7 zero-cell detail moved to S15")
need("Pooled random-effects logit shares of the 2024 fatal composition in the 17-country main sample were 28.86% for public "
     "areas, 20.12% for construction sites and 22.83% for industrial premises" in text, "3.7 main-sample triple kept")
need("are reported in Supplementary Table S15." in text, "3.7 S15 pointer")
s15 = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S15.md", encoding="utf-8").read()
for val in ("28.24", "29.49", "31.82", "1.79", "92.0", "94.6"):
    need(val in s15, f"S15 holds {val}")

# P2-3: Table 2 Panel A/B
need("Panel A reports the restricted main sample and Panel B is a sensitivity analysis of the full valid sample of 28 "
     "countries." in text, "Table 2 note Panel A/B")
need("Panel A: restricted main sample; Panel B: full valid sample sensitivity analysis" in text, "Table 2 title Panel A/B")

# P2-4: qualification sentence now before the comparisons
pos_q = text.find("Because the country median and the EU27 count-weighted aggregate are different summary quantities")
pos_cmp = text.find("For the five categories with the largest non-fatal shares in the restricted main sample")
pos_b = text.find("For the five categories with the largest fatal shares")
need(0 < pos_q < pos_cmp < pos_b, f"3.2 qualification sentence order q={pos_q} cmp={pos_cmp}")
need(text.count("Because the country median and the EU27 count-weighted aggregate are different summary quantities") == 1,
     "qualification sentence appears once")
need(text.count("no formal country-level benchmark test was performed and no p value, significance or equivalence "
                "statement follows.") == 1, "qualification clause appears once")

chk.update({
    "chars": len(text), "lines": text.count("\n") + 1, "diff_chars_vs_v29": len(text) - len(orig_raw),
    "abstract_words": aw, "fails": chk["fails"],
})
if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.30.md", "w", encoding="utf-8", newline="\n").write(text)
json.dump({"chars_ms": len(text), "lines_ms": text.count("\n") + 1, "abstract_words": aw,
           "diff_chars_vs_v29": len(text) - len(orig_raw), "fails": chk["fails"]},
          open(S3 / "make_v30_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

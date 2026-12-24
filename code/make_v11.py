# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.11.md from v0.10 (round-010 candidate 1, hsw_ph3_02).

Responds to 对抗自审_v010.md items that are text-level:
  - P0-1: one primary summary (unweighted country median), one primary denominator
          (13-category sum) and one primary paired-difference estimator (B1, 20 pairs with a
          fatal 13-category sum >= 20). Count-weighted aggregate, reported-total denominator,
          complete-report subsets and all-pairs estimator A are labelled secondary/sensitivity.
  - P1-4: extraction date unified to 2026-12-24 (Table 6 note).
  - P1-5: 'uninformative share' -> 'no-information share' everywhere.
  - P1-6: 'European aggregate' -> 'contributing-country aggregate' everywhere.
  - P1-7: sector-composition adjustment stability caveat added (discussion + limitations).
  - P2-3: novelty sentence softened to 'we did not identify'.

v0.10 is left untouched.  Data-level items (Table 6 full 13 categories, Table S1 codebook,
Figure 5 Wilson intervals) are left for the next round.
"""
import io, json, re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
v10 = io.open(S3 / "Manuscript_draft_v0.10.md", encoding="utf-8").read()
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


text = v10


def sub_once(old, new, label):
    global text
    n = text.count(old)
    need(n == 1, f"{label}: found {n}")
    if n == 1:
        text = text.replace(old, new, 1)


def sub_all(old, new, label, expect=None):
    global text
    n = text.count(old)
    if expect is not None:
        need(n == expect, f"{label}: found {n}, expected {expect}")
    need(n >= 1, f"{label}: found 0")
    text = text.replace(old, new)


# ---------------------------------------------------------------- 1. header
old_h = text.splitlines()[0]
new_h = (
    "> **DRAFT v0.11 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.10 re-review).** "
    "Prepared 2026-12-24 for round-010 candidate 1. v0.11 responds to 对抗自审_v010.md: one primary summary (unweighted country median), "
    "one primary denominator (13-category sum) and one primary paired-difference estimator (B1: pairs with a fatal 13-category sum of at least 20) "
    "are kept in the main text, and the count-weighted aggregate, reported-total denominator, complete-report subsets and all-pairs estimator A are "
    "reported as secondary or sensitivity analyses; the share term is unified to no-information share; the Table 6 extraction date is "
    "corrected to 2026-12-24; the count-weighted aggregate is labelled contributing-country aggregate throughout; the sector-composition sensitivity carries a "
    "stability caveat; and the novelty sentence reads 'we did not identify'. Harvard author-date citations, 6 tables, 5 figure legends, "
    "3 Safety Science self-citations. Descriptive ecological analysis; no causal claims."
)
need(text.startswith(old_h), "first line mismatch")
text = text.replace(old_h, new_h, 1)

# ---------------------------------------------------------------- 2. abstract
sub_once(
    "Shares of the 13 classified working-environment categories used the 13-category sum (main) and reported total denominators; country medians and count-weighted aggregates were co-primary summaries.",
    "Shares of the 13 classified working-environment categories used the 13-category sum denominator, with country medians as the primary summary; count-weighted aggregates were secondary summaries.",
    "abstract primary hierarchy",
)

# ---------------------------------------------------------------- 3. introduction novelty
sub_once(
    "while a cross-country description of the working-environment composition of recorded fatal and non-fatal accidents across all 13 available categories in Europe has not been reported.",
    "and we did not identify a cross-country description of the working-environment composition of recorded fatal and non-fatal accidents across all 13 available categories in Europe.",
    "intro novelty sentence",
)

# ---------------------------------------------------------------- 4. 2.3 primary hierarchy paragraph
old_23 = (
    "Two summaries were co-primary for composition: the unweighted country median, describing the typical country, and the count-weighted European aggregate "
    "(summed category counts divided by the summed denominator across countries), describing the composition of all recorded accidents in the contributing countries combined; "
    "count-weighted paired differences (weighted by the national fatal total) were reported alongside. "
    "The count-weighted aggregate weights each country by its number of recorded accidents of the relevant severity and is not an employment- or population-weighted average, because the extraction carries no exposure denominator. "
    "Country shares were set against the count-weighted aggregate by the number of countries above it. "
    "The reported-total denominator and the complete-report subsets were also co-primary rather than sensitivity-only analyses. "
    "For the paired differences, two estimators were co-primary: the median difference over all pairs (A) and the median difference restricted to pairs with a fatal 13-category sum of at least 20 (20 pairs in both 2024 and 2014; B1) (Table 3 Panel B). "
    "Estimators that allow for repeated country-years (country-cluster ordinary least squares, a generalised estimating equation and a mixed model), DerSimonian-Laird random-effects pooling and Dirichlet-multinomial shrinkage are reported as sensitivity analyses in the Supplementary Material (Tables S4, S7 and S8); they do not replace the co-primary summaries. "
    "Dispersion of the 2024 country shares around the count-weighted aggregate was summarised by the median absolute deviation, the count-weighted absolute deviation, the mean absolute deviation and the number of countries within 5 percentage points of the aggregate (Table S3)."
)
new_23 = (
    "One summary was primary for composition: the unweighted country median, describing the typical country, computed with the 13-category sum as the primary denominator. "
    "The count-weighted contributing-country aggregate (summed category counts divided by the summed denominator across countries), describing the composition of all recorded accidents in the contributing countries combined, and count-weighted paired differences (weighted by the national fatal total) were secondary summaries reported as sensitivity analyses (Tables 4 and 5; Table S3). "
    "The count-weighted aggregate weights each country by its number of recorded accidents of the relevant severity and is not an employment- or population-weighted average, because the extraction carries no exposure denominator. "
    "Country shares were set against the count-weighted aggregate by the number of countries above it. "
    "The reported-total denominator and the complete-report subsets were sensitivity analyses rather than primary analyses (Table 4; Supplementary Table S2). "
    "For the paired differences, one estimator was primary: the median difference restricted to pairs with a fatal 13-category sum of at least 20 (20 pairs in both 2024 and 2014; B1) (Table 3 Panel B); the median difference over all pairs (A) and further estimators were sensitivity analyses. "
    "Estimators that allow for repeated country-years (country-cluster ordinary least squares, a generalised estimating equation and a mixed model), DerSimonian-Laird random-effects pooling, Dirichlet-multinomial shrinkage and the sector-composition adjustment are reported as sensitivity analyses in the Supplementary Material (Tables S4, S7, S8 and S9); they do not replace the primary summary. "
    "Dispersion of the 2024 country shares around the count-weighted aggregate was summarised by the median absolute deviation, the count-weighted absolute deviation, the mean absolute deviation and the number of countries within 5 percentage points of the aggregate (Table S3)."
)
sub_once(old_23, new_23, "2.3 estimator paragraph")

# ---------------------------------------------------------------- 5. 3.2 terminology
sub_once(
    "Table 6 lists the country-level 2024 shares of public areas, construction sites and industrial premises with Wilson 95% intervals, fatal accident counts and the uninformative share for all 28 countries.",
    "Table 6 lists the country-level 2024 shares of public areas, construction sites and industrial premises with Wilson 95% intervals, fatal accident counts and the no-information share for all 28 countries.",
    "3.2 Table 6 no-information share",
)

# ---------------------------------------------------------------- 6. 3.4 primary estimator wording
sub_once(
    "In 2024, 28 paired country-years were available.",
    "In 2024, 28 paired country-years were available, of which 20 pairs had a fatal 13-category sum of at least 20 (primary estimator B1).",
    "3.4 sample sentence",
)
sub_once(
    "The primary outcome P1, the FAT minus D_GE4 difference in the share of public areas, was +13.95 percentage points (Q1 5.67; Q3 20.48; bootstrap 95% CI 10.69–17.61), with a higher FAT share in 24 of 28 pairs and a lower share in 4 (Wilcoxon p = 0.0003, permutation p = 0.0001 for the mean and p = 0.0024 for the median, sign test p = 0.0002, BH q = 0.0006).",
    "For the primary outcome P1, the FAT minus D_GE4 difference in the share of public areas, the primary estimator B1 gave +15.07 percentage points (bootstrap 95% CI 12.37–19.33); across all 28 pairs (sensitivity estimator A) the median difference was +13.95 percentage points (Q1 5.67; Q3 20.48; CI 10.69–17.61), with a higher FAT share in 24 of 28 pairs and a lower share in 4 (Wilcoxon p = 0.0003, permutation p = 0.0001 for the mean and p = 0.0024 for the median, sign test p = 0.0002, BH q = 0.0006).",
    "3.4 P1 primary-first",
)
sub_once(
    "The primary outcome P2, the difference in the share of construction sites, was +10.86 points (Q1 2.72; Q3 18.78; CI 5.28–15.56), with 24 of 28 pairs higher and 4 lower (Wilcoxon p = 0.0002, permutation p < 0.0001 for the mean and p = 0.0005 for the median, sign test p = 0.0002, BH q = 0.0006).",
    "For the primary outcome P2, the difference in the share of construction sites, estimator B1 gave +9.60 points (CI 5.26–15.09); across all 28 pairs (A) the median difference was +10.86 points (Q1 2.72; Q3 18.78; CI 5.28–15.56), with 24 of 28 pairs higher and 4 lower (Wilcoxon p = 0.0002, permutation p < 0.0001 for the mean and p = 0.0005 for the median, sign test p = 0.0002, BH q = 0.0006).",
    "3.4 P2 primary-first",
)
sub_once(
    "The primary outcome P3, the difference in the share of industrial premises, was −16.70 points (Q1 −28.25; Q3 −8.99; CI −20.57 to −9.44), with 2 of 28 pairs higher, 25 lower and 1 tied (Wilcoxon p = 0.0003, permutation p = 0.0001 for the mean and p = 0.0005 for the median, sign test p < 0.0001, BH q = 0.0006). Restricting the 2024 paired sample to the 20 pairs with a fatal 13-category sum of at least 20, the median difference was +15.07 points for public areas (bootstrap 95% CI 12.37–19.33), +9.60 for construction sites (CI 5.26–15.09) and −18.03 for industrial premises (CI −22.12 to −9.73). Further sensitivity estimators (reported-total threshold, Dirichlet-multinomial shrinkage and random-effects pooling) are reported in Table S4.",
    "For the primary outcome P3, the difference in the share of industrial premises, estimator B1 gave −18.03 points (CI −22.12 to −9.73); across all 28 pairs (A) the median difference was −16.70 points (Q1 −28.25; Q3 −8.99; CI −20.57 to −9.44), with 2 of 28 pairs higher, 25 lower and 1 tied (Wilcoxon p = 0.0003, permutation p = 0.0001 for the mean and p = 0.0005 for the median, sign test p < 0.0001, BH q = 0.0006). Further sensitivity estimators (reported-total threshold, Dirichlet-multinomial shrinkage and random-effects pooling) are reported in Table S4.",
    "3.4 P3 primary-first",
)

# ---------------------------------------------------------------- 7. 3.5 wording
sub_once(
    "The primary paired differences were stable across sensitivity analyses.",
    "The paired differences were stable across sensitivity analyses.",
    "3.5 first sentence",
)
sub_once(
    "After indirect standardisation for sector composition (Supplementary Table S9), the 2024 primary differences remained in the same direction",
    "After indirect standardisation for sector composition (Supplementary Table S9), the 2024 differences remained in the same direction",
    "3.5 sector sentence primary wording",
)

# ---------------------------------------------------------------- 8. 3.6 heading and terminology
sub_once(
    "### 3.6 Count-weighted European aggregates and dispersion around them",
    "### 3.6 Count-weighted contributing-country aggregates and dispersion around them",
    "3.6 heading",
)
sub_once(
    "With the official reported total as co-primary denominator, the 2024 median D_GE4 shares were",
    "With the official reported total as an alternative denominator (sensitivity analysis), the 2024 median D_GE4 shares were",
    "3.6 reported-total denominator wording",
)
sub_all(
    "count-weighted European aggregate",
    "count-weighted contributing-country aggregate",
    "count-weighted European aggregate",
    expect=2,
)

# ---------------------------------------------------------------- 9. discussion
sub_once(
    "than a homogeneous European profile",
    "than a homogeneous contributing-country profile",
    "discussion European profile",
)
sub_once(
    "the remaining contrast cannot be separated from sector-level differences in reporting or in within-sector composition.",
    "the remaining contrast cannot be separated from sector-level differences in reporting or in within-sector composition. The standardised estimates are unstable: the largest country shifts occurred where one-digit sector counts are small (up to 19.49 points in Iceland for fatal construction sites and 15.08 points in Malta for fatal public areas), the sector-specific working-environment distributions are pooled across countries with large recorded accident counts, and the regression-adjusted fatal construction-site median differed between ordinary (26.59%) and count-weighted (23.06%) least squares.",
    "discussion sector stability caveat",
)

# ---------------------------------------------------------------- 10. limitations and remaining co-primary
sub_once(
    "gave estimates of the same sign and order as the co-primary summaries.",
    "gave estimates of the same sign and order as the primary summary.",
    "limitations co-primary -> primary summary",
)
sub_once(
    "For paired differences, the co-primary estimators were the median over all pairs and the median over the 20-pair subset with a fatal 13-category sum of at least 20; the further sensitivity estimators are reported in Table S4.",
    "For paired differences, the primary estimator was the median over the 20-pair subset with a fatal 13-category sum of at least 20; the full-sample median and the further sensitivity estimators are reported in Table 3 Panel B and Table S4.",
    "limitations paired estimator hierarchy",
)
sub_once(
    "it adjusts for sector mix only as reflected in recorded accident counts and does not separate employment structure, reporting practice or within-sector composition, nor does it estimate sector-level shares.",
    "it adjusts for sector mix only as reflected in recorded accident counts, some one-digit sector counts are small and the standardised estimates shift most in small-count countries, and it does not separate employment structure, reporting practice or within-sector composition, nor does it estimate sector-level shares.",
    "limitations sector small-count caveat",
)

# ---------------------------------------------------------------- 11. Table 3 Panel B
sub_once(
    "**Panel B. Co-primary paired-difference estimators for the three primary outcomes (percentage points)**",
    "**Panel B. Primary (B1) and full-sample (A) paired-difference estimators for the three primary outcomes (percentage points)**",
    "Table 3 Panel B heading",
)
sub_once(
    "A = observed paired differences; B1 = pairs with a fatal 13-category sum of at least 20 (20 pairs in both 2024 and 2014); A and B1 are co-primary estimators. The reported-total subset (22 pairs), Dirichlet-shrunk median and random-effects pooled sensitivity estimators are reported in Table S4.",
    "A = observed paired differences over all pairs (sensitivity estimator); B1 = pairs with a fatal 13-category sum of at least 20 (20 pairs in both 2024 and 2014; primary estimator). The reported-total subset (22 pairs), Dirichlet-shrunk median and random-effects pooled sensitivity estimators are reported in Table S4.",
    "Table 3 Panel B note",
)

# ---------------------------------------------------------------- 12. Table 5 heading
sub_once(
    "### Table 5. Count-weighted European aggregate shares and unweighted country medians, 2024 and 2014 (main sample; 13-category sum denominator; %)",
    "### Table 5. Count-weighted contributing-country aggregate shares and unweighted country medians, 2024 and 2014 (main sample; 13-category sum denominator; %)",
    "Table 5 heading",
)

# ---------------------------------------------------------------- 13. Table 6 heading, note, date
sub_once(
    "### Table 6. Country-level 2024 shares of the focus working-environment categories with Wilson 95% intervals, fatal counts and uninformative share (main sample, 28 countries, 13-category sum denominator)",
    "### Table 6. Country-level 2024 shares of the focus working-environment categories with Wilson 95% intervals, fatal counts and no-information share (main sample, 28 countries, 13-category sum denominator)",
    "Table 6 heading",
)
sub_once(
    "does not cover reporting coverage, classification error or the uninformative share. Uninformative share = accidents with unknown working environment (NINFO) divided by all reported accidents (TOTAL).",
    "does not cover reporting coverage, classification error or the no-information share. No-information share = accidents with unknown working environment (NINFO) divided by all reported accidents (TOTAL).",
    "Table 6 note terminology",
)
sub_all(
    "| Uninformative share (%) |",
    "| No-information share (%) |",
    "Table 6 column header",
    expect=2,
)
sub_once(
    "NACE Rev. 2 TOTAL, extracted 2026-12-21.",
    "NACE Rev. 2 TOTAL, extracted 2026-12-24.",
    "Table 6 note extraction date",
)

# ---------------------------------------------------------------- write only if no fails
if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.11.md", "w", encoding="utf-8").write(text)

# ---------------------------------------------------------------- checks
ab = re.search(r"## Abstract\s*\n(.+?)\n\n\*\*Key words", text, re.S).group(1).strip()
nwords = len(ab.split())
need(nwords == 200, f"abstract words not 200: {nwords}")
need("DRAFT v0.11" in text and "DRAFT v0.10" not in text, "draft marker")
need("co-primary" not in text, "co-primary still present")
need("co-primary" not in ab, "abstract co-primary")
need("European aggregate" not in text and "European aggregates" not in text, "European aggregate still present")
need("uninformative" not in text.lower(), "uninformative still present")
need("has not been reported" not in text, "novelty sentence not softened")
need("we did not identify" in text, "we did not identify missing")
need("2026-12-21" not in text, "old extraction date still present")
need("2026-12-24" in text, "new extraction date missing")
need("the primary estimator B1 gave +15.07" in text, "P1 primary first missing")
need("estimator B1 gave +9.60" in text, "P2 primary first missing")
need("estimator B1 gave −18.03" in text, "P3 primary first missing")
need("One summary was primary for composition" in text, "2.3 primary hierarchy sentence")
need("the reported-total denominator and the complete-report subsets were sensitivity analyses rather than primary analyses".capitalize()[:1] == "T", "sanity")
need("The reported-total denominator and the complete-report subsets were sensitivity analyses rather than primary analyses (Table 4; Supplementary Table S2)." in text, "2.3 sensitivity denominators")
need("19.49" in text and "15.08" in text and "26.59" in text and "23.06" in text, "sector caveat numbers")
need("some one-digit sector counts are small" in text, "limitations sector caveat")
headings = re.findall(r"^### Table (\d+)\.", text, re.M)
need(headings == ["1", "2", "3", "4", "5", "6"], f"main table headings: {headings}")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
chk["abstract_words"] = nwords
chk["chars"] = len(text)
chk["lines"] = text.count("\n") + 1
chk["tables"] = len(headings)
chk["figures"] = 5
chk["diff_chars_vs_v10"] = len(text) - len(v10)
json.dump(chk, open(S3 / "make_v11_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: chk[k] for k in chk if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])

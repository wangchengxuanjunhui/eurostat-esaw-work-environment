# -*- coding: utf-8 -*-
"""v0.14 supplement: add Supplementary Section S3 (moved Section 2.3 details)."""
import io, json, shutil
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
SRC = S3 / "Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md"
BAK = Path(__file__).resolve().parent / "supp_S2_S9_pre_v014.md"
chk = {"fails": []}


def need(c, m):
    if not c:
        chk["fails"].append(m)


raw = io.open(SRC, encoding="utf-8").read()
if not BAK.exists():
    shutil.copyfile(SRC, BAK)
text = io.open(BAK, encoding="utf-8").read()

old_title = "# Supplementary Tables S2 to S9 and Supplementary Sections S1 and S2 \u2014 Working-environment composition of non-fatal and fatal occupational accidents in 31 European countries, 2014\u20132024"
new_title = "# Supplementary Tables S2 to S9 and Supplementary Sections S1 to S3 \u2014 Working-environment composition of non-fatal and fatal occupational accidents in 31 European countries, 2014\u20132024"
need(text.count(old_title) == 1, "supp title anchor")
text = text.replace(old_title, new_title, 1)

need("supplementary tables of the manuscript (v0.13)" in text, "intro v0.13 anchor")
text = text.replace(
    "supplementary tables of the manuscript (v0.13)",
    "supplementary tables of the manuscript (v0.14)",
    1,
)
anchor = "Table S1 (country-year full table) is provided separately as Eurostat_WorkEnv_Table_S1.docx and .pdf."
need(text.count(anchor) == 1, "intro end anchor")
text = text.replace(
    anchor,
    anchor + " In v0.14, Supplementary Section S3 was added with the estimator definitions and the complete list of sensitivity analyses condensed in Section 2.3 of the manuscript.",
    1,
)

S3_TEXT = """

## Supplementary Section S3. Estimator definitions and sensitivity analyses

This section gives the estimator definitions and the complete list of sensitivity analyses that were condensed in Section 2.3 of the manuscript (v0.14). None of these estimators replaces the primary summary: the unweighted country median with the 13-category sum denominator for composition, and paired-difference estimator B1 (the median difference over pairs with a fatal 13-category sum of at least 20) for paired comparisons.

**Composition summaries.** The count-weighted contributing-country aggregate is the summed category counts divided by the summed denominator (the 13-category sum) across countries; it describes the composition of all recorded accidents in the contributing countries combined, and weights each country by its number of recorded accidents of the relevant severity. It is not an employment- or population-weighted average, because the extraction carries no exposure denominator. Count-weighted paired differences were weighted by the national fatal total. Country shares were set against the count-weighted aggregate by the number of countries above it. The reported-total denominator and the complete-report subsets were sensitivity analyses rather than primary analyses (Table 4; Supplementary Table S2). Dispersion of the 2024 country shares around the count-weighted aggregate was summarised by the median absolute deviation, the count-weighted absolute deviation, the mean absolute deviation and the number of countries within 5 percentage points of the aggregate (Table S3).

**Paired-difference estimators.** For the paired differences, the median over all pairs (A) and the further estimators were sensitivity analyses. Estimators that allow for repeated country-years (country-cluster ordinary least squares, a generalised estimating equation and a mixed model), DerSimonian-Laird random-effects pooling, Dirichlet-multinomial shrinkage and the sector-composition adjustment are reported as sensitivity analyses in the Supplementary Material (Tables S4, S7, S8 and S9); they do not replace the primary summary.

**Sensitivity analyses.** Sensitivity analyses covered the alternative reported-total denominator, the complete-report subsets (`clean_ge4`, `clean_fat`), the complete-pair subset, a minimum of 20 fatal accidents without a no-information criterion (`fat_ge20`), exclusion of country-years with break-in-series flags, separate reporting of 2020, a fixed panel of the 25 countries valid in both 2014 and 2024, country count weighting of the 2024 paired differences by the fatal total, and Wilson binomial 95% intervals for country-level fatal shares.

**Sector-composition adjustment.** One-digit NACE Rev. 2 sector counts were retrieved from the same dataset for 2014 and 2024 on 24 December 2026, and the adjustment applied indirect standardisation for six broad sectors of recorded accidents with a regression sensitivity; it is not part of the primary analysis.
"""
need("## Supplementary Section S3" not in text, "S3 not already present")
text = text.rstrip("\n") + "\n" + S3_TEXT

if not chk["fails"]:
    io.open(SRC, "w", encoding="utf-8").write(text)

need("## Supplementary Section S3. Estimator definitions and sensitivity analyses" in text, "S3 heading")
need("The reported-total denominator and the complete-report subsets were sensitivity analyses rather than primary analyses (Table 4; Supplementary Table S2)." in text, "S3 reported-total sentence")
need("DerSimonian-Laird random-effects pooling" in text, "S3 estimators")
need("supplementary tables of the manuscript (v0.14)" in text, "intro v0.14")
chk["chars"] = len(text)
chk["lines"] = text.count("\n") + 1
json.dump(chk, open(S3 / "make_supp_v14_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(chk, ensure_ascii=False))
if chk["fails"]:
    raise SystemExit(1)

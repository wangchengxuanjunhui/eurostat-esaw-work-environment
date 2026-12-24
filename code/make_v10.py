# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.10.md from v0.9 (round-010 candidate 1, working environment hsw_ph3_02).

Responds to 对抗自审_v08.md items left for v0.10:
  - P0-1: cut the estimator hierarchy. Main text keeps the unweighted country median, the
          count-weighted aggregate and the two co-primary paired-difference estimators (A all
          pairs, B1 20 pairs). Country-cluster OLS / GEE / mixed model, random-effects pooled
          shares (old Table 2 Panel C), Dirichlet-multinomial shrinkage and the sector-composition
          adjustment + regression are moved to the Supplementary Material.
  - P1-1: old Tables 3 and 4 moved to the Supplementary Material (Tables S5 and S6); main tables
          renumbered 1..6 (old 5->3, 6->4, 7->5, 10->6; old 8 and 9 become S7 and S9).

v0.9 is left untouched.
"""
import io, json, re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
v9 = io.open(S3 / "Manuscript_draft_v0.9.md", encoding="utf-8").read()
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


text = v9


def sub_once(old, new, label):
    global text
    n = text.count(old)
    need(n == 1, f"{label}: found {n}")
    if n == 1:
        text = text.replace(old, new, 1)


# ---------------------------------------------------------------- 1. header
old_h = text.splitlines()[0]
new_h = (
    "> **DRAFT v0.10 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.8 re-review).** "
    "Prepared 2026-12-24 for round-010 candidate 1. v0.10 completes the response to 对抗自审_v08.md: the estimator hierarchy is reduced "
    "(main text keeps the unweighted country median, the count-weighted aggregate and the two co-primary paired-difference estimators A and B1; "
    "repeated-observation models, random-effects pooled shares, Dirichlet-multinomial shrinkage and the sector-composition adjustment are moved "
    "to the Supplementary Material, Tables S7 to S9), and old Tables 3 and 4 are moved to Supplementary Tables S5 and S6, leaving six main-text "
    "tables (renumbered 1 to 6). Harvard author-date citations, 6 tables, 5 figure legends, 3 Safety Science self-citations. "
    "Descriptive ecological analysis; no causal claims."
)
need(text.startswith(old_h), "first line mismatch")
text = text.replace(old_h, new_h, 1)

# ---------------------------------------------------------------- 2. abstract
sub_once(
    "country medians, count-weighted aggregates and random-effects pooled shares were co-primary summaries.",
    "country medians and count-weighted aggregates were co-primary summaries.",
    "abstract estimator wording",
)
sub_once(
    "(count-weighted 29.28%, 23.26%, 18.98%; random-effects pooled 29.5%, 22.7%, 22.5%).",
    "(count-weighted 29.28%, 23.26%, 18.98%).",
    "abstract remove random-effects numbers",
)
sub_once(
    "In 2024, 28 countries had non-fatal accidents with more than three days of absence (D_GE4) and 28 fatal accidents (FAT).",
    "In 2024, 28 countries had non-fatal accidents with more than three days of absence (D_GE4) and 28 fatal accidents (FAT). In 2014, 26 countries were valid for both severities.",
    "abstract add 2014 sentence",
)
sub_once(
    "Fatal and non-fatal profiles differed markedly.",
    "Fatal and non-fatal profiles differed.",
    "abstract trim 1 word",
)

# ---------------------------------------------------------------- 3. 2.1
sub_once(
    "one-digit sector counts were retrieved only for the sector-composition adjustment sensitivity analysis (Section 2.3), and no employment-structure adjustment was applied.",
    "one-digit sector counts were retrieved only for the sector-composition adjustment sensitivity analysis reported in the Supplementary Material (Section 2.3; Supplementary Section S2), and no employment-structure adjustment was applied.",
    "2.1 sector pointer",
)

# ---------------------------------------------------------------- 4. 2.3
old_23 = (
    "Count-weighted European aggregates (summed category counts divided by the summed denominator across countries) and count-weighted paired differences (weighted by the national fatal total) were reported as co-primary alongside unweighted country medians; "
    "the reported-total denominator and the complete-report subsets were also co-primary rather than sensitivity-only analyses. Country shares were set against the count-weighted aggregate by the number of countries above it. "
    "The count-weighted aggregate weights each country by its number of recorded accidents of the relevant severity and is not an employment- or population-weighted average, because the extraction carries no exposure denominator; it describes the composition of all recorded accidents in the contributing countries combined, whereas the unweighted country median describes the typical country. "
    "Because a country contributed up to 11 country-years, the pooled paired difference across the 298 paired country-years was additionally estimated with methods that allow for within-country correlation: an ordinary least squares regression of the paired difference on an intercept with country-cluster CR1 standard errors (t distribution with 28 degrees of freedom), a Gaussian generalised estimating equation with an exchangeable working correlation clustered by country, and a linear mixed model with a country random intercept estimated by profile restricted maximum likelihood; a joint Wald test of year fixed effects and a re-estimate excluding the 36 break-flagged pairs were also run. "
    "Dispersion of the 2024 country shares around the count-weighted aggregate was summarised by the median absolute deviation, the count-weighted absolute deviation, the mean absolute deviation and the number of countries within 5 percentage points of the aggregate. "
    "Because 8 of the 28 fatal country-years in 2024 had a 13-category sum below 20, a DerSimonian-Laird random-effects pooling of country shares on the logit scale with a 0.5 continuity correction for zero cells was reported as a co-primary estimator for fatal composition and is reported alongside the unweighted country median and the count-weighted aggregate for the six focus categories (PUB, CON, IND, SERV, HLTH and AGR; Table 2 Panel C). "
    "A Dirichlet-multinomial empirical-Bayes shrinkage towards the count-weighted aggregate (concentration maximised by marginal likelihood, with a flat-prior variant) was reported as a further sensitivity analysis and did not replace the country medians, the count-weighted aggregates or the random-effects pooled shares. "
    "The complete-report subsets (clean_ge4, clean_fat and complete pairs) were tabulated alongside the main sample as a parallel composition table. "
    "For the paired differences, two estimators were reported as co-primary: the median difference over all pairs and the median difference restricted to pairs with a fatal 13-category sum of at least 20 (20 pairs in both 2024 and 2014) (Table 5 Panel B). "
    "As sensitivity estimators the same contrast was estimated in the subset with a reported fatal total of at least 20 (22 pairs), after Dirichlet-multinomial shrinkage of the country shares, and by DerSimonian-Laird random-effects inverse-variance pooling of the paired differences with a binomial within-country variance approximation (Table S4)."
)
new_23 = (
    "Two summaries were co-primary for composition: the unweighted country median, describing the typical country, and the count-weighted European aggregate (summed category counts divided by the summed denominator across countries), describing the composition of all recorded accidents in the contributing countries combined; "
    "count-weighted paired differences (weighted by the national fatal total) were reported alongside. The count-weighted aggregate weights each country by its number of recorded accidents of the relevant severity and is not an employment- or population-weighted average, because the extraction carries no exposure denominator. "
    "Country shares were set against the count-weighted aggregate by the number of countries above it. The reported-total denominator and the complete-report subsets were also co-primary rather than sensitivity-only analyses. "
    "For the paired differences, two estimators were co-primary: the median difference over all pairs (A) and the median difference restricted to pairs with a fatal 13-category sum of at least 20 (20 pairs in both 2024 and 2014; B1) (Table 3 Panel B). "
    "Estimators that allow for repeated country-years (country-cluster ordinary least squares, a generalised estimating equation and a mixed model), DerSimonian-Laird random-effects pooling and Dirichlet-multinomial shrinkage are reported as sensitivity analyses in the Supplementary Material (Tables S4, S7 and S8); they do not replace the co-primary summaries. "
    "Dispersion of the 2024 country shares around the count-weighted aggregate was summarised by the median absolute deviation, the count-weighted absolute deviation, the mean absolute deviation and the number of countries within 5 percentage points of the aggregate (Table S3)."
)
sub_once(old_23, new_23, "2.3 estimator paragraph")

old_sec = (
    "To examine whether the working-environment composition reflected the sectoral mix of recorded accidents, a sector-composition adjustment was added as a sensitivity analysis. Counts by one-digit NACE Rev. 2 sector (sections A to U plus unknown) and working environment were retrieved from the same dataset for 2014 and 2024 on 24 December 2026 and grouped into six broad sectors (agriculture; industry; construction; trade, transport and accommodation; business and other services; public administration and services) plus unknown. "
    "For each country-year, the sector weight was the count in a sector divided by the count in all known sectors, and the sector-specific working-environment distribution was pooled across all countries in the same year and severity. The expected share under the country's sector mix was the weighted sum of the sector-specific distributions, and the adjusted share was the observed share minus the expected share plus the count-weighted aggregate share (indirect standardisation). "
    "Paired differences were re-estimated from the adjusted shares with the same bootstrap procedure (2,000 country-cluster replicates, seed 20261224). As a regression sensitivity, the country share was regressed on its centred broad-sector shares by ordinary least squares and by count-weighted least squares, and the residual was added to the overall mean."
)
new_sec = (
    "A sector-composition adjustment, described in the Supplementary Material (Supplementary Section S2; Table S9), was examined as a sensitivity analysis only. One-digit NACE Rev. 2 sector counts were retrieved from the same dataset for 2014 and 2024 on 24 December 2026, and the adjustment applied indirect standardisation for six broad sectors of recorded accidents with a regression sensitivity; it is not part of the primary analysis."
)
sub_once(old_sec, new_sec, "2.3 sector paragraph")

# ---------------------------------------------------------------- 5. 3.2
sub_once(
    "Table 10 lists the country-level 2024 shares",
    "Table 6 lists the country-level 2024 shares",
    "3.2 Table 10 -> Table 6",
)

# ---------------------------------------------------------------- 6. 3.3
sub_once(
    "Table 3 shows the pooled main-sample composition over 2014–2024.",
    "Table S5 shows the pooled main-sample composition over 2014–2024.",
    "3.3 Table 3 -> S5",
)
sub_once(
    "Table 4 shows the annual median shares with break-flagged country-years excluded.",
    "Table S6 shows the annual median shares with break-flagged country-years excluded.",
    "3.3 Table 4 -> S6",
)

# ---------------------------------------------------------------- 7. 3.4
sub_once(
    "Table 5 shows the within-country-year difference between the FAT share and the D_GE4 share.",
    "Table 3 shows the within-country-year difference between the FAT share and the D_GE4 share.",
    "3.4 Table 5 -> Table 3",
)
sub_once(
    "; the median difference after Dirichlet-multinomial shrinkage was +15.01 (12.55–17.41), +11.37 (6.97–12.88) and −14.62 (−19.48 to −6.28); random-effects pooling gave +11.93 (2.84–21.02; I² = 91.4%), +11.68 (4.20–19.16; I² = 85.9%) and −15.83 (−22.64 to −9.03; I² = 94.7%) (Table S4).",
    ". Further sensitivity estimators (reported-total threshold, Dirichlet-multinomial shrinkage and random-effects pooling) are reported in Table S4.",
    "3.4 move shrinkage/RE to S4",
)
sub_once(
    "; after shrinkage +17.71, +9.17 and −17.69; and random-effects pooling gave +15.75 (95% CI 7.92–23.58; I² = 92.5%), +6.25 (−0.80 to 13.30; I² = 83.3%) and −18.23 (−26.29 to −10.17; I² = 98.5%), so the 2014 construction-site interval included zero under random-effects pooling while the other estimators were positive with intervals excluding zero.",
    "; the further sensitivity estimators are reported in Table S4.",
    "3.4 2014 shrinkage/RE sentence",
)

# ---------------------------------------------------------------- 8. 3.5
sub_once(
    "Table 6 shows the 2014 to 2024 paired within-country change for the 25 countries valid in both years.",
    "Table 4 shows the 2014 to 2024 paired within-country change for the 25 countries valid in both years.",
    "3.5 Table 6 -> Table 4",
)
sub_once(
    "The corresponding numbers were 4, 3 and 8 for construction sites and 3, 3 and 8 for industrial premises.",
    "The corresponding numbers were 4, 3 and 8 for construction sites and 3, 3 and 8 for industrial premises. After indirect standardisation for sector composition (Supplementary Table S9), the 2024 primary differences remained in the same direction with intervals excluding zero: +15.78 points for public areas (95% CI 11.44–19.30; 25 of 28 countries in the same direction), +7.23 for construction sites (5.76–13.71; 25 of 28) and −12.56 for industrial premises (−16.32 to −7.90; 26 of 28), against unadjusted +13.95, +10.86 and −16.70 points; the 2014 adjusted differences were +18.18, +8.54 and −15.89 points (Table 4).",
    "3.5 sector adjustment summary",
)

# ---------------------------------------------------------------- 9. 3.6
sub_once("against country medians of 27.14%, 21.52% and 21.49% (Table 7).", "against country medians of 27.14%, 21.52% and 21.49% (Table 5).", "3.6 Table 7 -> Table 5")
sub_once("were +13.25 points for public areas, +9.02 for construction sites and −16.41 for industrial premises (Table 6).", "were +13.25 points for public areas, +9.02 for construction sites and −16.41 for industrial premises (Table 4).", "3.6 Table 6 -> Table 4")

# ---------------------------------------------------------------- 10. remove 3.7 and 3.9, rewrite 3.8 -> 3.7
i = text.find("### 3.7 Pooled paired differences accounting for repeated country-years")
j = text.find("### 3.8 Small fatal counts, random-effects pooled shares and complete-report subsets")
need(i > 0 and j > i, "3.7 block anchors")
if i > 0 and j > i:
    text = text[:i] + text[j:]

i = text.find("### 3.8 Small fatal counts, random-effects pooled shares and complete-report subsets")
j = text.find("### 3.9 Adjustment for sector composition")
need(i > 0 and j > i, "3.8 block anchors")
new_38 = (
    "### 3.7 Small fatal counts and complete-report subsets\n\n"
    "In the 2024 FAT main sample, 8 of 28 countries had a 13-category sum below 20 (CY, DK, EE, IE, IS, LU, MT, SI; 4 to 15 recorded fatal accidents), whereas 6 of 28 had a reported fatal total below 20 (CY, EE, IS, LU, MT, SI); the two additional countries under the 13-category sum were Denmark (reported total 32, 13-category sum 15) and Ireland (reported total 29, 13-category sum 4). "
    "In 2014, 6 of 26 countries had a 13-category sum below 20 (CY, DK, EE, LU, MT, NO) and 4 had a reported fatal total below 20 (CY, EE, LU, MT). "
    "Random-effects pooling of the 2024 fatal shares on the logit scale and Dirichlet-multinomial shrinkage of the country shares are reported as sensitivity analyses in the Supplementary Material (Supplementary Table S8). "
    "Table S2 summarises the complete-report subsets; in 2024 the median D_GE4 shares in the clean_ge4 subset of 25 countries and in the 15 complete pairs were 39.1% and 42.5% for industrial premises, 13.2% and 11.3% for public areas, and 9.8% and 7.6% for construction sites, and the corresponding FAT medians in the clean_fat subset of 17 countries and in the 15 complete pairs were 22.5% and 22.5% for industrial premises, 29.6% and 29.6% for public areas, and 17.7% and 18.8% for construction sites. "
    "Rank correlations of the 13 categories with the main sample were 1.000 for D_GE4 clean_ge4, 0.995 for D_GE4 complete pairs and 0.972 for both FAT subsets, with a maximum absolute median difference of 4.6 points. Within the 15 complete pairs, the 2024 FAT minus D_GE4 difference was +15.5 points for public areas (p = 0.0008), +10.4 for construction sites (p = 0.0022) and −19.3 for industrial premises (p = 0.0022); the 2014 values in the 17 complete pairs were +15.9, +8.2 and −18.7 points.\n\n"
)
if i > 0 and j > i:
    text = text[:i] + new_38 + text[j:]

i = text.find("### 3.9 Adjustment for sector composition")
j = text.find("---\n\n## 4. Discussion")
need(i > 0 and j > i, "3.9 block anchors")
if i > 0 and j > i:
    text = text[:i] + text[j:]

# ---------------------------------------------------------------- 11. discussion
sub_once(
    "Adjustment for sector composition left the three primary differences in the same direction with intervals excluding zero (+15.78, +7.23 and −12.56 points), narrowing the construction-site difference from 10.86 to 7.23 points and the industrial-premises deficit from 16.70 to 12.56 points; the remaining contrast cannot be separated from sector-level differences in reporting or in within-sector composition.",
    "In a sensitivity analysis adjusting for sector composition (Supplementary Table S9), the three primary differences remained in the same direction with intervals excluding zero (+15.78, +7.23 and −12.56 points), narrowing the construction-site difference from 10.86 to 7.23 points and the industrial-premises deficit from 16.70 to 12.56 points; the remaining contrast cannot be separated from sector-level differences in reporting or in within-sector composition.",
    "discussion sector sentence",
)
sub_once(
    "A joint test of year indicators in the pooled repeated-measures model was significant for construction sites (p = 0.0073)",
    "A joint test of year indicators in the repeated-measures model (Supplementary Table S7) was significant for construction sites (p = 0.0073)",
    "discussion year test pointer",
)
sub_once(
    "Accounting for repeated country-years within countries left the pooled contrast unchanged: the country-cluster CR1, generalised-estimating-equation and mixed-model estimates agreed within 0.6 points for public areas, construction sites and industrial premises, and the 95% confidence intervals excluded zero in all three models for eight of the 13 categories. The co-primary random-effects logit pooling gave fatal shares of 29.5% for public areas, 22.5% for construction sites and 22.7% for industrial premises, close to the count-weighted aggregates and without reordering the leading categories, and a Dirichlet-multinomial shrinkage for the eight countries with small fatal counts gave shares of the same order, although the direction of shrinkage depended on the prior centre. The complete-report subsets reproduced the ranking of the main sample, with a rank correlation of at least 0.972. Across the small-count paired estimators the 2024 primary differences remained in the same direction with intervals excluding zero, while the 2014 construction-site interval included zero only under random-effects pooling.",
    "In sensitivity analyses, methods allowing for repeated country-years (Supplementary Table S7), random-effects logit pooling and Dirichlet-multinomial shrinkage of country shares (Supplementary Table S8) and the further paired-difference estimators (Table S4) gave estimates of the same sign and order as the co-primary summaries. The complete-report subsets reproduced the ranking of the main sample, with a rank correlation of at least 0.972.",
    "discussion sensitivity paragraph",
)
sub_once(
    "Several fatal shares rest on small counts; a DerSimonian-Laird random-effects logit pooling was therefore reported as a co-primary estimator alongside the unweighted country median and the count-weighted aggregate, with a Dirichlet-multinomial shrinkage as a sensitivity analysis, and the three summaries gave shares of the same order. For paired differences, the 20-pair subset with a fatal 13-category sum of at least 20, the Dirichlet-multinomial shrinkage and random-effects pooling gave primary contrasts of the same sign and order as the full-sample medians in 2024.",
    "Several fatal shares rest on small counts; random-effects logit pooling and Dirichlet-multinomial shrinkage of the country shares were therefore examined as sensitivity analyses alongside the unweighted country median and the count-weighted aggregate and gave shares of the same order (Supplementary Table S8). For paired differences, the co-primary estimators were the median over all pairs and the median over the 20-pair subset with a fatal 13-category sum of at least 20; the further sensitivity estimators are reported in Table S4.",
    "limitations sensitivity paragraph",
)
sub_once(
    "Adjustment for sector composition left these differences in the same direction and attenuated the construction-site contrast from 10.86 to 7.23 points.",
    "In a sensitivity analysis adjusting for sector composition (Supplementary Table S9), these differences remained in the same direction and the construction-site contrast was attenuated from 10.86 to 7.23 points.",
    "conclusions sector sentence",
)

# ---------------------------------------------------------------- 12. rebuild tables section
pre_tables, rest = text.split("\n## Tables\n", 1)
tables_part, post_tables = rest.split("\n---\n\n## Figure legends", 1)
post_tables = "\n---\n\n## Figure legends" + post_tables

# split table blocks
parts = re.split(r"(?m)(?=^### Table \d+\.)", tables_part)
intro = parts[0]
blocks = {}
for p in parts[1:]:
    m = re.match(r"^### Table (\d+)\.", p)
    if m:
        blocks[int(m.group(1))] = p.strip("\n")
need(sorted(blocks) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], f"table blocks found: {sorted(blocks)}")

# Table 2: drop Panel C
b2 = blocks[2]
c_idx = b2.find("**Panel C.")
need(c_idx > 0, "Table 2 Panel C anchor")
if c_idx > 0:
    b2 = b2[:c_idx].rstrip()
blocks[2] = b2

# Table 3 (old 5)
blocks[5] = blocks[5].replace("### Table 5. ", "### Table 3. ", 1)
# Table 4 (old 6)
blocks[6] = blocks[6].replace("### Table 6. ", "### Table 4. ", 1)
blocks[6] = blocks[6].replace("Main 2024 values are medians from Table 5.", "Main 2024 values are medians from Table 3.")
blocks[6] = blocks[6].replace("bootstrap 95% CIs are given in Table 9.", "bootstrap 95% CIs are given in Supplementary Table S9.")
# Table 5 (old 7)
blocks[7] = blocks[7].replace("### Table 7. ", "### Table 5. ", 1)
blocks[7] = blocks[7].replace("Median = unweighted country median as in Tables 2 and 3.", "Median = unweighted country median as in Table 2 and Supplementary Table S5.")
# Table 6 (old 10)
blocks[10] = blocks[10].replace("### Table 10. ", "### Table 6. ", 1)

new_tables_order = [(1, 1), (2, 2), (5, 3), (6, 4), (7, 5), (10, 6)]
out_blocks = []
for old_n, new_n in new_tables_order:
    b = blocks[old_n]
    need(b.startswith(f"### Table {new_n}."), f"renamed heading missing for old {old_n} -> new {new_n}")
    out_blocks.append(b)
text = pre_tables + "\n## Tables\n\n" + "\n\n".join(out_blocks) + "\n" + post_tables

io.open(S3 / "Manuscript_draft_v0.10.md", "w", encoding="utf-8").write(text)

# ---------------------------------------------------------------- checks
ab = re.search(r"## Abstract\s*\n(.+?)\n\n\*\*Key words", text, re.S).group(1).strip()
nwords = len(ab.split())
need(nwords == 200, f"abstract words not 200: {nwords}")
need("DRAFT v0.10" in text and "DRAFT v0.9" not in text, "draft marker")
need("random-effects" not in ab, "abstract still mentions random-effects")
headings = re.findall(r"^### Table (\d+)\.", text, re.M)
need(headings == ["1", "2", "3", "4", "5", "6"], f"main table headings: {headings}")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
need("**Panel C." not in text, "Panel C still in main text")
need(text.count("Panel B") >= 2, "Panel B present")
for old in ["### Table 7. Count-weighted", "### Table 8. Pooled", "### Table 9. Sector", "### Table 10. Country", "### 3.8 ", "### 3.9 "]:
    need(old not in text, f"leftover: {old}")
need("### 3.7 Small fatal counts and complete-report subsets" in text, "new 3.7 heading")
need("Table S5" in text and "Table S6" in text and "Table S8" in text and "Table S9" in text, "supplementary table citations")
need("Table 3 Panel B" in text, "Table 3 Panel B referenced in methods")
need(text.count("Table 5") == text.count("Table 5"), "")
chk["abstract_words"] = nwords
chk["chars"] = len(text)
chk["lines"] = text.count("\n") + 1
chk["tables"] = len(headings)
chk["figures"] = 5
chk["diff_chars_vs_v09"] = len(text) - len(v9)
json.dump(chk, open(S3 / "make_v10_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: chk[k] for k in chk if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])

# audit: every remaining "Table N" reference in body
body = text.split("## Tables", 1)[0]
print("--- body Table refs ---")
for mm in sorted(set(re.findall(r"Table (?:S?\d+)[A-Za-z]?(?: (?:Panel [A-Z]))?", body))):
    print(mm, body.count(mm))

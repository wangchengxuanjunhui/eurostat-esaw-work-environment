# -*- coding: utf-8 -*-
"""Build Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md for manuscript v0.10.

Combines the existing S2-S4 file (v0.7) with the tables moved out of the main text in v0.10:
  old Table 3 -> Table S5, old Table 4 -> Table S6, old Table 8 -> Table S7,
  old Table 2 Panel C -> Table S8, old Table 9 -> Table S9,
plus two short supplementary sections (S1 repeated-observation models, S2 sector adjustment).
"""
import io, json, re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2DIR = BASE / "阶段2-Eurostat作业环境"
v9 = io.open(S3 / "Manuscript_draft_v0.9.md", encoding="utf-8").read()
old_supp = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Tables_S2_S4.md", encoding="utf-8").read()
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


# extract main-text table blocks from v0.9
tables_part = v9.split("\n## Tables\n", 1)[1].split("\n---\n\n## Figure legends", 1)[0]
parts = re.split(r"(?m)(?=^### Table \d+\.)", tables_part)
blocks = {}
for p in parts[1:]:
    m = re.match(r"^### Table (\d+)\.", p)
    if m:
        blocks[int(m.group(1))] = p.strip("\n")
need(sorted(blocks) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], f"blocks: {sorted(blocks)}")

# old Table 2 Panel C
b2 = blocks[2]
p_idx = b2.find("**Panel C.")
need(p_idx > 0, "Panel C anchor")
panel_c = b2[p_idx:].strip("\n")

# old S2-S4 body
s_idx = old_supp.find("## Table S2.")
need(s_idx > 0, "S2 anchor")
s234 = old_supp[s_idx:].strip("\n")
s234 = s234.replace(
    "Table 5 Panel B of the manuscript reports the co-primary estimators A and B1.",
    "Table 3 Panel B of the manuscript reports the co-primary estimators A and B1.",
)

# headings
t5 = blocks[3].replace(
    "### Table 3. Composition of the 2014 main sample and of the pooled main sample, 13-category sum denominator",
    "### Table S5. Composition of the 2014 main sample and of the pooled main sample, 13-category sum denominator", 1)
t6 = blocks[4].replace(
    "### Table 4. Median annual shares of the leading working-environment categories, 2014–2024 (13-category sum denominator, break-flagged country-years excluded)",
    "### Table S6. Median annual shares of the leading working-environment categories, 2014–2024 (13-category sum denominator, break-flagged country-years excluded)", 1)
t7 = blocks[8].replace(
    "### Table 8. Pooled FAT minus D_GE4 difference in working-environment shares (298 paired country-years, 29 countries, percentage points) with methods accounting for repeated observations",
    "### Table S7. Pooled FAT minus D_GE4 difference in working-environment shares (298 paired country-years, 29 countries, percentage points) with methods accounting for repeated observations", 1)
t9 = blocks[9].replace(
    "### Table 9. Sector-composition adjustment of working-environment shares, 2024 and 2014 (main sample; 13-category sum denominator)",
    "### Table S9. Sector-composition adjustment of working-environment shares, 2024 and 2014 (main sample; 13-category sum denominator)", 1)
# Table S8 from Panel C
t8_body = panel_c.replace(
    "**Panel C. Random-effects pooled logit share for 2024 fatal accidents and count-weighted aggregate (co-primary summaries for small fatal counts)**",
    "### Table S8. Random-effects pooled logit share for 2024 fatal accidents, count-weighted aggregate and country median (six focus categories, 2024 main sample, 28 countries)", 1)

s1_text = (
    "## Supplementary Section S1. Pooled paired differences accounting for repeated country-years\n\n"
    "Because a country contributed up to 11 country-years, the pooled paired difference across the 298 paired country-years was additionally estimated with methods that allow for within-country correlation: an ordinary least squares regression of the paired difference on an intercept with country-cluster CR1 standard errors (t distribution with 28 degrees of freedom), a Gaussian generalised estimating equation with an exchangeable working correlation clustered by country, and a linear mixed model with a country random intercept estimated by profile restricted maximum likelihood. A joint Wald test of year fixed effects and a re-estimate excluding the 36 break-flagged pairs were also run. "
    "For public areas the country-cluster mean difference with CR1 standard errors was +13.44 percentage points (95% CI 9.54–17.34; p < 0.0001), the exchangeable generalised estimating equation gave +12.86 points and the random-intercept mixed model +12.83 points (95% CI 8.66–16.99), with an intraclass correlation of 0.576. For construction sites the three estimates were +10.09 points (95% CI 4.86–15.31; p = 0.0005), +10.83 and +10.85 points (ICC 0.645); for industrial premises they were −15.61 points (95% CI −19.94 to −11.28; p < 0.0001), −15.09 and −15.09 points (ICC 0.521). Eight of the 13 categories (IND, CON, AGR, SERV, HLTH, PUB, HOM_IN and AIR) had 95% confidence intervals excluding zero in all three models. Excluding the 36 break-flagged pairs left 264 pairs and estimates of +13.66 points for public areas, +10.10 for construction sites and −15.69 for industrial premises, within 0.5 points of the main estimates. A joint test of ten year indicators was not significant for public areas (p = 0.0630) or industrial premises (p = 0.0785) but was for construction sites (p = 0.0073); the year test compares annual country means across the eleven years of the pooled sample and does not test the single 2014-to-2024 paired change reported in Section 3.5 of the manuscript. The annual country means of the construction-site paired difference were 6.32 points in 2014, 6.65 in 2016, 14.04 in 2022, 7.39 in 2023 and 13.93 in 2024, so the year test reflects variation among the eleven annual samples, which include different country sets and the 2020 break-in-series year. Under the DerSimonian-Laird random-effects pooling (Table S4), the 2014 construction-site difference was +6.25 points (95% CI −0.80 to 13.30; I² = 83.3%), with an interval including zero."
)

dirichlet_text = (
    "In a further sensitivity analysis, a Dirichlet-multinomial empirical-Bayes shrinkage towards the count-weighted aggregate was applied to the country shares, with the concentration maximised by marginal likelihood at 38.15 for 2024 fatal accidents. "
    "The largest posterior shift was 0.5395, from 0.750 to 0.282 for industrial premises in Ireland and from 0.800 to 0.261 for construction sites in Iceland; zero-count cells received posterior means of 0.148–0.210 for industrial premises (4 countries), 0.172 for construction sites (1 country), 0.259–0.265 for public areas (2 countries), 0.065–0.098 for agricultural areas (5 countries) and 0.045–0.074 for commercial services and office areas (8 countries). "
    "The country median moved towards the weighted aggregate for fatal public areas (27.14% to 28.87%), construction sites (21.49% to 19.78%) and industrial premises (21.52% to 22.44%), and the ordering of the categories was unchanged. With a flat prior the public-area median fell to 24.27%, so the direction of shrinkage depends on the prior centre and the shrinkage does not replace the country medians or the count-weighted aggregates. D_GE4 contained no small-count country, and its largest shrinkage shift was 0.0024."
)

s2_text = (
    "## Supplementary Section S2. Adjustment for sector composition\n\n"
    "To examine whether the working-environment composition reflected the sectoral mix of recorded accidents, a sector-composition adjustment was added as a sensitivity analysis. Counts by one-digit NACE Rev. 2 sector (sections A to U plus unknown) and working environment were retrieved from the same dataset for 2014 and 2024 on 24 December 2026 and grouped into six broad sectors (agriculture; industry; construction; trade, transport and accommodation; business and other services; public administration and services) plus unknown. "
    "For each country-year, the sector weight was the count in a sector divided by the count in all known sectors, and the sector-specific working-environment distribution was pooled across all countries in the same year and severity. The expected share under the country's sector mix was the weighted sum of the sector-specific distributions, and the adjusted share was the observed share minus the expected share plus the count-weighted aggregate share (indirect standardisation). "
    "Paired differences were re-estimated from the adjusted shares with the same bootstrap procedure (2,000 country-cluster replicates, seed 20261224). As a regression sensitivity, the country share was regressed on its centred broad-sector shares by ordinary least squares and by count-weighted least squares, and the residual was added to the overall mean.\n\n"
    "The sectoral mix of recorded accidents differed between severity categories. In 2024, the median country's recorded accidents were distributed across agriculture (13.53% for FAT and 2.88% for D_GE4), industry (18.81% and 24.90%), construction (23.76% and 12.10%) and public administration and services (5.73% and 17.84%); trade, transport and accommodation accounted for 25.68% and 26.28% and business and other services for 6.02% and 8.68%. "
    "After indirect standardisation for sector mix, the 2024 median FAT share was 29.51% for public areas (observed 27.14%), 20.48% for construction sites (21.49%) and 20.81% for industrial premises (21.52%); the median D_GE4 share was 34.91% for industrial premises (37.95%), 10.70% for construction sites (9.82%) and 13.88% for public areas (13.83%) (Table S9). "
    "Rank correlations between observed and adjusted country shares were 0.926 for FAT public areas, 0.777 for FAT construction sites and 0.902 for FAT industrial premises, and 0.965, 0.904 and 0.813 for the corresponding D_GE4 categories. "
    "The three primary paired differences remained in the same direction with 95% intervals excluding zero: +15.78 points for public areas (95% CI 11.44–19.30; 25 of 28 countries in the same direction), +7.23 for construction sites (5.76–13.71; 25 of 28) and −12.56 for industrial premises (−16.32 to −7.90; 26 of 28), against unadjusted +13.95, +10.86 and −16.70 points; the 2014 adjusted differences were +18.18, +8.54 and −15.89 points. "
    "In the regression sensitivity, the 2024 FAT construction-site median share rose to 26.59% under ordinary least squares and 23.06% under count-weighted least squares (observed 21.49%); all other focus-category shifts were within 3.18 points. The sector counts covered 26 countries in 2014 and 28 in 2024, and the ratio of the sector-summed total to the panel total had a median of 1.00 and a minimum of 0.96 (FAT 2024), with no country below 0.95. "
    "Across the 28 countries in 2024, the median absolute shift between observed and adjusted fatal shares was 3.58 points for construction sites, 1.89 for industrial premises and 2.91 for public areas, with a maximum single-country shift of 19.49 points (Iceland, construction sites), 10.27 (Denmark, industrial premises) and 15.08 (Malta, public areas); the Spearman correlation between observed and adjusted country shares was 0.777, 0.902 and 0.926."
)

header = (
    "# Supplementary Tables S2 to S9 and Supplementary Sections S1 and S2 — Working-environment composition of non-fatal and fatal occupational accidents in 31 European countries, 2014–2024\n\n"
    "This file contains the supplementary tables of the manuscript (v0.10). Tables S2 to S4 were moved out of the main text in v0.7 and are reproduced unchanged; Tables S5 and S6 (old main-text Tables 3 and 4) and Tables S7 to S9 (old Table 8, Table 2 Panel C and Table 9), together with Supplementary Sections S1 and S2, were moved out of the main text in v0.10. Table S1 (country-year full table) is provided separately as Eurostat_WorkEnv_Table_S1.docx and .pdf.\n\n"
)

supp = (
    header + s234 + "\n\n" + t5 + "\n\n" + t6 + "\n\n" + s1_text + "\n\n" + t7 + "\n\n" + dirichlet_text + "\n\n" + t8_body + "\n\n" + s2_text + "\n\n" + t9 + "\n"
)

out_name = "Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md"
io.open(S3 / out_name, "w", encoding="utf-8").write(supp)

# ------------------------------------------------------------------ checks
need(len(re.findall(r"^#{2,3} (?:Supplementary )?Table S\d+\.", supp, re.M)) == 8, "8 supplementary table headings S2..S9")
for n in range(2, 10):
    need(f"Table S{n}." in supp, f"Table S{n} heading present")
# table S5 / S6 rows
s5 = supp.split("### Table S5.")[1].split("### Table S6.")[0]
need(s5.count("\n| ") >= 14, f"S5 rows {s5.count(chr(10) + '| ')}")
s6 = supp.split("### Table S6.")[1].split("## Supplementary Section S1")[0]
need(s6.count("\n| ") == 12, f"S6 rows {s6.count(chr(10) + '| ')}")
s7 = supp.split("### Table S7.")[1].split("In a further sensitivity analysis")[0]
need(s7.count("\n| ") >= 14, f"S7 rows {s7.count(chr(10) + '| ')}")
s9 = supp.split("### Table S9.")[1]
need(all(f"**Panel {p}." in s9 for p in ("A", "B", "C")), "S9 panels A B C")
need("Table 3 Panel B of the manuscript" in supp, "S4 footnote updated to Table 3 Panel B")
need("Table 5 Panel B" not in supp, "old Table 5 Panel B pointer removed from supplement")
need("random-effects pooled logit share" in supp.lower(), "S8 present")
need("M_hat" not in supp, "no json key leakage")
# content identity vs v0.9 blocks
need(blocks[3].split("\n", 1)[1].strip() == t5.split("\n", 1)[1].strip(), "S5 body identical to old Table 3")
need(blocks[4].split("\n", 1)[1].strip() == t6.split("\n", 1)[1].strip(), "S6 body identical to old Table 4")
need(blocks[8].split("\n", 1)[1].strip() == t7.split("\n", 1)[1].strip(), "S7 body identical to old Table 8")
need(blocks[9].split("\n", 1)[1].strip() == t9.split("\n", 1)[1].strip(), "S9 body identical to old Table 9")
# Dirichlet numbers vs results_smallcount_v04.json
sc = json.load(open(S2DIR / "results_smallcount_v04.json", encoding="utf-8"))
y = sc["by_year"]["2024"]["FAT"]
need(abs(y["M_hat"] - 38.1542) < 1e-3 and "38.15" in supp, "M_hat 38.15")
need(abs(y["max_abs_shift_post_vs_raw"] - 0.539498) < 1e-4 and "0.5395" in supp, "max shift 0.5395")
need(abs(y["median_comparison"]["PUB"]["median_post_mean"] - 0.288705) < 1e-4 and "28.87%" in supp, "PUB post median 28.87")
need(abs(y["median_comparison"]["CON"]["median_post_mean"] - 0.197785) < 1e-4 and "19.78%" in supp, "CON post median 19.78")
need(abs(y["median_comparison"]["IND"]["median_post_mean"] - 0.224369) < 1e-4 and "22.44%" in supp, "IND post median 22.44")
need(abs(y["median_comparison"]["PUB"]["median_flat_post_mean"] - 0.242731) < 1e-4 and "24.27%" in supp, "PUB flat median 24.27")

chk.update({"file": out_name, "chars": len(supp), "lines": supp.count("\n") + 1,
            "supp_tables": len(re.findall(r"^### Table S\d+\.", supp, re.M))})
json.dump(chk, open(S3 / "make_supp_v10_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: chk[k] for k in chk if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])

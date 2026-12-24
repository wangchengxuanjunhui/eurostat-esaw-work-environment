# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.15.md from v0.14 (round-010 candidate 1, hsw_ph3_02).

Responds to Gate B v0.14 P0-1, P0-2 and P1-4 (title/abstract country coverage):
  P0-1 / P0-2: the restricted main sample from stage 2 v0.9
      (results_main_restricted_v09.json) becomes the primary analysis:
      main D_GE4 = valid & no-information share <= 0.20 (2024 n=25; 2014 n=23);
      main FAT = valid & no-information share <= 0.20 & 13-cat fatal sum >= 20
      (2024 n=17; 2014 n=17);
      main paired = complete pairs (2024 n=15; 2014 n=17).
      The full valid sample (2024 28/28; 2014 26/26; 28 & 26 pairs), the
      20-pair fatal-count subset (B1), the reported-total denominator and the
      further estimators are sensitivity analyses.
  P1-4: title and abstract now state 29 countries with valid data over
      2014-2024 and the 2024 main sample sizes (25 D_GE4, 17 FAT, 15 pairs).
  Table 2 Panel A, Table 3 Panel A/B and Table 4 are regenerated for the new
  primary sample; Tables 5-7 and Figure legends are relabelled as full valid
  sample (sensitivity). v0.14 is left untouched.
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
raw = io.open(S3 / "Manuscript_draft_v0.14.md", encoding="utf-8").read()
lines = raw.split("\n")
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


def rep(text, old, new, tag, count=1):
    need(text.count(old) == count, f"{tag}: count={text.count(old)}")
    return text.replace(old, new, count)


need(len(lines) == 508, f"v0.14 lines {len(lines)}")
R = json.load(open(S2 / "results_main_restricted_v09.json", encoding="utf-8"))
cats = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR",
        "UNDGRD", "WTR", "HPR", "OTH"]
names = {
    "IND": "IND Industrial premises",
    "SERV": "SERV Commercial services and office areas",
    "PUB": "PUB Public areas",
    "CON": "CON Construction sites",
    "HLTH": "HLTH Health and medical facilities",
    "AGR": "AGR Agricultural, forestry and fishery areas",
    "HOM_IN": "HOM_IN Residential areas",
    "SPRT": "SPRT Sports facilities",
    "WTR": "WTR Water or water-related locations",
    "OTH": "OTH Other locations not elsewhere classified",
    "AIR": "AIR Air or high altitude",
    "UNDGRD": "UNDGRD Underground locations",
    "HPR": "HPR High-pressure environments",
}
order_t2 = ["IND", "SERV", "PUB", "CON", "HLTH", "AGR", "HOM_IN", "SPRT", "WTR", "OTH", "AIR", "UNDGRD", "HPR"]
order_t3 = ["PUB", "CON", "IND", "AGR", "SERV", "HLTH", "HOM_IN", "SPRT", "WTR", "AIR", "UNDGRD", "HPR", "OTH"]

L = list(lines)

# ---------------- header, title, abstract ----------------
need(L[0].startswith("> **DRAFT v0.14"), "header anchor")
L[0] = (
    "> **DRAFT v0.15 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.14 re-review).** "
    "Prepared 2026-12-24 for round-010 candidate 1. v0.15 makes the restricted main sample from stage-2 v0.9 the primary analysis "
    "(main D_GE4 = no-information share <= 20%; main FAT = no-information share <= 20% and 13-category fatal sum >= 20; main paired = complete pairs), "
    "rewriting the Abstract, Sections 2.2, 2.3, 3.1, 3.2, 3.4, 3.5 and 3.7, Table 1 to Table 4 and the Discussion, Limitations and Conclusions; "
    "the full valid sample, the 20-pair fatal-count subset (B1) and the other estimators are sensitivity analyses. Title and abstract now state "
    "29 countries with valid data over 2014-2024 and the 2024 main sample sizes. Harvard author-date citations, 7 tables, 5 figure legends, "
    "3 Safety Science self-citations. Descriptive ecological analysis; no causal claims."
)
need("31 European countries" in L[2], "title anchor")
L[2] = L[2].replace("in 31 European countries, 2014–2024", "in 29 European countries with valid data, 2014–2024", 1)
abstract_new = (
    "The working-environment profile of European occupational accidents is little described. We analysed Eurostat European Statistics on "
    "Accidents at Work (hsw_ph3_02; all industries), 29 countries with valid data, 2014–2024. Shares of the 13 classified working-environment "
    "categories used the 13-category sum denominator, with country medians as the primary summary; count-weighted aggregates were secondary. "
    "The 2024 main sample required a no-information share of at most 20% (and for fatal accidents at least 20 classified fatal accidents): "
    "25 countries for non-fatal accidents with more than three days of absence (D_GE4), 17 for fatal accidents (FAT) and 15 complete pairs. "
    "Median D_GE4 shares were 39.07% for industrial premises, 19.35% for commercial services and office areas, 13.21% for public areas and "
    "9.81% for construction sites; median FAT shares were 29.63% for public areas, 22.50% for industrial premises and 17.72% for construction "
    "sites. Within the 15 complete pairs, FAT exceeded D_GE4 by 15.50 points in public areas and 10.40 in construction sites and was 19.33 "
    "lower in industrial premises; across all 28 valid pairs the differences were 13.95, 10.86 and −16.70. Between 2014 and 2024, no change "
    "was detected after Benjamini–Hochberg correction. Fatal and non-fatal profiles differed."
)
need(L[16].startswith("The working-environment profile of European occupational accidents is little described."), "abstract anchor")
L[16] = abstract_new
nwords = len(abstract_new.split())
need(nwords <= 200, f"abstract words {nwords}")

# ---------------- Methods 2.2 / 2.3 / 2.4 ----------------
old = ("The main sample comprised all valid country-years, with the 13-category sum as the main denominator and the no-information share "
       "reported in full rather than used as an inclusion criterion. A complete-report subset was defined for sensitivity analysis: "
       "`clean_ge4` required a no-information share of at most 0.20, and `clean_fat` required a no-information share of at most 0.20 and at "
       "least 20 fatal accidents. Country-years in which both severity categories met the complete-report criteria were termed complete pairs.")
new = ("The main sample comprised valid country-years meeting the complete-report criteria: `clean_ge4` required a no-information share of at "
       "most 0.20, and `clean_fat` required a no-information share of at most 0.20 and a fatal 13-category sum of at least 20. Country-years in "
       "which both severity categories met these criteria were termed complete pairs and formed the main sample for paired contrasts. All valid "
       "country-years meeting the basic validity criteria alone constituted the full valid sample and were analysed as sensitivity analyses.")
L[56] = rep(L[56], old, new, "2.2 first para")
L[58] = rep(L[58], "The main sample is therefore an unbalanced country-year sample", "The full valid sample is therefore an unbalanced country-year sample", "2.2 second para")
old = ("One summary was primary for composition: the unweighted country median, computed with the 13-category sum as the primary denominator. "
       "For paired differences, one estimator was primary: the median difference restricted to pairs with a fatal 13-category sum of at least "
       "20 (20 pairs in both 2024 and 2014; B1) (Table 3 Panel B). The count-weighted contributing-country aggregate, count-weighted paired "
       "differences, the reported-total denominator, the complete-report subsets, the full-sample paired estimator (A) and the further "
       "estimators were sensitivity analyses; their definitions and all sensitivity analyses are given in the Supplementary Material "
       "(Supplementary Section S3; Tables S2–S4 and S7–S9).")
new = ("One summary was primary for composition: the unweighted country median in the restricted main sample, computed with the 13-category sum "
       "as the primary denominator. For paired differences, one estimator was primary: the median difference in the complete-pair main sample "
       "(15 pairs in 2024 and 17 in 2014) (Table 3 Panel B). The full valid sample (28 countries and 28 pairs in 2024; 26 and 26 in 2014), the "
       "subset of pairs with a fatal 13-category sum of at least 20 (20 pairs; B1), the count-weighted contributing-country aggregate, "
       "count-weighted paired differences, the reported-total denominator and the further estimators were sensitivity analyses; their "
       "definitions and all sensitivity analyses are given in the Supplementary Material (Supplementary Section S3; Tables S2–S4 and S7–S9).")
L[64] = rep(L[64], old, new, "2.3 primary sentence")
L[72] = rep(L[72], "In 2024, the main sample included 28 countries for D_GE4 and 28 countries for FAT.",
            "In 2024, the restricted main sample included 25 countries for D_GE4 and 17 countries for FAT (full valid sample: 28 and 28).",
            "2.4 sample sizes")

# ---------------- Results 3.1 ----------------
old = ("In 2024, the main sample comprised 28 countries for D_GE4 and 28 for FAT (Belgium and Sweden had a 13-category sum of zero, and the "
       "United Kingdom had no data); in 2014 both severity categories comprised 26 countries (Belgium, Greece, Finland, Iceland and Sweden were "
       "not valid). The same 25 countries were valid in both 2014 and 2024. The full country-year table is given as Table S1 (341 rows, 162 "
       "columns), with a column-by-column codebook defining all 162 columns (Table_S1_codebook.md). The complete-report subsets in 2024 comprised "
       "25 countries for D_GE4, 17 for FAT and 15 complete pairs; in 2014 the corresponding numbers were 23, 17 and 17.")
new = ("In 2024, the full valid sample comprised 28 countries for D_GE4 and 28 for FAT (Belgium and Sweden had a 13-category sum of zero, and the "
       "United Kingdom had no data); in 2014 both severity categories comprised 26 countries (Belgium, Greece, Finland, Iceland and Sweden were "
       "not valid). The same 25 countries were valid in both 2014 and 2024. The full country-year table is given as Table S1 (341 rows, 162 "
       "columns), with a column-by-column codebook defining all 162 columns (Table_S1_codebook.md). The restricted main sample comprised 25 "
       "countries for D_GE4 and 17 for FAT in 2024 (15 complete pairs), and 23, 17 and 17 countries in 2014; the full valid sample and the "
       "20-pair fatal-count subset were analysed as sensitivity analyses.")
L[80] = rep(L[80], old, new, "3.1 para")

# ---------------- Results 3.2 ----------------
def comp_row(cat, sev, yr="2024"):
    x = R["main_composition"][yr][sev][cat]
    return f"{x['median']*100:.2f}% ({x['q1']*100:.2f}–{x['q3']*100:.2f}), CI {x['ci95'][0]*100:.2f}–{x['ci95'][1]*100:.2f}"

p1 = (
    "Table 2 shows the 2024 cross-section for the restricted main sample. In the main D_GE4 sample of 25 countries, the largest median shares "
    "under the 13-category denominator were industrial premises (IND) at 39.07% (Q1 31.15%; Q3 44.26%; bootstrap 95% CI 31.42–42.56), commercial "
    "services and office areas (SERV) at 19.35% (15.94–20.56; CI 16.17–19.59), public areas (PUB) at 13.21% (10.77–17.59; CI 11.05–17.58), "
    "construction sites (CON) at 9.81% (6.67–13.29; CI 6.77–13.16) and health and medical facilities (HLTH) at 5.77% (4.05–7.28; CI 4.84–7.06). "
    "Agricultural areas (AGR) accounted for 3.25% (2.17–4.54; CI 2.36–4.50) and residential areas (HOM_IN) for 2.61% (1.63–3.38; CI 1.68–3.05). "
    "The remaining six categories each had a median share at or below 0.77%: sports facilities 0.77%, water-related locations 0.47%, other "
    "locations 0.32%, air or high altitude 0.24%, underground locations 0.10% and high-pressure environments 0.00%."
)
p2 = (
    "For fatal accidents in the restricted main sample of 17 countries, the largest median shares were public areas (PUB) at 29.63% (Q1 24.40%; "
    "Q3 32.50%; bootstrap 95% CI 24.40–32.50), industrial premises (IND) at 22.50% (14.81–26.27; CI 14.81–26.27), construction sites (CON) at "
    "17.72% (14.06–23.20; CI 14.06–23.20) and agricultural areas (AGR) at 9.27% (7.50–14.81; CI 7.50–14.81), followed by commercial services and "
    "office areas (SERV) at 4.55% (1.94–5.56; CI 1.94–5.56) and air or high altitude at 2.40% (0.00–4.55). Residential areas accounted for 1.85% "
    "(0.00–2.50) and water-related locations for 1.20% (0.00–2.00); the remaining five categories each had a median share of 0.00%."
)
need(L[88].startswith("Table 2 shows the 2024 cross-section."), "3.2 p1 anchor")
need(L[90].startswith("For fatal accidents in the main sample of 28 countries,"), "3.2 p2 anchor")
L[88] = p1
L[90] = p2
s = (" In the full valid sample of 28 countries (sensitivity analysis), the median D_GE4 shares were 37.95% for industrial premises, 19.28% "
     "for commercial services and office areas, 13.83% for public areas and 9.82% for construction sites, and the median FAT shares were "
     "27.14% for public areas, 21.52% for industrial premises and 21.49% for construction sites; the rank correlation between the restricted "
     "main sample and the full valid sample was 1.000 for D_GE4 and 0.972 for FAT, with a maximum absolute median difference of 1.11 and 3.76 "
     "percentage points.")
L[90] = L[90] + s
L[92] = rep(L[92], "Country-specific D_GE4 shares in 2024 ranged", "Country-specific D_GE4 shares in the full valid sample of 28 countries in 2024 ranged", "3.2 range")
L[92] = rep(L[92], "for all 28 countries. Table 7 gives", "for all 28 countries in the full valid sample. Table 7 gives", "3.2 Table6 pointer")
need(L[92].count("Table 7 gives the country-level 2024 shares of the eight leading categories") == 1, "3.2 Table7 sentence")
L[92] = rep(L[92], "in both severity categories for all 28 countries, with Wilson 95% intervals and denominators.",
            "in both severity categories for all 28 countries in the full valid sample, with Wilson 95% intervals and denominators.", "3.2 Table7 full")

# ---------------- Results 3.4 ----------------
def fmt_pm(v, lo_txt):
    return v


def paired_cell(cat, yr):
    x = R["main_paired"][yr]["by_category"][cat]
    return x


p34_1 = (
    "Table 3 shows the within-country-year difference between the FAT share and the D_GE4 share. In 2024, 15 country-years met the complete-report "
    "criteria for both severity categories and formed the primary paired sample. For the primary outcome P1, the FAT minus D_GE4 difference in the "
    "share of public areas was +15.50 percentage points (Q1 12.04; Q3 18.18; bootstrap 95% CI 12.04–18.18), with a higher FAT share in 14 of 15 "
    "pairs and a lower share in 1 (Wilcoxon p = 0.0008, BH q = 0.0033). For the primary outcome P2, the difference in the share of construction "
    "sites was +10.40 points (Q1 2.72; Q3 15.71; CI 2.72–18.78), with 13 of 15 pairs higher and 2 lower (Wilcoxon p = 0.0022, BH q = 0.0048). For "
    "the primary outcome P3, the difference in the share of industrial premises was −19.33 points (Q1 −28.81; Q3 −9.73; CI −28.81 to −9.15), with "
    "1 of 15 pairs higher and 14 lower (Wilcoxon p = 0.0022, BH q = 0.0048). Across the full valid sample of 28 pairs (sensitivity estimator A), "
    "the median differences were +13.95 points for public areas (Q1 5.67; Q3 20.48; CI 10.69–17.61; 24 of 28 pairs; Wilcoxon p = 0.0003, BH "
    "q = 0.0006), +10.86 for construction sites (Q1 2.72; Q3 18.78; CI 5.28–15.56; 24 of 28; p = 0.0002, q = 0.0006) and −16.70 for industrial "
    "premises (Q1 −28.25; Q3 −8.99; CI −20.57 to −9.44; 2 of 28; p = 0.0003, q = 0.0006); among the 20 pairs with a fatal 13-category sum of at "
    "least 20 (sensitivity estimator B1), the differences were +15.07 (CI 12.37–19.33), +9.60 (CI 5.26–15.09) and −18.03 (CI −22.12 to −9.73). "
    "Further sensitivity estimators (reported-total threshold, Dirichlet-multinomial shrinkage and random-effects pooling) are reported in Table S4. "
    "In the primary paired sample, the FAT share was also higher for agricultural areas (+7.71 points; 14 of 15 pairs; q = 0.0033) and lower for "
    "commercial services and office areas (−14.23; 0 of 15; q = 0.0033), health and medical facilities (−5.17; 0 of 14; q = 0.0033), residential "
    "areas (−1.08; 3 of 12), sports facilities (−0.63; 3 of 11) and other locations (−0.35; 1 of 11; q = 0.0372). For air or high altitude the "
    "median difference was +2.29 points (10 of 15 pairs; p = 0.0106, q = 0.0197), for water-related locations +0.96 points (9 of 15; p = 0.0268, "
    "q = 0.0387), and for underground locations and high-pressure environments 0.00 points."
)
p34_2 = (
    "The 2014 complete-pair comparison (17 pairs) showed the same direction: +15.91 points for public areas (16 of 17 pairs higher; q = 0.0013), "
    "+8.25 for construction sites (14 of 17; q = 0.0048), +5.47 for agricultural areas (16 of 17; q = 0.0013), −18.71 for industrial premises "
    "(1 of 17; q = 0.0030), −14.24 for commercial services and office areas (0 of 17; q = 0.0013) and −4.36 for health and medical facilities "
    "(0 of 16; q = 0.0013). In the 2014 full valid sample of 26 pairs the corresponding differences were +17.60, +8.22 and −19.81 points for public "
    "areas, construction sites and industrial premises. Across the pooled full valid sample of 298 paired country-years in 29 countries, the median "
    "FAT minus D_GE4 difference was +15.28 points for public areas (Q1 6.03; Q3 21.74; CI 11.05–17.44; country-mean test q = 0.0002), +9.00 for "
    "construction sites (CI 7.15–11.17; 246 of 298; q = 0.0006), +3.84 for agricultural areas (220 of 298; q < 0.0001), −17.69 for industrial "
    "premises (CI −20.70 to −12.77; 31 of 298; q < 0.0001), −13.49 for commercial services and office areas (5 of 298; q < 0.0001), −5.16 for "
    "health and medical facilities (4 of 298; q < 0.0001), −1.15 for residential areas (58 of 298) and −0.68 for sports facilities (37 of 298); "
    "the remaining categories each had a median difference between −0.06 and +0.10 points."
)
need(L[104].startswith("Table 3 shows the within-country-year difference"), "3.4 p1 anchor")
need(L[106].startswith("The 2014 paired comparison (26 country-years) showed the same direction:"), "3.4 p2 anchor")
L[104] = p34_1
L[106] = p34_2

# ---------------- Results 3.5 para 2 ----------------
old35 = ("The paired differences were stable across sensitivity analyses (Table 4). With the reported-total denominator in 2024 (28 pairs), "
         "the FAT minus D_GE4 difference was +13.25 points for public areas, +9.02 for construction sites and −16.41 for industrial premises; "
         "in the complete-pair subset of 2024 (15 pairs), +15.50, +10.40 and −19.33 points (p = 0.0008, 0.0022 and 0.0022); with a minimum of "
         "20 fatal accidents in the reported total (22 countries), +15.07, +9.60 and −16.70 points; and excluding all break-flagged country-years "
         "(264 pooled pairs), +15.33, +9.10 and −18.04 points. In 2020, reported separately (28 pairs, all break-flagged), the differences were "
         "+10.86, +7.04 and −14.80 points.")
new35 = ("The paired differences were stable across sensitivity analyses (Table 4). In the complete-pair main sample, the 2024 FAT minus D_GE4 "
         "differences were +15.50 points for public areas, +10.40 for construction sites and −19.33 for industrial premises (p = 0.0008, 0.0022 "
         "and 0.0022); the full valid sample gave +13.95, +10.86 and −16.70 points, the reported-total denominator +13.25, +9.02 and −16.41 "
         "points, the subset with a reported fatal total of at least 20 (22 pairs) +15.07, +9.60 and −16.70 points, and excluding all break-flagged country-years "
         "(264 pooled pairs) +15.33, +9.10 and −18.04 points. In 2020, reported separately (28 pairs, all break-flagged), the differences were "
         "+10.86, +7.04 and −14.80 points.")
L[112] = rep(L[112], old35, new35, "3.5 para2 lead")
L[112] = rep(L[112], "Among the 28 FAT main-sample countries in 2024", "Among the 28 FAT countries of the full valid sample in 2024", "3.5 FAT 28 label")
L[112] = rep(L[112], "against unadjusted +13.95, +10.86 and −16.70 points", "against unadjusted full-sample +13.95, +10.86 and −16.70 points", "3.5 unadjusted label")

# ---------------- Results 3.6 ----------------
L[116] = rep(L[116], "against country medians of 37.95%, 19.28%, 13.83% and 9.82%", "against full-sample country medians of 37.95%, 19.28%, 13.83% and 9.82%", "3.6 medians D")
L[116] = rep(L[116], "against country medians of 27.14%, 21.52% and 21.49%", "against full-sample country medians of 27.14%, 21.52% and 21.49%", "3.6 medians F")

# ---------------- Results 3.7 (replace whole line) ----------------
p37 = (
    "In the 2024 full valid FAT sample of 28 countries, 8 had a 13-category sum below 20 (CY, DK, EE, IE, IS, LU, MT, SI; 4 to 15 recorded fatal "
    "accidents) and 5 had a no-information share above 20% (DK, FI, HR, IE, IT); their exclusion left 17 countries in the restricted main FAT "
    "sample. In 2014, 6 of 26 countries had a 13-category sum below 20 (CY, DK, EE, LU, MT, NO), and the main FAT sample comprised 17 countries; "
    "for D_GE4 the main sample comprised 25 countries in 2024 and 23 in 2014 after excluding country-years with a no-information share above 20%. "
    "Random-effects pooling of the 2024 fatal shares on the logit scale and Dirichlet-multinomial shrinkage of the country shares are reported as "
    "sensitivity analyses in the Supplementary Material (Supplementary Table S8). Table S2 summarises the restricted main sample and the complete "
    "pairs; in 2024 the median D_GE4 shares in the clean_ge4 subset of 25 countries and in the 15 complete pairs were 39.1% and 42.5% for "
    "industrial premises, 13.2% and 11.3% for public areas, and 9.8% and 7.6% for construction sites, and the corresponding FAT medians in the "
    "clean_fat subset of 17 countries and in the 15 complete pairs were 22.5% and 22.5% for industrial premises, 29.6% and 29.6% for public "
    "areas, and 17.7% and 18.8% for construction sites. Correlations of the 13-category ranking between the restricted main sample and the full "
    "valid sample were 1.000 for D_GE4 and 0.972 for FAT, with a maximum absolute median difference of 1.11 and 3.76 percentage points. Within "
    "the 15 complete pairs, the 2024 FAT minus D_GE4 difference was +15.50 points for public areas (p = 0.0008), +10.40 for construction sites "
    "(p = 0.0022) and −19.33 for industrial premises (p = 0.0022); the 2014 values in the 17 complete pairs were +15.91, +8.25 and −18.71 points."
)
need(L[120].startswith("In the 2024 FAT main sample, 8 of 28 countries"), "3.7 anchor")
L[120] = p37

# ---------------- Discussion ----------------
d1 = (
    "This descriptive ecological analysis of Eurostat ESAW data for 29 European countries with valid data found that the working-environment "
    "composition of recorded occupational injuries differed markedly by severity. In 2024, in the restricted main sample, non-fatal accidents were "
    "concentrated in industrial premises (median 39.07% of the 13-category sum), commercial services and office areas (19.35%), public areas "
    "(13.21%) and construction sites (9.81%). Fatal accidents were concentrated in public areas (29.63%), industrial premises (22.50%), "
    "construction sites (17.72%) and agricultural areas (9.27%). Within the same country-year, the primary paired estimator (complete pairs, 15 "
    "pairs in 2024) showed that the fatal profile exceeded the non-fatal profile by 15.50 percentage points for public areas and 10.40 points for "
    "construction sites, and was 19.33 points lower for industrial premises; in the full valid sample (28 pairs), the corresponding differences "
    "were +13.95 points for public areas, +10.86 for construction sites and −16.70 for industrial premises. Between 2014 and 2024, no paired "
    "change was detected after Benjamini–Hochberg correction; the largest median changes were +1.08 points (95% CI 0.00 to 2.03) for D_GE4 "
    "health and medical facilities and +1.50 points (95% CI −2.05 to 10.23) for FAT construction sites."
)
need(L[126].startswith("This descriptive ecological analysis of Eurostat ESAW data for 31 European countries"), "discussion p1 anchor")
L[126] = d1
L[128] = rep(L[128], "quantifying the median share across 28 countries,", "quantifying the median share across 25 non-fatal and 17 fatal countries in 2024,", "disc p2 a")
L[128] = rep(L[128], "public areas and construction sites had higher shares among fatal than among non-fatal accidents in 24 of 28 paired country-years in 2024, while industrial premises had lower shares in 25 of 28.",
            "public areas and construction sites had higher shares among fatal than among non-fatal accidents in 14 of 15 complete paired country-years in 2024, while industrial premises had lower shares in 14 of 15.", "disc p2 b")
L[128] = rep(L[128], "In the 2024 main sample the country median exceeded", "In the 2024 full valid sample the country median exceeded", "disc p2 c")
L[128] = rep(L[128], "The paired differences were also concordant across the small-count estimators: in 2024 the 20 pairs with a fatal 13-category sum of at least 20, the Dirichlet-shrunk shares and random-effects pooling gave the same direction and intervals excluding zero for the three primary contrasts.",
            "The paired differences were also concordant across the sensitivity estimators: the full valid sample, the 20 pairs with a fatal 13-category sum of at least 20, the Dirichlet-shrunk shares and random-effects pooling gave the same direction and intervals excluding zero for the three primary contrasts.", "disc p2 d")
L[132] = rep(L[132], "The direction and statistical significance of the primary differences were unchanged across the two denominators, the complete-report subsets, the 20-fatal-accident threshold and the exclusion of break-flagged country-years,",
            "The direction and statistical significance of the primary differences were unchanged across the full valid sample, the two denominators, the 20-fatal-accident threshold and the exclusion of break-flagged country-years,", "disc p4 a")
L[132] = rep(L[132], "In a sensitivity analysis adjusting for sector composition (Supplementary Table S9), the three primary differences remained in the same direction with intervals excluding zero",
            "In a sensitivity analysis adjusting for sector composition in the full valid sample (Supplementary Table S9), the three differences remained in the same direction with intervals excluding zero", "disc p4 b")
L[136] = rep(L[136], "The country median FAT public-area share was 27.14% in the main sample, 29.63% in the clean_fat subset of 17 countries and 28.57% in the fixed 25-country panel; the 2024 paired differences were +13.95, +15.50 and +15.07 points for public areas and +10.86, +10.40 and +9.60 points for construction sites in the main, complete-pair and fat_ge20 samples.",
            "The country median FAT public-area share was 29.63% in the restricted main sample of 17 countries, 27.14% in the full valid sample of 28 countries and 28.57% in the fixed 25-country panel; the 2024 paired differences were +15.50, +13.95 and +15.07 points for public areas and +10.40, +10.86 and +9.60 points for construction sites in the complete-pair main, full-sample and fat_ge20 samples.", "disc p6 a")
L[136] = rep(L[136], "The complete-report subsets reproduced the ranking of the main sample, with a rank correlation of at least 0.972.",
            "The restricted main sample reproduced the ranking of the full valid sample, with a rank correlation of at least 0.972.", "disc p6 b")
L[138] = rep(L[138], "including 28 countries for both severity categories in 2024 and 26 in 2014.",
            "including 25 non-fatal and 17 fatal countries in the 2024 main sample (28 valid countries for each severity in the full valid sample) and 26 in 2014.", "disc p7")
L[142] = rep(L[142], "Coverage of the working-environment variable was incomplete in a minority of country-years, the main analysis used the 13-category sum as denominator without an inclusion threshold, and the complete-report subset was restricted to country-years with a no-information share of at most 20% and at least 20 fatal accidents.",
            "Coverage of the working-environment variable was incomplete in a minority of country-years, the main analysis used the 13-category sum as denominator and restricted the main sample to country-years with a no-information share of at most 20% (and, for fatal accidents, at least 20 classified fatal accidents), and the full valid sample was analysed as a sensitivity analysis.", "limitations a")
L[142] = rep(L[142], "For paired differences, the primary estimator was the median over the 20-pair subset with a fatal 13-category sum of at least 20; the full-sample median and the further sensitivity estimators are reported in Table 3 Panel B and Table S4.",
            "For paired differences, the primary estimator was the median over the complete-pair main sample (15 pairs in 2024 and 17 in 2014); the full-sample median, the 20-pair fatal-count subset and the further sensitivity estimators are reported in Table 3 Panel B and Table S4.", "limitations b")
L[146] = rep(L[146], "Across 31 European countries in 2014–2024,", "Across 29 European countries with valid data in 2014–2024,", "conclusions a")
L[146] = rep(L[146], "among the 20 pairs with a fatal 13-category sum of at least 20, the fatal excess was 15.07 points in public areas and 9.60 points in construction sites and the deficit 18.03 points in industrial premises.",
            "in the complete-pair main sample of 15 country-years, the fatal excess was 15.50 points in public areas and 10.40 points in construction sites and the deficit 19.33 points in industrial premises (all 28 valid pairs: 13.95, 10.86 and −16.70 points).", "conclusions b")

# ---------------- Table 1 labels ----------------
L[219] = rep(L[219], "| 2014 main sample |", "| 2014 full valid sample (sensitivity) |", "table1 2014")
L[220] = rep(L[220], "| 2024 main sample |", "| 2024 full valid sample (sensitivity) |", "table1 2024")
L[221] = rep(L[221], "| 2024 complete-report subset |", "| 2024 restricted main sample (primary) |", "table1 2024 main")
L[222] = rep(L[222], "| 2014 complete-report subset |", "| 2014 restricted main sample (primary) |", "table1 2014 main")

# ---------------- Table 2 ----------------
need(L[239].startswith("### Table 2. Working-environment composition in 2024, main sample"), "table2 title anchor")
L[239] = "### Table 2. Working-environment composition in 2024, restricted main sample (13-category sum denominator)"
t2_head = [
    "**Panel A. Median percentage share (Q1–Q3) and 95% bootstrap CI (restricted main sample: D_GE4 n = 25, FAT n = 17)**",
    "",
    "| Working environment | D_GE4 main (n = 25) | FAT main (n = 17) |",
    "|---|---|---|",
]
for c in order_t2:
    t2_head.append(f"| {names[c]} | {comp_row(c,'D_GE4')} | {comp_row(c,'FAT')} |")
t2_head.append("")
need(L[241].startswith("**Panel A."), "table2 panelA anchor")
# replace lines 241..258 (1-based) -> indices 240..257
assert L[259].startswith("**Panel B."), L[259][:40]
L[240:258] = t2_head
# Panel B heading add full valid sample label
L[259] = "**Panel B. Rank order under the main denominator and median share under the reported-total denominator (full valid sample, n = 28; sensitivity)**"
t2_note = ("Rank order of the 13 categories under the main 13-category denominator (rank 1 = highest median share), with the median share under the "
           "official reported-total denominator; Panel B uses the full valid sample of 28 countries. Spearman ρ between main-denominator and "
           "reported-total rank orders: 1.000 (D_GE4), 0.988 (FAT). Main sample = valid country-years with a no-information share at most 20% "
           "(D_GE4) and, for FAT, additionally a 13-category fatal sum of at least 20. In the full valid sample of 28 countries (sensitivity), "
           "the median D_GE4 shares were 37.95% for industrial premises, 19.28% for commercial services and office areas, 13.83% for public areas "
           "and 9.82% for construction sites, and the median FAT shares were 27.14%, 21.52% and 21.49% for public areas, industrial premises and "
           "construction sites; rank correlation with the restricted main sample 1.000 (D_GE4) and 0.972 (FAT).")
need(L[277].startswith("Rank order of the 13 categories"), "table2 note anchor")
L[277] = t2_note

# ---------------- Table 3 (rebuild whole block) ----------------
def t3_cell(cat, yr):
    x = R["main_paired"][yr]["by_category"][cat]
    med = x["median"] * 100
    q1 = x["q1"] * 100
    q3 = x["q3"] * 100
    lo = x["ci95"][0] * 100
    hi = x["ci95"][1] * 100
    m = f"{med:+.2f}"
    qr = f"({q1:.2f}–{q3:.2f})" if True else ""
    if cat == "IND":
        qr = f"({q1:.2f}–{q3:.2f})"
    ci = f"{lo:.2f}–{hi:.2f}" if lo >= 0 else f"{lo:.2f} to {hi:.2f}"
    p = x["wilcoxon_p"]
    q = x["bh_q"]
    def pfmt(v):
        return "<0.0001" if v < 0.0001 else f"{v:.4f}"
    return f"{m} {qr}, {x['n_pos']}/{x['n_neg']}, {ci}", f"{pfmt(p)} ({pfmt(q)})"

# pooled values copied from old table 3 rows (unchanged, full valid sample)
old_pooled = {}
for ln in L[282:296]:
    cells = [c.strip() for c in ln.strip().strip("|").split("|")]
    if cells and cells[0].startswith(tuple(order_t3)):
        key = cells[0].split()[0]
        old_pooled[key] = cells[4]
need(len(old_pooled) == 13, f"pooled parse {len(old_pooled)}")

t3 = [
    "### Table 3. Within-country-year difference between FAT and D_GE4 shares (percentage points), 2024 and 2014 main samples and pooled full valid sample (13-category sum denominator)",
    "",
    "| Working environment | 2024 main (n = 15): median (Q1–Q3), +/−, CI | 2024 p (q) | 2014 main (n = 17): median (Q1–Q3), +/−, CI | 2014 p (q) | Pooled full valid sample (n = 298): median (Q1–Q3), CI |",
    "|---|---|---|---|---|---|",
]
for c in order_t3:
    c24, p24 = t3_cell(c, "2024")
    c14, p14 = t3_cell(c, "2014")
    t3.append(f"| {names[c]} | {c24} | {p24} | {c14} | {p14} | {old_pooled[c]} |")
t3 += [
    "",
    "+ / − = number of country pairs with a higher / lower FAT share; 2024 main n = 15 complete pairs, 2014 main n = 17 complete pairs, pooled full valid sample n = 298 pairs (country-mean tests for pooled, q based on country-mean Wilcoxon p). p = Wilcoxon signed-rank test; q = Benjamini–Hochberg value within the 13 categories; CI = bootstrap 95% confidence interval for the median difference. Main samples are complete pairs meeting the restricted main-sample criteria (no-information share at most 20% for both severity categories and, for FAT, a 13-category fatal sum of at least 20). Panel B reports the primary complete-pair estimator alongside the full-sample (A) and 20-pair fatal-count (B1) sensitivity estimators for the three primary outcomes.",
    "",
    "**Panel B. Primary complete-pair estimator and sensitivity estimators A and B1 for the three primary outcomes (percentage points)**",
    "",
    "| Outcome | Year | Main: complete pairs (95% CI) | A: full valid sample (95% CI) | B1: fatal 13-category sum ≥ 20, 20 pairs (95% CI) |",
    "|---|---|---|---|---|",
    "| P1 Public areas | 2024 | +15.50 (12.04–18.18) | +13.95 (10.69–17.61) | +15.07 (12.37–19.33) |",
    "| P2 Construction sites | 2024 | +10.40 (2.72–18.78) | +10.86 (5.28–15.56) | +9.60 (5.26–15.09) |",
    "| P3 Industrial premises | 2024 | −19.33 (−28.81 to −9.15) | −16.70 (−20.57 to −9.44) | −18.03 (−22.12 to −9.73) |",
    "| P1 Public areas | 2014 | +15.91 (11.05–23.88) | +17.60 (12.99–24.28) | +17.36 (12.66–23.21) |",
    "| P2 Construction sites | 2014 | +8.25 (5.96–11.19) | +8.22 (5.78–9.84) | +8.34 (6.71–9.88) |",
    "| P3 Industrial premises | 2014 | −18.71 (−25.34 to −9.80) | −19.81 (−25.34 to −13.59) | −18.63 (−23.88 to −11.19) |",
    "",
    "Main = complete pairs meeting the restricted main-sample criteria (15 pairs in 2024, 17 pairs in 2014); A = all valid pairs (28 pairs in 2024, 26 in 2014); B1 = pairs with a fatal 13-category sum of at least 20 (20 pairs in both years). A and B1 are sensitivity estimators. The reported-total subset (22 pairs), Dirichlet-shrunk median and random-effects pooled sensitivity estimators are reported in Table S4.",
]
need(L[279].startswith("### Table 3."), "table3 start anchor")
need(L[310].startswith("A = observed paired differences"), "table3 end anchor")
L[279:311] = t3

# ---------------- Table 4 ----------------
L[312] = "### Table 4. Sensitivity analyses of the primary paired differences and of the 2014 to 2024 changes (percentage points)"
L[316] = rep(L[316], "| 2024 main, 13-category denominator |", "| 2024 full valid sample (A), 13-category denominator |", "t4 row")
L[318] = rep(L[318], "| 2024 complete pairs |", "| 2024 complete pairs (primary) |", "t4 row2")
L[321] = rep(L[321], "| 2014 main, 13-category denominator |", "| 2014 full valid sample (A), 13-category denominator |", "t4 row3")
L[323] = rep(L[323], "| 2014 complete pairs |", "| 2014 complete pairs (primary) |", "t4 row4")
L[332] = rep(L[332], "Main 2024 values are medians from Table 3.", "Complete-pair rows are the primary estimates; full valid sample rows are sensitivity analyses; 2024 values are medians from Table 3.", "t4 note")

# ---------------- Table 5 / 6 / 7 labels ----------------
need(L[334].startswith("### Table 5. Count-weighted contributing-country aggregate shares and unweighted country medians"), "t5 title anchor")
L[334] = "### Table 5. Count-weighted contributing-country aggregate shares and unweighted country medians, 2024 and 2014 (full valid sample, sensitivity; 13-category sum denominator; %)"
L[352] = rep(L[352], "n = 28 countries in 2024 and 26 in 2014 for both severity categories.", "n = 28 countries in 2024 and 26 in 2014 for both severity categories (full valid sample, sensitivity).", "t5 note")
need(L[354].startswith("### Table 6. Country-level 2024 shares"), "t6 title anchor")
L[354] = "### Table 6. Country-level 2024 shares of the focus working-environment categories with Wilson 95% intervals, fatal counts and no-information share (full valid sample, sensitivity; 28 countries, 13-category sum denominator)"
need(L[424].startswith("### Table 7. Country-level 2024 shares"), "t7 title anchor")
L[424] = "### Table 7. Country-level 2024 shares of the eight leading working-environment categories with Wilson 95% intervals and denominators (full valid sample, sensitivity; 28 countries, 13-category sum denominator)"

# ---------------- Figure legends ----------------
L[498] = rep(L[498], "the complete-report subsets (no-information share ≤ 20%; for FAT also ≥ 20 fatal accidents) and complete pairs; the 2024 FAT ≥ 20 branch (22 countries) is shown.",
             "the restricted main sample (no-information share ≤ 20%; for FAT also ≥ 20 classified fatal accidents) and complete pairs; the 2024 FAT ≥ 20 branch (22 countries) is shown.", "fig1")
need(L[500].startswith("**Figure 2.** Working-environment composition in 2024 (main sample, 28 countries;"), "fig2 anchor")
L[500] = L[500].replace("(main sample, 28 countries; 13-category sum denominator)", "(full valid sample, sensitivity; 28 countries; 13-category sum denominator)", 1)
need(L[504].startswith("**Figure 4.** Within-country-year difference"), "fig4 anchor")
L[504] = L[504].replace("2024 (28 pairs) and the pooled main sample (298 pairs, 29 countries)", "2024 (28 valid pairs, sensitivity) and the pooled full valid sample (298 pairs, 29 countries)", 1)
need(L[506].startswith("**Figure 5.** Country-level shares"), "fig5 anchor")
L[506] = L[506].replace("(main sample, 28 countries; 13-category sum denominator)", "(full valid sample, sensitivity; 28 countries; 13-category sum denominator)", 1)

text = "\n".join(L)
need("in 31 European countries during 2014–2024" in text, "intro 31 anchor")
text = text.replace("in 31 European countries during 2014–2024", "in 29 European countries with valid data during 2014–2024", 1)

# ---------------- global assertions ----------------
need("DRAFT v0.14" not in text, "stale v0.14 marker")
need(text.count("DRAFT v0.15") == 1, "v0.15 marker count")
need(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 7, "7 tables")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
need("in 31 European countries" not in text, "title 31 countries remains")
need("31 countries, 2014–2024" not in text.split("## Abstract")[1].split("## 1.")[0], "abstract 31 countries remains")
need(text.count("Table 2") >= 2 and text.count("Table 3") >= 2, "table refs")
chk.update({"abstract_words": nwords, "chars": len(text), "lines": text.count("\n") + 1,
            "diff_chars_vs_v14": len(text) - len(raw), "fails": chk["fails"]})

if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.15.md", "w", encoding="utf-8").write(text)
json.dump(chk, open(S3 / "make_v15_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

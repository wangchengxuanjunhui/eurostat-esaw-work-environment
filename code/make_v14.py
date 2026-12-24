# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.14.md from v0.13 (round-010 candidate 1, hsw_ph3_02).

Responds to 对抗自审_v013.md remaining items:
  P1-1: promote an eight-category country-level table (Wilson 95% intervals and
        denominators) to the main text as Table 7 (all 13 categories stay in Table S10).
  P1-2: the Discussion first paragraph now leads with primary estimator B1 and labels
        the full-sample estimator A as a sensitivity analysis.
  P1-3: compress the estimator and sensitivity prose in Section 2.3 and Section 3.5;
        the moved definitions are placed in Supplementary Section S3 by make_supp_v14.py.
  P2-2: Table 6 note now names the Denmark and Ireland fatal denominators explicitly.
  P2-1 (Figure 5 density) is not changed in this step; recorded for the next round.

v0.13 is left untouched.
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
raw13 = io.open(S3 / "Manuscript_draft_v0.13.md", encoding="utf-8").read()
lines = raw13.split("\n")
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


def fmt_pct_cell(c):
    s = c["share"] * 100
    lo = c["lo"] * 100
    hi = c["hi"] * 100
    return f"{s:.1f} ({lo:.1f}\u2013{hi:.1f})"


# --- data for Table 7 ---------------------------------------------------------
t10 = json.load(open(S3 / "table_s10_all13_data.json", encoding="utf-8"))
cats = t10["categories"]
res = json.load(open(S2 / "results_stage2.json", encoding="utf-8"))
comp24 = res["composition_2024"]["SUM13"]
d_r = sorted(cats, key=lambda k: -comp24["D_GE4"][k]["median"])
f_r = sorted(cats, key=lambda k: -comp24["FAT"][k]["median"])
rs = {k: d_r.index(k) + f_r.index(k) for k in cats}
top8 = sorted(rs, key=lambda k: rs[k])[:8]
need(top8 == ["IND", "PUB", "SERV", "CON", "AGR", "HLTH", "HOM_IN", "SPRT"], f"top8 order: {top8}")
top8 = ["IND", "SERV", "PUB", "CON", "HLTH", "AGR", "HOM_IN", "SPRT"]
rest5 = [c for c in cats if c not in top8]
need(rest5 == ["WTR", "OTH", "AIR", "UNDGRD", "HPR"], f"rest5: {rest5}")
need(rs["SPRT"] < rs["AIR"], "SPRT ranks ahead of AIR on combined rank")

countries = sorted(t10["rows"]["FAT"].keys())
need(len(countries) == 28 and countries == sorted(t10["rows"]["D_GE4"].keys()), "28 countries both panels")
small = [c for c in countries if t10["rows"]["FAT"][c]["sum13"] < 20]
need(small == ["CY", "DK", "EE", "IE", "IS", "LU", "MT", "SI"], f"small fatal list: {small}")

hdr8 = " | ".join(f"{c} % (95% CI)" for c in top8)
sep = "|---|---|---|---|---|---|---|---|---|---|---|---|"


def panel(severity, label):
    out = [label, "", f"| Country | Reported total | 13-cat sum | No-information share (%) | {hdr8} |", sep]
    for geo in countries:
        r = t10["rows"][severity][geo]
        name = geo + ("\u2020" if severity == "FAT" and r["sum13"] < 20 else "")
        cells = " | ".join(fmt_pct_cell(r["categories"][c]) for c in top8)
        out.append(
            f"| {name} | {r['total']} | {r['sum13']} | {r['ninfo_share']*100:.1f} | {cells} |"
        )
    out.append("")
    return out


table7_lines = [
    "### Table 7. Country-level 2024 shares of the eight leading working-environment categories with Wilson 95% intervals and denominators (main sample, 28 countries, 13-category sum denominator)",
    "",
]
table7_lines += panel("FAT", "**Panel A. Fatal accidents (FAT)**")
table7_lines += panel("D_GE4", "**Panel B. Non-fatal accidents with more than three days of absence (D_GE4)**")
table7_lines += [
    "Note. Each cell gives the country share as a percentage of the 13-category sum (main denominator) with its Wilson 95% interval in parentheses. Reported total = all reported accidents (TOTAL); 13-cat sum = accidents with a classified working-environment category; No-information share = accidents with no working-environment information (NINFO) divided by TOTAL. Countries are listed alphabetically and the same 28 countries appear in both panels. The eight categories are the eight leading working-environment categories by their 2024 median share across both severity categories (IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT); the remaining five categories (WTR, OTH, AIR, UNDGRD and HPR) for both severities, with Wilson 95% intervals, are reported in Table S10, and the three focus categories with fatal counts are listed in Table 6. \u2020 Fatal 13-category sum below 20 accidents (8 countries: CY, DK, EE, IE, IS, LU, MT, SI). Source: Eurostat ESAW hsw_ph3_02, unit NR, sex TOTAL, age TOTAL, NACE Rev. 2 TOTAL, extracted 2026-12-24.",
]
table7 = "\n".join(table7_lines)

# --- edits on v0.13 lines -----------------------------------------------------
new_lines = list(lines)

# 1. header
need(new_lines[0].startswith("> **DRAFT v0.13"), "header is v0.13")
new_lines[0] = (
    "> **DRAFT v0.14 \u2014 Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.13 re-review).** "
    "Prepared 2026-12-24 for round-010 candidate 1. v0.14 promotes a compact eight-category country-level table to the main text as Table 7 "
    "(Wilson 95% intervals and denominators; all 13 categories remain in Supplementary Table S10), leads the Discussion with the primary paired "
    "estimator B1 and labels the full-sample estimator A as a sensitivity analysis, compresses the estimator and sensitivity prose in Sections 2.3 "
    "and 3.5 (definitions moved to Supplementary Section S3), and names the Denmark and Ireland fatal denominators in the Table 6 note. "
    "Harvard author-date citations, 7 tables, 5 figure legends, 3 Safety Science self-citations. Descriptive ecological analysis; no causal claims."
)

# 2. Section 2.3 paragraphs (lines 65, 67, 69 in 1-based numbering)
need(new_lines[64].startswith("Paired differences were tested with the Wilcoxon signed-rank test"), "line 65 anchor")
new_lines[64] = (
    "Paired differences were tested with the Wilcoxon signed-rank test (normal approximation with tie correction), a paired sign-flip permutation "
    "test (20,000 permutations) and the sign test, all two-sided; for pooled paired differences the unit of testing was the country mean. The "
    "primary outcomes were the 2024 within-country-year FAT minus D_GE4 difference in the share of public areas (P1), construction sites (P2) and "
    "industrial premises (P3); the secondary outcomes were the 2014 repeat of P1 to P3 (S1), the 2014 to 2024 within-country change in the D_GE4 "
    "industrial premises share (S2) and the 2014 to 2024 change in the FAT construction site share (S3). All other category-level tests were "
    "exploratory, with Benjamini\u2013Hochberg q values calculated within the 13 categories. One summary was primary for composition: the unweighted "
    "country median, computed with the 13-category sum as the primary denominator. For paired differences, one estimator was primary: the median "
    "difference restricted to pairs with a fatal 13-category sum of at least 20 (20 pairs in both 2024 and 2014; B1) (Table 3 Panel B). The "
    "count-weighted contributing-country aggregate, count-weighted paired differences, the reported-total denominator, the complete-report subsets, "
    "the full-sample paired estimator (A) and the further estimators were sensitivity analyses; their definitions and all sensitivity analyses are "
    "given in the Supplementary Material (Supplementary Section S3; Tables S2\u2013S4 and S7\u2013S9)."
)
need(new_lines[66].startswith("Sensitivity analyses covered the alternative reported-total denominator"), "line 67 anchor")
new_lines[66] = "Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1."
need(new_lines[68].startswith("A sector-composition adjustment, described in the Supplementary Material"), "line 69 anchor")
new_lines[68] = (
    "A sector-composition adjustment (Supplementary Material, Supplementary Section S2; Table S9) was examined as a sensitivity analysis only; it "
    "applied indirect standardisation for six broad sectors of recorded accidents with a regression sensitivity and is not part of the primary analysis."
)

# 3. Section 3.5 sensitivity paragraph (line 113)
need(new_lines[112].startswith("The paired differences were stable across sensitivity analyses."), "line 113 anchor")
new_lines[112] = (
    "The paired differences were stable across sensitivity analyses (Table 4). With the reported-total denominator in 2024 (28 pairs), the FAT minus "
    "D_GE4 difference was +13.25 points for public areas, +9.02 for construction sites and \u221216.41 for industrial premises; in the complete-pair "
    "subset of 2024 (15 pairs), +15.50, +10.40 and \u221219.33 points (p = 0.0008, 0.0022 and 0.0022); with a minimum of 20 fatal accidents in the "
    "reported total (22 countries), +15.07, +9.60 and \u221216.70 points; and excluding all break-flagged country-years (264 pooled pairs), +15.33, "
    "+9.10 and \u221218.04 points. In 2020, reported separately (28 pairs, all break-flagged), the differences were +10.86, +7.04 and \u221214.80 "
    "points. In the fixed panel of 25 countries, the 2024 median D_GE4 shares were 39.07% for industrial premises, 17.24% for commercial services "
    "and office areas, 13.21% for public areas, 9.81% for construction sites, 5.77% for health and medical facilities and 3.54% for agricultural "
    "areas; the corresponding FAT shares were 28.57%, 20.00%, 21.88%, 9.17%, 3.80% and 0.00% for public areas, construction sites, industrial "
    "premises, agricultural areas, commercial services and office areas and health and medical facilities. The 2014 and 2024 paired differences had "
    "the same sign in 10 of 13 categories (Spearman \u03c1 = 0.962). With the fatal total as weight in 2024, the count-weighted mean paired "
    "difference was +17.34 points for public areas, +8.30 for construction sites and \u221212.90 for industrial premises. Among the 28 FAT "
    "main-sample countries in 2024, 5 countries had a public-area share of at least 40% and 4 of these had a Wilson lower limit below 40%; 8 countries "
    "had fewer than 20 fatal accidents in the 13 categories. The corresponding numbers were 4, 3 and 8 for construction sites and 3, 3 and 8 for "
    "industrial premises. After indirect standardisation for sector composition (Supplementary Table S9), the 2024 differences remained in the same "
    "direction with intervals excluding zero: +15.78 points for public areas (95% CI 11.44\u201319.30; 25 of 28 countries in the same direction), "
    "+7.23 for construction sites (5.76\u201313.71; 25 of 28) and \u221212.56 for industrial premises (\u221216.32 to \u22127.90; 26 of 28), "
    "against unadjusted +13.95, +10.86 and \u221216.70 points; the 2014 adjusted differences were +18.18, +8.54 and \u221215.89 points (Table 4)."
)
chk["chars_3_5_before"] = len(lines[112])
chk["chars_3_5_after"] = len(new_lines[112])

text = "\n".join(new_lines)

# 4. Section 3.2 Table 7 pointer (line 93)
old_s = "Table S10 extends the country-level 2024 table to all 13 working-environment categories in both severity categories, with Wilson 95% intervals."
need(text.count(old_s) == 1, "3.2 Table S10 sentence anchor")
new_s = (
    "Table 7 gives the country-level 2024 shares of the eight leading categories in both severity categories for all 28 countries, with Wilson 95% "
    "intervals and denominators. " + old_s
)
text = text.replace(old_s, new_s, 1)

# 5. Discussion first paragraph: B1 leads, A is a sensitivity analysis (line 127)
old_d = (
    "Within the same country-year, the fatal profile exceeded the non-fatal profile by 13.95 percentage points for public areas and 10.86 points for "
    "construction sites, and was 16.70 points lower for industrial premises. Among the 20 pairs with a fatal 13-category sum of at least 20, the "
    "differences were +15.07 points for public areas, +9.60 for construction sites and \u221218.03 for industrial premises."
)
need(text.count(old_d) == 1, "discussion first paragraph anchor")
new_d = (
    "Within the same country-year, the primary paired estimator (B1, the 20 pairs with a fatal 13-category sum of at least 20) showed that the fatal "
    "profile exceeded the non-fatal profile by 15.07 percentage points for public areas and 9.60 points for construction sites, and was 18.03 points "
    "lower for industrial premises; in the full-sample sensitivity estimator (A, all 28 pairs), the corresponding differences were +13.95 points for "
    "public areas, +10.86 for construction sites and \u221216.70 for industrial premises."
)
text = text.replace(old_d, new_d, 1)

# 6. Discussion second paragraph: label A as full-sample estimator
old_d2 = "the country medians (+13.95, +10.86 and \u221216.70 points)"
need(text.count(old_d2) == 1, "discussion second paragraph A anchor")
text = text.replace(old_d2, "the full-sample median estimator A (+13.95, +10.86 and \u221216.70 points)", 1)

# 7. Table 6 note: add DK and IE denominator sentence at the end of the note
old_note_end = "NACE Rev. 2 TOTAL, extracted 2026-12-24."
need(text.count(old_note_end) == 1, "Table 6 note end anchor")
dk = t10["rows"]["FAT"]["DK"]
ie = t10["rows"]["FAT"]["IE"]
need((dk["total"], dk["sum13"], round(dk["ninfo_share"] * 100, 1)) == (32, 15, 53.1), "DK denominators")
need((ie["total"], ie["sum13"], round(ie["ninfo_share"] * 100, 1)) == (29, 4, 86.2), "IE denominators")
add_note = (
    " Denmark (reported total 32, 13-category sum 15, no-information share 53.1%) and Ireland (reported total 29, 13-category sum 4, "
    "no-information share 86.2%) are the two countries whose 13-category sum is below 20 while the reported total is not; their fatal shares rest "
    "on 15 and 4 classified accidents."
)
text = text.replace(old_note_end, old_note_end + add_note, 1)

# 8. insert Table 7 before the Figure legends separator
old_sep = "\n\n---\n\n## Figure legends"
need(text.count(old_sep) == 1, "figure legends separator anchor")
text = text.replace(old_sep, "\n\n" + table7 + old_sep, 1)

# --- write and check ----------------------------------------------------------
if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.14.md", "w", encoding="utf-8").write(text)

ab = re.search(r"## Abstract\s*\n(.+?)\n\n\*\*Key words", text, re.S).group(1).strip()
nwords = len(ab.split())
need(nwords == 200, f"abstract words {nwords}")
headings = re.findall(r"^### Table (\d+)\.", text, re.M)
need(headings == ["1", "2", "3", "4", "5", "6", "7"], f"table headings {headings}")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
need("DRAFT v0.13" not in text, "stale v0.13 marker remains")
need(text.count("DRAFT v0.14") == 1, "v0.14 marker count")
need(text.count("Table 7") >= 2, f"Table 7 mentions {text.count('Table 7')}")

# Table 7 rows must match JSON cell by cell
t7block = text.split("### Table 7.")[1].split("## Figure legends")[0]
pan = t7block.split("**Panel B.")
pa, pb = pan[0], pan[1]
for severity, block, label in (("FAT", pa, "Panel A"), ("D_GE4", pb, "Panel B")):
    rows = [l for l in block.split("\n") if l.startswith("| ") and not l.startswith("| Country") and not l.startswith("|---")]
    need(len(rows) == 28, f"Table 7 {label} rows {len(rows)}")
    for row in rows:
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        geo = cells[0].replace("\u2020", "")
        r = t10["rows"][severity][geo]
        need(int(cells[1]) == r["total"] and int(cells[2]) == r["sum13"], f"Table 7 {label} {geo} denominators")
        need(abs(float(cells[3]) - r["ninfo_share"] * 100) < 0.06, f"Table 7 {label} {geo} noinfo")
        for cat, cell in zip(top8, cells[4:]):
            need(cell == fmt_pct_cell(r["categories"][cat]), f"Table 7 {label} {geo} {cat} cell {cell}")
need(pa.count("| AT |") == 1 and pb.count("| AT |") == 1, "AT rows in both panels")
need("| CY\u2020 |" in pa and "| CY |" not in pa.replace("| CY\u2020 |", ""), "dagger CY FAT only")
need("| CY | 1320 | 1316 |" in pb, "CY D_GE4 no dagger")

# B1-first order in the Discussion first paragraph
disc = text.split("## 4. Discussion")[1].split("\n\n")[1]
need("the primary paired estimator (B1, the 20 pairs" in disc, "discussion B1 lead")
need(disc.find("15.07") < disc.find("13.95"), "discussion B1 numbers before A numbers")
need("full-sample sensitivity estimator (A, all 28 pairs)" in disc, "discussion A labelled sensitivity")

chk.update({
    "abstract_words": nwords,
    "chars": len(text),
    "lines": text.count("\n") + 1,
    "tables": len(headings),
    "figures": 5,
    "table7_rows": 28,
    "table_s10_count": text.count("Table S10"),
    "table_s1_standalone": text.count("Table S1") - text.count("Table S10"),
    "diff_chars_vs_v13": len(text) - len(raw13),
})
json.dump(chk, open(S3 / "make_v14_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

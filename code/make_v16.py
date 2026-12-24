# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.16.md from v0.15 (round-010 candidate 1, hsw_ph3_02).

Responds to Gate B v0.15 re-review P0-1, P0-2, P1-1, P1-2 and P2-3:
  P0-1: Section 3.2 FAT range sentence now uses the 17 countries of the 2024
        restricted main FAT sample (clean_fat), not the 28-country full valid
        sample; ranges verified from wrkenv_panel.csv src_* columns.
  P0-2: Section 3.3 now reports the 2014 restricted main sample (D_GE4 n=23,
        FAT n=17) first and labels the 26-country values as the full valid
        sample (sensitivity); Table S5 sentence relabelled full valid sample;
        Section 3.4 fifth limitation sentence and Table 4 pooled row labels
        harmonised with Table 1 definitions.
  P1-1: Table 4 FAT >= 20 rows labelled reported fatal total (22 pairs) and
        the table note distinguishes the reported-total threshold from the
        fatal 13-category-sum threshold of B1 (20 pairs, Table 3 Panel B).
  P1-2: Table 3 gains exact sign-flip permutation p columns for the 2024
        (n=15) and 2014 (n=17) complete-pair main samples, from
        results_main_exact_perm_v016.json (all 2^15 and 2^17 sign assignments);
        Methods sentence updated accordingly.
  Data-consistency fix: Table 3 pooled full-valid column in v0.15 had been
        populated with the 2014 p (q) cells by the v0.15 builder; v0.16
        restores the pooled medians (Q1-Q3), CI from v0.14 / results_stage2.json.
  P2-3: 1.000004 -> 1.00 (United Kingdom 2016 coverage ratio).
v0.15 is left untouched.
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
raw = io.open(S3 / "Manuscript_draft_v0.15.md", encoding="utf-8").read()
text = raw
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


def rep(text, old, new, tag, count=1):
    need(text.count(old) == count, f"{tag}: count={text.count(old)}")
    return text.replace(old, new, count) if text.count(old) == count else text


R = json.load(open(S2 / "results_main_restricted_v09.json", encoding="utf-8"))
P = json.load(open(S2 / "results_main_exact_perm_v016.json", encoding="utf-8"))
S2R = json.load(open(S2 / "results_stage2.json", encoding="utf-8"))
lines = raw.split("\n")
need(len(lines) == 508 and lines[-1] == "", f"v0.15 line count {len(lines)}")

# ---------------- header ----------------
need(lines[0].startswith("> **DRAFT v0.15"), "header v0.15 anchor")
lines[0] = (
    "> **DRAFT v0.16 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.15 re-review).** "
    "Prepared 2026-12-24 for round-010 candidate 1. v0.16 corrects the main-sample labels in Sections 3.2, 3.3, 3.4 and 3.5 "
    "(2024 main FAT n=17; 2014 main D_GE4 n=23 and FAT n=17; the pooled 298 country-years in 29 countries are the full valid sample), "
    "restores the pooled full-valid column of Table 3, adds exact sign-flip permutation p columns for the 2024 and 2014 main pairs, "
    "distinguishes the reported-total and fatal 13-category-sum thresholds in Tables 3 and 4, and harmonises rounding. "
    "Harvard author-date citations, 7 tables, 5 figure legends, 3 Safety Science self-citations. Descriptive ecological analysis; no causal claims."
)
text = "\n".join(lines)

# ---------------- P2-3 rounding ----------------
text = rep(text, "1.000004 for D_GE4 in the United Kingdom in 2016",
           "1.00 for D_GE4 in the United Kingdom in 2016", "rounding 1.000004")

# ---------------- methods: exact permutation test ----------------
text = rep(text, "a paired sign-flip permutation test (20,000 permutations) and the sign test",
           "a paired sign-flip permutation test (20,000 permutations, or exact enumeration of all sign assignments for the complete-pair main samples in Table 3) and the sign test",
           "methods perm")

# ---------------- P0-1 Section 3.2 FAT range sentence ----------------
old_range = ("Among the FAT main-sample countries, public areas ranged from 0.00% in Iceland to 47.84% in Italy, "
             "industrial premises from 0.00% in Cyprus to 75.00% in Ireland, construction sites from 0.00% in Ireland to 80.00% in Iceland, "
             "agricultural areas from 0.00% in Denmark to 48.54% in Austria and commercial services and office areas from 0.00% in Cyprus to 20.67% in France.")
new_range = ("Among the 17 countries in the 2024 restricted main FAT sample, public areas ranged from 12.00% in the Netherlands to 45.45% in Norway and Slovakia, "
             "industrial premises from 0.00% in Norway to 51.61% in Lithuania, construction sites from 8.00% in Latvia and the Netherlands to 33.33% in Greece, "
             "agricultural areas from 0.00% in the Netherlands to 48.54% in Austria and commercial services and office areas from 0.00% in Lithuania to 20.67% in France.")
text = rep(text, old_range, new_range, "P0-1 range sentence")

# cross-check the corrected 17-country ranges against the panel file
import csv
panel_rows = [r for r in csv.DictReader(open(S2 / "wrkenv_panel.csv", encoding="utf-8-sig"))
              if r["year"] == "2024" and r["clean_fat"] == "1"]
need(len(panel_rows) == 17, f"clean_fat 2024 n={len(panel_rows)}")
main_fat_cc = {r["geo"] for r in panel_rows}
need(main_fat_cc == set(R["sets"]["2024"]["FAT"]), "clean_fat 2024 set vs v0.9 JSON")
for cat, lo, hi, low_geo, high_geo in [
        ("PUB", 12.00, 45.45, "NL", "NO"), ("IND", 0.00, 51.61, "NO", "LT"),
        ("CON", 8.00, 33.33, "LV", "EL"), ("AGR", 0.00, 48.54, "NL", "AT"),
        ("SERV", 0.00, 20.67, "LT", "FR")]:
    vals = [(round(float(r["src_" + cat.lower() + "_fat"]) * 100, 2), r["geo"]) for r in panel_rows]
    lo_v = min(v for v, _ in vals)
    hi_v = max(v for v, _ in vals)
    need(abs(lo_v - lo) < 0.011 and abs(hi_v - hi) < 0.011, f"range {cat} {lo_v} {hi_v}")
    need(low_geo in [g for v, g in vals if abs(v - lo) < 0.011], f"range low_geo {cat} {low_geo}")
    need(high_geo in [g for v, g in vals if abs(v - hi) < 0.011], f"range high_geo {cat} {high_geo}")

# ---------------- P0-2 Section 3.3 2014 paragraph ----------------
old97_start = "In the 2014 main sample of 26 countries, the median D_GE4 shares were 37.06% for industrial premises, 17.41% for commercial services and office areas, 13.10% for public areas, 9.48% for construction sites, 4.42% for health and medical facilities and 4.23% for agricultural areas; the median FAT shares were 34.75% for public areas, 19.46% for industrial premises, 18.63% for construction sites, 8.22% for agricultural areas and 3.77% for commercial services and office areas."
new97_start = ("In the 2014 restricted main sample, the median D_GE4 shares in 23 countries were 39.63% for industrial premises, 18.24% for commercial services and office areas, "
               "13.24% for public areas, 8.56% for construction sites, 4.36% for health and medical facilities and 4.26% for agricultural areas; the median FAT shares in 17 countries were "
               "31.71% for public areas, 21.28% for industrial premises, 17.49% for construction sites, 10.63% for agricultural areas and 3.31% for commercial services and office areas. "
               "In the 2014 full valid sample of 26 countries (sensitivity analysis), the median D_GE4 shares were 37.06% for industrial premises, 17.41% for commercial services and office areas, "
               "13.10% for public areas, 9.48% for construction sites, 4.42% for health and medical facilities and 4.23% for agricultural areas; the median FAT shares were 34.75% for public areas, "
               "19.46% for industrial premises, 18.63% for construction sites, 8.22% for agricultural areas and 3.77% for commercial services and office areas.")
text = rep(text, old97_start, new97_start, "P0-2 2014 main/full paragraph")
text = rep(text, "The ordering of the 13 categories was stable between 2014 and 2024: Spearman ρ = 0.978 for both D_GE4 and FAT, with the same three leading categories in both years",
           "The ordering of the 13 categories in the full valid sample was stable between 2014 and 2024: Spearman ρ = 0.978 for both D_GE4 and FAT, with the same three leading categories in both years",
           "P0-2 Spearman scope")

# verify 2014 values against JSON
for sev, vals in [
        ("D_GE4", [("IND", 39.63), ("SERV", 18.24), ("PUB", 13.24), ("CON", 8.56), ("HLTH", 4.36), ("AGR", 4.26)]),
        ("FAT", [("PUB", 31.71), ("IND", 21.28), ("CON", 17.49), ("AGR", 10.63), ("SERV", 3.31)])]:
    mc = R["main_composition"]["2014"][sev]
    for cat, exp in vals:
        need(abs(round(mc[cat]["median"] * 100, 2) - exp) < 0.011, f"2014 main {sev} {cat} {round(mc[cat]['median']*100,2)} vs {exp}")
need(R["main_composition"]["2014"]["D_GE4"]["n_countries"] == 23, "2014 main D_GE4 n")
need(R["main_composition"]["2014"]["FAT"]["n_countries"] == 17, "2014 main FAT n")

# ---------------- P0-2 Table S5 sentence ----------------
text = rep(text, "Table S5 shows the pooled main-sample composition over 2014–2024.",
           "Table S5 shows the pooled composition of the full valid sample over 2014–2024.", "P0-2 Table S5")

# ---------------- P0-2 Section 3.4 fifth limitation sentence ----------------
text = rep(text, "including 25 non-fatal and 17 fatal countries in the 2024 main sample (28 valid countries for each severity in the full valid sample) and 26 in 2014.",
           "including 25 non-fatal and 17 fatal countries in the 2024 main sample (28 valid countries for each severity in the full valid sample) and 23 non-fatal and 17 fatal countries in the 2014 main sample (26 valid countries for each severity in the 2014 full valid sample).",
           "P0-2 limitation sentence")

# ---------------- Table 4 pooled row relabel ----------------
text = rep(text, "| Pooled main, break flags excluded |", "| Pooled full valid sample, break flags excluded |", "Table 4 pooled label")

# ---------------- P1-1 Table 4 FAT >= 20 rows and note ----------------
text = rep(text, "| 2024 FAT ≥ 20 | 22 |", "| 2024 FAT ≥ 20 (reported fatal total) | 22 |", "Table 4 row 2024")
text = rep(text, "| 2014 FAT ≥ 20 | 22 |", "| 2014 FAT ≥ 20 (reported fatal total) | 22 |", "Table 4 row 2014")
text = rep(text, "Sector-composition adjusted values are medians of indirectly standardised shares; bootstrap 95% CIs are given in Supplementary Table S9.",
           "Sector-composition adjusted values are medians of indirectly standardised shares; bootstrap 95% CIs are given in Supplementary Table S9. "
           "The FAT ≥ 20 rows apply the threshold to the reported fatal total (22 pairs); the B1 estimator in Table 3 Panel B applies the threshold to the fatal 13-category sum (20 pairs).",
           "Table 4 note threshold basis")

# ---------------- Table 3 rebuild: fix pooled column, add perm p columns ----------------
lines = text.split("\n")
need(len(lines) == 508 and lines[-1] == "", f"line count after edits {len(lines)}")
need(lines[279].startswith("### Table 3."), "table3 title anchor")
need(lines[310].startswith("Main = complete pairs meeting the restricted main-sample criteria (15 pairs in 2024, 17 pairs in 2014)"), "table3 end anchor")
order3 = ["PUB", "CON", "IND", "AGR", "SERV", "HLTH", "HOM_IN", "SPRT", "WTR", "AIR", "UNDGRD", "HPR", "OTH"]

# pooled column from v0.14 (verified against results_stage2.json pooled)
v14 = io.open(S3 / "Manuscript_draft_v0.14.md", encoding="utf-8").read().split("\n")
pooled = {}
for i in range(283, 296):
    cells = [c.strip() for c in v14[i].strip().strip("|").split("|")]
    pooled[cells[0].split()[0]] = cells[5]
need(len(pooled) == 13, f"pooled parse {len(pooled)}")
D = S2R["diff_fat_minus_ge4"]["pooled"]
for cat in order3:
    m = re.match(r"([+\u2212-]?[\d.]+) \(([\u2212-]?[\d.]+)(?:–| to )([\u2212-]?[\d.]+)\), ([\u2212-]?[\d.]+)(?:–| to )([\u2212-]?[\d.]+)", pooled[cat])
    need(m is not None, f"pooled parse {cat}")
    if m:
        f = lambda s: float(s.replace("\u2212", "-"))
        got = [f(m.group(i)) for i in range(1, 6)]
        x = D[cat]
        exp = [round(x["median"] * 100, 2), round(x["q1"] * 100, 2), round(x["q3"] * 100, 2),
               round(x["ci95"][0] * 100, 2), round(x["ci95"][1] * 100, 2)]
        need(all(abs(a - b) < 0.011 for a, b in zip(got, exp)), f"pooled JSON {cat} {got} vs {exp}")

old_rows = lines[283:296]
need(len(old_rows) == 13, f"old table3 rows {len(old_rows)}")
new_rows = []
for row, cat in zip(old_rows, order3):
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    need(len(cells) == 6, f"old row {cat} has {len(cells)} cells")
    need(cells[0].split()[0] == cat, f"old row order {cells[0]}")
    p24 = f"{P['2024'][cat]['p_signflip_exact']:.4f}"
    p14 = f"{P['2014'][cat]['p_signflip_exact']:.4f}"
    new_rows.append(f"| {cells[0]} | {cells[1]} | {cells[2]} | {p24} | {cells[3]} | {cells[4]} | {p14} | {pooled[cat]} |")

t3 = [
    "### Table 3. Within-country-year difference between FAT and D_GE4 shares (percentage points), 2024 and 2014 main samples and pooled full valid sample (13-category sum denominator)",
    "",
    "| Working environment | 2024 main (n = 15): median (Q1–Q3), +/−, CI | 2024 p (q) | 2024 perm p | 2014 main (n = 17): median (Q1–Q3), +/−, CI | 2014 p (q) | 2014 perm p | Pooled full valid sample (n = 298): median (Q1–Q3), CI |",
    "|---|---|---|---|---|---|---|---|",
] + new_rows + [
    "",
    "+ / − = number of country pairs with a higher / lower FAT share; 2024 main n = 15 complete pairs, 2014 main n = 17 complete pairs, pooled full valid sample n = 298 pairs (country-mean tests for pooled, q based on country-mean Wilcoxon p). p = Wilcoxon signed-rank test (normal approximation with tie correction); perm p = exact two-sided paired sign-flip permutation p for the median difference (all 2^15 = 32,768 sign assignments in 2024 and 2^17 = 131,072 in 2014); q = Benjamini–Hochberg value within the 13 categories; CI = bootstrap 95% confidence interval for the median difference. Main samples are complete pairs meeting the restricted main-sample criteria (no-information share at most 20% for both severity categories and, for FAT, a 13-category fatal sum of at least 20). Panel B reports the primary complete-pair estimator alongside the full-sample (A) and 20-pair fatal-count (B1) sensitivity estimators for the three primary outcomes.",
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
    "Main = complete pairs meeting the restricted main-sample criteria (15 pairs in 2024, 17 pairs in 2014); A = all valid pairs (28 pairs in 2024, 26 in 2014); B1 = pairs with a fatal 13-category sum of at least 20 (20 pairs in both years). A and B1 are sensitivity estimators. The reported-total subset (reported fatal total ≥ 20, 22 pairs), Dirichlet-shrunk median and random-effects pooled sensitivity estimators are reported in Table S4.",
]
need(len(t3) == 32, f"new table3 lines {len(t3)}")
lines[279:311] = t3
text = "\n".join(lines)

# ---------------- global assertions ----------------
need("DRAFT v0.15" not in text, "stale v0.15 marker")
need(text.count("DRAFT v0.16") == 1, "v0.16 marker count")
need("Among the FAT main-sample countries" not in text, "P0-1 old sentence remains")
need("2014 main sample of 26 countries" not in text, "P0-2 old sentence remains")
need("pooled main-sample" not in text, "P0-2 pooled main-sample remains")
need("Pooled main," not in text, "Table 4 pooled main remains")
need("1.000004" not in text, "rounding remains")
need(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 7, "7 tables")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
need(text.count("Table 3") >= 2 and text.count("Table 4") >= 2, "table refs")
need("DRAFT v0.16" in text.split("\n")[0], "header v0.16")
chk.update({"chars": len(text), "lines": text.count("\n") + 1, "diff_chars_vs_v15": len(text) - len(raw), "fails": chk["fails"]})

if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.16.md", "w", encoding="utf-8").write(text)
json.dump(chk, open(S3 / "make_v16_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

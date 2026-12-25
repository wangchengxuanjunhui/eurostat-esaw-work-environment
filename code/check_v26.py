# -*- coding: utf-8 -*-
"""Numeric traceability check for Manuscript_draft_v0.26.md against
results_main_restricted_v09.json, results_main_exact_perm_v017.json,
results_threshold_sensitivity_v017.json, results_stage2.json,
results_benchmark_all13_v022.json, the Supplementary Tables S11-S13 file,
Supplementary Table S14, Supplementary Tables S15 and S16, and the Figure 5 v0.18 caption."""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
text = io.open(S3 / "Manuscript_draft_v0.26.md", encoding="utf-8").read()
supp = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md", encoding="utf-8").read()
s14 = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S14.md", encoding="utf-8").read()
cap = io.open(S3 / "figures" / "Figure5_caption.md", encoding="utf-8").read().strip()
R = json.load(open(S2 / "results_main_restricted_v09.json", encoding="utf-8"))
P = json.load(open(S2 / "results_main_exact_perm_v017.json", encoding="utf-8"))
T = json.load(open(S2 / "results_threshold_sensitivity_v017.json", encoding="utf-8"))
S2R = json.load(open(S2 / "results_stage2.json", encoding="utf-8"))
B = json.load(open(S2 / "results_benchmark_all13_v022.json", encoding="utf-8"))
fails, passes = [], 0

CATNAME_23 = {
    "IND": "industrial premises", "CON": "construction sites", "AGR": "agricultural areas",
    "SERV": "commercial services and office areas", "HLTH": "health and medical facilities",
    "PUB": "public areas", "HOM_IN": "in the home", "SPRT": "sports area",
    "AIR": "in the air", "UNDGRD": "underground", "WTR": "on or over water",
    "HPR": "in high pressure environments", "OTH": "other",
}



def ck(cond, msg):
    global passes
    if cond:
        passes += 1
    else:
        fails.append(msg)


def rowsof(block):
    return [l for l in block.split("\n") if l.startswith("| ") and not l.startswith("|---")]


def fneg(x):
    return f"{x:.2f}".replace("-", "\u2212")


# 1. abstract
ab = re.search(r"## Abstract\s*\n(.+?)\n\n\*\*Key words", text, re.S).group(1).strip()
ck(len(ab.split()) <= 200, f"abstract words {len(ab.split())}")
for s in ["29 countries, 2014–2024", "25 countries", "17 for fatal", "15 complete pairs",
          "39.07%", "19.35%", "13.21%", "9.81%", "29.63%", "22.50%", "17.72%",
          "15.50 points", "10.40 in construction", "19.33 lower", "13.95", "10.86", "16.70"]:
    ck(s in ab, f"abstract missing {s}")

# 2. title / heading
ck("29 European countries with valid data" in text.split("\n")[2], "title 29")
ck("DRAFT v0.26" in text.split("\n")[0], "header v0.26")
ck(all(f"DRAFT v0.{i}" not in text for i in (17,18,19,20,21,22,23,24,25)), "no stale marker")
ck("in 31 European countries" not in text, "no 31 European countries")
ck(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "6 tables")
ck(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 legends")
ck("Figure legends" in text and "## DECLARATIONS" in text, "sections")
ck("Table 7" not in text, "Table 7 absent from main text")

# 2b. previous P0/P1/P2 fixes retained
for s in ["Among the 17 countries in the 2024 restricted main FAT sample",
          "In the 2014 restricted main sample, the median D_GE4 shares in 23 countries were 39.63%",
          "the median FAT shares in 17 countries were 31.71%",
          "Table S5 shows the pooled composition of the full valid sample over 2014–2024.",
          "1.00 for D_GE4 in the United Kingdom in 2016",
          "a paired sign-flip permutation test (20,000 random sign assignments with seed 20261224 for the mean statistic and seed 20261225 for the median statistic, or exact enumeration of all sign assignments for the complete-pair main samples in Table 3)"]:
    ck(s in text, f"retained fix missing {s[:60]}")
ck("Among the FAT main-sample countries" not in text, "p0-1 old absent")
ck("2014 main sample of 26 countries" not in text, "p0-2 old absent")
ck("pooled main-sample" not in text, "p0-2 pooled main-sample absent")
ck("1.000004" not in text, "rounding removed")

# 2c. v0.17 additions
ck("for the exact tests the statistic was the median of the paired differences, zero differences remained zero under either sign and all 2^n sign assignments were retained with full multiplicity, and assignments whose absolute median was at least the absolute observed median (tolerance 1e-12) were counted in the two-sided tail (Supplementary Table S11)" in text, "v17 exact perm methods sentence")
ck("zero differences remained zero under either sign and all sign assignments were retained; assignments whose absolute median was at least the observed absolute median, tolerance 1e-12, entered the tail; the observed tail counts for the three primary outcomes were k = 256 of 32,768 in 2024" in text, "v17/v19 Table 3 note")
ck("Threshold sensitivity analyses recomputed the restricted main sample" in text, "v17 methods threshold")
ck("Threshold sensitivity analyses gave the same direction in all seven scenarios in both years" in text, "v17 results threshold")
ck("largest p = 0.0191 and largest q = 0.031, both for construction sites in 2014 under S5_ninfo10_fat10" in text, "v17 threshold max p/q")
ck("Supplementary Table S12" in text and "Supplementary Table S13" in text, "v17 S12/S13 refs")
ck("Supplementary Table S13 gives the country-level 2024 shares of the eight leading categories" in text, "v17 S13 sentence")
ck("(including Supplementary Tables S11 to S16)" in text, "v17/v22 data availability")
ck("negative by construction (for example, FAT for the Netherlands in 2021, coverage ratio 1.04)" in text, "v17 residual example")

# 2d. v0.18 additions: Figure 5 six-panel legend and Section 3.6 sentence
ck([l for l in text.split("\n") if l.startswith("**Figure 5.**")][0] == cap, "v18 Figure 5 legend equals caption file")
ck("six small-multiple panels" in cap, "v18 caption six panels")
ck("Left column: D_GE4 shares (blue). Right column: FAT shares (orange)." in cap, "v18 caption columns")
ck("Rows: A and B, public areas (PUB); C and D, construction sites (CON); E and F, industrial premises (IND)." in cap, "v18 caption rows")
ck("Within each panel, countries are ordered by the share shown in that panel." in cap, "v18 caption ordering")
ck("Dashed vertical lines mark the count-weighted aggregate share for that category and severity." in cap, "v18 caption aggregate")
ck("Figure 5 plots the 28 country-level shares for public areas, construction sites and industrial premises in six small-multiple panels, one for each combination of category and severity definition." in text, "v18 3.6 sentence")
ck("horizontal whiskers give Wilson 95% intervals, and the dashed vertical line marks the count-weighted aggregate for that category and severity." in text, "v18 3.6 sentence tail")
ck(text.count("six small-multiple panels") == 2, "v18 six-panel phrase count")
ck("D_GE4 above the row line" not in text and "FAT below the row line" not in text, "v18 old whisker wording absent")
ck("Open blue circles" not in text and "ordered by the fatal share" not in text, "v18 old legend wording absent")

# tie counts (from results_stage2.json)
CH = S2R["change_2014_2024"]
for sev, cat, phrase in [
        ("D_GE4", "IND", "11 countries increasing, 13 decreasing and 1 unchanged"),
        ("D_GE4", "HLTH", "17 countries increasing, 6 decreasing and 2 unchanged"),
        ("D_GE4", "SERV", "16 increasing, 8 decreasing and 1 unchanged"),
        ("D_GE4", "HOM_IN", "19 increasing, 6 decreasing and 0 unchanged"),
        ("D_GE4", "CON", "10 increasing, 15 decreasing and 0 unchanged"),
        ("D_GE4", "PUB", "10 increasing, 15 decreasing and 0 unchanged"),
        ("D_GE4", "AGR", "9 increasing, 15 decreasing and 1 unchanged"),
        ("FAT", "CON", "15 countries increasing, 9 decreasing and 1 unchanged"),
        ("FAT", "PUB", "9 increasing, 14 decreasing and 2 unchanged"),
        ("FAT", "AGR", "13 increasing, 11 decreasing and 1 unchanged")]:
    ck(phrase in text, f"tie phrase missing {sev} {cat}: {phrase}")
    x = CH[sev][cat]
    m = re.search(r"(\d+) (?:countries )?increasing,? (\d+) decreasing and (\d+) unchanged", phrase)
    ck(int(m.group(1)) == x["n_up"] and int(m.group(2)) == x["n_down"] and int(m.group(3)) == x["n_zero"], f"tie values {sev} {cat}")

# threshold ranges in prose vs JSON
for s in ["+13.00 to +15.50 points for public areas", "from +8.79 to +11.31 for construction sites", "from −19.68 to −18.60 for industrial premises",
          "in 2014 the corresponding ranges were +13.80 to +17.26, +8.25 to +8.34 and −20.92 to −18.36 points",
          "21 to 26 countries for D_GE4, 13 to 19 for FAT and 12 to 17 complete pairs"]:
    ck(s in text, f"threshold range missing {s}")
SIDS = [s["id"] for s in T["scenarios"]]
for yr in ("2024", "2014"):
    vals = {c: [round(T["by_scenario"][sid]["years"][yr]["paired"]["by_category"][c]["median"] * 100, 2) for sid in SIDS] for c in ("PUB", "CON", "IND")}
    ck(min(vals["PUB"]) == (13.00 if yr == "2024" else 13.80) and max(vals["PUB"]) == (15.50 if yr == "2024" else 17.26), f"thr PUB {yr}")
    ck(min(vals["CON"]) == (8.79 if yr == "2024" else 8.25) and max(vals["CON"]) == (11.31 if yr == "2024" else 8.34), f"thr CON {yr}")
    ck(min(vals["IND"]) == (-19.68 if yr == "2024" else -20.92) and max(vals["IND"]) == (-18.60 if yr == "2024" else -18.36), f"thr IND {yr}")

# 3. Table 2 Panel A vs JSON
t2 = text.split("### Table 2.")[1].split("### Table 3.")[0]
pa = t2.split("**Panel A.")[1].split("**Panel B.")[0]
rows = rowsof(pa)[1:]
ck(len(rows) == 13, f"t2 rows {len(rows)}")
cats = ["IND", "SERV", "PUB", "CON", "HLTH", "AGR", "HOM_IN", "SPRT", "WTR", "OTH", "AIR", "UNDGRD", "HPR"]
for row, cat in zip(rows, cats):
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    ck(cells[0].split()[0] == cat, f"t2 order {cells[0]}")
    for sev, cell in (("D_GE4", cells[1]), ("FAT", cells[2])):
        x = R["main_composition"]["2024"][sev][cat]
        m = re.match(r"([\d.]+)% \(([\d.]+)–([\d.]+)\), CI ([\d.]+)–([\d.]+)", cell)
        ck(m is not None, f"t2 parse {cat} {sev}: {cell}")
        if m:
            vals = [float(v) for v in m.groups()]
            exp = [round(x["median"]*100, 2), round(x["q1"]*100, 2), round(x["q3"]*100, 2),
                   round(x["ci95"][0]*100, 2), round(x["ci95"][1]*100, 2)]
            ck(all(abs(a-b) < 0.011 for a, b in zip(vals, exp)), f"t2 value {cat} {sev} {vals} vs {exp}")

# 4. Table 3 Panel A main columns, perm p and pooled column vs JSON
t3 = text.split("### Table 3.")[1].split("### Table 4.")[0]
ta = t3.split("**Panel B.")[0]
rows = rowsof(ta)[1:]
ck(len(rows) == 13, f"t3 rows {len(rows)}")
order3 = ["PUB", "CON", "IND", "AGR", "SERV", "HLTH", "HOM_IN", "SPRT", "WTR", "AIR", "UNDGRD", "HPR", "OTH"]
D = S2R["diff_fat_minus_ge4"]["pooled"]
for row, cat in zip(rows, order3):
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    ck(len(cells) == 8, f"t3 cells {cat} {len(cells)}")
    ck(cells[0].split()[0] == cat, f"t3 order {cells[0]}")
    for yr, cell, pcell, permcell in (("2024", cells[1], cells[2], cells[3]), ("2014", cells[4], cells[5], cells[6])):
        x = R["main_paired"][yr]["by_category"][cat]
        m = re.match(r"([+\u2212-]?[\d.]+) \(([\u2212-]?[\d.]+)–([\u2212-]?[\d.]+)\), (\d+)/(\d+), ([\u2212-]?[\d.]+)(?:–| to )([\u2212-]?[\d.]+)", cell)
        ck(m is not None, f"t3 parse {cat} {yr}: {cell}")
        if m:
            def f(s): return float(s.replace("\u2212", "-"))
            got = [f(m.group(i)) for i in (1, 2, 3)] + [int(m.group(4)), int(m.group(5))] + [f(m.group(6)), f(m.group(7))]
            exp = [round(x["median"]*100, 2), round(x["q1"]*100, 2), round(x["q3"]*100, 2), x["n_pos"], x["n_neg"],
                   round(x["ci95"][0]*100, 2), round(x["ci95"][1]*100, 2)]
            ck(all(abs(a-b) < 0.011 for a, b in zip(got, exp)), f"t3 value {cat} {yr} {got} vs {exp}")
        pm = re.match(r"(<0\.0001|[\d.]+) \((<0\.0001|[\d.]+)\)", pcell)
        ck(pm is not None, f"t3 p parse {cat} {yr}: {pcell}")
        if pm:
            for got, key in ((pm.group(1), "wilcoxon_p"), (pm.group(2), "bh_q")):
                exp = x[key]
                ok = (abs(float(got) - exp) < 1e-4) if got != "<0.0001" else exp < 0.0001
                ck(ok, f"t3 p {cat} {yr} {key} {got} vs {exp}")
        exp_perm = P["by_year"][yr]["by_category"][cat]["p_signflip_exact"]
        ck(abs(float(permcell) - exp_perm) < 1e-4, f"t3 perm {cat} {yr} {permcell} vs {exp_perm}")
    poolcell = cells[7]
    mp = re.match(r"([+\u2212-]?[\d.]+) \(([\u2212-]?[\d.]+)(?:–| to )([\u2212-]?[\d.]+)\), ([\u2212-]?[\d.]+)(?:–| to )([\u2212-]?[\d.]+)", poolcell)
    ck(mp is not None, f"t3 pooled parse {cat}: {poolcell}")
    if mp:
        gp = [f(mp.group(i)) for i in range(1, 6)]
        xp = D[cat]
        ep = [round(xp["median"]*100, 2), round(xp["q1"]*100, 2), round(xp["q3"]*100, 2),
              round(xp["ci95"][0]*100, 2), round(xp["ci95"][1]*100, 2)]
        ck(all(abs(a-b) < 0.011 for a, b in zip(gp, ep)), f"t3 pooled value {cat} {gp} vs {ep}")

# 5. Table 3 Panel B
tb = t3.split("**Panel B.")[1]
for s in ["+15.50 (12.04–18.18)", "+10.40 (2.72–18.78)", "\u221219.33 (\u221228.81 to \u22129.15)",
          "+15.91 (11.05–23.88)", "+8.25 (5.96–11.19)", "\u221218.71 (\u221225.34 to \u22129.80)",
          "+13.95 (10.69–17.61)", "+15.07 (12.37–19.33)", "+9.60 (5.26–15.09)", "\u221218.03 (\u221222.12 to \u22129.73)"]:
    ck(s in tb, f"t3B missing {s}")

# 6. Table 4 relabel / primary row / threshold note
t4 = text.split("### Table 4.")[1].split("### Table 5.")[0]
for s in ["2024 complete pairs (primary) | 15 | +15.50 | +10.40 | \u221219.33",
          "2014 complete pairs (primary) | 17 | +15.91 | +8.25 | \u221218.71",
          "2024 full valid sample (A)", "2014 full valid sample (A)",
          "2024 FAT ≥ 20 (reported fatal total) | 22 | +15.07 | +9.60 | \u221216.70",
          "2014 FAT ≥ 20 (reported fatal total) | 22 | +17.36 | +8.22 | \u221218.63",
          "The FAT ≥ 20 rows apply the threshold to the reported fatal total (22 pairs); the B1 estimator in Table 3 Panel B applies the threshold to the fatal 13-category sum (20 pairs).",
          "Pooled full valid sample, break flags excluded"]:
    ck(s in t4, f"t4 missing {s}")

# 7. key prose numbers
for s in ["main D_GE4 sample of 25 countries", "restricted main sample of 17 countries",
          "39.07% (Q1 31.15%; Q3 44.26%; bootstrap 95% CI 31.42\u201342.56)",
          "29.63% (Q1 24.40%; Q3 32.50%; bootstrap 95% CI 24.40\u201332.50)",
          "+15.50 percentage points", "+10.40 points", "\u221219.33 points",
          "+13.95 points for public areas", "+10.86 for construction sites", "\u221216.70 for industrial premises",
          "15 country-years met the complete-report criteria", "15 pairs in 2024 and 17 in 2014",
          "maximum absolute median difference of 1.11 and 3.76 percentage points",
          "Table S5 shows the pooled composition of the full valid sample over 2014–2024."]:
    ck(s in text, f"prose missing {s}")

# 8. table 5-6 labels
ck("Table 5. Count-weighted contributing-country aggregate shares" in text and "full valid sample, sensitivity" in text.split("### Table 5.")[1][:200], "t5 label")
ck("### Table 6. Country-level 2024 shares" in text and "full valid sample, sensitivity; 28 countries" in text.split("### Table 6.")[1][:220], "t6 label")

# 9. no placeholders
ck("[To be completed]" not in text and "[To be confirmed]" not in text, "placeholders")
refs = text.split("## References")[1].split("## Tables")[0]
ck(refs.count("\n") >= 20, "reference block")

# 10. Supplementary Tables S11-S13 checks
ck(supp.count("## Table S11.") == 1 and supp.count("## Table S12.") == 1 and supp.count("## Table S13.") == 1, "supp headers")
for yr, total in (("2024", "32,768"), ("2014", "131,072")):
    Y = P["by_year"][yr]
    for cat in order3:
        c = Y["by_category"][cat]
        pat = f"| {cat} ("
        seg = [l for l in supp.split("\n") if l.startswith(pat) and f"| {c['n']} |" in l]
        ck(len(seg) == 1, f"supp row {yr} {cat}")
        if seg:
            cells = [x.strip() for x in seg[0].strip().strip("|").split("|")]
            ck(cells[2] == str(c["n_pos"]) and cells[3] == str(c["n_neg"]) and cells[4] == str(c["n_zero"]), f"supp pos/neg/zero {yr} {cat}")
            ck(cells[5].replace(",", "") == str(c["tail_count_k"]), f"supp k {yr} {cat}")
            ck(abs(float(cells[7]) - c["p_signflip_exact"]) < 1e-4, f"supp p {yr} {cat}")
            ck(cells[8].replace(",", "") == str(c["n_tail_equal_abs"]) and cells[9].replace(",", "") == str(c["n_tail_strict"]), f"supp split {yr} {cat}")
# S12 rows: 7 scenarios x 2 panels
ck(supp.count("| S0_main |") == 2, "supp S12 S0 rows")
ck(supp.count("| S6_ninfo30_fat30 |") == 2, "supp S12 S6 rows")
ck("largest Wilcoxon p = 0.0191 and largest BH q = 0.031" in supp, "supp S12 note p/q")
ck(supp.count("| AT |") >= 2, "supp S13 rows")

# 2e. v0.19 additions (Gate B v0.18 P1-1, P1-2, P1-3, P2-1, P2-2, P2-3)
ck("Scenario S1 lowered the no-information cut-off to 0.10, S2 raised it to 0.30, S3 lowered the fatal threshold to 10, S4 raised it to 30, S5 combined 0.10 with 10 and S6 combined 0.30 with 30." in text, "v19 scenario mapping")
ck("both for construction sites in 2014 under S5_ninfo10_fat10, the scenario combining a no-information cut-off of 0.10 with a fatal threshold of 10" in text, "v19 S5 phrase")
ck("seed 20261224 for the mean statistic and seed 20261225 for the median statistic" in text, "v19 perm seeds")
# 2e2. v0.22 P0-2 benchmark: same-denominator full 13-category contrast (Table S14)
CATNAME = {"IND": "industrial premises", "CON": "construction sites", "AGR": "agricultural areas",
           "SERV": "commercial services and office areas", "HLTH": "health and medical facilities",
           "PUB": "public areas", "HOM_IN": "in the home", "SPRT": "sports area",
           "AIR": "in the air", "UNDGRD": "underground", "WTR": "on or over water",
           "HPR": "in high pressure environments", "OTH": "other"}
ck("As a descriptive reference, the 2024 country medians in the restricted main sample can be compared with the 2023 EU27 aggregate computed from the same hsw_ph3_02 extraction on the same 13-category sum denominator." in text, "v22 benchmark intro")
ck("Supplementary Table S14 reports this contrast for all 13 working-environment categories in both severity categories." in text, "v22 S14 sentence")
for sev in ("D_GE4", "FAT"):
    rows = B["rows"][sev]["rows"]
    ck(len(rows) == 13, f"v22 13 rows {sev}")
    for r in rows:
        lo, hi = r["shifted_ci"]
        row = (f"| {CATNAME[r['cat']]} | {r['cat']} | {r['median']:.2f} | {r['ci'][0]:.2f} to {r['ci'][1]:.2f} | "
               f"{r['eu_s13']:.2f} | {fneg(r['diff'])} | {fneg(lo)} to {fneg(hi)} |")
        ck(row in s14, f"v22 S14 row {sev} {r['cat']}")
ck("Across all 13 categories, the shifted interval included zero for 5 of 13 non-fatal categories and 6 of 13 fatal categories" in text, "v22 include zero counts")
ck("The official Statistics Explained EU aggregate, which uses the reported total as denominator, is reported separately in Section 4 (Eurostat, 2025)." in text, "v22 official aggregate pointer")
ck("restricted to the four leading categories" not in text, "v22 old mixed-denominator comparison gone")
ck("Seven of the eight shifted intervals included zero" not in text, "v22 old interval count gone")
ck("there is no formal country-level benchmark table or formal test" not in text, "v22 old no-benchmark sentence gone")
ck("the observed tail counts for the three primary outcomes were k = 256 of 32,768 in 2024, and in 2014 k = 512 for public areas and k = 2,816 for construction sites and industrial premises out of 131,072" in text, "v19 Table 3 note k")
ck("Panels are titled A to F." in text and "Panels are titled A to F." in cap, "v19 panel letters")
ck("Supplementary material comprises seven data and table file groups" in text, "v23 supplementary guide head")
ck("Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md, Tables S11 to S13 in Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md, Table S14 in Eurostat_WorkEnv_Supplementary_Table_S14.md, Table S15 in Eurostat_WorkEnv_Supplementary_Table_S15.md, Table S16 in Eurostat_WorkEnv_Supplementary_Table_S16.md, Table S10 in Table_S10_country_level_all13_2024.md and its csv version, and Table S1 with its codebook in Eurostat_WorkEnv_Table_S1.docx and .pdf and Table_S1_codebook.md." in text, "v23 supplementary guide list")

# 2f. v0.20 additions retained
ck("Between 2014 and 2024 no change in composition was detected." in text, "v20 change wording")
ck("The 2014 to 2024 change in composition was small." not in text, "v20 old change wording absent")
ck("could each produce a change of the observed magnitude." in text, "v20 shift wording")
ck("could each produce a shift of this size" not in text, "v20 old shift wording absent")
ck("Note. Table 6 reports the three focus working-environment categories (public areas, construction sites and industrial premises) for all 28 countries in the full valid sample; the remaining ten categories for all 28 countries are reported in Supplementary Table S10, and the eight leading categories (the eight highest 2024 median shares in the full valid sample, taking the larger of the D_GE4 and FAT medians and excluding NINFO and TOTAL: IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT; including these three) in Supplementary Table S13." in text, "v22 Table 6 note rule")
ck("The analysis files in the repository correspond to the v0.26 snapshot of this manuscript." in text, "v26 repo snapshot sentence")
ck("S1 lowered the no-information cut-off to 0.10, S2 raised it to 0.30, S3 lowered the fatal threshold to 10, S4 raised it to 30, S5 combined 0.10 with 10 and S6 combined 0.30 with 30." in supp, "v20 S12 note definitions")
ck("Scenarios S1 to S6 vary the no-information share cut-off" not in supp, "v20 old S12 note absent")

# 2g. v0.22 additions (Gate B v0.21 P0-1, P0-2, P1-3, P2-2)
ck("No change in composition was detected between 2014 and 2024." in text, "v21 closing no-change wording")
ck("The composition changed little between 2014 and 2024." not in text, "v21 old closing wording absent")
ck(not re.search(r"\bstable\b", text, re.I), "v22 no stable wording")
ck("The paired differences remained in the same direction across sensitivity analyses (Table 4)." in text, "v22 same-direction sentence")
ck("The paired differences were stable across sensitivity analyses (Table 4)." not in text, "v22 old stable sentence absent")
ck("The ordering of the 13 categories in the full valid sample had a rank correlation of Spearman ρ = 0.978 between 2014 and 2024" in text, "v22 ordering rank sentence")
ck("the order of the 13 categories had a rank correlation of ρ = 0.978 between the two years for both severity categories" in text, "v22 order rank sentence")
RULE = ("the eight categories with the highest 2024 median share in the full valid sample, taking the larger of the D_GE4 and FAT "
        "medians and excluding NINFO and TOTAL")
ck(RULE in text, "v22 3.2 selection rule")
ck(("the eight highest 2024 median shares in the full valid sample, taking the larger of the D_GE4 and FAT medians and excluding "
    "NINFO and TOTAL: IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT") in text, "v22 Table 6 note rule")
ck("The eight categories are the eight leading working-environment categories by their 2024 median share in the full valid sample, taking the larger of the D_GE4 and FAT medians and excluding NINFO and TOTAL (IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT)" in supp, "v22 S13 selection rule")
# the eight categories are the top eight by max(2024 D_GE4, FAT median) in the full valid sample
fc = S2R["composition_2024"]["SUM13"]
mx = {k: max(v["median"], fc["FAT"][k]["median"]) for k, v in fc["D_GE4"].items() if isinstance(v, dict) and isinstance(fc["FAT"].get(k), dict)}
top8 = [k for k, _ in sorted(mx.items(), key=lambda kv: -kv[1])[:8]]
ck(set(top8) == {"IND", "SERV", "PUB", "CON", "HLTH", "AGR", "HOM_IN", "SPRT"}, f"v22 top8 rule {top8}")
# restricted main sample would give AIR instead of SPRT, confirming the full valid sample wording matters
rm = {k: max(v["median"], R["main_composition"]["2024"]["FAT"][k]["median"]) for k, v in R["main_composition"]["2024"]["D_GE4"].items() if isinstance(v, dict) and isinstance(R["main_composition"]["2024"]["FAT"].get(k), dict)}
top8r = [k for k, _ in sorted(rm.items(), key=lambda kv: -kv[1])[:8]]
ck("AIR" in top8r and "SPRT" not in top8r, f"v22 restricted main sample top8 {top8r}")




# 2h. v0.23 additions (Gate B v0.21 P1-1 minimum detectable change, P1-2 random-effects logit)
M = json.load(open(S2 / "results_mdc_equiv_v023.json", encoding="utf-8"))
G = json.load(open(S2 / "results_re_logit_v023.json", encoding="utf-8"))
s15 = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S15.md", encoding="utf-8").read()
s16 = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S16.md", encoding="utf-8").read()
CH = M["change_2014_2024"]
ck("DRAFT v0.26" in text and "DRAFT v0.25" not in text, "v26 header only")
ck("(minimum detectable change 2.42 points for S2 non-fatal industrial premises and 7.24 for S3 fatal construction sites); non-detection does not imply equivalence." in ab, "abstract MDC clause names S2 and S3 and states non-detection not equivalence")
ck(len(ab.split()) <= 200, f"v23 abstract words {len(ab.split())}")
# methods
ck("the minimum detectable change of the 2014 to 2024 paired change was evaluated under a normal design model" in text, "v23 2.3 MDC method")
ck("simulating the test 2,000 times (seed 20261226)" in text and "n = 25, two-sided α = 0.05 and 80% power" in text, "v23 MDC design")
ck("DerSimonian–Laird random-effects logit model of the country shares with a Haldane 0.5 correction" in text, "v23 2.3 DL model")
ck("binomial-normal random-intercept logistic model fitted by maximum likelihood with 80-node adaptive Gauss–Hermite quadrature" in text, "v23 2.3 ML model")
ck("computed post hoc (Section 2.3; Supplementary Table S16)" in text, "v23 2.4 post hoc")
# 3.5 MDC numbers
s2, s3 = CH["D_GE4"]["IND"], CH["FAT"]["CON"]
ck(f"was {s2['mdc_wilcoxon_80_pp']:.2f} percentage points for the non-fatal industrial premises change (S2) and {s3['mdc_wilcoxon_80_pp']:.2f} points for the fatal construction site change (S3)" in text, "v23 S2/S3 MDC")
ck(f"rising to {s2['mdc_wilcoxon_80_bonf_pp']:.2f} and {s3['mdc_wilcoxon_80_bonf_pp']:.2f} points under the Bonferroni correction" in text, "v23 Bonferroni MDC")
ck(f"the paired t formula gave {s2['mdc_t_80_pp']:.2f} and {s3['mdc_t_80_pp']:.2f} points and the exact sign test {s2['mdc_sign_80_pp']:.2f} and {s3['mdc_sign_80_pp']:.2f} points" in text, "v23 t/sign MDC")
ck(f"90% bootstrap intervals of the paired median changes were {fneg(s2['ci90_pp'][0])} to {fneg(s2['ci90_pp'][1])} points for S2 and {fneg(s3['ci90_pp'][0])} to {fneg(s3['ci90_pp'][1])} points for S3" in text, "v23 90pct CI")
ck("These observed intervals describe the bootstrap uncertainty around the observed median changes and are reported as uncertainty summaries only, without a formal equivalence test" in text, "v24 observed interval wording")
ck("equivalence margin" not in text.lower() and "equivalence bounds" not in text.lower() and "could be excluded" not in text, "v24 equivalence margin wording removed")
ck("no change was detected, not that the composition was unchanged or equivalent to zero" in text, "v23 non-equivalence wording")
ck(not re.search(r"\bstable\b", text, re.I), "v23 no stable wording")
# 3.4 paired OR
p24 = G["paired_contrast"]["2024"]["main"]
for cat, nm in (("PUB", "public areas"), ("CON", "construction sites"), ("IND", "industrial premises")):
    o = p24[cat]["dl_log_or"]
    seg1 = f"OR {o['or']:.2f} (95% CI {o['ci_low']:.2f} to {o['ci_high']:.2f}; I² {o['I2']:.1f}%) for {nm}"
    seg2 = f"OR {o['or']:.2f} ({o['ci_low']:.2f} to {o['ci_high']:.2f}; I² {o['I2']:.1f}%) for {nm}"
    ck(seg1 in text or seg2 in text, f"v23 paired OR {cat}")
    r = p24[cat]["paired_re_logit"]
    ck(f"OR {r['or']:.2f}, 95% CI {r['ci_low']:.2f} to {r['ci_high']:.2f}" in text or f"{nm} {r['or']:.2f}, {r['ci_low']:.2f} to {r['ci_high']:.2f}" in text or f"{r['or']:.2f}, {r['ci_low']:.2f} to {r['ci_high']:.2f}" in text, f"v23 RE-logit OR {cat}")
# 3.7 RE logit shares
f24m = G["re_logit_share"]["2024"]["FAT"]["main"]
f24f = G["re_logit_share"]["2024"]["FAT"]["full"]
f14m = G["re_logit_share"]["2014"]["FAT"]["main"]
for key, cat, nm in (("PUB", "PUB", "public areas"), ("CON", "CON", "construction sites"), ("IND", "IND", "industrial premises")):
    v = f24m[cat]
    d = v["dl"]
    seg1 = f"{d['pooled_share']*100:.2f}% for {nm} (95% CI {d['ci_low']*100:.2f} to {d['ci_high']*100:.2f})"
    seg2 = f"{d['pooled_share']*100:.2f}% for {nm} ({d['ci_low']*100:.2f} to {d['ci_high']*100:.2f})"
    ck(seg1 in text or seg2 in text, f"v23 3.7 DL share {cat}")
    ml = v["bb_re_ml"]
    segm = f"{ml['pooled_share']*100:.2f}% ({ml['ci_low']*100:.2f} to {ml['ci_high']*100:.2f})"
    ck(segm in text, f"v23 3.7 ML share {cat}")
    d2 = f24f[cat]["dl"]
    ck(f"{d2['pooled_share']*100:.2f}% ({d2['ci_low']*100:.2f} to {d2['ci_high']*100:.2f})" in text, f"v23 3.7 full share {cat}")
    d3 = f14m[cat]["dl"]
    ck(f"{d3['pooled_share']*100:.2f}% ({d3['ci_low']*100:.2f} to {d3['ci_high']*100:.2f})" in text, f"v23 3.7 2014 share {cat}")
ck(f"random-effects logit share of {f24m['HLTH']['dl']['pooled_share']*100:.2f}% against {f24m['HLTH']['bb_re_ml']['pooled_share']*100:.2f}% from the likelihood model" in text, "v23 3.7 HLTH zero-cell inflation")
ck("five rare-category fits the between-country standard deviation tau was 0.000 at three decimals" in text, "v24 five boundary tau fits")
# limitations + availability
ck("Under the normal design model with 25 pairs, the analysis had 80% power to detect changes of about 2.42 percentage points or more in the non-fatal industrial premises share and 7.24 points or more in the fatal construction site share (Supplementary Table S16)" in text, "v23 limitations MDC")
ck("(Supplementary Tables S8 and S15)" in text and "variance-boundary estimates" in text, "v23 limitations RE logit")
ck("(including Supplementary Tables S11 to S16)" in text, "v23 availability S11-S16")
ck("Supplementary material comprises seven data and table file groups" in text, "v23 seven groups")
# supplementary S15 contents
ck(s15.count("**2024 fatal accidents (FAT) (main, k = 17)**") == 1, "S15 2024 FAT main block")
ck(s15.count("**Paired FAT versus D_GE4 contrasts (random-effects odds ratios)**") == 1, "S15 paired block")
ck(s15.count("**2024 paired contrast (main, k = 15 pairs)**") == 1, "S15 paired 2024 main block")
ck(s15.count("Derivation script: analyze_re_logit_v023.py") == 1, "S15 script line")
ck(s15.count("| \u2014") == 0, "S15 no none")
ck(s15.count("| industrial premises | IND | 22.50 |") == 1, "S15 2024 FAT main IND row")
ck(s15.count("| public areas | PUB | 29.63 |") == 1, "S15 2024 FAT main PUB row")
ck(len([l for l in s15.split("\n") if l.startswith("| ") and not l.startswith("|---")]) >= 8 * 14 + 4 * 14, "S15 row count")
ck("| public areas | PUB | 15.50 | 2.69 | 2.25 to 3.22 | 59.4 | 2.79 | 2.51 to 3.09 |" in s15, "S15 paired PUB row")
# supplementary S16 contents
ck("**Panel A. Secondary outcomes and the largest categories**" in s16, "S16 Panel A")
ck("**Panel B. All 13 categories, non-fatal accidents (D_GE4)**" in s16, "S16 Panel B D_GE4")
ck("**Panel B. All 13 categories, fatal accidents (FAT)**" in s16, "S16 Panel B FAT")
ck("Derivation script: analyze_mdc_equiv_v023.py" in s16, "S16 script line")
for sev in ("D_GE4", "FAT"):
    for cat, v in CH[sev].items():
        row = (f"| {CATNAME_23.get(cat, cat)} | {cat} | {fneg(v['observed_median_pp'])} | {fneg(v['ci95_pp'][0])} to {fneg(v['ci95_pp'][1])} | "
               f"{fneg(v['ci90_pp'][0])} to {fneg(v['ci90_pp'][1])} | {v['sd_pp']:.2f} | {v['mdc_t_80_pp']:.2f} | "
               f"{v['mdc_wilcoxon_80_pp']:.2f} | {v['mdc_wilcoxon_80_bonf_pp']:.2f} | {v['mdc_sign_80_pp']:.2f} | "
               f"{v['equivalence_margin_tost_pp']:.2f} |")
        ck(row in s16, f"S16 row {sev} {cat}")
ck("| S2 non-fatal industrial premises change | D_GE4 | industrial premises (IND) |" in s16, "S16 S2 summary row")

# 2i. v0.24 additions (Gate B v0.23 re-review P1-1 to P1-4, P2-1 and P2-2)
dge4_ind = CH["D_GE4"]["IND"]
fat_con = CH["FAT"]["CON"]
# P1-1 observed interval wording (methods, results, Table S16)
ck("is reported as an observed uncertainty interval around the paired median change" in text, "v24 2.3 observed interval wording")
ck("listed in Supplementary Table S16 as an interval endpoint with no equivalence interpretation" in text, "v24 2.3 no equivalence interpretation")
ck(f"The 90% bootstrap intervals of the paired median changes were {fneg(dge4_ind['ci90_pp'][0])} to {fneg(dge4_ind['ci90_pp'][1])} points for S2 and {fneg(fat_con['ci90_pp'][0])} to {fneg(fat_con['ci90_pp'][1])} points for S3." in text, "v24 3.5 90pct intervals")
ck("without a formal equivalence test" in text, "v24 without formal equivalence test")
ck("equivalence margin" not in s16.lower() and "equivalence bounds" not in s16.lower(), "v24 S16 no equivalence margin wording")
ck("observed 90% interval endpoints" in s16 and "Larger absolute 90% CI endpoint" in s16, "v24 S16 title and column header")
ck(s16.count("Larger absolute 90% CI endpoint") == 3, "v24 S16 column header three times")
ck("no equivalence interpretation" in s16 and "No formal equivalence test was performed" in s16, "v24 S16 note observed wording")
ck("observed uncertainty summary" in s16, "v24 S16 note observed summary")
# P1-2 and P1-3 benchmark statements in 3.2 and Table S14 note
ck("No formal country-level benchmark test was performed." in text, "v24 3.2 no formal benchmark test")
ck("Differences and shifted intervals were computed from unrounded values and are displayed to two decimals." in text, "v24 3.2 rounding note")
ck("No formal country-level benchmark test was performed and the contrasts are descriptive." in s14, "v24 S14 no formal benchmark test")
ck("Differences and shifted intervals were computed from unrounded values and are displayed to two decimals" in s14, "v24 S14 rounding note")
# P1-4 random-effects diagnostics: I2 across all paired and share blocks, five tau boundary fits
def i2triple_v24(yr, samp):
    blk = G["paired_contrast"][yr][samp]
    d = {c: blk[c]["dl_log_or"]["I2"] for c in ("PUB", "CON", "IND")}
    return f"{d['PUB']:.1f}%, {d['CON']:.1f}% and {d['IND']:.1f}%"
all_pc = [v["dl_log_or"]["I2"] for yr in ("2024", "2014") for samp in ("main", "full")
          for v in G["paired_contrast"][yr][samp].values()]
i2_paired = (f"The DerSimonian–Laird I² for public areas, construction sites and industrial premises was {i2triple_v24('2024', 'main')} "
             f"in the 2024 main pairs, {i2triple_v24('2024', 'full')} in the 2024 full valid pairs, {i2triple_v24('2014', 'main')} in the 2014 "
             f"main pairs and {i2triple_v24('2014', 'full')} in the 2014 full valid pairs, and across all 13 categories and the four "
             f"paired-contrast blocks I² ranged from {min(all_pc):.1f}% to {max(all_pc):.1f}% (Supplementary Table S15).")
ck(i2_paired in text, "v24 3.4 paired I2 across all blocks")
fat_i2, ge_i2 = [], []
for yr in ("2024", "2014"):
    for samp in ("main", "full"):
        fat_i2 += [v["dl"]["I2"] for v in G["re_logit_share"][yr]["FAT"][samp].values()]
        ge_i2 += [v["dl"]["I2"] for v in G["re_logit_share"][yr]["D_GE4"][samp].values()]
i2_share = (f"Across the eight share blocks, the DerSimonian–Laird I² ranged from {min(fat_i2):.1f}% to {max(fat_i2):.1f}% in the fatal "
            f"share blocks and from {min(ge_i2):.1f}% to {max(ge_i2):.1f}% in the non-fatal share blocks (Supplementary Table S15).")
ck(i2_share in text, "v24 3.7 share I2 across all blocks")
ck("sports area and high-pressure environments in both the 2024 main sample and the 2024 full valid sample, and health and medical facilities in the 2014 main sample" in text, "v24 3.7 all five tau boundary fits")
tau_zero = []
for yr in ("2024", "2014"):
    for sev in ("FAT", "D_GE4"):
        for samp in ("main", "full"):
            for cat, v in G["re_logit_share"][yr][sev][samp].items():
                if round(v["bb_re_ml"]["tau"], 3) == 0.0:
                    tau_zero.append((yr, sev, samp, cat))
ck(tau_zero == [("2024", "FAT", "main", "SPRT"), ("2024", "FAT", "main", "HPR"),
                ("2024", "FAT", "full", "SPRT"), ("2024", "FAT", "full", "HPR"),
                ("2014", "FAT", "main", "HLTH")], f"v24 tau zero JSON rows {tau_zero}")
ck("Five rare-category fits have tau displayed as 0.000 at three decimals" in s15, "v24 S15 note five tau fits")
ck("sports area and high-pressure environments in the 2024 main fatal block and in the 2024 full valid fatal block, and health and medical facilities in the 2014 main fatal block" in s15, "v24 S15 note boundary list")
# P2-1 denominator and year stated consistently in S13 to S16 notes
ck("Note. All values in Table S13 refer to 2024 and use the 13-category sum as the main denominator." in supp, "v24 S13 note year and denominator")
ck("All values are percentages of the 13-category sum denominator, and the country medians refer to 2024 while the EU27 aggregate refers to 2023." in s14, "v24 S14 note year and denominator")
ck("All share values are percentages of the 13-category sum denominator, and each block heading states its year" in s15, "v24 S15 note year and denominator")
ck("The paired change is the 2024 share minus the 2014 share within a country on the 13-category sum denominator" in s16, "v24 S16 note year and denominator")
# P2-2 abstract S2/S3 identification and abstract word count
ck("minimum detectable change 2.42 points for S2 non-fatal industrial premises and 7.24 for S3 fatal construction sites" in ab, "v24 abstract names S2 and S3")
ck(len(ab.split()) <= 200, f"v24 abstract words {len(ab.split())}")
ck("S2 non-fatal industrial premises change" in s16 and "S3 fatal construction sites change" in s16, "v24 S16 S2/S3 labels")

# 2j. v0.25 additions (Gate B v0.24 re-review P1-1, P1-2, P2-1, P2-2, P2-3)
MP24 = R["main_paired"]["2024"]["by_category"]
ck((MP24["PUB"]["n"], MP24["PUB"]["n_pos"], MP24["PUB"]["n_neg"]) == (15, 14, 1), "v25 main paired PUB 14/15")
ck((MP24["CON"]["n"], MP24["CON"]["n_pos"], MP24["CON"]["n_neg"]) == (15, 13, 2), "v25 main paired CON 13/15")
ck((MP24["IND"]["n"], MP24["IND"]["n_pos"], MP24["IND"]["n_neg"]) == (15, 1, 14), "v25 main paired IND 1/14")
DISC_SPLIT = ("The paired contrast was large and consistent: public areas had higher shares among fatal than among non-fatal "
              "accidents in 14 of 15 complete paired country-years in 2024 and construction sites in 13 of 15, while "
              "industrial premises had lower shares in 14 of 15.")
ck(DISC_SPLIT in text, "v25 Discussion paired contrast split by category")
ck("public areas and construction sites had higher shares among fatal" not in text, "v25 ambiguous Discussion clause removed")
SIGN_SPLIT = ("negative changes were seen for industrial premises (−0.53; 11 increasing, 13 decreasing and 1 unchanged), "
              "construction sites (−0.53; 10 increasing, 15 decreasing and 0 unchanged), public areas (−0.50; 10 increasing, "
              "15 decreasing and 0 unchanged) and agricultural areas (−0.31; 9 increasing, 15 decreasing and 1 unchanged).")
ck(SIGN_SPLIT in text, "v25 3.5 sign counts split")
ck("negative changes were seen for industrial premises, construction sites" not in text, "v25 ambiguous 3.5 clause removed")
ck("negative changes were seen for industrial premises (−0.53; 11 increasing, 13 decreasing and 1 unchanged)" in text,
   "v25 3.5 IND counts explicit")
ck("Shares used the 13-category sum denominator, with country medians primary and count-weighted aggregates secondary." in ab,
   "v25 abstract trimmed shares sentence")
ck("non-detection does not imply equivalence" in ab, "v25 abstract non-equivalence clause")
ck(len(ab.split()) <= 200 and len(ab.split()) == 199, f"v25 abstract words {len(ab.split())}")
ck("Shifted intervals that include zero are not evidence of equivalence or of no difference." in s14,
   "v25 S14 note zero-interval tightening")
ck("No formal equivalence test was performed" in s16 and "no equivalence interpretation" in s16,
   "v25 S16 note remains consistent with observed interval wording")
ck("Larger absolute 90% CI endpoint" in s16, "v25 S16 endpoint column remains consistent")
ck(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "v25 six tables retained")
ck(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "v25 five figure legends retained")
ck("DRAFT v0.26" in text and "DRAFT v0.25" not in text, "v26 header only")

# 2k. v0.26 additions (Gate B v0.25 re-review P2-1 wording, P2-2 note)
V26_SENT = ("Across all 13 categories, the shifted interval included zero for 5 of 13 non-fatal categories and 6 of 13 fatal "
            "categories; the intervals excluding zero covered the remaining 8 non-fatal and 7 fatal categories and were not "
            "confined to the smaller categories, including commercial services and office areas in both severity categories.")
ck(V26_SENT in text, "v26 Section 3.2 interval-exclusion sentence")
ck("concentrated in the smaller categories" not in text, "v26 old concentrated phrasing removed")
ck("the intervals excluding zero covered the remaining 8 non-fatal and 7 fatal categories" in text, "v26 counts 8 and 7 present")


def _shifted_excl(panel_marker):
    block = s14.split(panel_marker, 1)[1].split("**Panel", 1)[0]
    n = 0
    codes = set(CATNAME_23)
    for ln in block.split("\n"):
        if not ln.startswith("| "):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) != 7 or cells[1] not in codes:
            continue
        ci = cells[6].replace("\u2212", "-")
        lo, hi = [float(x.strip()) for x in ci.split(" to ")]
        if lo > 0 or hi < 0:
            n += 1
    return n


ck(_shifted_excl("**Panel A. Non-fatal accidents (D_GE4)**") == 8, "v26 Table S14 D_GE4 shifted intervals excluding zero = 8")
ck(_shifted_excl("**Panel B. Fatal accidents (FAT)**") == 7, "v26 Table S14 FAT shifted intervals excluding zero = 7")
ck("DRAFT v0.26" in text and "DRAFT v0.25" not in text, "v26 header only")
ck(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "v26 six tables retained")
ck(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "v26 five figure legends retained")


print(json.dumps({"passes": passes, "fails": len(fails), "fail_list": fails}, ensure_ascii=False, indent=1))
if fails:
    raise SystemExit(1)

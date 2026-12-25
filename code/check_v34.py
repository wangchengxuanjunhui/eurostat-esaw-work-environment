# -*- coding: utf-8 -*-
"""Numeric traceability check for Manuscript_draft_v0.34.md against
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
text = io.open(S3 / "Manuscript_draft_v0.34.md", encoding="utf-8").read()
supp = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md", encoding="utf-8").read()
s14 = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S14.md", encoding="utf-8").read()
cap = io.open(S3 / "figures" / "Figure5_caption.md", encoding="utf-8").read().strip()
R = json.load(open(S2 / "results_main_restricted_v09.json", encoding="utf-8"))
P = json.load(open(S2 / "results_main_exact_perm_v017.json", encoding="utf-8"))
T = json.load(open(S2 / "results_threshold_sensitivity_v017.json", encoding="utf-8"))
S2R = json.load(open(S2 / "results_stage2.json", encoding="utf-8"))
B = json.load(open(S2 / "results_benchmark_all13_v022.json", encoding="utf-8"))
s17 = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S17.md", encoding="utf-8").read()
s18 = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S18.md", encoding="utf-8").read()
CR = json.load(open(S2 / "results_change_restricted_v027.json", encoding="utf-8"))
BE = json.load(open(S2 / "results_benchmark_eu27_2024_v027.json", encoding="utf-8"))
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
          "15.50 points", "10.40 in construction", "19.33 lower"]:
    ck(s in ab, f"abstract missing {s}")
for s in ["13.95", "10.86", "16.70", "all 28 valid pairs"]:
    ck(s not in ab, f"v29 abstract secondary pair content removed {s}")

# 2. title / heading
ck("29 European countries with valid data" in text.split("\n")[2], "title 29")
ck("DRAFT v0.34" in text.split("\n")[0], "header v0.33")
ck(all(f"DRAFT v0.{i}" not in text for i in (17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33)), "no stale marker")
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
          "a paired sign-flip permutation test (20,000 random sign assignments with seed 20261224 for the mean statistic and seed 20261225 for the median statistic, or exact enumeration of all sign assignments for the complete-pair main samples in Table S11)"]:
    ck(s in text, f"retained fix missing {s[:60]}")
ck("Among the FAT main-sample countries" not in text, "p0-1 old absent")
ck("2014 main sample of 26 countries" not in text, "p0-2 old absent")
ck("pooled main-sample" not in text, "p0-2 pooled main-sample absent")
ck("1.000004" not in text, "rounding removed")

# 2c. v0.17 additions
ck("for the exact tests the statistic was the median of the paired differences, zero differences remained zero under either sign and all 2^n sign assignments were retained with full multiplicity, and assignments whose absolute median was at least the absolute observed median (tolerance 1e-12) were counted in the two-sided tail (Supplementary Table S11)" in text, "v17 exact perm methods sentence")
ck("perm p = exact two-sided paired sign-flip permutation p for the median paired difference (all 2^15 = 32,768 sign assignments in 2024 and 2^17 = 131,072 in 2014; exact tail counts, equality and strict tail components and zero-difference countries for all 13 categories are given in Supplementary Table S11)" in text, "v27 Table 3 note pointer to S11")
ck("Threshold sensitivity analyses recomputed the restricted main sample" in text, "v17 methods threshold")
ck("Threshold sensitivity analyses under the six alternative completeness scenarios gave median differences in the same direction for the three primary outcomes in both years, with scenario-level ranges, counts and test statistics reported in Supplementary Table S12." in text, "v27 results threshold summary")
ck("largest p = 0.0191" not in text and "S5_ninfo10_fat10" not in text, "v27 threshold details removed from main text")
ck("S5_ninfo10_fat10" in supp and "largest Wilcoxon p = 0.0191 and largest BH q = 0.031" in supp, "v27 threshold details retained in S12")
ck("Supplementary Table S12" in text and "Supplementary Table S13" in text, "v17 S12/S13 refs")
ck("Supplementary Table S13 gives the country-level 2024 shares of the eight leading categories" in text, "v17 S13 sentence")
ck("(including Supplementary Tables S11 to S19)" in text, "v17/v22 data availability S19")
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

# tie counts from restricted complete-report paired panel (v0.27 P1-1)
CK = CR["restricted_panel"]
for sev, cat, phrase in [
        ("D_GE4", "IND", "11 countries increasing and 11 decreasing"),
        ("D_GE4", "HLTH", "16 countries increasing, 5 decreasing and 1 unchanged"),
        ("D_GE4", "SERV", "15 increasing, 7 decreasing and 0 unchanged"),
        ("D_GE4", "HOM_IN", "17 increasing, 5 decreasing and 0 unchanged"),
        ("D_GE4", "CON", "9 increasing, 13 decreasing and 0 unchanged"),
        ("D_GE4", "PUB", "8 increasing, 14 decreasing and 0 unchanged"),
        ("D_GE4", "AGR", "8 increasing, 14 decreasing and 0 unchanged"),
        ("FAT", "CON", "7 countries increasing and 6 decreasing"),
        ("FAT", "PUB", "5 increasing, 8 decreasing and 0 unchanged"),
        ("FAT", "IND", "6 increasing, 7 decreasing and 0 unchanged")]:
    ck(phrase in text, f"v27 tie phrase missing {sev} {cat}: {phrase}")
    x = CK[sev]["categories"][cat]
    ck(x["n"] == (22 if sev == "D_GE4" else 13), f"v27 tie n {sev} {cat}")
    m = re.search(r"(\d+) (?:countries )?increasing,? (\d+) decreasing and (\d+) unchanged", phrase)
    if m:
        ok = int(m.group(1)) == x["n_up"] and int(m.group(2)) == x["n_down"] and int(m.group(3)) == x["n_zero"]
    else:
        m2 = re.search(r"(\d+) (?:countries )?increasing and (\d+) decreasing", phrase)
        ok = m2 is not None and int(m2.group(1)) == x["n_up"] and int(m2.group(2)) == x["n_down"] and x["n_zero"] == 0
    ck(ok, f"v27 tie values {sev} {cat}")

# threshold details moved to S12 (v0.27 P1-3)
for s in ["+13.00 to +15.50 points for public areas", "from +8.79 to +11.31 for construction sites",
          "from −19.68 to −18.60 for industrial premises",
          "in 2014 the corresponding ranges were +13.80 to +17.26, +8.25 to +8.34 and −20.92 to −18.36 points",
          "21 to 26 countries for D_GE4, 13 to 19 for FAT and 12 to 17 complete pairs"]:
    ck(s not in text, f"v27 threshold detail absent from main text: {s[:40]}")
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
          "2024 reported fatal total ≥ 20 (Table 3 B1 uses the 13-category fatal sum ≥ 20) | 22 | +15.07 | +9.60 | \u221216.70",
          "2014 reported fatal total ≥ 20 (Table 3 B1 uses the 13-category fatal sum ≥ 20) | 22 | +17.36 | +8.22 | \u221218.63",
          "The reported-fatal-total ≥ 20 rows apply the threshold to the reported fatal total (TOTAL, all reported fatal accidents; 22 pairs); the B1 estimator in Table 3 Panel B applies the threshold to the fatal 13-category sum (SUM13, fatal accidents with a classified working environment; 20 pairs).",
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
ck("The scenario definitions, including the primary scenario S0 and the six alternative scenarios S1 to S6, and the scenario-level results are given in Supplementary Table S12." in text, "v27 scenario pointer")
ck("Scenario S1 lowered the no-information cut-off to 0.10" not in text, "v27 old scenario mapping removed")
ck("seed 20261224 for the mean statistic and seed 20261225 for the median statistic" in text, "v19 perm seeds")
# 2e2. v0.22 P0-2 benchmark: same-denominator full 13-category contrast (Table S14)
CATNAME = {"IND": "industrial premises", "CON": "construction sites", "AGR": "agricultural areas",
           "SERV": "commercial services and office areas", "HLTH": "health and medical facilities",
           "PUB": "public areas", "HOM_IN": "in the home", "SPRT": "sports area",
           "AIR": "in the air", "UNDGRD": "underground", "WTR": "on or over water",
           "HPR": "in high pressure environments", "OTH": "other"}
ck("As a descriptive benchmark, the 2024 country medians in the restricted main sample were compared with the 2024 EU27 aggregate from the same hsw_ph3_02 extraction on the same 13-category sum denominator (Supplementary Table S17)." in text, "v27 benchmark intro")
ck("The 2023 EU27 aggregate comparison is retained as a sensitivity reference in Supplementary Table S14." in text, "v27 S14 sensitivity pointer")
for sev in ("D_GE4", "FAT"):
    rows = B["rows"][sev]["rows"]
    ck(len(rows) == 13, f"v22 13 rows {sev}")
    for r in rows:
        lo, hi = r["shifted_ci"]
        row = (f"| {CATNAME[r['cat']]} | {r['cat']} | {r['median']:.2f} | {r['ci'][0]:.2f} to {r['ci'][1]:.2f} | "
               f"{r['eu_s13']:.2f} | {fneg(r['diff'])} | {fneg(lo)} to {fneg(hi)} |")
        ck(row in s14, f"v22 S14 row {sev} {r['cat']}")
ck("Panels B (non-fatal, D_GE4) and C (fatal, FAT) each list all 13 categories with the 2024 country median, its bootstrap 95% interval, the 2024 EU27 aggregate, the point difference, the shifted 95% interval and an includes-zero indicator" in text, "v34 P1-1 precise S17 Panel B/C mapping")
ck("included zero for 5 non-fatal categories" not in text and "excluded zero for the remaining 8 non-fatal categories" not in text, "v31 includes-zero category lists removed from main text")
ck("The official Statistics Explained EU aggregate, which uses the reported total as denominator, is reported separately in Section 4 (Eurostat, 2025)." in text, "v22 official aggregate pointer")
ck("restricted to the four leading categories" not in text, "v22 old mixed-denominator comparison gone")
ck("Seven of the eight shifted intervals included zero" not in text, "v22 old interval count gone")
ck("there is no formal country-level benchmark table or formal test" not in text, "v22 old no-benchmark sentence gone")
ck("the observed tail counts for the three primary outcomes were k = 256" not in text, "v27 Table 3 tail count details removed")
ck("exact tail counts, equality and strict tail components and zero-difference countries for all 13 categories are given in Supplementary Table S11" in text, "v27 S11 pointer for tail counts")
ck("Panels are titled A to F." in text and "Panels are titled A to F." in cap, "v19 panel letters")
ck("Supplementary material comprises ten data and table file groups" in text, "v31 supplementary guide head ten groups")
DA_EXPECT = [
    "The complete country-year supplementary table is provided as Table S1 in three formats (Eurostat_WorkEnv_Table_S1.docx, Eurostat_WorkEnv_Table_S1.pdf and Table_S1_country_year_full.csv)",
    "Table S17 in Eurostat_WorkEnv_Supplementary_Table_S17.md and its CSV version Table_S17_eu27_benchmark_2024.csv",
    "Table S18 in Eurostat_WorkEnv_Supplementary_Table_S18.md and its CSV version Table_S18_change_restricted_panel_2024.csv",
    "Table S10 in Table_S10_country_level_all13_2024.md and its CSV version Table_S10_country_level_all13_2024.csv",
    "Tables S1, S10, S17 and S18 are additionally provided as machine-readable UTF-8 CSV files whose values equal the corresponding display versions.",
]
for s in DA_EXPECT:
    ck(s in text, "v30 data availability " + s[:45])

# 2f. v0.20 additions retained
ck("Between 2014 and 2024 no change in composition was detected in the restricted complete-report paired panel." in text, "v27 change wording")
ck("The 2014 to 2024 change in composition was small." not in text, "v20 old change wording absent")
ck("could each produce a change of the observed magnitude." in text, "v20 shift wording")
ck("could each produce a shift of this size" not in text, "v20 old shift wording absent")
ck("Note. Table 6 is an extract that reports the three focus working-environment categories (public areas, construction sites and industrial premises) for all 28 countries in the full valid sample; the remaining ten categories for all 28 countries are reported in Supplementary Table S10, and the eight leading categories (the eight highest 2024 median shares in the full valid sample, taking the larger of the D_GE4 and FAT medians and excluding NINFO and TOTAL: IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT; including these three) in Supplementary Table S13." in text, "v22 Table 6 note rule")
ck("The analysis files in the repository correspond to the v0.34 snapshot of this manuscript." in text, "v33 repo snapshot sentence")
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
ck("DRAFT v0.34" in text and "DRAFT v0.33" not in text, "v33 header only")
ck("(minimum detectable change 2.63 points for S2 non-fatal industrial premises and 4.80 for S3 fatal construction sites); non-detection does not imply equivalence." in ab, "v27 abstract MDC clause names S2 and S3 and states non-detection not equivalence")
ck(len(ab.split()) <= 200, f"v23 abstract words {len(ab.split())}")
# methods
ck("the minimum detectable change of the 2014 to 2024 paired change was evaluated under a normal design model" in text, "v23 2.3 MDC method")
ck("simulating the test 2,000 times (seed 20261226)" in text and "n = 22 for D_GE4 and n = 13 for FAT, two-sided α = 0.05 and 80% power" in text, "v27 MDC design")
ck("DerSimonian–Laird random-effects logit model of the country shares with a Haldane 0.5 correction" in text, "v23 2.3 DL model")
ck("binomial-normal random-intercept logistic model fitted by maximum likelihood with 80-node adaptive Gauss–Hermite quadrature" in text, "v23 2.3 ML model")
ck("computed post hoc (Section 2.3; Supplementary Table S16)" in text, "v23 2.4 post hoc")
# 3.5 MDC numbers
s2, s3 = CR["mdc_restricted"]["S2"], CR["mdc_restricted"]["S3"]
ck(f"was {s2['mdc_wilcoxon_80_pp']:.2f} percentage points for the non-fatal industrial premises change (S2, n = 22) and {s3['mdc_wilcoxon_80_pp']:.2f} points for the fatal construction site change (S3, n = 13)" in text, "v27 S2/S3 MDC")
ck(f"rising to {s2['mdc_wilcoxon_80_bonf_pp']:.2f} and {s3['mdc_wilcoxon_80_bonf_pp']:.2f} points under the Bonferroni correction" in text, "v27 Bonferroni MDC")
ck(f"the paired t formula gave {s2['mdc_t_80_pp']:.2f} and {s3['mdc_t_80_pp']:.2f} points and the exact sign test {s2['mdc_sign_80_pp']:.2f} and {s3['mdc_sign_80_pp']:.2f} points" in text, "v27 t/sign MDC")
ck(f"90% bootstrap intervals of the paired median changes were {fneg(s2['ci90_pp'][0])} to {fneg(s2['ci90_pp'][1])} points for S2 and {fneg(s3['ci90_pp'][0])} to {fneg(s3['ci90_pp'][1])} points for S3" in text, "v27 90pct CI")
ck(f"The observed median changes ({fneg(s2['observed_median_pp'])} and +{s3['observed_median_pp']:.2f} points)" in text, "v27 observed median changes sentence")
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
# 3.7 RE logit shares (v0.30: key main-sample triple stays in text; full block is in S15)
f24m = G["re_logit_share"]["2024"]["FAT"]["main"]
f24f = G["re_logit_share"]["2024"]["FAT"]["full"]
f14m = G["re_logit_share"]["2014"]["FAT"]["main"]
for key, cat, nm in (("PUB", "PUB", "public areas"), ("CON", "CON", "construction sites"), ("IND", "IND", "industrial premises")):
    v = f24m[cat]
    d = v["dl"]
    ck(f"{d['pooled_share']*100:.2f}% for {nm}" in text, f"v30 3.7 DL share {cat}")
    row = (f"| {CATNAME_23.get(cat, cat)} | {cat} | {v['country_median']*100:.2f} | {v['count_weighted_aggregate']*100:.2f} | "
           f"{d['pooled_share']*100:.2f} | {d['ci_low']*100:.2f} to {d['ci_high']*100:.2f} |")
    ck(row in s15, f"v30 S15 DL row {cat}")
    ml = v["bb_re_ml"]
    ck(f"{ml['pooled_share']*100:.2f} | {ml['ci_low']*100:.2f} to {ml['ci_high']*100:.2f}" in s15, f"v30 S15 ML share {cat}")
    d2 = f24f[cat]["dl"]
    ck(f"{d2['pooled_share']*100:.2f}" in s15, f"v30 S15 full share {cat}")
    d3 = f14m[cat]["dl"]
    ck(f"{d3['pooled_share']*100:.2f}" in s15, f"v30 S15 2014 share {cat}")
ck(f"{f24m['HLTH']['dl']['pooled_share']*100:.2f}" in s15 and f"{f24m['HLTH']['bb_re_ml']['pooled_share']*100:.2f}" in s15, "v30 S15 HLTH zero-cell inflation")
ck("five rare-category fits the between-country standard deviation tau was 0.000 at three decimals" not in text, "v30 five boundary tau fits moved to S15")
ck("Five rare-category fits have tau displayed as 0.000 at three decimals" in s15, "v30 S15 five boundary tau fits")
ck("random-effects logit share of 1.79% against 0.36%" not in text, "v30 zero-cell detail moved out of text")
# limitations + availability
ck(f"Under the normal design model with the restricted complete-report paired panel (n = 22 for D_GE4 and n = 13 for FAT), the analysis had 80% power to detect changes of about {s2['mdc_wilcoxon_80_pp']:.2f} percentage points or more in the non-fatal industrial premises share and {s3['mdc_wilcoxon_80_pp']:.2f} points or more in the fatal construction site share (Supplementary Table S18)" in text, "v27 limitations MDC")
ck("(Supplementary Tables S8 and S15)" in text and "variance-boundary estimates" in text, "v23 limitations RE logit")
ck("(including Supplementary Tables S11 to S19)" in text, "v31 availability S11-S19")
ck("Supplementary material comprises ten data and table file groups" in text, "v31 ten groups")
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
dge4_ind = CR["mdc_restricted"]["S2"]
fat_con = CR["mdc_restricted"]["S3"]
# P1-1 observed interval wording (methods, results, Table S16)
ck("is reported as an observed uncertainty interval around the paired median change" in text, "v24 2.3 observed interval wording")
ck("listed in Supplementary Table S18 as an interval endpoint with no equivalence interpretation" in text, "v27 2.3 no equivalence interpretation S18")
ck(f"The 90% bootstrap intervals of the paired median changes were {fneg(dge4_ind['ci90_pp'][0])} to {fneg(dge4_ind['ci90_pp'][1])} points for S2 and {fneg(fat_con['ci90_pp'][0])} to {fneg(fat_con['ci90_pp'][1])} points for S3." in text, "v24 3.5 90pct intervals")
ck("without a formal equivalence test" in text, "v24 without formal equivalence test")
ck("equivalence margin" not in s16.lower() and "equivalence bounds" not in s16.lower(), "v24 S16 no equivalence margin wording")
ck("observed 90% interval endpoints" in s16 and "Larger absolute 90% CI endpoint" in s16, "v24 S16 title and column header")
ck(s16.count("Larger absolute 90% CI endpoint") == 3, "v24 S16 column header three times")
ck("no equivalence interpretation" in s16 and "No formal equivalence test was performed" in s16, "v24 S16 note observed wording")
ck("observed uncertainty summary" in s16, "v24 S16 note observed summary")
# P1-2 and P1-3 benchmark statements in 3.2 and Table S14 note
ck("no formal country-level benchmark test was performed and no p value, significance or equivalence statement follows." in text, "v27 3.2 no formal benchmark test")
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
ck(i2_share not in text, "v30 3.7 I2 sentence moved out of text")
ck(round(min(fat_i2), 1) == 0.0 and round(max(fat_i2), 1) == 92.0 and round(min(ge_i2), 1) == 94.6 and round(max(ge_i2), 1) == 100.0, "v30 I2 extremes from JSON")
ck("I² ranged from 0.0% to 92.0%" not in text, "v30 old I2 sentence absent")
ck("sports area and high-pressure environments in both the 2024 main sample and the 2024 full valid sample, and health and medical facilities in the 2014 main sample" not in text, "v30 tau boundary list moved to S15")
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
ck("minimum detectable change 2.63 points for S2 non-fatal industrial premises and 4.80 for S3 fatal construction sites" in ab, "v27 abstract names S2 and S3")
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
ck("negative changes were seen for industrial premises" not in text, "v27 old 25-country sign split absent")
ck("Negative D_GE4 changes were seen for public areas (−0.55; 8 increasing, 14 decreasing and 0 unchanged), construction sites (−0.49; 9 increasing, 13 decreasing and 0 unchanged), agricultural areas (−0.35; 8 increasing, 14 decreasing and 0 unchanged) and industrial premises (−0.26; 11 increasing, 11 decreasing and 0 unchanged)." in text, "v27 restricted-panel sign counts split")
ck("Shares used the 13-category sum denominator, with country medians primary and count-weighted aggregates secondary." in ab,
   "v25 abstract trimmed shares sentence")
ck("non-detection does not imply equivalence" in ab, "v25 abstract non-equivalence clause")
ck(len(ab.split()) <= 200 and len(ab.split()) == 198, f"v31 abstract words {len(ab.split())}")
ck("Shifted intervals that include zero are not evidence of equivalence or of no difference." in s14,
   "v25 S14 note zero-interval tightening")
ck("No formal equivalence test was performed" in s16 and "no equivalence interpretation" in s16,
   "v25 S16 note remains consistent with observed interval wording")
ck("Larger absolute 90% CI endpoint" in s16, "v25 S16 endpoint column remains consistent")
ck(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "v25 six tables retained")
ck(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "v25 five figure legends retained")
ck("DRAFT v0.34" in text and "DRAFT v0.33" not in text, "v33 header only")

# 2k. v0.26 additions (Gate B v0.25 re-review P2-1 wording, P2-2 note)
ck("Panels B (non-fatal, D_GE4) and C (fatal, FAT) each list all 13 categories with the 2024 country median, its bootstrap 95% interval, the 2024 EU27 aggregate, the point difference, the shifted 95% interval and an includes-zero indicator" in text, "v34 S17 Panel B/C mapping present")
ck("concentrated in the smaller categories" not in text, "v27 old concentrated phrasing removed")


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
ck("DRAFT v0.34" in text and "DRAFT v0.33" not in text, "v33 header only")
ck(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "v26 six tables retained")
ck(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "v26 five figure legends retained")

# 2l. v0.27 additions (Gate B v0.26 Major revision: P1-1, P1-2, P1-3, P2-1 to P2-4)
RESTRICTED_INTRO = "Table 4 shows the 2014 to 2024 paired within-country change for the restricted complete-report paired panel (D_GE4 n = 22; FAT n = 13)."
ck(RESTRICTED_INTRO in text, "v27 Section 3.5 restricted panel intro")
ck("The primary 2014 to 2024 change analysis uses a restricted complete-report paired panel of countries meeting the complete-report criteria in both years (D_GE4 n = 22; FAT n = 13)" in text, "v27 2.2 primary change panel")
ck("of them, 22 met clean_ge4 in both years and 13 met clean_fat in both years and formed the primary 2014 to 2024 change panel" in text, "v27 3.1 restricted change panel")
ck("with mean δ and standard deviation s equal to the observed standard deviation of the paired changes in the restricted complete-report paired panel, n = 22 for D_GE4 and n = 13 for FAT, two-sided α = 0.05 and 80% power" in text, "v27 2.3 MDC restricted panel")
ck("2014 to 2024 paired within-country change for the 25 countries valid in both years" not in text, "v27 old 25-country change intro absent")
ck("In the normal design model with 25 pairs" not in text, "v27 old 25-pair MDC phrase absent")
ck("Under the normal design model with 25 pairs" not in text, "v27 old 25-pair limitations phrase absent")
ck("| 2014→2024 D_GE4 IND change | 22 | — | — | −0.26 | 0.7332 (Wilcoxon) |" in text, "v27 Table 4 D_GE4 change row")
ck("| 2014→2024 FAT CON change | 13 | — | +0.25 | — | 0.9165 (Wilcoxon) |" in text, "v27 Table 4 FAT change row")
ck("2014–2024 changes are from the restricted complete-report paired panel (D_GE4 n = 22, FAT n = 13)" in text, "v27 Table 4 change panel note")
ck("In the 25-country fixed panel, the corresponding sensitivity estimates were −0.53 points for S2 (minimum detectable change 2.42 points) and +1.50 points for S3 (7.24 points) (Supplementary Table S16)." in text, "v27 fixed panel sensitivity sentence")
ck("The 25-country fixed-panel sensitivity analysis had corresponding minimum detectable changes of 2.42 and 7.24 points (Supplementary Table S16)." in text, "v27 limitations fixed panel sensitivity")

# S18 restricted-panel rows against JSON
M2 = CR["mdc_restricted"]["S2"]
M3 = CR["mdc_restricted"]["S3"]
CAT18 = {"IND": "industrial premises", "CON": "construction sites", "AGR": "agricultural areas",
         "SERV": "commercial services and office areas", "HLTH": "health and medical facilities",
         "PUB": "public areas", "HOM_IN": "residential areas", "SPRT": "sports facilities",
         "AIR": "air or high altitude", "UNDGRD": "underground",
         "WTR": "water or water-related locations", "HPR": "high-pressure environments",
         "OTH": "other locations not elsewhere classified"}
for sev in ("D_GE4", "FAT"):
    for cat in ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]:
        x = CR["restricted_panel"][sev]["categories"][cat]
        row = (f"| {CAT18[cat]} | {cat} | {fneg(x['median_pp'])} | {fneg(x['q1_pp'])} to {fneg(x['q3_pp'])} | "
               f"{fneg(x['ci95_pp'][0])} to {fneg(x['ci95_pp'][1])} | {fneg(x['ci90_pp'][0])} to {fneg(x['ci90_pp'][1])} | "
               f"{x['n_up']}/{x['n_down']}/{x['n_zero']} | {x['sd_pp']:.2f} | {x['wilcoxon']['p_two_sided']:.4f} | "
               f"{x['sign_test']['p_two_sided']:.4f} | {x['q_wilcoxon_bh']:.4f} |")
        ck(row in s18, f"v28 S18 row {sev} {cat}")
SM2 = CR["summary"]["S2_D_GE4_IND_restricted"]
SM3 = CR["summary"]["S3_FAT_CON_restricted"]
ck(f"| S2 non-fatal industrial premises change | D_GE4 | industrial premises (IND) | 22 | {fneg(M2['observed_median_pp'])} | {fneg(M2['ci95_pp'][0])} to {fneg(M2['ci95_pp'][1])} | {fneg(M2['ci90_pp'][0])} to {fneg(M2['ci90_pp'][1])} | {M2['sd_pp']:.2f} | {M2['mdc_t_80_pp']:.2f} | {M2['mdc_wilcoxon_80_pp']:.2f} | {M2['mdc_wilcoxon_80_bonf_pp']:.2f} | {M2['mdc_sign_80_pp']:.2f} | {SM2['sign_test']['p_two_sided']:.4f} | {M2['larger_abs_ci90_endpoint_pp']:.2f} |" in s18, "v28 S18 S2 row")
ck(f"| S3 fatal construction sites change | FAT | construction sites (CON) | 13 | {M3['observed_median_pp']:.2f} | {fneg(M3['ci95_pp'][0])} to {fneg(M3['ci95_pp'][1])} | {fneg(M3['ci90_pp'][0])} to {fneg(M3['ci90_pp'][1])} | {M3['sd_pp']:.2f} | {M3['mdc_t_80_pp']:.2f} | {M3['mdc_wilcoxon_80_pp']:.2f} | {M3['mdc_wilcoxon_80_bonf_pp']:.2f} | {M3['mdc_sign_80_pp']:.2f} | {SM3['sign_test']['p_two_sided']:.4f} | {M3['larger_abs_ci90_endpoint_pp']:.2f} |" in s18, "v28 S18 S3 row")
ck(f"| Largest D_GE4 median change | D_GE4 | health and medical facilities (HLTH) | 22 | 1.12 | 0.17 to 1.90 | 0.38 to 1.76 | 2.35 | — | — | — | — | {CR['restricted_panel']['D_GE4']['categories']['HLTH']['sign_test']['p_two_sided']:.4f} | — |" in s18, "v28 S18 HLTH row")
ck(f"| Largest FAT median change | FAT | agricultural areas (AGR) | 13 | 3.31 | −1.46 to 6.56 | −1.46 to 6.56 | 6.60 | — | — | — | — | {CR['restricted_panel']['FAT']['categories']['AGR']['sign_test']['p_two_sided']:.4f} | — |" in s18, "v28 S18 AGR row")
ck("| S2 non-fatal industrial premises change | D_GE4 | 25 | −0.53 | −2.71 to 1.34 | 0.4751 | 2.42 |" in s18, "v27 S18 fixed25 S2 row")
ck("| S3 fatal construction sites change | FAT | 25 | 1.50 | −2.05 to 10.23 | 0.0814 | 7.24 |" in s18, "v27 S18 fixed25 S3 row")

# S17 benchmark rows against BE
for sev, n_all in (("D_GE4", 5), ("FAT", 6)):
    comp = BE["comparisons"][f"main_vs_eu27|{sev}"]
    rows = comp["vs_eu27_2024_sum13"]["rows"]
    ck(len(rows) == 13, f"v27 BE rows {sev}")
    for r in rows:
        lo, hi = r["shifted_ci95_pp_2dp"]
        row = (f"| {CAT18[r['cat']]} | {r['cat']} | {r['median_pct_2dp']:.2f} | {r['ci95_pct_2dp'][0]:.2f} to {r['ci95_pct_2dp'][1]:.2f} | "
               f"{r['eu27_s13_pct_2dp']:.2f} | {fneg(r['diff_pp_2dp'])} | {fneg(lo)} to {fneg(hi)} | {'yes' if r['includes_zero'] else 'no'} |")
        ck(row in s17, f"v27 S17 row {sev} {r['cat']}")
    ck(comp["vs_eu27_2024_sum13"]["n_includes_zero"] == n_all, f"v27 BE include zero {sev}")
    ck(comp["vs_eu27_2024_sum13"]["n_excludes_zero"] == 13 - n_all, f"v27 BE exclude zero {sev}")
for cat in ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]:
    cells = [CAT18[cat], cat]
    for sev in ("D_GE4", "FAT"):
        e = BE["eu27"][f"2024|{sev}"]
        cells += [str(e["counts"][cat]), f"{e['share_sum13_pct_2dp'][cat]:.2f}", f"{e['share_total_pct_2dp'][cat]:.2f}"]
    row = "| " + " | ".join(cells) + " |"
    ck(row in s17, f"v27 S17 Panel A EU27 row {cat}")
ck("Spearman rank correlation between the 2024 country medians and the 2024 EU27 aggregate was 0.9835." in s17 and "Spearman rank correlation between the 2024 country medians and the 2024 EU27 aggregate was 0.9665." in s17, "v27 S17 spearman")
ck("The rank correlation between the 2024 country medians and the 2024 EU27 aggregate was 0.9835 for D_GE4 and 0.9665 for FAT" not in text, "v32 benchmark spearman details moved to S17")
ck("the five leading categories and their order were identical in both severity categories" not in text, "v32 benchmark top5 details moved to S17")
ck("each panel provides the Spearman rank correlation and the agreement in the five leading categories and their order." in text, "v34 benchmark spearman/top5 mapping")
ck("its no-information share was higher (14.57% for D_GE4 and 12.09% for FAT against restricted main-sample country medians of 0.32% and 0.00%; Supplementary Table S17 Panel E)." in text, "v30 benchmark NINFO boundary with S17 Panel E")
ck("Because the country median and the EU27 count-weighted aggregate are different summary quantities and the country sets differ, these contrasts are descriptive only" in text, "v27 benchmark comparability boundary")
ck("TOTAL-denominator shares differ from the 13-category-sum shares (maximum 5.30 and 3.54 percentage points) and were not mixed into this comparison." in text, "v27 benchmark TOTAL boundary")
ck("The 2023 EU27 aggregate comparison is retained as a sensitivity reference in Supplementary Table S14." in text, "v27 benchmark 2023 sensitivity")
ck("Supplementary Table S17" in text and "Supplementary Table S18" in text, "v27 main text S17/S18 mention")

# P1-3 removals
ck("observed tail counts for the three primary outcomes were k = 256" not in text, "v27 tail count details removed")
ck("all seven scenarios" not in text, "v27 seven scenarios removed")
ck("Scenario S1 lowered the no-information cut-off to 0.10" not in text, "v27 scenario mapping removed")
ck("sign test p = " not in text, "v27 sign test p values removed")
ck("permutation p = " not in text, "v27 permutation p values removed")
ck("Supplementary Table S12" in text, "v27 S12 reference")
ck("Exact paired sign-flip permutation and sign-test results are reported in Supplementary Tables S11 and S18." not in text, "v28 old S11/S18 pointer removed")

# P2-2 Table 6 extract, P2-4 prevention paragraph
ck("extract of Supplementary Tables S10 and S13" in text, "v27 Table 6 extract label")
ck("Table 6 is an extract that reports the three focus working-environment categories" in text, "v27 Table 6 extract note")
ck("These descriptive contrasts do not identify the causes of the differences between fatal and non-fatal accidents and cannot be used to estimate the effect of any prevention or inspection measure." in text, "v27 P2-4 prevention paragraph")
ck("prevention planning and inspection targeting" not in text, "v29 prevention planning wording removed")
ck("the present results neither evaluate an intervention nor attribute differences to a specific cause or to national policy." in text, "v27 P2-4 non-causal boundary")

# abstract words still 199, header, counts
ck(len(ab.split()) == 198, f"v31 abstract words {len(ab.split())}")
ck("DRAFT v0.34" in text and "DRAFT v0.33" not in text, "v33 header only")
ck(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "v27 six tables retained")
ck(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "v27 five figure legends retained")
ck("v0.34 snapshot of this manuscript." in text, "v33 repository snapshot")
ck("ten data and table file groups" in text, "v31 ten groups")


# 2m. v0.28 additions (Gate B v0.27 Minor revision: P1-1, P2-1 to P2-4)
ck("The shifted 95% intervals are the country-level bootstrap percentile intervals of the country median shifted by the fixed EU27 aggregate (2,000 resamples, seed 20261224; Supplementary Table S17)" in text, "v34 3.2 shifted CI definition")
ck("are descriptive rather than a formal test, and an interval that includes zero does not indicate equivalence or no difference." in text, "v34 3.2 shifted CI non-test")
ck("Shifted CI = the country-level cluster bootstrap percentile 95% CI of the country median (2,000 country resamples, seed 20261224) shifted by minus the EU27 aggregate value" in s17, "v28 S17 shifted CI definition")
ck("the shifted intervals are descriptive uncertainty summaries and are not a formal test." in s17, "v28 S17 non-test note")
# P2-4 same-set aggregate against BE JSON
for sev, n_exp, order in (("D_GE4", 25, ["IND", "SERV", "PUB", "CON", "HLTH"]),
                          ("FAT", 17, ["PUB", "IND", "CON", "AGR", "SERV"])):
    comp = BE["comparisons"][f"main_vs_eu27|{sev}"]
    agg = comp["restricted_country_aggregate_2024"]
    ck(agg["n_countries"] == n_exp, f"v28 same-set n {sev}")
    sh = {k: v * 100 for k, v in agg["share_sum13"].items()}
    ck(sorted(sh, key=lambda k: -sh[k])[:5] == order, f"v28 same-set top5 order {sev}")
    for cat in order:
        ck(f"{sh[cat]:.2f}%" not in text, f"v32 same-set value {sev} {cat} moved out of main text")
        ck(f"{sh[cat]:.2f}" in s17, f"v32 same-set value {sev} {cat} retained in S17")
    ck(comp.get("top5_same_set") is True, f"v28 same-set top5 flag {sev}")
ck("As the closest same-coverage reference, the count-weighted aggregate of the same restricted country set (25 countries for D_GE4 and 17 for FAT) is reported in Supplementary Table S17 Panel D; this same-set aggregate is also a descriptive summary that weights countries by recorded accident counts and is not a per-worker risk." in text, "v32 3.2 same-set aggregate pointer with descriptive boundary")
ck("gave D_GE4 shares of 38.05%" not in text, "v32 3.2 old same-set value list removed")
ck("were the same as for the restricted main-sample medians" not in text, "v32 3.2 old same-set top5 clause removed")
# P1-1 pointer and S18 sign-test note
ck("Sign-test p values for the change analysis are reported in Supplementary Table S18, and exact paired sign-flip permutation results for the 2024 and 2014 paired differences are reported in Supplementary Table S11." in text, "v28 3.5 pointer")
ck("Sign-test p is the exact two-sided sign test on the non-zero paired changes" in s18, "v28 S18 sign-test note")
# P2-2 fixed panel moved to S18
ck("In the fixed panel of 25 countries, the 2024 median D_GE4 shares were 39.07%" not in text, "v28 old fixed-panel long sentence removed")
ck("In the 25-country fixed-panel sensitivity analysis, the 2024 median shares in both severity categories and the agreement in sign between the 2014 and 2024 paired differences are reported in Supplementary Table S18 Panel D." in text, "v29 fixed panel pure pointer")
ck("The 2024 fixed-panel median shares were 39.07% for industrial premises" in s18 and "28.57% for public areas" in s18, "v28 S18 fixed panel medians")
ck("The 2014 and 2024 paired differences had the same sign in 10 of 13 categories (Spearman ρ = 0.962)." in s18, "v28 S18 fixed panel direction agreement")
# P2-3 duplicate reported-total medians removed from 3.6
ck("With the official reported total as an alternative denominator (sensitivity analysis), the 2024 median D_GE4 shares were 34.35%" not in text, "v28 duplicate reported-total medians removed")
ck("Under the reported-total denominator (sensitivity analysis; median shares in Section 3.2), the 2024 paired differences are reported in Section 3.5 and Table 4." in text, "v29 reported-total pointer")

# 2n. v0.29 additions (Gate B v0.28 Major revision: P1-1, P1-2, P1-3, P2-2)
# P1-1: sign-agreement detail removed from main text and kept in S18 Panel D
ck("10 of 13 categories" not in text, "v29 sign agreement count removed from main text")
ck("Spearman ρ = 0.962" not in text, "v29 rho 0.962 removed from main text")
ck("Spearman ρ = 0.978" in text, "v29 rho 0.978 retained")
ck("The 2014 and 2024 paired differences had the same sign in 10 of 13 categories (Spearman ρ = 0.962)." in s18, "v29 S18 Panel D sign agreement retained")
ck("In the 25-country fixed-panel sensitivity analysis, the 2024 median shares in both severity categories and the agreement in sign between the 2014 and 2024 paired differences are reported in Supplementary Table S18 Panel D." in text, "v29 3.5 pure pointer")
# P1-2: repeated paired differences compressed
ck("across all 28 valid pairs the differences were 13.95" not in text, "v29 abstract 28-pair numbers removed")
ck("+13.95, +10.86 and −16.70" not in text, "v29 repeated full-sample triple removed")
ck("the 2024 paired differences were +15.50, +13.95 and +15.07" not in text, "v29 discussion small-count triple removed")
ck("against unadjusted full-sample +13.95" not in text, "v29 standardised comparison repeat removed")
ck("from 10.86 to 7.23 points" not in text, "v29 discussion attenuation repeat removed")
ck("from 16.70 to 12.56 points" not in text, "v29 discussion deficit repeat removed")
ck("narrowing the construction-site difference from 10.86" not in text, "v29 old attenuation wording removed")
ck("(all 28 valid pairs: 13.95, 10.86 and −16.70 points)" not in text, "v29 conclusions triple removed")
ck("attenuated from 10.86 to 7.23 points" not in text, "v29 conclusions attenuation repeat removed")
ck("Within the 15 complete pairs, the 2024 FAT minus D_GE4 difference was +15.50 points for public areas" not in text, "v29 3.7 repeated sentence removed")
ck("In the complete-pair main sample, the 2024 FAT minus D_GE4 differences were +15.50 points" not in text, "v29 3.5 repeated sentence removed")
ck("With the fatal total as weight in 2024, the count-weighted mean paired difference was +17.34 points" not in text, "v29 3.5 count-weighted repeat removed")
ck("Relative to the primary complete-pair and full valid sample estimates reported in Section 3.4" in text, "v29 3.5 compressed intro")
ck("The paired differences for the 2024 and 2014 complete pairs are reported in Section 3.4 and Table 3." in text, "v29 3.7 pointer")
ck("the paired differences in the complete-pair main, full-sample and fat_ge20 samples are reported in Section 3.4 and Table 4." in text, "v29 discussion pointer")
ck("The count-weighted paired differences in 2024 were +17.34 points for public areas, +8.30 for construction sites and −12.90 for industrial premises; the 2014 count-weighted aggregates and paired differences are given in Tables 5 and 4, and the dispersion measures of country shares around the weighted aggregate in Supplementary Table S3." in text, "v30 3.6 compressed count-weighted sentence")
ck("in 2014 they were +19.95, +8.16 and −17.42 points." not in text, "v30 3.6 2014 count-weighted triple removed")
ck("| 2014 count-weighted mean | 26 | +19.95 | +8.16 | −17.42 | — |" in text, "v30 Table 4 2014 count-weighted row")
ck("Count-weighted values are means with the fatal total as weight across the 28 contributing countries in 2024 and 26 in 2014." in text, "v31 Table 4 contributing countries note")
ck("The count-weighted paired differences are reported in Section 3.6 and Table 4." in text, "v29 3.5 count-weighted pointer")
ck("with differences in the same direction in the full valid sample (Section 3.4 and Table 3)." in text, "v30 conclusions pointer")
ck("The count-weighted paired differences agreed in sign and were similar in size to the full-sample median estimator A (Table 4 and Sections 3.4 and 3.6)" in text, "v29 discussion count-weighted pointer")
# P1-3: descriptive composition sentence replaces prevention-planning wording
ck("The composition differences show that public areas, construction sites and agricultural areas account for a larger share of the fatal accident mix, whereas industrial premises, commercial services and office areas account for a larger share of the non-fatal accident mix." in text, "v29 P1-3 descriptive sentence")
ck("For prevention planning and inspection targeting, that composition difference points to" not in text, "v29 old prevention planning sentence removed")
ck("They locate the working environments that account for a larger share of recorded fatal than of non-fatal accidents within the same country-year." not in text, "v29 old locate sentence removed")
ck("the present results neither evaluate an intervention nor attribute differences to a specific cause or to national policy." in text, "v29 non-causal boundary retained")
# P2-2: zero inclusion/exclusion as descriptive reading, not a test result
ck("are descriptive rather than a formal test, and an interval that includes zero does not indicate equivalence or no difference." in text, "v34 3.2 zero inclusion non-test statement")
# text integrity anchors retained
ck("For the primary outcome P1, the FAT minus D_GE4 difference in the share of public areas was +15.50 percentage points" in text, "v29 3.4 primary block intact")
ck(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "v29 six tables")
ck(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "v29 five figure legends")
ck("v0.34 snapshot of this manuscript." in text, "v33 repository snapshot")



# 2o. v0.30 additions (Gate B v0.29 Minor revision: P1-1, P1-2, P2-1 to P2-4)
# P1-1: NINFO medians tabulated in S17 Panel E
ck("| 2024 EU27 aggregate NINFO share (%) | 14.57 | 12.09 |" in s17, "v30 S17 Panel E EU27 row")
ck("| 2024 restricted main-sample country median NINFO share (%) | 0.32 | 0.00 |" in s17, "v30 S17 Panel E median row")
ck("| 2024 same restricted country set count-weighted NINFO share (%) | 4.13 | 3.56 |" in s17, "v30 S17 Panel E weighted row")
ck("Panel E gives the 2024 no-information (NINFO) share for the EU27 aggregate" in s17, "v30 S17 note Panel E sentence")
ck("Row 2 is the median over the 25 D_GE4 countries and 17 FAT countries of the restricted main sample" in s17, "v30 S17 Panel E derivation")
ck(BE["comparisons"]["main_vs_eu27|D_GE4"]["restricted_country_aggregate_2024"]["ninfo_share_median"] == 0.003196, "v30 BE median D_GE4 raw")
ck(BE["comparisons"]["main_vs_eu27|FAT"]["restricted_country_aggregate_2024"]["ninfo_share_median"] == 0.0, "v30 BE median FAT raw")

# P1-2: CSV files exist, have expected rows, and are listed in Data availability
import csv as _csv
for fn in ("Table_S1_country_year_full.csv", "Table_S17_eu27_benchmark_2024.csv", "Table_S18_change_restricted_panel_2024.csv"):
    ck((S3 / fn).exists(), f"v30 csv exists {fn}")
    ck(fn in text, f"v30 csv named in Data availability {fn}")
csv17 = list(_csv.DictReader(io.open(S3 / "Table_S17_eu27_benchmark_2024.csv", encoding="utf-8")))
csv18 = list(_csv.DictReader(io.open(S3 / "Table_S18_change_restricted_panel_2024.csv", encoding="utf-8")))
csv1 = list(_csv.reader(io.open(S3 / "Table_S1_country_year_full.csv", encoding="utf-8-sig")))
ck(len(csv17) == 388, f"v30 S17 csv rows {len(csv17)}")
ck(len(csv18) == 432, f"v30 S18 csv rows {len(csv18)}")
ck(len(csv1) == 342 and len(csv1[0]) == 162, f"v30 S1 csv shape {len(csv1)}x{len(csv1[0])}")
ck(set(r["panel"] for r in csv17) == {"A", "B", "C", "D", "E"}, "v30 S17 csv panels")
ck(set(r["panel"] for r in csv18) == {"A", "B", "C", "D"}, "v30 S18 csv panels")
ck("Table_S17_eu27_benchmark_2024.csv" in s17, "v30 S17 note names csv")
ck("Table_S18_change_restricted_panel_2024.csv" in s18, "v30 S18 note names csv")
ck("Tables S1, S10, S17 and S18 are additionally provided as machine-readable UTF-8 CSV files" in text, "v30 data availability CSV sentence")

# P2-1: Conclusions triple removed, Abstract keeps it
_conc = text.split("### Conclusions")[1].split("---")[0]
ck("15.50" not in _conc and "10.40" not in _conc and "19.33" not in _conc, "v30 conclusions triple removed")
ck("fatal shares were higher for public areas and construction sites and lower for industrial premises" in _conc, "v30 conclusions descriptive clause")
ck("15.50 points" in ab and "10.40 in construction" in ab and "19.33 lower" in ab, "v30 abstract primary triple kept once")
ck(text.count("+15.50") <= 4, f"v30 15.50 occurrences {text.count('+15.50')}")

# P2-2: Sections 3.6 and 3.7 compressed
ck("Country shares were widely dispersed around the weighted aggregate" not in text, "v30 3.6 dispersion sentence removed")
ck("5.9 percentage points for FAT public areas" not in text, "v30 3.6 MAD detail removed")
ck("mean absolute deviation 8.8, 12.8 and 10.8 points" not in text, "v30 3.6 meanAD removed")
ck("the D_GE4 industrial premises share was above the weighted aggregate in 15 of 28 countries" not in text, "v30 3.6 above-aggregate counts removed")
ck("the dispersion measures of country shares around the weighted aggregate in Supplementary Table S3" in text, "v30 3.6 S3 pointer")
ck("the 2014 count-weighted aggregates and paired differences are given in Tables 5 and 4" in text, "v30 3.6 Table 4/5 pointer")
ck("28.24%" not in text and "29.49%" not in text and "31.82%" not in text, "v30 3.7 secondary relogit values removed")
ck("zero-cell continuity correction inflated" not in text, "v30 3.7 zero-cell detail removed")
ck("Pooled random-effects logit shares of the 2024 fatal composition in the 17-country main sample were 28.86% for public areas, 20.12% for construction sites and 22.83% for industrial premises; further pooled estimates and diagnostics are reported in Supplementary Table S15." in text, "v31 3.7 compressed sentence with triple")
ck("against country medians of 29.63%, 17.72% and 22.50%" not in text, "v31 3.7 comparison removed")
ck("are reported in Supplementary Table S15." in text, "v30 3.7 S15 pointer")
ck(len(text.split("### 3.6 ")[1].split("### 3.7 ")[0]) < 2300, "v30 3.6 section length")
ck(len(text.split("### 3.7 ")[1].split("## 4.")[0]) < 3000, "v30 3.7 section length")

# P2-3: Table 2 Panel A/B note
ck("Panel A reports the restricted main sample and Panel B is a sensitivity analysis of the full valid sample of 28 countries." in text, "v30 Table 2 note Panel A/B")
ck("Panel A: restricted main sample; Panel B: **full valid sample sensitivity analysis**" in text, "v33 Table 2 title bold sensitivity")
ck("Panel B uses the full valid sample of 28 countries." not in text, "v30 old Table 2 note clause removed")

# v33 P1-1: qualification sentence moved before the S17 pointer; old five-category detail removed
_pq = text.find("Because the country median and the EU27 count-weighted aggregate are different summary quantities")
_pp = text.find("Panels B (non-fatal, D_GE4) and C (fatal, FAT) each list all 13 categories")
ck(0 < _pp < _pq, f"v34 3.2 Panel mapping before qualification order {_pp} {_pq}")
ck(text.count("Because the country median and the EU27 count-weighted aggregate are different summary quantities") == 1, "v34 qualification sentence once")
ck(text.count("no formal country-level benchmark test was performed and no p value, significance or equivalence statement follows.") == 1, "v34 qualification clause once")
ck("descriptive only; no formal country-level benchmark test was performed and no p value, significance or equivalence statement follows." in text, "v34 qualification clause intact")

# v0.30 integrity anchors
ck(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "v30 six tables")
ck(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "v30 five figure legends")
ck(len(ab.split()) == 198, f"v31 abstract words {len(ab.split())}")
ck("v0.34 snapshot of this manuscript." in text, "v33 repository snapshot")



# ================= 2p. v0.31 additions (Gate B v0.30 Minor revision) =================
import csv as _csv31
# P1-1: Table S19 single machine-readable sample membership file
s19csv = S3 / "Table_S19_sample_membership_country_year.csv"
s19md = S3 / "Eurostat_WorkEnv_Supplementary_Table_S19.md"
ck(s19csv.exists() and s19md.exists(), "v31 S19 files exist")
m19 = list(_csv31.DictReader(io.open(s19csv, encoding="utf-8")))
ck(len(m19) == 341 and len(m19[0]) == 11, f"v31 S19 shape {len(m19)}x{len(m19[0])}")
ck(list(m19[0].keys()) == ["geo", "country", "year", "full_valid_dge4", "full_valid_fat", "restricted_main_dge4",
                           "restricted_main_fat", "complete_pair", "fixed_panel_25", "restricted_change_panel_dge4",
                           "restricted_change_panel_fat"], "v31 S19 columns")
m24 = [d for d in m19 if d["year"] == "2024"]
m14 = [d for d in m19 if d["year"] == "2014"]
ck(sum(d["full_valid_dge4"] == "1" for d in m24) == 28 and sum(d["full_valid_fat"] == "1" for d in m24) == 28, "v31 S19 2024 valid 28")
ck(sum(d["restricted_main_dge4"] == "1" for d in m24) == 25, "v31 S19 2024 restricted D_GE4 25")
ck(sum(d["restricted_main_fat"] == "1" for d in m24) == 17, "v31 S19 2024 restricted FAT 17")
ck(sum(d["complete_pair"] == "1" for d in m24) == 15, "v31 S19 2024 complete pairs 15")
ck(sum(d["full_valid_dge4"] == "1" for d in m14) == 26, "v31 S19 2014 valid 26")
ck(sum(d["restricted_main_dge4"] == "1" for d in m14) == 23, "v31 S19 2014 restricted D_GE4 23")
ck(sum(d["restricted_main_fat"] == "1" for d in m14) == 17, "v31 S19 2014 restricted FAT 17")
ck(sum(d["complete_pair"] == "1" for d in m14) == 17, "v31 S19 2014 complete pairs 17")
ck(len({d["geo"] for d in m19 if d["fixed_panel_25"] == "1"}) == 25, "v31 S19 fixed panel 25")
ck(len({d["geo"] for d in m19 if d["restricted_change_panel_dge4"] == "1"}) == 22, "v31 S19 change panel D_GE4 22")
ck(len({d["geo"] for d in m19 if d["restricted_change_panel_fat"] == "1"}) == 13, "v31 S19 change panel FAT 13")
ck(all(int(d["complete_pair"]) == (int(d["restricted_main_dge4"]) and int(d["restricted_main_fat"])) for d in m19),
   "v31 S19 complete_pair equals both restricted flags")
s1_by = {}
for r in _csv31.DictReader(io.open(S3 / "Table_S1_country_year_full.csv", encoding="utf-8-sig")):
    s1_by[(r["geo"], r["year"])] = r
ck(len(s1_by) == 341, "v31 S1 lookup 341")
ck(all(d["full_valid_dge4"] == s1_by[(d["geo"], d["year"])]["valid_ge4"] and
       d["full_valid_fat"] == s1_by[(d["geo"], d["year"])]["valid_fat"] and
       d["restricted_main_dge4"] == s1_by[(d["geo"], d["year"])]["clean_ge4"] and
       d["restricted_main_fat"] == s1_by[(d["geo"], d["year"])]["clean_fat"] and
       d["complete_pair"] == s1_by[(d["geo"], d["year"])]["complete_pair"] for d in m19), "v31 S19 flags equal Table S1")
s19t = io.open(s19md, encoding="utf-8").read()
for s_ in ["Table_S19_sample_membership_country_year.csv", "**Panel A. Sample sizes by year", "**Panel B. Totals",
           "**Panel C. Country panels", "| 2024 | 28 | 25 | 28 | 17 | 15 |", "| 2014 | 26 | 23 | 26 | 17 | 17 |"]:
    ck(s_ in s19t, f"v31 S19 md contains {s_[:40]}")
ck("A single machine-readable country-year membership table listing the full valid, restricted main-sample and complete-pair "
   "inclusions, together with the two restricted change-panel flags, is provided as Table S19 "
   "(Table_S19_sample_membership_country_year.csv)." in text, "v31 2.2 Table S19 citation")
ck("The country-year inclusion flags for the full valid sample, the restricted main sample, the complete pairs and the 2014 to "
   "2024 restricted change panels are listed in Table S19." in text, "v31 3.1 Table S19 citation")
ck("The country-year membership flags for the full valid, restricted main-sample and complete-pair samples are listed in Table S19."
   in text, "v31 Table 1 note Table S19 pointer")
ck("Table S19 in Eurostat_WorkEnv_Supplementary_Table_S19.md and its CSV version Table_S19_sample_membership_country_year.csv" in text,
   "v31 Data availability S19 entry")
ck("Table S19 is provided as the machine-readable UTF-8 CSV file Table_S19_sample_membership_country_year.csv." in text,
   "v31 Data availability S19 CSV sentence")
ck("Supplementary material comprises ten data and table file groups" in text, "v31 ten supplementary groups")
ck("(including Supplementary Tables S11 to S19)" in text, "v31 availability S11 to S19")

# P1-2: includes-zero lists compressed
ck("Panels B (non-fatal, D_GE4) and C (fatal, FAT) each list all 13 categories with the 2024 country median, its bootstrap 95% interval, "
   "the 2024 EU27 aggregate, the point difference, the shifted 95% interval and an includes-zero indicator" in text, "v34 3.2 S17 Panel B/C mapping")
ck("included zero for 5 non-fatal categories" not in text, "v31 3.2 includes-zero counts removed")
ck("excluded zero for the remaining 8 non-fatal categories" not in text, "v31 3.2 excludes-zero lists removed")
ck("**Panel B. Non-fatal accidents (D_GE4)" in s17 and "**Panel C. Fatal accidents (FAT)" in s17 and s17.count("| Includes zero |") == 2, "v31 S17 panels B and C include-zero column")

# P1-3: share definition in abstract and Section 3.2 first paragraph
ck("Shares are percentages of classified accidents, not population or employment risks." in ab, "v31 abstract share definition")
ck("Table 2 shows the 2024 cross-section for the restricted main sample. All shares are classified-category shares, that is, "
   "percentages of the accidents classified within the 13 working-environment categories, and not population- or "
   "employment-based risk percentages." in text, "v31 3.2 share definition")

# P2-1: 3.7 RE logit triple compressed and de-duplicated from Limitations
sec37 = text.split("### 3.7 ")[1].split("## 4.")[0]
ck("Pooled random-effects logit shares of the 2024 fatal composition in the 17-country main sample were 28.86% for public "
   "areas, 20.12% for construction sites and 22.83% for industrial premises;" in sec37, "v31 3.7 compressed triple kept in Results")
ck("against country medians of 29.63%, 17.72% and 22.50%" not in text, "v31 3.7 comparison removed")
ck("22.83% for industrial premises; further pooled estimates and diagnostics are reported in Supplementary Table S15." in sec37,
   "v31 3.7 S15 pointer")
ck(len(sec37) < 2000, f"v31 3.7 section compressed length {len(sec37)}")
ck(text.count("28.86% for public areas") == 1, f"v31 RE logit triple once in main text count={text.count('28.86% for public areas')}")
ck("close to the country medians (Supplementary Table S15)" in text, "v31 Limitations RE logit pointer to S15")
ck("close to the country medians, while the rarest categories" not in text, "v31 Limitations duplicate triple removed")

# P2-2: Table 4 note contributing countries
ck("Count-weighted values are means with the fatal total as weight across the 28 contributing countries in 2024 and 26 in 2014." in text,
   "v31 Table 4 contributing countries note")
ck("(28 pairs in 2024 and 26 in 2014)" not in text, "v31 old Table 4 pairs note removed")
ck("| 2024 count-weighted mean | 28 | +17.34 | +8.30 | −12.90 | — |" in text, "v31 Table 4 2024 count-weighted row kept")

# P2-3: Table 1 full valid sample labels
ck("| No-information share, full valid sample, D_GE4 median (Q3); country-years > 20% | 0.72% (4.54%); 10.74% |" in text,
   "v31 Table 1 D_GE4 label")
ck("| No-information share, full valid sample, FAT median (Q3); maximum; country-years > 20% | 0.00% (9.25%); 87.88%; 17.79% |" in text,
   "v31 Table 1 FAT label")
ck("| No-information share, D_GE4 median (Q3); country-years > 20%" not in text, "v31 old D_GE4 label removed")
ck("| No-information share, FAT median (Q3); maximum; country-years > 20%" not in text, "v31 old FAT label removed")
ck("The two no-information share rows summarise the full valid sample. The 2024 restricted main-sample country medians are 0.32% for "
   "D_GE4 and 0.00% for FAT (Section 3.2 and Supplementary Table S17 Panel E)." in text, "v31 Table 1 note full valid sample")

# P2-4: classified-category shares wording
ck("### Table 2. Working-environment classified-category shares in 2024 (13-category sum denominator); Panel A: restricted main "
   "sample; Panel B: **full valid sample sensitivity analysis**" in text, "v33 Table 2 title bold sensitivity and classified-category shares")
ck("**Figure 2.** Working-environment classified-category shares in 2024" in text, "v31 Figure 2 legend classified-category shares")
ck("Median classified-category shares, as percentages of the 13-category sum" in text, "v31 Figure 2 median wording")
ck("**Figure 4.** Within-country-year difference between FAT and D_GE4 classified-category shares (percentage points):" in text,
   "v31 Figure 4 legend classified-category shares")
ck("### Table 2. Working-environment composition in 2024" not in text, "v31 old Table 2 title removed")

# v0.31 integrity anchors
ck(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "v31 six tables")
ck(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "v31 five figure legends")
ck(len(ab.split()) == 198, f"v31 abstract words {len(ab.split())}")
ck("The analysis files in the repository correspond to the v0.34 snapshot of this manuscript." in text, "v33 repository snapshot")
ck("DRAFT v0.34" in text.split("\n")[0], "v33 header")


# ================= 2q. v0.32 additions (Gate B v0.31 Minor revision: P2-1 to P2-3) =================
# P2-1: Discussion 31 countries -> 29 countries with valid data
ck("and 29 countries with valid data within one harmonised framework" in text, "v32 P2-1 29 countries with valid data")
ck("and 31 countries within one harmonised framework" not in text, "v32 P2-1 old 31 countries sentence removed")
ck(text.count("31 countries") == 6, f"v32 P2-1 31 countries remains only in dataset descriptions count={text.count('31 countries')}")
ck("29 European countries with valid data" in text, "v32 P2-1 Discussion 29 countries anchor")

# P2-2: same-set and rank correlation details moved to S17
ck("0.9835" not in text and "0.9665" not in text, "v32 P2-2 rank correlations moved out of main text")
for v_ in ("38.05", "17.26", "12.63", "12.10", "6.79", "27.36", "23.71", "18.64", "11.57", "8.72"):
    ck(v_ not in text, f"v32 P2-2 same-set value {v_} moved out of main text")
ck("and each panel provides the Spearman rank correlation and the agreement in the five leading categories and their order." in text, "v34 P2-2 S17 Panel B/C mapping")
ck("is reported in Supplementary Table S17 Panel D;" in text, "v32 P2-2 S17 Panel D pointer")
ck("Spearman rank correlation between the 2024 country medians and the 2024 EU27 aggregate was 0.9835." in s17, "v32 S17 retains D_GE4 spearman")
ck("Spearman rank correlation between the 2024 country medians and the 2024 EU27 aggregate was 0.9665." in s17, "v32 S17 retains FAT spearman")
ck("**Panel D. Same restricted country set count-weighted aggregate versus 2024 EU27 aggregate (%)**" in s17, "v32 S17 Panel D present")

# P2-3: Table S19 Panel D column definitions mapped to Section 2.2
s19 = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S19.md", encoding="utf-8").read()
ck("**Panel D. Column definitions and correspondence with Section 2.2**" in s19, "v32 S19 Panel D title")
for col_ in ("geo", "country", "year", "full_valid_dge4", "full_valid_fat", "restricted_main_dge4", "restricted_main_fat",
             "complete_pair", "fixed_panel_25", "restricted_change_panel_dge4", "restricted_change_panel_fat"):
    ck(f"| {col_} |" in s19, f"v32 S19 Panel D row {col_}")
ck("restricted complete-report paired panel (D_GE4)" in s19 and "restricted complete-report paired panel (FAT)" in s19, "v32 S19 Section 2.2 panel terms")
ck("make_supp_s19_v032.py" in s19, "v32 S19 derivation script v032")
ck("Table_S19_sample_membership_country_year.csv" in s19 and "**Panel C. Country panels**" in s19, "v32 S19 panels A-C retained")

# v0.32 integrity anchors
ck(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "v32 six tables")
ck(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "v32 five figure legends")
ck(len(ab.split()) == 198, f"v32 abstract words {len(ab.split())}")
ck(text.count("\n") + 1 == 459, f"v34 lines {text.count(chr(10)) + 1}")



# ================= 2r. v0.33 additions (Gate B v0.32 Minor revision: P1-1 to P1-3, P2-1, P2-2) =================
# P1-1: five-category EU27 contrasts compressed to S17 pointer
_s32 = text.split("### 3.2 ")[1].split("### 3.3 ")[0]
for _old in ("36.38%", "2.69 points higher", "−4.96 to 6.18", "29.20%", "0.43 points higher", "−6.24 to −2.62",
             "For the five categories with the largest non-fatal shares in the restricted main sample",
             "For the five categories with the largest fatal shares"):
    ck(_old not in _s32, f"v34 P1-1 old benchmark content removed from 3.2: {_old}")
ck("36.38%" in text and "29.20%" in text, "v34 P2-3 same-denominator EU27 values present in Discussion")
for _v in ("36.38", "2.69", "−4.96", "6.18", "29.20", "0.43", "−4.80", "3.30"):
    ck(_v in s17, f"v33 P1-1 S17 retains {_v}")
ck("Panels B (non-fatal, D_GE4) and C (fatal, FAT) each list all 13 categories with the 2024 country median" in text,
   "v34 P1-1 S17 panel mapping sentence")

# P1-2: clear full-valid-sample labels in Section 3.6
ck("The count-weighted contributing-country aggregate of the full valid sample for 2024" in text,
   "v33 P1-2 full-valid-sample aggregate label")
ck("against full-valid-sample country medians (n = 28) of 37.95%, 19.28%, 13.83% and 9.82%" in text,
   "v33 P1-2 D_GE4 full-valid-sample medians")
ck("against full-valid-sample country medians (n = 28) of 27.14%, 21.52% and 21.49%" in text,
   "v33 P1-2 FAT full-valid-sample medians")
ck("The primary restricted main-sample country medians (25 countries for D_GE4 and 17 for FAT) are reported in Section 3.2 and Table 2 Panel A." in text,
   "v33 P1-2 restricted main-sample pointer")

# P1-3: explicit primary/secondary/exploratory statement in Results and Discussion
ck("Throughout the results, P1 to P3 were the primary paired outcomes, S1 to S3 were the secondary outcomes and all other category-level tests were exploratory, with Benjamini–Hochberg q values calculated within the 13 categories (Section 2.3)." in text,
   "v33 P1-3 Results statement")
ck("Consistent with Section 2.3, primary inference was confined to P1 to P3, S1 to S3 were secondary outcomes and all remaining category-level tests were exploratory." in text,
   "v33 P1-3 Discussion restatement")
ck(text.count("exploratory") >= 3, f"v34 P1-3 exploratory occurrences {text.count('exploratory')}")

# P2-1: Table 4 threshold row labels and note
ck("2024 FAT ≥ 20 (reported fatal total)" not in text and "2014 FAT ≥ 20 (reported fatal total)" not in text,
   "v33 P2-1 old threshold row labels removed")
ck("| 2024 reported fatal total ≥ 20 (Table 3 B1 uses the 13-category fatal sum ≥ 20) | 22 | +15.07 | +9.60 | −16.70 |" in text,
   "v33 P2-1 2024 reported fatal total row")
ck("| 2014 reported fatal total ≥ 20 (Table 3 B1 uses the 13-category fatal sum ≥ 20) | 22 | +17.36 | +8.22 | −18.63 |" in text,
   "v33 P2-1 2014 reported fatal total row")
ck("The reported-fatal-total ≥ 20 rows apply the threshold to the reported fatal total (TOTAL, all reported fatal accidents; 22 pairs);" in text,
   "v34 P2-2 Table 4 note label")

# P2-2: bold sensitivity labels
ck("Panel B: **full valid sample sensitivity analysis**" in text, "v33 P2-2 Table 2 title bold sensitivity")
ck("**Figure 2.** Working-environment classified-category shares in 2024 (**full valid sample, sensitivity**; 28 countries; 13-category sum denominator)." in text,
   "v33 P2-2 Figure 2 legend bold sensitivity")
ck("**Figure 2.** Working-environment classified-category shares in 2024 (full valid sample, sensitivity;" not in text,
   "v33 P2-2 old unbolded Figure 2 sensitivity removed")

# v0.33 integrity anchors
ck(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "v33 six tables")
ck(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "v33 five figure legends")
ck(len(ab.split()) == 198, f"v33 abstract words {len(ab.split())}")
ck(text.count("\n") + 1 == 459, f"v34 lines {text.count(chr(10)) + 1}")



# ================= 2s. v0.34 additions (Gate B v0.33 Minor revision: P1-1 to P1-3, P2-1 to P2-3) =================
# P1-1 + P2-1: one precise Panel A/B/C mapping; repeated Panels B and C pointers gone; benchmark paragraph compressed
ck("Supplementary Table S17 Panels B and C" not in text, "v34 old repeated S17 Panels B and C pointer removed")
ck(text.count("Panels B (non-fatal, D_GE4) and C (fatal, FAT)") == 1, f"v34 Panel B/C mapping once count={text.count('Panels B (non-fatal, D_GE4) and C (fatal, FAT)')}")
ck("Supplementary Table S17 reports the EU27 aggregate for all 13 categories in Panel A." in text, "v34 Panel A mapping")
_bench = [p for p in text.split("\n\n") if p.startswith("As a descriptive benchmark")][0]
ck(len(_bench.split()) < 400, f"v34 benchmark paragraph words {len(_bench.split())}")

# P1-2: primary estimates before sensitivity estimates in Results
i_main_fat = text.index("For fatal accidents in the restricted main sample of 17 countries")
i_main_fat_range = text.index("Among the 17 countries in the 2024 restricted main FAT sample")
i_sens32 = text.index("Sensitivity analyses for the 2024 composition use the full valid sample and the reported-total denominator.")
i_bench = text.index("As a descriptive benchmark, the 2024 country medians in the restricted main sample")
ck(i_main_fat < i_main_fat_range < i_sens32 < i_bench, "v34 3.2 main -> main ranges -> sensitivity -> benchmark order")
ck(text.index("Country-specific D_GE4 shares in the full valid sample") > i_sens32, "v34 3.2 full valid country ranges inside sensitivity paragraph")
ck(text.index("With the official reported total as denominator in 2024") > i_sens32, "v34 3.2 reported-total inside sensitivity paragraph")
i_p1 = text.index("For the primary outcome P1, the FAT minus D_GE4 difference in the share of public areas was +15.50 percentage points")
i_prim2 = text.index("In the primary paired sample, the FAT share was also higher for agricultural areas")
i_main2014 = text.index("The 2014 complete-pair comparison (17 pairs) showed the same direction")
i_sens109 = text.index("Sensitivity estimators for the 2024 paired contrast were the full valid sample (estimator A)")
i_sens2014 = text.index("Sensitivity analyses using the full valid samples gave results in the same direction.")
i_re_or = text.index("Random-effects odds ratios are a sensitivity analysis of the paired contrast.")
ck(i_p1 < i_prim2 < i_main2014 < i_sens109 < i_sens2014 < i_re_or, "v34 3.4 primary 2024/2014 -> sensitivity 2024/2014 -> RE OR order")
ck("Sensitivity analyses for paired differences and changes are reported separately. The paired differences remained in the same direction across sensitivity analyses (Table 4)." in text, "v34 3.5 sensitivity paragraph lead")
ck("### 3.6 Sensitivity analysis: count-weighted contributing-country aggregates and dispersion around them" in text, "v34 3.6 sensitivity heading")
ck("### 3.7 Sensitivity analysis: small fatal counts and complete-report subsets" in text, "v34 3.7 sensitivity heading")

# P1-3: Figure 4 legend marks sensitivity and points to the primary 15 complete pairs in Table 3
ck("**Figure 4.** Within-country-year difference between FAT and D_GE4 classified-category shares (percentage points): 2024 (28 valid pairs, **sensitivity**) and the pooled full valid sample (298 pairs, 29 countries)." in text, "v34 Figure 4 legend sensitivity marked")
ck("The primary paired estimates (15 complete pairs in 2024) are reported in Table 3." in text, "v34 Figure 4 Table 3 primary pointer")
ck("2024 (28 valid pairs, sensitivity)" not in text, "v34 old Figure 4 sensitivity wording removed")

# P2-2: Table 4 note names TOTAL vs SUM13 threshold denominators
ck("(TOTAL, all reported fatal accidents; 22 pairs)" in text, "v34 Table 4 TOTAL threshold denominator")
ck("(SUM13, fatal accidents with a classified working environment; 20 pairs)" in text, "v34 Table 4 SUM13 threshold denominator")

# P2-3: Discussion same-denominator EU27 values verified against the benchmark JSON and S17
_disc = text.split("## 4. Discussion")[1].split("### Limitations")[0]
ck("On the same 13-category sum denominator as the country medians, the 2024 EU27 aggregate shares were" in _disc, "v34 P2-3 Discussion same-denominator EU27 sentence")
ck("(Supplementary Table S17 Panel A); these same-denominator EU27 values are the reference values for the comparison in Section 3.2." in _disc, "v34 P2-3 Discussion S17 Panel A pointer")
for _sev, _cats in (("D_GE4", ["IND", "SERV", "PUB", "CON"]), ("FAT", ["PUB", "IND", "CON", "AGR"])):
    _e = BE["eu27"][f"2024|{_sev}"]
    for _c in _cats:
        ck(f"{_e['share_sum13_pct_2dp'][_c]:.2f}%" in _disc, f"v34 P2-3 Discussion EU27 value {_sev} {_c}")
        ck(f"{_e['share_sum13_pct_2dp'][_c]:.2f}" in s17, f"v34 P2-3 S17 retains EU27 value {_sev} {_c}")

# v0.34 integrity anchors
ck(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "v34 six tables")
ck(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "v34 five figure legends")
ck(len(ab.split()) == 198, f"v34 abstract words {len(ab.split())}")
ck(text.count("\n") + 1 == 459, f"v34 lines {text.count(chr(10)) + 1}")


print(json.dumps({"passes": passes, "fails": len(fails), "fail_list": fails}, ensure_ascii=False, indent=1))
if fails:
    raise SystemExit(1)

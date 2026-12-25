# -*- coding: utf-8 -*-
"""Numeric traceability check for Manuscript_draft_v0.22.md against
results_main_restricted_v09.json, results_main_exact_perm_v017.json,
results_threshold_sensitivity_v017.json, results_stage2.json,
results_benchmark_all13_v022.json, the Supplementary Tables S11-S13 file,
Supplementary Table S14 and the Figure 5 v0.18 caption."""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
text = io.open(S3 / "Manuscript_draft_v0.22.md", encoding="utf-8").read()
supp = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md", encoding="utf-8").read()
s14 = io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S14.md", encoding="utf-8").read()
cap = io.open(S3 / "figures" / "Figure5_caption.md", encoding="utf-8").read().strip()
R = json.load(open(S2 / "results_main_restricted_v09.json", encoding="utf-8"))
P = json.load(open(S2 / "results_main_exact_perm_v017.json", encoding="utf-8"))
T = json.load(open(S2 / "results_threshold_sensitivity_v017.json", encoding="utf-8"))
S2R = json.load(open(S2 / "results_stage2.json", encoding="utf-8"))
B = json.load(open(S2 / "results_benchmark_all13_v022.json", encoding="utf-8"))
fails, passes = [], 0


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
for s in ["29 countries with valid data", "25 countries", "17 for fatal", "15 complete pairs",
          "39.07%", "19.35%", "13.21%", "9.81%", "29.63%", "22.50%", "17.72%",
          "15.50 points", "10.40 in construction", "19.33 lower", "13.95", "10.86", "16.70"]:
    ck(s in ab, f"abstract missing {s}")

# 2. title / heading
ck("29 European countries with valid data" in text.split("\n")[2], "title 29")
ck("DRAFT v0.22" in text.split("\n")[0], "header v0.22")
ck("DRAFT v0.17" not in text and "DRAFT v0.18" not in text and "DRAFT v0.19" not in text and "DRAFT v0.20" not in text and "DRAFT v0.21" not in text, "no stale marker")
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
ck("(including Supplementary Tables S11 to S13 and Table S14)" in text, "v17/v22 data availability")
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
ck("Supplementary material comprises four data and table file groups" in text, "v19/v20 supplementary guide head")
ck("Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md, Tables S11 to S13 in Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md, Table S14 in Eurostat_WorkEnv_Supplementary_Table_S14.md, Table S10 in Table_S10_country_level_all13_2024.md and its csv version, and Table S1 with its codebook in Eurostat_WorkEnv_Table_S1.docx and .pdf and Table_S1_codebook.md." in text, "v19/v22 supplementary guide list")

# 2f. v0.20 additions retained
ck("Between 2014 and 2024 no change in composition was detected." in text, "v20 change wording")
ck("The 2014 to 2024 change in composition was small." not in text, "v20 old change wording absent")
ck("could each produce a change of the observed magnitude." in text, "v20 shift wording")
ck("could each produce a shift of this size" not in text, "v20 old shift wording absent")
ck("Note. Table 6 reports the three focus working-environment categories (public areas, construction sites and industrial premises) for all 28 countries in the full valid sample; the remaining ten categories for all 28 countries are reported in Supplementary Table S10, and the eight leading categories (the eight highest 2024 median shares in the full valid sample, taking the larger of the D_GE4 and FAT medians and excluding NINFO and TOTAL: IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT; including these three) in Supplementary Table S13." in text, "v22 Table 6 note rule")
ck("The analysis files in the repository correspond to the v0.22 snapshot of this manuscript." in text, "v22 repo snapshot sentence")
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


print(json.dumps({"passes": passes, "fails": len(fails), "fail_list": fails}, ensure_ascii=False, indent=1))
if fails:
    raise SystemExit(1)

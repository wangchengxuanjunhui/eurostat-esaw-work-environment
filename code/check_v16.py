# -*- coding: utf-8 -*-
"""Numeric traceability check for Manuscript_draft_v0.16.md against
results_main_restricted_v09.json, results_main_exact_perm_v016.json and
results_stage2.json pooled values."""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
text = io.open(S3 / "Manuscript_draft_v0.16.md", encoding="utf-8").read()
R = json.load(open(S2 / "results_main_restricted_v09.json", encoding="utf-8"))
P = json.load(open(S2 / "results_main_exact_perm_v016.json", encoding="utf-8"))
S2R = json.load(open(S2 / "results_stage2.json", encoding="utf-8"))
fails, passes = [], 0


def ck(cond, msg):
    global passes
    if cond:
        passes += 1
    else:
        fails.append(msg)


def rowsof(block):
    return [l for l in block.split("\n") if l.startswith("| ") and not l.startswith("|---")]


# 1. abstract
ab = re.search(r"## Abstract\s*\n(.+?)\n\n\*\*Key words", text, re.S).group(1).strip()
ck(len(ab.split()) <= 200, f"abstract words {len(ab.split())}")
for s in ["29 countries with valid data", "25 countries", "17 for fatal", "15 complete pairs",
          "39.07%", "19.35%", "13.21%", "9.81%", "29.63%", "22.50%", "17.72%",
          "15.50 points", "10.40 in construction", "19.33 lower", "13.95", "10.86", "16.70"]:
    ck(s in ab, f"abstract missing {s}")

# 2. title / heading
ck("29 European countries with valid data" in text.split("\n")[2], "title 29")
ck("DRAFT v0.16" in text.split("\n")[0], "header v0.16")
ck("in 31 European countries" not in text, "no 31 European countries")
ck(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 7, "7 tables")
ck(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 legends")
ck("Figure legends" in text and "## DECLARATIONS" in text, "sections")

# 2b. P0 / P1 / P2 text fixes
ck("Among the 17 countries in the 2024 restricted main FAT sample" in text, "p0-1 new sentence")
ck("Among the FAT main-sample countries" not in text, "p0-1 old sentence absent")
ck("2014 main sample of 26 countries" not in text, "p0-2 old sentence absent")
ck("In the 2014 restricted main sample, the median D_GE4 shares in 23 countries were 39.63%" in text, "p0-2 2014 main values")
ck("the median FAT shares in 17 countries were 31.71%" in text, "p0-2 2014 FAT main values")
ck("Table S5 shows the pooled composition of the full valid sample over 2014–2024." in text, "p0-2 Table S5 label")
ck("pooled main-sample" not in text, "p0-2 pooled main-sample absent")
ck("and 23 non-fatal and 17 fatal countries in the 2014 main sample (26 valid countries for each severity in the 2014 full valid sample)." in text, "p0-2 limitation label")
ck("1.000004" not in text, "rounding removed")
ck("1.00 for D_GE4 in the United Kingdom in 2016" in text, "rounding text")
ck("a paired sign-flip permutation test (20,000 permutations, or exact enumeration of all sign assignments for the complete-pair main samples in Table 3)" in text, "methods perm sentence")
for s in ["public areas ranged from 12.00% in the Netherlands to 45.45% in Norway and Slovakia",
          "industrial premises from 0.00% in Norway to 51.61% in Lithuania",
          "construction sites from 8.00% in Latvia and the Netherlands to 33.33% in Greece",
          "agricultural areas from 0.00% in the Netherlands to 48.54% in Austria",
          "commercial services and office areas from 0.00% in Lithuania to 20.67% in France"]:
    ck(s in text, f"p0-1 range missing {s}")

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
        # exact sign-flip permutation p
        exp_perm = P[yr][cat]["p_signflip_exact"]
        ck(abs(float(permcell) - exp_perm) < 1e-4, f"t3 perm {cat} {yr} {permcell} vs {exp_perm}")
    # pooled full valid column (restored in v0.16)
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
          "+13.95 (10.69–17.61)", "+15.07 (12.37–19.33)", "+9.60 (5.26–15.09)", "\u221218.03 (\u221222.12 to \u22129.73)",
          "The reported-total subset (reported fatal total ≥ 20, 22 pairs), Dirichlet-shrunk median and random-effects pooled sensitivity estimators are reported in Table S4."]:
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

# 8. table 5-7 labels
ck("Table 5. Count-weighted contributing-country aggregate shares" in text and "full valid sample, sensitivity" in text.split("### Table 5.")[1][:200], "t5 label")
ck("### Table 6. Country-level 2024 shares" in text and "full valid sample, sensitivity; 28 countries" in text.split("### Table 6.")[1][:220], "t6 label")
ck("### Table 7. Country-level 2024 shares" in text and "full valid sample, sensitivity; 28 countries" in text.split("### Table 7.")[1][:240], "t7 label")

# 9. no placeholders
ck("[To be completed]" not in text and "[To be confirmed]" not in text, "placeholders")
# 10. citations 1..21? (Harvard author-date: just check reference count)
refs = text.split("## References")[1].split("## Tables")[0]
ck(refs.count("\n") >= 20, "reference block")

print(json.dumps({"passes": passes, "fails": len(fails), "fail_list": fails}, ensure_ascii=False, indent=1))
if fails:
    raise SystemExit(1)

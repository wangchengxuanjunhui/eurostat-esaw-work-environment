# -*- coding: utf-8 -*-
"""Gate checks for Manuscript_draft_v0.4.md (round-010 candidate 1, Safety Science format)."""
import io, json, re, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
MD = BASE / "Manuscript_draft_v0.4.md"
S2 = BASE.parent / "阶段2-Eurostat作业环境"
RES = S2 / "results_stage2.json"
DISP = S2 / "results_dispersion_v03.json"
SMALL = S2 / "results_smallcount_v04.json"
REP = S2 / "results_repeated_v05.json"
CR = S2 / "results_complete_reporting_v06.json"

raw = io.open(MD, encoding="utf-8").read()
text = raw.replace("\u2212", "-").replace("\u2013", "-")
res = json.load(open(RES, encoding="utf-8"))
disp = json.load(open(DISP, encoding="utf-8"))
small = json.load(open(SMALL, encoding="utf-8"))
rep = json.load(open(REP, encoding="utf-8"))
cr = json.load(open(CR, encoding="utf-8"))

fail = 0


def check(name, cond, detail=""):
    global fail
    if not cond:
        fail += 1
    print(("PASS " if cond else "FAIL ") + name + (" | " + detail if detail else ""))


def pct(x):
    return f"{float(x)*100:.2f}"


def has(s):
    return s in text


# 1. Abstract
m = re.search(r"## Abstract\s*\n(.+?)\n\n\*\*Key words", raw, re.S)
abstract = m.group(1).strip() if m else ""
nwords = len(abstract.split())
check("abstract present", bool(abstract))
check("abstract <= 200 words", nwords <= 200, f"{nwords} words")
check("abstract 199 words (unchanged from v0.3)", nwords == 199, str(nwords))

# 2. References: alphabetical, 21 entries, 3 Safety Science self-citations
body, refs = raw.split("## References", 1)
refs_block = refs.split("## Tables", 1)[0]
entries = [e.strip() for e in re.split(r"\n\n+", refs_block.strip()) if e.strip() and e.strip() != "---" and not re.fullmatch(r"-+", e.strip())]
check("21 reference entries", len(entries) == 21, str(len(entries)))
first_authors = [e.split(",")[0].strip() for e in entries]
import unicodedata


def _key(s):
    s = s.replace("ı", "i").replace("đ", "d")
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


check("references alphabetical by first author", first_authors == sorted(first_authors, key=_key), str(first_authors))
ss = [e for e in entries if "Safety Science" in e]
check("3 Safety Science self-citations", len(ss) == 3, str([e[:40] for e in ss]))
check("self-cites are Molinero-Ruiz/Salguero-Caparros/Salminen",
      all(k in refs_block for k in ["Molinero-Ruiz", "Salguero-Caparrós", "Salminen"]))

# 3. Every reference is cited in text
surname_map = {
    "Allman": "Allman et al.",
    "Castaldo": "Castaldo et al.",
    "Çınar": "Çınar and Şensöğüt",
    "Coelho": "Coelho",
    "European Commission": "European Commission, Eurostat",
    "Eurostat": "Eurostat",
    "Fuentes-Bargues": "Fuentes-Bargues et al.",
    "Gústafsson": "Gústafsson and Tómasson",
    "Heimonen": "Heimonen et al.",
    "Kreshpaj": "Kreshpaj et al.",
    "Lind": "Lind",
    "Molinero-Ruiz": "Molinero-Ruiz et al.",
    "Purola": "Purola et al.",
    "Rađenović": "Rađenović",
    "Rafindadi": "Rafindadi et al.",
    "Salguero-Caparrós": "Salguero-Caparrós et al.",
    "Salminen": "Salminen et al.",
    "Takala": "Takala et al.",
    "von Elm": "von Elm et al.",
}
for k, pat in surname_map.items():
    check(f"reference cited: {k}", pat in body)

# 4. Headline numbers against results_stage2.json
c24 = res["composition_2024"]["SUM13"]["D_GE4"]
f24 = res["composition_2024"]["SUM13"]["FAT"]
for cat, val in [("IND", "37.95"), ("SERV", "19.28"), ("PUB", "13.83"), ("CON", "9.82"), ("HLTH", "5.83"), ("AGR", "3.13")]:
    check(f"D_GE4 2024 {cat} median {val}", pct(c24[cat]["median"]) == val and has(val))
for cat, val in [("PUB", "27.14"), ("IND", "21.52"), ("CON", "21.49"), ("AGR", "9.09"), ("SERV", "3.90")]:
    check(f"FAT 2024 {cat} median {val}", pct(f24[cat]["median"]) == val and has(val))

# 5. Paired differences 2024
d24 = res["diff_fat_minus_ge4"]["2024"]
for cat, val in [("PUB", "+13.95"), ("CON", "+10.86"), ("IND", "-16.70"), ("AGR", "+4.81"), ("SERV", "-14.25"), ("HLTH", "-5.69")]:
    check(f"2024 FAT-D_GE4 {cat} {val}", f"{float(d24[cat]['median'])*100:+.2f}" == val and has(val))
check("2024 PUB CI 10.69-17.61", "10.69" in text and "17.61" in text)
check("2024 CON CI 5.28-15.56", "5.28" in text and "15.56" in text)
check("2024 IND CI -20.57 to -9.44", "-20.57" in text and "-9.44" in text)
check("2024 pair counts 24/4, 24/4, 2/25", "24/4" in text and "2/25" in text)

# 6. 2014 and pooled
d14 = res["diff_fat_minus_ge4"]["2014"]
dp = res["diff_fat_minus_ge4"]["pooled"]
for cat, val in [("PUB", "+17.60"), ("CON", "+8.22"), ("IND", "-19.81")]:
    check(f"2014 FAT-D_GE4 {cat} {val}", f"{float(d14[cat]['median'])*100:+.2f}" == val and has(val))
for cat, val in [("PUB", "+15.28"), ("CON", "+9.00"), ("IND", "-17.69")]:
    check(f"pooled FAT-D_GE4 {cat} {val}", f"{float(dp[cat]['median'])*100:+.2f}" == val and has(val))

# 7. Changes 2014-2024
ch = res["change_2014_2024"]
check("S2 D_GE4 IND -0.53", f"{float(ch['D_GE4']['IND']['median'])*100:+.2f}" == "-0.53" and has("-0.53"))
check("S3 FAT CON +1.50", f"{float(ch['FAT']['CON']['median'])*100:+.2f}" == "+1.50" and has("+1.50"))
check("D_GE4 HLTH +1.08", f"{float(ch['D_GE4']['HLTH']['median'])*100:+.2f}" == "+1.08" and has("+1.08"))

# 8. Sample flow & quality
by = res["sample_flow"]["by_year"]
check("valid totals 298/298", res["completeness"]["D_GE4"]["n_valid"] == 298 and res["completeness"]["FAT"]["n_valid"] == 298)
check("2024 main 28/28", by["2024"]["valid_ge4"] == 28 and by["2024"]["valid_fat"] == 28)
check("2014 main 26/26", by["2014"]["valid_ge4"] == 26 and by["2014"]["valid_fat"] == 26)
check("2024 clean 25/17/15", by["2024"]["clean_ge4"] == 25 and by["2024"]["clean_fat"] == 17 and by["2024"]["complete_pair"] == 15)
check("2014 clean 23/17/17", by["2014"]["clean_ge4"] == 23 and by["2014"]["clean_fat"] == 17 and by["2014"]["complete_pair"] == 17)
bflag = sum(v["pair"] for v in res["bflag_by_year"].values())
check("break flag pair total 36", bflag == 36, str(bflag))
check("2024 fat count median 42, min 4, max 830", res["fat_2024_counts"]["median"] == 42.0 and res["fat_2024_counts"]["min"] == 4.0 and res["fat_2024_counts"]["max"] == 830.0)
check("draft contains 42 (4; 830)", "42 (4; 830)" in text)
check("draft contains coverage 99.28", "99.28%" in text)
check("NINFO share 0.72% and 4.54%", "0.72%" in text and "4.54%" in text)
check("FAT 87.88% max", "87.88%" in text)
check("2024 NINFO country lists", "DK, FR, NO" in text and "DK, FI, HR, IE, IT" in text)

# 9. Sensitivity values
s = res["sensitivity"]
check("complete_pair 2024 PUB +15.50", f"{float(s['complete_pair']['2024']['PUB']['median'])*100:+.2f}" == "+15.50" and has("+15.50"))
check("complete_pair 2024 CON +10.40", f"{float(s['complete_pair']['2024']['CON']['median'])*100:+.2f}" == "+10.40" and has("+10.40"))
check("complete_pair 2024 IND -19.33", f"{float(s['complete_pair']['2024']['IND']['median'])*100:+.2f}" == "-19.33" and has("-19.33"))
check("fat_ge20 2024 PUB +15.07", f"{float(s['fat_ge20']['2024']['PUB']['median'])*100:+.2f}" == "+15.07" and has("+15.07"))
check("fat_ge20 2024 CON +9.60", f"{float(s['fat_ge20']['2024']['CON']['median'])*100:+.2f}" == "+9.60" and has("+9.60"))
check("total_diff_2024 PUB +13.25", f"{float(s['total_diff_2024']['PUB']['median'])*100:+.2f}" == "+13.25" and has("+13.25"))
check("2020 PUB +10.86", f"{float(s['year_2020']['PUB']['median'])*100:+.2f}" == "+10.86" and has("+10.86"))
check("count-weighted PUB +17.34", f"{float(s['count_weighted_2024']['PUB']['weighted_mean'])*100:+.2f}" == "+17.34" and has("+17.34"))
check("direction consistency 10/13 Spearman 0.962", s["direction_consistency_2014_2024"]["sign_agree_cats"] == 10 and round(s["direction_consistency_2014_2024"]["spearman"], 3) == 0.962 and "0.962" in text)
check("rank Spearman SUM13 vs TOTAL 1.000 and 0.988", round(res["rank_consistency"]["2024_D_GE4"]["spearman"], 3) == 1.0 and round(res["rank_consistency"]["2024_FAT"]["spearman"], 3) == 0.988 and "0.988" in text)
check("stability 0.978 both", round(res["stability_2014_2024"]["D_GE4"]["spearman"], 3) == 0.978 and round(res["stability_2014_2024"]["FAT"]["spearman"], 3) == 0.978 and "0.978" in text)

# 10. Draft markers and format checks
check("draft marker present", "DRAFT v0.4" in raw)
check("Safety Science format note present", "Safety Science" in raw)
check("declaration placeholders retained", "[To be completed" in raw)
check("10 tables present", len(re.findall(r"^### Table \d+\.", raw, re.M)) == 10, str(len(re.findall(r"^### Table \d+\.", raw, re.M))))
check("4 figure legends present", len(re.findall(r"^\*\*Figure \d+\.\*\*", raw, re.M)) == 4, str(len(re.findall(r"^\*\*Figure \d+\.\*\*", raw, re.M))))
check("no leftover TODO/TBD beyond author placeholders", "TODO" not in raw and "TBD" not in raw)

# 11. v0.3 P0-B / P2-C revision checks retained
check("v0.3: 'was not possible' removed", "was not possible" not in raw)
check("v0.3: NACE scope statement in Limitations", "do not adjust for national industry mix or employment structure" in raw)
check("v0.3: extraction restricted to nace_r2 = TOTAL stated", raw.count("nace_r2 = TOTAL") >= 3, str(raw.count("nace_r2 = TOTAL")))
check("v0.3: negative residual handling stated", "negative by construction" in raw)
check("Table S1 still cited 4 times in body", raw.count("Table S1") == 4, str(raw.count("Table S1")))

# 12. v0.4 P1-C dispersion
check("section 3.7 present", "### 3.7 Pooled paired differences accounting for repeated country-years" in raw)
check("section 3.8 present", "### 3.8 Small fatal counts and complete-report subsets" in raw)
d24f = disp["by_year"]["2024"]["FAT"]
d24g = disp["by_year"]["2024"]["D_GE4"]
check("v0.3 P1-C: FAT MAD 5.9/6.0/8.2", [f"{d24f[c]['mad']*100:.1f}" for c in ("PUB", "CON", "IND")] == ["5.9", "6.0", "8.2"] and all(x in text for x in ["5.9", "6.0", "8.2"]))
check("v0.3 P1-C: FAT meanAD 8.8/12.8/10.8", [f"{d24f[c]['mean_abs_deviation']*100:.1f}" for c in ("PUB", "CON", "IND")] == ["8.8", "12.8", "10.8"] and "12.8" in text and "10.8" in text)
check("v0.3 P1-C: D_GE4 MAD 3.4/4.9/8.6", [f"{d24g[c]['mad']*100:.1f}" for c in ("PUB", "CON", "IND")] == ["3.4", "4.9", "8.6"] and "4.9" in text and "8.6" in text)
check("v0.3 P1-C: above counts 11/16/10 of 28", [d24f[c]["n_above"] for c in ("PUB", "CON", "IND")] == [11, 16, 10] and "11 of 28" in text and "16 for construction sites" in text)
check("v0.3 P1-C: within 5pp 13/12/11", [d24f[c]["n_within_5pp"] for c in ("PUB", "CON", "IND")] == [13, 12, 11] and "13, 12 and 11 countries lay within 5 points" in text)
check("v0.3 P1-C: D_GE4 above 16/10/15", [d24g[c]["n_above"] for c in ("PUB", "CON", "IND")] == [16, 10, 15] and "16, 10 and 15 of 28" in text)

# 13. v0.4 P1-B repeated-observation models
for cat, beta, lo, hi in [("PUB", "+13.44", "+9.54", "+17.34"), ("CON", "+10.09", "+4.86", "+15.31"), ("IND", "-15.61", "-19.94", "-11.28")]:
    A = rep["by_category"][cat]["A_ols_cluster"]
    check(f"P1-B {cat} cluster OLS {beta} ({lo} to {hi})",
          f"{A['beta']*100:+.2f}" == beta and f"{A['ci95'][0]*100:+.2f}" == lo and f"{A['ci95'][1]*100:+.2f}" == hi
          and beta in text and lo.replace("+", "") in text and hi.replace("+", "") in text)
check("P1-B PUB GEE +12.86 mixed +12.83 ICC 0.576",
      f"{rep['by_category']['PUB']['B_gee_exchangeable']['beta']*100:+.2f}" == "+12.86"
      and f"{rep['by_category']['PUB']['C_mixedlm_re']['beta']*100:+.2f}" == "+12.83"
      and f"{rep['by_category']['PUB']['C_mixedlm_re']['icc']:.3f}" == "0.576"
      and all(x in text for x in ["+12.86", "+12.83", "0.576"]))
check("P1-B CON GEE +10.83 mixed +10.85 ICC 0.645",
      f"{rep['by_category']['CON']['B_gee_exchangeable']['beta']*100:+.2f}" == "+10.83"
      and f"{rep['by_category']['CON']['C_mixedlm_re']['beta']*100:+.2f}" == "+10.85"
      and f"{rep['by_category']['CON']['C_mixedlm_re']['icc']:.3f}" == "0.645"
      and all(x in text for x in ["+10.83", "+10.85", "0.645"]))
check("P1-B IND GEE -15.09 mixed -15.09 ICC 0.521",
      f"{rep['by_category']['IND']['B_gee_exchangeable']['beta']*100:+.2f}" == "-15.09"
      and f"{rep['by_category']['IND']['C_mixedlm_re']['beta']*100:+.2f}" == "-15.09"
      and f"{rep['by_category']['IND']['C_mixedlm_re']['icc']:.3f}" == "0.521"
      and "0.521" in text)
check("P1-B E exclude b: 13.66/10.10/-15.69",
      [f"{rep['by_category'][c]['E_exclude_b_cluster']['beta']*100:+.2f}" for c in ("PUB", "CON", "IND")] == ["+13.66", "+10.10", "-15.69"]
      and all(x in text for x in ["+13.66", "+10.10", "15.69"]))
check("P1-B year joint p 0.0630/0.0073/0.0785",
      [round(float(rep["by_category"][c]["D_year_fe_cluster"]["p_joint"]), 4) for c in ("PUB", "CON", "IND")] == [0.063, 0.0073, 0.0785]
      and all(x in text for x in ["0.0630", "0.0073", "0.0785"]))
check("P1-B 264 pairs and eight of 13 categories", rep["by_category"]["PUB"]["E_exclude_b_cluster"]["n_pairs"] == 264 and "264 pairs" in text and "Eight of the 13 categories" in text)
n_sig = sum(1 for c in rep["by_category"]
            if rep["by_category"][c]["A_ols_cluster"]["ci95"][0] > 0 or rep["by_category"][c]["A_ols_cluster"]["ci95"][1] < 0)
sig_all3 = 0
for c in rep["by_category"]:
    r = rep["by_category"][c]
    if all((x["ci95"][0] > 0 or x["ci95"][1] < 0) for x in (r["A_ols_cluster"], r["B_gee_exchangeable"], r["C_mixedlm_re"])):
        sig_all3 += 1
check("P1-B eight categories exclude zero in all three models", sig_all3 == 8, f"all3={sig_all3} cluster={n_sig}")

# 14. v0.4 P1-A small-count models
sf = small["by_year"]["2024"]["FAT"]
check("P1-A M_hat 38.15", f"{sf['M_hat']:.2f}" == "38.15" and "38.15" in text)
check("P1-A 8 small-count countries list", sf["n_small_countries"] == 8 and sf["small_countries"] == ["CY", "DK", "EE", "IE", "IS", "LU", "MT", "SI"] and "CY, DK, EE, IE, IS, LU, MT, SI" in text)
check("P1-A max shift 0.5395", f"{sf['max_abs_shift_post_vs_raw']:.4f}" == "0.5395" and "0.5395" in text)
check("P1-A IE IND 0.750 to 0.282", abs(sf["countries"]["IE"]["shares"]["IND"] - 0.750) < 1e-6 and abs(sf["countries"]["IE"]["post_mean"]["IND"] - 0.282) < 0.001 and "0.750 to 0.282" in text)
check("P1-A IS CON 0.800 to 0.261", abs(sf["countries"]["IS"]["shares"]["CON"] - 0.800) < 1e-6 and abs(sf["countries"]["IS"]["post_mean"]["CON"] - 0.261) < 0.001 and "0.800 to 0.261" in text)
mc = sf["median_comparison"]
check("P1-A posterior medians 28.87/19.78/22.44", [f"{mc[c]['median_post_mean']*100:.2f}" for c in ("PUB", "CON", "IND")] == ["28.87", "19.78", "22.44"] and all(x in text for x in ["28.87", "19.78", "22.44"]))
check("P1-A flat prior PUB 24.27", f"{mc['PUB']['median_flat_post_mean']*100:.2f}" == "24.27" and "24.27" in text)
check("P1-A random effects FAT PUB 29.5 (25.8-33.5) I2 71.5", f"{small['random_effects_2024']['FAT|PUB']['pooled_share']*100:.1f}" == "29.5" and "29.5%" in text and "71.5%" in text)
check("P1-A random effects FAT CON 22.5 (19.2-26.2) I2 68.9", f"{small['random_effects_2024']['FAT|CON']['pooled_share']*100:.1f}" == "22.5" and "22.5%" in text and "68.9%" in text)
check("P1-A random effects FAT IND 22.7 (19.8-26.0) I2 61.8", f"{small['random_effects_2024']['FAT|IND']['pooled_share']*100:.1f}" == "22.7" and "22.7%" in text and "61.8%" in text)
check("P1-A D_GE4 max shift 0.0024", f"{small['by_year']['2024']['D_GE4']['max_abs_shift_post_vs_raw']:.4f}" == "0.0024" and "0.0024" in text)

# 15. v0.4 P1-D complete-report subsets
c24g = cr["by_year"]["2024"]["D_GE4"]
c24f = cr["by_year"]["2024"]["FAT"]
check("P1-D D_GE4 clean/complete IND 39.1/42.5", f"{c24g['clean_ge4']['IND']['median']*100:.1f}" == "39.1" and f"{c24g['complete_pair']['IND']['median']*100:.1f}" == "42.5" and "39.1% and 42.5%" in text)
check("P1-D D_GE4 clean/complete PUB 13.2/11.3", f"{c24g['clean_ge4']['PUB']['median']*100:.1f}" == "13.2" and f"{c24g['complete_pair']['PUB']['median']*100:.1f}" == "11.3" and "13.2% and 11.3%" in text)
check("P1-D D_GE4 clean/complete CON 9.8/7.6", f"{c24g['clean_ge4']['CON']['median']*100:.1f}" == "9.8" and f"{c24g['complete_pair']['CON']['median']*100:.1f}" == "7.6" and "9.8% and 7.6%" in text)
check("P1-D FAT clean/complete PUB 29.6/29.6", f"{c24f['clean_fat']['PUB']['median']*100:.1f}" == "29.6" and f"{c24f['complete_pair']['PUB']['median']*100:.1f}" == "29.6" and "29.6% and 29.6%" in text)
check("P1-D FAT clean/complete CON 17.7/18.8", f"{c24f['clean_fat']['CON']['median']*100:.1f}" == "17.7" and f"{c24f['complete_pair']['CON']['median']*100:.1f}" == "18.8" and "17.7% and 18.8%" in text)
check("P1-D rank correlations 1.000/0.995/0.972",
      round(cr["vs_main"]["2024|D_GE4|clean_ge4"]["spearman_vs_main"], 3) == 1.0
      and round(cr["vs_main"]["2024|D_GE4|complete_pair"]["spearman_vs_main"], 3) == 0.995
      and round(cr["vs_main"]["2024|FAT|clean_fat"]["spearman_vs_main"], 3) == 0.972
      and "0.995" in text and "0.972" in text)
check("P1-D max median diff 4.6", round(cr["vs_main"]["2024|D_GE4|complete_pair"]["max_abs_median_diff"] * 100, 1) == 4.6 and "4.6 points" in text)
p24 = cr["paired_complete_pair"]["2024"]["by_category"]
check("P1-D complete pair 2024 PUB +15.5 p 0.0008", f"{p24['PUB']['median']*100:+.1f}" == "+15.5" and f"{p24['PUB']['wilcoxon_p']:.4f}" == "0.0008" and "+15.5" in text and "0.0008" in text)
check("P1-D complete pair 2024 CON +10.4 p 0.0022", f"{p24['CON']['median']*100:+.1f}" == "+10.4" and f"{p24['CON']['wilcoxon_p']:.4f}" == "0.0022" and "+10.4" in text)
check("P1-D complete pair 2024 IND -19.3 p 0.0022", f"{p24['IND']['median']*100:+.1f}" == "-19.3" and f"{p24['IND']['wilcoxon_p']:.4f}" == "0.0022" and "19.3" in text)

# 16. v0.4 limitations rewrite
check("v0.4 limitations: old 'natural extension' phrase removed", "natural extension" not in raw and "multinomial or random-effects models for small-count shares" not in raw)
check("v0.4 limitations: shrinkage sentence present", "the Dirichlet-multinomial shrinkage and random-effects logit pooling reported above gave shares of the same order as the count-weighted aggregates" in raw)
check("v0.4 discussion: repeated-observation sentence present", "Accounting for repeated country-years within countries left the pooled contrast unchanged" in raw)

# 17. tables 8-10 structure
check("Table 8 has 13 category rows", raw.split("### Table 8.")[1].split("### Table 9.")[0].count("\n| ") >= 13)
check("Table 9 has 13 category rows", raw.split("### Table 9.")[1].split("### Table 10.")[0].count("\n| ") >= 13)
check("Table 10 has Panel A and Panel B", "**Panel A." in raw and "**Panel B." in raw)
check("tables 8-10 all cited in text sections", "Table 8)" in raw and "Table 9 reports" in raw and "Table 10 summarises" in raw)

print("FAILURES:", fail)
sys.exit(0 if fail == 0 else 1)

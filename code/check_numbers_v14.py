# -*- coding: utf-8 -*-
"""Gate checks for Manuscript_draft_v0.14.md (round-010 candidate 1, Safety Science format)."""
import io, json, re, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
MD = BASE / "Manuscript_draft_v0.14.md"
S2 = BASE.parent / "阶段2-Eurostat作业环境"
RES = S2 / "results_stage2.json"
DISP = S2 / "results_dispersion_v03.json"
SMALL = S2 / "results_smallcount_v04.json"
REP = S2 / "results_repeated_v05.json"
CR = S2 / "results_complete_reporting_v06.json"
SEC = S2 / "results_sector_adjust_v08.json"

raw = io.open(MD, encoding="utf-8").read()
text = raw.replace("\u2212", "-").replace("\u2013", "-")
SUPP = BASE / "Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md"
sup_raw = io.open(SUPP, encoding="utf-8").read() if SUPP.exists() else ""
sup = sup_raw.replace("\u2212", "-").replace("\u2013", "-")
res = json.load(open(RES, encoding="utf-8"))
disp = json.load(open(DISP, encoding="utf-8"))
small = json.load(open(SMALL, encoding="utf-8"))
rep = json.load(open(REP, encoding="utf-8"))
cr = json.load(open(CR, encoding="utf-8"))
sec = json.load(open(SEC, encoding="utf-8"))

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
check("abstract <= 200 words", nwords <= 200, str(nwords))
check("abstract is 200 words", nwords == 200, str(nwords))
check("abstract primary hierarchy wording", "random-effects" not in abstract and "with country medians as the primary summary" in abstract and "count-weighted aggregates were secondary summaries" in abstract)
check("abstract has not-detected wording", "none was detected after Benjamini–Hochberg correction" in abstract)
check("abstract old changed-significantly wording removed", "changed significantly" not in raw)
check("abstract v0.7 20-pair subset wording", "the 20 pairs with a fatal 13-category sum of at least 20" in abstract)
check("abstract v0.7 subset numbers 15.07/9.60/18.03", all(x in abstract for x in ["15.07", "9.60", "18.03"]))
check("abstract v0.7 all 28 pair numbers 13.95/10.86/-16.70", all(x in abstract for x in ["13.95", "10.86", "16.70"]))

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
check("draft marker present", "DRAFT v0.14" in raw and "DRAFT v0.13" not in raw[:200])
check("Safety Science format note present", "Safety Science" in raw)
check("declarations completed (no placeholders remain)", "[To be completed" not in raw and "[To be confirmed" not in raw)
check("7 main tables present", len(re.findall(r"^### Table \d+\.", raw, re.M)) == 7, str(len(re.findall(r"^### Table \d+\.", raw, re.M))))
check("5 figure legends present", len(re.findall(r"^\*\*Figure \d+\.\*\*", raw, re.M)) == 5, str(len(re.findall(r"^\*\*Figure \d+\.\*\*", raw, re.M))))
check("no leftover TODO/TBD beyond author placeholders", "TODO" not in raw and "TBD" not in raw)

# 11. v0.3 P0-B / P2-C revision checks retained
check("v0.3: 'was not possible' removed", "was not possible" not in raw)
check("v0.7: sector limitation statement replaces old NACE scope sentence", "do not adjust for national industry mix or employment structure" not in raw and "used one-digit sector counts of recorded accidents rather than employment" in raw)
check("v0.3: extraction restricted to nace_r2 = TOTAL stated", raw.count("nace_r2 = TOTAL") >= 3, str(raw.count("nace_r2 = TOTAL")))
check("v0.3: negative residual handling stated", "negative by construction" in raw)
check("Table S1 cited standalone 5 times (Table S1 not S10)", len(re.findall(r"Table S1(?!0)", raw)) == 5, str(len(re.findall(r"Table S1(?!0)", raw))))

# 12. v0.4 P1-C dispersion
check("v0.11 section 3.7 renamed", "### 3.7 Small fatal counts and complete-report subsets" in raw)
check("v0.11 old 3.7/3.8/3.9 headings removed", all(x not in raw for x in ["### 3.7 Pooled", "### 3.8 ", "### 3.9 "]))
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
          and beta in sup and lo.replace("+", "") in sup and hi.replace("+", "") in sup)
check("P1-B PUB GEE +12.86 mixed +12.83 ICC 0.576",
      f"{rep['by_category']['PUB']['B_gee_exchangeable']['beta']*100:+.2f}" == "+12.86"
      and f"{rep['by_category']['PUB']['C_mixedlm_re']['beta']*100:+.2f}" == "+12.83"
      and f"{rep['by_category']['PUB']['C_mixedlm_re']['icc']:.3f}" == "0.576"
      and all(x in sup for x in ["+12.86", "+12.83", "0.576"]))
check("P1-B CON GEE +10.83 mixed +10.85 ICC 0.645",
      f"{rep['by_category']['CON']['B_gee_exchangeable']['beta']*100:+.2f}" == "+10.83"
      and f"{rep['by_category']['CON']['C_mixedlm_re']['beta']*100:+.2f}" == "+10.85"
      and f"{rep['by_category']['CON']['C_mixedlm_re']['icc']:.3f}" == "0.645"
      and all(x in sup for x in ["+10.83", "+10.85", "0.645"]))
check("P1-B IND GEE -15.09 mixed -15.09 ICC 0.521",
      f"{rep['by_category']['IND']['B_gee_exchangeable']['beta']*100:+.2f}" == "-15.09"
      and f"{rep['by_category']['IND']['C_mixedlm_re']['beta']*100:+.2f}" == "-15.09"
      and f"{rep['by_category']['IND']['C_mixedlm_re']['icc']:.3f}" == "0.521"
      and "0.521" in sup)
check("P1-B E exclude b: 13.66/10.10/-15.69",
      [f"{rep['by_category'][c]['E_exclude_b_cluster']['beta']*100:+.2f}" for c in ("PUB", "CON", "IND")] == ["+13.66", "+10.10", "-15.69"]
      and all(x in sup for x in ["+13.66", "+10.10", "15.69"]))
check("P1-B year joint p 0.0630/0.0073/0.0785",
      [round(float(rep["by_category"][c]["D_year_fe_cluster"]["p_joint"]), 4) for c in ("PUB", "CON", "IND")] == [0.063, 0.0073, 0.0785]
      and all(x in sup for x in ["0.0630", "0.0073", "0.0785"]))
check("P1-B 264 pairs and eight of 13 categories", rep["by_category"]["PUB"]["E_exclude_b_cluster"]["n_pairs"] == 264 and "264 pairs" in sup and "Eight of the 13 categories" in sup)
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
check("P1-A M_hat 38.15", f"{sf['M_hat']:.2f}" == "38.15" and "38.15" in sup)
check("P1-A 8 small-count countries list", sf["n_small_countries"] == 8 and sf["small_countries"] == ["CY", "DK", "EE", "IE", "IS", "LU", "MT", "SI"] and "CY, DK, EE, IE, IS, LU, MT, SI" in raw)
check("P1-A max shift 0.5395", f"{sf['max_abs_shift_post_vs_raw']:.4f}" == "0.5395" and "0.5395" in sup)
check("P1-A IE IND 0.750 to 0.282", abs(sf["countries"]["IE"]["shares"]["IND"] - 0.750) < 1e-6 and abs(sf["countries"]["IE"]["post_mean"]["IND"] - 0.282) < 0.001 and "0.750 to 0.282" in sup)
check("P1-A IS CON 0.800 to 0.261", abs(sf["countries"]["IS"]["shares"]["CON"] - 0.800) < 1e-6 and abs(sf["countries"]["IS"]["post_mean"]["CON"] - 0.261) < 0.001 and "0.800 to 0.261" in sup)
mc = sf["median_comparison"]
check("P1-A posterior medians 28.87/19.78/22.44", [f"{mc[c]['median_post_mean']*100:.2f}" for c in ("PUB", "CON", "IND")] == ["28.87", "19.78", "22.44"] and all(x in sup for x in ["28.87", "19.78", "22.44"]))
check("P1-A flat prior PUB 24.27", f"{mc['PUB']['median_flat_post_mean']*100:.2f}" == "24.27" and "24.27" in sup)
check("P1-A random effects FAT PUB 29.5 (25.8-33.5) I2 71.5", f"{small['random_effects_2024']['FAT|PUB']['pooled_share']*100:.1f}" == "29.5" and "29.5%" in sup and "71.5" in sup)
check("P1-A random effects FAT CON 22.5 (19.2-26.2) I2 68.9", f"{small['random_effects_2024']['FAT|CON']['pooled_share']*100:.1f}" == "22.5" and "22.5%" in sup and "68.9" in sup)
check("P1-A random effects FAT IND 22.7 (19.8-26.0) I2 61.8", f"{small['random_effects_2024']['FAT|IND']['pooled_share']*100:.1f}" == "22.7" and "22.7%" in sup and "61.8" in sup)
check("P1-A D_GE4 max shift 0.0024", f"{small['by_year']['2024']['D_GE4']['max_abs_shift_post_vs_raw']:.4f}" == "0.0024" and "0.0024" in sup)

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
check("v0.11 limitations sensitivity sentence present", "random-effects logit pooling and Dirichlet-multinomial shrinkage of the country shares were therefore examined as sensitivity analyses" in raw)
check("v0.11 discussion sensitivity pointer present", "In sensitivity analyses, methods allowing for repeated country-years (Supplementary Table S7)" in raw)

# 17. tables 8-9 structure (v0.7: old Table 8 and 10 moved to supplementary; old Table 9 renumbered Table 8)
check("Table S7 (pooled repeated-observation) has 13 category rows", sup.split("### Table S7.")[1].split("In a further sensitivity analysis")[0].count("\n| ") >= 14)
check("Table S9 sector adjustment has Panels A, B and C", "### Table S9. Sector-composition adjustment" in sup and all(f"**Panel {p}." in sup.split("### Table S9.")[1] for p in ("A", "B", "C")))
check("Table S9 has Panel B rows for 2024 and 2014 FAT and D_GE4", sup.split("### Table S9.")[1].count("\n| ") >= 25)
check("old main Tables 8/9/10 removed; v0.11 Table 6 present", all(x not in raw for x in ["### Table 8.", "### Table 9.", "### Table 10."]) and "### Table 6. Country-level 2024 shares" in raw)
check("moved tables cited from supplement and old refs removed", "Table S2 summarises" in raw and "(Table S3; Figure 5)" in raw and "Table S5 shows" in raw and "Table S6 reports" in raw and "Table 8 reports the pooled" not in raw and "Table 9 reports" not in raw)


# 18. v0.5 P0-A repository, Table S1 file and declarations
check("P0-A repo URL in manuscript", "https://github.com/wangchengxuanjunhui/eurostat-esaw-work-environment" in raw)
check("P0-A Table S1 docx named", "Eurostat_WorkEnv_Table_S1.docx" in raw)
check("P0-A old will-be-deposited wording removed", "will be deposited" not in raw)
check("P0-A availability line live (not placeholder)", "**Availability of data and materials:**" in raw and "[To be completed" not in raw.split("**Availability of data and materials:**")[1].split("\n")[0])

# 19. v0.5 P1-A random-effects pooling as co-primary
re24 = small["random_effects_2024"]
for cat, val, lo, hi, i2 in [("PUB", "29.5%", "25.8", "33.5", "71.5"), ("CON", "22.5%", "19.2", "26.2", "68.9"), ("IND", "22.7%", "19.8", "26.0", "61.8"),
                             ("AGR", "11.8%", "8.5", "16.3", "85.7"), ("SERV", "5.9%", "3.9", "9.0", "83.7"), ("HLTH", "1.8%", "1.2", "2.7", "14.5")]:
    r = re24[f"FAT|{cat}"]
    check(f"P1-A RE {cat} {val} ({lo}-{hi}) I2 {i2}",
          f"{r['pooled_share']*100:.1f}%" == val and f"{r['ci_low']*100:.1f}" == lo and f"{r['ci_high']*100:.1f}" == hi and f"{r['I2']:.1f}" == i2
          and val in sup and f"{lo}-{hi}" in sup and i2 in sup)
check("P1-A random-effects shares moved to Table S8 with 6 category rows",
      "### Table S8. Random-effects pooled logit share" in sup
      and sup.split("### Table S8.")[1].split("In a further sensitivity analysis")[0].count("\n| ") >= 6)
check("P1-A Table S8 cited in results 3.7", "Supplementary Table S8" in raw and "Table 2 Panel C" not in raw)
check("v0.14 methods point estimators to supplement in S3", "are reported as sensitivity analyses in the Supplementary Material (Tables S4, S7, S8 and S9)" in sup)
check("v0.14 sensitivity does not replace the primary summary in S3", "they do not replace the primary summary" in sup)

# 20. v0.5 P1-E count-weighting boundary
check("v0.14 P1-E methods caveat in S3", "not an employment- or population-weighted average" in sup)
check("v0.14 P1-E reasons no exposure denominator in S3", "the extraction carries no exposure denominator" in sup)
check("P1-E results caveat", "weights countries by recorded accident counts and not by employment or population" in raw)
check("P1-E discussion limitation fourth item", "weights countries by recorded accident counts rather than by employment or population" in raw)
check("P1-E misleading population-weighted phrase removed", "population-weighted summaries" not in raw)

# 21. v0.5 P1-F not-detected wording with effect sizes and CIs
check("P1-F results not-detected sentence", "Between 2014 and 2024 no paired change was detected after Benjamini-Hochberg correction (all q ≥ 0.05)" in text)
check("P1-F results change range -0.53 to +1.08 and -1.25 to +1.50",
      "-0.53 to +1.08 percentage points for D_GE4" in text and "-1.25 to +1.50 points for FAT" in text)
check("P1-F HLTH CI 0.00 to 2.03 and FAT CON CI -2.05 to 10.23", "0.00 to 2.03" in text and "-2.05 to 10.23" in text)
check("P1-F old no-category-BH sentence removed", "No category reached a BH q value below 0.05" not in raw)
check("P1-F discussion not-detected wording", "Between 2014 and 2024, no paired change was detected after Benjamini–Hochberg correction" in raw)
check("P1-F discussion q values 0.2363 and 0.6269 present", "q = 0.2363 and q = 0.6269" in raw)
check("P1-F old significant-change wording removed", "no category showed a BH-adjusted significant change" not in raw and "neither reached a BH-adjusted significance threshold" not in raw)
check("P1-F abstract not-detected wording", "none was detected after Benjamini–Hochberg correction" in abstract)
check("P1-F S2/S3 intervals include zero stated", "the intervals of both secondary outcomes S2 and S3 included zero" in text)

# 22. v0.6 P1-1 paired small-count estimators
P07 = S2 / "results_paired_smallcount_v07.json"
p07 = json.load(open(P07, encoding="utf-8"))
check("P1-1 Table 3 Panel B present (v0.11 primary B1, full-sample A)", "**Panel B. Primary (B1) and full-sample (A) paired-difference estimators for the three primary outcomes" in raw)
tb = raw.split("### Table 3.")[1].split("### Table 4.")[0]
check("P1-1 Panel B has 6 data rows", tb.split("**Panel B.")[1].count("\n| P") == 6, str(tb.split("**Panel B.")[1].count("\n| P")))
check("P1-1 Table 3 Panel B cited twice (methods, limitations) and old pointer gone", raw.count("Table 3 Panel B") == 2 and "Table 5 Panel B" not in raw)
check("v0.7 Panel B simplified: B2/C/D columns removed from main Panel B", "B2: fatal reported total" not in tb and "C: Dirichlet-shrunk median (" not in tb and "D: random-effects pooled mean (" not in tb and "Table S4" in tb)
for cat in ("PUB", "CON", "IND"):
    for yr in ("2024", "2014"):
        v = p07["paired"][yr]["cats"][cat]
        for k, mc in (("fat_sum13_ge20", "B1"), ("shrunk", "C"), ("dl_raw", "D")):
            val = v[k]["mean"] if k == "dl_raw" else v[k]["median"]
            s = f"{val*100:+.2f}"
            check(f"P1-1 {mc} {cat} {yr} {s} in text or supplement", s in sup or s in text)
check("v0.14 primary paired estimator wording in methods", "For paired differences, one estimator was primary" in raw)
check("P1-1 B1 subset described as 20 pairs", "20 pairs in both 2024 and 2014" in raw)
check("v0.11 2014 CON DL interval includes zero recorded in supplement", "the 2014 construction-site difference was +6.25 points (95% CI -0.80 to 13.30; I\u00b2 = 83.3%), with an interval including zero" in sup)

# 23. v0.6 P1-2 small-count list reconciliation
check("P1-2 3.1 TOTAL vs SUM13 threshold lists", "under the 13-category fatal sum the corresponding counts were five countries (CY, IE, IS, LU, MT) and eight (CY, DK, EE, IE, IS, LU, MT, SI)" in raw)
check("P1-2 3.8 six vs eight denominators", "whereas 6 of 28 had a reported fatal total below 20 (CY, EE, IS, LU, MT, SI)" in raw and "6 of 26 countries had a 13-category sum below 20 (CY, DK, EE, LU, MT, NO) and 4 had a reported fatal total below 20 (CY, EE, LU, MT)" in raw)
check("P1-2 DK and IE bridge values", "Denmark (reported total 32, 13-category sum 15)" in raw and "Ireland (reported total 29, 13-category sum 4)" in raw)

# 24. v0.6 P1-3 year fixed-effects test distinguished from 2014-2024 paired change
check("P1-3 year test explanation moved to supplement S1", "so the year test reflects variation among the eleven annual samples" in sup)
check("P1-3 annual CON means 6.32/6.65/14.04/7.39/13.93 in supplement", "6.32 points in 2014, 6.65 in 2016, 14.04 in 2022, 7.39 in 2023 and 13.93 in 2024" in sup)
check("P1-3 Table S7 footnote qualifies year test", "does not test the single 2014-to-2024 paired change reported in Section 3.5" in sup)
check("P1-3 discussion year test sentence", "reflecting variation in the annual country means" in raw)
check("P1-3 no-paired-change wording in 3.5", "Between 2014 and 2024 no paired change was detected after Benjamini-Hochberg correction" in text)

# 25. v0.6 P2-2 full high no-information country-year list
check("P2-2 high NINFO counts 32 and 53", "in 32 D_GE4 country-years" in text and "in 53 FAT country-years" in text)
check("P2-2 D_GE4 high list DK FR NO IT PT", "DK 2014–2024; FR 2014–2022, 2024; NO 2014, 2015, 2022–2024; IT 2017, 2018, 2020–2022; PT 2018" in raw)
check("P2-2 FAT high list", "DK 2014–2024; FR 2014–2019; NO 2014, 2015, 2017–2023; IT 2014, 2016–2024; HR 2017–2024; FI 2020, 2021, 2023, 2024; SK 2014, 2015, 2022; EE 2017; IE 2024" in raw)

# 26. v0.6 P2-4 internal-plan and pre-specified wording removed
check("P2-4 no pre-specified wording", "pre-specified" not in raw)
check("P2-4 no internal analysis plan wording", "internal analysis plan" not in raw and "not publicly registered" not in raw and "analysis plan as a co-primary" not in raw)
check("P2-4 neutral primary outcome wording", "The primary outcomes were the 2024 within-country-year FAT minus D_GE4 difference" in raw)

# 27. v0.7 items: abstract subset, Table 1 thresholds, Figure 5, sector adjustment, table moves
smf = sec["sector_mix"]["2024_FAT"]
smg = sec["sector_mix"]["2024_D_GE4"]
c2f = sec["composition"]["2024_FAT"]["focus"]
c2g = sec["composition"]["2024_D_GE4"]["focus"]
pd2 = sec["paired_diff"]["2024"]
pd1 = sec["paired_diff"]["2014"]
r2f = sec["regression_sensitivity"]["2024_FAT"]

check("v0.7 P1-1 abstract front-loads 20-pair subset", "among the 20 pairs with a fatal 13-category sum of at least 20" in raw)
check("v0.7 P1-1 conclusions report 20-pair subset", "among the 20 pairs with a fatal 13-category sum of at least 20, the fatal excess was 15.07 points in public areas" in raw)
check("v0.14 discussion reports 20-pair subset as primary", "the primary paired estimator (B1, the 20 pairs with a fatal 13-category sum of at least 20) showed that the fatal profile exceeded the non-fatal profile by 15.07 percentage points for public areas" in raw)

check("v0.7 P1-2 Table 1 reported total thresholds", "| 2024 countries with reported fatal total <10 / <20 / <30 | 4 / 6 / 11 |" in raw)
check("v0.7 P1-2 Table 1 13-category sum thresholds", "| 2024 countries with fatal 13-category sum <10 / <20 / <30 | 5 / 8 / 14 |" in raw)
check("v0.7 P1-2 Table 1 footnote explains denominator", "Fatal count thresholds use the reported fatal total unless the row refers to the 13-category fatal sum" in raw)

check("v0.7 P1-3 Figure 5 legend present", "**Figure 5.** Country-level shares of the three focus working-environment categories in 2024" in raw)
check("v0.7 P1-3 Figure 5 cited in Results 3.6", "Figure 5 plots the 28 country-level D_GE4 and FAT shares" in raw)
check("v0.7 P1-3 Figure 5 legend has panels A/B/C", "A: public areas (PUB). B: construction sites (CON). C: industrial premises (IND)." in raw)

check("v0.11 sector section moved to supplement", "### 3.9 " not in raw and "## Supplementary Section S2. Adjustment for sector composition" in sup)
check("v0.7 P1-4 sector mix numbers in supplement", all(pct(smf[k]["median"]) in sup for k in ("AGR", "IND", "CON", "TRADE", "BUS", "PUBLIC"))
      and all(pct(smg[k]["median"]) in sup for k in ("AGR", "IND", "CON", "TRADE", "BUS", "PUBLIC")))
check("v0.7 P1-4 adjusted FAT medians 29.51/20.48/20.81 in supplement", all(pct(c2f[k]["adj_median"]) in sup for k in ("PUB", "CON", "IND")))
check("v0.7 P1-4 adjusted D_GE4 medians 34.91/10.70/13.88 in supplement", all(pct(c2g[k]["adj_median"]) in sup for k in ("IND", "CON", "PUB")))
check("v0.7 P1-4 rank correlations 0.926/0.777/0.902 and 0.965/0.904/0.813",
      all(f"{c2f[k]['spearman_obs_adj']:.3f}" in sup for k in ("PUB", "CON", "IND"))
      and all(f"{c2g[k]['spearman_obs_adj']:.3f}" in sup for k in ("PUB", "CON", "IND")))
check("v0.7 P1-4 adjusted paired 2024 +15.78/+7.23/-12.56 with CIs and same-sign counts",
      f"{pd2['adjusted']['PUB']['median']*100:+.2f}" == "+15.78" and f"{pd2['adjusted']['CON']['median']*100:+.2f}" == "+7.23"
      and f"{pd2['adjusted']['IND']['median']*100:+.2f}" == "-12.56"
      and all(s in sup for s in ["15.78", "11.44", "19.30", "7.23", "5.76", "13.71", "12.56", "16.32", "7.90"])
      and "25 of 28 countries" in sup and "26 of 28" in sup)
check("v0.7 P1-4 adjusted paired 2014 +18.18/+8.54/-15.89", f"{pd1['adjusted']['PUB']['median']*100:+.2f}" == "+18.18" and f"{pd1['adjusted']['CON']['median']*100:+.2f}" == "+8.54" and f"{pd1['adjusted']['IND']['median']*100:+.2f}" == "-15.89" and all(s in text for s in ["+18.18", "+8.54", "15.89"]))
check("v0.7 P1-4 regression sensitivity 26.59/23.06 within 3.18",
      f"{r2f['CON']['ols_adj_median']*100:.2f}" == "26.59" and f"{r2f['CON']['wls_count_adj_median']*100:.2f}" == "23.06"
      and "26.59" in sup and "23.06" in sup and "within 3.18 points" in sup)
check("v0.7 P1-4 methods sector paragraph in supplement and pointer in main", "a sector-composition adjustment was added as a sensitivity analysis" in sup and "indirect standardisation" in raw)
check("v0.7 P1-4 Table 6 sector-adjusted rows", "| 2024 sector-composition adjusted | 28 | +15.78 | +7.23 | \u221212.56 | \u2014 |" in raw and "| 2014 sector-composition adjusted | 26 | +18.18 | +8.54 | \u221215.89 | \u2014 |" in raw)
check("v0.7 P1-4 Table S9 panels A/B/C and footnote", "### Table S9. Sector-composition adjustment" in sup and "Indirect standardisation: adjusted share = observed share minus" in sup)
check("v0.11 discussion sector sentence", "In a sensitivity analysis adjusting for sector composition (Supplementary Table S9), the three primary differences remained in the same direction" in raw)
check("v0.11 conclusions sector sentence", "In a sensitivity analysis adjusting for sector composition (Supplementary Table S9), these differences remained in the same direction" in raw)

check("v0.11 supplementary file S2-S9 exists", (BASE / "Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md").exists())
sup_txt = sup_raw
check("v0.7 P1-5 supplementary has Table S2 complete-report", "Table S2. Complete-report subsets" in sup_txt and "Complete-report subsets: composition in 2024" in sup_txt)
check("v0.7 P1-5 supplementary has Table S3 dispersion", "Table S3. Dispersion of 2024 country shares" in sup_txt and "Dispersion of 2024 country shares around" in sup_txt)
check("v0.7 P1-5 supplementary has Table S4 sensitivity estimators", "Table S4. Sensitivity estimators" in sup_txt and "B2: fatal reported total" in sup_txt and "Dirichlet-shrunk median" in sup_txt and "random-effects pooled mean" in sup_txt)
check("v0.7 P1-5 Table S2-S4 cited in main text", "Table S2" in raw and "Table S3" in raw and "Table S4" in raw)

check("v0.11 Table S8 note on zero median and non-zero pooled share", "For HLTH the country median is 0.00% while the pooled share is 1.8%" in sup)
check("v0.11 Table S8 note wording", "the country median describes the typical country and the pooled share describes the pooled distribution" in sup)

# 28. v0.8 items: declarations, Table 7 footnote, non-causal wording, unbalanced sample
check("v0.8 author block filled", "**Authors and affiliations:** Chengxuan WANG1)" in raw and "[To be confirmed]" not in raw)
check("v0.8 affiliation line present", "1) School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China" in raw)
check("v0.8 correspondence filled", "**Correspondence:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. Telephone: +86 159 0521 3607; E-mail: 16263597@cumt.edu.cn; ORCID: 0009-0002-9609-2968" in raw)
check("v0.8 no To be completed placeholders", "[To be completed" not in raw)
check("v0.8 ethics declaration completed", "Not applicable. This study analysed publicly available aggregate country-year statistics from the Eurostat European Statistics on Accidents at Work (ESAW) database (indicator hsw_ph3_02); no individual-level records were accessed or linked, and no human participants were involved." in raw)
check("v0.8 competing interests declaration", "**Competing interests:** The author declares no competing interests." in raw)
check("v0.8 funding declaration", "**Funding:** This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors." in raw)
check("v0.8 authors contributions", "**Authors' contributions:** C.W. designed the study, acquired and analysed the data, drafted the manuscript and approved the final version." in raw)
check("v0.8 acknowledgements", "**Acknowledgements:** None." in raw)
check("v0.8 AI declaration", "**Use of artificial intelligence or AI-assisted technologies:** An AI-based assistant was used for language editing and for drafting parts of the analysis code. All estimates were checked and verified by the author, who takes responsibility for the content." in raw)
check("v0.8 Table 7 footnote denominator fixed", "Weighted = count-weighted aggregate: category counts summed across countries divided by the 13-category sums summed across countries, so that countries contribute in proportion to their recorded accident counts of the relevant severity; the denominator is the 13-category sum and not the reported total." in raw)
check("v0.8 old Table 7 footnote wording removed", "official reported totals as weights" not in raw)
check("v0.11 conclusions attenuated wording", "these differences remained in the same direction and the construction-site contrast was attenuated from 10.86 to 7.23 points." in raw)
check("v0.8 causal explained-part wording removed", "explained part of the construction-site contrast" not in raw)
check("v0.8 unbalanced sample sentence in 2.2", "The main sample is therefore an unbalanced country-year sample: a country contributes to a given year when its reported total and 13-category sum are both positive, so the 2014 and 2024 samples cover different country sets (26 and 28 countries, 25 valid in both years), and a fixed panel of the 25 countries valid in both years is analysed as a sensitivity analysis (Section 2.3)." in raw)
check("v0.14 Table S1 standalone count still 5", len(re.findall(r"Table S1(?!0)", raw)) == 5, str(len(re.findall(r"Table S1(?!0)", raw))))
check("v0.14 7 main tables and 5 figure legends", len(re.findall(r"^### Table \d+\.", raw, re.M)) == 7 and len(re.findall(r"^\*\*Figure \d+\.\*\*", raw, re.M)) == 5)

# 29. v0.9 items: Table 10 in main text, STROBE present tense, classified-category wording, sector sample size/stability
check("v0.11 Table 6 in main text and cited", "### Table 6. Country-level 2024 shares" in raw and "Table 6 lists the country-level 2024 shares" in raw)
_t10 = io.open(BASE / "Table_10_country_level_2024.md", encoding="utf-8").read().strip().replace("### Table 10.", "### Table 6.", 1)
_t10 = _t10.replace("uninformative", "no-information").replace("Uninformative", "No-information").replace("2026-12-21", "2026-12-24")
_t10 = _t10.replace("Countries are listed alphabetically. Source:", "Countries are listed alphabetically. Country-level 2024 shares for all 13 working-environment categories in both severity categories, with Wilson 95% intervals, are reported in Table S10. Source:")
check("v0.11 Table 6 content matches source file (heading renumbered, share term and date updated)", _t10 in raw)
check("v0.11 Table 6 panel A 28 country rows", raw.split("### Table 6.")[1].split("## Figure legends")[0].split("**Panel B.")[0].count("\n| ") >= 29)
check("v0.11 Table 6 panel B 28 country rows", raw.split("### Table 6.")[1].split("## Figure legends")[0].split("**Panel B.")[1].count("\n| ") >= 29)
tab10 = json.load(open(BASE / "table10_data.json", encoding="utf-8")) if (BASE / "table10_data.json").exists() else {}
check("v0.9 Table 10 source json 28x2 panels", isinstance(tab10, dict) and len(tab10.get("rows", {})) == 2 and all(len(v) == 28 for v in tab10["rows"].values()))
check("v0.9 STROBE statement present tense", "the completed STROBE checklist is provided as a supplementary file with this submission" in raw and "will accompany" not in raw)
check("v0.9 abstract classified-category wording", "Shares of the 13 classified working-environment categories used" in abstract)
check("v0.9 2.1 classified-category definition", "Unless stated otherwise, shares describe the composition within the 13 classified working-environment categories" in raw)
check("v0.9 discussion classified-category wording", "Because these shares describe the composition within the 13 classified working-environment categories" in raw)
check("v0.11 sector sample size sentence in supplement", "The sector counts covered 26 countries in 2014 and 28 in 2024" in sup and "no country below 0.95" in sup)
check("v0.11 sector stability numbers in supplement", all(x in sup for x in ["3.58", "1.89", "2.91", "19.49", "10.27", "15.08", "0.777", "0.902", "0.926"]))
check("v0.9 sector stability from results json", abs(sec["composition"]["2024_FAT"]["focus"]["CON"]["median_abs_country_shift"] - 0.035768) < 1e-6 and abs(sec["composition"]["2024_FAT"]["focus"]["IND"]["median_abs_country_shift"] - 0.018929) < 1e-6 and abs(sec["composition"]["2024_FAT"]["focus"]["PUB"]["median_abs_country_shift"] - 0.029149) < 1e-6 and sec["coverage"]["2024_FAT"]["n"] == 28 and sec["coverage"]["2014_FAT"]["n"] == 26 and sec["coverage"]["2024_FAT"]["below_0_95"] == [])

# 30. v0.11 items: estimator hierarchy cut (P0-1) and old Tables 3/4 moved (P1-1)
check("v0.14 main tables renumbered 1..7", re.findall(r"^### Table (\d+)\.", raw, re.M) == ["1", "2", "3", "4", "5", "6", "7"])
check("v0.11 main Table 3 is paired differences", "### Table 3. Within-country-year difference between FAT and D_GE4 shares" in raw)
check("v0.11 main Table 4 is sensitivity", "### Table 4. Sensitivity analyses of the primary paired differences" in raw)
check("v0.11 main Table 5 is count-weighted", "### Table 5. Count-weighted contributing-country aggregate shares" in raw)
check("v0.11 main Table 6 is country-level", "### Table 6. Country-level 2024 shares" in raw)
check("v0.14 Table 7 added; old Tables 8/9/10 headings removed from main", "### Table 7." in raw and all(x not in raw for x in ["### Table 8.", "### Table 9.", "### Table 10."]))
check("v0.11 Table 2 Panel C removed from main", "**Panel C." not in raw and "Table 2 Panel C" not in raw)
check("v0.11 abstract no random-effects pooled shares", "random-effects" not in abstract and "with country medians as the primary summary" in abstract and "In 2014, 26 countries were valid for both severities." in abstract)
check("v0.11 abstract 200 words", nwords == 200, str(nwords))
check("v0.14 2.3 single primary estimator B1", "For paired differences, one estimator was primary: the median difference restricted to pairs with a fatal 13-category sum of at least 20 (20 pairs in both 2024 and 2014; B1) (Table 3 Panel B). The count-weighted contributing-country aggregate, count-weighted paired differences, the reported-total denominator, the complete-report subsets, the full-sample paired estimator (A) and the further estimators were sensitivity analyses; their definitions and all sensitivity analyses are given in the Supplementary Material (Supplementary Section S3; Tables S2\u2013S4 and S7\u2013S9)." in raw)
check("v0.14 2.3 moves estimators to supplement S3", "Estimators that allow for repeated country-years (country-cluster ordinary least squares, a generalised estimating equation and a mixed model), DerSimonian-Laird random-effects pooling, Dirichlet-multinomial shrinkage and the sector-composition adjustment are reported as sensitivity analyses in the Supplementary Material (Tables S4, S7, S8 and S9); they do not replace the primary summary." in sup and "DerSimonian-Laird" not in raw)
check("v0.14 2.3 sector paragraph short", "A sector-composition adjustment (Supplementary Material, Supplementary Section S2; Table S9) was examined as a sensitivity analysis only; it applied indirect standardisation for six broad sectors of recorded accidents with a regression sensitivity and is not part of the primary analysis." in raw)
check("v0.11 3.3 cites S5 and S6", "Table S5 shows the pooled main-sample composition" in raw and "Table S6 reports the 2014 and 2024 median shares" in raw)
check("v0.11 3.4 cites Table 3 and Table S4", "Table 3 shows the within-country-year difference" in raw and "Further sensitivity estimators (reported-total threshold, Dirichlet-multinomial shrinkage and random-effects pooling) are reported in Table S4." in raw)
check("v0.11 3.4 2014 shrinkage sentence trimmed", "so the 2014 construction-site interval included zero under random-effects pooling" not in raw and "; the further sensitivity estimators are reported in Table S4." in raw)
check("v0.14 3.5 cites Table 4 and sector summary", "Table 4 shows the 2014 to 2024 paired within-country change" in raw and "After indirect standardisation for sector composition (Supplementary Table S9)" in raw)
check("v0.11 3.5 sector adjusted numbers", all(s in raw for s in ["+15.78", "+7.23", "\u221212.56", "+18.18", "+8.54", "\u221215.89"]))
check("v0.11 3.6 cites Table 5 and Table 4", "(Table 5)" in raw and "(Table 4)" in raw and "(Table 7)" not in raw and "(Table 6)" not in raw)
check("v0.11 3.7 renamed and 3.8/3.9 removed", "### 3.7 Small fatal counts and complete-report subsets" in raw and "### 3.8" not in raw and "### 3.9" not in raw and "### 3.7 Pooled" not in raw)
check("v0.11 3.7 points RE/Dirichlet to S8", "Random-effects pooling of the 2024 fatal shares on the logit scale and Dirichlet-multinomial shrinkage of the country shares are reported as sensitivity analyses in the Supplementary Material (Supplementary Table S8)." in raw)
check("v0.11 3.7 keeps complete-report numbers", all(s in raw for s in ["39.1% and 42.5%", "13.2% and 11.3%", "9.8% and 7.6%", "29.6% and 29.6%", "17.7% and 18.8%", "+15.5", "+10.4", "19.3"]))
check("v0.11 discussion repeated pointer", "A joint test of year indicators in the repeated-measures model (Supplementary Table S7)" in raw and "methods allowing for repeated country-years (Supplementary Table S7), random-effects logit pooling and Dirichlet-multinomial shrinkage of country shares (Supplementary Table S8)" in raw)
check("v0.11 no co-primary random-effects wording left", "co-primary estimator for fatal composition" not in raw and "co-primary random-effects logit pooling" not in raw and "reported as a co-primary estimator alongside" not in raw)
check("v0.11 main text no moved-estimator numbers", all(x not in raw for x in ["+13.44", "+12.86", "+12.83", "0.5395", "38.15", "+11.93", "+11.68", "+15.83", "Table 2 Panel C"]))
check("v0.11 supplement has S5 pooled composition (13 rows)", "### Table S5. Composition of the pooled main sample" in sup and sup.split("### Table S5.")[1].split("### Table S6.")[0].count("\n| ") == 14)
check("v0.13 supplement S6 compressed to 2014 and 2024 (2 rows)", "### Table S6. Median shares of the leading working-environment categories, 2014 and 2024" in sup and sup.split("### Table S6.")[1].split("## Supplementary Section S1")[0].count("\n| ") == 3)
check("v0.11 supplement has S7 repeated-observation models (13 rows)", "### Table S7. Pooled FAT minus D_GE4 difference" in sup and sup.split("### Table S7.")[1].split("In a further sensitivity analysis")[0].count("\n| ") >= 14)
check("v0.11 supplement S1 section present with CR1 numbers", "## Supplementary Section S1. Pooled paired differences accounting for repeated country-years" in sup and all(x in sup for x in ["+13.44", "+12.86", "+12.83", "0.576", "264 pairs"]))
check("v0.11 supplement has S8 random-effects shares and Dirichlet text", "### Table S8. Random-effects pooled logit share" in sup and "Dirichlet-multinomial empirical-Bayes shrinkage" in sup and all(x in sup for x in ["38.15", "0.5395", "28.87%", "19.78%", "22.44%", "24.27%"]))
check("v0.11 supplement has S9 sector adjustment with panels A B C", "### Table S9. Sector-composition adjustment" in sup and all(f"**Panel {p}." in sup.split("### Table S9.")[1] for p in ("A", "B", "C")))
check("v0.11 supplement S2 section present with regression sensitivity", "## Supplementary Section S2. Adjustment for sector composition" in sup and "26.59%" in sup and "23.06%" in sup and "19.49 points" in sup)
check("v0.11 supplement S2-S4 preserved", "## Table S2. Complete-report subsets" in sup and "## Table S3. Dispersion of 2024 country shares" in sup and "## Supplementary Table S4. Sensitivity estimators" in sup)
check("v0.11 no stale Table 5 Panel B pointer anywhere", "Table 5 Panel B" not in raw and "Table 5 Panel B" not in sup)
check("v0.11 no Panel C reference anywhere in main", "Panel C" not in raw)
check("v0.11 data availability names repository unchanged", "https://github.com/wangchengxuanjunhui/eurostat-esaw-work-environment" in raw)
check("v0.11 STROBE present tense kept", "the completed STROBE checklist is provided as a supplementary file with this submission" in raw)
check("v0.11 classified-category wording kept", "Shares of the 13 classified working-environment categories used" in abstract and "Unless stated otherwise, shares describe the composition within the 13 classified working-environment categories" in raw)

# 30. v0.11: P0-1 single primary hierarchy, P1-4 date, P1-5 term, P1-6 label, P1-7 caveat, P2-3 novelty
check("v0.11 P0 one primary summary", "One summary was primary for composition: the unweighted country median" in raw)
check("v0.11 P0 primary denominator stated", "computed with the 13-category sum as the primary denominator" in raw)
check("v0.14 P0 reported-total and complete-report sensitivity in S3", "The reported-total denominator and the complete-report subsets were sensitivity analyses rather than primary analyses (Table 4; Supplementary Table S2)." in sup)
check("v0.11 P0 no co-primary wording anywhere", "co-primary" not in raw)
check("v0.11 P1-4 extraction date unified 2026-12-24", "extracted 2026-12-24" in raw and "2026-12-21" not in raw)
check("v0.14 P1-5 no-information share everywhere", "uninformative" not in raw.lower() and raw.count("No-information share (%)") == 4 and "| No-information share (%) |" in raw)
check("v0.11 P1-6 no European aggregate label", "European aggregate" not in raw and "European aggregates" not in raw and "contributing-country aggregate" in raw)
check("v0.11 P1-6 headings updated", "### 3.6 Count-weighted contributing-country aggregates" in raw and "### Table 5. Count-weighted contributing-country aggregate shares" in raw)
check("v0.11 P2-3 novelty softened", "we did not identify a cross-country description" in raw and "has not been reported" not in raw)
check("v0.11 3.4 primary estimator B1 first", all(x in raw for x in ["the primary estimator B1 gave +15.07 percentage points", "estimator B1 gave +9.60 points", "estimator B1 gave \u221218.03 points"]))
check("v0.11 3.4 full-sample A labelled sensitivity", raw.count("(sensitivity estimator A)") >= 1 and "across all 28 pairs (A)" in raw)
sec = json.load(open(SEC, encoding="utf-8"))
_f = sec["composition"]["2024_FAT"]["focus"]
check("v0.11 sector max shift numbers from JSON",
      round(_f["CON"]["max_abs_country_shift"] * 100, 2) == 19.49 and _f["CON"]["max_abs_country"] == "IS"
      and round(_f["PUB"]["max_abs_country_shift"] * 100, 2) == 15.08 and _f["PUB"]["max_abs_country"] == "MT"
      and all(x in raw for x in ["19.49 points in Iceland", "15.08 points in Malta"]))
_reg = sec["regression_sensitivity"]["2024_FAT"]["CON"]
check("v0.11 sector regression numbers from JSON",
      round(_reg["ols_adj_median"] * 100, 2) == 26.59 and round(_reg["wls_count_adj_median"] * 100, 2) == 23.06
      and "ordinary (26.59%) and count-weighted (23.06%) least squares" in raw)
check("v0.11 P1-7 sector stability caveat in discussion", "The standardised estimates are unstable:" in raw and "some one-digit sector counts are small" in raw)
check("v0.11 P1-7 small-count caveat in limitations", "some one-digit sector counts are small and the standardised estimates shift most in small-count countries" in raw)
check("v0.11 Table 3 Panel B note primary/sensitivity", "B1 is the primary estimator" not in raw and "A = observed paired differences over all pairs (sensitivity estimator); B1 = pairs with a fatal 13-category sum of at least 20 (20 pairs in both 2024 and 2014; primary estimator)." in raw)

# 31. v0.12: Table S10 all-13 country table and Table S1 codebook (Gate B v0.10 P1-1, P1-2)
check("v0.12 content kept, draft now v0.14", raw.startswith("> **DRAFT v0.14") and "DRAFT v0.13" not in raw[:200])
check("v0.14 Table S10 cited four times", raw.count("Table S10") == 4, str(raw.count("Table S10")))
check("v0.12 Table S10 cited in 3.2", "Table S10 extends the country-level 2024 table to all 13 working-environment categories in both severity categories, with Wilson 95% intervals." in raw)
check("v0.12 Table 6 note points to Table S10", "Country-level 2024 shares for all 13 working-environment categories in both severity categories, with Wilson 95% intervals, are reported in Table S10." in raw)
check("v0.12 Table S1 codebook cited", "Table_S1_codebook.md" in raw and raw.count("Table_S1_codebook.md") >= 2)
check("v0.12 codebook file exists with 162 column rows", (BASE / "Table_S1_codebook.md").exists() and (BASE / "Table_S1_codebook.md").read_text(encoding="utf-8").count("| `") >= 162)
check("v0.12 Table S10 file exists", (BASE / "Table_S10_country_level_all13_2024.md").exists() and (BASE / "Table_S10_country_level_all13_2024.csv").exists())
check("v0.12 codebook check json zero fails", json.load(open(BASE / "table_s1_codebook_check.json", encoding="utf-8")).get("fails") == [] and json.load(open(BASE / "table_s1_codebook_check.json", encoding="utf-8")).get("codebook_cols") == 162)

# 32. v0.13: Figure 5 Wilson whiskers legend and S5/S6 compression (Gate B v0.10 P1-3, P2-2)
cap = (BASE / "figures" / "Figure5_caption.md").read_text(encoding="utf-8").strip()
check("v0.14 draft marker", raw.startswith("> **DRAFT v0.14") and "DRAFT v0.13" not in raw[:200])
check("v0.13 Figure 5 legend matches caption file", cap in raw)
check("v0.13 Figure 5 legend whiskers clause", "Horizontal whiskers show Wilson 95% intervals for each country share (D_GE4 above the row line, FAT below the row line)." in raw)
check("v0.13 Figure 5 cited with whiskers in 3.6", "with Wilson 95% interval whiskers for each country share (D_GE4 above the row line, FAT below the row line)." in raw)
check("v0.13 3.3 Table S6 now 2014/2024 only", "Table S6 reports the 2014 and 2024 median shares for the leading categories with break-flagged country-years excluded; the annual series is shown in Figure 3." in raw and "Table S6 shows the annual median shares" not in raw)
check("v0.13 Table 5 note S5 pooled pointer", "pooled medians over 2014\u20132024 are in Supplementary Table S5" in raw)
check("v0.13 S5 compressed heading", "### Table S5. Composition of the pooled main sample, 2014-2024 (13-category sum denominator)" in sup)
check("v0.13 S5 has only pooled columns", "| Working environment | Pooled D_GE4 (n = 298) | Pooled FAT (n = 298) |" in sup and "2014 D_GE4 (n = 26)" not in sup)
check("v0.13 S5 13 rows", sup.split("### Table S5.")[1].split("### Table S6.")[0].count("\n| ") == 14)
check("v0.13 S6 compressed heading and 2 rows", "### Table S6. Median shares of the leading working-environment categories, 2014 and 2024" in sup and sup.split("### Table S6.")[1].split("## Supplementary Section S1")[0].count("\n| ") == 3 and "| 2015 |" not in sup and "| 2024 | 28 | 37.95% | 19.28% | 13.83% | 9.82% | 28 | 27.14% | 21.49% | 21.52% | 9.09% |" in sup)
check("v0.13 S6 note keeps range and 2020 caveat", "ranged from 35.16% (2022) to 40.28% (2019)" in sup and "2020 is therefore not tabulated or interpreted" in sup)
check("v0.14 supplement intro v0.14", "supplementary tables of the manuscript (v0.14)" in sup and "In v0.13, Table S5 was reduced" in sup and "Supplementary Section S3 was added" in sup)


# 33. v0.14: Table 7 eight-category country table, B1 leads the Discussion, compressed 2.3/3.5, S3, Table 6 DK/IE note (Gate B v0.13 P1-1, P1-2, P1-3, P2-2)
check("v0.14 Table 7 heading", "### Table 7. Country-level 2024 shares of the eight leading working-environment categories with Wilson 95% intervals and denominators (main sample, 28 countries, 13-category sum denominator)" in raw)
check("v0.14 Table 7 cited in 3.2", "Table 7 gives the country-level 2024 shares of the eight leading categories in both severity categories for all 28 countries, with Wilson 95% intervals and denominators." in raw)
_t7 = raw.split("### Table 7.")[1].split("## Figure legends")[0]
_pa, _pb = _t7.split("**Panel B.")
check("v0.14 Table 7 Panel A 28 rows", len([l for l in _pa.split("\n") if l.startswith("| ") and not l.startswith("| Country")]) == 28)
check("v0.14 Table 7 Panel B 28 rows", len([l for l in _pb.split("\n") if l.startswith("| ") and not l.startswith("| Country")]) == 28)
_t10s = json.load(open(BASE / "table_s10_all13_data.json", encoding="utf-8"))
_top8 = ["IND", "SERV", "PUB", "CON", "HLTH", "AGR", "HOM_IN", "SPRT"]
def _cell(c):
    return f"{c['share']*100:.1f} ({c['lo']*100:.1f}\u2013{c['hi']*100:.1f})"
_ok = True
for _sev, _blk in (("FAT", _pa), ("D_GE4", _pb)):
    for _l in _blk.split("\n"):
        if not _l.startswith("| ") or _l.startswith("| Country"):
            continue
        _cs = [x.strip() for x in _l.strip().strip("|").split("|")]
        _g = _cs[0].replace("\u2020", "")
        _r = _t10s["rows"][_sev][_g]
        if int(_cs[1]) != _r["total"] or int(_cs[2]) != _r["sum13"] or abs(float(_cs[3]) - _r["ninfo_share"] * 100) > 0.06:
            _ok = False
        for _c, _cellv in zip(_top8, _cs[4:]):
            if _cellv != _cell(_r["categories"][_c]):
                _ok = False
check("v0.14 Table 7 every cell matches table_s10_all13_data.json", _ok)
check("v0.14 Table 7 daggers only on FAT small-count countries", all((g + "\u2020") in _pa for g in ["CY", "DK", "EE", "IE", "IS", "LU", "MT", "SI"]) and all("\u2020" not in l for l in _pb.split("\n") if l.startswith("| ")))
check("v0.14 Table 7 note lists remaining five categories", all(x in _t7 for x in ["WTR, OTH, AIR, UNDGRD and HPR", "reported in Table S10", "three focus categories with fatal counts are listed in Table 6"]))
check("v0.14 Discussion leads with B1", "the primary paired estimator (B1, the 20 pairs with a fatal 13-category sum of at least 20) showed that the fatal profile exceeded the non-fatal profile by 15.07 percentage points for public areas and 9.60 points for construction sites, and was 18.03 points lower for industrial premises" in raw)
check("v0.14 Discussion labels A sensitivity", "in the full-sample sensitivity estimator (A, all 28 pairs), the corresponding differences were +13.95 points for public areas, +10.86 for construction sites and \u221216.70 for industrial premises" in raw)
_dp1 = raw.split("## 4. Discussion")[1].split("\n\n")[1]
check("v0.14 Discussion first paragraph B1 number before A number", _dp1.find("15.07") >= 0 and _dp1.find("15.07") < _dp1.find("13.95"))
check("v0.14 Discussion second paragraph labels A", "the full-sample median estimator A (+13.95, +10.86 and \u221216.70 points)" in raw)
check("v0.14 Table 6 note names DK and IE denominators", "Denmark (reported total 32, 13-category sum 15, no-information share 53.1%) and Ireland (reported total 29, 13-category sum 4, no-information share 86.2%) are the two countries whose 13-category sum is below 20 while the reported total is not; their fatal shares rest on 15 and 4 classified accidents." in raw)
check("v0.14 2.3 sensitivity list moved out of main", "Sensitivity analyses covered the alternative reported-total denominator" not in raw and "Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1." in raw)
check("v0.14 3.5 sensitivity paragraph compressed", "With a minimum of 20 fatal accidents in 2024 (22 countries), the differences were +15.07 points for public areas (CI 12.04\u201319.33; 20 positive, 2 negative; p = 0.0001)" not in raw and "The paired differences were stable across sensitivity analyses (Table 4). With the reported-total denominator in 2024 (28 pairs), the FAT minus D_GE4 difference was +13.25 points for public areas, +9.02 for construction sites and \u221216.41 for industrial premises" in raw)
check("v0.14 3.5 keeps fixed-panel and sector numbers", all(x in raw for x in ["39.07%", "17.24%", "28.57%", "+17.34", "\u221212.90", "+15.78", "+7.23", "\u221212.56"]))
check("v0.14 S3 heading and moved definitions in supplement", "## Supplementary Section S3. Estimator definitions and sensitivity analyses" in sup and "The reported-total denominator and the complete-report subsets were sensitivity analyses rather than primary analyses (Table 4; Supplementary Table S2)." in sup and "Dispersion of the 2024 country shares around the count-weighted aggregate was summarised by the median absolute deviation" in sup and "One-digit NACE Rev. 2 sector counts were retrieved from the same dataset for 2014 and 2024 on 24 December 2026" in sup)
check("v0.14 supplement intro with S3", "## Supplementary Section S3" in sup and "Supplementary Sections S1 to S3" in sup)
check("v0.14 abstract 200 words unchanged", nwords == 200, str(nwords))

print("FAILURES:", fail)
sys.exit(0 if fail == 0 else 1)

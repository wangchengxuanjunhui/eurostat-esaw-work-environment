# -*- coding: utf-8 -*-
"""Gate checks for Manuscript_draft_v0.9.md (round-010 candidate 1, Safety Science format)."""
import io, json, re, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
MD = BASE / "Manuscript_draft_v0.9.md"
S2 = BASE.parent / "阶段2-Eurostat作业环境"
RES = S2 / "results_stage2.json"
DISP = S2 / "results_dispersion_v03.json"
SMALL = S2 / "results_smallcount_v04.json"
REP = S2 / "results_repeated_v05.json"
CR = S2 / "results_complete_reporting_v06.json"
SEC = S2 / "results_sector_adjust_v08.json"

raw = io.open(MD, encoding="utf-8").read()
text = raw.replace("\u2212", "-").replace("\u2013", "-")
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
check("abstract has random-effects pooled values", "random-effects pooled 29.5%, 22.7%, 22.5%" in abstract)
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
check("draft marker present", "DRAFT v0.9" in raw)
check("Safety Science format note present", "Safety Science" in raw)
check("declarations completed (no placeholders remain)", "[To be completed" not in raw and "[To be confirmed" not in raw)
check("10 tables present", len(re.findall(r"^### Table \d+\.", raw, re.M)) == 10, str(len(re.findall(r"^### Table \d+\.", raw, re.M))))
check("5 figure legends present", len(re.findall(r"^\*\*Figure \d+\.\*\*", raw, re.M)) == 5, str(len(re.findall(r"^\*\*Figure \d+\.\*\*", raw, re.M))))
check("no leftover TODO/TBD beyond author placeholders", "TODO" not in raw and "TBD" not in raw)

# 11. v0.3 P0-B / P2-C revision checks retained
check("v0.3: 'was not possible' removed", "was not possible" not in raw)
check("v0.7: sector limitation statement replaces old NACE scope sentence", "do not adjust for national industry mix or employment structure" not in raw and "used one-digit sector counts of recorded accidents rather than employment" in raw)
check("v0.3: extraction restricted to nace_r2 = TOTAL stated", raw.count("nace_r2 = TOTAL") >= 3, str(raw.count("nace_r2 = TOTAL")))
check("v0.3: negative residual handling stated", "negative by construction" in raw)
check("Table S1 cited 5 times (4 body + header)", raw.count("Table S1") == 5, str(raw.count("Table S1")))

# 12. v0.4 P1-C dispersion
check("section 3.7 present", "### 3.7 Pooled paired differences accounting for repeated country-years" in raw)
check("section 3.8 present", "### 3.8 Small fatal counts, random-effects pooled shares and complete-report subsets" in raw)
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
check("v0.5 limitations: co-primary sentence present", "random-effects logit pooling was therefore reported as a co-primary estimator" in raw)
check("v0.4 discussion: repeated-observation sentence present", "Accounting for repeated country-years within countries left the pooled contrast unchanged" in raw)

# 17. tables 8-9 structure (v0.7: old Table 8 and 10 moved to supplementary; old Table 9 renumbered Table 8)
check("Table 8 (pooled repeated-observation) has 13 category rows", raw.split("### Table 8.")[1].split("### Table 9.")[0].count("\n| ") >= 13)
check("Table 9 sector adjustment has Panels A, B and C", "### Table 9. Sector-composition adjustment" in raw and all(f"**Panel {p}." in raw.split("### Table 9.")[1] for p in ("A", "B", "C")))
check("Table 9 has Panel B rows for 2024 and 2014 FAT and D_GE4", raw.split("### Table 9.")[1].split("## Figure legends")[0].count("\n| ") >= 25)
check("old Table 8 dispersion heading removed; v0.9 Table 10 present", "### Table 8. Dispersion" not in raw and "### Table 10. Country-level 2024 shares" in raw)
check("tables 8-9 cited in text and old refs removed", "Table 8 reports the pooled" in raw and "(Table 9)" in raw and "Table S2 summarises" in raw and "(Table S3; Figure 5)" in raw and "Table 9 reports" not in raw and "Table 10 summarises" not in raw)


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
          and val in text and f"{lo}-{hi}" in text and i2 in text)
check("P1-A Table 2 Panel C present with 6 category rows",
      "**Panel C. Random-effects pooled logit share for 2024 fatal accidents" in raw
      and raw.split("**Panel C.")[1].split("### Table 3.")[0].count("\n| ") >= 6)
check("P1-A Panel C cited in methods and results", raw.count("Table 2 Panel C") >= 2, str(raw.count("Table 2 Panel C")))
check("P1-A co-primary wording in methods", "was reported as a co-primary estimator for fatal composition" in raw)
check("P1-A sensitivity does not replace co-primary summaries", "did not replace the country medians, the count-weighted aggregates or the random-effects pooled shares" in raw)

# 20. v0.5 P1-E count-weighting boundary
check("P1-E methods caveat", "not an employment- or population-weighted average" in raw)
check("P1-E reasons no exposure denominator", "the extraction carries no exposure denominator" in raw)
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
check("P1-1 Table 5 Panel B present (v0.7 co-primary A and B1 only)", "**Panel B. Co-primary paired-difference estimators for the three primary outcomes" in raw)
tb = raw.split("### Table 5.")[1].split("### Table 6.")[0]
check("P1-1 Panel B has 6 data rows", tb.split("**Panel B.")[1].count("\n| P") == 6, str(tb.split("**Panel B.")[1].count("\n| P")))
check("P1-1 Table 5 Panel B cited in methods and 3.8", raw.count("Table 5 Panel B") >= 2, str(raw.count("Table 5 Panel B")))
check("v0.7 Panel B simplified: B2/C/D columns removed from main Panel B", "B2: fatal reported total" not in tb and "C: Dirichlet-shrunk median (" not in tb and "D: random-effects pooled mean (" not in tb and "Table S4" in tb)
for cat in ("PUB", "CON", "IND"):
    for yr in ("2024", "2014"):
        v = p07["paired"][yr]["cats"][cat]
        for k, mc in (("fat_sum13_ge20", "B1"), ("shrunk", "C"), ("dl_raw", "D")):
            val = v[k]["mean"] if k == "dl_raw" else v[k]["median"]
            s = f"{val*100:+.2f}"
            check(f"P1-1 {mc} {cat} {yr} {s} in text", s in text)
check("P1-1 co-primary wording in methods", "two estimators were reported as co-primary" in raw)
check("P1-1 B1 subset described as 20 pairs", "20 pairs in both 2024 and 2014" in raw)
check("P1-1 2014 CON DL interval includes zero stated", "the 2014 construction-site interval included zero under random-effects pooling" in raw)

# 23. v0.6 P1-2 small-count list reconciliation
check("P1-2 3.1 TOTAL vs SUM13 threshold lists", "under the 13-category fatal sum the corresponding counts were five countries (CY, IE, IS, LU, MT) and eight (CY, DK, EE, IE, IS, LU, MT, SI)" in raw)
check("P1-2 3.8 six vs eight denominators", "whereas 6 of 28 had a reported fatal total below 20 (CY, EE, IS, LU, MT, SI)" in raw and "6 of 26 countries had a 13-category sum below 20 (CY, DK, EE, LU, MT, NO) and 4 had a reported fatal total below 20 (CY, EE, LU, MT)" in raw)
check("P1-2 DK and IE bridge values", "Denmark (reported total 32, 13-category sum 15)" in raw and "Ireland (reported total 29, 13-category sum 4)" in raw)

# 24. v0.6 P1-3 year fixed-effects test distinguished from 2014-2024 paired change
check("P1-3 year test explanation in 3.7", "so the year test reflects variation among the eleven annual samples" in raw)
check("P1-3 annual CON means 6.32/6.65/14.04/7.39/13.93", "6.32 points in 2014, 6.65 in 2016, 14.04 in 2022, 7.39 in 2023 and 13.93 in 2024" in text)
check("P1-3 Table 9 footnote qualifies year test", "does not test the single 2014-to-2024 paired change reported in Section 3.5" in raw)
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
check("v0.7 P1-1 discussion reports 20-pair subset", "Among the 20 pairs with a fatal 13-category sum of at least 20, the differences were +15.07 points for public areas" in raw)

check("v0.7 P1-2 Table 1 reported total thresholds", "| 2024 countries with reported fatal total <10 / <20 / <30 | 4 / 6 / 11 |" in raw)
check("v0.7 P1-2 Table 1 13-category sum thresholds", "| 2024 countries with fatal 13-category sum <10 / <20 / <30 | 5 / 8 / 14 |" in raw)
check("v0.7 P1-2 Table 1 footnote explains denominator", "Fatal count thresholds use the reported fatal total unless the row refers to the 13-category fatal sum" in raw)

check("v0.7 P1-3 Figure 5 legend present", "**Figure 5.** Country-level shares of the three focus working-environment categories in 2024" in raw)
check("v0.7 P1-3 Figure 5 cited in Results 3.6", "Figure 5 plots the 28 country-level D_GE4 and FAT shares" in raw)
check("v0.7 P1-3 Figure 5 legend has panels A/B/C", "A: public areas (PUB). B: construction sites (CON). C: industrial premises (IND)." in raw)

check("v0.7 P1-4 section 3.9 present", "### 3.9 Adjustment for sector composition" in raw)
check("v0.7 P1-4 sector mix numbers", all(pct(smf[k]["median"]) in text for k in ("AGR", "IND", "CON", "TRADE", "BUS", "PUBLIC"))
      and all(pct(smg[k]["median"]) in text for k in ("AGR", "IND", "CON", "TRADE", "BUS", "PUBLIC")))
check("v0.7 P1-4 adjusted FAT medians 29.51/20.48/20.81", all(pct(c2f[k]["adj_median"]) in text for k in ("PUB", "CON", "IND")))
check("v0.7 P1-4 adjusted D_GE4 medians 34.91/10.70/13.88", all(pct(c2g[k]["adj_median"]) in text for k in ("IND", "CON", "PUB")))
check("v0.7 P1-4 rank correlations 0.926/0.777/0.902 and 0.965/0.904/0.813",
      all(f"{c2f[k]['spearman_obs_adj']:.3f}" in text for k in ("PUB", "CON", "IND"))
      and all(f"{c2g[k]['spearman_obs_adj']:.3f}" in text for k in ("PUB", "CON", "IND")))
check("v0.7 P1-4 adjusted paired 2024 +15.78/+7.23/-12.56 with CIs and same-sign counts",
      f"{pd2['adjusted']['PUB']['median']*100:+.2f}" == "+15.78" and f"{pd2['adjusted']['CON']['median']*100:+.2f}" == "+7.23"
      and f"{pd2['adjusted']['IND']['median']*100:+.2f}" == "-12.56"
      and all(s in text for s in ["15.78", "11.44", "19.30", "7.23", "5.76", "13.71", "12.56", "16.32", "7.90"])
      and "25 of 28 countries in the same direction" in raw and "26 of 28" in raw)
check("v0.7 P1-4 adjusted paired 2014 +18.18/+8.54/-15.89", f"{pd1['adjusted']['PUB']['median']*100:+.2f}" == "+18.18" and f"{pd1['adjusted']['CON']['median']*100:+.2f}" == "+8.54" and f"{pd1['adjusted']['IND']['median']*100:+.2f}" == "-15.89" and all(s in text for s in ["+18.18", "+8.54", "15.89"]))
check("v0.7 P1-4 regression sensitivity 26.59/23.06 within 3.18",
      f"{r2f['CON']['ols_adj_median']*100:.2f}" == "26.59" and f"{r2f['CON']['wls_count_adj_median']*100:.2f}" == "23.06"
      and "26.59" in text and "23.06" in text and "within 3.18 points" in text)
check("v0.7 P1-4 methods sector paragraph", "a sector-composition adjustment was added as a sensitivity analysis" in raw and "indirect standardisation" in raw)
check("v0.7 P1-4 Table 6 sector-adjusted rows", "| 2024 sector-composition adjusted | 28 | +15.78 | +7.23 | \u221212.56 | \u2014 |" in raw and "| 2014 sector-composition adjusted | 26 | +18.18 | +8.54 | \u221215.89 | \u2014 |" in raw)
check("v0.7 P1-4 Table 9 panels A/B/C and footnote", "### Table 9. Sector-composition adjustment" in raw and "Indirect standardisation: adjusted share = observed share minus" in raw)
check("v0.7 P1-4 discussion sector sentence", "Adjustment for sector composition left the three primary differences in the same direction" in raw)
check("v0.7 P1-4 conclusions sector sentence", "Adjustment for sector composition left these differences in the same direction" in raw)

check("v0.7 P1-5 supplementary file S2-S4 exists", (BASE / "Eurostat_WorkEnv_Supplementary_Tables_S2_S4.md").exists())
sup_txt = io.open(BASE / "Eurostat_WorkEnv_Supplementary_Tables_S2_S4.md", encoding="utf-8").read() if (BASE / "Eurostat_WorkEnv_Supplementary_Tables_S2_S4.md").exists() else ""
check("v0.7 P1-5 supplementary has Table S2 complete-report", "Table S2. Complete-report subsets" in sup_txt and "Complete-report subsets: composition in 2024" in sup_txt)
check("v0.7 P1-5 supplementary has Table S3 dispersion", "Table S3. Dispersion of 2024 country shares" in sup_txt and "Dispersion of 2024 country shares around" in sup_txt)
check("v0.7 P1-5 supplementary has Table S4 sensitivity estimators", "Table S4. Sensitivity estimators" in sup_txt and "B2: fatal reported total" in sup_txt and "Dirichlet-shrunk median" in sup_txt and "random-effects pooled mean" in sup_txt)
check("v0.7 P1-5 Table S2-S4 cited in main text", "Table S2" in raw and "Table S3" in raw and "Table S4" in raw)

check("v0.7 P2-2 Table 2 Panel C note on zero median and non-zero pooled share", "For HLTH the country median is 0.00% while the pooled share is 1.8%" in raw)
check("v0.7 P2-2 Table 2 Panel C note wording", "the country median describes the typical country and the pooled share describes the pooled distribution" in raw)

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
check("v0.8 conclusions attenuated wording", "Adjustment for sector composition left these differences in the same direction and attenuated the construction-site contrast from 10.86 to 7.23 points." in raw)
check("v0.8 causal explained-part wording removed", "explained part of the construction-site contrast" not in raw)
check("v0.8 unbalanced sample sentence in 2.2", "The main sample is therefore an unbalanced country-year sample: a country contributes to a given year when its reported total and 13-category sum are both positive, so the 2014 and 2024 samples cover different country sets (26 and 28 countries, 25 valid in both years), and a fixed panel of the 25 countries valid in both years is analysed as a sensitivity analysis (Section 2.3)." in raw)
check("v0.8 Table S1 count still 5", raw.count("Table S1") == 5, str(raw.count("Table S1")))
check("v0.9 10 tables and 5 figure legends", len(re.findall(r"^### Table \d+\.", raw, re.M)) == 10 and len(re.findall(r"^\*\*Figure \d+\.\*\*", raw, re.M)) == 5)

# 29. v0.9 items: Table 10 in main text, STROBE present tense, classified-category wording, sector sample size/stability
check("v0.9 Table 10 in main text and cited", "### Table 10. Country-level 2024 shares" in raw and "Table 10 lists the country-level 2024 shares" in raw)
check("v0.9 Table 10 content matches source file", io.open(BASE / "Table_10_country_level_2024.md", encoding="utf-8").read().strip() in raw)
check("v0.9 Table 10 panel A 28 country rows", raw.split("### Table 10.")[1].split("## Figure legends")[0].split("**Panel B.")[0].count("\n| ") >= 29)
check("v0.9 Table 10 panel B 28 country rows", raw.split("### Table 10.")[1].split("## Figure legends")[0].split("**Panel B.")[1].count("\n| ") >= 29)
tab10 = json.load(open(BASE / "table10_data.json", encoding="utf-8")) if (BASE / "table10_data.json").exists() else {}
check("v0.9 Table 10 source json 28x2 panels", isinstance(tab10, dict) and len(tab10.get("rows", {})) == 2 and all(len(v) == 28 for v in tab10["rows"].values()))
check("v0.9 STROBE statement present tense", "the completed STROBE checklist is provided as a supplementary file with this submission" in raw and "will accompany" not in raw)
check("v0.9 abstract classified-category wording", "Shares of the 13 classified working-environment categories used" in abstract)
check("v0.9 2.1 classified-category definition", "Unless stated otherwise, shares describe the composition within the 13 classified working-environment categories" in raw)
check("v0.9 discussion classified-category wording", "Because these shares describe the composition within the 13 classified working-environment categories" in raw)
check("v0.9 sector sample size sentence", "The sector counts covered 26 countries in 2014 and 28 in 2024" in raw and "no country below 0.95" in raw)
check("v0.9 sector stability numbers 3.58/1.89/2.91", all(x in raw for x in ["3.58", "1.89", "2.91", "19.49", "10.27", "15.08", "0.777", "0.902", "0.926"]))
check("v0.9 sector stability from results json", abs(sec["composition"]["2024_FAT"]["focus"]["CON"]["median_abs_country_shift"] - 0.035768) < 1e-6 and abs(sec["composition"]["2024_FAT"]["focus"]["IND"]["median_abs_country_shift"] - 0.018929) < 1e-6 and abs(sec["composition"]["2024_FAT"]["focus"]["PUB"]["median_abs_country_shift"] - 0.029149) < 1e-6 and sec["coverage"]["2024_FAT"]["n"] == 28 and sec["coverage"]["2014_FAT"]["n"] == 26 and sec["coverage"]["2024_FAT"]["below_0_95"] == [])

print("FAILURES:", fail)
sys.exit(0 if fail == 0 else 1)

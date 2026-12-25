# -*- coding: utf-8 -*-
"""Generate Supplementary Table S18 for manuscript v0.28 (Gate B v0.27 P1-1, P2-2).

Changes vs v0.27 table:
- Add exact sign-test p values (two-sided, zeros excluded) to Panel A and Panels B/C,
  so the Section 3.5 pointer now matches the table content (P1-1).
- Add the 25-country fixed-panel 2024 median shares and the 2014 to 2024 direction
  agreement (10 of 13 categories; Spearman rho = 0.962) to Panel D, moved out of the
  main-text Section 3.5 sensitivity paragraph (P2-2).
Reads only results_change_restricted_v027.json and the frozen stage-2 results notes
(结果.md sections 8.6 and 8.7) for the moved fixed-panel numbers.
"""
import io
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S2 = BASE / "阶段2-Eurostat作业环境"
S3 = BASE / "阶段3-Eurostat作业环境"
R = json.load(open(S2 / "results_change_restricted_v027.json", encoding="utf-8"))
NOTES = io.open(S2 / "结果.md", encoding="utf-8").read()

ORDER = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
NAME = {
    "IND": "industrial premises", "CON": "construction sites", "AGR": "agricultural areas",
    "SERV": "commercial services and office areas", "HLTH": "health and medical facilities",
    "PUB": "public areas", "HOM_IN": "residential areas", "SPRT": "sports facilities",
    "AIR": "air or high altitude", "UNDGRD": "underground", "WTR": "water or water-related locations",
    "HPR": "high-pressure environments", "OTH": "other locations not elsewhere classified",
}

fails = []


def need(cond, msg):
    if not cond:
        fails.append(msg)
    return cond


def fn(x):
    return f"{x:.2f}".replace("-", "\u2212")


def row(cells):
    return "| " + " | ".join(cells) + " |"


rp = R["restricted_panel"]
M2 = R["mdc_restricted"]["S2"]
M3 = R["mdc_restricted"]["S3"]
SM2 = R["summary"]["S2_D_GE4_IND_restricted"]
SM3 = R["summary"]["S3_FAT_CON_restricted"]

# fixed 25-country panel 2024 median shares (stage-2 notes 8.6) and direction agreement (8.7)
FIXED_LINE = (
    "- 25 国共同面板 2024 年：D_GE4 PUB 13.21%，CON 9.81%，IND 39.07%，AGR 3.54%，SERV 17.24%，HLTH 5.77%。"
    "FAT PUB 28.57%，CON 20.00%，IND 21.88%，AGR 9.17%，SERV 3.80%，HLTH 0.00%。"
)
need(FIXED_LINE in NOTES, "fixed panel 2024 median line in stage-2 notes")
need("13 类 2014 与 2024 配对差中位符号一致 10 类，Spearman ρ=0.962。" in NOTES, "fixed panel direction agreement line in stage-2 notes")

lines = []
lines.append("# Supplementary Table S18. Restricted complete-report paired panel: 2014 to 2024 change in working-environment shares for all 13 categories (% points)")
lines.append("")
lines.append(
    "**Note.** The paired change is the 2024 share minus the 2014 share within a country on the 13-category sum denominator, in percentage points. "
    "The primary 2014 to 2024 change analysis uses the restricted complete-report paired panel: countries meeting the complete-report criteria in both 2014 and 2024 (clean_ge4 for D_GE4, n = 22; clean_fat for FAT, n = 13). "
    "The D_GE4 panel excludes DK, FR and NO from the 25 countries valid in both years, and the FAT panel excludes CY, DK, EE, FR, HR, IE, IT, LU, MT, NO, SI and SK. "
    "Median, Q1 and Q3 use the index-based quartile method. The 95% and 90% intervals are whole-country bootstrap intervals (2,000 resamples, seed 20261224). "
    "Wilcoxon p is the two-sided Wilcoxon signed-rank test with normal approximation and tie correction, BH q is the Benjamini-Hochberg value within the 13 categories, and Sign-test p is the exact two-sided sign test on the non-zero paired changes (zero differences excluded, n_nonzero as in the analysis file). "
    "Observed median, 95% CI and 90% CI are shown to two decimals. s is the observed standard deviation of the paired changes. "
    "MDC_W is the minimum detectable change of the Wilcoxon signed-rank test from 2,000 simulations (seed 20261226) under Normal(delta, s) with the panel n, two-sided alpha = 0.05 and 80% power, MDC_W Bonferroni repeats this at alpha = 0.05/13, MDC_t is the paired t formula and MDC_sign is the exact two-sided sign test under the same design model. "
    "The 90% CI is an observed uncertainty interval and the last column of Panel A is its larger absolute endpoint with no equivalence interpretation and no formal equivalence test. "
    "The 25-country fixed-panel sensitivity estimates and minimum detectable changes are reported in Supplementary Table S16. "
    "Source: Eurostat ESAW hsw_ph3_02, extracted 2026-12-24. Derivation script: analyze_change_restricted_v027.py."
)
lines.append("")
need(rp["D_GE4"]["n_pairs"] == 22 and rp["FAT"]["n_pairs"] == 13, "panel sizes")
need(rp["D_GE4"]["dropped_from_fixed25"] == ["DK", "FR", "NO"], "D_GE4 dropped")
need(rp["FAT"]["dropped_from_fixed25"] == ["CY", "DK", "EE", "FR", "HR", "IE", "IT", "LU", "MT", "NO", "SI", "SK"], "FAT dropped")
need(M2["n"] == 22 and abs(M2["observed_median_pp"] + 0.26) < 1e-9, "S2 mdc")
need(M3["n"] == 13 and abs(M3["observed_median_pp"] - 0.25) < 1e-9, "S3 mdc")
need(SM2["sign_test"]["p_two_sided"] == 1.0 and SM3["sign_test"]["p_two_sided"] == 1.0, "S2/S3 sign test p")

# Panel A
lines.append("**Panel A. Primary secondary outcomes S2 and S3 and the largest median changes**")
lines.append("")
lines.append("| Outcome | Severity | Category | n | Observed median (points) | 95% CI | 90% CI | s | MDC_t | MDC_W | MDC_W Bonferroni | MDC_sign | Sign-test p | Larger absolute 90% CI endpoint |")
lines.append("|---|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---:|")
lines.append(row(["S2 non-fatal industrial premises change", "D_GE4", "industrial premises (IND)",
                  str(M2["n"]), fn(M2["observed_median_pp"]),
                  f"{fn(M2['ci95_pp'][0])} to {fn(M2['ci95_pp'][1])}",
                  f"{fn(M2['ci90_pp'][0])} to {fn(M2['ci90_pp'][1])}",
                  fn(M2["sd_pp"]), fn(M2["mdc_t_80_pp"]), fn(M2["mdc_wilcoxon_80_pp"]),
                  fn(M2["mdc_wilcoxon_80_bonf_pp"]), fn(M2["mdc_sign_80_pp"]),
                  f"{SM2['sign_test']['p_two_sided']:.4f}",
                  fn(M2["larger_abs_ci90_endpoint_pp"])]))
dmax = R["summary"]["D_GE4_largest_median_change"]
v = rp["D_GE4"]["categories"][dmax]
lines.append(row(["Largest D_GE4 median change", "D_GE4", f"{NAME[dmax]} ({dmax})",
                  str(v["n"]), fn(v["median_pp"]),
                  f"{fn(v['ci95_pp'][0])} to {fn(v['ci95_pp'][1])}",
                  f"{fn(v['ci90_pp'][0])} to {fn(v['ci90_pp'][1])}",
                  fn(v["sd_pp"]), "—", "—", "—", "—",
                  f"{v['sign_test']['p_two_sided']:.4f}", "—"]))
lines.append(row(["S3 fatal construction sites change", "FAT", "construction sites (CON)",
                  str(M3["n"]), fn(M3["observed_median_pp"]),
                  f"{fn(M3['ci95_pp'][0])} to {fn(M3['ci95_pp'][1])}",
                  f"{fn(M3['ci90_pp'][0])} to {fn(M3['ci90_pp'][1])}",
                  fn(M3["sd_pp"]), fn(M3["mdc_t_80_pp"]), fn(M3["mdc_wilcoxon_80_pp"]),
                  fn(M3["mdc_wilcoxon_80_bonf_pp"]), fn(M3["mdc_sign_80_pp"]),
                  f"{SM3['sign_test']['p_two_sided']:.4f}",
                  fn(M3["larger_abs_ci90_endpoint_pp"])]))
fmax = R["summary"]["FAT_largest_median_change"]
v = rp["FAT"]["categories"][fmax]
lines.append(row(["Largest FAT median change", "FAT", f"{NAME[fmax]} ({fmax})",
                  str(v["n"]), fn(v["median_pp"]),
                  f"{fn(v['ci95_pp'][0])} to {fn(v['ci95_pp'][1])}",
                  f"{fn(v['ci90_pp'][0])} to {fn(v['ci90_pp'][1])}",
                  fn(v["sd_pp"]), "—", "—", "—", "—",
                  f"{v['sign_test']['p_two_sided']:.4f}", "—"]))
lines.append("")
need(dmax == "HLTH" and fmax == "AGR", f"largest {dmax}/{fmax}")

# Panels B and C
for sev, title in (("D_GE4", "**Panel B. All 13 categories, non-fatal accidents (D_GE4), n = 22**"),
                   ("FAT", "**Panel C. All 13 categories, fatal accidents (FAT), n = 13**")):
    lines.append(title)
    lines.append("")
    lines.append("| Working-environment category | Code | Observed median (points) | Q1 to Q3 | 95% CI | 90% CI | Up / Down / Unchanged | s | Wilcoxon p | Sign-test p | BH q |")
    lines.append("|---|---|---:|---|---|---|---|---:|---:|---:|---:|")
    for cat in ORDER:
        x = rp[sev]["categories"][cat]
        lines.append(row([NAME[cat], cat, fn(x["median_pp"]),
                          f"{fn(x['q1_pp'])} to {fn(x['q3_pp'])}",
                          f"{fn(x['ci95_pp'][0])} to {fn(x['ci95_pp'][1])}",
                          f"{fn(x['ci90_pp'][0])} to {fn(x['ci90_pp'][1])}",
                          f"{x['n_up']}/{x['n_down']}/{x['n_zero']}",
                          fn(x["sd_pp"]), f"{x['wilcoxon']['p_two_sided']:.4f}",
                          f"{x['sign_test']['p_two_sided']:.4f}",
                          f"{x['q_wilcoxon_bh']:.4f}"]))
    lines.append("")

# Panel D: fixed 25 sensitivity reference
lines.append("**Panel D. 25-country fixed-panel sensitivity reference (all countries valid in both 2014 and 2024)**")
lines.append("")
lines.append("| Outcome | Severity | n | Observed median (points) | 95% CI | Wilcoxon p | MDC_W (80% power) |")
lines.append("|---|---|---:|---:|---|---:|---:|")
f2 = R["fixed25_reference"]["D_GE4_IND"]
f3 = R["fixed25_reference"]["FAT_CON"]
lines.append(row(["S2 non-fatal industrial premises change", "D_GE4", str(f2["n"]), fn(f2["median"] * 100),
                  f"{fn(f2['ci95'][0] * 100)} to {fn(f2['ci95'][1] * 100)}",
                  f"{f2['wilcoxon_p']:.4f}", "2.42"]))
lines.append(row(["S3 fatal construction sites change", "FAT", str(f3["n"]), fn(f3["median"] * 100),
                  f"{fn(f3['ci95'][0] * 100)} to {fn(f3['ci95'][1] * 100)}",
                  f"{f3['wilcoxon_p']:.4f}", "7.24"]))
lines.append("")
lines.append(
    "The 25-country fixed panel is retained as a sensitivity analysis. Its observed median changes and 95% CIs are shown above and its minimum detectable changes are 2.42 and 7.24 percentage points for S2 and S3, with the full table of 25-country fixed-panel changes reported in Supplementary Table S16. "
    "The fixed-panel estimates differ from the restricted complete-report panel estimates because the fixed panel includes country-years with a no-information share above 20% or, for fatal accidents, fewer than 20 classified fatal accidents. "
    "The 2024 fixed-panel median shares were 39.07% for industrial premises, 17.24% for commercial services and office areas, 13.21% for public areas, 9.81% for construction sites, 5.77% for health and medical facilities and 3.54% for agricultural areas in D_GE4, and 28.57% for public areas, 20.00% for construction sites, 21.88% for industrial premises, 9.17% for agricultural areas, 3.80% for commercial services and office areas and 0.00% for health and medical facilities in FAT. "
    "The 2014 and 2024 paired differences had the same sign in 10 of 13 categories (Spearman ρ = 0.962)."
)
lines.append("")

out = S3 / "Eurostat_WorkEnv_Supplementary_Table_S18.md"
text = "\n".join(lines) + "\n"
need(text.count("| industrial premises | IND |") == 2, "two IND rows (Panel B and C)")
need(text.count("| yes") == 0, "no yes markers")
need(text.count("−0.26") >= 1 and text.count("2.63") >= 1 and text.count("4.80") >= 1, "key numbers")
need(text.count("Sign-test p") == 4, "sign-test note and headers Panel A, B, C")
need(text.count("| industrial premises | IND | −0.26 | −2.87 to 2.75 | −2.51 to 2.05 | −2.14 to 1.34 | 11/11/0 | 4.13 | 0.7332 | 1.0000 | 0.8519 |") == 1, "Panel B IND row with sign test")
need(text.count("Sign-test p is the exact two-sided sign test") == 1, "sign test note")
need(text.count("The 2024 fixed-panel median shares were 39.07% for industrial premises") == 1, "fixed panel median sentence")
need(text.count("Spearman ρ = 0.962") == 1, "fixed panel spearman")
need(text.count("34.35") == 0 and text.count("28.57%") == 1, "reported-total median shares not in S18; fixed FAT share once")
if fails:
    print("FAILS:", fails)
    raise SystemExit(1)
io.open(out, "w", encoding="utf-8").write(text)
print("written", out, len(text))

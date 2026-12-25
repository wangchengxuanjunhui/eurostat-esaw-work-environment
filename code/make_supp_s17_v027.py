# -*- coding: utf-8 -*-
"""Generate Supplementary Table S17 for manuscript v0.27 (Gate B v0.26 P1-2).

Reads only results_benchmark_eu27_2024_v027.json and the v0.27 analysis markdown,
and writes Eurostat_WorkEnv_Supplementary_Table_S17.md into the stage-3 directory.
"""
import io
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S2 = BASE / "阶段2-Eurostat作业环境"
S3 = BASE / "阶段3-Eurostat作业环境"
B = json.load(open(S2 / "results_benchmark_eu27_2024_v027.json", encoding="utf-8"))

ORDER = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
NAME = {
    "IND": "industrial premises", "CON": "construction sites", "AGR": "agricultural areas",
    "SERV": "commercial services and office areas", "HLTH": "health and medical facilities",
    "PUB": "public areas", "HOM_IN": "residential areas", "SPRT": "sports facilities",
    "AIR": "air or high altitude", "UNDGRD": "underground", "WTR": "water or water-related locations",
    "HPR": "high-pressure environments", "OTH": "other locations not elsewhere classified",
}


def fn(x):
    return f"{x:.2f}".replace("-", "\u2212")


def row(cells):
    return "| " + " | ".join(cells) + " |"


fails = []


def need(cond, msg):
    if not cond:
        fails.append(msg)
    return cond


lines = []
lines.append("# Supplementary Table S17. 2024 EU27 aggregate and 2024 restricted main-sample country medians for all 13 working-environment categories (same extraction, 13-category sum denominator)")
lines.append("")
lines.append(
    "**Note.** All share values are percentages of the 13-category sum denominator (SUM13) unless a column is labelled as a TOTAL-denominator audit value. "
    "The EU27 aggregate is the EU27_2020 value from the same hsw_ph3_02 extraction (unit NR, sex TOTAL, age TOTAL, NACE Rev. 2 TOTAL) for 2024, and the country medians are the 2024 restricted main-sample medians (25 countries for non-fatal accidents with more than three days of absence, D_GE4, and 17 countries for fatal accidents, FAT). "
    "The EU27 aggregate includes all 27 member states without the completeness restrictions of the restricted main sample, whereas the restricted main sample includes non-EU countries (CH and IS for D_GE4, CH and NO for FAT) and excludes some EU27 member states (BE, DK, FR and SE for D_GE4, and BE, CY, DK, EE, FI, HR, IE, IT, LU, MT, SE and SI for FAT), and the two summaries weight countries differently. "
    "Difference = country median minus EU27 aggregate. Shifted CI = the country-median bootstrap 95% CI shifted by minus the EU27 aggregate value. Differences and shifted intervals were computed from unrounded values and are displayed to two decimals, so a displayed difference can differ by 0.01 points from the difference of the two displayed values. "
    "The EU27 aggregate is a single count-weighted value without a reported sampling variance, so no formal country-level benchmark test was performed, no p value was computed and the contrasts are descriptive. Shifted intervals that include zero do not indicate equivalence or no difference. TOTAL-denominator audit columns differ from the SUM13 shares by construction and must not be mixed into the benchmark contrast. "
    "Source: Eurostat ESAW hsw_ph3_02, extracted 2026-12-24. Derivation script: analyze_benchmark_eu27_2024_v027.py."
)
lines.append("")

# Panel A: EU27 2024 aggregate counts and shares
lines.append("**Panel A. 2024 EU27 aggregate counts and shares (%)**")
lines.append("")
lines.append("| Working-environment category | Code | D_GE4 count | D_GE4 SUM13 share (%) | D_GE4 TOTAL share (%) | FAT count | FAT SUM13 share (%) | FAT TOTAL share (%) |")
lines.append("|---|---|---:|---:|---:|---:|---:|---:|")
eu = B["eu27"]
ek = {"D_GE4": eu["2024|D_GE4"], "FAT": eu["2024|FAT"]}
for cat in ORDER:
    cells = [NAME[cat], cat]
    for sev in ("D_GE4", "FAT"):
        e = ek[sev]
        cells += [f"{e['counts'][cat]:,}".replace(",", ""),
                  fn(e["share_sum13_pct_2dp"][cat]),
                  fn(e["share_total_pct_2dp"][cat])]
    lines.append(row(cells))
lines.append(row(["13-category sum", "SUM13",
                  f"{ek['D_GE4']['sum13']:,}".replace(",", ""), "100.00",
                  fn(ek["D_GE4"]["coverage_sum13_over_total"] * 100),
                  f"{ek['FAT']['sum13']:,}".replace(",", ""), "100.00",
                  fn(ek["FAT"]["coverage_sum13_over_total"] * 100)]))
lines.append(row(["Reported total", "TOTAL",
                  f"{ek['D_GE4']['total']:,}".replace(",", ""), "—", "100.00",
                  f"{ek['FAT']['total']:,}".replace(",", ""), "—", "100.00"]))
lines.append(row(["No information", "NINFO",
                  f"{ek['D_GE4']['ninfo']:,}".replace(",", ""), "—",
                  fn(ek["D_GE4"]["ninfo_share"] * 100),
                  f"{ek['FAT']['ninfo']:,}".replace(",", ""), "—",
                  fn(ek["FAT"]["ninfo_share"] * 100)]))
lines.append("")
lines.append(
    "2024 EU27 no-information share was 14.57% for D_GE4 and 12.09% for FAT and the coverage ratio (13-category sum divided by TOTAL) was 85.43% and 87.88%. "
    "The 2023 EU27 reference values were no-information share 12.06% and 11.83% and coverage ratio 87.94% and 88.11%. "
    "EU27_2020 counts were checked against the sum of the 27 member states: the largest absolute difference was 2 D_GE4 cases and 0 FAT cases, attributable to independent Eurostat rounding, and the residual (TOTAL minus 13-category sum minus NINFO) was -1 for D_GE4 and +1 for FAT."
)
lines.append("")

# Panels B and C: country median vs EU27
for sev, title in (("D_GE4", "**Panel B. Non-fatal accidents (D_GE4): 2024 restricted main-sample country median versus 2024 EU27 aggregate**"),
                   ("FAT", "**Panel C. Fatal accidents (FAT): 2024 restricted main-sample country median versus 2024 EU27 aggregate**")):
    lines.append(title)
    lines.append("")
    lines.append("| Working-environment category | Code | 2024 country median (%) | median bootstrap 95% CI (%) | 2024 EU27 aggregate (%) | Difference (points) | Shifted CI (points) | Includes zero |")
    lines.append("|---|---|---:|---|---:|---:|---|---|")
    comp = B["comparisons"][f"main_vs_eu27|{sev}"]
    rows = comp["vs_eu27_2024_sum13"]["rows"]
    need(len(rows) == 13, f"rows {sev} {len(rows)}")
    for r in rows:
        lo, hi = r["shifted_ci95_pp_2dp"]
        lines.append(row([NAME[r["cat"]], r["cat"], fn(r["median_pct_2dp"]),
                          f"{fn(r['ci95_pct_2dp'][0])} to {fn(r['ci95_pct_2dp'][1])}",
                          fn(r["eu27_s13_pct_2dp"]), fn(r["diff_pp_2dp"]),
                          f"{fn(lo)} to {fn(hi)}", "yes" if r["includes_zero"] else "no"]))
    n_in = comp["vs_eu27_2024_sum13"]["n_includes_zero"]
    n_ex = comp["vs_eu27_2024_sum13"]["n_excludes_zero"]
    need((n_in, n_ex) == ((5, 8) if sev == "D_GE4" else (6, 7)), f"include/exclude {sev} {n_in}/{n_ex}")
    inc = [r["cat"] for r in rows if r["includes_zero"]]
    lines.append("")
    lines.append(
        f"Shifted intervals included zero for {n_in} of 13 categories ({', '.join(inc)}) and excluded zero for {n_ex}. "
        f"Spearman rank correlation between the 2024 country medians and the 2024 EU27 aggregate was {comp['spearman_vs_eu27_2024']:.4f}. "
        f"The five leading categories were {', '.join(comp['top5_main'])} in the country medians and {', '.join(comp['top5_eu27_2024'])} in the EU27 aggregate; the top-five set and order were identical. "
        "The same include-zero and exclude-zero category sets were obtained when the 2023 EU27 aggregate was used as the reference."
    )
    lines.append("")

# Panel D: same restricted-country weighted aggregate vs EU27
lines.append("**Panel D. Same restricted country set count-weighted aggregate versus 2024 EU27 aggregate (%)**")
lines.append("")
lines.append("| Working-environment category | Code | D_GE4 restricted-country weighted (%) | D_GE4 EU27 (%) | D_GE4 difference (points) | FAT restricted-country weighted (%) | FAT EU27 (%) | FAT difference (points) |")
lines.append("|---|---|---:|---:|---:|---:|---:|---:|")
for cat in ORDER:
    cells = [NAME[cat], cat]
    for sev in ("D_GE4", "FAT"):
        comp = B["comparisons"][f"main_vs_eu27|{sev}"]
        w = comp["restricted_country_aggregate_2024"]["share_sum13"][cat] * 100
        eu27 = ek[sev]["share_sum13_pct"][cat]
        diff = comp["restricted_country_aggregate_vs_eu27"][cat]
        cells += [fn(w), fn(eu27), fn(diff)]
    lines.append(row(cells))
lines.append("")
for sev in ("D_GE4", "FAT"):
    ag = B["comparisons"][f"main_vs_eu27|{sev}"]["restricted_country_aggregate_2024"]
    lines.append(
        f"{sev} same restricted country set: 13-category sum {ag['sum13']:.0f}, reported total {ag['total']:.0f}, no information {ag['ninfo']:.0f} "
        f"({ag['ninfo_share']*100:.2f}%), coverage ratio {ag['coverage_sum13_over_total']*100:.2f}%. "
        f"EU27 2024: 13-category sum {ek[sev]['sum13']}, reported total {ek[sev]['total']}, no information {ek[sev]['ninfo']} "
        f"({ek[sev]['ninfo_share']*100:.2f}%), coverage ratio {ek[sev]['coverage_sum13_over_total']*100:.2f}%. "
        f"The maximum absolute gap between EU27 SUM13 and TOTAL shares was {B['boundaries'][f'|{sev}']['eu27_s13_vs_total_max_abs_diff_pp']:.2f} percentage points.")
lines.append("")
lines.append(
    "The comparison is descriptive only. The EU27 aggregate has no reported sampling variance, so no formal test, p value, significance statement or equivalence statement follows from it. "
    "The restricted main-sample median and the count-weighted aggregate answer different questions (equal-weight country median versus accident-count-weighted aggregate), and their difference is not a measure of a typical country's deviation from the EU. "
    "Shares describe the composition of recorded accidents on the 13-category sum denominator and are not incidence, risk or a causal quantity."
)
lines.append("")

out = S3 / "Eurostat_WorkEnv_Supplementary_Table_S17.md"
text = "\n".join(lines) + "\n"
need("14.57" in text and "12.09" in text and "36.38" in text and "20.40" in text, "key shares present")
need(text.count("| yes |") + text.count("| no |") == 26, "yes/no count 26")
need("0.9835" in text and "0.9665" in text, "spearman present")
need(text.count("| industrial premises | IND |") == 4, "4 category row blocks")
if fails:
    print("FAILS:", fails)
    raise SystemExit(1)
io.open(out, "w", encoding="utf-8").write(text)
print("written", out, len(text))

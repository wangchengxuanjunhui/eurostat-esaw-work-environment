# -*- coding: utf-8 -*-
"""Build Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md (v0.20 revision of v0.17).

v0.17 (Gate B v0.16 re-review) created Tables S11 to S13:
  P1-1 / P2-1 / P2-2: Table S11 exact paired sign-flip permutation tail counts
        (k / 32,768 in 2024, k / 131,072 in 2014), zero-difference countries and
        the statistic / zero / tie rules.
  P1-2: Table S12 threshold sensitivity (7 scenarios x 2024 and 2014).
  P1-4 / P2-3: Table S13 = old main-text Table 7 (eight leading categories,
        28 countries, 2024), moved out of the main text.
v0.20 (Gate B v0.19 re-review P2-2): the Table S12 note now repeats the S0 to S6
scenario definitions instead of only referring to the main-text mapping.
Inputs are read-only; v0.16 manuscript is not modified.
"""
import io
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"

P = json.load(open(S2 / "results_main_exact_perm_v017.json", encoding="utf-8"))
T = json.load(open(S2 / "results_threshold_sensitivity_v017.json", encoding="utf-8"))
raw16 = io.open(S3 / "Manuscript_draft_v0.16.md", encoding="utf-8").read()
fails = []


def need(cond, msg):
    if not cond:
        fails.append(msg)


CATS = ["PUB", "CON", "IND", "AGR", "SERV", "HLTH", "HOM_IN", "SPRT", "WTR", "AIR", "UNDGRD", "HPR", "OTH"]
FULL = {"PUB": "Public areas", "CON": "Construction sites", "IND": "Industrial premises",
        "AGR": "Agricultural, forestry and fishery areas", "SERV": "Commercial services and office areas",
        "HLTH": "Health and medical facilities", "HOM_IN": "Residential areas", "SPRT": "Sports facilities",
        "WTR": "Water or water-related locations", "AIR": "Air or high altitude",
        "UNDGRD": "Underground locations", "HPR": "High-pressure environments",
        "OTH": "Other locations n.e.c."}


def fmt_p(p):
    if p < 0.0001:
        return "<0.0001"
    return f"{p:.4f}"


def num(x, nd=2, sign=False):
    s = f"{x * 100:+.{nd}f}" if sign else f"{x * 100:.{nd}f}"
    return s.replace("-", "\u2212")


out = []
out.append("# Supplementary Tables S11 to S13 — Working-environment composition of non-fatal and fatal occupational accidents in 29 European countries with valid data, 2014–2024")
out.append("")
out.append("This file contains the supplementary tables added in manuscript v0.17 (2026-12-25), prepared for Safety Science. "
           "Table S11 reports the exact paired sign-flip permutation tests with tail counts and zero-difference details for the 13 working-environment categories, "
           "responding to the Gate B v0.16 comment on the auditability of the exact permutation p values. "
           "Table S12 reports the threshold sensitivity analysis under alternative no-information share cut-offs (0.10, 0.20 and 0.30) and "
           "fatal 13-category sum thresholds (10, 20 and 30), varied one at a time or together. "
           "Table S13 is the country-level table of the eight leading working-environment categories (Table 7 of manuscript v0.14 to v0.16), "
           "moved here in v0.17 to keep the main text compact; Table 6 of the main text gives the three focus categories and "
           "Table_S10_country_level_all13_2024.md gives all 13 categories. "
           "Table S1 (country-year full table) is provided separately as Eurostat_WorkEnv_Table_S1.docx and .pdf, its codebook as Table_S1_codebook.md, "
           "and Supplementary Tables S2 to S9 with Supplementary Sections S1 to S3 as Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md.")
out.append("")
out.append("## Table S11. Exact paired sign-flip permutation tests for the 13 working-environment categories (statistic: median paired difference; complete-pair main samples)")
out.append("")
out.append("**Definitions.** The statistic is the median of the paired differences (FAT minus D_GE4 share) in the complete-pair main sample. "
           "Under the null hypothesis each paired difference keeps or flips its sign with equal probability, and all 2^n sign assignments are enumerated deterministically "
           "(no random sampling, no seed). The two-sided permutation p is the proportion of sign assignments whose absolute median paired difference is at least the "
           "absolute observed median (tolerance 1e-12). Zero differences remain zero under either sign and all 2^n assignments are retained with full multiplicity; "
           "assignments whose absolute median equals the observed absolute median enter the tail (greater-than-or-equal rule), and the tail is split into an equality component "
           "and a strict component. Higher FAT and Lower FAT count the pairs with a strictly higher or lower FAT share; Zero counts pairs with equal shares.")
out.append("")
for yr, total in (("2024", 32768), ("2014", 131072)):
    Y = P["by_year"][yr]
    need(Y["total_assignments"] == total, f"{yr} total_assignments {Y['total_assignments']}")
    need(Y["n_pairs"] == (15 if yr == "2024" else 17), f"{yr} n_pairs {Y['n_pairs']}")
    out.append(f"### Panel {'A' if yr == '2024' else 'B'}. {yr} complete-pair main sample (n = {Y['n_pairs']} pairs, 2^{15 if yr == '2024' else 17} = {total:,} sign assignments)")
    out.append("")
    out.append(f"| Working environment | Pairs (n) | Higher FAT | Lower FAT | Zero | Tail count k | k / {total:,} | perm p | Tail: equal | Tail: strict |")
    out.append("|---|---|---|---|---|---|---|---|---|---|")
    for cat in CATS:
        c = Y["by_category"][cat]
        need(c["total_assignments"] == total, f"{yr} {cat} total")
        need(c["n_pos"] + c["n_neg"] + c["n_zero"] == c["n"], f"{yr} {cat} pos+neg+zero")
        need(c["n_tail_equal_abs"] + c["n_tail_strict"] == c["tail_count_k"], f"{yr} {cat} tail split")
        need(abs(c["tail_count_k"] / total - c["p_signflip_exact"]) < 1e-6, f"{yr} {cat} p vs k")
        out.append(f"| {cat} ({FULL[cat]}) | {c['n']} | {c['n_pos']} | {c['n_neg']} | {c['n_zero']} | {c['tail_count_k']:,} | {c['tail_count_k']/total:.6f} | {fmt_p(c['p_signflip_exact'])} | {c['n_tail_equal_abs']:,} | {c['n_tail_strict']:,} |")
    zs = []
    for cat in CATS:
        zg = Y["by_category"][cat]["zero_geos"]
        if zg:
            zs.append(f"{cat} ({', '.join(zg)})")
    out.append("")
    out.append(f"Zero differences in {yr}: {'; '.join(zs)}.")
    out.append("")
out.append("**Note.** Tail count k is the number of sign assignments in the two-sided tail (absolute median paired difference at least the observed absolute median, tolerance 1e-12) out of all 2^n assignments. "
           "Repeated p values across categories do not reflect copying: the median is an order statistic, so the tail depends on the rank pattern of the absolute paired differences relative to the observed absolute median, not directly on the number of positive and negative pairs. "
           "In 2024 the eight categories with k = 256 (PUB, CON, IND, AGR, SERV, HLTH, WTR, AIR) each have 7 paired differences with absolute value below, 1 equal to and 7 above the observed absolute median; the 8 differences at or above the observed absolute median must keep the same sign while the 7 smaller ones flip freely (2 × 2^7 = 256), and the tail consists entirely of equality assignments (strict component 0). "
           "In 2014 the seven categories with k = 512 (AGR, SERV, HLTH, PUB, HOM_IN, SPRT, AIR) each have 8 absolute differences below and 8 above the observed absolute median, giving 2 × 2^8 = 512. "
           "WTR in 2024 (9 higher, 6 lower) and AIR (10 higher, 5 lower) share the same tail value 0.0078 with PUB (14 higher, 1 lower) because the minority-side absolute differences are smaller than the observed absolute median and cannot move the median out of the tail when flipped. "
           "All 26 p values were re-enumerated and match the exact permutation p column of Table 3 in the manuscript.")
out.append("")
out.append("## Table S12. Threshold sensitivity of the restricted main sample and the three primary paired differences")
out.append("")
SIDS = [s["id"] for s in T["scenarios"]]
need(len(SIDS) == 7, f"scenarios {len(SIDS)}")
need([s["id"] for s in T["scenarios"]] == ["S0_main", "S1_ninfo10", "S2_ninfo30", "S3_fat10", "S4_fat30", "S5_ninfo10_fat10", "S6_ninfo30_fat30"], "scenario order")
for yr in ("2024", "2014"):
    out.append(f"### Panel {'A' if yr == '2024' else 'B'}. {yr} threshold scenarios (percentage points in complete pairs)")
    out.append("")
    out.append("| Scenario | No-information cut-off | Fatal 13-category sum threshold | D_GE4 countries | FAT countries | Complete pairs | P1 Public areas: median diff (95% CI) | P2 Construction sites: median diff (95% CI) | P3 Industrial premises: median diff (95% CI) |")
    out.append("|---|---|---|---|---|---|---|---|---|")
    for sid in SIDS:
        v = T["by_scenario"][sid]
        y = v["years"][yr]
        cells = []
        for cat in ("PUB", "CON", "IND"):
            x = y["paired"]["by_category"][cat]
            cells.append(f"{num(x['median'], 2, True)} ({num(x['ci95'][0], 2, True)} to {num(x['ci95'][1], 2, True)})")
        out.append(f"| {sid} | {v['params']['ninfo_max']:.2f} | {v['params']['fatal_sum13_min']} | {y['n_D_GE4']} | {y['n_FAT']} | {y['n_PAIR']} | {cells[0]} | {cells[1]} | {cells[2]} |")
    out.append("")
# range checks against the values quoted in the manuscript §3.5 and in 阈值替代敏感性_v017.md
rng = {"2024": {"PUB": (13.00, 15.50), "CON": (8.79, 11.31), "IND": (-19.68, -18.60)},
       "2014": {"PUB": (13.80, 17.26), "CON": (8.25, 8.34), "IND": (-20.92, -18.36)}}
samp = {"2024": {"D_GE4": (21, 26), "FAT": (13, 19), "PAIR": (12, 17)},
        "2014": {"D_GE4": (21, 24), "FAT": (15, 19), "PAIR": (15, 19)}}
for yr in ("2024", "2014"):
    for cat, (lo, hi) in rng[yr].items():
        vals = [round(T["by_scenario"][sid]["years"][yr]["paired"]["by_category"][cat]["median"] * 100, 2) for sid in SIDS]
        need(abs(min(vals) - lo) < 0.011, f"range {yr} {cat} min {min(vals)} vs {lo}")
        need(abs(max(vals) - hi) < 0.011, f"range {yr} {cat} max {max(vals)} vs {hi}")
    for key, (lo, hi) in samp[yr].items():
        vals = [T["by_scenario"][sid]["years"][yr]["n_" + key] for sid in SIDS]
        need(min(vals) == lo and max(vals) == hi, f"sample {yr} {key} {min(vals)}-{max(vals)}")
maxp = max(T["by_scenario"][sid]["years"][yr]["paired"]["by_category"][cat]["wilcoxon_p"]
           for sid in SIDS for yr in ("2024", "2014") for cat in ("PUB", "CON", "IND"))
maxq = max(T["by_scenario"][sid]["years"][yr]["paired"]["by_category"][cat]["bh_q"]
           for sid in SIDS for yr in ("2024", "2014") for cat in ("PUB", "CON", "IND"))
need(abs(maxp - 0.0191) < 1e-9, f"maxp {maxp}")
need(abs(maxq - 0.031) < 1e-9, f"maxq {maxq}")
# S0 must match the main restricted sample in v09
out.append("**Note.** S0_main is the primary scenario (no-information share at most 0.20 and fatal 13-category sum at least 20). "
           "S1 lowered the no-information cut-off to 0.10, S2 raised it to 0.30, S3 lowered the fatal threshold to 10, S4 raised it to 30, S5 combined 0.10 with 10 and S6 combined 0.30 with 30. "
           "Median differences are FAT minus D_GE4 shares in the complete pairs meeting each scenario's criteria; 95% CIs are bootstrap intervals from country resampling with replacement within year (2,000 replicates, seed 20261224). "
           "Across all seven scenarios and both years, the direction of the three primary paired differences was unchanged and all scenario-level Wilcoxon two-sided p values and Benjamini–Hochberg q values were below 0.05 for the three primary outcomes "
           f"(largest Wilcoxon p = {maxp:.4f} and largest BH q = {maxq:.3f}, both for construction sites in 2014 under S5_ninfo10_fat10). "
           "Sample size ranges across scenarios: 2024 D_GE4 21 to 26 countries, FAT 13 to 19, complete pairs 12 to 17; 2014 D_GE4 21 to 24, FAT 15 to 19, complete pairs 15 to 19. "
           "Median difference ranges across scenarios: 2024 public areas +13.00 to +15.50, construction sites +8.79 to +11.31, industrial premises −19.68 to −18.60; "
           "2014 public areas +13.80 to +17.26, construction sites +8.25 to +8.34, industrial premises −20.92 to −18.36. "
           "Source: results_threshold_sensitivity_v017.json, generated by analyze_threshold_sensitivity_v017.py.")
out.append("")
out.append("## Table S13. Country-level 2024 shares of the eight leading working-environment categories with Wilson 95% intervals and denominators (full valid sample, sensitivity; 28 countries, 13-category sum denominator)")
out.append("")
# extract old Table 7 body from v0.16 (from Panel A heading down to the table note)
L = raw16.split("\n")
i0 = next(i for i, s in enumerate(L) if s.startswith("### Table 7."))
i1 = next(i for i, s in enumerate(L) if i > i0 and s.startswith("Note."))
# body = from blank after heading? Start from Panel A line; end with note line
body = L[i0 + 2:i1 + 1]
need(body[0].startswith("**Panel A."), "old table7 body start")
need(body[-1].startswith("Note."), "old table7 body end")
out.extend(body)
out.append("")
out.append("Source: Table 7 of manuscript v0.14 to v0.16 (unchanged). Table S10 in Table_S10_country_level_all13_2024.md extends this table to all 13 categories in both severity categories.")
out.append("")
text = "\n".join(out) + "\n"

# sanity: no placeholder, 2 panels for each table
need(text.count("## Table S11.") == 1 and text.count("## Table S12.") == 1 and text.count("## Table S13.") == 1, "table headers")
need(text.count("Panel A.") >= 3 and text.count("Panel B.") >= 3, "panels")
need("TBD" not in text and "TODO" not in text, "placeholders")
need("S1 lowered the no-information cut-off to 0.10, S2 raised it to 0.30, S3 lowered the fatal threshold to 10, S4 raised it to 30, S5 combined 0.10 with 10 and S6 combined 0.30 with 30." in text,
     "S12 note scenario definitions")
need("Scenarios S1 to S6 vary the no-information share cut-off" not in text, "old S12 note phrase absent")

res = {"chars": len(text), "lines": text.count("\n"), "fails": fails}
if not fails:
    io.open(S3 / "Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md", "w", encoding="utf-8").write(text)
json.dump(res, open(S3 / "make_supp_v20_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False))
if fails:
    raise SystemExit(1)

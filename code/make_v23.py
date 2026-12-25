# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.23.md from v0.22, plus Supplementary Tables S15 and S16.

Responds to Gate B v0.21 re-review P1-1 (minimum detectable change and
equivalence bounds for the 2014-2024 paired change) and P1-2 (random-effects
logit pooling and paired FAT vs D_GE4 log odds ratio models), using the two
stage-2 analysis files results_mdc_equiv_v023.json and results_re_logit_v023.json.
v0.22 is left untouched.
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
SRC = Path(__file__).resolve().parent

raw = io.open(S3 / "Manuscript_draft_v0.22.md", encoding="utf-8").read()
M = json.load(open(S2 / "results_mdc_equiv_v023.json", encoding="utf-8"))
G = json.load(open(S2 / "results_re_logit_v023.json", encoding="utf-8"))
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


def rep(text, old, new, tag, count=1):
    n = text.count(old)
    need(n == count, f"{tag}: count={n}")
    return text.replace(old, new, count) if n == count else text


def fneg(x, nd=2):
    return f"{x:.{nd}f}".replace("-", "\u2212")


def pct(x):
    return f"{x * 100:.2f}"


def ci_share(c):
    return f"{pct(c['ci_low'])} to {pct(c['ci_high'])}"


CATNAME = {
    "IND": "industrial premises", "CON": "construction sites", "AGR": "agricultural areas",
    "SERV": "commercial services and office areas", "HLTH": "health and medical facilities",
    "PUB": "public areas", "HOM_IN": "in the home", "SPRT": "sports area",
    "AIR": "in the air", "UNDGRD": "underground", "WTR": "on or over water",
    "HPR": "in high pressure environments", "OTH": "other",
}

lines = raw.split("\n")
need(len(lines) == 438 and lines[-1] == "", f"v0.22 line count {len(lines)}")
need(lines[0].startswith("> **DRAFT v0.22"), "header v0.22 anchor")

# ---------------------------------------------------------------- lookups
R = G["re_logit_share"]
PC = G["paired_contrast"]
CH = M["change_2014_2024"]
SUM = {s["outcome"]: s for s in M["summary"]}
need(SUM["S2"]["category"] == "IND" and SUM["S3"]["category"] == "CON", "summary S2/S3 categories")
s2_obs = CH["D_GE4"]["IND"]["observed_median_pp"]
s2_ci = CH["D_GE4"]["IND"]["ci95_pp"]
s2_ci90 = CH["D_GE4"]["IND"]["ci90_pp"]
s2_w = CH["D_GE4"]["IND"]["mdc_wilcoxon_80_pp"]
s2_wb = CH["D_GE4"]["IND"]["mdc_wilcoxon_80_bonf_pp"]
s2_t = CH["D_GE4"]["IND"]["mdc_t_80_pp"]
s2_sign = CH["D_GE4"]["IND"]["mdc_sign_80_pp"]
s2_eq = CH["D_GE4"]["IND"]["equivalence_margin_tost_pp"]
s3_obs = CH["FAT"]["CON"]["observed_median_pp"]
s3_ci = CH["FAT"]["CON"]["ci95_pp"]
s3_ci90 = CH["FAT"]["CON"]["ci90_pp"]
s3_w = CH["FAT"]["CON"]["mdc_wilcoxon_80_pp"]
s3_wb = CH["FAT"]["CON"]["mdc_wilcoxon_80_bonf_pp"]
s3_t = CH["FAT"]["CON"]["mdc_t_80_pp"]
s3_sign = CH["FAT"]["CON"]["mdc_sign_80_pp"]
s3_eq = CH["FAT"]["CON"]["equivalence_margin_tost_pp"]
need((s2_obs, s2_w, s2_wb, s2_eq) == (-0.53, 2.42, 3.48, 2.14), "S2 values")
need((s3_obs, s3_w, s3_wb, s3_eq) == (1.5, 7.24, 10.28, 5.71), "S3 values")

f24m = R["2024"]["FAT"]["main"]
f24f = R["2024"]["FAT"]["full"]
f14m = R["2014"]["FAT"]["main"]
f14f = R["2014"]["FAT"]["full"]
need((f24m["PUB"]["dl"]["k"], f24m["CON"]["dl"]["k"], f24m["IND"]["dl"]["k"]) == (17, 17, 17), "2024 main k")
need((f24f["PUB"]["dl"]["k"], f24f["CON"]["dl"]["k"], f24f["IND"]["dl"]["k"]) == (28, 28, 28), "2024 full k")
need((f14m["PUB"]["dl"]["k"], f14m["CON"]["dl"]["k"], f14m["IND"]["dl"]["k"]) == (17, 17, 17), "2014 main k")
need((f14f["PUB"]["dl"]["k"], f14f["CON"]["dl"]["k"], f14f["IND"]["dl"]["k"]) == (26, 26, 26), "2014 full k")
p24m = PC["2024"]["main"]
p14m = PC["2014"]["main"]
need((p24m["PUB"]["dl_log_or"]["k"], p24m["CON"]["dl_log_or"]["k"], p24m["IND"]["dl_log_or"]["k"]) == (15, 15, 15), "paired k")
need(p24m["PUB"]["dl_log_or"]["or"] > 1 and p24m["CON"]["dl_log_or"]["or"] > 1 and p24m["IND"]["dl_log_or"]["or"] < 1, "paired OR direction")

# ---------------------------------------------------------------- header
NEW_HEADER = (
    "> **DRAFT v0.23 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.21 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.23 adds the minimum detectable change and equivalence-bound analysis for the "
    "2014 to 2024 paired changes (Gate B P1-1; Supplementary Table S16) and the random-effects logit pooled shares and paired "
    "FAT versus D_GE4 odds ratios (Gate B P1-2; Supplementary Table S15) to Sections 2.3, 2.4, 3.4, 3.5, 3.7, the Limitations and "
    "the availability statement. Harvard author-date citations, 6 tables, 5 figure legends, 3 Safety Science self-citations. "
    "Descriptive ecological analysis; no causal claims."
)
lines[0] = NEW_HEADER
text = "\n".join(lines)

# ---------------------------------------------------------------- abstract
OLD_ABS = "Between 2014 and 2024, no change was detected after Benjamini–Hochberg correction. Fatal and non-fatal profiles differed."
NEW_ABS = ("Between 2014 and 2024, no change was detected after Benjamini–Hochberg correction (minimum detectable change 2.42 and "
           "7.24 points). Fatal and non-fatal profiles differed.")
text = rep(text, OLD_ABS, NEW_ABS, "abstract MDC")

# ---------------------------------------------------------------- 2.3 methods
OLD_23_END = ("The primary scenario S0 was unchanged (no-information share of at most 0.20 and fatal 13-category sum of at least 20).")
METH_MDC = (
    "For the two secondary changes, S2 and S3, the minimum detectable change of the 2014 to 2024 paired change was evaluated under a "
    "normal design model for the paired differences with mean δ and standard deviation s equal to the observed standard deviation of "
    "the 25 paired changes, n = 25, two-sided α = 0.05 and 80% power. The minimum detectable change of the Wilcoxon signed-rank test "
    "was obtained by simulating the test 2,000 times (seed 20261226) over a grid of δ and solving for 80% power; the paired t formula "
    "and the exact two-sided sign test were computed as alternatives, and α = 0.05/13 (Bonferroni) was used as the family-wise "
    "reference for the 13 categories. The 90% bootstrap interval of the paired median change (2,000 country resamples, seed 20261224) "
    "was used to define the smallest equivalence margin that a two-sided 90% equivalence test could support, taken as the larger "
    "absolute endpoint of the interval (Supplementary Table S16)."
)
METH_RE = (
    "Country shares were additionally pooled on the logit scale with random effects. The first model was a DerSimonian–Laird "
    "random-effects logit model of the country shares with a Haldane 0.5 correction for zero cells, within-country binomial variance "
    "and the DerSimonian–Laird estimate of the between-country variance. The second was a binomial-normal random-intercept logistic "
    "model fitted by maximum likelihood with 80-node adaptive Gauss–Hermite quadrature directly on the country counts (a binomial "
    "country count and a normal random intercept on the logit scale, with no zero-cell correction). Both models reported the pooled "
    "share with a 95% interval, and the random-intercept model additionally reported the between-country standard deviation τ. Paired "
    "FAT versus D_GE4 contrasts were pooled as log odds ratios with a DerSimonian–Laird random-effects model on the within-country "
    "2×2 tables (all four cells corrected with 0.5) and with a paired random-intercept logistic model that assumes a common odds ratio "
    "across countries; because that model does not allow between-country heterogeneity in the odds ratio, its interval is narrower and "
    "the DerSimonian–Laird log odds ratio was the primary random-effects contrast (Supplementary Table S15)."
)
text = rep(text, OLD_23_END, OLD_23_END + "\n\n" + METH_MDC + "\n\n" + METH_RE, "2.3 methods insertion")

# ---------------------------------------------------------------- 2.4 study size
OLD_24 = "no a priori sample size or power calculation was performed."
NEW_24 = ("no a priori sample size or power calculation was performed; minimum detectable changes for the two secondary changes "
          "were computed post hoc (Section 2.3; Supplementary Table S16).")
text = rep(text, OLD_24, NEW_24, "2.4 post hoc MDC")

# ---------------------------------------------------------------- 3.4 paired OR paragraph
ORE = p24m["PUB"]["dl_log_or"]
OCON = p24m["CON"]["dl_log_or"]
OIND = p24m["IND"]["dl_log_or"]
PAIRED_OR = (
    "Pooling the within-country-year FAT minus D_GE4 contrast as a random-effects odds ratio across the 15 complete pairs in 2024 gave "
    f"OR {ORE['or']:.2f} (95% CI {ORE['ci_low']:.2f} to {ORE['ci_high']:.2f}; I² {ORE['I2']:.1f}%) for public areas, OR "
    f"{OCON['or']:.2f} ({OCON['ci_low']:.2f} to {OCON['ci_high']:.2f}; I² {OCON['I2']:.1f}%) for construction sites and OR "
    f"{OIND['or']:.2f} ({OIND['ci_low']:.2f} to {OIND['ci_high']:.2f}; I² {OIND['I2']:.1f}%) for industrial premises, with the same "
    f"direction for agricultural areas (OR {p24m['AGR']['dl_log_or']['or']:.2f}, 95% CI {p24m['AGR']['dl_log_or']['ci_low']:.2f} to "
    f"{p24m['AGR']['dl_log_or']['ci_high']:.2f}), commercial services and office areas (OR {p24m['SERV']['dl_log_or']['or']:.2f}, "
    f"{p24m['SERV']['dl_log_or']['ci_low']:.2f} to {p24m['SERV']['dl_log_or']['ci_high']:.2f}) and health and medical facilities "
    f"(OR {p24m['HLTH']['dl_log_or']['or']:.2f}, {p24m['HLTH']['dl_log_or']['ci_low']:.2f} to {p24m['HLTH']['dl_log_or']['ci_high']:.2f}) "
    f"(Supplementary Table S15). The paired random-intercept logistic model that assumes a common odds ratio gave similar point "
    f"estimates with narrower intervals (public areas OR {p24m['PUB']['paired_re_logit']['or']:.2f}, 95% CI "
    f"{p24m['PUB']['paired_re_logit']['ci_low']:.2f} to {p24m['PUB']['paired_re_logit']['ci_high']:.2f}; construction sites "
    f"{p24m['CON']['paired_re_logit']['or']:.2f}, {p24m['CON']['paired_re_logit']['ci_low']:.2f} to "
    f"{p24m['CON']['paired_re_logit']['ci_high']:.2f}; industrial premises {p24m['IND']['paired_re_logit']['or']:.2f}, "
    f"{p24m['IND']['paired_re_logit']['ci_low']:.2f} to {p24m['IND']['paired_re_logit']['ci_high']:.2f}). The 2014 contrast and the "
    "full valid samples of 28 pairs in 2024 and 26 pairs in 2014 gave odds ratios in the same direction (Supplementary Table S15)."
)
OLD_34_END = "the remaining categories each had a median difference between −0.06 and +0.10 points."
text = rep(text, OLD_34_END, OLD_34_END + "\n\n" + PAIRED_OR, "3.4 paired OR paragraph")

# ---------------------------------------------------------------- 3.5 MDC paragraph
MDC_RES = (
    "In the normal design model with 25 pairs, the minimum detectable change at 80% power (two-sided α = 0.05, Wilcoxon signed-rank "
    f"test) was {s2_w:.2f} percentage points for the non-fatal industrial premises change (S2) and {s3_w:.2f} points for the fatal "
    f"construction site change (S3), rising to {s2_wb:.2f} and {s3_wb:.2f} points under the Bonferroni correction across the 13 "
    f"categories; the paired t formula gave {s2_t:.2f} and {s3_t:.2f} points and the exact sign test {s2_sign:.2f} and "
    f"{s3_sign:.2f} points (Supplementary Table S16). The 90% bootstrap intervals of the paired median changes were "
    f"{fneg(s2_ci90[0])} to {fneg(s2_ci90[1])} points for S2 and {fneg(s3_ci90[0])} to {fneg(s3_ci90[1])} points for S3, so a true "
    f"change larger than about {s2_eq:.2f} and {s3_eq:.2f} points respectively could be excluded but smaller changes could not; the "
    f"observed median changes ({fneg(s2_obs)} and +{s3_obs:.2f} points) therefore indicate that no change was detected, not that the "
    "composition was unchanged or equivalent to zero."
)
OLD_35_END = "while all other FAT categories had a median change of 0.00 points."
text = rep(text, OLD_35_END, OLD_35_END + "\n\n" + MDC_RES, "3.5 MDC paragraph")

# ---------------------------------------------------------------- 3.7 RE logit paragraph
RE_RES = (
    f"Pooled random-effects logit shares of the 2024 fatal composition in the 17-country main sample were {pct(f24m['PUB']['dl']['pooled_share'])}% "
    f"for public areas (95% CI {ci_share(f24m['PUB']['dl'])}), {pct(f24m['CON']['dl']['pooled_share'])}% for construction sites "
    f"({ci_share(f24m['CON']['dl'])}) and {pct(f24m['IND']['dl']['pooled_share'])}% for industrial premises ({ci_share(f24m['IND']['dl'])}) "
    f"against country medians of {pct(f24m['PUB']['country_median'])}%, {pct(f24m['CON']['country_median'])}% and "
    f"{pct(f24m['IND']['country_median'])}%, and the binomial-normal random-intercept logistic model gave "
    f"{pct(f24m['PUB']['bb_re_ml']['pooled_share'])}% ({ci_share(f24m['PUB']['bb_re_ml'])}), "
    f"{pct(f24m['CON']['bb_re_ml']['pooled_share'])}% ({ci_share(f24m['CON']['bb_re_ml'])}) and "
    f"{pct(f24m['IND']['bb_re_ml']['pooled_share'])}% ({ci_share(f24m['IND']['bb_re_ml'])}). The 28-country full valid sample gave "
    f"random-effects logit shares of {pct(f24f['PUB']['dl']['pooled_share'])}% ({ci_share(f24f['PUB']['dl'])}), "
    f"{pct(f24f['CON']['dl']['pooled_share'])}% ({ci_share(f24f['CON']['dl'])}) and "
    f"{pct(f24f['IND']['dl']['pooled_share'])}% ({ci_share(f24f['IND']['dl'])}), and the 2014 main sample gave "
    f"{pct(f14m['PUB']['dl']['pooled_share'])}% ({ci_share(f14m['PUB']['dl'])}), {pct(f14m['CON']['dl']['pooled_share'])}% "
    f"({ci_share(f14m['CON']['dl'])}) and {pct(f14m['IND']['dl']['pooled_share'])}% ({ci_share(f14m['IND']['dl'])}) "
    "(Supplementary Table S15). The zero-cell continuity correction inflated the pooled share of rare categories: in the 2024 main "
    f"fatal sample, health and medical facilities had a random-effects logit share of {pct(f24m['HLTH']['dl']['pooled_share'])}% "
    f"against {pct(f24m['HLTH']['bb_re_ml']['pooled_share'])}% from the likelihood model, and in three rare-category fits the "
    "between-country variance fell on the boundary (sports area and high-pressure environments in 2024, health and medical facilities "
    "in 2014)."
)
need(f24m["HLTH"]["dl"]["pooled_share"] > f24m["HLTH"]["bb_re_ml"]["pooled_share"], "HLTH zero-cell inflation direction")
boundary = []
for yr in ("2024", "2014"):
    for sev in ("FAT", "D_GE4"):
        for samp in ("main", "full"):
            for cat, v in R[yr][sev][samp].items():
                if v["bb_re_ml"].get("boundary_tau"):
                    boundary.append((yr, sev, samp, cat))
need(boundary == [("2024", "FAT", "main", "SPRT"), ("2024", "FAT", "main", "HPR"),
                  ("2014", "FAT", "main", "HLTH")], f"boundary tau list {boundary}")
OLD_37_END = "the 2014 values in the 17 complete pairs were +15.91, +8.25 and −18.71 points."
text = rep(text, OLD_37_END, OLD_37_END + "\n\n" + RE_RES, "3.7 RE logit paragraph")

# ---------------------------------------------------------------- Limitations
OLD_LIM = ("random-effects logit pooling and Dirichlet-multinomial shrinkage of the country shares were therefore examined as "
           "sensitivity analyses alongside the unweighted country median and the count-weighted aggregate and gave shares of the same "
           "order (Supplementary Table S8).")
NEW_LIM = ("random-effects logit pooling and Dirichlet-multinomial shrinkage of the country shares were therefore examined as "
           "sensitivity analyses alongside the unweighted country median and the count-weighted aggregate and gave shares of the same "
           f"order (Supplementary Tables S8 and S15); the random-effects logit shares of the 2024 fatal composition were "
           f"{pct(f24m['PUB']['dl']['pooled_share'])}% for public areas, {pct(f24m['CON']['dl']['pooled_share'])}% for construction "
           f"sites and {pct(f24m['IND']['dl']['pooled_share'])}% for industrial premises in the main sample, close to the country "
           "medians, while the rarest categories were sensitive to the zero-cell correction and to variance-boundary estimates.")
text = rep(text, OLD_LIM, NEW_LIM, "limitations RE logit")

OLD_LIM_END = "the full-sample median, the 20-pair fatal-count subset and the further sensitivity estimators are reported in Table 3 Panel B and Table S4."
NEW_LIM_END = (OLD_LIM_END + " Under the normal design model with 25 pairs, the analysis had 80% power to detect changes of about "
               f"{s2_w:.2f} percentage points or more in the non-fatal industrial premises share and {s3_w:.2f} points or more in the "
               "fatal construction site share (Supplementary Table S16), so the non-detection of change does not exclude smaller "
               "changes.")
text = rep(text, OLD_LIM_END, NEW_LIM_END, "limitations MDC")

# ---------------------------------------------------------------- availability
text = rep(text, "(including Supplementary Tables S11 to S13 and Table S14)", "(including Supplementary Tables S11 to S16)",
           "availability S15/S16 mention")
text = rep(text, "Supplementary material comprises four data and table file groups:",
           "Supplementary material comprises seven data and table file groups:", "availability group count")
text = rep(text, "Table S14 in Eurostat_WorkEnv_Supplementary_Table_S14.md,",
           "Table S14 in Eurostat_WorkEnv_Supplementary_Table_S14.md, Table S15 in Eurostat_WorkEnv_Supplementary_Table_S15.md, "
           "Table S16 in Eurostat_WorkEnv_Supplementary_Table_S16.md,", "availability S15/S16 files")
text = rep(text, "The analysis files in the repository correspond to the v0.22 snapshot of this manuscript.",
           "The analysis files in the repository correspond to the v0.23 snapshot of this manuscript.", "availability snapshot v23")

# ---------------------------------------------------------------- structural assertions
diff_idx = None
need("DRAFT v0.22" not in text, "stale draft marker")
need(text.count("DRAFT v0.23") == 1, "v0.23 marker count")
need(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "6 tables")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
need(not re.search(r"\bstable\b", text, re.I), "no stable wording")
need(text.count("Supplementary Table S15") >= 4, "S15 referenced")
need(text.count("Supplementary Table S16") >= 3, "S16 referenced")
# abstract word count
ic = text.find("## Abstract")
je = text.find("**Key words:**")
abs_para = [p.strip() for p in text[ic:je].split("\n") if p.strip() and not p.startswith("##") and not p.startswith("---")]
need(len(abs_para) == 1, f"abstract paragraphs {len(abs_para)}")
aw = len(abs_para[0].split())
need(150 <= aw <= 200, f"abstract words {aw}")

chk.update({"chars": len(text), "lines": text.count("\n") + 1, "diff_chars_vs_v22": len(text) - len(raw),
            "abstract_words": aw, "fails": chk["fails"]})
if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.23.md", "w", encoding="utf-8").write(text)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

# ================================================================ Supplementary Table S15
s15 = []
s15.append("# Supplementary Table S15. Random-effects logit pooled shares of the 13 working-environment categories and paired "
           "FAT versus D_GE4 odds ratios")
s15.append("")
s15.append("**Note.** All share values are percentages of the 13-category sum. The random-effects logit model (DL) pooled the "
           "country shares on the logit scale with a Haldane 0.5 correction for zero cells, within-country binomial variance and a "
           "DerSimonian–Laird estimate of the between-country variance; I² is the percentage of variation attributed to heterogeneity. "
           "The binomial-normal random-intercept logistic model (ML) fitted a binomial country count with a normal random intercept on "
           "the logit scale by maximum likelihood using 80-node adaptive Gauss–Hermite quadrature and no zero-cell correction; tau is "
           "the between-country standard deviation on the logit scale and the pooled share is expit(mu). Sample definitions: main = "
           "restricted main sample (no-information share of at most 0.20 and, for fatal accidents, 13-category sum of at least 20); "
           "full = full valid sample. In the paired contrast, the primary random-effects contrast is the DerSimonian–Laird pooled "
           "log odds ratio (DL OR) of the within-country 2×2 tables with all four cells corrected with 0.5; the paired "
           "random-intercept logistic model (RE-logit OR) assumes a common odds ratio across countries (equation omitted), so its "
           "interval does not absorb between-country heterogeneity in the odds ratio. Country median and the median paired "
           "difference are on the percentage-point scale. Source: Eurostat ESAW hsw_ph3_02, unit NR, sex TOTAL, age TOTAL, NACE "
           "Rev. 2 TOTAL, extracted 2026-12-24.")
s15.append("")
for yr in ("2024", "2014"):
    for sev in ("FAT", "D_GE4"):
        for samp in ("main", "full"):
            block = R[yr][sev][samp]
            kk = next(iter(block.values()))["dl"]["k"]
            sevlabel = "fatal accidents (FAT)" if sev == "FAT" else "non-fatal accidents (D_GE4)"
            s15.append(f"**{yr} {sevlabel} ({samp}, k = {kk})**")
            s15.append("")
            s15.append("| Working-environment category | Code | Country median (%) | Count-weighted (%) | DL pooled share (%) | DL 95% CI | I² (%) | ML pooled share (%) | ML 95% CI | tau |")
            s15.append("|---|---|---:|---:|---:|---|---:|---:|---|---:|")
            for cat in ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]:
                v = block[cat]
                d = v["dl"]
                ml = v["bb_re_ml"]
                s15.append(f"| {CATNAME[cat]} | {cat} | {v['country_median'] * 100:.2f} | {v['count_weighted_aggregate'] * 100:.2f} | "
                           f"{d['pooled_share'] * 100:.2f} | {d['ci_low'] * 100:.2f} to {d['ci_high'] * 100:.2f} | {d['I2']:.1f} | "
                           f"{ml['pooled_share'] * 100:.2f} | {ml['ci_low'] * 100:.2f} to {ml['ci_high'] * 100:.2f} | {ml['tau']:.3f} |")
            s15.append("")
s15.append("**Paired FAT versus D_GE4 contrasts (random-effects odds ratios)**")
s15.append("")
for yr in ("2024", "2014"):
    for samp in ("main", "full"):
        block = PC[yr][samp]
        kk = next(iter(block.values()))["dl_log_or"]["k"]
        s15.append(f"**{yr} paired contrast ({samp}, k = {kk} pairs)**")
        s15.append("")
        s15.append("| Working-environment category | Code | Median paired difference (points) | DL OR | DL 95% CI | I² (%) | Paired RE-logit OR | RE-logit 95% CI |")
        s15.append("|---|---|---:|---:|---|---:|---:|---|")
        for cat in ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]:
            v = block[cat]
            d = v["dl_log_or"]
            r = v["paired_re_logit"]
            s15.append(f"| {CATNAME[cat]} | {cat} | {fneg(v['median_paired_diff_pp'])} | {d['or']:.2f} | {d['ci_low']:.2f} to "
                       f"{d['ci_high']:.2f} | {d['I2']:.1f} | {r['or']:.2f} | {r['ci_low']:.2f} to {r['ci_high']:.2f} |")
        s15.append("")
s15.append("Derivation script: analyze_re_logit_v023.py; results: results_re_logit_v023.json (476 assertions, 0 failures).")
supp15 = "\n".join(s15) + "\n"
io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S15.md", "w", encoding="utf-8").write(supp15)

# ================================================================ Supplementary Table S16
s16 = []
s16.append("# Supplementary Table S16. Minimum detectable change and equivalence bounds for the 2014 to 2024 paired change in "
           "working-environment shares, 25 countries valid in both years")
s16.append("")
s16.append("**Note.** The paired change is the 2024 share minus the 2014 share within a country on the 13-category sum denominator "
           "(percentage points). n = 25 countries valid in both years. The design model is Normal(δ, s) with n = 25, two-sided "
           "α = 0.05 and 80% power; s is the observed standard deviation of the 25 paired changes. MDC_W is the minimum detectable "
           "change of the Wilcoxon signed-rank test obtained by simulating the test 2,000 times (seed 20261226) over a grid of δ; "
           "MDC_W Bonferroni repeats the simulation at α = 0.05/13; MDC_t is the paired t analytic formula; MDC_sign is the exact "
           "two-sided sign test under the same design model. The 90% CI is the 2,000-resample country bootstrap interval (seed "
           "20261224) of the paired median change, and the equivalence margin is the larger absolute endpoint of the 90% CI, the "
           "smallest margin a two-sided 90% equivalence test could support. Source: Eurostat ESAW hsw_ph3_02, extracted 2026-12-24.")
s16.append("")
s16.append("**Panel A. Secondary outcomes and the largest categories**")
s16.append("")
s16.append("| Outcome | Severity | Category | Observed median (points) | 95% CI | 90% CI | MDC_t | MDC_W | MDC_W Bonferroni | MDC_sign | Equivalence margin |")
s16.append("|---|---|---|---:|---|---|---:|---:|---:|---:|---:|")
outname = {"S2": "S2 non-fatal industrial premises change", "S3": "S3 fatal construction sites change",
           "largest D_GE4 median change": "Largest non-fatal median change",
           "largest negative FAT median change": "Largest negative fatal median change",
           "largest FAT median change": "Largest fatal median change"}
for s in M["summary"]:
    s16.append(f"| {outname.get(s['outcome'], s['outcome'])} | {s['severity']} | {CATNAME[s['category']]} ({s['category']}) | "
               f"{fneg(s['observed_median_pp'])} | {fneg(s['ci95_pp'][0])} to {fneg(s['ci95_pp'][1])} | "
               f"{fneg(s['ci90_pp'][0])} to {fneg(s['ci90_pp'][1])} | {s['mdc_t_80_pp']:.2f} | {s['mdc_wilcoxon_80_pp']:.2f} | "
               f"{s['mdc_wilcoxon_80_bonf_pp']:.2f} | {s['mdc_sign_80_pp']:.2f} | {s['equivalence_margin_tost_pp']:.2f} |")
s16.append("")
for sev in ("D_GE4", "FAT"):
    s16.append(f"**Panel B. All 13 categories, {'non-fatal accidents (D_GE4)' if sev == 'D_GE4' else 'fatal accidents (FAT)'}**")
    s16.append("")
    s16.append("| Category | Code | Observed median (points) | 95% CI | 90% CI | s | MDC_t | MDC_W | MDC_W Bonferroni | MDC_sign | Equivalence margin |")
    s16.append("|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|")
    for cat in ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]:
        v = CH[sev][cat]
        s16.append(f"| {CATNAME[cat]} | {cat} | {fneg(v['observed_median_pp'])} | {fneg(v['ci95_pp'][0])} to {fneg(v['ci95_pp'][1])} | "
                   f"{fneg(v['ci90_pp'][0])} to {fneg(v['ci90_pp'][1])} | {v['sd_pp']:.2f} | {v['mdc_t_80_pp']:.2f} | "
                   f"{v['mdc_wilcoxon_80_pp']:.2f} | {v['mdc_wilcoxon_80_bonf_pp']:.2f} | {v['mdc_sign_80_pp']:.2f} | "
                   f"{v['equivalence_margin_tost_pp']:.2f} |")
    s16.append("")
s16.append("Derivation script: analyze_mdc_equiv_v023.py; results: results_mdc_equiv_v023.json (260 assertions, 0 failures).")
supp16 = "\n".join(s16) + "\n"
io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S16.md", "w", encoding="utf-8").write(supp16)

json.dump({"chars_ms": len(text), "chars_s15": len(supp15), "chars_s16": len(supp16),
           "summary_orders": [s["outcome"] for s in M["summary"]]},
          open(S3 / "make_v23_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("S15 written", len(supp15), "chars; S16 written", len(supp16), "chars")

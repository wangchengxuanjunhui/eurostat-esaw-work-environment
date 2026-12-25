# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.24.md from v0.23, and regenerate Supplementary
Tables S15 and S16 with revised notes, and patch Table S13/S14 notes.

Responds to Gate B v0.23 re-review:
- P1-1: replace post hoc equivalence-margin wording in 2.3 and 3.5 (and
  Table S16 note/column) with observed uncertainty interval wording.
- P1-2: state explicitly in 3.2 and Table S14 note that no formal
  country-level benchmark test was performed.
- P1-3: state in 3.2 and Table S14 note that benchmark differences and
  shifted intervals are computed from unrounded values and displayed to
  two decimals.
- P1-4: report I2 across all paired-contrast blocks in 3.4 and all share
  blocks in 3.7, and list all five variance-boundary fits (including the
  2024 full valid sample SPRT and HPR rows) in 3.7 and Table S15 note.
- P2-1: repeat denominator and year definitions consistently in the notes
  of Tables S13 to S16.
- P2-2: identify S2 and S3 in the abstract minimum-detectable-change clause.
v0.23 is left untouched.
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
SRC = Path(__file__).resolve().parent

raw = io.open(S3 / "Manuscript_draft_v0.23.md", encoding="utf-8").read()
M = json.load(open(S2 / "results_mdc_equiv_v023.json", encoding="utf-8"))
G = json.load(open(S2 / "results_re_logit_v023.json", encoding="utf-8"))
B = json.load(open(S2 / "results_benchmark_all13_v022.json", encoding="utf-8"))
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


def rep(text, old, new, tag, count=1):
    n = text.count(old)
    need(n == count, f"{tag}: count={n}")
    if n != count:
        return text
    return text.replace(old, new, count)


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
need(len(lines) == 448 and lines[-1] == "", f"v0.23 line count {len(lines)}")
need(lines[0].startswith("> **DRAFT v0.23"), "header v0.23 anchor")

# ---------------------------------------------------------------- lookups
R = G["re_logit_share"]
PC = G["paired_contrast"]
CH = M["change_2014_2024"]
SUM = {s["outcome"]: s for s in M["summary"]}
need(SUM["S2"]["category"] == "IND" and SUM["S3"]["category"] == "CON", "summary S2/S3 categories")
s2_obs = CH["D_GE4"]["IND"]["observed_median_pp"]
s2_ci90 = CH["D_GE4"]["IND"]["ci90_pp"]
s2_w = CH["D_GE4"]["IND"]["mdc_wilcoxon_80_pp"]
s2_wb = CH["D_GE4"]["IND"]["mdc_wilcoxon_80_bonf_pp"]
s2_t = CH["D_GE4"]["IND"]["mdc_t_80_pp"]
s2_sign = CH["D_GE4"]["IND"]["mdc_sign_80_pp"]
s2_eq = CH["D_GE4"]["IND"]["equivalence_margin_tost_pp"]
s3_obs = CH["FAT"]["CON"]["observed_median_pp"]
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
p24m = PC["2024"]["main"]
p24f = PC["2024"]["full"]
p14m = PC["2014"]["main"]
p14f = PC["2014"]["full"]

# I2 lookups (paired contrast and share blocks)
I2_PC = {}
for yr, samp, blk in (("2024", "main", p24m), ("2024", "full", p24f),
                      ("2014", "main", p14m), ("2014", "full", p14f)):
    I2_PC[(yr, samp)] = {c: blk[c]["dl_log_or"]["I2"] for c in ("PUB", "CON", "IND")}
need(tuple(round(v, 1) for v in I2_PC[("2024", "main")].values()) == (59.4, 89.6, 81.5), "I2 2024 main")
need(tuple(round(v, 1) for v in I2_PC[("2024", "full")].values()) == (56.9, 85.0, 83.1), "I2 2024 full")
need(tuple(round(v, 1) for v in I2_PC[("2014", "main")].values()) == (83.3, 85.8, 82.5), "I2 2014 main")
need(tuple(round(v, 1) for v in I2_PC[("2014", "full")].values()) == (79.0, 81.1, 79.8), "I2 2014 full")
all_pc_i2 = [v["dl_log_or"]["I2"] for yr in ("2024", "2014") for samp in ("main", "full")
             for v in PC[yr][samp].values()]
need(round(min(all_pc_i2), 1) == 0.0 and round(max(all_pc_i2), 1) == 90.5, "paired I2 overall range")

fat_i2, ge_i2 = [], []
for yr in ("2024", "2014"):
    for samp in ("main", "full"):
        for cat, v in R[yr]["FAT"][samp].items():
            fat_i2.append(v["dl"]["I2"])
        for cat, v in R[yr]["D_GE4"][samp].items():
            ge_i2.append(v["dl"]["I2"])
need(round(min(fat_i2), 1) == 0.0 and round(max(fat_i2), 1) == 92.0, "fatal share I2 range")
need(round(min(ge_i2), 1) == 94.6 and round(max(ge_i2), 1) == 100.0, "non-fatal share I2 range")

# variance boundary fits: tau displayed as 0.000 at 3 decimals in Table S15
tau_zero = []
for yr in ("2024", "2014"):
    for sev in ("FAT", "D_GE4"):
        for samp in ("main", "full"):
            for cat in ("IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"):
                v = R[yr][sev][samp][cat]["bb_re_ml"]
                if round(v["tau"], 3) == 0.0:
                    tau_zero.append((yr, sev, samp, cat, v["tau"]))
need([(a, b, c, d) for a, b, c, d, _ in tau_zero] ==
     [("2024", "FAT", "main", "SPRT"), ("2024", "FAT", "main", "HPR"),
      ("2024", "FAT", "full", "SPRT"), ("2024", "FAT", "full", "HPR"),
      ("2014", "FAT", "main", "HLTH")], f"tau zero rows {tau_zero}")

# benchmarking rounding values
Brows = {sev: {r["cat"]: r for r in B["rows"][sev]["rows"]} for sev in ("D_GE4", "FAT")}
need(abs(Brows["D_GE4"]["SERV"]["diff"] - (-0.90)) < 1e-9, "SERV diff -0.90")
need(abs(Brows["FAT"]["IND"]["shifted_ci"][0] - (-7.80)) < 1e-9, "FAT IND shifted low -7.80")

# ---------------------------------------------------------------- header
NEW_HEADER = (
    "> **DRAFT v0.24 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.23 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.24 revises the observed 90% interval endpoints of the 2014 to 2024 paired "
    "changes as observed uncertainty intervals with no equivalence interpretation (P1-1), states that no formal country-level "
    "benchmark test was performed and that displayed benchmark differences use unrounded values (P1-2 and P1-3), adds the complete "
    "random-effects I² and variance-boundary diagnostics across all paired-contrast and share blocks (P1-4), specifies the "
    "denominator and year consistently in the notes of Supplementary Tables S13 to S16 (P2-1) and names S2 and S3 in the abstract "
    "minimum-detectable-change clause (P2-2). Harvard author-date citations, 6 tables, 5 figure legends, 3 Safety Science "
    "self-citations. Descriptive ecological analysis; no causal claims."
)
lines[0] = NEW_HEADER
text = "\n".join(lines)

# ---------------------------------------------------------------- abstract (P2-2 + word budget)
OLD_A1 = "29 countries with valid data, 2014–2024."
NEW_A1 = "29 countries, 2014–2024."
text = rep(text, OLD_A1, NEW_A1, "abstract 29 countries")

OLD_A2 = ("Shares of the 13 classified working-environment categories used the 13-category sum denominator, with country medians "
          "as the primary summary; count-weighted aggregates were secondary.")
NEW_A2 = ("Shares of the 13 working-environment categories used the 13-category sum denominator, with country medians primary "
          "and count-weighted aggregates secondary.")
text = rep(text, OLD_A2, NEW_A2, "abstract shares sentence")

OLD_A3 = ("The 2024 main sample required a no-information share of at most 20% (and for fatal accidents at least 20 classified fatal "
          "accidents): 25 countries for non-fatal accidents with more than three days of absence (D_GE4), 17 for fatal accidents "
          "(FAT) and 15 complete pairs.")
NEW_A3 = ("The 2024 main sample required a no-information share of at most 20% (and for fatal accidents at least 20 classified fatal "
          "accidents): 25 countries for non-fatal accidents with over three days of absence (D_GE4), 17 for fatal accidents "
          "(FAT) and 15 complete pairs.")
text = rep(text, OLD_A3, NEW_A3, "abstract main sample sentence")

OLD_ABS = "Between 2014 and 2024, no change was detected after Benjamini–Hochberg correction (minimum detectable change 2.42 and 7.24 points)."
NEW_ABS = ("Between 2014 and 2024, no change was detected after Benjamini–Hochberg correction (minimum detectable change 2.42 "
           "points for S2 non-fatal industrial premises and 7.24 for S3 fatal construction sites).")
text = rep(text, OLD_ABS, NEW_ABS, "abstract MDC clause")

# ---------------------------------------------------------------- 2.3 methods (P1-1)
OLD_23_CI = ("The 90% bootstrap interval of the paired median change (2,000 country resamples, seed 20261224) was used to define "
             "the smallest equivalence margin that a two-sided 90% equivalence test could support, taken as the larger absolute "
             "endpoint of the interval (Supplementary Table S16).")
NEW_23_CI = ("The 90% bootstrap interval of the paired median change (2,000 country resamples, seed 20261224) is reported as an "
             "observed uncertainty interval around the paired median change, and the larger absolute endpoint of this observed "
             "interval is listed in Supplementary Table S16 as an interval endpoint with no equivalence interpretation.")
text = rep(text, OLD_23_CI, NEW_23_CI, "2.3 90pct interval wording")

# ---------------------------------------------------------------- 3.2 benchmark (P1-2, P1-3)
OLD_32_END = ("The EU27 aggregate is a count-weighted value from a single extraction without a reported sampling variance and refers "
              "to 2023 while the country medians refer to 2024, so these intervals express only the bootstrap uncertainty of the "
              "country median around a fixed reference and the contrasts remain descriptive.")
NEW_32_END = ("The EU27 aggregate is a count-weighted value from a single extraction without a reported sampling variance and refers "
              "to 2023 while the country medians refer to 2024, so these intervals express only the bootstrap uncertainty of the "
              "country median around a fixed reference and the contrasts remain descriptive. Differences and shifted intervals "
              "were computed from unrounded values and are displayed to two decimals. No formal country-level benchmark test was "
              "performed.")
text = rep(text, OLD_32_END, NEW_32_END, "3.2 no formal test + rounding")

# ---------------------------------------------------------------- 3.4 paired I2 (P1-4)
def i2triple(yr, samp):
    d = I2_PC[(yr, samp)]
    return f"{d['PUB']:.1f}%, {d['CON']:.1f}% and {d['IND']:.1f}%"

I2_PAIRED = (
    f"The DerSimonian–Laird I² for public areas, construction sites and industrial premises was {i2triple('2024', 'main')} "
    f"in the 2024 main pairs, {i2triple('2024', 'full')} in the 2024 full valid pairs, {i2triple('2014', 'main')} in the 2014 "
    f"main pairs and {i2triple('2014', 'full')} in the 2014 full valid pairs, and across all 13 categories and the four "
    f"paired-contrast blocks I² ranged from {min(all_pc_i2):.1f}% to {max(all_pc_i2):.1f}% (Supplementary Table S15)."
)
OLD_34_END = ("The 2014 contrast and the full valid samples of 28 pairs in 2024 and 26 pairs in 2014 gave odds ratios in the same "
              "direction (Supplementary Table S15).")
NEW_34_END = OLD_34_END + " " + I2_PAIRED
text = rep(text, OLD_34_END, NEW_34_END, "3.4 I2 across blocks")

# ---------------------------------------------------------------- 3.5 MDC wording (P1-1)
OLD_35 = ("The 90% bootstrap intervals of the paired median changes were −2.14 to 0.89 points for S2 and −1.32 to 5.71 points for "
          "S3, so a true change larger than about 2.14 and 5.71 points respectively could be excluded but smaller changes could "
          "not; the observed median changes (−0.53 and +1.50 points) therefore indicate that no change was detected, not that the "
          "composition was unchanged or equivalent to zero.")
NEW_35 = ("The 90% bootstrap intervals of the paired median changes were −2.14 to 0.89 points for S2 and −1.32 to 5.71 points for "
          "S3. These observed intervals describe the bootstrap uncertainty around the observed median changes and are reported as "
          "uncertainty summaries only, without a formal equivalence test, so a change of the observed order remains compatible "
          "with the data and smaller changes cannot be excluded. The observed median changes (−0.53 and +1.50 points) therefore "
          "indicate that no change was detected, not that the composition was unchanged or equivalent to zero.")
text = rep(text, OLD_35, NEW_35, "3.5 observed interval wording")

# ---------------------------------------------------------------- 3.7 RE diagnostics (P1-4)
OLD_37 = ("and in three rare-category fits the between-country variance fell on the boundary (sports area and high-pressure "
          "environments in 2024, health and medical facilities in 2014).")
NEW_37 = ("and in five rare-category fits the between-country standard deviation tau was 0.000 at three decimals, corresponding to "
          "the variance boundary (sports area and high-pressure environments in both the 2024 main sample and the 2024 full "
          "valid sample, and health and medical facilities in the 2014 main sample).")
text = rep(text, OLD_37, NEW_37, "3.7 five tau boundary fits")

I2_SHARE = (
    f"Across the eight share blocks, the DerSimonian–Laird I² ranged from {min(fat_i2):.1f}% to {max(fat_i2):.1f}% in the fatal "
    f"share blocks and from {min(ge_i2):.1f}% to {max(ge_i2):.1f}% in the non-fatal share blocks (Supplementary Table S15)."
)
OLD_LIM_RE = ("LIMITPLACEHOLDER")
# insert the share I2 sentence after the 3.7 paragraph end
OLD_37_TAIL = ("and in five rare-category fits the between-country standard deviation tau was 0.000 at three decimals, corresponding "
               "to the variance boundary (sports area and high-pressure environments in both the 2024 main sample and the 2024 "
               "full valid sample, and health and medical facilities in the 2014 main sample).")
NEW_37_TAIL = OLD_37_TAIL + " " + I2_SHARE
text = rep(text, OLD_37_TAIL, NEW_37_TAIL, "3.7 share I2 sentence")

# ---------------------------------------------------------------- availability snapshot
text = rep(text, "The analysis files in the repository correspond to the v0.23 snapshot of this manuscript.",
           "The analysis files in the repository correspond to the v0.24 snapshot of this manuscript.", "availability snapshot v24")

# ---------------------------------------------------------------- structural assertions
need("DRAFT v0.23" not in text, "stale draft marker")
need(text.count("DRAFT v0.24") == 1, "v0.24 marker count")
need(len(re.findall(r"^### Table (\d+)\.", text, re.M)) == 6, "6 tables")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
need(not re.search(r"\bstable\b", text, re.I), "no stable wording")
need("equivalence margin" not in text.lower(), "equivalence margin wording removed")
need("equivalence bounds" not in text.lower(), "equivalence bounds wording removed")
need("could be excluded" not in text, "could be excluded removed")
need("equivalence test could support" not in text, "equivalence test could support removed")
need("No formal country-level benchmark test was performed." in text, "no formal benchmark test stated")
need("Differences and shifted intervals were computed from unrounded values and are displayed to two decimals." in text, "rounding note in 3.2")
need(I2_PAIRED in text, "3.4 paired I2 sentence")
need(I2_SHARE in text, "3.7 share I2 sentence")
need("five rare-category fits the between-country standard deviation tau was 0.000" in text, "five boundary fits")

# abstract word count
ic = text.find("## Abstract")
je = text.find("**Key words:**")
abs_para = [p.strip() for p in text[ic:je].split("\n") if p.strip() and not p.startswith("##") and not p.startswith("---")]
need(len(abs_para) == 1, f"abstract paragraphs {len(abs_para)}")
aw = len(abs_para[0].split())
need(150 <= aw <= 200, f"abstract words {aw}")
need("(minimum detectable change 2.42 points for S2 non-fatal industrial premises and 7.24 for S3 fatal construction sites)" in abs_para[0], "abstract names S2 and S3")

chk.update({"chars": len(text), "lines": text.count("\n") + 1, "diff_chars_vs_v23": len(text) - len(raw),
            "abstract_words": aw, "fails": chk["fails"]})
if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.24.md", "w", encoding="utf-8").write(text)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

# ================================================================ Supplementary Table S15
s15 = []
s15.append("# Supplementary Table S15. Random-effects logit pooled shares of the 13 working-environment categories and paired "
           "FAT versus D_GE4 odds ratios")
s15.append("")
s15.append("**Note.** All share values are percentages of the 13-category sum denominator, and each block heading states its year "
           "(2024 or 2014), severity category and sample. The random-effects logit model (DL) pooled the country shares on the "
           "logit scale with a Haldane 0.5 correction for zero cells, within-country binomial variance and a DerSimonian–Laird "
           "estimate of the between-country variance. I² is the percentage of variation attributed to heterogeneity and is "
           "reported for every share block and every paired-contrast block. The binomial-normal random-intercept logistic model "
           "(ML) fitted a binomial country count with a normal random intercept on the logit scale by maximum likelihood using "
           "80-node adaptive Gauss–Hermite quadrature and no zero-cell correction. tau is the between-country standard "
           "deviation on the logit scale and the pooled share is expit(mu). Five rare-category fits have tau displayed as 0.000 "
           "at three decimals, corresponding to the variance boundary: sports area and high-pressure environments in the 2024 "
           "main fatal block and in the 2024 full valid fatal block, and health and medical facilities in the 2014 main fatal "
           "block. Sample definitions: main = restricted main sample (no-information share of at most 0.20 and, for fatal "
           "accidents, 13-category sum of at least 20), full = full valid sample. In the paired contrast, the primary "
           "random-effects contrast is the DerSimonian–Laird pooled log odds ratio (DL OR) of the within-country 2×2 tables "
           "with all four cells corrected with 0.5, and the paired contrast is the 2024 or 2014 FAT share minus the D_GE4 share "
           "within a country. The paired random-intercept logistic model (RE-logit OR) assumes a common odds ratio across "
           "countries (equation omitted), so its interval does not absorb between-country heterogeneity in the odds ratio. "
           "Country median and the median paired difference are on the percentage-point scale. Source: Eurostat ESAW "
           "hsw_ph3_02, unit NR, sex TOTAL, age TOTAL, NACE Rev. 2 TOTAL, extracted 2026-12-24.")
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
s16.append("# Supplementary Table S16. Minimum detectable change and observed 90% interval endpoints for the 2014 to 2024 paired "
           "change in working-environment shares, 25 countries valid in both years")
s16.append("")
s16.append("**Note.** The paired change is the 2024 share minus the 2014 share within a country on the 13-category sum denominator "
           "(percentage points), so the table refers to the 2014 to 2024 change. n = 25 countries valid in both years. The design "
           "model is Normal(δ, s) with n = 25, two-sided α = 0.05 and 80% power. s is the observed standard deviation of the 25 "
           "paired changes. MDC_W is the minimum detectable change of the Wilcoxon signed-rank test obtained by simulating the "
           "test 2,000 times (seed 20261226) over a grid of δ. MDC_W Bonferroni repeats the simulation at α = 0.05/13. MDC_t is "
           "the paired t analytic formula. MDC_sign is the exact two-sided sign test under the same design model. The 90% CI is "
           "the 2,000-resample country bootstrap interval (seed 20261224) of the paired median change, and the last column gives "
           "the larger absolute endpoint of this observed 90% CI as an observed uncertainty summary with no equivalence "
           "interpretation. No formal equivalence test was performed and the 90% CI carries no equivalence interpretation. "
           "Source: Eurostat ESAW hsw_ph3_02, extracted 2026-12-24.")
s16.append("")
s16.append("**Panel A. Secondary outcomes and the largest categories**")
s16.append("")
s16.append("| Outcome | Severity | Category | Observed median (points) | 95% CI | 90% CI | MDC_t | MDC_W | MDC_W Bonferroni | MDC_sign | Larger absolute 90% CI endpoint |")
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
    s16.append("| Category | Code | Observed median (points) | 95% CI | 90% CI | s | MDC_t | MDC_W | MDC_W Bonferroni | MDC_sign | Larger absolute 90% CI endpoint |")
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

# ================================================================ Patch S13 and S14 notes (P2-1, P1-2, P1-3)
supp_path = S3 / "Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md"
s14_path = S3 / "Eurostat_WorkEnv_Supplementary_Table_S14.md"
supp = io.open(supp_path, encoding="utf-8").read()
s14 = io.open(s14_path, encoding="utf-8").read()
if "All values in Table S13 refer to 2024" not in supp:
    io.open(SRC / "supp_S11_S13_pre_v024.md", "w", encoding="utf-8").write(supp)
if "Differences and shifted intervals were computed from unrounded values" not in s14:
    io.open(SRC / "Table_S14_pre_v024.md", "w", encoding="utf-8").write(s14)

NEW_S13 = ("Note. All values in Table S13 refer to 2024 and use the 13-category sum as the main denominator. Each cell gives the "
           "country share as a percentage of the 13-category sum with its Wilson 95% interval in parentheses.")
if NEW_S13 not in supp:
    OLD_S13 = ("Note. Each cell gives the country share as a percentage of the 13-category sum (main denominator) with its Wilson 95% "
               "interval in parentheses.")
    supp = rep(supp, OLD_S13, NEW_S13, "S13 note year+denominator")

NEW_S14 = ("**Note.** All values are percentages of the 13-category sum denominator, and the country medians refer to 2024 while "
           "the EU27 aggregate refers to 2023. Country median is the median across the 2024 restricted main sample (25 countries "
           "for non-fatal accidents and 17 countries for fatal accidents).")
if NEW_S14 not in s14:
    OLD_S14 = ("**Note.** All values are percentages of the 13-category sum. Country median is the median across the 2024 restricted "
               "main sample (25 countries for non-fatal accidents and 17 countries for fatal accidents).")
    s14 = rep(s14, OLD_S14, NEW_S14, "S14 note year+denominator")

NEW_S14B = ("The aggregate is a single value from one extraction without a reported sampling variance and refers to 2023 while the "
            "country medians refer to 2024. Differences and shifted intervals were computed from unrounded values and are "
            "displayed to two decimals, so a displayed difference can differ by 0.01 points from the difference of the two "
            "displayed values. No formal country-level benchmark test was performed and the contrasts are descriptive. Source: "
            "Eurostat ESAW hsw_ph3_02")
if NEW_S14B not in s14:
    OLD_S14B = ("The aggregate is a single value from one extraction without a reported sampling variance and refers to 2023 while the "
                "country medians refer to 2024. Source: Eurostat ESAW hsw_ph3_02")
    s14 = rep(s14, OLD_S14B, NEW_S14B, "S14 note rounding + no formal test")

io.open(supp_path, "w", encoding="utf-8").write(supp)
io.open(s14_path, "w", encoding="utf-8").write(s14)

chk["s13_chars"] = len(supp)
chk["s14_chars"] = len(s14)
chk["s15_chars"] = len(supp15)
chk["s16_chars"] = len(supp16)
chk["s13_note"] = "All values in Table S13 refer to 2024 and use the 13-category sum as the main denominator."
chk["tau_zero_rows"] = [[a, b, c, d] for a, b, c, d, _ in tau_zero]
chk["fails"] = chk["fails"]
json.dump({"chars_ms": len(text), "chars_s15": len(supp15), "chars_s16": len(supp16),
           "chars_s13": len(supp), "chars_s14": len(s14),
           "summary_orders": [s["outcome"] for s in M["summary"]],
           "fails": chk["fails"]},
          open(S3 / "make_v24_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("S15", len(supp15), "S16", len(supp16), "S13", len(supp), "S14", len(s14))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

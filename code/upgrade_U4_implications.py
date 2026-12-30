# -*- coding: utf-8 -*-
"""退稿处理车道 R-03 · 内容升级 U4：结论强度校准、作业场所安全含义与退稿意见对应增量（JOSE 改投）。

只读输入（不联网、不改原始数据与既有稿件）：
  1) 阶段2 面板 wrkenv_panel.csv（341 行，13 类作业环境，2014-2024，31 国）
  2) 阶段2 冻结结果 results_main_restricted_v09.json（受限主样本构成与配对差）
  3) 阶段2 冻结结果 results_change_restricted_v027.json（2014-2024 配对变化与 MDC）
  4) 阶段3 upgrade_U1_external_validation.json（外部基准核验摘要）
  5) 阶段3 upgrade_U2_uncertainty.json（Wilson 与 Newcombe 区间摘要）
  6) 阶段3 upgrade_U3_robustness.json（稳健性与多重检验摘要）
  7) 阶段3 原安全科学投稿稿 Manuscript_draft_v0.34_SafetyScience_submission.md（只读审计）

本脚本产出（五组）：
  A. 原稿结论强度审计：对 v0.34 正文（References 之前）做因果/风险/过度声称词扫描，逐词分类
     （否定或边界语境、统计术语、引用他人、官方产品名、描述性比较），列出 v1 需校准的措辞点；
     核验非检出表述（no change was detected / non-detection does not imply equivalence 等）在位。
  B. 主张—证据阶梯：5 条核心主张逐条挂接效应量、95% CI、样本量、p 与 q，标明证据层级
     （主结局 P1-P3、次要结局 S1-S3、外部对照、稳健性）与允许的措辞上限。
  C. 含义量化：每 100 起分类事故的场所构成；三类致死高发场所（公共区域、建筑工地、农林养殖林区）
     合并份额、同国同年配对差中位及 seeded bootstrap 95% CI、配对符号计数；受限主样本的
     计数加权合并份额与覆盖份额；FAT PUB 与 D_GE4 IND 国家中位跨五套规格的范围；分量恒等核验。
  D. 措辞规则 C1-C7：v1 写作与 STROBE 必须遵守的结论强度规则。
  E. JOSE v1 预写英文段落：Conclusions、Implications for occupational safety practice 与摘要
     结论句，逐数字白名单核验（所有数字必须来自冻结结果或设计常量）。
  F. 与 Safety Science 退稿意见对应的实质增量：逐句对应 U1-U4 新增证据与门禁计数。

输出：
  upgrade_U4_implications.json
"""
import csv
import hashlib
import json
import math
import random
import re
import statistics as st
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-Eurostat作业环境"
S3 = BASE / "阶段3-Eurostat作业环境"
PANEL = S2 / "wrkenv_panel.csv"
R09 = S2 / "results_main_restricted_v09.json"
CHANGE = S2 / "results_change_restricted_v027.json"
U1 = S3 / "upgrade_U1_external_validation.json"
U2 = S3 / "upgrade_U2_uncertainty.json"
U3 = S3 / "upgrade_U3_robustness.json"
MANUSCRIPT = S3 / "Manuscript_draft_v0.34_SafetyScience_submission.md"
OUT_JSON = S3 / "upgrade_U4_implications.json"

SEED = 20261224
BOOT_B = 2000
CATS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT",
        "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
SHORT = {"IND": "ind", "CON": "con", "AGR": "agr", "SERV": "serv", "HLTH": "hlth",
         "PUB": "pub", "HOM_IN": "homin", "SPRT": "sprt", "AIR": "air",
         "UNDGRD": "undgrd", "WTR": "wtr", "HPR": "hpr", "OTH": "oth"}
FOCUS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB"]
PRIMARY = ["PUB", "CON", "IND"]
COMB3 = ["PUB", "CON", "AGR"]

checks = []


def check(name, cond, got=None, expected=None):
    rec = {"name": name, "pass": bool(cond), "got": got, "expected": expected}
    checks.append(rec)
    if not cond:
        print("FAIL:", name, got, expected)
    return bool(cond)


def sha256(path):
    h = hashlib.sha256(path.read_bytes()).hexdigest()
    return {"sha256": h, "sha256_16": h[:16], "bytes": path.stat().st_size}


def r2(x):
    return None if x is None else round(x, 2)


def r4(x):
    return None if x is None else round(x, 4)


def pctl(sv, p):
    sv = sorted(sv)
    return sv[int(p * (len(sv) - 1))]


def med(v):
    return st.median(v)


def load_panel():
    ints = {"year", "flag_b_pair", "main_ge4", "main_fat", "clean_ge4", "clean_fat",
            "complete_pair", "fat_ge20", "fat_ge10", "valid_ge4", "valid_fat",
            "flag_b_ge4", "flag_u_ge4", "flag_e_ge4", "flag_b_fat", "flag_u_fat", "flag_e_fat"}
    rows = []
    with open(PANEL, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            rr = {}
            for k, v in r.items():
                if k == "geo":
                    rr[k] = v
                elif k in ints:
                    rr[k] = int(float(v))
                else:
                    rr[k] = None if v in ("", None) else float(v)
            rows.append(rr)
    return rows


# --------------------------------------------------------------------------
# A. 原稿结论强度审计
# --------------------------------------------------------------------------
CAVEAT_MARKERS = [
    "no causal", "cannot", "not ", "neither", "rather than", "does not", "do not",
    "does not identify", "not identify", "unavailable", "without",
]
THIRD_PARTY_MARKERS = ["et al.", "takala", "salminen", "coelho", "castaldo", "rađenović"]


def classify_context(line, extra_allowed=None):
    low = line.lower()
    if extra_allowed and any(m.lower() in low for m in extra_allowed):
        return "official_or_third_party"
    if any(m in low for m in CAVEAT_MARKERS):
        return "caveated_or_negated"
    if any(m in low for m in THIRD_PARTY_MARKERS):
        return "cites_other_work"
    return "unclassified"


def audit_claim_strength(text):
    lines = text.splitlines()
    ref_idx = next(i for i, l in enumerate(lines) if l.strip() == "## References")
    body = lines[:ref_idx]
    body_text = "\n".join(body)
    patterns = {
        "cause_family": r"\b(cause[sd]?|causal|causation)\b",
        "effect_noun": r"\beffect\b",
        "random_effects_term": r"random[- ]effects",
        "impact": r"\bimpact",
        "due_to": r"\bdue to\b",
        "led_to": r"\b(led|leads?) to\b",
        "attribut_family": r"\battribut",
        "risk": r"\brisk(s)?\b",
        "driver_family": r"\bdriv",
        "determinant": r"\bdeterminant",
        "prevent_family": r"\bprevent",
        "prove_confirm_demonstrate": r"\b(prove[sd]?|proven|confirm\w*|demonstrat\w*)\b",
        "associated_with": r"\bassociated with\b",
        "significant_word": r"\bsignificant\b",
        "evidence_of": r"\bevidence of\b",
    }
    allowed_extra = {
        "cause_family": ["causes and circumstances of accidents at work"],
    }
    out = {}
    for key, pat in patterns.items():
        rx = re.compile(pat, re.I)
        hits = []
        for i, line in enumerate(body, start=1):
            for m in rx.finditer(line):
                ctx = classify_context(line, allowed_extra.get(key))
                s = max(0, m.start() - 70)
                e = min(len(line), m.end() + 70)
                hits.append({
                    "line": i,
                    "match": m.group(0),
                    "context_class": ctx,
                    "excerpt": line[s:e].replace("|", "/"),
                })
        out[key] = {
            "n": len(hits),
            "n_unclassified": sum(1 for h in hits if h["context_class"] == "unclassified"),
            "hits": hits,
        }
    # 统计术语单独归并：random-effects 在正文中全部指统计学模型
    stat_src = re.compile(r"random[- ]effects", re.I)
    stat_n = sum(len(stat_src.findall(l)) for l in body)
    # 非检出表述在位核验
    non_detection = {
        "no_change_was_detected": body_text.count("no change was detected"),
        "non_detection_does_not_imply_equivalence": body_text.count("non-detection does not imply equivalence"),
        "not_equivalent_to_zero": body_text.count("not that the composition was unchanged or equivalent to zero"),
        "minimum_detectable_change": len(re.findall(r"minimum detectable change", body_text, re.I)),
        "mdc_2_63_present": body_text.count("2.63"),
        "mdc_4_80_present": body_text.count("4.80"),
    }
    # v1 需校准的措辞点（本地注释，不自动改稿）
    wording_notes = [
        {
            "item": "L145 裸用 significant 一词",
            "detail": "joint test of year indicators for construction sites p = 0.0073 使用了 'was significant'，"
                      "紧随其后已写明反映年度均值波动而非 2014-to-2024 配对变化；v1 建议改为"
                      "'gave p = 0.0073' 并保留原解释，避免与主结局显著性口径混淆。",
        },
        {
            "item": "L1 Safety Science 版本头",
            "detail": "v0.34 首行为 Safety Science 投稿版内部说明（含 no causal claims），v1 重写题名页时移除。",
        },
        {
            "item": "L21 driver_family 命中 1 次",
            "detail": "macro-level drivers 出自 Castaldo 等他人研究的转述，不属本稿声称，保留。",
        },
        {
            "item": "L17 attributed 2.9 million deaths",
            "detail": "转述 Takala 等全球疾病负担估计，属他人数据，保留。",
        },
    ]
    return {
        "body_lines_scanned": len(body),
        "body_last_line_before_references": body[-1][:60],
        "n_body_chars": len(body_text),
        "keywords": out,
        "random_effects_statistical_occurrences": stat_n,
        "non_detection_phrases": non_detection,
        "wording_notes_for_v1": wording_notes,
    }


# --------------------------------------------------------------------------
# B. 主张—证据阶梯
# --------------------------------------------------------------------------
def build_claim_ladder(r09, change, u1, u2, u3):
    mc24 = r09["main_composition"]["2024"]
    mp24 = r09["main_paired"]["2024"]["by_category"]
    mp14 = r09["main_paired"]["2014"]["by_category"]
    ch = change["summary"]
    err = change["mdc_restricted"]
    sum_u3 = u3["summary"]
    sum_u1 = u1["summary"]
    sum_u2 = u2["summary"]
    claims = [
        {
            "id": "CLAIM-1",
            "statement": "In 2024 recorded fatal accidents were concentrated in public areas, industrial premises, "
                         "construction sites and agricultural areas (descriptive composition, country medians).",
            "evidence_level": "descriptive primary composition (2024 restricted main sample, n=17)",
            "statistics": {
                "PUB": {"median_pct": r2(mc24["FAT"]["PUB"]["median"] * 100),
                        "ci95_pct": [r2(mc24["FAT"]["PUB"]["ci95"][0] * 100), r2(mc24["FAT"]["PUB"]["ci95"][1] * 100)],
                        "n": mc24["FAT"]["PUB"]["n"]},
                "IND": {"median_pct": r2(mc24["FAT"]["IND"]["median"] * 100),
                        "ci95_pct": [r2(mc24["FAT"]["IND"]["ci95"][0] * 100), r2(mc24["FAT"]["IND"]["ci95"][1] * 100)],
                        "n": mc24["FAT"]["IND"]["n"]},
                "CON": {"median_pct": r2(mc24["FAT"]["CON"]["median"] * 100),
                        "ci95_pct": [r2(mc24["FAT"]["CON"]["ci95"][0] * 100), r2(mc24["FAT"]["CON"]["ci95"][1] * 100)],
                        "n": mc24["FAT"]["CON"]["n"]},
                "AGR": {"median_pct": r2(mc24["FAT"]["AGR"]["median"] * 100),
                        "ci95_pct": [r2(mc24["FAT"]["AGR"]["ci95"][0] * 100), r2(mc24["FAT"]["AGR"]["ci95"][1] * 100)],
                        "n": mc24["FAT"]["AGR"]["n"]},
            },
            "allowed_wording": "median share in 2024 was X% (95% CI ...), based on 17 countries",
            "forbidden_wording": "risk of fatal accident in public areas; workers are more likely to die in ...",
        },
        {
            "id": "CLAIM-2",
            "statement": "Recorded non-fatal accidents were concentrated in industrial premises, commercial services "
                         "and office areas and public areas (descriptive composition, country medians).",
            "evidence_level": "descriptive primary composition (2024 restricted main sample, n=25)",
            "statistics": {
                "IND": {"median_pct": r2(mc24["D_GE4"]["IND"]["median"] * 100),
                        "ci95_pct": [r2(mc24["D_GE4"]["IND"]["ci95"][0] * 100), r2(mc24["D_GE4"]["IND"]["ci95"][1] * 100)],
                        "n": mc24["D_GE4"]["IND"]["n"]},
                "SERV": {"median_pct": r2(mc24["D_GE4"]["SERV"]["median"] * 100),
                         "ci95_pct": [r2(mc24["D_GE4"]["SERV"]["ci95"][0] * 100), r2(mc24["D_GE4"]["SERV"]["ci95"][1] * 100)],
                         "n": mc24["D_GE4"]["SERV"]["n"]},
                "PUB": {"median_pct": r2(mc24["D_GE4"]["PUB"]["median"] * 100),
                        "ci95_pct": [r2(mc24["D_GE4"]["PUB"]["ci95"][0] * 100), r2(mc24["D_GE4"]["PUB"]["ci95"][1] * 100)],
                        "n": mc24["D_GE4"]["PUB"]["n"]},
                "CON": {"median_pct": r2(mc24["D_GE4"]["CON"]["median"] * 100),
                        "ci95_pct": [r2(mc24["D_GE4"]["CON"]["ci95"][0] * 100), r2(mc24["D_GE4"]["CON"]["ci95"][1] * 100)],
                        "n": mc24["D_GE4"]["CON"]["n"]},
            },
            "allowed_wording": "median share in 2024 was X%, not a rate or risk per worker",
            "forbidden_wording": "non-fatal accident rate; exposure prevalence",
        },
        {
            "id": "CLAIM-3",
            "statement": "Within the same country-year, the fatal working-environment profile differs from the "
                         "non-fatal profile: higher fatal shares in public areas and construction sites, lower in "
                         "industrial premises.",
            "evidence_level": "primary paired outcomes P1-P3 (2024 complete pairs n=15; secondary S1 2014 n=17); "
                              "robustness across 30 threshold grids, denominators, flag exclusions, leave-one-out and EU27 external",
            "statistics": {
                "P1_PUB": {"median_diff_pp": r2(mp24["PUB"]["median"] * 100),
                           "ci95_pp": [r2(mp24["PUB"]["ci95"][0] * 100), r2(mp24["PUB"]["ci95"][1] * 100)],
                           "n_pairs": mp24["PUB"]["n"], "n_pos": mp24["PUB"]["n_pos"], "n_neg": mp24["PUB"]["n_neg"],
                           "wilcoxon_p": mp24["PUB"]["wilcoxon_p"], "bh_q": mp24["PUB"]["bh_q"],
                           "newcombe_ci_excl0_pos": u2["paired_focus_2024"]["PUB"]["n_ci_excl0_pos"]},
                "P2_CON": {"median_diff_pp": r2(mp24["CON"]["median"] * 100),
                           "ci95_pp": [r2(mp24["CON"]["ci95"][0] * 100), r2(mp24["CON"]["ci95"][1] * 100)],
                           "n_pairs": mp24["CON"]["n"], "n_pos": mp24["CON"]["n_pos"], "n_neg": mp24["CON"]["n_neg"],
                           "wilcoxon_p": mp24["CON"]["wilcoxon_p"], "bh_q": mp24["CON"]["bh_q"],
                           "newcombe_ci_excl0_pos": u2["paired_focus_2024"]["CON"]["n_ci_excl0_pos"]},
                "P3_IND": {"median_diff_pp": r2(mp24["IND"]["median"] * 100),
                           "ci95_pp": [r2(mp24["IND"]["ci95"][0] * 100), r2(mp24["IND"]["ci95"][1] * 100)],
                           "n_pairs": mp24["IND"]["n"], "n_pos": mp24["IND"]["n_pos"], "n_neg": mp24["IND"]["n_neg"],
                           "wilcoxon_p": mp24["IND"]["wilcoxon_p"], "bh_q": mp24["IND"]["bh_q"],
                           "newcombe_ci_excl0_neg": u2["paired_focus_2024"]["IND"]["n_ci_excl0_neg"]},
                "S1_2014": {"PUB": r2(mp14["PUB"]["median"] * 100), "CON": r2(mp14["CON"]["median"] * 100),
                            "IND": r2(mp14["IND"]["median"] * 100), "n_pairs": mp14["PUB"]["n"]},
                "threshold_grid_30": u3["A_threshold_grid"]["summary"]["2024"]["pair_sign_match_baseline_cells"],
                "loo_max_shift_pp_2024_composition": max(
                    max(v["max_abs_shift_pp"] for v in sum_u3["loo_focus_2024"]["composition_D_GE4"].values()),
                    max(v["max_abs_shift_pp"] for v in sum_u3["loo_focus_2024"]["composition_FAT"].values()),
                ),
                "loo_max_shift_pp_2024_paired": max(
                    v["max_abs_shift_pp"] for v in sum_u3["loo_focus_2024"]["paired"].values()
                ),
            },
            "allowed_wording": "median FAT minus D_GE4 difference was +15.50 percentage points (95% CI 12.04 to 18.18) "
                               "in 14 of 15 pairs; a difference in case composition",
            "forbidden_wording": "fatal accidents are caused by public areas; risk increased by 15.50 points",
        },
        {
            "id": "CLAIM-4",
            "statement": "No change in composition between 2014 and 2024 was detected after BH correction; "
                         "non-detection is not equivalence.",
            "evidence_level": "secondary outcomes S2 and S3 in restricted complete-report paired panel (D_GE4 n=22, FAT n=13); "
                              "all 13 categories BH q >= 0.05",
            "statistics": {
                "S2_D_GE4_IND": {"median_change_pp": r2(ch["S2_D_GE4_IND_restricted"]["median"] * 100),
                                 "ci95_pp": [r2(ch["S2_D_GE4_IND_restricted"]["ci95"][0] * 100),
                                             r2(ch["S2_D_GE4_IND_restricted"]["ci95"][1] * 100)],
                                 "n": ch["S2_D_GE4_IND_restricted"]["n"],
                                 "wilcoxon_p": ch["S2_D_GE4_IND_restricted"]["wilcoxon"]["p_two_sided"],
                                 "bh_q": ch["S2_D_GE4_IND_restricted"]["q_wilcoxon_bh"],
                                 "mdc_80_pp": err["S2"]["mdc_wilcoxon_80_pp"]},
                "S3_FAT_CON": {"median_change_pp": r2(ch["S3_FAT_CON_restricted"]["median"] * 100),
                               "ci95_pp": [r2(ch["S3_FAT_CON_restricted"]["ci95"][0] * 100),
                                           r2(ch["S3_FAT_CON_restricted"]["ci95"][1] * 100)],
                               "n": ch["S3_FAT_CON_restricted"]["n"],
                               "wilcoxon_p": ch["S3_FAT_CON_restricted"]["wilcoxon"]["p_two_sided"],
                               "bh_q": ch["S3_FAT_CON_restricted"]["q_wilcoxon_bh"],
                               "mdc_80_pp": err["S3"]["mdc_wilcoxon_80_pp"]},
                "change_bh_sig_counts": u3["E_multiple_testing"]["families"]["change_D_GE4"]["sig_counts"],
                "change_fat_bh_sig_counts": u3["E_multiple_testing"]["families"]["change_FAT"]["sig_counts"],
            },
            "allowed_wording": "no change was detected; non-detection does not imply equivalence; minimum detectable change 2.63 points",
            "forbidden_wording": "composition was stable; no change occurred; equivalence demonstrated",
        },
        {
            "id": "CLAIM-5",
            "statement": "The country-level composition ranking is consistent with the official Eurostat aggregate "
                         "and survives external benchmark checks.",
            "evidence_level": "external official products (Eurostat news release 2025-12-02; hsw_mi08 vs hsw_ph3_02; "
                              "EU27 2024 same-extraction benchmark)",
            "statistics": {
                "news_release_overall_dge4_max_diff_pp": sum_u1["overall_dge4_max_abs_diff_pp"],
                "news_release_overall_fat_max_diff_pp": sum_u1["overall_fat_max_abs_diff_pp"],
                "news_release_sector_max_diff_pp": sum_u1["sector_max_abs_diff_pp"],
                "mi08_vs_ph3_all_equal": sum_u1["mi08_vs_ph3_all_equal"],
                "v027_2024_consistency_max_diff_pp": sum_u1["v027_2024_sum13_max_abs_diff_pp"],
                "eu27_2024_spearman_dge4": r4(u3["F_external"]["D_GE4"]["spearman_vs_eu27_2024"]),
                "eu27_2024_spearman_fat": r4(u3["F_external"]["FAT"]["spearman_vs_eu27_2024"]),
            },
            "allowed_wording": "consistent with the Eurostat aggregate (rank correlation 0.98/0.97; absolute share "
                               "differences up to 0.05/0.23 percentage points in the news release comparison)",
            "forbidden_wording": "validated by external data; confirmed against ground truth",
        },
    ]
    return claims


# --------------------------------------------------------------------------
# C. 含义量化
# --------------------------------------------------------------------------
def quantify_implications(rows, r09):
    out = {}
    # C1 受限主样本重点类别中位（核验与 v09 一致）
    comp = {}
    for year in (2024, 2014):
        comp[str(year)] = {}
        for sev in ("D_GE4", "FAT"):
            flag = "clean_ge4" if sev == "D_GE4" else "clean_fat"
            s = [r for r in rows if r["year"] == year and r[flag] == 1]
            vals = {}
            for c in FOCUS:
                v = med([r["src_%s_%s" % (SHORT[c], "ge4" if sev == "D_GE4" else "fat")] for r in s]) * 100
                vals[c] = r2(v)
            comb = med([sum(r["src_%s_%s" % (c.lower(), "ge4" if sev == "D_GE4" else "fat")] for c in COMB3) * 100 for r in s])
            comp[str(year)][sev] = {"n": len(s), "focus_median_pct": vals, "combined3_median_pct": r2(comb)}
    out["focus_composition"] = comp
    # C2 三类合并配对差 + seeded bootstrap
    comb_diff = {}
    for year in (2024, 2014):
        prs = [r for r in rows if r["year"] == year and r["complete_pair"] == 1]
        d = [sum(r["src_%s_fat" % c.lower()] for c in COMB3) * 100
             - sum(r["src_%s_ge4" % c.lower()] for c in COMB3) * 100 for r in prs]
        rng = random.Random(SEED)
        boots = []
        n = len(d)
        for _ in range(BOOT_B):
            boots.append(med([d[rng.randrange(n)] for _ in range(n)]))
        comb_diff[str(year)] = {
            "n_pairs": n,
            "median_diff_pp": r2(med(d)),
            "bootstrap_ci95_pp": [r2(pctl(boots, 0.025)), r2(pctl(boots, 0.975))],
            "n_pos": sum(1 for x in d if x > 0),
            "n_neg": sum(1 for x in d if x < 0),
            "min_pp": r2(min(d)),
            "max_pp": r2(max(d)),
        }
    out["combined3_paired_diff"] = comb_diff
    # C3 计数加权合并构成（受限主样本内，2024 与 2014）
    cwa = {}
    for year in (2024, 2014):
        cwa[str(year)] = {}
        for sev in ("D_GE4", "FAT"):
            flag = "clean_ge4" if sev == "D_GE4" else "clean_fat"
            tag = "ge4" if sev == "D_GE4" else "fat"
            s = [r for r in rows if r["year"] == year and r[flag] == 1]
            tot = sum(r["sum13_%s" % tag] for r in s)
            cats = {}
            for c in FOCUS:
                cnt = sum(r["n_%s_%s" % (c.lower(), tag)] for r in s)
                cats[c] = {"count": int(round(cnt)), "share_pct": r2(cnt / tot * 100)}
            comb_cnt = sum(r["n_%s_%s" % (c.lower(), tag)] for r in s for c in COMB3)
            cwa[str(year)][sev] = {
                "n_countries": len(s),
                "classified_total": int(round(tot)),
                "focus": cats,
                "combined3": {"count": int(round(comb_cnt)), "share_pct": r2(comb_cnt / tot * 100)},
            }
    out["count_weighted_restricted"] = cwa
    # C4 覆盖份额
    cov = {}
    for year in (2024, 2014):
        cov[str(year)] = {}
        for sev in ("D_GE4", "FAT"):
            tag = "ge4" if sev == "D_GE4" else "fat"
            s = [r for r in rows if r["year"] == year and r["valid_%s" % tag] == 1]
            m = [r for r in s if r["clean_%s" % tag] == 1]
            cov[str(year)][sev] = {
                "n_valid": len(s),
                "n_main": len(m),
                "share_of_classified_incidents": round(sum(r["sum13_%s" % tag] for r in m)
                                                       / sum(r["sum13_%s" % tag] for r in s) * 100, 2),
            }
    out["main_sample_coverage_pct"] = cov
    # C5 FAT PUB 与 D_GE4 IND 国家中位跨五套规格
    def med_spec(year, tag, field, subset):
        s = [r for r in rows if r["year"] == year and r[subset] == 1]
        return round(med([r[field] for r in s]) * 100, 2) if s else None

    common_ge4 = set(r["geo"] for r in rows if r["year"] == 2014 and r["valid_ge4"] == 1) & \
                 set(r["geo"] for r in rows if r["year"] == 2024 and r["valid_ge4"] == 1)
    common_fat = set(r["geo"] for r in rows if r["year"] == 2014 and r["valid_fat"] == 1) & \
                 set(r["geo"] for r in rows if r["year"] == 2024 and r["valid_fat"] == 1)

    def med_fixed(year, field, common):
        s = [r for r in rows if r["year"] == year and r["geo"] in common]
        return round(med([r[field] for r in s]) * 100, 2)

    fat_pub_specs = {
        "main17_sum13": med_spec(2024, "fat", "src_pub_fat", "clean_fat"),
        "main17_total": med_spec(2024, "fat", "share_pub_fat", "clean_fat"),
        "fixed25_sum13": med_fixed(2024, "src_pub_fat", common_fat),
        "full28_sum13": med_spec(2024, "fat", "src_pub_fat", "valid_fat"),
        "full28_total": med_spec(2024, "fat", "share_pub_fat", "valid_fat"),
    }
    dge4_ind_specs = {
        "main25_sum13": med_spec(2024, "ge4", "src_ind_ge4", "clean_ge4"),
        "main25_total": med_spec(2024, "ge4", "share_ind_ge4", "clean_ge4"),
        "fixed25_sum13": med_fixed(2024, "src_ind_ge4", common_ge4),
        "full28_sum13": med_spec(2024, "ge4", "src_ind_ge4", "valid_ge4"),
        "full28_total": med_spec(2024, "ge4", "share_ind_ge4", "valid_ge4"),
    }
    out["specification_ranges_2024"] = {
        "FAT_PUB": {"specs": fat_pub_specs,
                    "min": min(fat_pub_specs.values()), "max": max(fat_pub_specs.values()),
                    "span_pp": round(max(fat_pub_specs.values()) - min(fat_pub_specs.values()), 2)},
        "D_GE4_IND": {"specs": dge4_ind_specs,
                      "min": min(dge4_ind_specs.values()), "max": max(dge4_ind_specs.values()),
                      "span_pp": round(max(dge4_ind_specs.values()) - min(dge4_ind_specs.values()), 2)},
    }
    # C6 分量恒等：同国同年 13 类配对差之和 = 0
    ident = {}
    for year in (2024, 2014):
        prs = [r for r in rows if r["year"] == year and r["complete_pair"] == 1]
        errs = [abs(sum(r["src_%s_fat" % SHORT[c]] - r["src_%s_ge4" % SHORT[c]] for c in CATS)) for r in prs]
        ident[str(year)] = {"max_abs_sum_of_13_diffs": max(errs), "n_pairs": len(errs)}
    out["compositional_identity"] = ident
    return out


# --------------------------------------------------------------------------
# D. 措辞规则
# --------------------------------------------------------------------------
WORDING_RULES = [
    {"id": "C1", "name": "禁止因果动词", "rule_cn": "构成差异只写 differs in composition / higher share among fatal "
     "than among non-fatal accidents，不写 cause、effect of place、due to、leads to。", "rule_en": "Use compositional "
     "verbs only (differed, was higher/lower among) and never causal verbs for place contrasts."},
    {"id": "C2", "name": "无分母不写风险", "rule_cn": "份额是 13 类已分类事故的构成比，不是每名工人的风险或发生率，"
     "不得出现 risk of 或 rate per worker 的解读。", "rule_en": "Shares describe the composition of classified "
     "recorded accidents and cannot be read as risk or incidence per worker."},
    {"id": "C3", "name": "非检出照实报", "rule_cn": "2014 至 2024 变化写 no change was detected，同时写 "
     "minimum detectable change 与 non-detection does not imply equivalence。", "rule_en": "Write 'no change was "
     "detected', report the minimum detectable change, and state that non-detection does not imply equivalence."},
    {"id": "C4", "name": "含义限于检查与设计内容", "rule_cn": "实践含义写成对检查清单、安全评估与作业场所设计复审"
     "内容的相关性，不写成干预效果或政策因果评价。", "rule_en": "Practice implications are framed as relevance for "
     "the content of inspection checklists and workplace safety assessments, not as intervention effects."},
    {"id": "C5", "name": "幅度按规格给范围", "rule_cn": "方向与显著性稳定而幅度依赖国家集与分母时，FAT 构成中位写"
     "范围（如 FAT PUB 26.30 至 29.63 个百分点对应份额），不写单一固定值。", "rule_en": "When direction is stable "
     "but magnitude varies with specifications, report the range across specifications rather than a single value."},
    {"id": "C6", "name": "不排名国家", "rule_cn": "国家层只报告分布与 Wilson 区间，不按国家排序做优劣或风险排名。",
     "rule_en": "Report country-level dispersion and Wilson intervals without ranking countries."},
    {"id": "C7", "name": "裸用 significant 需带检验对象", "rule_cn": "joint test of year indicators 一类非主结局"
     "检验写 p 值与检验对象，不单独用 significant 一词。", "rule_en": "For non-primary joint tests, give the p value "
     "and the tested term rather than the bare word 'significant'."},
]


# --------------------------------------------------------------------------
# E. 预写英文段落与数字白名单
# --------------------------------------------------------------------------
DRAFT_BLOCKS = {
    "conclusions_en": (
        "Across 29 European countries with valid data in 2014–2024, recorded non-fatal occupational injuries were "
        "concentrated in industrial premises, commercial services and office areas and public areas, whereas fatal "
        "accidents were concentrated in public areas, industrial premises, construction sites and agricultural "
        "areas. Within the same country-year, the fatal working-environment profile differed from the non-fatal "
        "profile in the same direction across countries and years: in the complete-pair main sample of 15 "
        "country-years, fatal shares were higher for public areas and construction sites and lower for industrial "
        "premises, and the combined share of public areas, construction sites and agricultural areas was 37.23 "
        "percentage points higher among fatal than among non-fatal accidents (bootstrap 95% CI 29.56 to 40.92). "
        "These differences describe the composition of recorded accidents and do not identify causes or the effect "
        "of any prevention measure. No change in composition was detected between 2014 and 2024."
    ),
    "implications_en": (
        "These findings identify where the recorded fatal accident mix is concentrated and can inform the content of "
        "occupational safety practice. First, inspection checklists and workplace safety assessments for public "
        "areas, construction sites and agricultural areas could be reviewed for content relevance to fatal-event "
        "circumstances. Second, because the fatal and non-fatal profiles differ within the same country, indicators "
        "based on non-fatal accident counts alone may not reflect the places that dominate fatal events. Third, "
        "comparisons of working-environment shares should report the no-information share, small fatal counts and "
        "break-in-series flags, because the magnitude of fatal composition estimates varied across specifications. "
        "These are implications for the content of practice and reporting, not estimates of the effectiveness of "
        "any inspection or prevention measure."
    ),
    "abstract_conclusion_en": (
        "Recorded fatal and non-fatal occupational accidents differed in working-environment composition within "
        "the same country-year, and no change was detected between 2014 and 2024. Comparisons by working "
        "environment should report the no-information share, small fatal counts and break-in-series flags on which "
        "the shares rest."
    ),
}


def verify_draft_numbers(blocks, allowed):
    out = {}
    rx = re.compile(r"\d+(?:\.\d+)?")
    for k, txt in blocks.items():
        nums = rx.findall(txt)
        bad = sorted(set(n for n in nums if n not in allowed))
        out[k] = {"n_numbers": len(nums), "unique": sorted(set(nums)), "not_in_whitelist": bad}
    return out


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------
def main():
    rows = load_panel()
    r09 = json.loads(R09.read_text(encoding="utf-8"))
    change = json.loads(CHANGE.read_text(encoding="utf-8"))
    u1 = json.loads(U1.read_text(encoding="utf-8"))
    u2 = json.loads(U2.read_text(encoding="utf-8"))
    u3 = json.loads(U3.read_text(encoding="utf-8"))
    ms_text = MANUSCRIPT.read_text(encoding="utf-8")

    # ---------- A ----------
    audit = audit_claim_strength(ms_text)
    kw = audit["keywords"]
    check("A_body_lines_181", audit["body_lines_scanned"] == 181, audit["body_lines_scanned"], 181)
    check("A_cause_n_allowed", kw["cause_family"]["n_unclassified"] == 0, kw["cause_family"]["n_unclassified"], 0)
    check("A_cause_count_7", kw["cause_family"]["n"] == 7, kw["cause_family"]["n"], 7)
    check("A_effect_singular_caveated", kw["effect_noun"]["n"] == 1 and kw["effect_noun"]["n_unclassified"] == 0,
          kw["effect_noun"]["n"], 1)
    check("A_impact_zero", kw["impact"]["n"] == 0, kw["impact"]["n"], 0)
    check("A_due_to_zero", kw["due_to"]["n"] == 0, kw["due_to"]["n"], 0)
    check("A_led_to_zero", kw["led_to"]["n"] == 0, kw["led_to"]["n"], 0)
    check("A_determinant_zero", kw["determinant"]["n"] == 0, kw["determinant"]["n"], 0)
    check("A_risk_all_caveated", kw["risk"]["n"] == 8 and kw["risk"]["n_unclassified"] == 0,
          (kw["risk"]["n"], kw["risk"]["n_unclassified"]), (8, 0))
    check("A_attribut_all_allowed", kw["attribut_family"]["n"] == 2 and kw["attribut_family"]["n_unclassified"] == 0,
          (kw["attribut_family"]["n"], kw["attribut_family"]["n_unclassified"]), (2, 0))
    check("A_driver_only_citation", kw["driver_family"]["n"] == 1
          and "Castaldo" in kw["driver_family"]["hits"][0]["excerpt"],
          kw["driver_family"]["hits"][0]["excerpt"] if kw["driver_family"]["n"] else None, "Castaldo citation")
    check("A_prevent_allowed", kw["prevent_family"]["n"] == 3 and kw["prevent_family"]["n_unclassified"] == 0,
          kw["prevent_family"]["n"], 3)
    check("A_prove_confirm_zero", kw["prove_confirm_demonstrate"]["n"] == 0,
          kw["prove_confirm_demonstrate"]["n"], 0)
    check("A_random_effects_statistical", audit["random_effects_statistical_occurrences"] >= 6,
          audit["random_effects_statistical_occurrences"], ">=6")
    check("A_significant_word_one", kw["significant_word"]["n"] == 1, kw["significant_word"]["n"], 1)
    check("A_evidence_of_caveated", kw["evidence_of"]["n"] == 1 and kw["evidence_of"]["n_unclassified"] == 0,
          kw["evidence_of"]["n"], 1)
    nd = audit["non_detection_phrases"]
    check("A_nd_no_change_detected", nd["no_change_was_detected"] == 2, nd["no_change_was_detected"], 2)
    check("A_nd_not_imply_equivalence", nd["non_detection_does_not_imply_equivalence"] == 1,
          nd["non_detection_does_not_imply_equivalence"], 1)
    check("A_nd_not_equivalent_zero", nd["not_equivalent_to_zero"] == 1, nd["not_equivalent_to_zero"], 1)
    check("A_nd_mdc_present", nd["minimum_detectable_change"] >= 4 and nd["mdc_2_63_present"] >= 1
          and nd["mdc_4_80_present"] >= 1, nd, ">=4, 2.63 and 4.80 present")

    # ---------- B ----------
    ladder = build_claim_ladder(r09, change, u1, u2, u3)
    check("B_5_claims", len(ladder) == 5, len(ladder), 5)
    check("B_claim3_P1_ci", ladder[2]["statistics"]["P1_PUB"]["ci95_pp"] == [12.04, 18.18],
          ladder[2]["statistics"]["P1_PUB"]["ci95_pp"], [12.04, 18.18])
    check("B_claim3_P1_pos", ladder[2]["statistics"]["P1_PUB"]["n_pos"] == 14,
          ladder[2]["statistics"]["P1_PUB"]["n_pos"], 14)
    check("B_claim3_P3_neg", ladder[2]["statistics"]["P3_IND"]["n_neg"] == 14,
          ladder[2]["statistics"]["P3_IND"]["n_neg"], 14)
    check("B_claim4_mdc", (ladder[3]["statistics"]["S2_D_GE4_IND"]["mdc_80_pp"] == 2.63
                           and ladder[3]["statistics"]["S3_FAT_CON"]["mdc_80_pp"] == 4.8),
          (ladder[3]["statistics"]["S2_D_GE4_IND"]["mdc_80_pp"], ladder[3]["statistics"]["S3_FAT_CON"]["mdc_80_pp"]),
          (2.63, 4.8))
    check("B_claim4_bh_zero", ladder[3]["statistics"]["change_bh_sig_counts"]["bh"] == 0,
          ladder[3]["statistics"]["change_bh_sig_counts"]["bh"], 0)
    check("B_claim5_ext", ladder[4]["statistics"]["news_release_overall_dge4_max_diff_pp"] == 0.045
          and ladder[4]["statistics"]["news_release_overall_fat_max_diff_pp"] == 0.2282,
          (ladder[4]["statistics"]["news_release_overall_dge4_max_diff_pp"],
           ladder[4]["statistics"]["news_release_overall_fat_max_diff_pp"]), (0.045, 0.2282))

    # ---------- C ----------
    impl = quantify_implications(rows, r09)

    # 基线一致性：与 v09 受限主样本中位和配对差一致
    max_comp_err = 0.0
    for year in ("2024", "2014"):
        for sev, key in (("D_GE4", "D_GE4"), ("FAT", "FAT")):
            for c in FOCUS:
                want = r09["main_composition"][year][key][c]["median"] * 100
                got = impl["focus_composition"][year][sev]["focus_median_pct"][c]
                max_comp_err = max(max_comp_err, abs(got - want))
    check("C_baseline_median_err<0.01pp", max_comp_err < 0.01, max_comp_err, "<0.01")
    check("C_2024_fat_medians", impl["focus_composition"]["2024"]["FAT"]["focus_median_pct"] ==
          {"IND": 22.5, "CON": 17.72, "AGR": 9.27, "SERV": 4.55, "HLTH": 0.0, "PUB": 29.63},
          impl["focus_composition"]["2024"]["FAT"]["focus_median_pct"], "known")
    check("C_2024_dge4_medians", impl["focus_composition"]["2024"]["D_GE4"]["focus_median_pct"] ==
          {"IND": 39.07, "CON": 9.81, "AGR": 3.25, "SERV": 19.35, "HLTH": 5.77, "PUB": 13.21},
          impl["focus_composition"]["2024"]["D_GE4"]["focus_median_pct"], "known")
    check("C_comb3_2024_fat", impl["focus_composition"]["2024"]["FAT"]["combined3_median_pct"] == 65.0
          if impl["focus_composition"]["2024"]["FAT"]["combined3_median_pct"] is not None else False,
          impl["focus_composition"]["2024"]["FAT"]["combined3_median_pct"], 65.0)
    check("C_comb3_2024_dge4", impl["focus_composition"]["2024"]["D_GE4"]["combined3_median_pct"] == 28.48,
          impl["focus_composition"]["2024"]["D_GE4"]["combined3_median_pct"], 28.48)
    cd24 = impl["combined3_paired_diff"]["2024"]
    check("C_comb3_pair_median", cd24["median_diff_pp"] == 37.23, cd24["median_diff_pp"], 37.23)
    check("C_comb3_pair_ci", cd24["bootstrap_ci95_pp"] == [29.56, 40.92], cd24["bootstrap_ci95_pp"], [29.56, 40.92])
    check("C_comb3_pair_all_pos", cd24["n_pos"] == 15 and cd24["n_neg"] == 0, (cd24["n_pos"], cd24["n_neg"]), (15, 0))
    cd14 = impl["combined3_paired_diff"]["2014"]
    check("C_comb3_pair_2014", cd14["median_diff_pp"] == 36.38 and cd14["n_pos"] == 17 and cd14["n_neg"] == 0,
          (cd14["median_diff_pp"], cd14["n_pos"], cd14["n_neg"]), (36.38, 17, 0))
    cw24f = impl["count_weighted_restricted"]["2024"]["FAT"]
    cw24g = impl["count_weighted_restricted"]["2024"]["D_GE4"]
    check("C_cwa_fat_total", cw24f["classified_total"] == 2602, cw24f["classified_total"], 2602)
    check("C_cwa_fat_comb3", cw24f["combined3"] == {"count": 1498, "share_pct": 57.57}, cw24f["combined3"],
          {"count": 1498, "share_pct": 57.57})
    check("C_cwa_ge4_total", cw24g["classified_total"] == 2024226, cw24g["classified_total"], 2024226)
    check("C_cwa_ge4_comb3", cw24g["combined3"] == {"count": 620792, "share_pct": 30.67}, cw24g["combined3"],
          {"count": 620792, "share_pct": 30.67})
    check("C_coverage_2024_fat", impl["main_sample_coverage_pct"]["2024"]["FAT"]["share_of_classified_incidents"] == 85.59,
          impl["main_sample_coverage_pct"]["2024"]["FAT"]["share_of_classified_incidents"], 85.59)
    check("C_coverage_2024_ge4", impl["main_sample_coverage_pct"]["2024"]["D_GE4"]["share_of_classified_incidents"] == 81.63,
          impl["main_sample_coverage_pct"]["2024"]["D_GE4"]["share_of_classified_incidents"], 81.63)
    sp = impl["specification_ranges_2024"]
    check("C_spec_fat_pub", sp["FAT_PUB"]["min"] == 26.3 and sp["FAT_PUB"]["max"] == 29.63,
          (sp["FAT_PUB"]["min"], sp["FAT_PUB"]["max"]), (26.3, 29.63))
    check("C_spec_fat_pub_span", sp["FAT_PUB"]["span_pp"] == 3.33, sp["FAT_PUB"]["span_pp"], 3.33)
    check("C_spec_dge4_ind", sp["D_GE4_IND"]["min"] == 34.35 and sp["D_GE4_IND"]["max"] == 39.07,
          (sp["D_GE4_IND"]["min"], sp["D_GE4_IND"]["max"]), (34.35, 39.07))
    check("C_spec_dge4_ind_span", sp["D_GE4_IND"]["span_pp"] == 4.72, sp["D_GE4_IND"]["span_pp"], 4.72)
    check("C_identity_2024", impl["compositional_identity"]["2024"]["max_abs_sum_of_13_diffs"] < 1e-4,
          impl["compositional_identity"]["2024"]["max_abs_sum_of_13_diffs"], "<1e-4")
    check("C_identity_2014", impl["compositional_identity"]["2014"]["max_abs_sum_of_13_diffs"] < 1e-4,
          impl["compositional_identity"]["2014"]["max_abs_sum_of_13_diffs"], "<1e-4")

    # ---------- D ----------
    check("D_7_rules", len(WORDING_RULES) == 7, len(WORDING_RULES), 7)
    check("D_rule_ids", [r["id"] for r in WORDING_RULES] == ["C1", "C2", "C3", "C4", "C5", "C6", "C7"],
          [r["id"] for r in WORDING_RULES], "C1-C7")

    # ---------- E ----------
    allowed_numbers = {
        "13", "15", "17", "25", "29", "2014", "2024", "37.23", "95", "29.56", "40.92",
        "15.50", "12.04", "18.18", "2.63", "4.80", "26.30", "29.63", "3.33",
    }
    draft_check = verify_draft_numbers(DRAFT_BLOCKS, allowed_numbers)
    check("E_conclusions_numbers", not draft_check["conclusions_en"]["not_in_whitelist"],
          draft_check["conclusions_en"]["not_in_whitelist"], [])
    check("E_implications_numbers", not draft_check["implications_en"]["not_in_whitelist"],
          draft_check["implications_en"]["not_in_whitelist"], [])
    check("E_abstract_conclusion_numbers", not draft_check["abstract_conclusion_en"]["not_in_whitelist"],
          draft_check["abstract_conclusion_en"]["not_in_whitelist"], [])
    joined = " ".join(DRAFT_BLOCKS.values()).lower()
    check("E_no_causal_verbs_in_drafts",
          not re.search(r"\b(caused?|causal|due to|impact|leads? to|led to|risk of)\b", joined),
          re.findall(r"\b(caused?|causal|due to|impact|leads? to|led to|risk of)\b", joined), [])
    check("E_no_forbidden_non_detection", ("stable" not in joined and "no change occurred" not in joined
                                           and "equivalent" not in joined),
          "stable/no change occurred/equivalent", "absent")
    check("E_implications_has_not_effectiveness", "not estimates of the effectiveness" in DRAFT_BLOCKS["implications_en"],
          True, True)
    check("E_conclusions_has_non_detection", "No change in composition was detected" in DRAFT_BLOCKS["conclusions_en"],
          True, True)

    # ---------- F ----------
    rejection = {
        "quotes": [
            "Although your manuscript falls within the aim and scope of this journal, it is being declined due to lack of sufficient novelty.",
            "The research results reported are too premature for publication. More work is needed to substantiate the conclusions in your manuscript.",
        ],
        "rejection_date": "2026-12-29 17:19 (Beijing), SAFETY-D-26-05713, Safety Science",
        "increment_map": [
            {
                "quote_index": 0,
                "claim": "lack of sufficient novelty",
                "response": [
                    "U1 external official benchmark and independent validation: Eurostat news release 2025-12-02 "
                    "re-analysis (D_GE4 max diff 0.045 pp, FAT 0.2282 pp, sector max 0.6245 pp), hsw_mi08 vs "
                    "hsw_ph3_02 EU27 totals all equal, EU27 2024 same-extraction consistency 0.0 pp; 38 assertions.",
                    "U2 country-level uncertainty: Wilson 95% intervals for 1,404 country-year-category cells and "
                    "Newcombe mixed-score intervals for 1,118 paired country-year-category cells; 36 assertions.",
                    "U3 six robustness groups: 30-point coverage threshold grid (60 rows), leave-one-country-out "
                    "(104 rows), denominator SUM13 vs TOTAL (Spearman 1.000), flag exclusions, BH/Holm/Bonferroni "
                    "(52 rows), EU27 external ordering (Spearman 0.9835 D_GE4, 0.9665 FAT); 116 assertions.",
                    "U4 calibrated claim ladder, quantified implication translation and reporting rules C1-C7; "
                    "repositioning from generic Safety Science novelty claim to a measurement audit with "
                    "reusable reporting guidance for JOSE (occupational safety practice readership).",
                ],
            },
            {
                "quote_index": 1,
                "claim": "results too premature; more work is needed to substantiate the conclusions",
                "response": [
                    "Every primary claim now carries effect size, 95% CI and sample size (claim ladder CLAIM-1 to "
                    "CLAIM-5; primary P1-P3 all with bootstrap CI, Wilcoxon p and BH q).",
                    "Primary sign and significance stable across 30 threshold grids: 30/30 for P1, P2, P3 in both "
                    "2014 and 2024; leave-one-out sign preserved for all focus categories (2024 max composition "
                    "shift 0.69 pp, paired difference max shift 0.81 pp).",
                    "Non-detection reported as non-detection with minimum detectable change 2.63 pp (S2) and "
                    "4.80 pp (S3), 0 significant changes after BH across 13 categories.",
                    "Magnitude ranges disclosed across five specifications: FAT PUB 26.30 to 29.63%, D_GE4 IND "
                    "34.35 to 39.07%; coverage of restricted main sample 81.63% (D_GE4) and 85.59% (FAT) of "
                    "classified incidents in 2024.",
                    "Combined fatal-concentrated places (public areas, construction sites, agricultural areas): "
                    "country median 65.00% of classified fatal accidents vs 28.48% of non-fatal; paired median "
                    "+37.23 pp (95% CI 29.56 to 40.92), 15/15 pairs positive; count-weighted 1,498 of 2,602 "
                    "classified fatal accidents (57.57%).",
                ],
            },
        ],
        "residual_limits_not_changed": [
            "Public aggregate statistics without employment denominator or exposure; shares are not rates or risks.",
            "No causal identification; ecological design; 13-category classification and all-industry total only.",
            "Reporting heterogeneity and small fatal counts persist; uncertainty intervals quantify them rather than remove them.",
            "Sector-composition standardisation and repeated-measures sensitivity remain supplementary; conclusions stay descriptive.",
        ],
        "assertion_totals": {
            "U1": u1["summary"]["n_checks"],
            "U2": u2["summary"]["n_checks"],
            "U3": u3["summary"]["n_checks"],
            "U4": len(checks),
        },
    }
    rejection["assertion_totals"]["U1_to_U4_total"] = sum(
        rejection["assertion_totals"][k] for k in ("U1", "U2", "U3", "U4"))
    check("F_two_quotes", len(rejection["quotes"]) == 2, len(rejection["quotes"]), 2)
    check("F_assertions_U1", rejection["assertion_totals"]["U1"] == 38, rejection["assertion_totals"]["U1"], 38)
    check("F_assertions_U2", rejection["assertion_totals"]["U2"] == 36, rejection["assertion_totals"]["U2"], 36)
    check("F_assertions_U3", rejection["assertion_totals"]["U3"] == 116, rejection["assertion_totals"]["U3"], 116)
    check("F_increment_total>=190", rejection["assertion_totals"]["U1_to_U4_total"] >= 190,
          rejection["assertion_totals"]["U1_to_U4_total"], ">=190")
    rejection["assertion_totals"]["U4"] = len(checks)
    rejection["assertion_totals"]["U1_to_U4_total"] = sum(
        rejection["assertion_totals"][k] for k in ("U1", "U2", "U3", "U4"))

    n_failed = sum(1 for c in checks if not c["pass"])
    before = len(checks)

    inputs = {
        "wrkenv_panel.csv": sha256(PANEL),
        "results_main_restricted_v09.json": sha256(R09),
        "results_change_restricted_v027.json": sha256(CHANGE),
        "upgrade_U1_external_validation.json": sha256(U1),
        "upgrade_U2_uncertainty.json": sha256(U2),
        "upgrade_U3_robustness.json": sha256(U3),
        "Manuscript_draft_v0.34_SafetyScience_submission.md": sha256(MANUSCRIPT),
    }

    result = {
        "task": "退稿处理车道 R-03 内容升级 U4：结论强度校准、作业场所安全含义与退稿意见对应增量（JOSE 改投）",
        "date": "2026-12-30",
        "script": "upgrade_U4_implications.py",
        "inputs": inputs,
        "design": {
            "bootstrap_seed": SEED,
            "bootstrap_B": BOOT_B,
            "bootstrap_unit": "country (resample complete-pair country-years with replacement)",
            "denominator": "SUM13 (13-category sum) for primary; reported TOTAL as specification comparator",
            "primary_sample": "restricted main sample: clean_ge4 (n=25 in 2024, n=23 in 2014) / clean_fat (n=17 both years)",
            "paired_sample": "complete_pair (n=15 in 2024, n=17 in 2014)",
            "scope_of_implication": "descriptive composition of recorded accidents; no employment denominator; no causal claims",
        },
        "A_claim_audit": audit,
        "B_claim_ladder": ladder,
        "C_implication_quantification": impl,
        "D_wording_rules": WORDING_RULES,
        "E_draft_en_blocks": {
            "blocks": DRAFT_BLOCKS,
            "number_whitelist_check": draft_check,
            "allowed_numbers": sorted(allowed_numbers),
        },
        "F_rejection_increment": rejection,
        "summary": {
            "n_assertions_before_final": before,
            "n_checks": len(checks),
            "n_failed": n_failed,
            "claim_ladder_n": len(ladder),
            "wording_rules_n": len(WORDING_RULES),
            "combined3_2024_median_diff_pp": cd24["median_diff_pp"],
            "combined3_2024_ci95_pp": cd24["bootstrap_ci95_pp"],
            "combined3_2024_n_pos": cd24["n_pos"],
            "fat_pub_spec_range_pp": [sp["FAT_PUB"]["min"], sp["FAT_PUB"]["max"]],
            "dge4_ind_spec_range_pp": [sp["D_GE4_IND"]["min"], sp["D_GE4_IND"]["max"]],
            "coverage_2024_pct": {"D_GE4": 81.63, "FAT": 85.59},
        },
        "checks": checks,
    }
    OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print("checks:", len(checks), "failed:", n_failed)
    print("wrote", OUT_JSON)
    if n_failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

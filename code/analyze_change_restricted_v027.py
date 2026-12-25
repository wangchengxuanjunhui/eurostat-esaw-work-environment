# -*- coding: utf-8 -*-
"""受限完整报告面板的 2014 至 2024 配对变化分析（回应 Gate B v0.26 P1-1）。

只读输入: wrkenv_panel.csv、results_stage2.json、results_mdc_equiv_v023.json（不改写）。
输出: results_change_restricted_v027.json。

口径:
- 受限完整报告配对面板: D_GE4 为 2014 与 2024 两年均 clean_ge4 == 1 的国家（n = 22），
  FAT 为两年均 clean_fat == 1 的国家（n = 13，与 results_stage2 的
  sensitivity.complete_pair_change.countries 相同）。
- 配对变化 d = 2024 年份额减 2014 年份额，13 类合计分母 src_*。
- 中位数、Q1、Q3 用与阶段 2 相同的 index-based 分位数; 95% CI 用整国 bootstrap
  （B = 2000，种子 20261224，一次重抽供全部类别复用）。
- 检验: Wilcoxon 符号秩（正态近似含并列校正）、配对符号翻转置换（均值种子
  20261224、中位种子 20261225，B = 20000）、精确符号检验、13 类内 BH q。
- 最小可检变化: 同 v0.23 口径（Normal(delta, s) 设计模型，s 为受限面板配对变化的
  样本标准差，n 为受限面板对数，双侧 alpha = 0.05，80% 功效，Wilcoxon 模拟 2000
  次，种子 20261226），另报配对 t 公式、alpha = 0.05/13 与精确符号检验;
  90% bootstrap 区间只作观测不确定性区间，无等效解释。
"""
import csv
import hashlib
import json
import math
import random
import statistics as st
from pathlib import Path

import numpy as np
from scipy.special import ndtr
from scipy.stats import binom

HERE = Path(__file__).resolve().parent
PANEL = HERE / "wrkenv_panel.csv"
STAGE2 = HERE / "results_stage2.json"
MDC23 = HERE / "results_mdc_equiv_v023.json"
OUT = HERE / "results_change_restricted_v027.json"

CATS = ['IND', 'CON', 'AGR', 'SERV', 'HLTH', 'PUB', 'HOM_IN', 'SPRT', 'AIR', 'UNDGRD', 'WTR', 'HPR', 'OTH']
SHORT = {c: (c.lower() if c != 'HOM_IN' else 'homin') for c in CATS}
TAG = {"D_GE4": "ge4", "FAT": "fat"}
CLEAN_FLAG = {"D_GE4": "clean_ge4", "FAT": "clean_fat"}
SEVS = ["D_GE4", "FAT"]

SEED_BOOT = 20261224
B_BOOT = 2000
BP = 20000
SEED_POWER = 20261226
B_POWER = 2000
ALPHA = 0.05
TARGET_POWER = 0.80
Z_975 = 1.959963984540054
Z_80 = 0.8416212335729143

checks = []


def chk(name, got, want, tol=1e-4):
    ok = (got is not None and want is not None and abs(float(got) - float(want)) <= tol)
    checks.append({"name": name, "got": got, "want": want, "tol": tol, "ok": bool(ok)})
    if not ok:
        print("FAIL", name, got, want)


def chk_eq(name, got, want):
    ok = got == want
    checks.append({"name": name, "got": got, "want": want, "tol": None, "ok": bool(ok)})
    if not ok:
        print("FAIL", name, got, want)


def r2(x):
    return None if x is None else round(float(x), 2)


def r6(x):
    return None if x is None else round(float(x), 6)


def sha256_head(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def field(cat, sev):
    return "src_%s_%s" % (SHORT[cat], TAG[sev])


def fnum(v):
    if v is None or v == "":
        return None
    try:
        return float(v)
    except Exception:
        return None


def med(v):
    return st.median(v)


def pctl(sv, p):
    sv = sorted(sv)
    return sv[int(p * (len(sv) - 1))]


def q1q3(v):
    sv = sorted(v)
    n = len(sv)
    return sv[int(0.25 * (n - 1))], sv[int(0.75 * (n - 1))]


def norm_cdf(z):
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def bh_q(pvals):
    items = sorted([(k, p) for k, p in pvals.items() if p is not None], key=lambda t: t[1])
    m = len(items)
    out = {}
    prev = 1.0
    for i in range(m - 1, -1, -1):
        k, p = items[i]
        q = min(prev, p * m / (i + 1))
        prev = q
        out[k] = round(min(1.0, q), 4)
    for k in pvals:
        if k not in out:
            out[k] = None
    return out


def wilcoxon_signed_rank(diffs):
    d = [x for x in diffs if abs(x) > 1e-12]
    n = len(d)
    if n == 0:
        return {"n_nonzero": 0, "W_plus": None, "z": None, "p_two_sided": None}
    absd = sorted((abs(x), i) for i, x in enumerate(d))
    ranks = {}
    ties = []
    i = 0
    while i < n:
        j = i
        while j + 1 < n and absd[j + 1][0] == absd[i][0]:
            j += 1
        avg = ((i + 1) + (j + 1)) / 2.0
        sz = j - i + 1
        if sz > 1:
            ties.append(sz)
        for k in range(i, j + 1):
            ranks[absd[k][1]] = avg
        i = j + 1
    W = sum(ranks[i] for i, x in enumerate(d) if x > 0)
    mu = n * (n + 1) / 4.0
    var = n * (n + 1) * (2 * n + 1) / 24.0 - sum(t * (t * t - 1) / 48.0 for t in ties)
    if var <= 0:
        z, p = 0.0, 1.0
    else:
        z = (W - mu) / math.sqrt(var)
        p = 2.0 * (1.0 - norm_cdf(abs(z)))
    return {"n_nonzero": n, "W_plus": round(W, 2), "n_ties": len(ties),
            "z": round(z, 3), "p_two_sided": round(min(1.0, p), 4)}


def perm_mean(diffs, seed):
    if not diffs:
        return {"n": 0, "p_two_sided": None}
    obs = sum(diffs) / len(diffs)
    rng = random.Random(seed)
    n = len(diffs)
    ge = 0
    for _ in range(BP):
        s = 0.0
        for x in diffs:
            s += -x if rng.random() < 0.5 else x
        if abs(s / n) >= abs(obs) - 1e-15:
            ge += 1
    return {"n": n, "p_two_sided": round((ge + 1) / (BP + 1), 4)}


def perm_median(diffs, seed):
    if not diffs:
        return {"n": 0, "p_two_sided": None}
    obs = st.median(diffs)
    rng = random.Random(seed + 1)
    n = len(diffs)
    ge = 0
    for _ in range(BP):
        vals = [(-x if rng.random() < 0.5 else x) for x in diffs]
        if abs(st.median(vals)) >= abs(obs) - 1e-15:
            ge += 1
    return {"n": n, "p_two_sided": round((ge + 1) / (BP + 1), 4)}


def sign_test(diffs):
    pos = sum(1 for x in diffs if x > 1e-12)
    neg = sum(1 for x in diffs if x < -1e-12)
    n = pos + neg
    if n == 0:
        return {"n_nonzero": 0, "n_pos": 0, "n_neg": 0, "p_two_sided": None}
    p = 0.0
    for k in range(0, min(pos, neg) + 1):
        p += math.comb(n, k)
    p = min(1.0, 2.0 * p / (2 ** n))
    return {"n_nonzero": n, "n_pos": pos, "n_neg": neg, "p_two_sided": round(p, 4)}


def boot_medians(diffs, countries, B, seed):
    rng = random.Random(seed)
    n = len(countries)
    vals = []
    for _ in range(B):
        pick = [countries[rng.randrange(n)] for _ in range(n)]
        vals.append(st.median([diffs[g] for g in pick]))
    return vals


def wilcoxon_power(delta, sd, n, alpha, rng, B):
    x = rng.normal(delta, sd, size=(B, n))
    pos = x > 0
    absx = np.abs(x)
    order = np.argsort(absx, axis=1)
    ranks = np.empty_like(absx)
    ramp = np.arange(1, n + 1, dtype=float)[None, :].repeat(B, axis=0)
    np.put_along_axis(ranks, order, ramp, axis=1)
    w = (ranks * pos).sum(axis=1)
    mu = n * (n + 1) / 4.0
    var = n * (n + 1) * (2 * n + 1) / 24.0
    z = (w - mu) / math.sqrt(var)
    p = 2.0 * (1.0 - ndtr(np.abs(z)))
    return float(np.mean(p < alpha))


def find_mdc_wilcoxon(sd, n, alpha, rng, target=TARGET_POWER):
    se = sd / math.sqrt(n)
    if sd <= 0:
        return 0.0, 1.0
    lo, hi = 0.0, max(4.0 * se, 1e-12)
    p_hi = wilcoxon_power(hi, sd, n, alpha, rng, B_POWER)
    for _ in range(10):
        if p_hi >= target:
            break
        hi *= 2.0
        p_hi = wilcoxon_power(hi, sd, n, alpha, rng, B_POWER)
    for _ in range(18):
        mid = 0.5 * (lo + hi)
        if wilcoxon_power(mid, sd, n, alpha, rng, B_POWER) >= target:
            hi = mid
        else:
            lo = mid
    return hi, p_hi


def sign_test_region(n, alpha):
    k_hi = None
    for k in range(n, -1, -1):
        p_tail = 1.0 - binom.cdf(k - 1, n, 0.5)
        if 2.0 * p_tail <= alpha:
            k_hi = k
            break
    if k_hi is None:
        return None
    return n - k_hi, k_hi


def sign_power(delta, sd, n, alpha, k_lo, k_hi):
    p_pos = float(ndtr(delta / sd))
    return float(binom.cdf(k_lo, n, p_pos) + (1.0 - binom.cdf(k_hi - 1, n, p_pos)))


def find_mdc_sign(sd, n, alpha, target=TARGET_POWER):
    reg = sign_test_region(n, alpha)
    if reg is None or sd <= 0:
        return None
    k_lo, k_hi = reg
    lo, hi = 0.0, max(4.0 * sd / math.sqrt(n), 1e-12)
    for _ in range(12):
        if sign_power(hi, sd, n, alpha, k_lo, k_hi) >= target:
            break
        hi *= 2.0
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if sign_power(mid, sd, n, alpha, k_lo, k_hi) >= target:
            hi = mid
        else:
            lo = mid
    return hi


def load_rows():
    with PANEL.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["year"] = int(float(r["year"]))
    return rows


def restricted_pairs(rows, sev):
    flag = CLEAN_FLAG[sev]
    b = {r["geo"]: r for r in rows if r["year"] == 2014}
    c = {r["geo"]: r for r in rows if r["year"] == 2024}
    common = sorted(set(b) & set(c))
    sel = [g for g in common if int(float(b[g][flag])) == 1 and int(float(c[g][flag])) == 1]
    return sel, b, c


def main():
    rows = load_rows()
    st2 = json.loads(STAGE2.read_text(encoding="utf-8"))
    mdc23 = json.loads(MDC23.read_text(encoding="utf-8"))
    change = st2["change_2014_2024"]
    sens = st2["sensitivity"]

    out = {
        "generated": "2026-12-25",
        "title": "2014-2024 paired change in the restricted complete-report paired panel (response to Gate B v0.26 P1-1)",
        "inputs": {
            "wrkenv_panel.csv": {"bytes": PANEL.stat().st_size, "sha256_head": sha256_head(PANEL)},
            "results_stage2.json": {"bytes": STAGE2.stat().st_size, "sha256_head": sha256_head(STAGE2)},
            "results_mdc_equiv_v023.json": {"bytes": MDC23.stat().st_size, "sha256_head": sha256_head(MDC23)},
        },
        "design": {
            "restricted_paired_panel": "countries meeting the restricted main-sample criteria in both 2014 and 2024: clean_ge4 for D_GE4 and clean_fat for FAT (no-information share <= 0.20; FAT additionally 13-category fatal sum >= 20)",
            "denominator": "13-category sum (src_*)",
            "paired_change": "share_2024 minus share_2014 within country",
            "bootstrap_B": B_BOOT, "bootstrap_seed": SEED_BOOT,
            "permutation_B": BP,
            "mdc_model": "Normal(delta, sd) design model, sd equal to observed SD of the restricted-panel paired changes, n equal to the restricted-panel pair count, two-sided alpha 0.05, 80% power, Wilcoxon simulated 2000 times, seed 20261226",
            "interval_note": "the 90% bootstrap interval endpoints are observed uncertainty interval endpoints with no equivalence interpretation",
        },
        "restricted_panel": {},
        "fixed25_reference": {},
        "mdc_restricted": {},
        "assertions": {"total": 0, "failed": 0, "items": []},
    }

    rng = np.random.default_rng(SEED_POWER)

    for sev in SEVS:
        sel, b, c = restricted_pairs(rows, sev)
        out["restricted_panel"][sev] = {
            "n_pairs": len(sel),
            "countries": sel,
            "dropped_from_fixed25": sorted(set(sens["fixed25"]["countries"]) - set(sel)),
            "categories": {},
        }
        sev_out = {}
        pvals = {}
        for cat in CATS:
            f = field(cat, sev)
            diffs = {}
            for g in sel:
                vb, vc = fnum(b[g].get(f)), fnum(c[g].get(f))
                if vb is not None and vc is not None:
                    diffs[g] = vc - vb
            vals = [diffs[g] for g in sorted(diffs)]
            n = len(vals)
            q1, q3 = q1q3(vals)
            n_up = sum(1 for x in vals if x > 1e-12)
            n_down = sum(1 for x in vals if x < -1e-12)
            n_zero = n - n_up - n_down
            w = wilcoxon_signed_rank(vals)
            pm = perm_mean(vals, SEED_BOOT)
            pmd = perm_median(vals, SEED_BOOT)
            sg = sign_test(vals)
            boot = boot_medians(diffs, sorted(diffs), B_BOOT, SEED_BOOT)
            ci95 = [r6(pctl(boot, 0.025)), r6(pctl(boot, 0.975))]
            ci90 = [r6(pctl(boot, 0.05)), r6(pctl(boot, 0.95))]
            sd = st.stdev(vals)
            block = {
                "n": n,
                "median": r6(med(vals)), "q1": r6(q1), "q3": r6(q3),
                "mean": r6(sum(vals) / n),
                "sd": r6(sd),
                "n_up": n_up, "n_down": n_down, "n_zero": n_zero,
                "wilcoxon": w, "permutation": pm, "permutation_median": pmd,
                "sign_test": sg,
                "ci95": ci95, "ci90": ci90,
                "median_pp": r2(med(vals) * 100.0),
                "q1_pp": r2(q1 * 100.0), "q3_pp": r2(q3 * 100.0),
                "ci95_pp": [r2(ci95[0] * 100.0), r2(ci95[1] * 100.0)],
                "ci90_pp": [r2(ci90[0] * 100.0), r2(ci90[1] * 100.0)],
                "sd_pp": r2(sd * 100.0),
            }
            sev_out[cat] = block
            pvals[cat] = w["p_two_sided"]
        q = bh_q(pvals)
        for cat in CATS:
            sev_out[cat]["q_wilcoxon_bh"] = q[cat]
        out["restricted_panel"][sev]["categories"] = sev_out

    # ---------------- assertions against existing results
    ge4 = out["restricted_panel"]["D_GE4"]
    fat = out["restricted_panel"]["FAT"]
    chk_eq("dge4_n_pairs", ge4["n_pairs"], 22)
    chk_eq("fat_n_pairs", fat["n_pairs"], 13)
    chk_eq("fat_countries_equal_complete_pair_change", fat["countries"], sens["complete_pair_change"]["countries"])
    chk_eq("dge4_dropped", ge4["dropped_from_fixed25"], ["DK", "FR", "NO"])
    # FAT CON matches stage-2 sensitivity.complete_pair_change.FAT_CON
    cpc = sens["complete_pair_change"]["FAT_CON"]
    bf = fat["categories"]["CON"]
    chk_eq("fat_con_n", bf["n"], cpc["n"])
    chk("fat_con_median", bf["median"], cpc["median"], 1e-6)
    chk_eq("fat_con_n_up", bf["n_up"], cpc["n_up"])
    chk_eq("fat_con_n_down", bf["n_down"], cpc["n_down"])
    # fixed 25-panel reference values from stage 2 (sensitivity estimate retained)
    f25 = out["fixed25_reference"]
    f25["D_GE4_IND"] = {k: change["D_GE4"]["IND"][k] for k in ("n", "median", "q1", "q3", "ci95", "n_up", "n_down", "n_zero")}
    f25["D_GE4_IND"]["wilcoxon_p"] = change["D_GE4"]["IND"]["wilcoxon"]["p_two_sided"]
    f25["FAT_CON"] = {k: change["FAT"]["CON"][k] for k in ("n", "median", "q1", "q3", "ci95", "n_up", "n_down", "n_zero")}
    f25["FAT_CON"]["wilcoxon_p"] = change["FAT"]["CON"]["wilcoxon"]["p_two_sided"]
    chk_eq("fixed25_ge4_ind_n", f25["D_GE4_IND"]["n"], 25)
    chk_eq("fixed25_fat_con_n", f25["FAT_CON"]["n"], 25)
    chk("fixed25_ge4_ind_median", f25["D_GE4_IND"]["median"], -0.0053, 1e-4)
    chk("fixed25_fat_con_median", f25["FAT_CON"]["median"], 0.0150, 1e-4)
    # v0.23 reference MDC values (25-panel) still consistent
    chk("v023_s2_mdc", mdc23["change_2014_2024"]["D_GE4"]["IND"]["mdc_wilcoxon_80_pp"], 2.42, 0.01)
    chk("v023_s3_mdc", mdc23["change_2014_2024"]["FAT"]["CON"]["mdc_wilcoxon_80_pp"], 7.24, 0.01)

    # ---------------- MDC for restricted panels (S2 and S3)
    for sev, cat, label in (("D_GE4", "IND", "S2"), ("FAT", "CON", "S3")):
        blk = out["restricted_panel"][sev]["categories"][cat]
        n = blk["n"]
        vals = None
        # recompute sd from stored values
        sd = blk["sd"]
        se = sd / math.sqrt(n)
        mdc_t = (Z_975 + Z_80) * se
        z_bonf = st.NormalDist().inv_cdf(1.0 - ALPHA / (2.0 * 13))
        mdc_t_bonf = (z_bonf + Z_80) * se
        mdc_w, _ = find_mdc_wilcoxon(sd, n, ALPHA, rng)
        mdc_w_bonf, _ = find_mdc_wilcoxon(sd, n, ALPHA / 13.0, rng)
        mdc_sign = find_mdc_sign(sd, n, ALPHA)
        out["mdc_restricted"][label] = {
            "severity": sev, "category": cat, "n": n,
            "sd_pp": r2(sd * 100.0), "se_pp": r2(se * 100.0),
            "mdc_t_80_pp": r2(mdc_t * 100.0),
            "mdc_t_80_bonf_pp": r2(mdc_t_bonf * 100.0),
            "mdc_wilcoxon_80_pp": r2(mdc_w * 100.0),
            "mdc_wilcoxon_80_bonf_pp": r2(mdc_w_bonf * 100.0),
            "mdc_sign_80_pp": r2(mdc_sign * 100.0) if mdc_sign is not None else None,
            "observed_median_pp": blk["median_pp"],
            "ci95_pp": blk["ci95_pp"], "ci90_pp": blk["ci90_pp"],
            "larger_abs_ci90_endpoint_pp": r2(max(abs(blk["ci90_pp"][0]), abs(blk["ci90_pp"][1]))),
            "wilcoxon_p": blk["wilcoxon"]["p_two_sided"],
            "q_wilcoxon_bh": blk["q_wilcoxon_bh"],
            "n_up": blk["n_up"], "n_down": blk["n_down"], "n_zero": blk["n_zero"],
        }
        m = out["mdc_restricted"][label]
        chk("%s_mdc_positive" % label, int(m["mdc_wilcoxon_80_pp"] > 0), 1, 0)
        chk("%s_mdc_ge_t" % label, int(m["mdc_wilcoxon_80_pp"] >= m["mdc_t_80_pp"] * 0.8), 1, 0)
        chk("%s_ci_order" % label, int(blk["ci95_pp"][0] <= blk["ci90_pp"][0] <= blk["ci90_pp"][1] <= blk["ci95_pp"][1]), 1, 0)

    # ---------------- summary rows
    out["summary"] = {
        "S2_D_GE4_IND_restricted": out["restricted_panel"]["D_GE4"]["categories"]["IND"],
        "S3_FAT_CON_restricted": out["restricted_panel"]["FAT"]["categories"]["CON"],
        "D_GE4_largest_median_change": max(CATS, key=lambda c: out["restricted_panel"]["D_GE4"]["categories"][c]["median"]),
        "FAT_largest_median_change": max(CATS, key=lambda c: out["restricted_panel"]["FAT"]["categories"][c]["median"]),
    }

    failed = [c for c in checks if not c["ok"]]
    out["assertions"] = {"total": len(checks), "failed": len(failed), "items": checks}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("assertions:", len(checks), "failed:", len(failed))
    for sev in SEVS:
        p = out["restricted_panel"][sev]
        print(sev, "n_pairs", p["n_pairs"], "countries", p["countries"])
        for cat in CATS:
            b = p["categories"][cat]
            print("  %-7s med %6.2f q1 %6.2f q3 %6.2f ci95 %s p %.4f q %.4f up %d down %d zero %d" % (
                cat, b["median_pp"], b["q1_pp"], b["q3_pp"], b["ci95_pp"],
                b["wilcoxon"]["p_two_sided"], b["q_wilcoxon_bh"], b["n_up"], b["n_down"], b["n_zero"]))
    print("MDC:", json.dumps(out["mdc_restricted"], ensure_ascii=False, indent=1))
    print("SUMMARY:", json.dumps({k: (v if not isinstance(v, dict) else {kk: v[kk] for kk in ('median_pp', 'ci95_pp', 'wilcoxon') if kk in v}) for k, v in out["summary"].items()}, ensure_ascii=False))


if __name__ == "__main__":
    main()

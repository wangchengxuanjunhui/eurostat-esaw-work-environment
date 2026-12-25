# -*- coding: utf-8 -*-
"""2014→2024 配对变化的最小可检变化（MDC）与等效界（回应 Gate B v0.21 P1-1）。

只读输入: wrkenv_panel.csv 与 results_stage2.json（阶段 2 原数据与原结果，不改写）。
输出: results_mdc_equiv_v023.json。

口径:
- 配对变化 d = 2024 份额 − 2014 份额（13 类合计分母 src_*），与阶段 2
  change_2014_2024 完全同口径同抽样（25 个两年均入主样本的国家）。
- 双侧 alpha = 0.05，目标功效 80%。主检验为 Wilcoxon 符号秩（正态近似含并列校正）。
- MDC_t: 配对 t 检验解析最小可检变化 = (z_{1-alpha/2} + z_{0.80}) * s / sqrt(n)。
- MDC_W: Wilcoxon 检验的模拟最小可检变化，设计模型 d ~ Normal(delta, s)，n=25，B=2000。
- MDC_W_bonf: 同上但 alpha = 0.05/13（13 类家族的最保守 Bonferroni 校正）。
- MDC_sign: 符号检验（精确二项双侧 α=0.05）的模拟最小可检变化，同设计模型。
- 等效界: 对配对变化的中位数做整国 bootstrap（B=2000，随机种子 20261224，与阶段 2 一致），
  报 95% 与 90% 区间。TOST 在每侧 5% 下可支持的最小等效界等于 90% 区间端点的绝对值较大者。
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
OUT = HERE / "results_mdc_equiv_v023.json"

CATS = ['IND', 'CON', 'AGR', 'SERV', 'HLTH', 'PUB', 'HOM_IN', 'SPRT', 'AIR', 'UNDGRD', 'WTR', 'HPR', 'OTH']
SHORT = {c: c.lower() for c in CATS}
SHORT["HOM_IN"] = "homin"
TAG = {"D_GE4": "ge4", "FAT": "fat"}
MAIN_FLAG = {"D_GE4": "main_ge4", "FAT": "main_fat"}
SEVS = ["D_GE4", "FAT"]

SEED_BOOT = 20261224
B_BOOT = 2000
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
    h = hashlib.sha256(path.read_bytes()).hexdigest()
    return h[:16]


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


def load_rows():
    with PANEL.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["year"] = int(float(r["year"]))
    return rows


def paired_diffs(rows, sev):
    """复刻阶段 2 paired_stats: 2014→2024 同国配对变化（主分母 src_*，主样本旗标）。"""
    mflag = MAIN_FLAG[sev]
    base = [r for r in rows if r["year"] == 2014 and int(float(r[mflag])) == 1]
    comp = [r for r in rows if r["year"] == 2024 and int(float(r[mflag])) == 1]
    f0 = field(CATS[0], sev)
    fa = {r["geo"]: r for r in base if fnum(r.get(f0)) is not None}
    fc = {r["geo"]: r for r in comp if fnum(r.get(f0)) is not None}
    common = sorted(set(fa) & set(fc))
    out = {}
    for c in CATS:
        f = field(c, sev)
        diffs = {}
        for g in common:
            vb, vc = fnum(fa[g].get(f)), fnum(fc[g].get(f))
            if vb is not None and vc is not None:
                diffs[g] = vc - vb
        out[c] = diffs
    return common, out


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
    """精确二项符号检验双侧拒绝域: 最小 k_hi 使 2*P(K>=k_hi) <= alpha 与对称 k_lo。"""
    k_hi = None
    for k in range(n, -1, -1):
        p_tail = 1.0 - binom.cdf(k - 1, n, 0.5)
        if 2.0 * p_tail <= alpha:
            k_hi = k
            break
    if k_hi is None:
        return None
    k_lo = n - k_hi
    return k_lo, k_hi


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


def main():
    rows = load_rows()
    st2 = json.loads(STAGE2.read_text(encoding="utf-8"))
    change = st2["change_2014_2024"]

    rng = np.random.default_rng(SEED_POWER)
    out = {
        "generated": "2026-12-25",
        "title": "2014-2024 paired change: minimum detectable change and equivalence bounds (response to Gate B v0.21 P1-1)",
        "inputs": {
            "wrkenv_panel.csv": {"bytes": PANEL.stat().st_size, "sha256_head": sha256_head(PANEL)},
            "results_stage2.json": {"bytes": STAGE2.stat().st_size, "sha256_head": sha256_head(STAGE2)},
        },
        "design": {
            "sample": "countries in the main sample in both 2014 and 2024 (25 pairs per severity)",
            "denominator": "13-category sum (src_*)",
            "paired_change": "share_2024 minus share_2014 within country",
            "alpha": ALPHA,
            "target_power": TARGET_POWER,
            "bootstrap_B": B_BOOT,
            "bootstrap_seed": SEED_BOOT,
            "power_simulation_B": B_POWER,
            "power_simulation_seed": SEED_POWER,
            "power_design_model": "Normal(delta, sd) with sd equal to the observed SD of the 25 paired changes",
            "test": "Wilcoxon signed-rank, normal approximation without ties in the simulated normal data",
            "mdc_t": "paired t analytic (z_0.975 + z_0.80) * sd / sqrt(n)",
            "mdc_wilcoxon": "simulated 80% power shift for the Wilcoxon signed-rank test",
            "mdc_wilcoxon_bonf": "same as mdc_wilcoxon at alpha = 0.05/13",
            "mdc_sign": "simulated 80% power shift for the exact two-sided binomial sign test",
            "equivalence_bound": "the 90% bootstrap CI of the median paired change is the smallest interval within which a TOST-type equivalence claim at 5% per side would hold",
        },
        "change_2014_2024": {},
        "summary": [],
        "assertions": {"total": 0, "failed": 0, "items": []},
    }

    for sev in SEVS:
        countries, diffs_by_cat = paired_diffs(rows, sev)
        sev_out = {}
        for c in CATS:
            diffs_map = diffs_by_cat[c]
            vals = list(diffs_map.values())
            n = len(vals)
            obs = change[sev][c]

            # ---- assertions against stage 2
            chk_eq("%s_%s_n" % (sev, c), n, obs["n"])
            chk("%s_%s_median" % (sev, c), r6(med(vals)), obs["median"], 1e-6)
            sv = sorted(vals)
            chk("%s_%s_q1" % (sev, c), r6(sv[int(0.25 * (n - 1))]), obs["q1"], 1e-6)
            chk("%s_%s_q3" % (sev, c), r6(sv[int(0.75 * (n - 1))]), obs["q3"], 1e-6)

            # wilcoxon p reproduced locally (normal approx with tie correction)
            d_nz = [x for x in vals if abs(x) > 1e-12]
            nn = len(d_nz)
            absd = sorted((abs(x), i) for i, x in enumerate(d_nz))
            ranks = {}
            ties = []
            i = 0
            while i < nn:
                j = i
                while j + 1 < nn and absd[j + 1][0] == absd[i][0]:
                    j += 1
                avg = ((i + 1) + (j + 1)) / 2.0
                sz = j - i + 1
                if sz > 1:
                    ties.append(sz)
                for k in range(i, j + 1):
                    ranks[absd[k][1]] = avg
                i = j + 1
            w_plus = sum(ranks[i] for i, x in enumerate(d_nz) if x > 0)
            mu_w = nn * (nn + 1) / 4.0
            var_w = nn * (nn + 1) * (2 * nn + 1) / 24.0 - sum(t * (t * t - 1) / 48.0 for t in ties)
            z = (w_plus - mu_w) / math.sqrt(var_w) if var_w > 0 else 0.0
            p_w = 2.0 * (1.0 - 0.5 * (1.0 + math.erf(abs(z) / math.sqrt(2.0))))
            chk("%s_%s_wilcoxon_p" % (sev, c), round(p_w, 4), obs["wilcoxon"]["p_two_sided"], 0.0)

            # ---- bootstrap (identical procedure and seed to stage 2)
            boot = boot_medians(diffs_map, sorted(diffs_map), B_BOOT, SEED_BOOT)
            ci95 = [r6(pctl(boot, 0.025)), r6(pctl(boot, 0.975))]
            ci90 = [r6(pctl(boot, 0.05)), r6(pctl(boot, 0.95))]
            chk("%s_%s_ci95_lo" % (sev, c), ci95[0], obs["ci95"][0], 1e-6)
            chk("%s_%s_ci95_hi" % (sev, c), ci95[1], obs["ci95"][1], 1e-6)

            sd = st.stdev(vals)
            se = sd / math.sqrt(n)
            mdc_t = (Z_975 + Z_80) * se
            z_bonf = st.NormalDist().inv_cdf(1.0 - ALPHA / (2.0 * 13))
            mdc_t_bonf = (z_bonf + Z_80) * se
            mdc_w, _ = find_mdc_wilcoxon(sd, n, ALPHA, rng)
            mdc_w_bonf, _ = find_mdc_wilcoxon(sd, n, ALPHA / 13.0, rng)
            mdc_sign = find_mdc_sign(sd, n, ALPHA)

            block = {
                "n": n,
                "observed_median_pp": r2(med(vals) * 100.0),
                "observed_mean_pp": r2((sum(vals) / n) * 100.0),
                "observed_q1_pp": r2(sv[int(0.25 * (n - 1))] * 100.0),
                "observed_q3_pp": r2(sv[int(0.75 * (n - 1))] * 100.0),
                "sd_pp": r2(sd * 100.0),
                "se_pp": r2(se * 100.0),
                "ci95_pp": [r2(ci95[0] * 100.0), r2(ci95[1] * 100.0)],
                "ci90_pp": [r2(ci90[0] * 100.0), r2(ci90[1] * 100.0)],
                "equivalence_margin_tost_pp": r2(max(abs(ci90[0]), abs(ci90[1])) * 100.0),
                "mdc_t_80_pp": r2(mdc_t * 100.0),
                "mdc_t_80_bonf_pp": r2(mdc_t_bonf * 100.0),
                "mdc_wilcoxon_80_pp": r2(mdc_w * 100.0),
                "mdc_wilcoxon_80_bonf_pp": r2(mdc_w_bonf * 100.0),
                "mdc_sign_80_pp": r2(mdc_sign * 100.0) if mdc_sign is not None else None,
                "wilcoxon_p": round(p_w, 4),
                "q_wilcoxon_bh": obs["q_wilcoxon_bh"],
                "n_up": obs["n_up"],
                "n_down": obs["n_down"],
                "n_zero": obs["n_zero"],
            }
            sev_out[c] = block

            # sanity assertions
            chk("%s_%s_ci_order" % (sev, c), int(ci95[0] <= ci90[0] <= ci90[1] <= ci95[1]), 1, 0)
            if mdc_w is not None and sd > 0:
                checks.append({"name": "%s_%s_mdc_positive" % (sev, c), "got": r2(mdc_w * 100.0),
                               "want": ">0", "tol": None, "ok": mdc_w > 0})
            if mdc_w is not None and mdc_t is not None and sd > 0:
                ok_rel = 0.9 <= (mdc_w / mdc_t) <= 1.5
                checks.append({"name": "%s_%s_mdc_w_over_t" % (sev, c), "got": round(mdc_w / mdc_t, 3),
                               "want": "0.9-1.5", "tol": None, "ok": ok_rel})

        out["change_2014_2024"][sev] = sev_out

    # summary rows for the secondary outcomes and the two largest change categories
    focus = [("D_GE4", "IND", "S2"), ("D_GE4", "HLTH", "largest D_GE4 median change"),
             ("FAT", "CON", "S3"), ("FAT", "PUB", "largest FAT negative change")]
    for sev, c, label in focus:
        b = out["change_2014_2024"][sev][c]
        out["summary"].append({
            "outcome": label, "severity": sev, "category": c,
            "observed_median_pp": b["observed_median_pp"],
            "ci95_pp": b["ci95_pp"], "ci90_pp": b["ci90_pp"],
            "mdc_t_80_pp": b["mdc_t_80_pp"], "mdc_wilcoxon_80_pp": b["mdc_wilcoxon_80_pp"],
            "mdc_wilcoxon_80_bonf_pp": b["mdc_wilcoxon_80_bonf_pp"],
            "mdc_sign_80_pp": b["mdc_sign_80_pp"],
            "equivalence_margin_tost_pp": b["equivalence_margin_tost_pp"],
        })

    failed = [c for c in checks if not c["ok"]]
    out["assertions"] = {"total": len(checks), "failed": len(failed), "items": checks[:0] + checks}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("assertions:", len(checks), "failed:", len(failed))
    for row in out["summary"]:
        print(row["outcome"], row["severity"], row["category"],
              "obs", row["observed_median_pp"], "CI95", row["ci95_pp"], "CI90", row["ci90_pp"],
              "MDC_W", row["mdc_wilcoxon_80_pp"], "MDC_W_bonf", row["mdc_wilcoxon_80_bonf_pp"],
              "MDC_t", row["mdc_t_80_pp"], "MDC_sign", row["mdc_sign_80_pp"])


if __name__ == "__main__":
    main()

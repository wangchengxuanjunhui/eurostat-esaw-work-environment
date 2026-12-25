# -*- coding: utf-8 -*-
"""随机效应 logit 模型 v0.23（回应 Gate B v0.21 P1-2）。

只读输入: wrkenv_panel.csv 与 results_smallcount_v04.json（阶段 2 原数据与原结果，不改写）。
输出: results_re_logit_v023.json。

模型:
1. 随机效应 logit 合并份额（DerSimonian-Laird，logit 尺度，零格 Haldane 0.5 校正）：
   对 13 类 × FAT/D_GE4 × 2024/2014 × 主口径/全有效样本，合并国家份额给出合并份额、
   95% CI、tau2、Q、I2，并与未加权国家中位、计数加权聚合值对照。
2. 二项-正态随机截距 logistic 模型（Gauss-Hermite 数值积分最大似然）：
   x_i ~ Binomial(n_i, p_i), logit(p_i) = mu + tau z_i, z_i ~ N(0,1)。
   直接使用国家计数与二项抽样方差，不用连续性校正即可处理零格与小计数。
3. 配对 FAT 对 D_GE4 的随机效应 logit 对比：
   (a) 国家内配对 2x2 表的 log odds ratio，DerSimonian-Laird 随机效应合并；
   (b) 配对二项-正态随机截距 logistic 模型：
       logit(p_fat_i) = alpha_i + beta, logit(p_ge4_i) = alpha_i, alpha_i ~ N(mu, tau2)。
   给出 OR（FAT 相对 D_GE4 的类别胜算比）、95% CI、tau2、I2。
样本:
- main: clean_ge4 / clean_fat 旗标（无信息份额 <= 0.20；FAT 另需 13 类合计 >= 20）。
- full: valid_ge4 / valid_fat 旗标（全部有效国家年，含小计数国家）。
- paired main: 同一国家年同时满足 clean_ge4 与 clean_fat；paired full: 同时 valid。
"""
import hashlib
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit, gammaln, logsumexp

HERE = Path(__file__).resolve().parent
PANEL = HERE / "wrkenv_panel.csv"
SC4 = HERE / "results_smallcount_v04.json"
OUT = HERE / "results_re_logit_v023.json"
panel = pd.read_csv(PANEL)

CATS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
SHORT = {"HOM_IN": "homin"}
TAG = {"D_GE4": "ge4", "FAT": "fat"}
SEVS = ["FAT", "D_GE4"]
YEARS = [2024, 2014]
Z975 = 1.959963984540054

# Gauss-Hermite nodes (unnormalized weights, sum = sqrt(pi)); adaptive quadrature per observation
GH_X, GH_W = np.polynomial.hermite.hermgauss(20)
GH_LOGW = np.log(GH_W)

checks = []


def chk(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)})
    if not cond:
        print("FAIL", name, detail)


def r6(x):
    return None if x is None else round(float(x), 6)


def r4(x):
    return None if x is None else round(float(x), 4)


def sha16(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def col(cat, sev):
    return "n_%s_%s" % (SHORT.get(cat, cat.lower()), TAG[sev])


def valid_rows(year, sev, sample):
    flag = ("clean_" if sample == "main" else "valid_") + TAG[sev]
    d = panel[(panel["year"] == year) & (panel[flag] == 1)].copy()
    return d.sort_values("geo").reset_index(drop=True)


def paired_rows(year, sample):
    f1 = "clean_" if sample == "main" else "valid_"
    d = panel[(panel["year"] == year) & (panel[f1 + "ge4"] == 1) & (panel[f1 + "fat"] == 1)].copy()
    return d.sort_values("geo").reset_index(drop=True)


def dl_logit(x, n):
    x = np.asarray(x, float)
    n = np.asarray(n, float)
    y = np.log((x + 0.5) / (n - x + 0.5))
    v = 1.0 / (x + 0.5) + 1.0 / (n - x + 0.5)
    w = 1.0 / v
    fixed = float(np.sum(w * y) / np.sum(w))
    Q = float(np.sum(w * (y - fixed) ** 2))
    k = len(y)
    C = float(np.sum(w) - np.sum(w ** 2) / np.sum(w))
    tau2 = max(0.0, (Q - (k - 1)) / C) if C > 0 else 0.0
    wr = 1.0 / (v + tau2)
    mu = float(np.sum(wr * y) / np.sum(wr))
    se = math.sqrt(1.0 / float(np.sum(wr)))
    i2 = max(0.0, (Q - (k - 1)) / Q) * 100.0 if Q > 0 else 0.0
    return {
        "k": int(k), "pooled_logit": r6(mu), "se": r6(se),
        "pooled_share": r6(expit(mu)),
        "ci_low": r6(expit(mu - Z975 * se)),
        "ci_high": r6(expit(mu + Z975 * se)),
        "tau2": r6(tau2), "Q": r4(Q), "I2": r4(i2),
        "fixed_logit": r6(fixed),
    }


def _adaptive_loglik(mu, beta, tau, xf, nf, xg=None, ng=None):
    """Marginal log-likelihood of the random-intercept logistic model, one
    observation (xf, nf) or a paired tuple (xf, nf, xg, ng) per country.
    logit(p_f) = alpha + beta, logit(p_g) = alpha, alpha = mu + tau*z, z ~ N(0,1).
    Adaptive Gauss-Hermite quadrature centred at the posterior mode of z."""
    xf = np.asarray(xf, float); nf = np.asarray(nf, float)
    k = len(xf)
    if xg is not None:
        xg = np.asarray(xg, float); ng = np.asarray(ng, float)

    def dg(z):
        alpha = mu + tau * z
        p = expit(alpha + beta)
        s = xf - nf * p
        if xg is not None:
            s = s + (xg - ng * expit(alpha))
        return tau * s - z

    lo = np.full(k, -2.0)
    hi = np.full(k, 2.0)
    for _ in range(30):
        lo = np.where(dg(lo) < 0, lo - 2.0, lo)
        hi = np.where(dg(hi) > 0, hi + 2.0, hi)
        if bool(np.all((dg(lo) > 0) & (dg(hi) < 0))):
            break
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        d = dg(mid)
        hi = np.where(d < 0, mid, hi)
        lo = np.where(d >= 0, mid, lo)
    zstar = 0.5 * (lo + hi)

    def logll(alpha):
        nd = alpha.ndim
        xf_ = xf[:, None] if nd == 2 else xf
        nf_ = nf[:, None] if nd == 2 else nf
        p = np.clip(expit(alpha + beta), 1e-15, 1.0 - 1e-15)
        ll = xf_ * np.log(p) + (nf_ - xf_) * np.log1p(-p)
        if xg is not None:
            xg_ = xg[:, None] if nd == 2 else xg
            ng_ = ng[:, None] if nd == 2 else ng
            pg = np.clip(expit(alpha), 1e-15, 1.0 - 1e-15)
            ll = ll + xg_ * np.log(pg) + (ng_ - xg_) * np.log1p(-pg)
        return ll

    alpha_star = mu + tau * zstar
    p_star = np.clip(expit(alpha_star + beta), 1e-15, 1.0 - 1e-15)
    gstar = logll(alpha_star) - 0.5 * zstar ** 2
    h = 1.0 + tau ** 2 * nf * p_star * (1.0 - p_star)
    if xg is not None:
        pg_star = np.clip(expit(alpha_star), 1e-15, 1.0 - 1e-15)
        h = h + tau ** 2 * ng * pg_star * (1.0 - pg_star)
    s = np.sqrt(2.0 / h)
    z_nodes = zstar[:, None] + s[:, None] * GH_X[None, :]
    alpha_nodes = mu + tau * z_nodes
    gnodes = logll(alpha_nodes) - 0.5 * z_nodes ** 2
    L = logsumexp(GH_LOGW[None, :] + gnodes - gstar[:, None] + GH_X[None, :] ** 2, axis=1)
    return gstar + np.log(s) + L - 0.5 * math.log(2.0 * math.pi)


def fit_bb_re(x, n):
    """Binomial-normal random-intercept logistic model by GH quadrature ML."""
    x = np.asarray(x, float)
    n = np.asarray(n, float)
    agg = float(x.sum() / n.sum())
    starts = []
    for mu0 in (math.log(agg / (1 - agg)) if 0 < agg < 1 else 0.0, -1.0, 0.0, 1.0):
        for lt0 in (math.log(0.01), math.log(0.25), math.log(0.8), math.log(1.5)):
            starts.append((mu0, lt0))

    def nll(theta):
        mu, lt = theta
        return -float(np.sum(_adaptive_loglik(mu, 0.0, math.exp(lt), x, n)))

    best = None
    for s in starts:
        res = minimize(nll, np.array(s), method="L-BFGS-B",
                       bounds=[(-12, 12), (math.log(1e-4), math.log(5.0))],
                       options={"maxiter": 400, "ftol": 1e-12})
        if best is None or res.fun < best.fun - 1e-10:
            best = res
    mu, lt = float(best.x[0]), float(best.x[1])
    tau = math.exp(lt)

    # numerical Hessian for SE(mu)
    eps = 1e-3
    H = np.zeros((2, 2))
    f0 = nll(np.array([mu, lt]))
    for i in range(2):
        for j in range(2):
            e_i = np.zeros(2); e_i[i] = eps
            e_j = np.zeros(2); e_j[j] = eps
            H[i, j] = (nll(best.x + e_i + e_j) - nll(best.x + e_i - e_j)
                       - nll(best.x - e_i + e_j) + nll(best.x - e_i - e_j)) / (4 * eps * eps)
    try:
        cov = np.linalg.inv(H)
        se_mu = math.sqrt(max(cov[0, 0], 0.0))
    except np.linalg.LinAlgError:
        se_mu = None
    return {
        "mu": r6(mu), "tau": r6(tau), "loglik": r4(-best.fun),
        "pooled_share": r6(expit(mu)),
        "marginal_share": r6(float(np.sum((GH_W / math.sqrt(math.pi)) * expit(mu + tau * math.sqrt(2.0) * GH_X)))),
        "ci_low": r6(expit(mu - Z975 * se_mu)) if se_mu else None,
        "ci_high": r6(expit(mu + Z975 * se_mu)) if se_mu else None,
        "se_mu": r6(se_mu),
        "converged": bool(best.success),
        "boundary_tau": bool(tau <= 1.1e-4),
    }


def dl_log_or(xf, nf, xg, ng):
    """DerSimonian-Laird pooling of paired log odds ratios (FAT vs D_GE4),
    Haldane-Anscombe 0.5 correction on all four cells."""
    a = np.asarray(xf, float)
    b = np.asarray(nf, float) - a
    c = np.asarray(xg, float)
    d = np.asarray(ng, float) - c
    y = np.log((a + 0.5) * (d + 0.5) / ((b + 0.5) * (c + 0.5)))
    v = 1.0 / (a + 0.5) + 1.0 / (b + 0.5) + 1.0 / (c + 0.5) + 1.0 / (d + 0.5)
    w = 1.0 / v
    fixed = float(np.sum(w * y) / np.sum(w))
    Q = float(np.sum(w * (y - fixed) ** 2))
    k = len(y)
    C = float(np.sum(w) - np.sum(w ** 2) / np.sum(w))
    tau2 = max(0.0, (Q - (k - 1)) / C) if C > 0 else 0.0
    wr = 1.0 / (v + tau2)
    mu = float(np.sum(wr * y) / np.sum(wr))
    se = math.sqrt(1.0 / float(np.sum(wr)))
    i2 = max(0.0, (Q - (k - 1)) / Q) * 100.0 if Q > 0 else 0.0
    return {
        "k": int(k), "pooled_log_or": r6(mu), "se": r6(se),
        "or": r6(math.exp(mu)),
        "ci_low": r6(math.exp(mu - Z975 * se)),
        "ci_high": r6(math.exp(mu + Z975 * se)),
        "tau2": r6(tau2), "Q": r4(Q), "I2": r4(i2),
    }


def fit_paired_re_logit(xf, nf, xg, ng):
    """Paired binomial-normal random-intercept logistic model:
    logit(p_fat_i) = alpha_i + beta, logit(p_ge4_i) = alpha_i, alpha_i ~ N(mu, tau^2)."""
    xf = np.asarray(xf, float); nf = np.asarray(nf, float)
    xg = np.asarray(xg, float); ng = np.asarray(ng, float)
    agg = float(xg.sum() / ng.sum())
    mu0 = math.log(agg / (1 - agg)) if 0 < agg < 1 else 0.0
    starts = []
    for b0 in (-1.0, 0.0, 1.0):
        for lt0 in (math.log(0.05), math.log(0.4), math.log(1.2)):
            starts.append((mu0, b0, lt0))

    def nll(theta):
        mu, beta, lt = theta
        return -float(np.sum(_adaptive_loglik(mu, beta, math.exp(lt), xf, nf, xg, ng)))

    best = None
    for s in starts:
        res = minimize(nll, np.array(s), method="L-BFGS-B",
                       bounds=[(-12, 12), (-12, 12), (math.log(1e-4), math.log(5.0))],
                       options={"maxiter": 500, "ftol": 1e-12})
        if best is None or res.fun < best.fun - 1e-10:
            best = res
    mu, beta, lt = [float(v) for v in best.x]
    tau = math.exp(lt)
    eps = 1e-3
    H = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            ei = np.zeros(3); ei[i] = eps
            ej = np.zeros(3); ej[j] = eps
            H[i, j] = (nll(best.x + ei + ej) - nll(best.x + ei - ej)
                       - nll(best.x - ei + ej) + nll(best.x - ei - ej)) / (4 * eps * eps)
    se_beta = None
    try:
        cov = np.linalg.inv(H)
        se_beta = math.sqrt(max(cov[1, 1], 0.0))
    except np.linalg.LinAlgError:
        pass
    return {
        "mu": r6(mu), "beta_fat_vs_ge4": r6(beta), "tau": r6(tau),
        "or": r6(math.exp(beta)),
        "ci_low": r6(math.exp(beta - Z975 * se_beta)) if se_beta else None,
        "ci_high": r6(math.exp(beta + Z975 * se_beta)) if se_beta else None,
        "se_beta": r6(se_beta),
        "loglik": r4(-best.fun),
        "converged": bool(best.success),
        "boundary_tau": bool(tau <= 1.1e-4),
    }


def weighted_aggregate(x, n):
    return float(np.sum(x) / np.sum(n))


def main():
    out = {
        "source": "wrkenv_panel.csv",
        "date": "2026-12-25",
        "denominator": "SUM13 (13-category sum, main denominator)",
        "models": {
            "dl_logit": "DerSimonian-Laird random-effects pooled logit with Haldane 0.5 correction (country-level binomial variance)",
            "bb_re_ml": "Binomial-normal random-intercept logistic model, ML via 80-node Gauss-Hermite quadrature",
            "dl_log_or": "DerSimonian-Laird random-effects pooled log-odds ratio (FAT vs D_GE4 within country-year, 2x2 table, Haldane 0.5 correction)",
            "paired_re_logit": "Paired binomial-normal random-intercept logistic model with severity fixed effect and pair random intercept, ML via 80-node Gauss-Hermite quadrature",
        },
        "input_sha256_16": {"wrkenv_panel.csv": sha16(PANEL), "results_smallcount_v04.json": sha16(SC4)},
        "definitions": {
            "main": "clean flags: no-information share <= 0.20; FAT additionally 13-category sum >= 20",
            "full": "valid flags: all valid country-years, including small-count countries",
            "paired_main": "country-years with both clean flags",
            "paired_full": "country-years with both valid flags",
        },
        "re_logit_share": {},
        "paired_contrast": {},
        "summary": {},
    }

    # sample size assertions (against v0.9 / v0.20 manuscript frozen counts)
    expect_n = {
        (2024, "FAT", "main"): 17, (2024, "FAT", "full"): 28,
        (2024, "D_GE4", "main"): 25, (2024, "D_GE4", "full"): 28,
        (2014, "FAT", "main"): 17, (2014, "FAT", "full"): 26,
        (2014, "D_GE4", "main"): 23, (2014, "D_GE4", "full"): 26,
    }
    for y in YEARS:
        for s in ("main", "full"):
            r = paired_rows(y, s)
            expect_pair = 15 if (y == 2024 and s == "main") else 17 if s == "main" else 28 if y == 2024 else 26
            out.setdefault("sample_sizes", {}).setdefault("paired_%s_%d" % (s, y), {})
            out["sample_sizes"]["paired_%s_%d" % (s, y)] = {"n": int(len(r)), "countries": list(r["geo"])}
            chk("paired n %s %d" % (s, y), len(r) == expect_pair, len(r))

    for y in YEARS:
        for sev in SEVS:
            for sample in ("main", "full"):
                d = valid_rows(y, sev, sample)
                chk("n %d %s %s" % (y, sev, sample), len(d) == expect_n[(y, sev, sample)], len(d))
                block = {}
                for cat in CATS:
                    x = d[col(cat, sev)].astype(float).values
                    n = d["sum13_" + TAG[sev]].astype(float).values
                    chk("sum13 %d %s %s %s" % (y, sev, sample, cat),
                        bool(np.all(np.abs(x <= n + 1e-9))), "")
                    dl = dl_logit(x, n)
                    ml = fit_bb_re(x, n)
                    median = float(np.median(x / n))
                    agg = weighted_aggregate(x, n)
                    rec = {"dl": dl, "bb_re_ml": ml,
                           "country_median": r6(median), "count_weighted_aggregate": r6(agg),
                           "n_zero": int(np.sum(x == 0))}
                    chk("share ci order %d %s %s %s" % (y, sev, sample, cat),
                        dl["ci_low"] <= dl["pooled_share"] <= dl["ci_high"], dl)
                    chk("ml ci order %d %s %s %s" % (y, sev, sample, cat),
                        ml["ci_low"] is None or ml["ci_low"] <= ml["pooled_share"] <= ml["ci_high"], ml)
                    block[cat] = rec
                out["re_logit_share"].setdefault(str(y), {}).setdefault(sev, {})[sample] = block

    # Cross-check DL against results_smallcount_v04 random_effects_2024 (six focus categories, 2024 full FAT)
    sc4 = json.load(open(SC4, encoding="utf-8"))
    for cat in ("PUB", "CON", "IND", "SERV", "HLTH", "AGR"):
        ref = sc4["random_effects_2024"]["FAT|" + cat]
        got = out["re_logit_share"]["2024"]["FAT"]["full"][cat]["dl"]
        chk("S8 %s pooled_share" % cat, abs(got["pooled_share"] - ref["pooled_share"]) <= 1e-5,
            (got["pooled_share"], ref["pooled_share"]))
        chk("S8 %s ci_low" % cat, abs(got["ci_low"] - ref["ci_low"]) <= 1e-5, (got["ci_low"], ref["ci_low"]))
        chk("S8 %s ci_high" % cat, abs(got["ci_high"] - ref["ci_high"]) <= 1e-5, (got["ci_high"], ref["ci_high"]))
        chk("S8 %s I2" % cat, round(got["I2"], 2) == round(ref["I2"], 2), (got["I2"], ref["I2"]))

    # Paired contrast: DL log OR and paired RE logistic model
    for y in YEARS:
        for sample in ("main", "full"):
            d = paired_rows(y, sample)
            block = {}
            for cat in CATS:
                xf = d[col(cat, "FAT")].astype(float).values
                nf = d["sum13_fat"].astype(float).values
                xg = d[col(cat, "D_GE4")].astype(float).values
                ng = d["sum13_ge4"].astype(float).values
                dl = dl_log_or(xf, nf, xg, ng)
                pm = fit_paired_re_logit(xf, nf, xg, ng)
                rec = {"dl_log_or": dl, "paired_re_logit": pm,
                       "median_paired_diff_pp": r4(100.0 * float(np.median(xf / nf - xg / ng)))}
                chk("or ci order %d %s %s" % (y, sample, cat),
                    dl["ci_low"] <= dl["or"] <= dl["ci_high"], dl)
                chk("paired or ci order %d %s %s" % (y, sample, cat),
                    pm["ci_low"] is None or pm["ci_low"] <= pm["or"] <= pm["ci_high"], pm)
                block[cat] = rec
            out["paired_contrast"].setdefault(str(y), {})[sample] = block

    # Direction consistency with the primary paired outcomes (medians)
    for y in YEARS:
        for sample in ("main", "full"):
            for cat, sign in (("PUB", 1), ("CON", 1), ("IND", -1)):
                r = out["paired_contrast"][str(y)][sample][cat]
                chk("direction %d %s %s" % (y, sample, cat),
                    (r["median_paired_diff_pp"] > 0) == (sign > 0), r["median_paired_diff_pp"])
                chk("OR direction %d %s %s" % (y, sample, cat),
                    (r["dl_log_or"]["pooled_log_or"] > 0) == (sign > 0), r["dl_log_or"]["or"])

    # Summary rows for the report
    focus = ["PUB", "CON", "IND", "AGR", "SERV", "HLTH"]
    for y in YEARS:
        for sev in SEVS:
            for sample in ("main", "full"):
                for cat in focus:
                    b = out["re_logit_share"][str(y)][sev][sample][cat]
                    out["summary"].setdefault("share", []).append({
                        "year": y, "severity": sev, "sample": sample, "category": cat,
                        "k": b["dl"]["k"], "country_median": b["country_median"],
                        "count_weighted_aggregate": b["count_weighted_aggregate"],
                        "dl_pooled": b["dl"]["pooled_share"],
                        "dl_ci": [b["dl"]["ci_low"], b["dl"]["ci_high"]], "dl_I2": b["dl"]["I2"],
                        "ml_pooled": b["bb_re_ml"]["pooled_share"],
                        "ml_ci": [b["bb_re_ml"]["ci_low"], b["bb_re_ml"]["ci_high"]],
                        "ml_tau": b["bb_re_ml"]["tau"],
                    })
    for y in YEARS:
        for sample in ("main", "full"):
            for cat in focus:
                r = out["paired_contrast"][str(y)][sample][cat]
                out["summary"].setdefault("paired", []).append({
                    "year": y, "sample": sample, "category": cat,
                    "k": r["dl_log_or"]["k"], "median_diff_pp": r["median_paired_diff_pp"],
                    "dl_or": r["dl_log_or"]["or"],
                    "dl_ci": [r["dl_log_or"]["ci_low"], r["dl_log_or"]["ci_high"]],
                    "dl_I2": r["dl_log_or"]["I2"],
                    "re_or": r["paired_re_logit"]["or"],
                    "re_ci": [r["paired_re_logit"]["ci_low"], r["paired_re_logit"]["ci_high"]],
                })

    failed = [c for c in checks if not c["ok"]]
    out["assertions"] = {"total": len(checks), "failed": len(failed),
                         "failed_items": failed[:50]}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("assertions:", len(checks), "failed:", len(failed))
    for c in failed[:20]:
        print("FAILED:", c)
    print("\n== 2024 main share: FAT/D_GE4 focus ==")
    for row in out["summary"]["share"]:
        if row["year"] == 2024 and row["sample"] == "main" and row["category"] in ("PUB", "CON", "IND"):
            print(row["severity"], row["category"], "median", row["country_median"],
                  "agg", row["count_weighted_aggregate"], "DL", row["dl_pooled"], row["dl_ci"], "I2", row["dl_I2"],
                  "ML", row["ml_pooled"], row["ml_ci"])
    print("\n== paired 2024 main/full ==")
    for row in out["summary"]["paired"]:
        if row["year"] == 2024 and row["category"] in ("PUB", "CON", "IND", "AGR", "SERV", "HLTH"):
            print(row["sample"], row["category"], "median_pp", row["median_diff_pp"],
                  "DL OR", row["dl_or"], row["dl_ci"], "I2", row["dl_I2"],
                  "RE OR", row["re_or"], row["re_ci"])


if __name__ == "__main__":
    main()

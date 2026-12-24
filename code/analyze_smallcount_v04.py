# -*- coding: utf-8 -*-
"""v0.4 addendum (Gate B P1-A): small-count modelling for the country-level
composition shares.

Offline: reads only wrkenv_panel.csv and results_weighted_v02.json.

Model 1: Dirichlet-multinomial empirical Bayes shrinkage. Prior mean is the
count-weighted SUM13 aggregate share p_k (matches v0.2 Table 7), concentration
M estimated by maximum marginal likelihood over the country-year counts.
Posterior mean = (n_ik + M p_k) / (N_i + M); 95% credible interval from the
exact marginal Beta(n_ik + M p_k, N_i + M - n_ik - M p_k).

Model 2: sensitivity with a flat Dirichlet prior (alpha_k = M / 13).

Model 3: random-effects (DerSimonian-Laird) pooled logit per focus category on
countries with N_i > 0, Haldane 0.5 cell correction, as a model-based pooled
alternative to the unweighted country median.
"""
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import optimize, special, stats

BASE = Path(__file__).resolve().parent
panel = pd.read_csv(BASE / "wrkenv_panel.csv")
w02 = json.load(open(BASE / "results_weighted_v02.json", encoding="utf-8"))

CATS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT",
        "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
CL = {"HOM_IN": "homin"}
FOCUS = ["PUB", "CON", "IND", "SERV", "HLTH", "AGR"]

fails = []
checks = 0


def chk(name, cond, detail=""):
    global checks
    checks += 1
    if not cond:
        fails.append(name + " " + detail)
    return cond


def counts_block(year, sev):
    suffix = {"D_GE4": "ge4", "FAT": "fat"}[sev]
    d = panel[(panel["year"] == year) & (panel["valid_" + suffix] == 1)].copy()
    d = d.sort_values("geo").reset_index(drop=True)
    cols = ["n_" + CL.get(c, c.lower()) + "_" + suffix for c in CATS]
    N = d[cols].astype(float).values
    chk(f"{year} {sev} sum13 matches count sum",
        bool(np.all(np.abs(N.sum(axis=1) - d["sum13_" + suffix].values) < 1e-9))
        if len(d) else True)
    shares = N / N.sum(axis=1, keepdims=True)
    return d, N, shares


def dm_loglik(M, N, p):
    M = float(M)
    if M <= 0:
        return -1e300
    a = M * p
    A = M
    total = 0.0
    for i in range(N.shape[0]):
        n = N[i]
        Ni = n.sum()
        total += math.lgamma(A) - math.lgamma(Ni + A)
        total += float(np.sum(special.gammaln(n + a) - special.gammaln(a)))
    return float(total)


def fit_M(N, p):
    grid = np.logspace(-1, 5, 601)
    lls = [dm_loglik(m, N, p) for m in grid]
    ibest = int(np.argmax(lls))
    lo = grid[max(0, ibest - 1)]
    hi = grid[min(len(grid) - 1, ibest + 1)]
    res = optimize.minimize_scalar(lambda x: -dm_loglik(x, N, p),
                                   bounds=(max(lo, 1e-3), hi), method="bounded")
    M = float(res.x)
    ll = float(-res.fun)
    return M, ll, int(ibest), bool(ll >= lls[ibest] - 1e-6)


def posterior(N, p, M):
    a = M * p
    A = M
    alpha = N + a
    A2 = N.sum(axis=1, keepdims=True) + A
    mean = alpha / A2
    beta_b = A2 - alpha
    lo = stats.beta.ppf(0.025, alpha, np.maximum(beta_b, 1e-12))
    hi = stats.beta.ppf(0.975, alpha, np.maximum(beta_b, 1e-12))
    return mean, lo, hi


def wilson(x, n, z=1.959963984540054):
    if n <= 0:
        return (0.0, 0.0)
    ph = x / n
    den = 1 + z * z / n
    c = (ph + z * z / (2 * n)) / den
    h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - h), min(1.0, c + h))


def dl_logit(x, n):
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
    i2 = max(0.0, (Q - (k - 1)) / Q) * 100 if Q > 0 else 0.0
    return {
        "k": int(k), "pooled_logit": round(mu, 6), "se": round(se, 6),
        "pooled_share": round(float(1 / (1 + math.exp(-mu))), 6),
        "ci_low": round(float(1 / (1 + math.exp(-(mu - 1.96 * se)))), 6),
        "ci_high": round(float(1 / (1 + math.exp(-(mu + 1.96 * se)))), 6),
        "tau2": round(tau2, 6), "Q": round(Q, 4), "I2": round(i2, 2),
    }


out = {
    "source": "wrkenv_panel.csv",
    "denominator": "SUM13 (13-category sum, main denominator)",
    "unit": "country-year (2024 main sample)",
    "models": {
        "1": "Dirichlet-multinomial empirical Bayes, prior mean = count-weighted SUM13 aggregate, M by maximum marginal likelihood",
        "2": "flat Dirichlet prior sensitivity, alpha_k = M/13",
        "3": "DerSimonian-Laird random-effects pooled logit with Haldane 0.5 correction",
    },
    "by_year": {},
    "random_effects_2024": {},
}

for year in (2024, 2014):
    rec = {}
    for sev in ("FAT", "D_GE4"):
        d, N, shares = counts_block(year, sev)
        n = len(d)
        chk(f"{year} {sev} has countries", n > 0)
        # weighted aggregate p_k
        tot = N.sum(axis=1)
        W = float(tot.sum())
        p = N.sum(axis=0) / W
        ref = w02["by_year"][str(year)][sev]["weighted_sum13_denominator"]
        for j, c in enumerate(CATS):
            chk(f"{year} {sev} {c} aggregate equals v0.2",
                abs(float(p[j]) - ref[c]) < 1e-6, f"{p[j]} vs {ref[c]}")
        chk(f"{year} {sev} p sums to 1", abs(float(p.sum()) - 1) < 1e-9)

        M, ll, ibest, grid_ok = fit_M(N, p)
        chk(f"{year} {sev} M positive finite", math.isfinite(M) and M > 0)
        chk(f"{year} {sev} M agrees with grid optimum", grid_ok, f"M={M}")

        mean, lo, hi = posterior(N, p, M)
        # posterior mean convex between raw share and prior mean
        right_skew_cells = 0
        for j in range(len(CATS)):
            raw = shares[:, j]
            chk(f"{year} {sev} {CATS[j]} posterior mean bounded",
                bool(np.all(mean[:, j] >= np.minimum(raw, p[j]) - 1e-9) and
                     np.all(mean[:, j] <= np.maximum(raw, p[j]) + 1e-9)))
            chk(f"{year} {sev} {CATS[j]} CrI ordered",
                bool(np.all(lo[:, j] <= hi[:, j] + 1e-12)))
            # when the marginal Beta has alpha < 1 the density diverges at zero
            # and the mean can legitimately sit above the 97.5 percent quantile
            a_j = M * p[j]
            if a_j < 1.0:
                right_skew_cells += int(np.sum(mean[:, j] > hi[:, j] + 1e-12))
            else:
                chk(f"{year} {sev} {CATS[j]} CrI contains mean",
                    bool(np.all(lo[:, j] <= mean[:, j] + 1e-9) and np.all(mean[:, j] <= hi[:, j] + 1e-9)))
        chk(f"{year} {sev} posterior means sum to 1 per country",
            bool(np.all(np.abs(mean.sum(axis=1) - 1) < 1e-9)))

        # flat prior sensitivity
        Mf, llf, _, _ = fit_M(N, np.repeat(1.0 / len(CATS), len(CATS)))
        meanf, lof, hif = posterior(N, np.repeat(1.0 / len(CATS), len(CATS)), Mf)

        countries = {}
        for i, geo in enumerate(d["geo"].astype(str)):
            cblock = {"geo": geo, "N": int(tot[i]),
                      "small_flag": bool(tot[i] < 20),
                      "shares": {c: round(float(shares[i, j]), 6) for j, c in enumerate(CATS)},
                      "post_mean": {c: round(float(mean[i, j]), 6) for j, c in enumerate(CATS)},
                      "post_lo": {c: round(float(lo[i, j]), 6) for j, c in enumerate(CATS)},
                      "post_hi": {c: round(float(hi[i, j]), 6) for j, c in enumerate(CATS)},
                      "flat_post_mean": {c: round(float(meanf[i, j]), 6) for j, c in enumerate(CATS)},
                      "wilson": {}}
            for c in FOCUS:
                j = CATS.index(c)
                x = float(N[i, j])
                wlo, whi = wilson(x, float(tot[i]))
                cblock["wilson"][c] = [round(wlo, 6), round(whi, 6)]
            countries[geo] = cblock

        # shrinkage diagnostics
        small_idx = [i for i in range(n) if tot[i] < 20]
        shift = np.abs(mean - shares)
        max_shift = float(shift.max())
        small_max_shift = float(shift[small_idx].max()) if small_idx else 0.0
        # median of raw vs posterior mean per focus category
        med_cmp = {}
        for c in FOCUS:
            j = CATS.index(c)
            med_cmp[c] = {
                "weighted_aggregate": round(float(p[j]), 6),
                "median_raw": round(float(np.median(shares[:, j])), 6),
                "median_post_mean": round(float(np.median(mean[:, j])), 6),
                "median_flat_post_mean": round(float(np.median(meanf[:, j])), 6),
            }
        extreme = {}
        for c in FOCUS:
            j = CATS.index(c)
            zero_mask = N[:, j] == 0
            full_mask = N[:, j] == tot
            zeros = int(zero_mask.sum())
            full = int(full_mask.sum())
            extreme[c] = {
                "n_zero_count": zeros,
                "n_full_share": full,
                "post_mean_at_zero": [round(float(mean[i, j]), 6) for i in range(n) if zero_mask[i]][:8],
                "post_mean_at_full": [round(float(mean[i, j]), 6) for i in range(n) if full_mask[i]][:8],
            }

        rec[sev] = {
            "n": int(n),
            "M_hat": round(M, 4),
            "loglik": round(ll, 4),
            "M_flat_hat": round(Mf, 4),
            "right_skew_mean_above_q975_cells": right_skew_cells,
            "n_small_countries": int(len(small_idx)),
            "small_countries": [str(d["geo"].iloc[i]) for i in small_idx],
            "max_abs_shift_post_vs_raw": round(max_shift, 6),
            "small_country_max_abs_shift": round(small_max_shift, 6),
            "median_comparison": med_cmp,
            "extreme_cells": extreme,
            "countries": countries,
        }
    out["by_year"][str(year)] = rec

# Model 3: random-effects pooled logit for 2024 FAT and 2024 D_GE4 focus categories
for sev in ("FAT", "D_GE4"):
    suffix = "fat" if sev == "FAT" else "ge4"
    d = panel[(panel["year"] == 2024) & (panel["valid_" + suffix] == 1)].sort_values("geo")
    tot = d["sum13_" + suffix].astype(float).values
    for c in FOCUS:
        cl = CL.get(c, c.lower())
        x = d["n_" + cl + "_" + suffix].astype(float).values
        r = dl_logit(x, tot)
        ref_med = float(np.median(x / tot))
        r["unweighted_median_share"] = round(ref_med, 6)
        r["weighted_aggregate"] = round(float(x.sum() / tot.sum()), 6)
        chk(f"DL {sev} {c} pooled in [0,1]", 0 <= r["pooled_share"] <= 1 and r["ci_low"] <= r["pooled_share"] <= r["ci_high"])
        out["random_effects_2024"][sev + "|" + c] = r

out["checks_total"] = checks
out["checks_failed"] = fails
json.dump(out, open(BASE / "results_smallcount_v04.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

print("checks:", checks, "fails:", len(fails), fails[:5])
for year in (2024, 2014):
    for sev in ("FAT", "D_GE4"):
        r = out["by_year"][str(year)][sev]
        print(year, sev, "n=%d M=%.2f Mflat=%.2f small=%d maxshift=%.4f smallshift=%.4f" % (
            r["n"], r["M_hat"], r["M_flat_hat"], r["n_small_countries"],
            r["max_abs_shift_post_vs_raw"], r["small_country_max_abs_shift"]))
        for c in ("PUB", "CON", "IND"):
            m = r["median_comparison"][c]
            print("   ", c, "agg=%.4f medRaw=%.4f medPost=%.4f medFlat=%.4f ext0=%d extFull=%d" % (
                m["weighted_aggregate"], m["median_raw"], m["median_post_mean"], m["median_flat_post_mean"],
                r["extreme_cells"][c]["n_zero_count"], r["extreme_cells"][c]["n_full_share"]))
for k, r in out["random_effects_2024"].items():
    print("DL", k, "k=%d pooled=%.4f CI %.4f-%.4f tau2=%.3f I2=%.1f median=%.4f agg=%.4f" % (
        r["k"], r["pooled_share"], r["ci_low"], r["ci_high"], r["tau2"], r["I2"],
        r["unweighted_median_share"], r["weighted_aggregate"]))

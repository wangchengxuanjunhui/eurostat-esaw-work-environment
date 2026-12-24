# -*- coding: utf-8 -*-
"""v0.4 addendum (Gate B P1-B): repeated-observation modelling for the pooled
same-country-year FAT minus D_GE4 paired difference (hsw_ph3_02).

Offline: reads only wrkenv_panel.csv (341 country-years, 31 countries) and
results_stage2.json for cross-checks. No network.

Sample: same-country-year pairs with main_ge4 == 1 and main_fat == 1
(298 pairs in 29 countries), SUM13 denominator (src_* shares).

Models per category:
  A. OLS intercept with country cluster-robust SE (CR1, t with G-1 df)
  B. GEE Gaussian, exchangeable working correlation, cluster = country
  C. Linear mixed model, random intercept for country (profile REML,
     lambda = sigma_country^2 / sigma_residual^2), ICC
  D. OLS with year fixed effects and country cluster-robust SE, joint Wald test
  E. Pairs excluding break-flag pairs (flag_b_pair == 0)
  F. Country-mean Wilcoxon reference (already in results_stage2.json)
  G. Between-country and within-country variance decomposition of d
"""
import json
import warnings
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats, optimize

BASE = Path(__file__).resolve().parent
panel = pd.read_csv(BASE / "wrkenv_panel.csv")
stage2 = json.load(open(BASE / "results_stage2.json", encoding="utf-8"))
pooled_ref = stage2["diff_fat_minus_ge4"]["pooled"]

CATS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
COL = {"HOM_IN": "homin"}
SEED = 20261224

fails = []
checks = 0


def chk(name, cond, detail=""):
    global checks
    checks += 1
    if not cond:
        fails.append(name + " " + detail)
    return cond


def zci(beta, se):
    return [round(float(beta - 1.959963984540054 * se), 6),
            round(float(beta + 1.959963984540054 * se), 6)]


def q1q3_stage2(v):
    sv = sorted(v)
    n = len(sv)
    return sv[int(0.25 * (n - 1))], sv[int(0.75 * (n - 1))]


def profile_reml_lmm(d, geos):
    """Random-intercept LMM d_ij = mu + u_i + e_ij, REML, profile over
    lambda = sigma_u^2 / sigma_e^2 >= 0. Returns dict with mu, se, ci, p, icc."""
    dfg = pd.DataFrame({"d": d, "geo": geos}).groupby("geo")["d"]
    n_i = dfg.size().values.astype(float)
    ybar = dfg.mean().values
    ysum = dfg.sum().values
    ss = dfg.apply(lambda s: float(np.sum(s.values ** 2))).values
    N = float(n_i.sum())
    K = len(n_i)

    def neg2ll_reml(lam):
        lam = max(float(lam), 0.0)
        denom = 1.0 + n_i * lam
        w = n_i / denom
        sw = float(w.sum())
        q = float(np.sum(ss - (lam / denom) * ysum ** 2) - np.sum(w * ybar) ** 2 / sw)
        if q <= 0:
            return 1e300
        sigma2 = q / (N - 1.0)
        val = (N - 1.0) * np.log(sigma2) + float(np.sum(np.log(denom))) + np.log(sw) + (N - 1.0)
        return val

    # grid search then bounded scalar refinement on the profile
    grid = np.concatenate(([0.0], np.logspace(-8, 6, 280)))
    vals = np.array([neg2ll_reml(g) for g in grid])
    j = int(np.argmin(vals))
    lo = grid[max(j - 2, 0)]
    hi = grid[min(j + 2, len(grid) - 1)]
    if j == 0:
        lam_hat, f_hat = 0.0, float(vals[0])
    else:
        res = optimize.minimize_scalar(neg2ll_reml, bounds=(lo, hi), method="bounded",
                                       options={"xatol": 1e-12})
        lam_hat, f_hat = float(res.x), float(res.fun)
        if f_hat > vals[0] + 1e-12 or lam_hat < 1e-10:
            lam_hat, f_hat = 0.0, float(vals[0])

    lam = lam_hat
    denom = 1.0 + n_i * lam
    w = n_i / denom
    sw = float(w.sum())
    mu = float(np.sum(w * ybar) / sw)
    q = float(np.sum(ss - (lam / denom) * ysum ** 2) - np.sum(w * ybar) ** 2 / sw)
    sigma2 = q / (N - 1.0)
    se = float(np.sqrt(sigma2 / sw))
    z = mu / se if se > 0 else 0.0
    p = float(2.0 * (1.0 - stats.norm.cdf(abs(z))))
    icc = lam / (1.0 + lam)
    return {"beta": mu, "se": se, "ci95": zci(mu, se), "p": p,
            "lambda": lam, "var_country": lam * sigma2, "var_residual": sigma2,
            "icc": icc, "boundary_var_country_zero": bool(lam <= 1e-10),
            "neg2ll_reml": f_hat, "n_country_units": K}


pairs = panel[(panel["main_ge4"] == 1) & (panel["main_fat"] == 1)].copy()
chk("pairs_298", len(pairs) == 298, str(len(pairs)))
chk("countries_29", pairs["geo"].nunique() == 29, str(pairs["geo"].nunique()))
chk("stage2_ref_298", pooled_ref["n_pairs"] == 298 and pooled_ref["n_countries"] == 29)

out = {
    "source": "wrkenv_panel.csv",
    "denominator": "SUM13 (13-category sum, src_*), main denominator",
    "sample": "same-country-year pairs with main_ge4 == 1 and main_fat == 1",
    "n_pairs": int(len(pairs)),
    "n_countries": int(pairs["geo"].nunique()),
    "models": "A OLS cluster-robust CR1 (t, G-1 df), B GEE exchangeable Gaussian, "
              "C linear mixed model random intercept (profile REML, lambda grid plus bounded refinement), "
              "D year fixed effects OLS cluster-robust, E exclude flag_b_pair == 1, "
              "F country-mean Wilcoxon reference, G variance decomposition",
    "seed": SEED,
    "by_category": {},
}

for c in CATS:
    cl = COL.get(c, c.lower())
    d = (pairs["src_" + cl + "_fat"].astype(float) - pairs["src_" + cl + "_ge4"].astype(float)).values
    geos = pairs["geo"].astype(str).values
    years = pairs["year"].astype(int).values
    n = int(len(d))
    mean_d = float(np.mean(d))
    sd_d = float(np.std(d, ddof=1))
    med_d = float(np.median(d))
    q1, q3 = q1q3_stage2(list(d))

    # A. OLS cluster-robust
    ols = sm.OLS(d, np.ones(n)).fit(cov_type="cluster",
                                    cov_kwds={"groups": geos, "use_correction": True, "use_t": True})
    ols_b = float(ols.params[0]); ols_se = float(ols.bse[0])
    ols_ci = [round(float(x), 6) for x in ols.conf_int()[0]]
    ols_p = float(ols.pvalues[0])

    # B. GEE exchangeable
    df = pd.DataFrame({"d": d, "geo": geos, "year": years})
    gee = sm.GEE.from_formula("d ~ 1", groups="geo", data=df,
                              family=sm.families.Gaussian(),
                              cov_struct=sm.cov_struct.Exchangeable()).fit()
    gee_b = float(gee.params.iloc[0]); gee_se = float(gee.bse.iloc[0])
    gee_ci = [round(float(x), 6) for x in gee.conf_int().iloc[0]]
    gee_p = float(gee.pvalues.iloc[0])
    alpha = float(getattr(gee.cov_struct, "dep_params", np.nan))

    # C. Random-intercept LMM, profile REML
    lmm = profile_reml_lmm(d, geos)

    # cross-check against statsmodels MixedLM when the variance is interior
    sm_ml_beta = None
    if not lmm["boundary_var_country_zero"]:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            try:
                mls = smf.mixedlm("d ~ 1", df, groups=df["geo"]).fit(reml=True, method="bfgs")
                sm_ml_beta = float(mls.fe_params.iloc[0])
                chk(f"{c} profile REML beta matches statsmodels MixedLM",
                    abs(sm_ml_beta - lmm["beta"]) < 2e-3, f"{sm_ml_beta} vs {lmm['beta']}")
            except Exception:
                sm_ml_beta = None

    # D. Year fixed effects + cluster-robust SE
    X = pd.get_dummies(df["year"].astype(str), drop_first=True).astype(float)
    X.insert(0, "const", 1.0)
    r = sm.OLS(d, X.values).fit(cov_type="cluster", cov_kwds={"groups": geos, "use_correction": True})
    yidx = [i for i, nm in enumerate(X.columns) if nm != "const"]
    by = r.params[yidx]
    Vy = r.cov_params()[np.ix_(yidx, yidx)]
    wald = float(by @ np.linalg.inv(Vy) @ by)
    wald_p = float(1.0 - stats.chi2.cdf(wald, len(yidx)))
    year_fe_mean = float(r.params[0]) + float(np.mean(by))

    # E. exclude flag_b_pair == 1
    mask_b = (pairs["flag_b_pair"].values == 0)
    db, gb = d[mask_b], geos[mask_b]
    olsb = sm.OLS(db, np.ones(len(db))).fit(cov_type="cluster",
                                             cov_kwds={"groups": gb, "use_correction": True, "use_t": True})
    olsb_b = float(olsb.params[0]); olsb_se = float(olsb.bse[0])
    olsb_ci = [round(float(x), 6) for x in olsb.conf_int()[0]]
    olsb_p = float(olsb.pvalues[0])

    # F. country-mean reference and reconciliation with stage 2
    ref = pooled_ref[c]
    chk(f"{c} stage2 n_pairs", ref["n_pairs"] == n)
    chk(f"{c} stage2 median", abs(ref["median"] - med_d) < 1e-6, f"{ref['median']} vs {med_d}")
    chk(f"{c} stage2 q1", abs(ref["q1"] - q1) < 1e-6, f"{ref['q1']} vs {q1}")
    chk(f"{c} stage2 q3", abs(ref["q3"] - q3) < 1e-6, f"{ref['q3']} vs {q3}")
    chk(f"{c} stage2 n_pos", ref["n_pos"] == int((d > 1e-12).sum()))
    chk(f"{c} stage2 n_neg", ref["n_neg"] == int((d < -1e-12).sum()))

    # G. variance decomposition
    by_geo = pd.DataFrame({"d": d, "geo": geos}).groupby("geo")["d"]
    cm = by_geo.mean().values
    var_total = float(np.var(d, ddof=1))
    var_between_cm = float(np.var(cm, ddof=1))
    var_within = float(np.mean(by_geo.var(ddof=1).fillna(0.0).values))
    icc_var = 1.0 - (var_within / var_total) if var_total > 0 else float("nan")
    k = len(cm)

    out["by_category"][c] = {
        "n_pairs": n, "n_countries": k,
        "mean": round(mean_d, 6), "sd": round(sd_d, 6),
        "median": round(med_d, 6), "q1": round(q1, 6), "q3": round(q3, 6),
        "A_ols_cluster": {"beta": round(ols_b, 6), "se": round(ols_se, 6), "ci95": ols_ci, "p": ols_p},
        "B_gee_exchangeable": {"beta": round(gee_b, 6), "se": round(gee_se, 6), "ci95": gee_ci,
                               "p": gee_p, "working_corr_alpha": round(alpha, 6)},
        "C_mixedlm_re": {"beta": round(lmm["beta"], 6), "se": round(lmm["se"], 6),
                         "ci95": lmm["ci95"], "p": lmm["p"],
                         "var_country": round(lmm["var_country"], 6),
                         "var_residual": round(lmm["var_residual"], 6),
                         "icc": round(lmm["icc"], 6), "lambda": lmm["lambda"],
                         "boundary_var_country_zero": lmm["boundary_var_country_zero"],
                         "statsmodels_mixedlm_beta": (round(sm_ml_beta, 6) if sm_ml_beta is not None else None)},
        "D_year_fe_cluster": {"wald_chi2": round(wald, 4), "df": len(yidx), "p_joint": wald_p,
                              "reference_overall_mean": round(year_fe_mean, 6)},
        "E_exclude_b_cluster": {"n_pairs": int(mask_b.sum()), "n_countries": int(len(set(gb))),
                                "beta": round(olsb_b, 6), "se": round(olsb_se, 6),
                                "ci95": olsb_ci, "p": olsb_p},
        "F_country_mean_reference": {
            "n_country_units": ref["n_country_units"],
            "country_mean_median": ref["country_mean_median"],
            "country_mean_positive": ref["country_mean_positive"],
            "wilcoxon_p": ref["tests_on_country_means"]["wilcoxon"]["p_two_sided"],
            "permutation_p": ref["tests_on_country_means"]["permutation"]["p_two_sided"],
            "sign_test_p": ref["tests_on_country_means"]["sign_test"]["p_two_sided"],
            "q_wilcoxon_bh": ref["q_wilcoxon_bh"],
        },
        "G_variance_decomposition": {
            "var_total": round(var_total, 6),
            "var_between_country_mean": round(var_between_cm, 6),
            "mean_within_country_var": round(var_within, 6),
            "icc_from_variance_components": round(float(icc_var), 6),
        },
    }

    # internal reconciliation
    chk(f"{c} OLS beta equals mean", abs(ols_b - mean_d) < 1e-9)
    chk(f"{c} GEE beta near mean", abs(gee_b - mean_d) < 0.02, f"{gee_b} vs {mean_d}")
    chk(f"{c} LMM beta near mean", abs(lmm["beta"] - mean_d) < 0.02, f"{lmm['beta']} vs {mean_d}")
    chk(f"{c} cluster CI covers mean", ols_ci[0] < mean_d < ols_ci[1])
    chk(f"{c} exclude_b n", int(mask_b.sum()) == 264)
    chk(f"{c} icc in [0,1]", 0.0 <= lmm["icc"] <= 1.0, str(lmm["icc"]))
    chk(f"{c} reml variance positive", lmm["var_residual"] > 0)

# ---- independent cross-checks -------------------------------------------------
g = pd.DataFrame({"d": (pairs["src_pub_fat"].astype(float) - pairs["src_pub_ge4"].astype(float)).values,
                  "geo": pairs["geo"].values, "year": pairs["year"].values})
cm = g.groupby("geo")["d"]
indep = float(np.average(cm.mean().values, weights=cm.size().values))
chk("independent weighted country mean PUB",
    abs(indep - out["by_category"]["PUB"]["A_ols_cluster"]["beta"]) < 1e-6, str(indep))
v = out["by_category"]["PUB"]["G_variance_decomposition"]
chk("ICC in [0,1] PUB", 0.0 <= v["icc_from_variance_components"] <= 1.0, str(v["icc_from_variance_components"]))
ym = g.groupby("year")["d"]
indep_year = float(np.average(ym.mean().values, weights=ym.size().values))
chk("year means 11 years", len(ym.size()) == 11)
chk("count-weighted year means equal overall mean", abs(indep_year - float(g["d"].mean())) < 1e-9, str(indep_year))

out["checks_total"] = checks
out["checks_failed"] = fails
json.dump(out, open(BASE / "results_repeated_v05.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

print("checks:", checks, "fails:", len(fails), fails[:8])
print("%-7s %8s %8s %8s %-24s %-24s %-24s %6s %-24s %6s" % (
    "cat", "mean_pp", "median", "sd_pp", "OLScluster CI", "GEE CI", "LMM_RE CI", "ICC", "excl_b CI", "year_p"))
for c in CATS:
    x = out["by_category"][c]
    a = x["A_ols_cluster"]; b = x["B_gee_exchangeable"]; m = x["C_mixedlm_re"]; e = x["E_exclude_b_cluster"]; y = x["D_year_fe_cluster"]
    print("%-7s %8.2f %8.2f %8.2f %-24s %-24s %-24s %6.3f %-24s %6.3f" % (
        c, x["mean"] * 100, x["median"] * 100, x["sd"] * 100,
        "%.2f[%.2f,%.2f]p%.0e" % (a["beta"] * 100, a["ci95"][0] * 100, a["ci95"][1] * 100, a["p"]),
        "%.2f[%.2f,%.2f]" % (b["beta"] * 100, b["ci95"][0] * 100, b["ci95"][1] * 100),
        "%.2f[%.2f,%.2f]" % (m["beta"] * 100, m["ci95"][0] * 100, m["ci95"][1] * 100),
        m["icc"],
        "%.2f[%.2f,%.2f]" % (e["beta"] * 100, e["ci95"][0] * 100, e["ci95"][1] * 100),
        y["p_joint"]))

# -*- coding: utf-8 -*-
"""round-010 候选 1 阶段 2 分部门构成调整敏感性分析（回应 Gate B v0.6 P1 第 4 项）。

离线只读:
  - _cache/hsw_ph3_02_NR_nace_2014.json, _cache/hsw_ph3_02_NR_nace_2024.json（Eurostat API 只读缓存）
  - wrkenv_panel.csv（主样本、src_* 即 SUM13 份额、total_* 与 sum13_*）
  - results_stage2.json（对账锚点）
输出:
  - results_sector_adjust_v08.json
  - 分部门构成调整_v08.md
不改稿件、表、图件、台账与投稿锁。断言失败即退出。
"""
import csv
import json
import random
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache"
PANEL = HERE / "wrkenv_panel.csv"
S2RES = HERE / "results_stage2.json"
OUT_JSON = HERE / "results_sector_adjust_v08.json"

WRE = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT",
       "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
WCOL = {w: w.replace("_", "").lower() for w in WRE}
SECTIONS = list("ABCDEFGHIJKLMNOPQRSTU")
SECT_ALL = SECTIONS + ["UNK"]
BROAD6 = {
    "AGR": ["A"],
    "IND": ["B", "C", "D", "E"],
    "CON": ["F"],
    "TRADE": ["G", "H", "I"],
    "BUS": ["J", "K", "L", "M", "N"],
    "PUBLIC": ["O", "P", "Q", "R", "S", "T", "U"],
    "UNK": ["UNK"],
}
FOCUS = ["PUB", "CON", "IND"]
SEVS = ["D_GE4", "FAT"]
YEARS = ["2014", "2024"]
SEED = 20261224
B = 2000

chk = {"total": 0, "failed": 0, "items": []}


def need(cond, msg):
    chk["total"] += 1
    if not cond:
        chk["failed"] += 1
    chk["items"].append({"ok": bool(cond), "msg": msg})
    return cond


def unpack(d):
    ids, sizes = d["id"], d["size"]
    idx = {}
    for dim in ids:
        x = d["dimension"][dim]["category"]["index"]
        idx[dim] = x if isinstance(x, dict) else {k: i for i, k in enumerate(x)}
    rev = {dim: {v: k for k, v in idx[dim].items()} for dim in ids}
    strides, s = {}, 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    recs = {}
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
        recs[(rec["severity"], rec["wrkenv"], rec["nace_r2"], rec["geo"], rec["time"])] = float(v)
    return recs


def med(vals):
    return round(st.median(vals), 6) if vals else None


def spearman(a, b):
    def rank(xs):
        order = sorted(range(len(xs)), key=lambda i: xs[i])
        r = [0.0] * len(xs)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
                j += 1
            avg = (i + j) / 2 + 1
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r
    ra, rb = rank(a), rank(b)
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    da = sum((x - ma) ** 2 for x in ra) ** 0.5
    db = sum((y - mb) ** 2 for y in rb) ** 0.5
    return round(num / (da * db), 4) if da and db else None


def boot_med(vals, boot):
    meds = []
    for i in range(B):
        meds.append(st.median([vals[j] for j in boot[i]]))
    meds.sort()
    return [round(meds[int(0.025 * (B - 1))], 6), round(meds[int(0.975 * (B - 1))], 6)]


def make_boot(n):
    rng = random.Random(SEED)
    return [[rng.randrange(n) for _ in range(n)] for _ in range(B)]


def solve(A, b):
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        if abs(M[p][c]) < 1e-12:
            continue
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]
                for cc in range(c, n + 1):
                    M[r][cc] -= f * M[c][cc]
    return [M[i][n] / M[i][i] if abs(M[i][i]) > 1e-12 else 0.0 for i in range(n)]


def ols_center(y, X, w=None):
    m = len(X[0])
    w = w or [1.0] * len(y)
    sw = sum(w)
    ybar = sum(wi * yi for wi, yi in zip(w, y)) / sw
    A = [[sum(w[k] * X[k][i] * X[k][j] for k in range(len(y))) for j in range(m)] for i in range(m)]
    b = [sum(w[k] * X[k][i] * (y[k] - ybar) for k in range(len(y))) for i in range(m)]
    beta = solve(A, b)
    return ybar, beta


def main():
    panel = list(csv.DictReader(open(PANEL, encoding="utf-8-sig")))
    res = json.load(open(S2RES, encoding="utf-8"))
    prow = {(r["geo"], r["year"]): r for r in panel}

    recs = {}
    for y in YEARS:
        d = json.loads((CACHE / f"hsw_ph3_02_NR_nace_{y}.json").read_text(encoding="utf-8"))
        recs[y] = unpack(d)

    out = {
        "generated": "2026-12-24",
        "script": "analyze_sector_adjust_v08.py",
        "dataset": "hsw_ph3_02 (NACE Rev.2 1-digit sections A-U plus UNK, unit NR, sex T, age TOTAL)",
        "cache": ["_cache/hsw_ph3_02_NR_nace_2014.json", "_cache/hsw_ph3_02_NR_nace_2024.json"],
        "data_updated": "2026-10-21",
        "seed": SEED, "bootstrap_B": B,
        "broad7": BROAD6,
        "coverage": {}, "sector_mix": {}, "composition": {},
        "paired_diff": {}, "regression_sensitivity": {}, "backcalc": {},
    }

    flag = {"D_GE4": "main_ge4", "FAT": "main_fat"}
    tag = {"D_GE4": "ge4", "FAT": "fat"}

    # ---- sample definition, sector-mix (wrkenv TOTAL by sector), pooled profiles ----
    adj = {}
    for y in YEARS:
        for sev in SEVS:
            fk = flag[sev]
            sample = sorted(r["geo"] for r in panel if r["year"] == y and r[fk] == "1")
            need(len(sample) == res["sample_flow"]["by_year"][y][f"valid_{tag[sev]}"],
                 f"{y} {sev}: sample size matches stage2 valid ({len(sample)})")
            rc = recs[y]
            cov, mix = [], {}
            sec_pool13 = {s: 0.0 for s in SECT_ALL}
            sec_pool_w = {s: {w: 0.0 for w in WRE} for s in SECT_ALL}
            for g in sample:
                tot = float(prow[(g, y)][f"total_{tag[sev]}"])
                wc = {s: rc.get((sev, "TOTAL", s, g, y), 0.0) for s in SECT_ALL}
                ssum = sum(wc.values())
                cov.append(ssum / tot if tot > 0 else None)
                need(ssum > 0, f"{y} {sev} {g}: sector total > 0")
                mix[g] = {s: v / ssum for s, v in wc.items()} if ssum > 0 else None
                for s in SECT_ALL:
                    for w in WRE:
                        v = rc.get((sev, w, s, g, y), 0.0)
                        sec_pool_w[s][w] += v
                        sec_pool13[s] += v
            cov_ok = [c for c in cov if c is not None]
            need(min(cov_ok) > 0.95, f"{y} {sev}: min sector-total coverage > 0.95 ({min(cov_ok):.4f})")
            need(st.median(cov_ok) > 0.99, f"{y} {sev}: median sector-total coverage > 0.99 ({st.median(cov_ok):.4f})")
            out["coverage"][f"{y}_{sev}"] = {
                "n": len(sample),
                "basis": "sum of wrkenv TOTAL by NACE section A-U plus UNK divided by panel total",
                "median": round(st.median(cov_ok), 4),
                "min": round(min(cov_ok), 4),
                "max": round(max(cov_ok), 4),
                "below_0_95": [sample[i] for i, c in enumerate(cov) if c is not None and c < 0.95],
            }
            # sector mix medians (broad7)
            out["sector_mix"][f"{y}_{sev}"] = {}
            for b, ss in BROAD6.items():
                vals = [sum(mix[g][s] for s in ss) for g in sample if mix[g]]
                need(len(vals) == len(sample), f"{y} {sev} {b}: mix present for all countries")
                sv = sorted(vals)
                out["sector_mix"][f"{y}_{sev}"][b] = {
                    "median": round(st.median(vals), 6),
                    "q1": round(sv[int(0.25 * (len(sv) - 1))], 6),
                    "q3": round(sv[int(0.75 * (len(sv) - 1))], 6),
                }
            # pooled within-sector workenv profile p(w|s); drop sectors with no classified counts
            retained = [s for s in SECT_ALL if sec_pool13[s] > 0]
            dropped = [s for s in SECT_ALL if s not in retained]
            for s in dropped:
                share_drop = max(mix[g][s] for g in sample if mix[g])
                need(share_drop < 0.01, f"{y} {sev} sector {s}: dropped share <= 0.01 ({share_drop:.4f})")
            pw_s = {}
            for s in retained:
                den = sec_pool13[s]
                pw_s[s] = {w: sec_pool_w[s][w] / den for w in WRE}
                need(abs(sum(pw_s[s].values()) - 1.0) < 1e-9, f"{y} {sev} sector {s}: p(w|s) sums to 1")
            # pooled reference share r(w)
            num = {w: sum(sec_pool_w[s][w] for s in retained) for w in WRE}
            den = sum(num.values())
            r = {w: num[w] / den for w in WRE}
            rows = {}
            for g in sample:
                o = {w: float(prow[(g, y)][f"src_{WCOL[w]}_{tag[sev]}"]) for w in WRE}
                need(abs(sum(o.values()) - 1.0) < 1e-4, f"{y} {sev} {g}: src shares sum to 1 ({sum(o.values()):.5f})")
                wsum = sum(mix[g][s] for s in retained)
                need(wsum > 0.99, f"{y} {sev} {g}: retained sector weights sum > 0.99 ({wsum:.6f})")
                e = {w: 0.0 for w in WRE}
                for s in retained:
                    wt = mix[g][s] / wsum
                    for w in WRE:
                        e[w] += wt * pw_s[s][w]
                need(abs(sum(e.values()) - 1.0) < 1e-9, f"{y} {sev} {g}: expected shares sum to 1")
                a = {w: o[w] + r[w] - e[w] for w in WRE}
                rows[g] = {
                    "obs": {w: round(o[w], 6) for w in WRE},
                    "exp": {w: round(e[w], 6) for w in WRE},
                    "adj": {w: round(a[w], 6) for w in WRE},
                    "composition_shift": {w: round(e[w] - r[w], 6) for w in WRE},
                }
            adj[(y, sev)] = {"rows": rows, "r": r}
            comp = res[f"composition_{y}"]["SUM13"][sev]
            for w in FOCUS:
                m_o = med([rows[g]["obs"][w] for g in sample])
                need(abs(m_o - comp[w]["median"]) < 2e-4,
                     f"{y} {sev} {w}: observed median {m_o} equals stage2 median {comp[w]['median']}")
            out["composition"][f"{y}_{sev}"] = {
                "n": len(sample),
                "pooled_reference": {w: round(r[w], 6) for w in FOCUS + ["AGR", "SERV", "HLTH"]},
                "focus": {
                    w: {
                        "obs_median": med([rows[g]["obs"][w] for g in sample]),
                        "exp_from_sector_mix_median": med([rows[g]["exp"][w] for g in sample]),
                        "adj_median": med([rows[g]["adj"][w] for g in sample]),
                        "median_shift_adj_minus_obs": round(
                            med([rows[g]["adj"][w] for g in sample])
                            - med([rows[g]["obs"][w] for g in sample]), 6),
                        "median_abs_country_shift": med([abs(rows[g]["adj"][w] - rows[g]["obs"][w])
                                                         for g in sample]),
                        "max_abs_country_shift": round(max(abs(rows[g]["adj"][w] - rows[g]["obs"][w])
                                                           for g in sample), 6),
                        "max_abs_country": max(sample, key=lambda g: abs(rows[g]["adj"][w] - rows[g]["obs"][w])),
                        "median_abs_composition_shift": med([abs(rows[g]["composition_shift"][w])
                                                             for g in sample]),
                        "spearman_obs_adj": spearman([rows[g]["obs"][w] for g in sample],
                                                     [rows[g]["adj"][w] for g in sample]),
                        "top3_obs": sorted(sample, key=lambda g: -rows[g]["obs"][w])[:3],
                        "top3_adj": sorted(sample, key=lambda g: -rows[g]["adj"][w])[:3],
                    } for w in FOCUS
                },
            }

    # ---- paired difference FAT - D_GE4 before and after adjustment ----
    for y in YEARS:
        sample = sorted(r["geo"] for r in panel
                        if r["year"] == y and r["main_fat"] == "1" and r["main_ge4"] == "1")
        need(len(sample) == (28 if y == "2024" else 26), f"{y}: paired sample size ({len(sample)})")
        boot = make_boot(len(sample))
        od, oa = {}, {}
        for w in FOCUS:
            obs_d = [adj[(y, "FAT")]["rows"][g]["obs"][w] - adj[(y, "D_GE4")]["rows"][g]["obs"][w]
                     for g in sample]
            adj_d = [adj[(y, "FAT")]["rows"][g]["adj"][w] - adj[(y, "D_GE4")]["rows"][g]["adj"][w]
                     for g in sample]
            ref_obs = res["diff_fat_minus_ge4"][y][w]["median"]
            need(abs(med(obs_d) - ref_obs) < 3e-4,
                 f"{y} {w}: unadjusted paired median {med(obs_d)} equals stage2 {ref_obs}")
            od[w] = {"median": med(obs_d), "ci95": boot_med(obs_d, boot),
                     "n_pos": sum(1 for x in obs_d if x > 0), "n_neg": sum(1 for x in obs_d if x < 0),
                     "n": len(obs_d)}
            oa[w] = {"median": med(adj_d), "ci95": boot_med(adj_d, boot),
                     "n_pos": sum(1 for x in adj_d if x > 0), "n_neg": sum(1 for x in adj_d if x < 0),
                     "n": len(adj_d),
                     "n_same_sign_as_unadj": sum(1 for a, b in zip(obs_d, adj_d)
                                                 if (a > 0 and b > 0) or (a < 0 and b < 0))}
            need(oa[w]["ci95"][0] <= oa[w]["median"] <= oa[w]["ci95"][1],
                 f"{y} {w}: adjusted median inside its bootstrap CI")
        out["paired_diff"][y] = {
            "n": len(sample),
            "unadjusted": od, "adjusted": oa,
            "median_shift_pp": {w: round(oa[w]["median"] - od[w]["median"], 6) for w in FOCUS},
        }

    # ---- regression sensitivity: OLS / count-weighted WLS of country share on broad7 mix ----
    for y in YEARS:
        for sev in SEVS:
            fk = flag[sev]
            sample = sorted(r["geo"] for r in panel if r["year"] == y and r[fk] == "1")
            rc = recs[y]
            mix = {}
            for g in sample:
                wc = {s: rc.get((sev, "TOTAL", s, g, y), 0.0) for s in SECT_ALL}
                tot = sum(wc.values())
                mix[g] = {b: sum(wc[s] for s in ss) / tot for b, ss in BROAD6.items()}
            keys = list(BROAD6)
            mean_mix = {b: sum(mix[g][b] for g in sample) / len(sample) for b in keys}
            X = [[mix[g][b] - mean_mix[b] for b in keys] for g in sample]
            for w in FOCUS:
                yv = [float(prow[(g, y)][f"src_{WCOL[w]}_{tag[sev]}"]) for g in sample]
                wts = [float(prow[(g, y)][f"sum13_{tag[sev]}"]) for g in sample]
                ybar, beta = ols_center(yv, X)
                adj_u = [yv[i] - sum(beta[j] * X[i][j] for j in range(len(keys))) for i in range(len(sample))]
                ybar_w, beta_w = ols_center(yv, X, wts)
                adj_w = [yv[i] - sum(beta_w[j] * X[i][j] for j in range(len(keys))) for i in range(len(sample))]
                out["regression_sensitivity"].setdefault(f"{y}_{sev}", {})[w] = {
                    "obs_median": med(yv),
                    "ols_adj_median": med(adj_u),
                    "wls_count_adj_median": med(adj_w),
                    "ols_adj_median_shift": round(med(adj_u) - med(yv), 6),
                    "wls_adj_median_shift": round(med(adj_w) - med(yv), 6),
                }

    out["assertions"] = {"total": chk["total"], "failed": chk["failed"],
                         "items": [x for x in chk["items"] if x["msg"] != "placeholder"]}
    out["assertions"]["total"] -= sum(1 for x in chk["items"] if x["msg"] == "placeholder")
    out["assertions"]["failed"] -= sum(1 for x in chk["items"] if x["msg"] == "placeholder" and not x["ok"])
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("assertions", out["assertions"]["total"], "failed", out["assertions"]["failed"])
    if out["assertions"]["failed"]:
        for it in out["assertions"]["items"]:
            if not it["ok"]:
                print("FAIL:", it["msg"])
        raise SystemExit(1)
    for k in [f"{y}_{s}" for y in YEARS for s in SEVS]:
        c = out["composition"][k]["focus"]
        print(k, {w: (round(c[w]["obs_median"] * 100, 2), round(c[w]["adj_median"] * 100, 2),
                      round(c[w]["median_shift_adj_minus_obs"] * 100, 2)) for w in FOCUS})
        print("   spearman", {w: c[w]["spearman_obs_adj"] for w in FOCUS},
              "top3", {w: (c[w]["top3_obs"], c[w]["top3_adj"]) for w in FOCUS})
    for y in YEARS:
        p = out["paired_diff"][y]
        print(y, "paired unadj", {w: round(p["unadjusted"][w]["median"] * 100, 2) for w in FOCUS},
              "adj", {w: round(p["adjusted"][w]["median"] * 100, 2) for w in FOCUS},
              "ci", {w: (round(p["adjusted"][w]["ci95"][0] * 100, 2),
                        round(p["adjusted"][w]["ci95"][1] * 100, 2)) for w in FOCUS},
              "same_sign", {w: p["adjusted"][w]["n_same_sign_as_unadj"] for w in FOCUS})
    for k in out["coverage"]:
        print("cov", k, out["coverage"][k]["min"], out["coverage"][k]["median"])
    print("mix 2024 FAT", out["sector_mix"]["2024_FAT"])
    print("mix 2024 D_GE4", out["sector_mix"]["2024_D_GE4"])
    print("reg 2024 FAT", out["regression_sensitivity"]["2024_FAT"])


if __name__ == "__main__":
    main()

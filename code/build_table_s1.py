# -*- coding: utf-8 -*-
"""round-010 候选 1（Eurostat ESAW 作业环境 hsw_ph3_02）补充表 Table S1 全量国年表。

对应 Gate B 对抗自审 P0.1：导出 2024 与全部国年的国家层面份额、计数、NINFO 份额与覆盖率。
行 = 341 个国年（31 国 x 2014-2024），列 = 身份 4 列 + D_GE4 块 + FAT 块。

离线只读 wrkenv_panel.csv 与 results_stage2.json（仅用于断言核对），不联网。
输出 Table_S1_country_year_full.csv 与 Table_S1_build_check.json。
不改稿件、阶段 2 原结果、台账与投稿锁。
"""
import csv
import hashlib
import json
import statistics as st
from pathlib import Path

import analysis as A

HERE = Path(__file__).resolve().parent
PANEL = HERE / "wrkenv_panel.csv"
RES = HERE / "results_stage2.json"
OUT_CSV = HERE / "Table_S1_country_year_full.csv"
OUT_JSON = HERE / "Table_S1_build_check.json"

Z = 1.959963984540054
CATS = A.CATS
SHORT = A.SHORT
TAG = A.TAG


def wilson(x, n, z=Z):
    if n <= 0:
        return None
    p = x / n
    den = 1.0 + z * z / n
    centre = (p + z * z / (2.0 * n)) / den
    half = z * ((p * (1.0 - p) / n + z * z / (4.0 * n * n)) ** 0.5) / den
    return [max(0.0, centre - half), min(1.0, centre + half)]


def fmt_num(v):
    if v is None:
        return ""
    if isinstance(v, float):
        if v != v:  # NaN
            return ""
        if v == int(v):
            return str(int(v))
        return format(v, ".10g")
    return str(v)


def r6(x):
    return None if x is None else round(x, 6)


def build():
    tests = []

    def chk(name, got, expected):
        ok = got == expected
        tests.append({"assert": name, "ok": bool(ok), "got": got, "expected": expected})

    rows = A.load_panel()
    res = json.loads(RES.read_text(encoding="utf-8"))

    # ---- column layout -------------------------------------------------
    ge4_block = ["valid_ge4", "main_ge4", "clean_ge4", "flag_b_ge4", "flag_u_ge4", "flag_e_ge4",
                 "total_ge4", "sum13_ge4", "ninfo_ge4", "cov_ge4", "ninfo_share_ge4",
                 "resid_ge4", "resid_share_ge4"]
    ge4_block += ["n_%s_ge4" % SHORT[c] for c in CATS]
    ge4_block += ["s13_%s_ge4" % SHORT[c] for c in CATS]
    ge4_block += ["wlo_%s_ge4" % SHORT[c] for c in CATS]
    ge4_block += ["whi_%s_ge4" % SHORT[c] for c in CATS]
    ge4_block += ["stot_%s_ge4" % SHORT[c] for c in CATS]
    fat_block = ["valid_fat", "main_fat", "clean_fat", "fat_ge20", "fat_ge10",
                 "flag_b_fat", "flag_u_fat", "flag_e_fat",
                 "total_fat", "sum13_fat", "ninfo_fat", "cov_fat", "ninfo_share_fat",
                 "resid_fat", "resid_share_fat"]
    fat_block += ["n_%s_fat" % SHORT[c] for c in CATS]
    fat_block += ["s13_%s_fat" % SHORT[c] for c in CATS]
    fat_block += ["wlo_%s_fat" % SHORT[c] for c in CATS]
    fat_block += ["whi_%s_fat" % SHORT[c] for c in CATS]
    fat_block += ["stot_%s_fat" % SHORT[c] for c in CATS]
    header = ["geo", "year", "flag_b_pair", "complete_pair"] + ge4_block + fat_block
    assert len(header) == len(set(header)), "duplicate header"

    # ---- assemble -------------------------------------------------------
    out_rows = []
    nan_share_invalid = 0
    for r in rows:
        rec = {"geo": r["geo"], "year": r["year"], "flag_b_pair": r["flag_b_pair"],
               "complete_pair": r["complete_pair"]}
        for sev, tag in (("D_GE4", "ge4"), ("FAT", "fat")):
            valid = r["valid_" + tag]
            for k in ("valid", "main", "clean", "flag_b", "flag_u", "flag_e"):
                rec["%s_%s" % (k, tag)] = r["%s_%s" % (k, tag)] if ("%s_%s" % (k, tag)) in r else 0
            if tag == "fat":
                rec["fat_ge20"] = r["fat_ge20"]
                rec["fat_ge10"] = r["fat_ge10"]
            for k in ("total", "sum13", "ninfo", "resid"):
                v = r.get("%s_%s" % (k, tag))
                rec["%s_%s" % (k, tag)] = None if v is None else (int(v) if float(v).is_integer() else v)
            for k in ("cov", "ninfo_share", "resid_share"):
                rec["%s_%s" % (k, tag)] = r.get("%s_%s" % (k, tag))
            for c in CATS:
                sh = SHORT[c]
                n = r["n_%s_%s" % (sh, tag)]
                rec["n_%s_%s" % (sh, tag)] = None if n is None else (int(n) if float(n).is_integer() else n)
                if valid == 1 and n is not None:
                    den = r["sum13_" + tag]
                    share = n / den
                    w = wilson(n, den)
                    rec["s13_%s_%s" % (sh, tag)] = r6(share)
                    rec["wlo_%s_%s" % (sh, tag)] = r6(w[0])
                    rec["whi_%s_%s" % (sh, tag)] = r6(w[1])
                    rec["stot_%s_%s" % (sh, tag)] = r6(n / r["total_" + tag])
                else:
                    for k in ("s13", "wlo", "whi", "stot"):
                        rec["%s_%s_%s" % (k, sh, tag)] = None
            if valid != 1:
                nan_share_invalid += 1
        out_rows.append(rec)

    # ---- write csv ------------------------------------------------------
    with OUT_CSV.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for rec in out_rows:
            w.writerow([rec[h] if h == "geo" else fmt_num(rec[h]) for h in header])

    # ---- assertions on written CSV -------------------------------------
    with OUT_CSV.open(encoding="utf-8-sig", newline="") as f:
        rd = list(csv.DictReader(f))
    chk("csv_rows", len(rd), 341)
    chk("csv_cols", len(rd[0].keys()), len(header))
    chk("csv_countries", len({x["geo"] for x in rd}), 31)
    chk("csv_years", len({x["year"] for x in rd}), 11)
    chk("csv_first", (rd[0]["geo"], rd[0]["year"]), ("AT", "2014"))
    chk("csv_last", (rd[-1]["geo"], rd[-1]["year"]), ("UK", "2024"))

    def col(x, name):
        v = x[name]
        return None if v == "" else float(v)

    chk("valid_ge4", sum(int(x["valid_ge4"]) for x in rd), 298)
    chk("valid_fat", sum(int(x["valid_fat"]) for x in rd), 298)
    chk("main_eq_valid",
        all(int(x["main_ge4"]) == int(x["valid_ge4"]) and int(x["main_fat"]) == int(x["valid_fat"]) for x in rd),
        True)
    y24 = [x for x in rd if x["year"] == "2024"]
    y14 = [x for x in rd if x["year"] == "2014"]
    chk("y2024_counts",
        [sum(int(x[k]) for x in y24) for k in ("main_ge4", "main_fat", "clean_ge4", "clean_fat", "complete_pair", "fat_ge20")],
        [28, 28, 25, 17, 15, 22])
    chk("y2014_counts",
        [sum(int(x[k]) for x in y14) for k in ("main_ge4", "main_fat", "clean_ge4", "clean_fat", "complete_pair", "fat_ge20")],
        [26, 26, 23, 17, 17, 22])
    chk("flag_b_pair_sum", sum(int(x["flag_b_pair"]) for x in rd), 36)
    chk("flag_b_pair_2020", sum(int(x["flag_b_pair"]) for x in rd if x["year"] == "2020"), 29)
    chk("flag_b_ge4_sum", sum(int(x["flag_b_ge4"]) for x in rd), 35)
    chk("flag_b_fat_sum", sum(int(x["flag_b_fat"]) for x in rd), 36)

    # completeness extremes / unk lists
    chk("unk_gt20_ge4_2024", sorted(x["geo"] for x in y24 if int(x["valid_ge4"]) == 1 and col(x, "ninfo_share_ge4") > 0.20),
        res["unk_gt20"]["ge4"])
    chk("unk_gt20_fat_2024", sorted(x["geo"] for x in y24 if int(x["valid_fat"]) == 1 and col(x, "ninfo_share_fat") > 0.20),
        res["unk_gt20"]["fat"])
    fat24 = [x for x in y24 if int(x["valid_fat"]) == 1]
    fat14 = [x for x in y14 if int(x["valid_fat"]) == 1]
    chk("fat_lt20_2024", sum(1 for x in fat24 if int(x["total_fat"]) < 20), 6)
    chk("fat_lt10_2024", sum(1 for x in fat24 if int(x["total_fat"]) < 10), 4)
    chk("fat_total_median_2024", st.median([int(x["total_fat"]) for x in fat24]), res["fat_2024_counts"]["median"])
    chk("fat_total_median_2014", st.median([int(x["total_fat"]) for x in fat14]), res["fat_2014_counts"]["median"])
    chk("fat_lt20_2014", sum(1 for x in fat14 if int(x["total_fat"]) < 20), res["fat_2014_counts"]["lt20"])

    max_sum_dev = 0.0
    max_share_dev = 0.0
    n_wilson = 0
    bad_wilson = 0
    blank_invalid = 0
    for x in rd:
        for sev, tag in (("D_GE4", "ge4"), ("FAT", "fat")):
            valid = int(x["valid_" + tag])
            shares = [col(x, "s13_%s_%s" % (SHORT[c], tag)) for c in CATS]
            if valid == 1:
                max_sum_dev = max(max_sum_dev, abs(sum(shares) - 1.0))
                sum13 = float(x["sum13_" + tag])
                for c in CATS:
                    sh = SHORT[c]
                    s = col(x, "s13_%s_%s" % (sh, tag))
                    n = float(x["n_%s_%s" % (sh, tag)])
                    lo = col(x, "wlo_%s_%s" % (sh, tag))
                    hi = col(x, "whi_%s_%s" % (sh, tag))
                    max_share_dev = max(max_share_dev, abs(s - round(n / sum13, 6)))
                    n_wilson += 1
                    if not (0.0 <= lo <= s <= hi <= 1.0):
                        bad_wilson += 1
            else:
                if any(v is not None for v in shares):
                    blank_invalid += 1
    chk("share_sum_dev_lt_5e-6", max_sum_dev < 5e-6, True)
    chk("share_equals_n_over_sum13", max_share_dev, 0.0)
    chk("wilson_ordered_count", bad_wilson, 0)
    chk("wilson_computed_cells", n_wilson, 298 * 13 * 2)
    chk("invalid_rows_blank_shares", blank_invalid, 0)

    # compare SUM13 shares to panel src_* and TOTAL shares to panel share_*
    panel_src = {}
    panel_share = {}
    for r in rows:
        for sev, tag in (("D_GE4", "ge4"), ("FAT", "fat")):
            for c in CATS:
                panel_src[(r["geo"], str(r["year"]), tag, c)] = r["src_%s_%s" % (SHORT[c], tag)]
                panel_share[(r["geo"], str(r["year"]), tag, c)] = r["share_%s_%s" % (SHORT[c], tag)]
    max_src_dev = 0.0
    max_stot_dev = 0.0
    for x in rd:
        for sev, tag in (("D_GE4", "ge4"), ("FAT", "fat")):
            if int(x["valid_" + tag]) != 1:
                continue
            for c in CATS:
                sh = SHORT[c]
                s = col(x, "s13_%s_%s" % (sh, tag))
                t = col(x, "stot_%s_%s" % (sh, tag))
                max_src_dev = max(max_src_dev, abs(s - panel_src[(x["geo"], x["year"], tag, c)]))
                max_stot_dev = max(max_stot_dev, abs(t - panel_share[(x["geo"], x["year"], tag, c)]))
    chk("share_matches_panel_src", max_src_dev < 1e-9, True)
    chk("stot_matches_panel_share", max_stot_dev < 1e-9, True)

    # compare 2024 FAT Wilson for PUB / CON / IND with results_stage2.json sensitivity.wilson_2024
    by_key = {(x["geo"], x["year"]): x for x in rd}
    wsum_bad = 0
    wsum_n = 0
    for c in ("PUB", "CON", "IND"):
        for ww in res["sensitivity"]["wilson_2024"][c]["countries"]:
            x = by_key[(ww["geo"], "2024")]
            wsum_n += 1
            if not (int(x["n_%s_fat" % SHORT[c]]) == ww["x"] and int(x["sum13_fat"]) == ww["n"]
                    and col(x, "s13_%s_fat" % SHORT[c]) == ww["share"]
                    and col(x, "wlo_%s_fat" % SHORT[c]) == ww["lo"]
                    and col(x, "whi_%s_fat" % SHORT[c]) == ww["hi"]):
                wsum_bad += 1
    chk("wilson_2024_match", wsum_bad, 0)
    chk("wilson_2024_checked", wsum_n, 84)

    # medians computed from written CSV vs results JSON
    def med_from_csv(rs, sev, c):
        tag = TAG[sev]
        vals = [col(x, "s13_%s_%s" % (SHORT[c], tag)) for x in rs if int(x["main_" + tag]) == 1]
        return round(st.median(vals), 6) if vals else None

    med_bad = 0
    for sev in ("D_GE4", "FAT"):
        for c in CATS:
            a = med_from_csv(y24, sev, c)
            b = res["composition_2024"]["SUM13"][sev][c]["median"]
            if a != b:
                med_bad += 1
    chk("median_2024_match", med_bad, 0)
    med_pool_bad = 0
    for sev in ("D_GE4", "FAT"):
        for c in CATS:
            vals = [col(x, "s13_%s_%s" % (SHORT[c], TAG[sev])) for x in rd if int(x["main_%s" % TAG[sev]]) == 1]
            a = round(st.median(vals), 6)
            b = res["composition_pooled"][sev][c]["median"]
            if a != b:
                med_pool_bad += 1
    chk("median_pooled_match", med_pool_bad, 0)

    # spot checks quoted in manuscript v0.1
    lt = by_key[("LT", "2024")]
    chk("LT2024_ge4_IND_max", (col(lt, "s13_ind_ge4"), res["composition_2024"]["SUM13"]["D_GE4"]["IND"]["max_geo"]),
        (res["composition_2024"]["SUM13"]["D_GE4"]["IND"]["max"], "LT"))
    it = by_key[("IT", "2024")]
    chk("IT2024_fat_PUB_max", (col(it, "s13_pub_fat"), res["composition_2024"]["SUM13"]["FAT"]["PUB"]["max"]),
        (res["composition_2024"]["SUM13"]["FAT"]["PUB"]["max"], res["composition_2024"]["SUM13"]["FAT"]["PUB"]["max"]))
    dk = by_key[("DK", "2024")]
    chk("DK2024_fat_ninfo_share", col(dk, "ninfo_share_fat") > 0.20, True)
    no = by_key[("NO", "2024")]
    chk("NO2024_cov_ge4", col(no, "cov_ge4"), res["completeness_2024"]["D_GE4"]["cov"]["min"])
    be = by_key[("BE", "2024")]
    chk("BE2024_valid", (be["valid_ge4"], be["s13_ind_ge4"]), ("0", ""))
    uk = by_key[("UK", "2024")]
    chk("UK2024_valid", (uk["valid_ge4"], uk["valid_fat"]), ("0", "0"))

    failed = [t for t in tests if not t["ok"]]
    sha = hashlib.sha256(OUT_CSV.read_bytes()).hexdigest()
    report = {
        "generated": "2026-12-24",
        "source": "wrkenv_panel.csv (阶段 2 面板, 341 行)",
        "output": OUT_CSV.name,
        "rows": len(rd),
        "columns": len(header),
        "sha256": sha,
        "denominator": "SUM13 = sum of 13 work-environment categories; stot_* = n_c / official TOTAL",
        "wilson": "95% score interval, z=1.959963984540054, x = n_c, n = sum13",
        "units": "shares and Wilson limits are fractions 0-1 rounded to 6 decimals; multiply by 100 for %",
        "column_blocks": {
            "identity": ["geo", "year", "flag_b_pair", "complete_pair"],
            "ge4_block": ge4_block,
            "fat_block": fat_block,
        },
        "assertions_total": len(tests),
        "assertions_failed": len(failed),
        "tests": tests,
    }
    OUT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print("rows=%d cols=%d assertions=%d failed=%d sha256=%s" % (len(rd), len(header), len(tests), len(failed), sha[:16]))
    for t in failed:
        print("FAIL:", t)
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(build())

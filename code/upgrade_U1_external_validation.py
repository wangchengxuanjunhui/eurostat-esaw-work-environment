# -*- coding: utf-8 -*-
"""退稿处理车道 R-03 · 内容升级 U1：外部基准与独立验证（JOSE 改投）。

只读输入（不联网、不改原始数据与既有稿件）：
  1) 阶段1 冻结缓存 hsw_ph3_02_NR_all.json（Eurostat API 2026-12-24 提取，31 国 2014-2024）
  2) _src/round010_wrkenv/u1_eu27_2023_sectors_hsw_ph3_02.json
     （Eurostat API 2026-12-30 提取：EU27_2020 2023，NACE A/C/F/G/H，全部 wrkenv）
  3) _src/round010_wrkenv/u1_eu27_totals_hsw_mi08.json
     （Eurostat API 2026-12-30 提取：hsw_mi08 EU27_2020 2023-2024，D_GE4/FAT 总数）
  4) 阶段2 冻结结果 results_benchmark_eu27_2024_v027.json（2024 EU27 同提取同分母基准）
  5) 外部官方发布值：Eurostat 新闻稿《25% of fatal work accidents happened in public areas》
     （2025-12-02，https://ec.europa.eu/eurostat/web/products-eurostat-news/-/ddn-20251202-1，
     2026-12-30 直读，数据来源 hsw_ph3_02，2023 年数据）

外部对照口径：
  - 官方新闻稿的份额以官方上报总数 TOTAL 为分母（D 类 2.82 million，FAT 3,298）。
  - 已发表值按 2025-12-02 版次转录；当前数据集 updated 2026-10-21，2023 年 FAT 计数有修订，
    容差按修订量级设为 D_GE4 总体 <=0.05pp、FAT 总体 <=0.25pp、D_GE4 行业 <=0.05pp、FAT 行业 <=0.75pp。
  - 跨表总数一致性：hsw_mi08（主指标表）与 hsw_ph3_02 TOTAL 逐值全等。

输出 upgrade_U1_external_validation.json。
"""
import hashlib
import json
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S1 = BASE / "阶段1-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
S3 = BASE / "阶段3-Eurostat作业环境"
SRC = BASE / "_src" / "round010_wrkenv"
CACHE = S1 / "_cache" / "hsw_ph3_02_NR_all.json"
SECTORS = SRC / "u1_eu27_2023_sectors_hsw_ph3_02.json"
MI08 = SRC / "u1_eu27_totals_hsw_mi08.json"
V027 = S2 / "results_benchmark_eu27_2024_v027.json"
OUT_JSON = S3 / "upgrade_U1_external_validation.json"

CATS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT",
        "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
EU27 = "EU27_2020"

ARTICLE = {
    "title": "25% of fatal work accidents happened in public areas",
    "publisher": "Eurostat (European Commission)",
    "published": "2025-12-02",
    "url": "https://ec.europa.eu/eurostat/web/products-eurostat-news/-/ddn-20251202-1",
    "source_dataset": "hsw_ph3_02",
    "retrieved": "2026-12-30",
}
# 官方新闻稿已发表值（2023 年，TOTAL 分母）
PUB_DGE4_SHARES = {"IND": 32.0, "SERV": 17.8, "PUB": 10.2, "CON": 10.2,
                   "HLTH": 6.4, "AGR": 4.8, "HOM_IN": 2.9}
PUB_FAT_SHARES = {"PUB": 25.0, "IND": 19.8, "CON": 16.9, "AGR": 10.6}
PUB_FAT_COUNTS = {"PUB": 825, "IND": 654, "CON": 556, "AGR": 349}
PUB_FAT_TOTAL = 3298
PUB_DGE4_TOTAL_TEXT = "2.82 million"
PUB_FAT_SECTOR = [("H", "PUB", 58.5), ("G", "PUB", 36.3), ("C", "IND", 50.9),
                  ("A", "AGR", 64.6), ("F", "CON", 51.6)]
PUB_DGE4_SECTOR = [("C", "IND", 79.3), ("F", "CON", 60.2), ("A", "AGR", 72.3)]
NACE_LABEL = {"A": "Agriculture, forestry and fishing",
              "C": "Manufacturing",
              "F": "Construction",
              "G": "Distributive trades",
              "H": "Transportation and storage"}

checks = []


def check(cond, name, value):
    rec = {"name": name, "value": value, "pass": bool(cond)}
    checks.append(rec)
    return bool(cond)


def sha16(path):
    h = hashlib.sha256(path.read_bytes()).hexdigest()
    return h[:16], h


class JS:
    """JSON-stat 2.0 扁平索引读取器。"""

    def __init__(self, d):
        self.d = d
        self.ids = d["id"]
        self.sizes = d["size"]
        self.cats = {}
        for dim in self.ids:
            idx = d["dimension"][dim]["category"].get("index", {})
            if isinstance(idx, list):
                idx = {k: i for i, k in enumerate(idx)}
            self.cats[dim] = idx
        self.val = d.get("value", {})
        self.status = d.get("status", {})

    def get(self, **dim):
        flat = 0
        for i, k in enumerate(self.ids):
            cat = self.cats[k]
            v = dim.get(k)
            if v is None:
                idx = 0
            else:
                if v not in cat:
                    return None
                idx = cat[v]
            flat = flat * self.sizes[i] + idx
        return self.val.get(str(flat))

    def flag(self, **dim):
        flat = 0
        for i, k in enumerate(self.ids):
            cat = self.cats[k]
            v = dim.get(k)
            idx = 0 if v is None else cat[v]
            flat = flat * self.sizes[i] + idx
        # status 可能是 dict（索引->标记）或字符串
        if isinstance(self.status, dict):
            return self.status.get(str(flat), "")
        return ""


def eu_block(js, year, severity):
    """从 hsw_ph3_02 读取 EU27_2020 某年某严重度的 13 类计数与总数。"""
    base = dict(freq="A", severity=severity, nace_r2="TOTAL", sex="T",
                age="TOTAL", unit="NR", geo=EU27, time=str(year))
    total = js.get(wrkenv="TOTAL", **base)
    ninfo = js.get(wrkenv="NINFO", **base)
    counts = {c: js.get(wrkenv=c, **base) for c in CATS}
    sum13 = sum(v for v in counts.values() if v is not None)
    return {
        "year": year, "severity": severity, "geo": EU27,
        "total": total, "ninfo": ninfo, "sum13": sum13,
        "counts": counts,
        "share_total_pct": {c: (100.0 * counts[c] / total if counts[c] is not None and total else None) for c in CATS},
        "share_sum13_pct": {c: (100.0 * counts[c] / sum13 if counts[c] is not None and sum13 else None) for c in CATS},
        "ninfo_share_pct": (100.0 * ninfo / total if ninfo is not None and total else None),
        "coverage_sum13_pct": (100.0 * sum13 / total if total else None),
        "residual_count": (total - sum13 - ninfo) if None not in (total, ninfo) else None,
    }


def sector_block(js, nace, year, severity):
    base = dict(freq="A", severity=severity, nace_r2=nace, sex="T",
                age="TOTAL", unit="NR", geo=EU27, time=str(year))
    total = js.get(wrkenv="TOTAL", **base)
    out = {"nace": nace, "year": year, "severity": severity, "total": total}
    for c in CATS:
        v = js.get(wrkenv=c, **base)
        out[c] = v
        out[c + "_pct"] = (100.0 * v / total if v is not None and total else None)
    return out


def main():
    for p in (CACHE, SECTORS, MI08, V027):
        if not p.exists():
            raise SystemExit("missing input: " + str(p))

    hashes = {}
    for key, p in [("cache", CACHE), ("sectors_2023", SECTORS), ("mi08", MI08), ("v027", V027)]:
        h16, hfull = sha16(p)
        hashes[key] = {"path": str(p), "sha256_16": h16, "sha256": hfull}

    d_cache = json.loads(CACHE.read_text(encoding="utf-8"))
    js_cache = JS(d_cache)
    js_sec = JS(json.loads(SECTORS.read_text(encoding="utf-8")))
    js_mi08 = JS(json.loads(MI08.read_text(encoding="utf-8")))
    v027 = json.loads(V027.read_text(encoding="utf-8"))

    # ---------- 1) 2023 EU27 总体（TOTAL 分母，与官方新闻稿同口径） ----------
    eu23 = {s: eu_block(js_cache, 2023, s) for s in ("D_GE4", "FAT")}
    eu24 = {s: eu_block(js_cache, 2024, s) for s in ("D_GE4", "FAT")}

    check("2026-10-21" in str(d_cache.get("updated", "")), "cache_updated_2026-10-21",
          d_cache.get("updated"))
    check(d_cache.get("updated") == "2026-10-21T23:00:00+0200", "cache_updated_exact",
          d_cache.get("updated"))

    # ---------- 2) 跨表总数一致性：hsw_mi08 vs hsw_ph3_02 TOTAL ----------
    mi08_rows = []
    for year in (2023, 2024):
        for sev in ("D_GE4", "FAT"):
            v_mi08 = js_mi08.get(freq="A", unit="NR", sex="T", nace_r2="TOTAL",
                                 severity=sev, geo=EU27, time=str(year))
            v_ph3 = eu23[sev]["total"] if year == 2023 else eu24[sev]["total"]
            ok = (v_mi08 is not None and v_ph3 is not None and v_mi08 == v_ph3)
            mi08_rows.append({"year": year, "severity": sev, "hsw_mi08": v_mi08,
                              "hsw_ph3_02_TOTAL": v_ph3, "equal": ok})
            check(ok, f"mi08_vs_ph3_{year}_{sev}", {"mi08": v_mi08, "ph3": v_ph3})
    check(js_mi08.d.get("updated") == "2026-09-25T11:00:00+0200", "mi08_updated",
          js_mi08.d.get("updated"))

    # ---------- 3) 总体份额：已发表值 vs 复算（2023，TOTAL 分母） ----------
    dge4_cmp = []
    for c, pub in PUB_DGE4_SHARES.items():
        rec = eu23["D_GE4"]["share_total_pct"][c]
        diff = rec - pub
        dge4_cmp.append({"category": c, "published_pct": pub,
                         "recomputed_pct": round(rec, 4), "diff_pp": round(diff, 4),
                         "abs_diff_pp": round(abs(diff), 4)})
        check(abs(diff) <= 0.05, f"dge4_2023_overall_{c}", {"pub": pub, "rec": round(rec, 4),
                                                             "diff": round(diff, 4)})

    fat_cmp = []
    for c, pub in PUB_FAT_SHARES.items():
        rec = eu23["FAT"]["share_total_pct"][c]
        diff = rec - pub
        fat_cmp.append({"category": c, "published_pct": pub,
                        "recomputed_pct": round(rec, 4), "diff_pp": round(diff, 4),
                        "abs_diff_pp": round(abs(diff), 4)})
        check(abs(diff) <= 0.25, f"fat_2023_overall_{c}", {"pub": pub, "rec": round(rec, 4),
                                                           "diff": round(diff, 4)})

    # 排序一致（前四）
    dge4_rank = sorted(CATS, key=lambda c: -eu23["D_GE4"]["share_total_pct"][c])
    fat_rank = sorted(CATS, key=lambda c: -eu23["FAT"]["share_total_pct"][c])
    check(dge4_rank[:5] == ["IND", "SERV", "PUB", "CON", "HLTH"], "dge4_2023_rank_top5",
          dge4_rank[:5])
    check(fat_rank[:4] == ["PUB", "IND", "CON", "AGR"], "fat_2023_rank_top4", fat_rank[:4])
    check(dge4_rank[:7] == ["IND", "SERV", "PUB", "CON", "HLTH", "AGR", "HOM_IN"],
          "dge4_2023_rank_top7", dge4_rank[:7])

    # 绝对计数与总数
    fat_counts_cmp = []
    for c, pub in PUB_FAT_COUNTS.items():
        rec = eu23["FAT"]["counts"][c]
        fat_counts_cmp.append({"category": c, "published": pub, "recomputed": rec,
                               "diff": rec - pub})
    check(eu23["FAT"]["counts"]["PUB"] == 825, "fat_count_PUB_exact", eu23["FAT"]["counts"]["PUB"])
    check(eu23["FAT"]["counts"]["AGR"] == 349, "fat_count_AGR_exact", eu23["FAT"]["counts"]["AGR"])
    check(abs(eu23["FAT"]["total"] - PUB_FAT_TOTAL) / PUB_FAT_TOTAL <= 0.01,
          "fat_total_within_1pct_revision",
          {"recomputed": eu23["FAT"]["total"], "published": PUB_FAT_TOTAL,
           "diff": eu23["FAT"]["total"] - PUB_FAT_TOTAL,
           "rel_pct": round(100 * (eu23["FAT"]["total"] - PUB_FAT_TOTAL) / PUB_FAT_TOTAL, 4)})
    check(round(eu23["D_GE4"]["total"] / 1e6, 2) == 2.82, "dge4_total_rounds_2.82m",
          eu23["D_GE4"]["total"])

    # ---------- 4) 分行业官方发布值（5 个 NACE 部门，TOTAL 分母） ----------
    sec_rows = []
    for nace, c, pub in PUB_FAT_SECTOR:
        blk = sector_block(js_sec, nace, 2023, "FAT")
        rec = blk[c + "_pct"]
        diff = rec - pub
        sec_rows.append({"severity": "FAT", "nace": nace, "nace_label": NACE_LABEL[nace],
                         "category": c, "count": blk[c], "sector_total": blk["total"],
                         "published_pct": pub, "recomputed_pct": round(rec, 4),
                         "diff_pp": round(diff, 4), "abs_diff_pp": round(abs(diff), 4)})
        check(abs(diff) <= 0.75, f"fat_sector_{nace}_{c}", {"pub": pub, "rec": round(rec, 4),
                                                            "diff": round(diff, 4)})
    for nace, c, pub in PUB_DGE4_SECTOR:
        blk = sector_block(js_sec, nace, 2023, "D_GE4")
        rec = blk[c + "_pct"]
        diff = rec - pub
        sec_rows.append({"severity": "D_GE4", "nace": nace, "nace_label": NACE_LABEL[nace],
                         "category": c, "count": blk[c], "sector_total": blk["total"],
                         "published_pct": pub, "recomputed_pct": round(rec, 4),
                         "diff_pp": round(diff, 4), "abs_diff_pp": round(abs(diff), 4)})
        check(abs(diff) <= 0.05, f"dge4_sector_{nace}_{c}", {"pub": pub, "rec": round(rec, 4),
                                                             "diff": round(diff, 4)})

    # ---------- 5) 2024 EU27 与冻结 v027 结果逐项一致 ----------
    v27_rows = []
    for sev in ("D_GE4", "FAT"):
        key = f"2024|{sev}"
        ref = v027["eu27"][key]
        blk = eu24[sev]
        ok_total = (blk["total"] == ref["total"]
                    and blk["ninfo"] == ref["ninfo"]
                    and blk["sum13"] == ref["sum13"])
        check(ok_total, f"v027_2024_counts_{sev}",
              {"total": blk["total"], "ninfo": blk["ninfo"], "sum13": blk["sum13"]})
        max_diff = 0.0
        for c in CATS:
            r = ref["share_sum13_pct"][c]
            d = abs(blk["share_sum13_pct"][c] - r)
            max_diff = max(max_diff, d)
            v27_rows.append({"severity": sev, "category": c,
                             "recomputed_pct": round(blk["share_sum13_pct"][c], 6),
                             "v027_pct": round(r, 6),
                             "diff_pp": round(blk["share_sum13_pct"][c] - r, 6)})
        check(max_diff < 1e-9, f"v027_2024_share_sum13_{sev}_all13", round(max_diff, 12))

    # ---------- 6) 分母口径差异展示（2023 EU27） ----------
    denom_demo = {}
    for sev in ("D_GE4", "FAT"):
        denom_demo[sev] = {
            c: {"total_denom_pct": round(eu23[sev]["share_total_pct"][c], 2),
                "sum13_denom_pct": round(eu23[sev]["share_sum13_pct"][c], 2)}
            for c in ("IND", "SERV", "PUB", "CON", "HLTH", "AGR")
        }
    check(eu23["D_GE4"]["share_sum13_pct"]["IND"] - eu23["D_GE4"]["share_total_pct"]["IND"] > 4.0,
          "denominator_gap_dge4_IND_gt4pp",
          round(eu23["D_GE4"]["share_sum13_pct"]["IND"] - eu23["D_GE4"]["share_total_pct"]["IND"], 4))

    # ---------- 汇总 ----------
    all_diffs_overall = [r["abs_diff_pp"] for r in dge4_cmp + fat_cmp]
    all_diffs_sector = [r["abs_diff_pp"] for r in sec_rows]
    summary = {
        "n_checks": len(checks),
        "n_failed": sum(1 for c in checks if not c["pass"]),
        "overall_dge4_n": len(dge4_cmp),
        "overall_dge4_max_abs_diff_pp": max(r["abs_diff_pp"] for r in dge4_cmp),
        "overall_dge4_mad_pp": round(sum(r["abs_diff_pp"] for r in dge4_cmp) / len(dge4_cmp), 4),
        "overall_fat_n": len(fat_cmp),
        "overall_fat_max_abs_diff_pp": max(r["abs_diff_pp"] for r in fat_cmp),
        "overall_fat_mad_pp": round(sum(r["abs_diff_pp"] for r in fat_cmp) / len(fat_cmp), 4),
        "sector_n": len(sec_rows),
        "sector_dge4_max_abs_diff_pp": max(r["abs_diff_pp"] for r in sec_rows if r["severity"] == "D_GE4"),
        "sector_fat_max_abs_diff_pp": max(r["abs_diff_pp"] for r in sec_rows if r["severity"] == "FAT"),
        "mi08_vs_ph3_all_equal": all(r["equal"] for r in mi08_rows),
        "v027_2024_sum13_max_abs_diff_pp": max(abs(r["diff_pp"]) for r in v27_rows),
        "overall_max_abs_diff_pp": max(all_diffs_overall),
        "sector_max_abs_diff_pp": max(all_diffs_sector),
    }

    out = {
        "task": "R-03 content upgrade U1: external benchmark and independent validation (JOSE resubmission)",
        "date": "2026-12-30",
        "script": str(Path(__file__).resolve()),
        "external_reference": ARTICLE,
        "tolerance": {
            "overall_D_GE4_pp": 0.05,
            "overall_FAT_pp": 0.25,
            "sector_D_GE4_pp": 0.05,
            "sector_FAT_pp": 0.75,
            "rationale": "Eurostat news article published 2025-12-02 used the 2025 vintage; hsw_ph3_02 updated 2026-10-21 revised 2023 FAT counts (total 3,298 -> 3,322; IND 654 -> 662; CON 556 -> 569). D_GE4 2023 total unchanged (2,824,711).",
        },
        "inputs": hashes,
        "eu27_2023_total_denominator": {
            "D_GE4": {k: eu23["D_GE4"][k] for k in ("total", "ninfo", "sum13", "counts",
                                                     "share_total_pct", "share_sum13_pct",
                                                     "ninfo_share_pct", "coverage_sum13_pct",
                                                     "residual_count")},
            "FAT": {k: eu23["FAT"][k] for k in ("total", "ninfo", "sum13", "counts",
                                                "share_total_pct", "share_sum13_pct",
                                                "ninfo_share_pct", "coverage_sum13_pct",
                                                "residual_count")},
        },
        "published_overall_2023": {
            "D_GE4_shares_pct": PUB_DGE4_SHARES,
            "FAT_shares_pct": PUB_FAT_SHARES,
            "FAT_counts": PUB_FAT_COUNTS,
            "FAT_total": PUB_FAT_TOTAL,
            "D_GE4_total_text": PUB_DGE4_TOTAL_TEXT,
        },
        "comparison_overall_dge4": dge4_cmp,
        "comparison_overall_fat": fat_cmp,
        "comparison_fat_counts": fat_counts_cmp,
        "comparison_sector": sec_rows,
        "mi08_vs_ph3_totals": mi08_rows,
        "v027_2024_consistency": v27_rows,
        "denominator_demo_2023": denom_demo,
        "summary": summary,
        "checks": checks,
    }
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("checks", len(checks), "failed", summary["n_failed"])
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if summary["n_failed"]:
        for c in checks:
            if not c["pass"]:
                print("FAIL", c)
        raise SystemExit(1)


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""Render results_main_restricted_v09.json into 主口径受限子集_v09.md."""
import json
from pathlib import Path

H = Path(__file__).resolve().parent
d = json.load(open(H / "results_main_restricted_v09.json", encoding="utf-8"))
CATNAME = {"IND": "IND 工业场地", "CON": "CON 建筑工地", "AGR": "AGR 农林养殖林区",
           "SERV": "SERV 商业服务与办公区", "HLTH": "HLTH 医疗场所", "PUB": "PUB 公共区域",
           "HOM_IN": "HOM_IN 在住所", "SPRT": "SPRT 运动场所", "AIR": "AIR 空中或高处",
           "UNDGRD": "UNDGRD 地下", "WTR": "WTR 水面或水上", "HPR": "HPR 高压环境",
           "OTH": "OTH 其他未另列"}
C = ["PUB", "CON", "IND", "AGR", "SERV", "HLTH"]


def pct(x):
    return "%.1f" % (x * 100)


def sgn(x):
    return "%+.1f" % (x * 100)


L = []
L.append("# 主口径受限子集 v0.9（回应 Gate B v0.14 P0-1 与 P0-2）")
L.append("")
L.append("日期: 2026-12-24")
L.append("脚本: `analyze_main_restricted_v09.py`")
L.append("结果: `results_main_restricted_v09.json`（168 项断言 0 失败）")
L.append("数据: `wrkenv_panel.csv` 与 `results_stage2.json` 与 `results_complete_reporting_v06.json`（只读，未联网，未改任何原数据、原结果、稿件与台账）")
L.append("")
L.append("## 预指定主口径定义")
L.append("")
L.append("- 主 D_GE4 构成: 有效且无信息份额不超过 0.20（clean_ge4）。")
L.append("- 主 FAT 构成: 有效且无信息份额不超过 0.20 且 FAT 的 13 类合计不少于 20 起（clean_fat）。")
L.append("- 主配对差: 同一国家年同时满足上述两条（complete_pair）。")
L.append("- 全样本（2024 年 28 国）与 B1（13 类合计不少于 20 的 20 对）与 TOTAL 阈值子集均降为敏感性分析。")
L.append("")
L.append("## 口径等价性核对")
L.append("")
L.append("2014 至 2024 全部 11 个年份里，预指定主 FAT 口径（无信息份额不超过 0.20 且 sum13_fat 不少于 20）与既有 clean_fat 旗标（无信息份额不超过 0.20 且 FAT TOTAL 不少于 20）选出的国家集合完全相同，主配对集合与 complete_pair 旗标完全相同。原因是只有 DK 与 IE 两个国家出现 TOTAL 不少于 20 而 SUM13 少于 20 的分歧，且两国无信息份额本已超过 0.20 被排除。")
L.append("")
for year in ("2024", "2014"):
    sets = d["sets"][year]
    L.append("## %s 年主口径与全样本对照（单位百分点）" % year)
    L.append("")
    L.append("- 主 D_GE4 国家数 n=%d，主 FAT 国家数 n=%d，主配对 n=%d。" % (
        len(sets["D_GE4"]), len(sets["FAT"]), len(sets["PAIR"])))
    L.append("- 主 D_GE4 样本: " + "、".join(sets["D_GE4"]))
    L.append("- 主 FAT 样本: " + "、".join(sets["FAT"]))
    L.append("- 主配对样本: " + "、".join(sets["PAIR"]))
    L.append("")
    for sev in ("D_GE4", "FAT"):
        s = d["main_composition"][year][sev]
        L.append("### %s %s 构成中位（主口径 n=%d）" % (year, sev, s["n_countries"]))
        L.append("")
        L.append("| 类别 | 中位 | Q1 至 Q3 | bootstrap 95% 区间 | 主估计国家数 |")
        L.append("|---|---|---|---|---|")
        for c in C:
            x = s[c]
            L.append("| %s | %s | %s 至 %s | %s 至 %s | %d |" % (
                CATNAME[c], pct(x["median"]), pct(x["q1"]), pct(x["q3"]),
                pct(x["ci95"][0]), pct(x["ci95"][1]), x["n"]))
        L.append("")
    p = d["main_paired"][year]
    L.append("### %s 主配对差 FAT 减 D_GE4（n=%d 对）" % (year, p["n_pairs"]))
    L.append("")
    L.append("| 类别 | 中位差 | 四分位距 | 为正 | 为负 | bootstrap 95% 区间 | Wilcoxon p | BH q |")
    L.append("|---|---|---|---|---|---|---|---|")
    for c in C:
        x = p["by_category"][c]
        L.append("| %s | %s | %s 至 %s | %d | %d | %s 至 %s | %s | %s |" % (
            CATNAME[c], sgn(x["median"]), sgn(x["q1"]), sgn(x["q3"]), x["n_pos"], x["n_neg"],
            sgn(x["ci95"][0]), sgn(x["ci95"][1]), x["wilcoxon_p"], x["bh_q"]))
    L.append("")
vm = d["vs_full_sample"]
L.append("## 主口径与全样本差异（2024）")
L.append("")
for k, v in vm.items():
    L.append("- %s: 最大中位差 %s 个百分点，中位绝对差 %s 个百分点，Spearman rho %s，全样本 n=%d，主口径 n=%d。" % (
        k, v["max_abs_median_diff_pp"], v["median_abs_diff_pp"], v["spearman_vs_full"],
        v["full_sample_n"], v["main_n"]))
L.append("")
L.append("## 断言与下一步")
L.append("")
L.append("- 断言 168 项 0 失败，含主 D_GE4 与主 FAT 与主配对样本量与阶段 2 sensitivity.clean 与 complete_pair 逐项对账，13 类中位与 bootstrap 区间与 v0.6 结果逐项一致，每国 13 类份额和为 1，区间有序。")
L.append("- 未改稿件正文、表 1 至表 7、图件、阶段 2 原数据与结果、文献、补充材料、公开仓库、台账与投稿锁，未推飞书。")
L.append("- 下一步: 以本结果为 v0.15 主口径，改写摘要、Table 2、Results 3.2 与 3.4、讨论与 Limitations，并把全样本与 B1 降为敏感性。")
txt = "\n".join(L) + "\n"
(H / "主口径受限子集_v09.md").write_text(txt, encoding="utf-8")
print("chars", len(txt))

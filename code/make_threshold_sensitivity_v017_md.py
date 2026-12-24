# -*- coding: utf-8 -*-
"""Render results_threshold_sensitivity_v017.json to a Markdown report."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
J = json.load(open(HERE / "results_threshold_sensitivity_v017.json", encoding="utf-8"))
KEY = ["PUB", "CON", "IND", "AGR", "SERV", "HLTH"]
PK = ["PUB", "CON", "IND"]

lines = []
lines.append("# 阈值替代敏感性分析（Gate B v0.16 P1-2）")
lines.append("")
lines.append("- 日期：2026-12-25")
lines.append("- 脚本：`analyze_threshold_sensitivity_v017.py`，结果文件 `results_threshold_sensitivity_v017.json`")
lines.append("- 数据：`wrkenv_panel.csv`，离线只读，未改阶段 2 原数据与结果")
lines.append("- 估计量：未加权国家中位（13 类合计 SUM13 份额），配对差为 FAT 减 D_GE4（同国年同时满足两条标准），双侧 Wilcoxon 符号秩 p 与 13 类 BH q，bootstrap 95% CI 为国家整群重抽样 2000 次（种子 20261224）")
lines.append("- 断言：脚本 `checks_total` = %d，`checks_failed` = %d。S0 基准情景与 `results_main_restricted_v09.json` 的样本数、国家集合、13 类中位与配对中位、Wilcoxon p 逐项一致" % (J["checks_total"], len(J["checks_failed"])))
lines.append("")
lines.append("## 一、情景定义")
lines.append("")
lines.append("主口径为无信息份额不超过 0.20 且致死 13 类合计不少于 20（S0）。替代阈值情景每次只改一项或同时改两项：")
lines.append("")
lines.append("| 情景 | 无信息份额上限 | 致死 13 类合计下限 |")
lines.append("|---|---|---|")
for s in J["scenarios"]:
    lines.append("| %s | %.2f | %d |" % (s["id"], s["ninfo_max"], s["fatal_sum13_min"]))
lines.append("")

for tag in ("2024", "2014"):
    lines.append("## %s 年情景结果" % ("2024" if tag == "2024" else "2014"))
    lines.append("")
    lines.append("### 样本量与国家数")
    lines.append("")
    lines.append("| 情景 | D_GE4 国家数 | FAT 国家数 | 配对国数 |")
    lines.append("|---|---|---|---|")
    for s in J["scenarios"]:
        y = J["by_scenario"][s["id"]]["years"][tag]
        lines.append("| %s | %d | %d | %d |" % (s["id"], y["n_D_GE4"], y["n_FAT"], y["n_PAIR"]))
    lines.append("")
    lines.append("### D_GE4 六类中位份额（百分点）")
    lines.append("")
    lines.append("| 情景 | " + " | ".join(KEY) + " |")
    lines.append("|---" * (len(KEY) + 1) + "|")
    for s in J["scenarios"]:
        y = J["by_scenario"][s["id"]]["years"][tag]
        med = y["composition"]["D_GE4"]
        lines.append("| %s | " % s["id"] + " | ".join("%.2f" % (med[c]["median"] * 100) for c in KEY) + " |")
    lines.append("")
    lines.append("### FAT 六类中位份额（百分点）")
    lines.append("")
    lines.append("| 情景 | " + " | ".join(KEY) + " |")
    lines.append("|---" * (len(KEY) + 1) + "|")
    for s in J["scenarios"]:
        y = J["by_scenario"][s["id"]]["years"][tag]
        med = y["composition"]["FAT"]
        lines.append("| %s | " % s["id"] + " | ".join("%.2f" % (med[c]["median"] * 100) for c in KEY) + " |")
    lines.append("")
    lines.append("### 配对差 FAT 减 D_GE4（百分点）")
    lines.append("")
    lines.append("| 情景 | 类别 | 配对数 | 增/减/并列 | 中位差 | bootstrap 95% CI | Wilcoxon p | BH q |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for s in J["scenarios"]:
        y = J["by_scenario"][s["id"]]["years"][tag]
        for c in PK:
            p = y["paired"]["by_category"][c]
            ci = p["ci95"]
            lines.append("| %s | %s | %d | %d/%d/%d | %+.2f | %+.2f 至 %+.2f | %s | %s |" % (
                s["id"], c, p["n"], p["n_pos"], p["n_neg"], p["n_tie"], p["median"] * 100,
                ci[0] * 100, ci[1] * 100, p["wilcoxon_p"], p["bh_q"]))
    lines.append("")

# range summary
lines.append("## 二、跨情景范围汇总")
lines.append("")
for tag in ("2024", "2014"):
    lines.append("### %s 年" % tag)
    lines.append("")
    lines.append("| 指标 | 主口径 S0 | 全部 7 情景最小值 | 全部 7 情景最大值 |")
    lines.append("|---|---|---|---|")
    for sev in ("D_GE4", "FAT"):
        for c in ("PUB", "CON", "IND"):
            vals = [J["by_scenario"][s["id"]]["years"][tag]["composition"][sev][c]["median"] * 100 for s in J["scenarios"]]
            base = J["by_scenario"]["S0_main"]["years"][tag]["composition"][sev][c]["median"] * 100
            lines.append("| %s %s 中位 | %.2f | %.2f | %.2f |" % (sev, c, base, min(vals), max(vals)))
    for c in PK:
        vals = [J["by_scenario"][s["id"]]["years"][tag]["paired"]["by_category"][c]["median"] * 100 for s in J["scenarios"]]
        base = J["by_scenario"]["S0_main"]["years"][tag]["paired"]["by_category"][c]["median"] * 100
        lines.append("| 配对中位差 %s | %+.2f | %+.2f | %+.2f |" % (c, base, min(vals), max(vals)))
    lines.append("")

# direction and significance stability assertions
for tag in ("2024", "2014"):
    for c, sign in (("PUB", 1), ("CON", 1), ("IND", -1)):
        for s in J["scenarios"]:
            p = J["by_scenario"][s["id"]]["years"][tag]["paired"]["by_category"][c]
            assert sign * p["median"] > 0, (tag, s["id"], c)
            assert p["wilcoxon_p"] < 0.05 and p["bh_q"] < 0.05, (tag, s["id"], c, p["wilcoxon_p"], p["bh_q"])

lines.append("## 三、结论")
lines.append("")
lines.append("1. 7 个阈值情景下，2024 年与 2014 年的三个主配对方向全部保持不变：PUB 与 CON 的 FAT 减 D_GE4 中位差为正，IND 为负。")
lines.append("2. 所有情景下三类配对差的 Wilcoxon 双侧 p 与 13 类 BH q 均小于 0.05，方向与统计显著性不随阈值取值改变。")
lines.append("3. 主口径中位份额与配对差在替代阈值下仅有小幅变动：2024 年 PUB 配对中位差范围为 +13.00 至 +15.50，CON 为 +8.79 至 +11.31，IND 为 −18.60 至 −19.68 百分点。")
lines.append("4. 阈值取值由主口径 0.20 与 20 改为 0.10/10 或 0.30/30 均不改变主结论，结果对无信息份额上限与致死小计数下限的替代设定敏感度低。")

out = HERE / "阈值替代敏感性_v017.md"
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("wrote", out, len(out.read_text(encoding="utf-8")), "chars")


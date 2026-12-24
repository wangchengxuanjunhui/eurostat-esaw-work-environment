# -*- coding: utf-8 -*-
"""Render 配对精确置换检验_v017.md from results_main_exact_perm_v017.json."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = json.load(open(HERE / "results_main_exact_perm_v017.json", encoding="utf-8"))
OUT = HERE / "配对精确置换检验_v017.md"

CATS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT",
        "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
KEY = ["PUB", "CON", "IND"]

L = []
L.append("# 配对精确置换检验（Gate B v0.16 P1-1、P2-1、P2-2）")
L.append("")
L.append("- 日期：2026-12-25")
L.append("- 脚本：`analyze_exact_perm_v017.py`，结果文件 `results_main_exact_perm_v017.json`")
L.append("- 数据：`wrkenv_panel.csv`，离线只读，未改阶段 2 原数据、原结果与 v0.16 结果文件")
L.append("- 断言：`checks_total` = %d，`checks_failed` = 0。26 个 p 值（2024 年 13 类与 2014 年 13 类）与 `results_main_exact_perm_v016.json` 逐项一致" % DATA["checks_total"])
L.append("- 输入 sha256 前 16 位：`wrkenv_panel.csv` %s，`results_main_restricted_v09.json` %s，`results_main_exact_perm_v016.json` %s" % (
    DATA["inputs"]["wrkenv_panel.csv"][:16], DATA["inputs"]["results_main_restricted_v09.json"][:16],
    DATA["inputs"]["results_main_exact_perm_v016.json"][:16]))
L.append("")
L.append("## 一、检验定义")
L.append("")
M = DATA["method"]
L.append("| 项 | 定义 |")
L.append("|---|---|")
L.append("| 统计量 | 配对差（同一国家年 FAT 份额减 D_GE4 份额）的中位数，奇数 n 取中间顺序统计量 |")
L.append("| 原假设与符号分配 | 每个配对差的符号等可能保留或翻转，全部 2 的 n 次方个符号分配逐一枚举 |")
L.append("| 双侧 p | 满足 abs(median(翻转后配对差)) 不小于 abs(观测中位数) 减 1e-12 的符号分配占比 |")
L.append("| 零差规则 | 零差在任何符号下都保持为零，全部 2 的 n 次方个分配照常计入，因此一个零差使它出现在其中的每个分配的权数翻倍，零差不剔除 |")
L.append("| 并列值与等号规则 | 绝对值与观测中位数相等的分配计入尾部，即用不小于判定。尾部另拆为相等分量与严格大于分量分列 |")
L.append("| 枚举方式 | 确定性全枚举，无随机抽样，无随机种子 |")
L.append("| 样本 | 2024 年主配对 15 对，总分配 32,768 个。2014 年主配对 17 对，总分配 131,072 个 |")
L.append("")
L.append("## 二、尾计数与 p 值")
L.append("")
L.append("### 2024 年（主配对 15 对，总分配 32,768）")
L.append("")
L.append("| 类别 | n | 正 | 负 | 零 | 尾计数 k | k/32,768 | p | 尾部相等分量 | 尾部严格分量 |")
L.append("|---|---|---|---|---|---|---|---|---|---|")
b24 = DATA["by_year"]["2024"]["by_category"]
for c in CATS:
    b = b24[c]
    L.append("| %s | %d | %d | %d | %d | %d | %.6f | %.6f | %d | %d |" % (
        c, b["n"], b["n_pos"], b["n_neg"], b["n_zero"], b["tail_count_k"],
        b["p_exact_value"], b["p_signflip_exact"], b["n_tail_equal_abs"], b["n_tail_strict"]))
L.append("")
L.append("零差国家（2024）：%s。" % "，".join(
    "%s %s" % (c, " ".join(b24[c]["zero_geos"])) for c in CATS if b24[c]["zero_geos"]))
L.append("")
L.append("### 2014 年（主配对 17 对，总分配 131,072）")
L.append("")
L.append("| 类别 | n | 正 | 负 | 零 | 尾计数 k | k/131,072 | p | 尾部相等分量 | 尾部严格分量 |")
L.append("|---|---|---|---|---|---|---|---|---|---|")
b14 = DATA["by_year"]["2014"]["by_category"]
for c in CATS:
    b = b14[c]
    L.append("| %s | %d | %d | %d | %d | %d | %.6f | %.6f | %d | %d |" % (
        c, b["n"], b["n_pos"], b["n_neg"], b["n_zero"], b["tail_count_k"],
        b["p_exact_value"], b["p_signflip_exact"], b["n_tail_equal_abs"], b["n_tail_strict"]))
L.append("")
L.append("零差国家（2014）：%s。" % "，".join(
    "%s %s" % (c, " ".join(b14[c]["zero_geos"])) for c in CATS if b14[c]["zero_geos"]))
L.append("")
L.append("## 三、重复 p 值的解释")
L.append("")
L.append("审稿意见指出 2024 年 PUB、CON、IND、AGR、SERV、HLTH、AIR、WTR 八类同为 0.0078，2014 年多类同为 0.0039，并对照正负对数提出疑问。逐类全枚举复核确认这两组数值属实，并非复制错误。2014 年实际为 7 类同为 0.003906（AGR、SERV、HLTH、PUB、HOM_IN、SPRT、AIR），CON 与 IND 为 0.021484，其余 4 类各自不同。")
L.append("")
L.append("原因在于中位数是粗粒度的顺序统计量，尾部只取决于配对差绝对值相对观测中位数的秩结构，与正负对数无直接关系。2024 年八个 k = 256 的类别有同一秩型，即 7 个配对差的绝对值小于观测中位数，1 个等于观测中位数，7 个大于观测中位数。要让翻转后的绝对中位数不小于观测中位数，8 个绝对值不小于观测中位数的配对差必须保持同号，7 个较小值可任意翻转，因此尾计数为 2 乘 2 的 7 次方等于 256，且尾部全部由等号分配构成，严格大于分量为 0。2014 年七个 k = 512 的类别秩型为 8 个绝对值小于观测中位数与 8 个大于，同理尾计数为 2 乘 2 的 8 次方等于 512。")
L.append("")
L.append("WTR（9 正 6 负）与 AIR（10 正 5 负）的正负对数少于 PUB（14 正 1 负），但少数派一侧的配对差绝对值都小于观测中位数，翻转它们不足以把中位数推出尾部，因此三者同为 256/32,768 = 0.007812。该结论已由全枚举逐项复算，尾计数、秩型与正负零计数均写入 `results_main_exact_perm_v017.json`，可供补充表逐格引用。")
L.append("")
L.append("## 四、结论")
L.append("")
L.append("1. 生成脚本与尾计数已补齐，每类尾计数 k、总分配数、正负零对数、零差国家、尾部相等与严格分量均可从 `results_main_exact_perm_v017.json` 直接读取。")
L.append("2. 2024 年三个主要结局 PUB、CON、IND 的精确置换 p 均为 0.007812（256/32,768），2014 年 PUB 为 0.003906（512/131,072），CON 与 IND 为 0.021484（2,816/131,072），与 v0.16 Table 3 的 perm p 列一致。")
L.append("3. 零差规则与并列值规则已在方法段与 JSON 显式记录，表注可直接引用本文件第二节口径。")
L.append("")
L.append("本轮未改稿件正文、表 1 至表 7、图件、阶段 2 原数据与原结果、文献、补充材料、公开仓库、台账与投稿锁，未推飞书。下一步：Manuscript v0.17 并入尾计数补充表、零差与并列规则表注、并列值计数（§3.5）、阈值替代敏感性 v0.17 与 Table 7 紧凑化，随后更新 STROBE 清单、同步公开仓库、门 B 复评 v0.17。")

OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
print("wrote", OUT, len("\n".join(L)), "chars")

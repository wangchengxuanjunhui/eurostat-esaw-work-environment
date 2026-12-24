# 独立对抗自审（Gate B）复评 — Eurostat ESAW 作业环境构成与严重度梯度（hsw_ph3_02）v0.7

- Date: 2026-12-24
- 稿件: `Manuscript_draft_v0.7.md`（489 行，9 表，5 图注，21 条引文，摘要 200 词，补充表 `Eurostat_WorkEnv_Supplementary_Tables_S2_S4.md`）
- 主审: external model `deepseek-v4-pro` via DeepSeek API，脚本 `run_gateB_v07.py`，提示词 `gateB_v07_prompt.txt`，原始回复 `gateB_v07_raw_reply.txt`（prompt 29,339 tokens，completion 5,677 tokens，其中 reasoning 4,395，回复 6,063 字符，finish_reason stop）
- 二厂商: zhipu `glm-4-flash` via `_ops/scripts/multi_model_ask.py`，原始回复 `gateB_v07_second_vendor_raw.json`
- Verdict: 主审判 **Reject (before submission)**，认为内容经大幅精简后有可能发表，但投稿包仍不完整且估计量过多。二厂商判 **Major revision**。以主审为准。

## 四问回答（主审要点）

1. **贡献一句话**: 31 国 2014 至 2024 年 ESAW 数据中非致死与致死职业事故的 13 类作业环境构成描述，含同国年严重度对比。描述性份额与配对对比有表格数字支持，但实际数据、脚本、图件与补充文件在本稿中不可核验。
2. **比最笨基准强多少**: 比国家按严重度平表多了同国年配对差、分母选择对照、完整度阈值、小计数合并与部门构成调整。但主分析正文缺一张可直接读的国家份额表，Figure 5 只展示三类，完整国家表在 Table S1。核心发现可用国家层面表、Figure 5 与主要配对中位更简洁地呈现。
3. **结论是否超出证据**: 基本未超出。稿件避免因果与政策过度主张，并写明份额不是风险。一处措辞问题：部门构成调整 explained part of the construction-site contrast 有因果口吻，应改为 attenuated 或 was partly accounted for by recorded sector mix。位置数据与预防直接相关的泛化表述可以接受。
4. **Safety Science 是否送审**: 若投稿包完整且稿件精简，范围可以契合 Safety Science 的描述性伤害流行病学。审稿人会要求核实数据与仓库文件、完成声明与 STROBE 清单、正文国家层面展示、减少统计机械、区分描述性发现与敏感性分析。

## 对 v0.6 复评意见的处理核对（主审判定）

| 项 | 主审判定 | 证据位置 |
|---|---|---|
| P0-1 投稿包补齐与核验 | No | 多处声明仍为 To be completed，STROBE 清单仅承诺，实际 Table S1 的 docx 与 pdf、图件、仓库内容与复现性无法从稿件文本核验 |
| P1-1 摘要与结论并列前置 FAT 不少于 20 子集 | Yes | 摘要与结论已把 20 对子集与全样本并列报告 |
| P1-2 澄清 Table 1 行口径 | Yes | Table 1 已分开报告合计阈值与 13 类合计阈值，表注说明差异 |
| P1-3 国家层面对照图 | Yes，文本层面 | 新增 Figure 5 与图注、§3.6 引用，实际图件文件在 P0-1 下不可核验 |
| P1-4 分部门构成调整敏感性 | Yes | §3.9 与 Table 9 报告部门构成调整 |
| P1-5 减少表格冗余 | Partly | 完整报告与离散度表已移入补充表，但 Table 7 与 Table 8 仍分开且重叠，正文仍有 9 张表 |
| P2-1 简化 Table 5 Panel B | Yes | Panel B 主表只留 A 与 B1，其余估计在 Table S4 |
| P2-2 Table 2 Panel C 加注 | Yes | 已加表注说明国家中位 0.00 而合并份额非零 |

## 新增或剩余问题（主审 P0、P1、P2）

**P0（投稿前必修）**

- 补齐并使投稿包可核验：实际 Table S1 文件、图件文件、STROBE 清单、全部完成声明、含数据脚本结果文件与图源数据的公开仓库。当前稿件只声明或承诺这些文件。
- 确保仓库与补充文件数字与稿件完全一致，本稿无法做复现性核对。

**P1（应修）**

- 精简主分析。稿件把中位、计数加权聚合、随机效应合并、Dirichlet 收缩、GEE、混合模型、complete-pair 子集与部门调整都作为近主分析报告。审稿人会认为描述性问题统计过度处理。
- 修正 Table 7 表注：写的是 official reported totals as weights，而份额用 13 类合计分母，应写明实际使用的分母。
- 软化部门调整解释。§3.9 用的是记录事故的部门计数而非就业，部门构成是合并分布，explained part of the construction-site contrast 应改为非因果的描述性措辞。
- 让国家层面构成在正文可见，不只放在 Table S1。正文紧凑表或完整 Figure 5 应展示全部或至少焦点类别的各国数据。

**P2（可选）**

- 给 Figure 5 加不确定性，如 Wilson 区间或小计数标记，因若干致死国家份额基于很小计数。
- 说明 2014 与 2024 主样本国家集不同而非固定面板的原因，或做调和处理。
- 考虑把 Table 4 与 Table 3 部分内容移入补充材料，它们与 Table 2、Figure 3 重叠。

## 二厂商 glm-4-flash 结果

- Verdict: Major revision。
- 判定：P0-1、P1-1、P1-2、P1-3、P1-5、P2-1、P2-2 已解决，P1-4 部分解决。新 P0 要求补清晰的基准对比表，P1 要求部门构成调整更充分，P2 要求加详细局限讨论。

## 下一步（v0.8 与投稿包）

1. P0：把声明中的 To be completed 改为按稿件事实填写的完成声明，并实际打包 Table S1 docx 与 pdf、Figure 1 至 5 的 PNG 与 TIFF、STROBE 清单、公开仓库同步 v0.7 与投稿版正文。
2. P1：精简主分析（估计量分级，主文仅保留 2024 构成、国家层面点图、A 与 B1 两估计、部门调整摘要），修正 Table 7 表注分母措辞，软化 §3.9 的因果口吻（改为 attenuated），在正文加紧凑国家层面表或说明 Figure 5 已含全部焦点类别。
3. 随后 公开仓库同步 v0.7、Safety Science 排版、门 A 逐页目检、门 C、paper_quality_gate 与投稿。本轮未改稿件正文、表 1 至表 9、图件、阶段 2 数据与结果、文献、公开仓库、台账与投稿锁，未推飞书。

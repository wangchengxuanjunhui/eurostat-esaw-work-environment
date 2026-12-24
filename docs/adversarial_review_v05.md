# 独立对抗自审（Gate B）复评 — Eurostat ESAW 作业环境构成与严重度梯度（hsw_ph3_02）v0.5

- Date: 2026-12-24
- 稿件: `Manuscript_draft_v0.5.md`（469 行，10 表、4 图注、21 条引文，摘要 200 词）
- 主审: external model `deepseek-v4-pro` via DeepSeek API，脚本 `run_gateB_v05.py`，提示词 `gateB_v05_prompt.txt`，原始回复 `gateB_v05_raw_reply.txt`（prompt 27,068 tokens，completion 10,107 tokens，其中 reasoning 9,012）
- 截断记录: 首次调用 max_tokens 8000 在 P2-2 句中被截断，原文存 `gateB_v05_raw_reply_trunc.txt`，把 max_tokens 提到 12000 重跑得完整回复 4,773 字符
- 二厂商: zhipu `glm-4-flash` via `_ops/scripts/multi_model_ask.py`，原始回复 `gateB_v05_second_vendor_raw.json`
- Verdict: 两厂商均判 **Major revision（not submission-ready）**。v0.4 复评八项中主审确认 P1-E 与 P1-F 已解决，P0-A 按稿件声明计为 Yes 但注明无法从稿件文本核验仓库与附表内容，P1-A 部分解决，P2-A、P2-G、P2-H 未解决，P2-B 部分解决。

## 四问回答（主审要点）

1. **贡献一句话**: 31 国 2014 至 2024 年 ESAW 按 13 类作业环境与两种严重度分解的描述性分析加同国年配对 FAT 减 D_GE4 差，表 2、5、7、9 支持该描述性主张，属温和的显式描述性工作，无暴露分母或因果推断。
2. **比最笨基准强多少**: 比国家份额平表多了中位、计数加权聚合、随机效应合并份额、两种分母、区间与敏感性分析，主分析含未加权中位与计数加权聚合以及 FAT 与 D_GE4 的对应比较。但未与简单原始国家份额基准做正式比较，Table S1 实质就是该基准，增量主要在汇总与配对对比。
3. **结论是否超出证据**: 大体未超出，无因果、政策、首次或预防优先序主张，并反复说明份额不是风险。剩余风险是引言中未检出的 novelty 表述（has not been reported）未经系统检索检验。
4. **Safety Science 是否送审**: 可以送审，属官方数据描述性伤害论文，范围内。审稿人会要求更强的安全预防或安全管理相关性、分部门或暴露调整、更好的小计数建模与更少的表冗余。

## 对 v0.4 复评八项意见的处理核对（主审判定）

| 项 | 主审判定 | 证据位置 |
|---|---|---|
| P0-A 公开仓库与 Table S1 实物 | Yes as declared（条件性） | 数据可得性声明给 GitHub 链接，方法 2.2 与声明写 Table S1 以 .docx 与 .pdf 提供，但注明无法从稿件文本验证仓库或文件内容 |
| P1-A 小死亡计数建模升为主结果 | Partly | Table 2 Panel C 与摘要已把随机效应 logit 合并 FAT 份额列为 co-primary，但 Table 5 配对差仍用原始中位与 Wilcoxon，未补配对差的小计数模型 |
| P1-E 计数加权限定与理由 | Yes | 方法 2.3 与结果 3.6 写明按记录事故数加权，不是就业或人口加权，并给解读边界 |
| P1-F 无类别显著变化措辞 | Yes | 摘要、结果 3.5 与讨论一律用 not detected 并给效应量与区间，如 FAT 施工场所变化 +1.50 个百分点，95% CI −2.05 至 10.23 |
| P2-A 国家层面热图或森林图 | No | 未新增国家层面热图、森林图或点图，图 2 与图 4 仍为类别层汇总 |
| P2-B 全量高未知份额国年清单 | Partly | 表 1 给 2024 年高未知份额国家，未给全量国年清单 |
| P2-G 减少表格冗余 | No | 仍有 10 张表，表 2 与表 10、表 7 与表 8 部分冗余 |
| P2-H 公开预分析计划或删 pre-specified | No | 方法 2.3 仍依赖未公开的内部预分析计划与 pre-specified endpoints，计划未公开 |

## 新增或剩余问题（主审 P0、P1、P2）

**P0（投稿前必修）**

- 无。条件性：若 GitHub 仓库与 Table S1 缺失或不完整，P0-A 仍未解决。本轮已在 19:52 建公开仓库 https://github.com/wangchengxuanjunhui/eurostat-esaw-work-environment 并匿名复核 50/50 blob 一致，Table S1 的 Word 与 PDF 已在阶段 3 目录，可作为该条件的实物证据一并提交投稿包。

**P1（应修）**

- P1-1：Table 5 的 2024 年主结果仍含 8 个 13 类 FAT 合计小于 20 的国家，配对 FAT 减 D_GE4 差没有随机效应、Dirichlet 多项或收缩模型。补小计数 co-primary 配对估计，或把主配对结果移到 FAT≥20 子集。
- P1-2：小计数国家名单不一致。结果 3.1 写 6 个 TOTAL 致死小于 20 的国家（CY、EE、IS、LU、MT、SI），结果 3.8 写 8 个 13 类合计小于 20 的国家（CY、DK、EE、IE、IS、LU、MT、SI）。需澄清分母并统一名单。
- P1-3：Table 9 施工场所的年份固定效应联合检验 p=0.0073，与结果 3.5 的 BH 校正后未检出变化相冲突。需在正文解释该年份变异，或把 no change 限定在 2014 至 2024 配对对比并去掉联检表述。

**P2（可选）**

- P2-1：补国家层面 forest、heatmap 或 point plot，展示各国份额相对计数加权聚合的位置。
- P2-2：补全量高未知份额国年清单。
- P2-3：合并或删减冗余表，特别是表 2 与表 10、表 7 与表 8。
- P2-4：公开预分析计划，或删除 pre-specified 与 internal plan 措辞。
- P2-5：投稿包提供实际图件与完成的声明。

## 二厂商 glm-4-flash 结果

- Verdict: Major revision。
- 对 v0.4 复评八项多数判 resolved（P0-A、P1-A、P1-E、P1-F、P2-B、P2-G、P2-H 判 resolved，P2-A 判 partly），无 P0，新增一条 P1 建议补政策与预防含义讨论。
- 与主审在 P2-B、P2-G、P2-H 判定冲突：稿件实际未给全量清单、仍有 10 张表、仍保留 pre-specified 措辞，故其 resolved 判定与稿件不符，仅作同向佐证，以主审为准。

## 下一步（v0.6 与投稿准备）

1. 处理 P1-1：为 Table 5 配对 FAT 减 D_GE4 差补小计数模型（随机效应或收缩，或把主配对结果移到 FAT≥20 子集）。
2. 处理 P1-2：统一小计数国家名单与分母（TOTAL 与 13 类合计分开写）。
3. 处理 P1-3：解释 Table 9 施工场所年份联合检验 p=0.0073 与结果 3.5 的措辞冲突，或把 no change 限定在 2014 与 2024 配对对比。
4. P2 四项：国家层面点图或森林图、全量高未知份额清单、表格合并、删除 pre-specified 与 internal plan 措辞并公开计划或改写。
5. 随后 STROBE v0.2、Safety Science 排版、门 A 逐页目检、门 C、paper_quality_gate 与投稿。本轮未改稿件正文、表 1 至表 10、图件、阶段 2 数据与结果、文献、公开仓库、台账与投稿锁，未推飞书。

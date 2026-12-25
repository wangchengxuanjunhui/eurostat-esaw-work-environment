# 独立对抗自审（Gate B）复评：Eurostat ESAW 作业环境构成与严重度梯度（hsw_ph3_02）v0.21

- Date: 2026-12-25
- 稿件: `Manuscript_draft_v0.21.md`（437 行，93,768 字节，92,580 字符，6 表，5 图注，21 条引文，摘要 190 词）。补充材料 `Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md`（29,180 字节，191 行）与 `Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md`（23,473 字节，150 行），另附 Table S10、Table S1 codebook 与 `STROBE_checklist_v0.21.md`（43,748 字节）。公开仓库 wangchengxuanjunhui/eurostat-esaw-work-environment 已同步至 v0.21 快照（196 文件，blob 一致）。
- 主审: external model `deepseek-v4-pro` via DeepSeek API，脚本 `run_gateB_v021.py`，提示词 `gateB_v021_prompt.txt`（99,607 字符），原始回复 `gateB_v021_raw_reply.txt`（prompt 29,753 tokens，completion 10,405 tokens，其中 reasoning 9,434，回复 4,430 字符，finish_reason stop），元数据 `gateB_v021_meta.json`。
- 二厂商: zhipu `glm-4-flash` via `_ops/scripts/multi_model_ask.py`，原始回复 `gateB_v021_second_vendor_raw.json`，输出留档 `gateB_v021_second_vendor_stdout.txt`。
- Verdict: 主审判 **Major revision**，无剩余 P0，新增 P0 两项、P1 三项、P2 两项。v0.20 复评 5 项（P1 两项与 P2 三项）主审判定 P1-1、P1-2、P2-2、P2-3 为 Yes，P2-1 为 Partly。二厂商判 **Accept**，P1-1、P1-2、P2-1、P2-2、P2-3 全部判 Resolved，未列 P0，仅列泛化的 P1 两项与 P2 两项。以主审为准。

## 四问回答（主审要点）

1. **贡献一句话**: 主审确认证据支撑一项描述性贡献，即 ESAW 作业环境构成在致死与非致死间不同，经 Benjamini-Hochberg 校正后在 2014 至 2024 未检出变化，不支撑风险、因果或预防优先主张。
2. **比最笨基准强多少**: 强于简单国家份额表，主要靠配对 FAT 对 D_GE4 对比、离散度汇总、敏感性分析与欧盟基准。但主基准仍只限各严重度四个选定类别对单一 2023 欧盟汇总值，未含全 13 类或国家级正式对照。
3. **结论是否超出证据**: 主审认为结论未实质超出证据，no change 以 detected 措辞限定，基本避免因果或政策语言，致死与非致死差异描述为 case-mix 而非风险。个别 phrase 如 fatal profile exceeded 可能有因果读法，但正文后文已纠正。
4. **Safety Science 是否送审**: 可送审，属跨国描述性与数据质量研究，但对 Safety Science 边缘。审稿人会要求更强分析价值：全类别基准对照、变化检验的正式不确定性与检验效能陈述、更清晰的操作性定义、相对 Eurostat 汇总的增量价值证据。

## 对 v0.20 复评意见的处理核对（主审判定，已逐条对照稿件核实）

| 项 | 主审判定 | 证据位置与核实 |
|---|---|---|
| P1-1 结语 L147 软化 | Yes | §4 L147 末句为 No change in composition was detected between 2014 and 2024.，与 L135 及 §3.5 的 q = 0.2363 与 0.6269 一致，本记录复核 L147 与 L135 两句字面一致 |
| P1-2 基准仅对照四类须明写 | Yes | §3.2 L93 写明基准限各严重度前四类并补句 The benchmark contrasts cover only these four leading categories in each severity category and not the remaining nine categories. 主审复核八个点差与平移 bootstrap 区间算术一致，本记录复核 39.07 减 32.0 得 7.07 且区间 −0.58 至 10.56 含零 |
| P2-1 八个领先类别选取规则 | Partly | Table 6 注 L423 写 the eight highest 2024 median shares across both severity categories: IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT。主审指出未写明是全有效样本两严重度中位的最大值，否则受限主样本会给出不同清单（含 AIR 不含 SPRT）。本记录以阶段 2 JSON 核实：全有效样本取两严重度中位最大值，SPRT 0.008749 高于 AIR 最大 0.004666 与 WTR 最大 0.004927，故表列八类成立。受限主样本取两严重度中位最大值，AIR 0.024 与 WTR 0.012 高于 SPRT 0.007677，八类应为 AIR 替换 SPRT，与主审所述一致，规则确应写明全有效样本与取最大值口径 |
| P2-2 基准年份对照已写明 | Yes | §3.2 L93 末已写 EU aggregate 为 2023 而国家中位为 2024，原样保留 |
| P2-3 仓库图件源数据与图注 | Yes | 远端仓库 v0.21 快照 196 文件含 figures 图注与源数据文件，原样保留 |

## 新增或剩余问题（主审 P0、P1、P2，已逐条对照稿件核实）

**P0（投稿前必修）**

1. **八个领先类别规则须完全操作化**。主审要求明写为全有效样本 2024 年 D_GE4 与 FAT 中位份额的较大者（排除 NINFO 与 TOTAL），并让 §3.2、Table 6 注与 Table S13 三处一致。核实：Table 6 注 L423 现写 across both severity categories 未点明取最大值与全有效样本，Table S13 注写 by their 2024 median share across both severity categories，§3.2 L93 只写 eight leading categories。按本记录上方核实，受限主样本会给出含 AIR 不含 SPRT 的清单，故现文字确有歧义，须在 v0.22 写明口径。
2. **补全 13 类基准对照表或正式模型**。主审要求当前仅四类对照且无正式检验，若要主张相对 Eurostat 官方描述有增量，应给出全 13 类或清晰的国家层面基准对照。核实：§3.2 L93 明写只对照每严重度前四类不涵盖其余九类。此为 v0.21 审稿人对 v0.20 审稿人二选一意见（明写或补全）提高到 P0 的新要求，须在 v0.22 决定补全 13 类对照表或给出正式对照模型。

**P1（应修）**

1. **对 2014 至 2024 检验补最小可检变化或等效界**。主审指出 15 至 25 对下 BH 校正后不拒绝不等于稳定性证据，no-change 句宜配不确定性或等效分析。
2. **小计数与合并分析改用随机效应或 logit 模型**。主审指出当前主要靠无权国家中位，应补随机效应或以 logit 为基础的模型，正面处理小计数致死事故问题。
3. **清除剩余 stable 措辞**。主审要求把 §3.3 任何 stable 语言改为数值秩相关与检出变化措辞。核实：§3.5 L113 首句为 The paired differences were stable across sensitivity analyses (Table 4).，主审引作 §3.3 但实际位于 §3.5 L113，句子确实存在，宜改为方向一致或数值表述。

**P2（可选）**

1. **Figure 2 与 Figure 5 图注写明分母**。核实：v0.21 两图注标题已含 13-category sum denominator（Figure 2 L431 与 Figure 5 L437），已满足。
2. **正文补仓库快照版本说明**。主审建议在正文补一行复现说明写明 v0.21 所用仓库快照，现 Availability 只写公开仓库地址未写快照号，可在 v0.22 补。

## 二厂商 glm-4-flash 结果

- Verdict: Accept。对 P1-1、P1-2、P2-1、P2-2、P2-3 五项全部判 Resolved，与主审对四项 Yes 一致，但对 P2-1 未指出规则口径歧义。
- 新列 P1 两项为泛化建议（讨论报道体系差异与无信息类别的偏倚，扩展部门构成敏感性分析覆盖更多部门），P2 两项为泛化建议（讨论政策与预防含义，改进图件清晰度），均未指出事实错误，仅作同向佐证。

## 下一步（v0.22 修订）

1. 回应主审 P0-1 与 P2-1：在 §3.2、Table 6 注与 Table S13 注三处把八个领先类别规则写全，写明全有效样本 2024 年两严重度中位份额的较大者、排除 NINFO 与 TOTAL。
2. 回应主审 P0-2：评估补全 13 类对 Eurostat 2023 欧盟汇总的基准对照表或正式对照模型，纳入 v0.22 或记录不纳入理由。
3. 回应主审 P1 三项（最小可检变化或等效界、随机效应或 logit 模型、清除 stable 措辞 L113）与 P2 两项（图注分母已满足可保留，正文补仓库快照号）。
4. 随后出 Manuscript v0.22、更新 STROBE 清单与公开仓库、门 B 复评 v0.22，再进 Safety Science 排版、门 A 逐页目检、门 C、paper_quality_gate 与投稿。

本轮只新增审查脚本、提示词、原始回复与审查记录，未改稿件正文、表 1 至表 6、图件、阶段 2 数据与结果、文献、补充材料、公开仓库、台账与投稿锁，未推飞书。

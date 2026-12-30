# 独立对抗自审（Gate B）首轮：Eurostat ESAW 作业环境构成与严重度梯度（hsw_ph3_02）JOSE 英文升级稿 v1

- Date: 2026-12-30
- 对象：退稿处理车道 R-03 改投 International Journal of Occupational Safety and Ergonomics（JOSE）的英文升级稿 `Manuscript_en_v1_JOSE.md`（475 行，90,967 字符，92,085 字节，SHA-256 b2be8adee1a6bc767aaf27c99275c517cd1b7ca491f67c828d1d9adf8e1e676e，本轮未改）
- 配套：STROBE 清单 v1（34 子项，Reported 33，N/A 1 为 6b，33/34 = 97.1%），Additional file 1 v1（S1 至 S25 与 Supplementary Sections S1 至 S3），门 A 校样 31 页逐页目检 PASS，数字对账 1,390 项 0 失败，创新性实质自评 36/40，paper_quality_gate PASS 100/100
- 提示词：`gateB_en_v1_JOSE_prompt_deepseek.txt`、`_kimi.txt`、`_glmsf.txt`、`_ling.txt`、`_seed.txt`（各约 11.1 万字符，含 JOSE 期刊要求、研究摘要、退稿语境与 U1 至 U6 升级清单、主要结果锚点、门禁证据、四问与裁决格式要求及稿件全文）
- 原始回复与元数据：`gateB_en_v1_JOSE_<vendor>_raw.json`、`_text.txt` 与汇总 `gateB_en_v1_JOSE_meta.json`
- 构建与收集脚本：`_src/round010_wrkenv/build_gateB_en_v1_JOSE_prompt.py`、`run_gateB_en_v1_JOSE_vendor.py`、`run_gateB_en_v1_JOSE_all.py`、`collect_gateB_en_v1_JOSE_meta.py`

## 一、五家不同厂商独立作答结果

| 厂商 | 模型（接入） | 角色 | 用时（秒） | 回复字符 | 结论 | P0 |
|---|---|---|---:|---:|---|---|
| DeepSeek | deepseek-v4-pro（DeepSeek API） | 主对抗兼复核（Safety Science v0.33 主审） | 256.8 | 6,136 | Minor revision before submission | 无，No P0 remains |
| Moonshot AI | Kimi-K2.6（SiliconFlow） | 独立对抗（本稿新厂商） | 697.7 | 7,343 | Minor revision | 无，No P0 remains |
| Zhipu AI | GLM-5.3（SiliconFlow） | 核验兼对抗（v0.33 第二厂商为 glm-4-flash） | 357.9 | 9,102 | Minor revision before submission | 无，No P0 remains |
| inclusionAI | Ling-flash-2.0（SiliconFlow） | 快速核验兼对抗（本稿新厂商） | 44.6 | 7,227 | Major revision (pre-submission) | 无，No P0 remains |
| ByteDance | Seed-OSS-36B-Instruct（SiliconFlow） | 独立核验（本稿新厂商） | 87.9 | 5,387 | Accept (with minor revisions) | 无，No P0 remains |

五家全部实质回复，finish_reason 均为 stop，失败 0。五家一致判 No P0 remains。厂商数 5 家（DeepSeek、Moonshot、Zhipu、inclusionAI、ByteDance），其中 Kimi、Ling、Seed 三家未参与 Safety Science v0.33 轮，满足门 B 至少 3 家不同厂商独立作答要求。

## 二、四问回答要点

1. 贡献一句话：五家均确认贡献为 2014 至 2024 年 29 个有有效数据欧洲国家、13 类作业环境、非致死（D_GE4）与致死（FAT）双口径的跨国构成测量审计，含同国同年配对差、不确定性区间、稳健性与外部官方复算，证据与摘要、正文、Table 1 至 Table 6 一致。
2. 比最笨合理基准强多少：五家均认为明显强于 Eurostat Statistics Explained 的 EU 合计表与单纯国别份额表。增量包括国家中位与离散度、同国同年致死减非致死配对差与 bootstrap 区间、Wilson 与 Newcombe 区间、30 组阈值网格、留一国家、双分母、四种多重校正、外部 19 项已发表百分比复算与 `hsw_mi08` 跨表总数全等、EU27 2024 排序相关 0.9835 与 0.9665，以及三类致死高发场所合并份额。
3. 结论是否超出证据：五家均认为未超出。稿件反复写明构成而非发生率或个体风险、不写因果与干预效果、未检出不等于等价并给出最小可检变化 2.63 与 4.80 个百分点、小死亡计数与 NINFO 逐项披露、竞争性解释与局限集中写明。
4. JOSE 是否送审与接收：五家均认为 scope 命中 Accidents 与 Health & Safety at Work，会送审。格式项（摘要 197 词且四标签、关键词 7、正文 7,989 词不超过 8,000、25 条 NLM 文献含 4 条 JOSE 本刊自引、6 表 5 图注、双匿名、STROBE 与生成式 AI 声明）逐项通过。DeepSeek 指出连续行号与图片 alt text 无法从纯文本核实，其中 alt text 为投稿要求项，将在投稿包随图提供。

## 三、对 Safety Science 退稿根因的验证

Safety Science 退稿原话两点：lack of sufficient novelty 与 results too premature。五家一致认为 JOSE v1 是实质升级而非原稿换刊重排：U1 外部复算 19 项官方已发表百分比与 4 项跨表总数，U2 新增 1,404 行 Wilson 与 1,118 行 Newcombe 区间及 R1 至 R5 规则，U3 30 组阈值、留一、双分母与 BH/Holm/Bonferroni 并列，U4 主张强度阶梯与作业场所实践含义，U5 四条 JOSE 本刊自引，U1 至 U5 共 359 项断言 0 失败。GLM-5.3 对新颖性判为部分缓解（描述性核心未变，属可辩护的 JOSE 口径增量），对其余四家与主审判断均认可。

## 四、逐条裁决

### P0

无。五家均明确 No P0 remains。

### P1（采信，v2 必须修改）

1. **P1-1 断序列旗标计数口径不一致（DeepSeek、GLM-5.3 同提）**。DeepSeek 与 GLM 指出 298 − 36 = 262 与稿件 “264 excluding flagged” 不符，且正文 36、27/28、28 pairs all break-flagged 三处并存。核实：`wrkenv_panel.csv` 中 `flag_b_pair` 共 36 个国年（2017 年 3、2019 年 1、2020 年 29、2022 年 1、2023 年 2），其中落在 298 个有效配对国年内的为 34 个（2020 年 27 个，其他年份 7 个），另 2 个旗标国年 BE 2020 与 SE 2020 不在有效配对样本内。298 − 34 = 264，298 − 28 = 270，298 − 28 − 7 = 263，三个剔除后样本量与 U3 冻结结果一致。§3.3 与 Figure 3 图注的 27 of 28 正确，Table 1 的 “36 paired country-years”、§3.1 的同句与 §3.6 与 Table 4 的 “2020 (28 pairs, all break-flagged)” 需改。裁决采信。v2 统一为：36 个旗标国年（其中 29 个在 2020），298 个有效配对国年中 34 对被旗标（2020 年 27 对，其他年份 7 对，另 2 个旗标国年 BE 与 SE 不在有效配对样本），2020 年为 28 对中 27 对被旗标。修改位置：Table 1 断序列旗标行、§3.1 第 93 行句、§3.6 第 123 行括注、Table 4 第 365 行行名与表注。数字 264、270、263 不变，主结局数字不变。
2. **P1-2 Figure 1 的 2024 FAT ≥ 20 分支标签与阈值口径（GLM-5.3 提出，DeepSeek P1 同源计算）**。核实：Figure 1 图面写 “2024 restricted fatal sample (FAT ≥ 20 fatal accidents in 2024) 22 countries | 22 paired country-years”，而 Table 1 与 §2.2 的 clean_fat 口径为 13 类致死合计不低于 20 且 NINFO 不高于 20%，按 13 类合计 ≥ 20 在 2024 年 28 个有效 FAT 国中为 20 国，经 NINFO 过滤后 clean_fat 为 17 国，complete pairs 为 15。22 对应报告致死总数（TOTAL）≥ 20（Table 4 的 reported fatal total ≥ 20，22 pairs）。同时 Table_S1_codebook 与 `build_wrkenv_panel.py` 的 clean_fat 用 reported fatal total ≥ 20，与稿件与 Additional file 前言的 13-category fatal sum ≥ 20 文字不一致。复算显示两种阈值在全部 341 行上给出的 clean_fat 集合完全一致（2024 年均为同样 17 国），所有结果数字不变。裁决采信。v2 须重出 Figure 1 并改图注，标签写明所用阈值是报告致死总数还是 13 类致死合计，并统一 clean_fat 阈值文字（建议在稿件与 codebook 统一为报告的规则，或写明两种阈值在本数据给出同一 clean_fat 集合），同步 STROBE 与 Additional file 1。
3. **P1-3 §3.8 的分母对照 9.30 缺少样本口径（GLM-5.3 提出）**。核实：U3 `D_denominator` 的 2024 complete pairs（n = 15）报告总计分母 CON 差值为 9.3，13 类分母为 10.4，差 1.1 个百分点。Table 4 的 2024 reported-total denominator 为全有效 n = 28 的 +9.02。稿件 §3.8 写 “maximum difference of 1.10 points (2024 CON 10.40 vs 9.30)” 未写样本。裁决采信。v2 改为明确写 15 个 complete pairs 口径，并指向 Table 4 的 n = 28 值 +9.02。
4. **P1-4 类别检验负相关与 BH q 的说明（Kimi 提出）**。核实：§2.3 写明类别层检验为探索性并按 13 类计算 BH q，但未写明 13 类份额在国年内合计为 100% 导致类别层检验统计量并非独立。裁决采信为文字补充，不改数字。v2 在 §2.3 或 Limitations 补一句：13 类配对差在国年内和为 0，类别层检验存在负相关，BH q 作探索性描述，Holm 与 Bonferroni 校正并列报告（S25）。
5. **P1-5 其他文字与格式修订（P2 级采信项，随 v2 一并完成）**：摘要最小可检变化句补 post hoc 限定（DeepSeek P2 与 Seed P2 同向）。§2.2 覆盖超 100% 句把 1.00 改为 1.000004 或写明为四舍五入显示（GLM P2-1，实测 UK 2016 cov_ge4 = 1.000004，确在 100% 以上）。§2.4 “ignores within-category dependence across the 13 categories” 改为 “ignores dependence across the 13 categories”（GLM P2-4）。Table 3 表注双括号 “Supplementary Table S11))” 改单括号（GLM P2-8）。§2.2 或 Table 1 补一句说明 D_GE4 与 FAT 各自 298 个有效国年由各自有效性规则得到，两口径数量相同（Kimi P2-1）。§3.9 写明三类合并份额为看到三类同向之后的事后汇总，结论限于描述（Kimi P2-2）。图片 alt text 在投稿包随图提供（DeepSeek P2）。

### 不采信（已在稿内说明或属可选项，不改）

- Kimi P1-1 稀疏致死计数与窄配对样本（15 对）：稿内已量化 145/221 即 65.6% 格子计数小于 5、Wilson 宽度至 20.80 个百分点、限制段写明以区间与范围阅读，属已披露局限，不构成须改缺陷。
- Kimi P1-3 2014 至 2024 变化估计对单国敏感：§3.5 与 §3.8 第 135 行已报 S2 与 S3 留一跨 0 的区间（−0.53 至 +0.02 与 −0.54 至 +0.85），Limitations 亦写明为事后稳健性，不另改。
- Ling P1-1 Table 1 的 FAT 17 与 28 未互证：Table 1 已分行列出 2024 restricted main sample（clean_fat 17）与 2024 full valid sample（FAT 28），§3.1 与 §3.7 亦分别说明，不采信。
- Ling P1-2 2014 complete pairs 17 与 26 的关系：§3.4 写明 2014 complete pairs 17 对与 full valid sample 26 对，Table 1 与 Table 3 Panel B 均列，不采信。
- Seed P1-1 未检出变化须限定为记录构成：§3.5 第 119 行、Discussion 第 157 行与 Conclusions 第 171 行均已写明，不采信。
- Seed P1-2 低计数 FAT 国家对 P1 至 P3 的影响：clean_fat 已排除 13 类致死合计低于 20 的 8 国，低计数国家与 complete pairs 零交集，U2 与 U3 已写明，不采信。
- Seed P1-3 构成和为 100% 须写入 Limitations：Limitations 第 167 行已写明 13 类份额在国年内和为 100%，配对差为构成量而非可加风险，不采信。
- GLM P2-2 bootstrap 区间恰等于四分位距的解释、GLM P2-3 Table 2 Panel B 排序与并列规则、GLM P2-5 与 P2-6 无效国年与 S22 覆盖的列举、GLM P2-7 公共区域致死机制（道路交通事故）与行业差别的非致死漏报联动、DeepSeek 外部验证容差依据（Methods 第 75 行已写按 2026-10-21 修订幅度设定），均为可选深化，本轮不改，避免在无数据直接支持处加入机制推测。
- Ling P2-1 阈值网格图例（§2.5 已写 6 乘 5 设计，S23 另有码表）、Ling P2-2 小计数交叉表（§3.7 已分列 restricted main 与 full valid）、Seed P2-1 摘要补 P1 至 P3 数值（摘要已有 +15.50、+10.40、−19.33）、Seed P2-2 Figure 5 面板字母（图注已定义 A 与 B 为 PUB、C 与 D 为 CON、E 与 F 为 IND），均已在稿内，不采信。

## 五、结论与下一步

- 门 B v1 首轮：5 家不同厂商独立回复，P0 全部为无（No P0 remains）。稿件内容与证据获得五家一致认可，Safety Science 两条退稿根因判为实质回应。按 质量标准.md 第八、九、十三节，修订稿仍须复评确认 P1 改毕与 P0 清零后方可投稿。
- v2 修订必改项：P1-1 断序列旗标计数统一，P1-2 Figure 1 分支标签与 clean_fat 阈值文字统一（重出图），P1-3 §3.8 9.30 样本口径，P1-4 BH 负相关说明，以及 P1-5 所列六项文字修订。
- v2 修订后须重跑：数字对账（更新变动句断言）、STROBE v2 行号锚点、Additional file 1 v2（含 S1 codebook 的 clean_fat 定义与 Figure 1 说明）、门 A v2 校样逐页目检、writing_check 与 gate_text。随后做门 B v2 复评，至少 2 家不同厂商（含至少 1 家未参与 v1 的厂商，候选为 Qwen3.6-35B-A3B 或新厂商）确认 P0 仍为零并逐条判 P1 改毕。其后门 C、writing-gate、paper_quality_gate、公开仓库同步与匿名回读，最后按 JOSE ScholarOne 流程投稿。
- 本轮未改 `Manuscript_en_v1_JOSE.md`、v0.34 稿与其他旧稿、原始数据与阶段 2 结果、STROBE、Additional file 1、图件、投稿包、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-03 保持未完成。

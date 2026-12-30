# 独立对抗自审（Gate B）复评：Eurostat ESAW 作业环境构成与严重度梯度（hsw_ph3_02）JOSE 英文升级稿 v2

- Date: 2026-12-30
- 对象：退稿处理车道 R-03 改投 International Journal of Occupational Safety and Ergonomics（JOSE）的英文升级稿 `Manuscript_en_v2_JOSE.md`（475 行，91,689 字符，92,829 字节，磁盘 SHA-256 2dfa7219…，LF 规范化 SHA-256 dd1206cf…，本轮未改）
- 配套：STROBE 清单 v2（34 子项，Reported 33，N/A 1 为 6b，33/33 = 100%，33/34 = 97.1%），Additional file 1 v2（2,318 行，214,349 字节，S1 至 S25 与 Supplementary Sections S1 至 S3，10 件机读 CSV），门 A 校样 v2 31 页逐页目检 PASS，数字对账 v2 1,426 项 0 失败，创新性实质自评 36/40，paper_quality_gate PASS 100/100
- 提示词：`gateB_en_v2_JOSE_prompt_deepseek.txt`、`_glmsf.txt`、`_qwen.txt`、`_minimax.txt`（各约 11.5 万字符，含 JOSE 期刊要求、研究摘要、退稿语境与 v1 首轮至 v2 修订清单、主要结果锚点、v2 门禁证据、四问与 v1 整改核查格式要求及稿件 v2 全文）
- 原始回复与元数据：`gateB_en_v2_JOSE_<vendor>_raw.json`、`_text.txt` 与汇总 `gateB_en_v2_JOSE_meta.json`
- 构建与收集脚本：`_src/round010_wrkenv/build_gateB_en_v2_JOSE_prompt.py`、`run_gateB_en_v1_JOSE_vendor.py`、`run_gateB_en_v2_JOSE_all.py`、`collect_gateB_en_v2_JOSE_meta.py`

## 一、三家不同厂商独立复评结果（含一家 v1 未参与厂商）

| 厂商 | 模型（接入） | 角色 | 用时（秒） | 回复字符 | 结论 | P0 |
|---|---|---|---:|---:|---|---|
| DeepSeek | deepseek-v4-pro（DeepSeek API） | 主对抗兼复核（v1 参与，Safety Science v0.33 主审） | 329.8 | 6,645 | Minor revision before submission | 无，No P0 remains |
| Zhipu AI | GLM-5.3（SiliconFlow） | 核验兼对抗（v1 参与） | 469.0 | 9,702 | Minor revision (before submission) | 无，No P0 remains |
| Alibaba | Qwen3.6-35B-A3B（SiliconFlow） | 独立对抗（v1 未参与，新厂商） | 92.1 | 7,138 | Minor revision (before submission) | 无，No P0 remains |

三家全部实质回复，finish_reason 均为 stop，成功 3 家，失败 0。三家一致判 No P0 remains，且一致确认 v1 的 P1-1 至 P1-5 均已改毕。v1 首轮五家为 DeepSeek、Moonshot Kimi-K2.6、Zhipu GLM-5.3、inclusionAI Ling-flash-2.0、ByteDance Seed-OSS-36B-Instruct，本轮 Alibaba Qwen3.6-35B-A3B 为 v1 未参与的新厂商，有效厂商 3 家满足修订稿复评至少 2 家且至少 1 家与原审不同厂商的要求。

另注：本轮同时向 MiniMax（`MiniMaxAI/MiniMax-H3`，经 SiliconFlow）发出第 4 家新厂商请求，接口于 0.4 秒返回 HTTP 400，报错 `{"code":20012,"message":"Model does not exist. Please check it carefully."}`，无回复，不计入厂商数，原始失败记录存于 `gateB_en_v2_JOSE_minimax_raw.json` 与 `gateB_en_v2_JOSE_meta.json` 的 minimax 条目。

## 二、四问回答要点

1. 贡献一句话：三家均确认贡献为 2014 至 2024 年 29 个有有效数据欧洲国家、13 类作业环境、非致死（D_GE4）与致死（FAT）双口径的跨国构成测量审计，含同国同年配对差、不确定性区间、稳健性与外部官方复算，证据与摘要、正文、Table 1 至 Table 6 一致。GLM-5.3 另复算 EU27 配对差 29.20−11.59=+17.61、18.79−11.34=+7.45、23.59−36.38=−12.79 全部一致。
2. 比最笨合理基准强多少：三家均认为明显强于 Eurostat Statistics Explained 的 EU 合计表与单纯国别份额表。增量包括国家中位与离散度、同国同年致死减非致死配对差与 bootstrap 区间、Wilson 与 Newcombe 区间、30 组阈值网格、留一国家、双分母、四种多重校正、外部 19 项已发表百分比复算与 `hsw_mi08` 跨表总数全等、EU27 2024 排序相关 0.9835 与 0.9665，以及三类致死高发场所合并份额。Qwen 指出配对对比采用中位而非计数加权或 Dirichlet-multinomial 模型，稿件已透明写明该局限。
3. 结论是否超出证据：三家均认为未超出。稿件反复写明构成而非发生率或个体风险、不写因果与干预效果、未检出不等于等价并给出最小可检变化 2.63 与 4.80 个百分点、小死亡计数与 NINFO 逐项披露、竞争性解释与局限集中写明。
4. JOSE 是否送审与接收：三家均认为 scope 命中 Accidents 与 Health & Safety at Work，会送审。格式项（摘要 199 词且四标签、关键词 7、正文 7,955 词不超过 8,000、25 条 NLM 文献含 4 条 JOSE 本刊自引、6 表 5 图注、双匿名、STROBE 与生成式 AI 声明）逐项通过。GLM-5.3 复算摘要约 193 至 200 词且不超 200 词上限。

## 三、对 v1 五家意见与 Safety Science 退稿根因的验证

三家一致认为 JOSE v2 相对 v0.34 是实质升级而非原稿换刊重排：U1 外部复算 19 项官方已发表百分比与 4 项跨表总数，U2 新增 1,404 行 Wilson 与 1,118 行 Newcombe 区间及 R1 至 R5 规则，U3 30 组阈值、留一、双分母与 BH 与 Holm 与 Bonferroni 并列，U4 主张强度阶梯与作业场所实践含义，U5 四条 JOSE 本刊自引，U1 至 U5 共 359 项断言 0 失败。Safety Science 两条退稿根因（lack of sufficient novelty 与 results too premature）被判为实质回应。Qwen 判新颖性为增量式（描述性审计加严谨误差界），但方法完整性与透明局限处理达到 JOSE 可发表测量审计水平。GLM-5.3 认为核对完整性与不确定性构成贡献本体。

## 四、v1 P1-1 至 P1-5 整改核查

| 条目 | DeepSeek | GLM-5.3 | Qwen | 核查锚点（v2 行号与表） |
|---|---|---|---|---|
| P1-1 断序列旗标计数统一 | Fixed | Fixed | Fixed | §3.1 L93，Table 1 L269，§3.6 L123，Table 4 行 L364 与 L365 与表注 L371（298 − 34 = 264，298 − 28 = 270，298 − 28 − 7 = 263，36 个旗标国年，34/298，2020 年 27 of 28，BE 与 SE 2020 在外） |
| P1-2 Figure 1 分支标签与 clean_fat 阈值 | Fixed | Fixed | Fixed | §2.2 L55 等价说明，Table 1 表注 L275，Figure 1 图注 L467（22 与 20 与 17 分支，341 国年同一 clean_fat 集合，DK 与 IE） |
| P1-3 §3.8 分母对照样本口径 | Fixed | Fixed | Fixed | §3.8 L139（15 complete pairs 1.10，2024 CON 10.40 vs 9.30，全有效 28 对 +9.02，Table 4 L355） |
| P1-4 类别负相关与 BH 说明 | Fixed | Fixed | Fixed | §2.3 L59，Limitations L167，§3.8 L137（BH 9/13 与 8/10，Holm 与 Bonferroni 6 与 7） |
| P1-5 六项文字修订 | Fixed | Fixed | Fixed | 摘要 L13 post hoc，§2.2 L55 的 1.000004，§2.4 与 Limitations 的 dependence across the 13 categories，Table 3 表注 L335 单括号，§2.2 与 §3.1 同一 298 国年，§3.9 L143 post hoc |

三家均明确 v2 修订未引入新的 P0 错误。GLM-5.3 另做多组复算（341=31×11，221=17×13，325=25×13，364=28×13，1,404 与 1,118 行数，1,498/2,602=57.57%，620,792/2,024,226=30.67%，3,322/3,298−1=0.73%，Table 6 中位死亡总数 42，多国 Wilson 区间复算）全部通过。

## 五、逐条裁决

### P0

无。三家均明确 No P0 remains。

### v3 必须修改（采信为 P1）

1. **§3.4 2024 年 HOM_IN、SPRT、OTH 的配对计数括注口径（GLM-5.3 P1-1）**。§3.4 写 "(3 of 12 pairs)"、"(3 of 11)"、"(1 of 11)"，Table 3 的 +/− 栏按定义为 higher/lower 对数，对应 L327 的 3/12、L328 的 3/11 与 L333 的 1/11，三行 n 均为 15 对（分别有 0、1、3 对并列），括号里的 12、11、11 实为 lower 对数，不是可比较总对数，与稿件其余处 "x of 15 pairs" 的写法不一致。裁决采信，v3 改写为明确总对数的写法（例如 higher in 3 and lower in 12 of 15 pairs，SPRT 与 OTH 同式），数字与结论不变。该项由 GLM-5.3 提出，DeepSeek 与 Qwen 未提出异议。
2. **公开仓库同步（GLM-5.3 P1-2）**。Data availability 声明指向公开仓库，而仓库当前仅含 Safety Science v0.33 快照，JOSE v2 材料（稿件、Additional file 1 v2、STROBE v2、S20 至 S25 与更新后 README）尚未同步。核实属实，属既定待办的投稿前操作项。裁决采信，列入 v3 之后、投稿前的必做步骤，完成同步与匿名无令牌回读后才可投稿。

### v3 采纳的小修（P2 级，文字或交叉引用）

3. **§3.8 报告总计分母下 13 类排序句（DeepSeek P2-2）**。§3.8 写 "Under the reported-total denominator the 13-category rank order was identical in both years and both severity categories (Spearman ρ = 1.000)"，与 §3.2、Table 2 表注 L315 及 `results_stage2.json` 的 `rank_consistency` 不符：2024 D_GE4 1.000，2024 FAT 0.988，2014 D_GE4 0.995，2014 FAT 1.000。裁决采信，v3 按四组实测值改写，不写完全相同。
4. **Table 1 表注交叉引用（GLM-5.3 P2-2）**。表注把 2024 restricted main sample 的 NINFO 中位 0.32% 与 0.00% 指向 "Section 3.2 and Supplementary Table S17 Panel E"，但 §3.2 无此二值。裁决采信，v3 校正交叉引用（只引 Supplementary Table S17 Panel E 或补入正文）。
5. **§3.2 中位差 1.11 与 3.76（GLM-5.3 P2-1）**。GLM-5.3 用表中已四舍五入的中位复算得 1.12 与 3.77，属舍入差。裁决：以未舍入冻结结果为准，核对 `results_main_restricted_v09.json` 的 `vs_full_sample` 字段后决定是否加注说明，主数字不改。
6. **计数加权两种方案桥接句（GLM-5.3 P2-3）**。Table 4 的配对差按死亡总数加权，Table 5 的份额按各严重度 13 类合计加权，两表注已分别定义。裁决采纳在 v3 补一句桥接说明，非阻断。
7. **参考文献小疵（GLM-5.3 P2-5）**。ref 5 页码、ref 21 文章编号、ref 4 访问日期待逐条核对 PubMed 记录后在 v3 小修。

### 不采信或留待投稿时处理

- **DeepSeek P2-1 §3.4 "all q = 0.0006"**：核对 `results_stage2.json` 的 `diff_fat_minus_ge4/2024`，IND、CON、PUB 的 `q_wilcoxon_bh` 均为 0.0006（该样本 n=28），稿件与冻结结果一致。DeepSeek 用 Table 4 三个 p 值按自己的 BH 重算得约 0.0026，属 BH 家族口径与冻结实现不同。裁决：不改数字，v3 可在句末标明 q 取自 13 类 BH 家族结果文件。
- **DeepSeek P2-3 S3 的 90% 与 95% bootstrap 区间相同**：核对 `results_change_restricted_v027.json` 的 `restricted_panel/FAT/categories/CON`，`ci95_pp` 与 `ci90_pp` 均为 −4.95 至 4.15（n=13 百分位 bootstrap 端点重合），稿件与冻结结果一致。裁决：不改数字，v3 可加一句说明端点重合。
- **Qwen P2-1 Newcombe 区间定位**：§2.4 已写 descriptive approximation 与 ignores dependence across the 13 categories，Limitations 亦有负相关说明。不改，保留。
- **Qwen P2-2 人体工效学或工位设计联系段**：与 v1 不采信机制推测同理，避免在无数据直接支持处加入机制推断。不采信，Discussion 的实践含义限于记录与检查清单语境。
- **Qwen P2-3 Table 3 表注括号一致性**：v2 已改单括号，属排版核验项，v3 校样复核即可。
- **GLM-5.3 P2-4 图片 alt text 与声明顺序**：alt text 在投稿包随图提供，声明顺序按 T&F 投稿系统字段提交，不属稿内缺陷，留待投稿时办理。

## 六、结论与下一步

- 门 B v2 复评：3 家有效厂商独立回复（DeepSeek deepseek-v4-pro、Zhipu GLM-5.3、Alibaba Qwen3.6-35B-A3B，其中 Qwen 为 v1 未参与的新厂商），3 家一致 No P0 remains，一致判 Minor revision before submission，一致确认 v1 的 P1-1 至 P1-5 全部改毕。
- v3 修订必改项：§3.4 三处配对计数括注（GLM P1-1），以及可并入 v3 的小修（§3.8 排序句、Table 1 表注交叉引用等）。公开仓库同步与匿名回读为投稿前必做操作项（GLM P1-2）。
- 下一步：v3 小修并重出数字对账、STROBE v3、Additional file 1 v3（若文字变动影响行号或引用）与门 A v3 校样，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步和匿名回读，最后按 JOSE ScholarOne 流程投稿。
- 本轮未改 `Manuscript_en_v2_JOSE.md`、v1 稿与旧稿、原始数据与阶段 2 结果、STROBE v2、Additional file 1 v2、图件、投稿包、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-03 保持未完成。

# 门禁核验 v0.23

- 稿件：`Manuscript_draft_v0.23.md`（448 行，6 表，5 图注，21 条文献，摘要 197 词，99,457 字符，较 v0.22 多 5,930 字符），v0.22 原稿保留未改。
- 回应 `对抗自审_v021.md` 的 P1-1（最小可检变化与等效界）与 P1-2（随机效应 logit 模型与小计数合并分析），数据来自阶段 2 的两份分析文件：
  - P1-1：`analyze_mdc_equiv_v023.py` → `results_mdc_equiv_v023.json`（260 项断言 0 失败）与 `最小可检变化与等效界_v023.md`。口径：25 个两年均入主样本国家对，13 类合计分母，双侧 alpha 0.05，80% 功效，Normal(delta, s) 设计模型，Wilcoxon 模拟 2000 次（种子 20261226），配对 t 解析式与精确符号检验为对照，alpha 0.05/13 为 Bonferroni 参照，90% bootstrap 区间（种子 20261224）端点作为 TOST 最小等效界。结果：S2 D_GE4 工业场地 MDC_W 2.42 个百分点（Bonferroni 3.48，MDC_t 2.28，MDC_sign 9.63，等效界 2.14），S3 FAT 建筑工地 MDC_W 7.24（Bonferroni 10.28，MDC_t 6.69，MDC_sign 28.31，等效界 5.71），观测中位 -0.53 与 +1.50，95% 区间 -2.71 至 1.34 与 -2.05 至 10.23，90% 区间 -2.14 至 0.89 与 -1.32 至 5.71。
  - P1-2：`analyze_re_logit_v023.py` → `results_re_logit_v023.json`（476 项断言 0 失败）与 `随机效应logit模型_v023.md`。模型：DL 随机效应 logit 合并份额（零格 Haldane 0.5 校正）、二项-正态随机截距 logistic 模型（80 节点自适应 Gauss-Hermite 最大似然，直接用国家计数）、配对 DL log OR 与共同 OR 的配对随机截距 logistic 模型。主结果：2024 年主口径 FAT 的 PUB DL 28.86%（25.87 至 32.06）、CON 20.12%（17.27 至 23.30）、IND 22.83%（19.32 至 26.77），ML 合并为 28.24%、19.38%、21.20%，2024 年全有效 28 国 DL 为 29.49%、22.53%、22.75%，2014 年主口径 DL 为 31.82%、18.66%、21.49%（见 Table S15），配对 log OR：2024 主配对 15 对 PUB OR 2.69（2.25 至 3.22）、CON OR 2.86（1.94 至 4.21）、IND OR 0.42（0.32 至 0.56），RE-logit 共同 OR 为 2.79、2.26、0.42，稀有类别零格校正抬高 DL 份额（2024 主 FAT HLTH DL 1.79% 对 ML 0.36%），三个稀有类别 tau 落边界（2024 主 FAT SPRT 与 HPR、2014 主 FAT HLTH）。
- 稿件并入（新增段落后 v0.23 共 448 行）：
  - 摘要：在 no change was detected 句后补 (minimum detectable change 2.42 and 7.24 points)，摘要 197 词（≤200）。
  - §2.3 统计方法：新增最小可检变化与等效界段（Normal(delta, s) 设计模型、n = 25、双侧 α = 0.05、80% 功效、Wilcoxon 2000 次模拟种子 20261226、配对 t 与精确符号检验、Bonferroni α = 0.05/13、90% bootstrap 区间等效界）与随机效应 logit 段（DL 合并份额、二项-正态随机截距 logistic 模型、配对 DL log OR 与共同 OR 配对 logit 模型）。
  - §2.4：补 post hoc 最小可检变化说明并指向 Supplementary Table S16。
  - §3.4：新增配对随机效应 OR 段（2024 主配对 15 对 PUB OR 2.69、CON OR 2.86、IND OR 0.42，AGR 3.78、SERV 0.21、HLTH 0.22，共同 OR 模型 2.79、2.26、0.42，2014 与全有效样本同向）。
  - §3.5：新增最小可检变化与等效界段（MDC_W 2.42 与 7.24，Bonferroni 3.48 与 10.28，MDC_t 2.28 与 6.69，MDC_sign 9.63 与 28.31，90% 区间 -2.14 至 0.89 与 -1.32 至 5.71，等效界 2.14 与 5.71，明确 no change was detected 不等于 unchanged 或 equivalent to zero）。
  - §3.7：新增随机效应 logit 合并份额段（2024 主口径 FAT PUB 28.86%、CON 20.12%、IND 22.83% 对中位 29.63%、17.72%、22.50%，ML 28.24%、19.38%、21.20%，全有效 29.49%、22.53%、22.75%，2014 主口径，稀有类别零格校正与 tau 边界说明）。
  - Limitations：补随机效应 logit 份额与中位同向、稀有类别校正与边界敏感性一句，补 80% 功效最小可检变化约 2.42 与 7.24 个百分点、未检出不能排除更小变化的限制句。
  - Data availability：补充材料导览改为 seven data and table file groups，补 Table S15 与 Table S16 两个文件，表号范围改为 S11 to S16，仓库快照改为 v0.23。
- 新增补充表：`Eurostat_WorkEnv_Supplementary_Table_S15.md`（20,233 字符，8 个合并份额块 × 13 类 + 4 个配对 OR 块 × 13 类）与 `Eurostat_WorkEnv_Supplementary_Table_S16.md`（5,453 字符，Panel A 四项摘要 + Panel B 两个严重度各 13 类 MDC 与等效界）。
- 机器核对：`make_v23.py` 断言 0 失败（`make_v23_check.json`，chars 99,457，lines 448，abstract_words 197），`check_v23.py` 674 项 PASS 0 失败（在 v0.22 的 595 项基础上更新 v0.23 锚点并加入 S15 与 S16 逐行核对与 MDC/RE-logit 数字对账）。
- 门禁：writing_check 稿件（83,800 字）、Table S15（15,489 字）与 Table S16（4,262 字）均通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），gate_text 三文件均 FAIL 0 / WARN 0，writing-gate 稿件 PASS（AI 率 40.2 low，无阻断无警告）、S15 PASS（AI 率 13.6 low，无阻断无警告）与 S16 PASS（AI 率 51.5 low，无阻断无警告）。
- 未改：v0.22 及更早原稿、表 1 至表 6、图件 1 至 5 源文件、阶段 2 原数据与结果、文献 1 至 21、Table S11 至 S14 内容、STROBE 清单、公开仓库、台账与投稿锁，未推飞书。
- 下一步：STROBE 清单更新 v0.23、公开仓库同步 v0.23、门 B 复评 v0.23，随后 Safety Science 排版、门 A 逐页目检、门 C、paper_quality_gate 与投稿。

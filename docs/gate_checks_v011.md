# 门禁核验 — Manuscript_draft_v0.11（round-010 候选 1，Eurostat ESAW 作业环境 hsw_ph3_02）

- Date: 2026-12-24
- 稿件: `Manuscript_draft_v0.11.md`（438 行，6 表，5 图注，21 条文献，摘要 200 词，84,269 字符）
- 补充材料: `Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md`（本轮未改）
- Builder: `_src/round010_wrkenv/make_v11.py` → `make_v11_check.json`（断言 0 失败）
- 本轮修订（回应 对抗自审_v010.md 的 P0-1 与文字级 P1/P2）:
  - P0-1 单一主层级：主汇总为未加权国家中位，主分母为 13 类合计，主配对差估计为 B1（致死 13 类合计不少于 20 的 20 对）。计数加权 contributing-country 聚合、reported-total 分母、complete-report 子集、全样本配对差 A、重复观测模型、随机效应合并、Dirichlet 收缩与部门构成调整全部标为敏感性或补充材料。§2.3、§3.4、§3.5、§3.6、讨论、Limitations 与 Table 3 Panel B 标题及表注同步；摘要 200 词。
  - P1-4 取数日期统一为 2026-12-24（Table 6 表注由 2026-12-21 更正）
  - P1-5 术语统一：uninformative share → no-information share（正文、Table 6 标题、Panel A/B 列头与表注）
  - P1-6 European aggregate → contributing-country aggregate（摘要后正文、§3.6 标题、Table 5 标题、讨论）
  - P1-7 部门构成调整稳健性说明：讨论与 Limitations 补充小计数国家位移最大（IS 19.49、MT 15.08 点）、跨国合并权重由记录事故计数主导、回归调整 FAT CON 中位 OLS 26.59% 与 WLS 23.06% 不稳定
  - P2-3 novelty 句改 we did not identify
- `check_numbers_v11.py`: FAILURES 0（322 项 PASS；新增 v0.11 层级、日期、术语、标签、部门稳健性数字断言）
- `writing_check.py`: 稿件通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无）
- `gate_text.py`: FAIL 0 / WARN 0（可交付）
- `writing-gate.py`: 稿件 PASS（AI 率 41.2 low，无阻断项、无警告项）
- 未改: v0.10 原稿、表 1 至表 2 其余内容、表 4 至表 6 数值、图件 1 至 5、补充材料、阶段 2 原数据与结果、文献 1 至 21、公开仓库、台账与投稿锁、未推飞书
- 未做（留待下一轮 v0.12）: P1-1 Table 6 扩至全部 13 类（或补全类别表 + Wilson 区间）、P1-2 Table S1 码本、P1-3 Figure 5 加 Wilson 区间或改小倍数、P2-1 原始国家基准表、P2-2 压缩 S5/S6；STROBE 清单更新到 v0.11 行号、公开仓库同步 v0.11、Safety Science 排版、门 A 逐页目检、门 C 与 paper_quality_gate、投稿

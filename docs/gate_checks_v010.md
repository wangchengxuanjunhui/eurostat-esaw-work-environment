# 门禁核验 — Manuscript_draft_v0.10（round-010 候选 1，Eurostat ESAW 作业环境 hsw_ph3_02）

- Date: 2026-12-24
- 稿件: `Manuscript_draft_v0.10.md`（438 行，6 表，5 图注，21 条文献，摘要 200 词，82,977 字符）
- 补充材料: `Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md`（189 行，26,164 字符，表 S2 至 S9 共 8 张表与 Supplementary Section S1 与 S2）
- Builder: `_src/round010_wrkenv/make_v10.py` → `make_v10_check.json`（断言 0 失败）。`_src/round010_wrkenv/make_supp_v10.py` → `make_supp_v10_check.json`（断言 0 失败）
- 本轮修订（回应 对抗自审_v08.md 的 P0-1 与 P1-1）:
  - P0-1（砍估计量层级）：主文只保留未加权国家中位、计数加权聚合两个构成汇总，以及配对差的两个并列主估计 A（全样本中位）与 B1（致死 13 类合计不少于 20 的 20 对）（Table 3 Panel B）。重复观测模型（国家整群 OLS、GEE、混合模型）、随机效应 logit 合并份额、Dirichlet 多项收缩与部门构成调整及回归敏感性移入补充材料（Supplementary Section S1、S2 与 Tables S7、S8、S9）。Table 2 Panel C 从主表移除转为 Table S8。旧 §3.7 删除、旧 §3.8 改为 §3.7、旧 §3.9 删除。§2.3 精简。摘要 200 词（删去随机效应合并份额并列为并列汇总的措辞与数值，补 2014 年 26 国一句，末句改为 differed.）。
  - P1-1（旧表 3 与表 4 移补充材料并重编号）：旧 Table 3 转 Table S5，旧 Table 4 转 Table S6。主文表重编号为 1 至 6：旧 5 转 3、旧 6 转 4、旧 7 转 5、旧 10 转 6。旧 8 转 S7，旧 9 转 S9。正文、表注、讨论、局限与结论中的表号、章节号与补充表号已同步（Table S5、S6、S7、S8、S9 引用到位）。
  - 未改: v0.9 原稿、表 1 与表 2 其余内容、图件 1 至 5、阶段 1 与阶段 2 原数据与结果、文献 1 至 21、旧补充文件 S2 至 S4（新文件保留其内容）、公开仓库、台账与投稿锁
- `check_numbers_v10.py`: FAILURES 0（306 项 PASS。旧 v0.9 检查按内容迁移更新至补充材料并新增 v0.10 结构与措辞检查）
- `writing_check.py`: 稿件通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无）。补充文件通过（同项均为 0）
- `gate_text.py`: FAIL 0 / WARN 0（可交付）
- `writing-gate.py`: 稿件 PASS（AI 率 45.6 low，无阻断项、无警告项）。补充文件 PASS_WITH_WARN（AI 率 64.0 medium，内容以表格与从主文迁出的段落为主，无阻断项）
- 未做（留待下一轮）: STROBE 清单更新到 v0.10 行号、公开仓库同步 v0.10 与补充 S5 至 S9、Safety Science 排版、门 A 逐页目检、门 C 与 paper_quality_gate、投稿

# 门禁核验 — Manuscript_draft_v0.9（round-010 候选 1，Eurostat ESAW 作业环境 hsw_ph3_02）

- Date: 2026-12-24
- 稿件: `Manuscript_draft_v0.9.md`（561 行，10 表，5 图注，21 条文献，摘要 200 词）
- Builder: `_src/round010_wrkenv/make_v09.py` → `make_v09_check.json`（断言 0 失败，较 v0.8 增 7,276 字符）
- 本轮修订（回应 对抗自审_v08.md 的 P0-2、P0-3、P1-2、P1-3）:
  - P0-3（国家层面紧凑表进正文）：并入 `Table_10_country_level_2024.md` 全文为正文 Table 10（Panel A FAT 28 国：报告合计与 13 类合计致死数、无信息份额、PUB/CON/IND 份额与 Wilson 95% 区间，13 类合计不足 20 起 8 国标 dagger。Panel B D_GE4 28 国：13 类合计、无信息份额与三类份额 Wilson 区间），并在 §3.2 引用。
  - P0-2（Reporting guideline 现在时）：改为 the completed STROBE checklist is provided as a supplementary file with this submission，删去 will accompany。
  - P1-2（已分类类别内部份额措辞）：摘要改为 Shares of the 13 classified working-environment categories used the 13-category sum...。§2.1 增句写明除另有说明外份额指 13 个已分类作业环境类别内部的构成、不是全部报告事故的百分比。讨论同句改写。
  - P1-3（部门调整样本量与稳定性）：§3.9 增句报告部门计数覆盖 2014 年 26 国、2024 年 28 国，部门合计/面板合计比值中位 1.00、最小 0.96（FAT 2024）、无国低于 0.95。2024 年观察与调整后 FAT 份额中位绝对位移 CON 3.58、IND 1.89、PUB 2.91 百分点，最大单国位移 IS CON 19.49、DK IND 10.27、MT PUB 15.08 百分点，Spearman 相关 0.777/0.902/0.926。
- 未处理（留 v0.10）: P0-1 砍估计量层级（GEE、混合模型、Dirichlet 收缩、随机效应合并份额、部门回归移补充材料），P1-1 表 3 与表 4 移补充材料并重编号。STROBE 清单仍对应 v0.8 行号，待 v0.10 定稿后更新。
- `check_numbers_v09.py`: FAILURES 0（269 项 PASS，继承 v0.8 全部 257 项（表数改 10），新增 12 项 v0.9 对账）
- `writing_check.py`: 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无）
- `gate_text.py`: FAIL 0 / WARN 0（可交付）
- `writing-gate.py`: PASS（AI 率 46.9 low，无阻断项、无警告项）
- 未改: v0.8 原稿、表 1 至表 9、图件 1 至 5、阶段 1 与阶段 2 原数据与结果、文献 1 至 21、补充表 S2 至 S4、公开仓库、台账与投稿锁

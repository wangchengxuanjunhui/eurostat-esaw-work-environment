# 门禁核验 — Manuscript_draft_v0.4（round-010 候选 1，Eurostat ESAW 作业环境 hsw_ph3_02）

- Date: 2026-12-24
- 稿件: `Manuscript_draft_v0.4.md`（456 行，10 表 4 图注，21 条文献，摘要 199 词与 v0.3 逐字一致）
- Builder: `_src/round010_wrkenv/make_v04.py` → `make_v04_check.json`（断言 0 失败：header v0.4、摘要 199 词不变、10 表 4 图注、Table S1 正文 4 处引用、§3.7 与 §3.8 在位、Table 8 至 10 引用、新数字与四份结果 JSON 对账）
- 本轮修订（并入阶段 2 对 对抗自审_v02.md 的四项回应）：P1-A 小死亡计数建模（§3.8），P1-B 重复观测建模（§3.7 与 Table 9），P1-C 离散度指标（§3.6 与 Table 8），P1-D 完整报告子集并列主表（§3.8 与 Table 10）。方法 §2.3 补一段口径说明，讨论补一段敏感性论证，Limitations 原句的 natural extension 改写为已做敏感性分析的陈述。v0.3 原稿保留未改。
- `check_numbers_v04.py`: FAILURES 0（136 项 PASS：摘要 199 词、21 条文献、10 表、4 图注、3 条 Safety Science 本刊自引。另与 results_dispersion_v03.json、results_repeated_v05.json、results_smallcount_v04.json、results_complete_reporting_v06.json 逐项对账）
- `writing_check.py`: 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无）
- `gate_text.py`: FAIL 0 / WARN 0（可交付）
- `writing-gate.py`: PASS（AI 率 36.8 low，无阻断项、无警告项）
- 未改: v0.3 原稿、阶段 1 与阶段 2 原数据与结果、图件、文献 1 至 21、公开仓库、台账与投稿锁

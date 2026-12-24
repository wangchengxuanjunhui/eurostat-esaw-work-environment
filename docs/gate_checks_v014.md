# 门禁核验 — Manuscript_draft_v0.14（round-010 候选 1，Eurostat ESAW 作业环境 hsw_ph3_02）

- Date: 2026-12-24
- 稿件: `Manuscript_draft_v0.14.md`（508 行，7 表，5 图注，21 条文献，摘要 200 词，93,422 字符）
- 补充材料: `Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md`（192 行，28,698 字符，新增 Supplementary Section S3；旧版备份 `_src/round010_wrkenv/supp_S2_S9_pre_v014.md`）
- Builder: `_src/round010_wrkenv/make_supp_v14.py` → `make_supp_v14_check.json`（断言 0 失败）、`_src/round010_wrkenv/make_v14.py` → `make_v14_check.json`（断言 0 失败）
- 本轮修订（回应 对抗自审_v013.md 的 P1 三项与 P2-2）:
  - P1-1 正文新增 Table 7：2024 年 28 国 × 8 个领先类别（IND、SERV、PUB、CON、HLTH、AGR、HOM_IN、SPRT）的 FAT 与 D_GE4 份额与 Wilson 95% 区间，含 reported total、13-cat sum、no-information share 三列分母；全部单元格由 `table_s10_all13_data.json` 程序化断言一致（28 行 × 2 面板），其余 5 类与全部 13 类见 Table S10。§3.2 增 Table 7 引用。8 个类别按 2024 年两严重度中位份额的合并排名选出。
  - P1-2 讨论 §4 首段改以主估计 B1 领先（+15.07、+9.60、−18.03 百分点），全样本 A（+13.95、+10.86、−16.70）标为 sensitivity estimator；§4 第二段的 country medians 改为 full-sample median estimator A。
  - P1-3 压缩 §2.3 与 §3.5：§2.3 的估计量与敏感性定义移入补充材料新增的 Supplementary Section S3（make_supp_v14.py 写入）；§3.5 敏感性段落由 3,352 字符压缩至 2,320 字符，主要数值保留在正文与 Table 4。
  - P2-2 Table 6 表注末尾增 Denmark（reported total 32、13-category sum 15、no-information share 53.1%）与 Ireland（29、4、86.2%）分母说明。
  - P2-1 Figure 5 加须线后仍偏密，本轮未改图，留待下一轮（小倍数或更清晰的区间区分）。
- `make_v14.py`: 断言 0 失败（摘要 200 词，7 表，5 图注，Table 7 两面板各 28 行且逐格与 JSON 一致，讨论 B1 先于 A，Table 6 注 DK/IE）
- `check_numbers_v14.py`: FAILURES 0（360 项 PASS）
- `writing_check.py`: 稿件通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），补充文件通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无）
- `gate_text.py`: FAIL 0 / WARN 0（可交付）
- `writing-gate.py`: 稿件 PASS（AI 率 43.8 low，无阻断项、无警告项）。补充文件 PASS_WITH_WARN（AI 率 64.1 medium，超 60 警告阈值，无阻断项）
- 未改: v0.13 原稿、表 1 至表 6 数值、图件 1 至 5、阶段 2 原数据与结果、文献 1 至 21、公开仓库、台账与投稿锁、未推飞书
- 未做（留待下一轮）: Figure 5 可读性（P2-1）、STROBE 清单更新 v0.14（Table 7 与行号）、公开仓库同步 v0.14、门 B 复评 v0.14、Safety Science 排版、门 A 逐页目检、门 C、paper_quality_gate 与投稿

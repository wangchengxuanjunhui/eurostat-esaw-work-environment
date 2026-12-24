# 门禁核验 v0.15

- 稿件：`Manuscript_draft_v0.15.md`（507 行，7 表，5 图注，21 条文献，摘要 190 词）
- 主口径改为阶段 2 v0.9 受限主样本：主 D_GE4 = 有效且无信息份额 ≤ 0.20（2024 n=25，2014 n=23）；主 FAT = 有效且无信息份额 ≤ 0.20 且 FAT 的 13 类合计 ≥ 20（2024 n=17，2014 n=17）；主配对 = 同时满足两条（2024 n=15，2014 n=17）。全样本（2024 28/28，2014 26/26，配对 28 与 26）与 B1（20 对）降为敏感性。
- 改写范围：题名与摘要（29 个有效数据国 + 2024 主样本 25/17/15）、§2.2、§2.3、§2.4、§3.1、§3.2、§3.4、§3.5、§3.6、§3.7、§4 讨论、Limitations、Conclusions、Table 1 标签、Table 2 Panel A（重建，主样本 n=25/17）、Table 3 Panel A/B（重建）、Table 4 标签、Table 5 至 7 与 Figure 2/4/5 图注标为全样本敏感性；引言 31 国表述改 29 个有效数据国。
- 机器核对：`make_v15.py` 断言 0 失败（`make_v15_check.json`）；`check_v15.py` 266 项通过 0 失败（摘要数字、Table 2 13×2 中位与 CI 逐格对 results_main_restricted_v09.json、Table 3 13×2 主列中位/IQR/正负比/CI/p/q 逐格对 JSON、Table 3 Panel B、Table 4 主估计行、正文关键数值、7 表 5 图 21 文献、无占位符）。
- 门禁：writing_check 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无）；gate_text FAIL0/WARN0；writing-gate PASS（AI 率 42.2 low，无阻断项、无警告项，2 处超长句标记为提示）。
- 未改：v0.14 及更早原稿、阶段 2 原数据与结果、图件 1 至 5、补充材料、Table S1/S10 与码本、公开仓库、台账与投稿锁；未推飞书。
- 下一步：更新 STROBE 清单 v0.15 行号、公开仓库同步 v0.15、按 v0.15 处理剩余 P1（Table 7 紧凑或移补充、Figure 5 小倍数、§3.5/3.7 敏感性压缩）、门 B 复评 v0.15、Safety Science 排版、门 A 逐页目检、门 C、paper_quality_gate 与投稿。

补充修正（2026-12-24 22:3x 轮次）：校对发现 §3.5 原句把 22 对报告合计 ≥ 20 子集误写为 fatal 13-category sum ≥ 20 subset 并配上 −16.70；改为 the subset with a reported fatal total of at least 20 (22 pairs) +15.07, +9.60 and −16.70 points，与 Table 4 的 2024 FAT ≥ 20（22 对）一致，Table 3 Panel B 的 B1（13 类合计 ≥ 20，20 对，−18.03）不受影响。改后重跑 make_v15 断言 0 失败、check_v15 266 项 PASS 0 失败、writing_check 通过、gate_text FAIL0/WARN0、writing-gate PASS（AI 率 42.2 low）。原稿备份 `_src/round010_wrkenv/Manuscript_draft_v0.15_pre_fix.md`。

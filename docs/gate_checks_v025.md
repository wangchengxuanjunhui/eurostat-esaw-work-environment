# 门禁核验 v0.25

- 稿件：`Manuscript_draft_v0.25.md`（448 行，6 表，5 图注，21 条文献，摘要 199 词，100,698 字符，较 v0.24 少 147 字符），v0.24 原稿保留未改。
- 回应 `对抗自审_v024.md` 的主审 P1 两项（P1-1、P1-2）与 P2 三项（P2-1、P2-2、P2-3），由 `_src/round010_wrkenv/make_v25.py` 逐项断言生成（`make_v25_check.json` 断言 0 失败）。
- 稿件修订：
  - P1-1 Discussion 配对数字不一致：§4 原句把 public areas 与 construction sites 并写为 14 of 15，改为分列：public areas 14 of 15 complete paired country-years in 2024 higher among fatal, construction sites 13 of 15 higher, industrial premises lower in 14 of 15；与 §3.3 正文、Table 3 与阶段 2 `results_main_restricted_v09.json` 的 main_paired 2024 计数（PUB 14 增 1 减、CON 13 增 2 减、IND 1 增 14 减）一致。
  - P1-2 §3.5 符号计数歧义：negative changes 句改为四类各自带计数，industrial premises（−0.53；11 增 13 减 1 不变）单列，construction sites（−0.53；10 增 15 减 0 不变）与 public areas（−0.50；10 增 15 减 0 不变）、agricultural areas（−0.31；9 增 15 减 1 不变）分列；均由阶段 2 `results_stage2.json` 的 change_2014_2024 D_GE4 计数断言核对（IND n_up 11/n_down 13/n_zero 1，CON 10/15/0，PUB 10/15/0，AGR 9/15/1）。
  - P2-1 摘要非等效表述：摘要中段 Shares 句压缩为 Shares used the 13-category sum denominator, with country medians primary and count-weighted aggregates secondary.（省 5 词），末句补 non-detection does not imply equivalence（省 5 词加 5 词），摘要仍为 199 词（≤200），S2 与 S3 的最小可检变化表述保留。
  - P2-2 Table S14 描述性措辞收紧：表注末补 Shifted intervals that include zero are not evidence of equivalence or of no difference.，与原 No formal country-level benchmark test was performed and the contrasts are descriptive. 并列，数据行未改。
  - P2-3 补充表与正文一致复核：S16 标题、列名（Larger absolute 90% CI endpoint）、表注（observed uncertainty summary、with no equivalence interpretation、No formal equivalence test was performed）与修订后 §3.5 及 Discussion 措辞一致，未改 S16；S14 仅表注补一句，数据行未改。
- 补充表改动：`Eurostat_WorkEnv_Supplementary_Table_S14.md` 仅表注补一句（4,309 字符，v0.24 版备份 `_src/round010_wrkenv/Table_S14_pre_v025.md`），S11-S13、S15、S16 未改。
- 机器核对：`make_v25.py` 断言 0 失败（摘要 199 词、448 行、旧歧义句已移除、新句存在），`check_v25.py` 718 项 PASS 0 失败（在 v0.24 的 701 项基础上更新 v0.25 锚点并加入 P1-1、P1-2、P2-1、P2-2、P2-3 对账）。
- 门禁：writing_check 稿件与 S14 均通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），gate_text 两文件均 FAIL 0 / WARN 0，writing-gate 稿件 PASS（AI 率 40.3 low，无阻断无警告）、S14 PASS（AI 率 52.8 low，无阻断无警告）。
- 未改：v0.24 及更早原稿、表 1 至表 6、图件 1 至 5 源文件、阶段 2 原数据与结果、文献 1 至 21、Table S11、S12、S13、S15、S16 内容、STROBE 清单、公开仓库、台账与投稿锁，未推飞书。
- 下一步：STROBE 清单更新 v0.25、公开仓库同步 v0.25、门 B 复评 v0.25，随后 Safety Science 排版、门 A 逐页目检、门 C、paper_quality_gate 与投稿。

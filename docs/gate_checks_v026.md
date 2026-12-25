# 门禁核验 v0.26

- 稿件：`Manuscript_draft_v0.26.md`（448 行，6 表，5 图注，21 条文献，摘要 199 词，100,949 字符，较 v0.25 多 251 字符），v0.25 原稿保留未改。
- 回应 `对抗自审_v025.md` 的主审 P2 四项（P2-1 至 P2-4）：由 `_src/round010_wrkenv/make_v26.py` 逐项断言生成（`make_v26_check.json` 断言 0 失败）。
- 稿件修订：
  - P2-1 §3.2 措辞更正：原句 "Across all 13 categories, the shifted interval included zero for 5 of 13 non-fatal categories and 6 of 13 fatal categories, and the intervals excluding zero were concentrated in the smaller categories." 改为 "Across all 13 categories, the shifted interval included zero for 5 of 13 non-fatal categories and 6 of 13 fatal categories; the intervals excluding zero covered the remaining 8 non-fatal and 7 fatal categories and were not confined to the smaller categories, including commercial services and office areas in both severity categories."；与 Table S14 核对，D_GE4 13 类中排除零 8 类（含 SERV 19.35%、HLTH 5.77%、AGR 3.25%），FAT 13 类中排除零 7 类（含 SERV 4.55%、HLTH 0.00%），check_v26 解析 Table S14 两面板平移区间列程序化计数 8 与 7 一致。
  - P2-2 节号交叉引用：复核稿件正文不含 Section 3.3 字样，2024 配对对比位于 §3.4；稿件无需改动，已在修改记录与后续投稿信写作中明确引用 §3.4。
  - P2-3 可选编辑建议（把更多敏感性输出移至在线仓库）：评估后保留现有主文表格与补充材料结构。主文 6 表承担主分析、配对、分母与阈值敏感性，补充表 S2 至 S16 与公开仓库已承载全部细目，移动会牵动表号与正文引用，收益有限。
  - P2-4 可选建议（增加预防与监测关联段）：评估后保留现有非因果框架与 Conclusions 末句表述（Comparisons of occupational accidents by working environment should report the no-information share, small fatal counts and break-in-series flags on which composition shares rest.），不新增缺少证据支撑的干预性推断。
- 机器核对：`make_v26.py` 断言 0 失败（摘要 199 词、448 行、旧措辞已移除、新句存在），`check_v26.py` 726 项 PASS 0 失败（在 v0.25 的 718 项基础上更新版本锚点并加入 P2-1 新句与 Table S14 计数对账）。
- 门禁：writing_check 稿件通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），gate_text 稿件 FAIL 0 / WARN 0，writing-gate 稿件 PASS（AI 率 40.4 low，无阻断无警告）。
- 未改：v0.25 及更早原稿、表 1 至表 6、图件 1 至 5 源文件、阶段 2 原数据与结果、文献 1 至 21、补充表 S11 至 S16、STROBE 清单、公开仓库、台账与投稿锁，未推飞书。
- 下一步：STROBE 清单更新 v0.26、公开仓库同步 v0.26、门 B 复评 v0.26，再 Safety Science 排版、门 A 逐页目检、门 C、paper_quality_gate 与投稿。

# 门禁核验 v0.16

- 稿件：`Manuscript_draft_v0.16.md`（508 行，7 表，5 图注，21 条文献，摘要 190 词，98,013 字符）
- 回应 `对抗自审_v015.md`：
  - P0-1 §3.2 的 FAT 范围句改用 2024 年受限主 FAT 样本 17 国（NL 至 NO/SK 等范围逐值从 `wrkenv_panel.csv` 的 `src_*_fat` 列核对并通过断言），不再把冰岛、塞浦路斯、爱尔兰、丹麦等全样本小计数国写成 FAT 主样本国。
  - P0-2 §3.3 2014 段落先报受限主样本（D_GE4 23 国、FAT 17 国）中位数，26 国数值标为 2014 全有效样本（敏感性），Table S5 句改为全有效样本，§3.4 第五条局限句补 2014 主样本 23/17 与全样本 26，Table 4 的 `Pooled main` 行改 `Pooled full valid sample`。
  - 数据一致性修正：v0.15 的 Table 3 末列（Pooled full valid sample）被构建脚本误填为 2014 年 p (q) 值，v0.16 从 `results_stage2.json` 的 pooled 结果恢复 13 类中位、Q1–Q3 与 95% CI，并逐格断言一致。
  - P1-1 Table 4 的 `2024 FAT ≥ 20` 与 `2014 FAT ≥ 20` 两行标注 `(reported fatal total)`（22 对），表注与 Table 3 Panel B 注写清报告合计阈值与 13 类合计阈值（B1 20 对）的区别。
  - P1-2 Table 3 新增 `2024 perm p` 与 `2014 perm p` 两列：exact 双侧 paired sign-flip permutation p（2024 年 2^15 = 32,768 与 2014 年 2^17 = 131,072 个符号分配，全枚举），新派生结果 `阶段2-Eurostat作业环境/results_main_exact_perm_v016.json`，Methods 的置换检验句与 Table 3 表注同步。
  - P2-3 `1.000004` 改为 `1.00`（英国 2016 年 D_GE4 覆盖率比）。
- 机器核对：`make_v16.py` 断言 0 失败（`make_v16_check.json`），`check_v16.py` 353 项 PASS 0 失败，`audit_main_sample_v016.py` 主样本标签审计 37 处提及 PASS 0 失败（`main_sample_label_audit_v016.json`）。
- 门禁：writing_check 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），gate_text 可交付（FAIL 0 / WARN 0），writing-gate PASS（AI 率 42.2 low，无阻断项、无警告项）。
- 未改：v0.15 及更早原稿、阶段 2 原数据与原结果（仅新增派生的 `results_main_exact_perm_v016.json`）、图件 1 至 5、补充材料、Table S1/S10 与码本、公开仓库、台账与投稿锁，未推飞书。
- 未处理留待下轮：P1-3 阈值替代敏感性（20% 无信息份额与 ≥20 致死阈值的依据或替代阈值分析）、P1-4 Table 7 改紧凑或移补充与 Figure 5 小倍数/分面板、P2-1 Table 7 紧凑摘要、P2-2 统一舍入余项复查。
- 下一步：Manuscript v0.17 处理 P1-3、P1-4 与 P2-1/P2-2，随后 STROBE 清单 v0.16、公开仓库同步 v0.16、门 B 复评 v0.16、Safety Science 排版、门 A 逐页目检、门 C、paper_quality_gate 与投稿。

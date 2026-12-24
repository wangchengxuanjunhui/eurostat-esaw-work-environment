# 门禁核验 — Manuscript_draft_v0.13（round-010 候选 1，Eurostat ESAW 作业环境 hsw_ph3_02）

- Date: 2026-12-24
- 稿件: `Manuscript_draft_v0.13.md`（438 行，6 表，5 图注，21 条文献，摘要 200 词，84,728 字符）
- 图件: `figures/Figure5.png` / `.tif`（上一步重生成，600 dpi RGB LZW，8398 × 6263，三个面板均带 Wilson 95% 区间须线）与 `figures/Figure5_caption.md`
- 补充材料: `Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md`（178 行，25,541 字符，原 26,164 字符，旧版备份 `_src/round010_wrkenv/supp_S2_S9_pre_v013.md`）
- Builder: `_src/round010_wrkenv/make_supp_v13.py` → `make_supp_v13_check.json`（断言 0 失败）、`_src/round010_wrkenv/make_v13.py` → `make_v13_check.json`（断言 0 失败）
- 本轮修订（回应 对抗自审_v010.md 的 P1-3 图注与 P2-2 压缩补充表）:
  - P1-3 Figure 5 图注替换为 `Figure5_caption.md` 新文本，加入 Wilson 95% 区间须线说明（D_GE4 在行线上方、FAT 在下方），§3.6 句末同步写须线。保留原三面板、配对连线与加权聚合虚线。
  - P2-2 压缩补充表 Table S5 与 S6：S5 只保留合并主样本构成（Pooled D_GE4 与 Pooled FAT 两列，删除 2014 两列，2014 中位数在正文 §3.3，2024 中位数在 Table 2）。S6 只保留 2014 与 2024 两行（删除 2015–2023 年度行，年度序列见 Figure 3、国年数据见 Table S1），表注保留 D_GE4 工业场地中位 2014–2024 范围 35.16%（2022）至 40.28%（2019）与 2020 破序列说明。补充文件抬头改 v0.13 并写明压缩。同步更新 §3.3 的 Table S6 描述句与 Table 5 表注的 Supplementary Table S5 指针。
  - 逐项核对：保留行数值均与 `results_stage2.json` 的 `composition_pooled` 与 `trajectory` 逐格一致（make_supp_v13 断言）。v0.12 → v0.13 仅 5 行变化（L1 版本头、L101 §3.3、L117 §3.6、L353 Table 5 表注、L437 Figure 5 图注）。
- `make_v13.py`: 0 失败（摘要 200 词，6 表，5 图注，Table S10 3 处，Table_S1_codebook.md 3 处，Figure 5 图注与 Figure5_caption.md 一致）
- `check_numbers_v13.py`: FAILURES 0（342 项 PASS，v0.1 至 v0.13 全部数字、样本、术语、层级与补充表断言通过）
- `writing_check.py`: 稿件通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），补充文件通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无）
- `gate_text.py`: FAIL 0 / WARN 0（可交付）
- `writing-gate.py`: 稿件 PASS（AI 率 41.2 low，无阻断项、无警告项）。补充文件 PASS_WITH_WARN（AI 率 63.6 low，超 60 警告阈值，无阻断项，主体为迁移的表格与段落）
- 未改: v0.12 原稿、表 1 至表 6 数值、图件 1 至 4、阶段 2 原数据与结果、文献 1 至 21、公开仓库、台账与投稿锁、未推飞书
- 未做（留待下一轮）: STROBE 清单更新到 v0.13 行号与 S5/S6 压缩口径、公开仓库同步 v0.13（含 Figure 5 新图、压缩补充文件与 v0.13 稿件）、门 B 复评 v0.13、Safety Science 排版、门 A 逐页目检、门 C 与 paper_quality_gate、投稿

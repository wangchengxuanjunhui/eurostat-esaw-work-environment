# 门禁核验 — Manuscript_draft_v0.12（round-010 候选 1，Eurostat ESAW 作业环境 hsw_ph3_02）

- Date: 2026-12-24
- 稿件: `Manuscript_draft_v0.12.md`（438 行，6 表，5 图注，21 条文献，摘要 200 词，84,500 字符）
- 新增附表与码本: `Table_S10_country_level_all13_2024.md` / `.csv`（2024 年 28 国 × 13 类，FAT 与 D_GE4 两面板，含 Wilson 95% 区间，上一步产出）、`Table_S1_codebook.md`（162 列逐列定义，24554 字符，215 行）
- 补充材料: `Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md`（本轮未改）
- Builder: `_src/round010_wrkenv/make_codebook_v012.py` → `table_s1_codebook_check.json`（断言 0 失败）、`_src/round010_wrkenv/make_v12.py` → `make_v12_check.json`（断言 0 失败）
- 本轮修订（回应 对抗自审_v010.md 的两项数据级意见）:
  - P1-1 Table 6 扩至全部 13 类（或补全类别表并加 Wilson 区间）：新增并引用补充表 Table S10（2024 年 28 国、FAT 与 D_GE4 各 13 类的国家份额与 Wilson 95% 区间），§3.2 末句与 Table 6 表注各加一处指向，正文 Table 6 保留三类焦点类别紧凑表，全文 Table S10 共 3 处（版本头、§3.2、Table 6 表注）。
  - P1-2 Table S1 码本：由 CSV 表头程序化生成 `Table_S1_codebook.md`，逐列定义全部 162 列（身份 4、D_GE4 块 78、FAT 块 80），含 13 类代码对照、旗标含义、Wilson 公式、无效国年留空规则与样本计数；§3.1 与数据可得性声明各加一处引用，CSV sha256 前 16 位 4c49bbca961f53a7 与阶段 2 说明一致。
- `make_codebook_v012.py`: 0 失败（162 列全部匹配，341 行 × 162 列，31 国 2014–2024，顺序与 CSV 表头逐项一致）
- `make_v12.py`: 0 失败（摘要 200 词，6 表，5 图注，Table S10 3 处，Table_S1_codebook.md 3 处）
- `check_numbers_v12.py`: FAILURES 0（330 项 PASS；新增 v0.12 的 Table S10 与码本断言，旧有 v0.1 至 v0.11 数字、样本、术语与层级断言全部保留通过）
- `writing_check.py`: 稿件通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），`Table_S1_codebook.md` 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无）
- `gate_text.py`: FAIL 0 / WARN 0（可交付）
- `writing-gate.py`: 稿件 PASS（AI 率 41.2 low，无阻断项、无警告项）
- 未改: v0.11 原稿、表 1 至表 6 数值、图件 1 至 5、补充材料 S2 至 S9、阶段 2 原数据与结果、文献 1 至 21、公开仓库、台账与投稿锁、未推飞书
- 未做（留待下一轮）: P1-3 Figure 5 加 Wilson 区间须线或改小倍数、P2-2 压缩补充表 S5 与 S6、STROBE 清单更新到 v0.12 行号、公开仓库同步 v0.12 与码本、门 B 复评 v0.12、Safety Science 排版、门 A 逐页目检、门 C 与 paper_quality_gate、投稿

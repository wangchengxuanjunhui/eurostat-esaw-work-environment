# 门禁核验 v0.24

- 稿件：`Manuscript_draft_v0.24.md`（448 行，6 表，5 图注，21 条文献，摘要 199 词，100,845 字符，较 v0.23 多 1,388 字符），v0.23 原稿保留未改。
- 回应 `对抗自审_v023.md` 的主审 P1 四项（P1-1 至 P1-4）与 P2 两项（P2-1、P2-2，P2-3 原已满足），由 `_src/round010_wrkenv/make_v24.py` 逐项断言生成（`make_v24_check.json` 断言 0 失败）。
- 稿件修订：
  - P1-1 等效界措辞：§2.3 改 90% bootstrap 区间为观测不确定性区间表述，并写明较大绝对端点只作区间端点且无等效解释，§3.5 把 could be excluded 句改为观测区间不确定性表述，写明只作不确定性汇总且未作正式等效检验，全文无 equivalence margin、equivalence bounds、could be excluded。补充表 S16 标题改为 observed 90% interval endpoints，列名由 Equivalence margin 改为 Larger absolute 90% CI endpoint（3 处表头），表注写明观测不确定性汇总、无等效解释、未作正式等效检验。
  - P1-2 基准检验：§3.2 末与 Table S14 表注明写 No formal country-level benchmark test was performed，对照仍为描述性。
  - P1-3 舍入：§3.2 与 Table S14 表注明写差值与平移区间由未舍入值计算后按两位小数显示，可差 0.01 点（SERV 差 0.90 对显示值相减 0.91，FAT IND 平移下端 −7.80 对 −7.81，JSON 与正文一致）。
  - P1-4 随机效应诊断：§3.4 补四个配对块的 PUB、CON、IND 的 I²（2024 主 59.4、89.6、81.5，2024 全 56.9、85.0、83.1，2014 主 83.3、85.8、82.5，2014 全 79.0、81.1、79.8）与全 13 类四块范围 0.0% 至 90.5%，§3.7 补五个 tau 显示 0.000 的边界拟合（2024 主 FAT SPRT 与 HPR、2024 全有效 FAT SPRT 与 HPR、2014 主 FAT HLTH），并补八个份额块 I² 范围（致死块 0.0% 至 92.0%、非致死块 94.6% 至 100.0%），Table S15 表注写明五处方差边界行与逐块 I²。
  - P2-1 表注统一：Table S13 表注首句补 2024 年与 13 类合计主分母，Table S14 表注首句补年份与分母，Table S15 表注首句补分母与各块年份说明，Table S16 表注补 2014 至 2024 配对变化与分母说明。
  - P2-2 摘要点明 S2 与 S3：(minimum detectable change 2.42 points for S2 non-fatal industrial premises and 7.24 for S3 fatal construction sites)，摘要 199 词（≤200）。
- 补充表改动：`Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md` 仅改 Table S13 表注首句（22,452 字符，v0.23 版备份 `_src/round010_wrkenv/supp_S11_S13_pre_v024.md`），`Eurostat_WorkEnv_Supplementary_Table_S14.md` 仅改表注（4,220 字符，备份 `Table_S14_pre_v024.md`），`Eurostat_WorkEnv_Supplementary_Table_S15.md` 重生成表注（20,781 字符，原数据行不变），`Eurostat_WorkEnv_Supplementary_Table_S16.md` 重生成标题、列名与表注（5,656 字符，原数据行不变）。
- 机器核对：`make_v24.py` 断言 0 失败（摘要 199 词、448 行、无 equivalence margin 等措辞），`check_v24.py` 701 项 PASS 0 失败（在 v0.23 的 674 项基础上更新 v0.24 锚点并加入 P1-1 至 P1-4、P2-1、P2-2 与 S15/S16 表注与 I² 对账）。
- 门禁：writing_check 稿件、S11-S13、S14、S15、S16 均通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），gate_text 五文件均 FAIL 0 / WARN 0，writing-gate 稿件 PASS（AI 率 40.3 low，防御性命中 1，无阻断无警告）、S13 PASS_WITH_WARN（AI 率 64.5 medium，无阻断项，属大表结构）、S14 PASS（53.0 low）、S15 PASS（13.8 low）、S16 PASS（51.3 low）。
- 未改：v0.23 及更早原稿、表 1 至表 6、图件 1 至 5 源文件、阶段 2 原数据与结果、文献 1 至 21、Table S11、S12 内容与 Table S13 至 S16 数据行、STROBE 清单、公开仓库、台账与投稿锁，未推飞书。
- 下一步：STROBE 清单更新 v0.24、公开仓库同步 v0.24、门 B 复评 v0.24，随后 Safety Science 排版、门 A 逐页目检、门 C、paper_quality_gate 与投稿。

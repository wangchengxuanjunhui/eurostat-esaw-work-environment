# 门 C 机械检查、writing-gate 与质量门禁记录 · JOSE 英文升级稿 v3.2（2026-12-31）

- 稿件：`Manuscript_en_v3.2_JOSE.md`（475 行，LF 字符 92,021，磁盘字节 93,165，SHA-256 `a3e747b5…`）
- 工具：`gate_text.py`、`writing-gate.py`、`writing_check.py`、`paper_quality_gate.py`、`check_correspondence_email.py`
- 执行与日志：`_src/round010_wrkenv/gateC_v3_2_JOSE_20261231/`，结果汇总 `gateC_v3.2_JOSE_summary.json`
- 校验脚本：`_src/round010_wrkenv/gateC_v3_2_JOSE_20261231/check_gateC_en_v3.2_JOSE.py`，结果 `check_gateC_en_v3.2_JOSE_result.json`

## 一、门禁总表

| 工具 | 覆盖范围 | 结果 |
|---|---|---|
| gate_text | 19 件（主稿、STROBE、Additional file 1、数字对账、Title Page md 与 docx、Cover Letter md 与 docx、门 A 校样 DOCX、本记录，以及 9 件内部工作记录与升级说明） | 19/19 FAIL 0 与 WARN 0，结论可交付 |
| writing-gate | 19 件 | 10 件 PASS，无阻断项无警告项，AI 率 21.3 至 59.4（low），AI 腔命中 0，分别是主稿、STROBE、Additional file 1、数字对账、Title Page md、Title Page docx、Cover Letter md、Cover Letter docx、门 A 校样 DOCX 与门 C 本记录。9 件内部工作记录只在指向预投稿阶段、轮次与版本表述的内部用语上命中 process_residue，按内部工作记录用途豁免，AI 腔命中 0，无自黑免责类阻断，writing_check 与 gate_text 均通过 |
| writing_check | 16 件 Markdown | 16/16 通过，破折号 0、分号 0、省略号 0，Additional file 1 含 1 对引号 |
| paper_quality_gate | 阶段 3 目录 | 创新性 40/40，学术性 30/30，论文质量 30/30，总分 100/100，结论 PASS，时间见 `Quality_gate_report.md` |
| check_correspondence_email | 阶段 3 目录 392 个文本文件 | PASS，12 个文件明示通讯邮箱 16263597@cumt.edu.cn，通讯语境无非指定邮箱 |

内部记录 process_residue 命中逐件如下，均为内部文档用语，不进入期刊上传件。

- 修订记录：L37 与 L42 各 1 处，共 2 处（预投稿阶段用语）。
- 阶段 6 检查记录：L1 预投稿阶段用语 1 处，L68 轮次用语 1 处，L89 轮次与预投稿阶段用语 2 处。
- 填报信息表：L5 与 L87 各 1 处，共 2 处（预投稿阶段用语）。
- Title Page 与 Cover Letter 制作核验记录：L36 与 L38 各 1 处，共 2 处（预投稿阶段用语）。
- 门 A 目检记录：L32 轮次用语与预投稿阶段用语共 2 处。
- 论证链自检：L64 预投稿阶段用语 2 处。
- AI使用记录：L14 预投稿阶段用语 2 处，L24 版本表述用语 1 处。
- U15 升级说明：L23 与 L24 各 1 处，共 2 处（预投稿阶段用语）。
- U16 升级说明：L25 预投稿阶段用语 1 处。

## 二、结构与内容核验

- 475 行，92,021 字符，93,165 字节，与 v3.2 修订记录、STROBE v3.2、Additional file 1 v3.2、数字对账 v3.2 与门 A v3.2 记录中的哈希一致，复核前后未变。
- 摘要 199 词，含 Purpose、Materials and methods、Results、Conclusions 四个标签，关键词 7 个，均为 JOSE 指南范围内数量。
- 正文 7,990 词，其中 Introduction 736、Materials and methods 2,123、Results 3,581、Discussion 含 Implications 与 Limitations 与 Conclusions 1,550，不超过 8,000 词上限。
- 参考文献 25 条，NLM 编号 1 至 25 连续，正文首现顺序为 1 至 25，25 条全部被引，含 4 条 JOSE 本刊自引（12 Ronconi 2025、22 Olcay 2022、23 Izci 2024、24 Goyal 2025），不少于 3 条。
- 6 个表题（Table 1 至 Table 6）与 5 条图注（Figure 1 至 Figure 5）均在正文被引，补充表 S1 至 S25 的正文指针齐全。
- 单一作者表述在位：L180 `The author declares no competing interests.`，L182 `the sole author (anonymized for review)`，L190 `the author used an AI-based assistant ... takes full responsibility`。Weihua、Yang、the authors、first author、Supervision 均 0 命中。
- 双匿名身份词 10 项，包括 Chengxuan、cumt、orcid.org、ORCID:、China University、Xuzhou、School of Safety、16263597、wcx15905213607、wangchengxuan、github.com，全部 0 命中。ORCID 只在页首的 title page 说明句出现 1 次。英文主稿无中文字符。
- 表 4 的破折号符号 `—` 只出现在表格缺项单元格，共 10 处，不属中文破折号用法。

## 三、关联核验

| 项目 | 结果 | 证据 |
|---|---|---|
| 稿件构建与独立核验 v3.2 | build 48 项 0 失败，verify 41 项 0 失败，verdict PASS | `build_en_v3.2_JOSE_20261231_result.json`，`verify_en_v3_2_JOSE_20261231_result.json` |
| STROBE v3.2 | 34 子项，Reported 33 与 N/A 1（6b），适用覆盖 33/33 = 100%，全部 33/34 = 97.1%，177 项断言 0 失败 | `STROBE_checklist_v3.2_JOSE.md`（59 行，33,590 字节，SHA-256 `f56c49c8…`） |
| Additional file 1 v3.2 | 2,318 行，214,355 字节，SHA-256 `34cbcf3b…`，177 项断言 0 失败 | `Additional_file_1_JOSE_v3.2.md` |
| 数字对账 v3.2 | 1,475 项断言 0 失败 PASS | `数字对账_en_v3_2_JOSE_2026-12-31.md`（1,625 字节，SHA-256 `f44268a7…`） |
| 门 A v3.2 | 31 页，16 张两页版图逐页 read_image 目检 PASS，verify 17 项 0 失败 | `门A_逐页目检记录_en_v3_2_JOSE_2026-12-31.md`（3,262 字节，SHA-256 `994f5995…`） |
| Gate B | v1 五家不同厂商与 v2 三家不同厂商含 1 家新厂商，均 ok=true 与 finish=stop，P0 清零。v3.2 相对 v3.1 只改 L180、L182、L190 三行作者声明 | `gateB_en_v1_JOSE_meta.json`，`gateB_en_v2_JOSE_meta.json` |
| Title Page 与 Cover Letter v3.2 | 94 项断言 0 失败，writing_check、gate_text、writing-gate 与 110 dpi 5 页目检均 PASS | `TitlePage与CoverLetter制作核验记录_JOSE_v3.2_2026-12-31.md`（8,079 字节，SHA-256 `dd9b6686…`） |

## 四、冻结对照与未改范围

- v3.1 稿件 `Manuscript_en_v3.1_JOSE.md`（93,705 字节，SHA-256 `58696b59…`）、v3 稿件 `Manuscript_en_v3_JOSE.md`（93,640 字节，SHA-256 `589c8ead…`）、v0.34 稿（103,186 字节，SHA-256 `17d6f354…`）、STROBE v3.1、Additional file 1 v3.1 与数字对账 v3.1 均未变。
- 未改 `Manuscript_en_v3.2_JOSE.md`、STROBE v3.2、Additional file 1 v3.2、数字对账 v3.2、Title Page 与 Cover Letter v3.2、阶段 6 检查记录与填报信息表 v3.2、图件、原始数据与阶段 2 结果、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁。

## 五、判定与边界

- 门 C 机械检查、writing-gate、writing_check、paper_quality_gate 与 check_correspondence_email 全部通过。期刊上传件主稿、STROBE、Additional file 1、Title Page、Cover Letter 与门 A 校样 DOCX 的 writing-gate 均为 PASS，无阻断项与警告项。本记录自身 writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 low 档，防御性命中 1 非阻断，AI 腔 0）。
- 9 件内部工作记录的 writing-gate 命中已在第一节逐条列明，均为内部记录用途可豁免用语，不属自黑免责或 AI 腔阻断项。
- 已同步更新 `论证链自检.md` 与 `AI使用记录.md` 至门 C v3.2 复核完成状态。
- 下一步重建 `投稿包_JOSE_v3.2` 并做清单与 DOCX 双匿名核验，随后公开仓库同步 v3.2 并匿名回读，待 Taylor & Francis 撤稿确认后按 v3.2 以 Chengxuan Wang 单一作者兼通讯（16263597@cumt.edu.cn）重新投稿并上锁记账。

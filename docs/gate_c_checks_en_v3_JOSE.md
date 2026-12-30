# 门 C 机械检查记录 en_v3 JOSE — JOSE 投稿稿（英文 v3）

- 日期：2026-12-30（12:20 轮次）
- 对象：`论文流水线\阶段3-Eurostat作业环境\Manuscript_en_v3_JOSE.md`（475 行，92,021 字符，磁盘 SHA-256 589c8ead…，LF 规范化 SHA-256 a3e747b5…，本轮未改）
- 工具：`~/.dsh/skills/submission-gate/scripts/gate_text.py`、`~/.dsh/tools/writing-gate/writing-gate.py`、`_ops/scripts/paper_quality_gate.py`、`_src/round010_wrkenv/check_gateC_en_v3_JOSE.py`
- 结论：**PASS（gate_text FAIL 0 / WARN 0，writing-gate PASS，paper_quality_gate 100/100）**

## 一、gate_text 机械检查

- 输出 `gate_text_en_v3_JOSE_gateC.txt`：字数 92,021，FAIL 0 / WARN 0，结论「可交付」。
- 无整段正文塞入表格，无悬空引用或漏引，摘要数字在正文与表格可回查，无缺图，无未完成标记残留。
- 工具列出的口径清单 7 项（中位与四分位方法、受限主样本 D_GE4 n = 25 与 FAT n = 17、全有效样本 n = 28 与 26、2024 配对主样本 n = 15 与 2014 年 n = 17、合并全有效 n = 298、计数加权口径）与正文 §2.2、§3.3 至 §3.5 及 Table 2 至 Table 5 表注一致，已逐项人工核对。

## 二、writing-gate

- 判定 **PASS**（无阻断项、无警告项），AI 率 58.7（low 置信，低于警告阈值 60 与阻断阈值 75），防御性命中 1 处为非阻断局限表述，AI 腔命中 0。
- 报告 `_src/round010_wrkenv/writing_gate_en_v3_JOSE.txt`，标准输出 `writing_gate_en_v3_JOSE_stdout.txt`。
- 段落级 0 个 RED、5 个 YELLOW（P4 56.7、P7 63.1、P34 59.7、P61 59.7、P142 64.0），其余全部 GREEN。AI 率较 v0.34 的 40.2 上升，来源是 v1 至 v3 新增的 U1 至 U5 方法与结果段落，单词级被动语态与数字密集句较多，全文判定仍为 PASS。

## 三、paper_quality_gate

- 目录 `论文流水线\阶段3-Eurostat作业环境` 重跑：创新性 40/40、学术性 30/30、论文质量 30/30，总分 100/100，结论 PASS，检查项全部通过，报告 `Quality_gate_report.md`（2026-12-30 12:20）。
- 创新性评估.md 实质自评 36/40（改投目标 ≥36 门槛），scope 对照、三问比较、数字对账文件、门 B 对抗审稿、STROBE 与数据可用性声明均在位。

## 四、匿名与结构复核（check_gateC_en_v3_JOSE.py，33 项断言 0 失败）

- 作者身份 token（Chengxuan、cumt、orcid.org、China University、Xuzhou、School of Safety、16263597、wcx15905213607、wangchengxuan、github.com）全部 0 命中。ORCID 一词仅出现 1 次，位于页首「ORCID 见 separate title page」说明句中，双匿名稿合规。
- 结构：475 行、92,021 字符，`### Table 1.` 至 `### Table 6.` 共 6 个表题，`**Figure 1.**` 至 `**Figure 5.**` 共 5 条图注，NLM 编号文献 25 条，JOSE 本刊自引 4 条（Ronconi、Olcay、Izci、Goyal）。
- 源稿磁盘 SHA-256 589c8ead… 与 LF 规范化 SHA-256 a3e747b5… 与 v3 修订记录一致，本轮未改稿件。

## 五、产物清单

- 脚本 `_src\round010_wrkenv\check_gateC_en_v3_JOSE.py`，结果 `check_gateC_en_v3_JOSE_result.json`（33 项检查 0 失败）。
- 日志 `gate_text_en_v3_JOSE_gateC.txt`、`_src/round010_wrkenv/writing_gate_en_v3_JOSE.txt`、`writing_gate_en_v3_JOSE_stdout.txt`、`Quality_gate_report.md`。
- 记录本文件 `门C_机械检查记录_en_v3_JOSE_2026-12-30.md`。

## 六、未改与下一步

- 未改 Manuscript_en_v3_JOSE.md、v1 与 v2 稿与 v0.34 稿、原始数据与阶段 2 结果、STROBE v3、Additional file 1 v3、图件、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-03 保持未完成。
- 下一步公开仓库同步到 JOSE v3 材料并做匿名回读一致核验，随后整理 JOSE 投稿包与投稿前检查记录并投稿。

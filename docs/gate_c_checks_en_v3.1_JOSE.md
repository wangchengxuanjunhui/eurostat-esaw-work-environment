# 门 C 机械检查、writing-gate 与质量门禁记录 · JOSE 英文升级稿 v3.1（2026-12-30）

- 稿件：`Manuscript_en_v3.1_JOSE.md`（475 行，LF 字符 92,086，磁盘 SHA-256 `58696b59…`，LF SHA-256 `4e622700…`）
- 工具：`gate_text.py`、`writing-gate.py`、`paper_quality_gate.py`，校验脚本 `_src/round010_wrkenv/check_gateC_en_v3.1_JOSE.py`
- 结果：`check_gateC_en_v3.1_JOSE_result.json`，38 项断言 0 失败。

## 一、三项门禁

| 工具 | 输出文件 | 结果 |
|---|---|---|
| gate_text | `gate_text_en_v3.1_JOSE_gateC.txt` | FAIL 0 / WARN 0，结论可交付 |
| writing-gate | `writing_gate_en_v3.1_JOSE.txt` | 判定 PASS，无阻断项无警告项，AI 率 58.7 low，防御性命中 1 非阻断，AI 腔 0 |
| paper_quality_gate | `Quality_gate_report.md` | 创新性 40/40，学术性 30/30，论文质量 30/30，总分 100/100，结论 PASS |

## 二、结构与内容核验

- 475 行，92,086 字符，与修订记录、STROBE v3.1、Additional file 1 v3.1、门 A 校样记录的哈希一致。
- 6 个表题，5 条图注，25 条 NLM 文献，4 条 JOSE 本刊自引在位。
- 双匿名身份词 10 项 0 命中，ORCID 只在页首说明句出现 1 次。
- 作者表述断言 5 项全部通过：sole author 清零，Declaration of interest 复数，CRediT 含第一作者与通讯作者匿名角色，AI 声明复数主体与责任表述。
- 口径清单 7 项与正文及表注一致。
- writing_check 对稿件、STROBE v3.1 与 Additional file 1 v3.1 均通过，破折号 0，分号 0。

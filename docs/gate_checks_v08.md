# 门禁核验 — Manuscript_draft_v0.8（round-010 候选 1，Eurostat ESAW 作业环境 hsw_ph3_02）

- Date: 2026-12-24
- 稿件: `Manuscript_draft_v0.8.md`（491 行，9 表，5 图注，21 条文献，摘要 200 词）
- Builder: `_src/round010_wrkenv/make_v08.py` → `make_v08_check.json`（断言 0 失败，较 v0.7 增 1,354 字符）
- 本轮修订（回应 对抗自审_v07.md 的 P0 声明、P1 两处措辞与 P2 一处说明）:
  - P0-1（声明部分）：作者块与通讯按稿件事实填写（Chengxuan WANG1)，School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China，Telephone +86 159 0521 3607、E-mail 16263597@cumt.edu.cn、ORCID 0009-0002-9609-2968）。原 6 处 [To be completed] 声明按稿件事实完成：Ethics 与 Consent 不适用（公开汇总统计、无个体数据），Competing interests 无，Funding 无专项资助，Authors' contributions 为 C.W. 设计、取数与分析、起草并定稿，Acknowledgements 为 None，AI 使用披露照实写明。全文不再含 [To be completed] 或 [To be confirmed]。Reporting guideline 仍写 STROBE 清单随投稿，投稿包文件（Table S1、Figure 1 至 5、STROBE 清单、公开仓库同步 v0.8）待下一轮补齐并核对，故 P0-1 本轮仅部分关闭。
  - P1（Table 7 表注）：改为写明实际分母，即计数加权聚合 = 各国类别计数之和除以各国 13 类合计之和，分母是 13 类合计而非报告合计，删去 official reported totals as weights 的歧义措辞。
  - P1（结论因果措辞）：Conclusions 中 explained part of the construction-site contrast 改为 attenuated the construction-site contrast from 10.86 to 7.23 points。
  - P2（2014 与 2024 国家集不同）：§2.2 增句说明主样本为非平衡国年样本（报告合计与 13 类合计均大于零才进入该年），2014 与 2024 分别 26 与 28 国、两年均有效 25 国，固定 25 国面板已在 §2.3 作敏感性分析。
- `check_numbers_v08.py`: FAILURES 0（257 项 PASS，其中继承 v0.7 全部 240 项，新增 17 项 v0.8 声明与措辞对账，Table 5 Panel B 引用计数因 v0.8 头注改写由 3 改为至少 2，正文方法与 §3.8 两处引用不变）
- `writing_check.py`: 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无）
- `gate_text.py`: FAIL 0 / WARN 0（可交付）
- `writing-gate.py`: PASS（AI 率 45.1 low，无阻断项、无警告项）
- 未改: v0.7 原稿、阶段 1 与阶段 2 原数据与结果、图件 1 至 5、文献 1 至 21、补充表 S2 至 S4、公开仓库、台账与投稿锁

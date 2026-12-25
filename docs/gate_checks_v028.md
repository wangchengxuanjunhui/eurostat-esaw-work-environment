# 门禁核验 v0.28

- 稿件：`Manuscript_draft_v0.28.md`（450 行，6 表，5 图注，21 条文献，摘要 199 词，103,242 字符，较 v0.27 多 279 字符），v0.27 及更早原稿保留未改。
- 回应 `对抗自审_v027.md` 的主审 Minor revision：P1-1 与 P2-1 至 P2-4；由 `_src/round010_wrkenv/make_v28.py` 逐项断言生成（`make_v28_check.json` 断言 0 失败）；S18 由 `make_supp_s18_v028.py` 重新生成（断言 0 失败），S17 由 `patch_s17_v028.py` 补表注（断言 0 失败）；v0.27 版 S17 与 S18 备份在 `_src/round010_wrkenv/Table_S17_pre_v028.md` 与 `Table_S18_pre_v028.md`。
- 稿件修订：
  - P1-1 补充表指针与内容一致：S18 新增 exact sign-test p（两尾，零差值不计）列，Panel A 加 S2 1.0000、S3 1.0000、HLTH 0.0266、AGR 0.5811，Panel B 与 C 全 13 类各加一列（与 `results_change_restricted_v027.json` 的 `sign_test.p_two_sided` 逐行断言一致）；§3.5 末句改为 sign-test p 指向 S18、2024 与 2014 配对差精确置换检验指向 S11。旧句 Exact paired sign-flip permutation and sign-test results are reported in Supplementary Tables S11 and S18 已移除。
  - P2-1 shifted 95% 区间方法定义：§3.2 写明每个 shifted 95% 区间由国家级 cluster bootstrap 百分位 95% 区间（2,000 次 country resamples，seed 20261224）两端各减去 2024 EU27 汇总值得到，用于描述国家中位相对固定 EU27 汇总的位置，不是正式检验，含零不代表等效或无差异；S17 表注同步补方法定义与 descriptive uncertainty summary 声明。
  - P2-2 固定 25 国面板长句移出主文：§3.5 原 2024 中位份额与 2014 与 2024 同号 10 of 13（Spearman ρ = 0.962）长句移入 S18 Panel D（数值与阶段 2 `结果.md` 8.6 与 8.7 逐项断言），主文改留一句敏感性陈述指向 S18。
  - P2-3 §3.6 去重：删除与 §3.2 重复的 reported-total 2024 中位份额句，改为 Under the reported-total denominator (sensitivity analysis; median shares in Section 3.2)，保留配对差 +13.25、+9.02 与 −16.41。
  - P2-4 同受限国家集合计数加权参照：§3.2 补同受限国家集合（D_GE4 25 国、FAT 17 国）计数加权汇总作为最接近同覆盖参照，D_GE4 IND 38.05%、SERV 17.26%、PUB 12.63%、CON 12.10%、HLTH 6.79%，FAT PUB 27.36%、IND 23.71%、CON 18.64%、AGR 11.57%、SERV 8.72%，前五类及顺序与受限主样本中位一致，并写明为描述性、按事故计数加权非人均风险（数值由 `results_benchmark_eu27_2024_v027.json` 断言）。
- 机器核对：`make_v28.py` 断言 0 失败（摘要 199 词、450 行、6 表、5 图注、旧句移除、新数值与阶段 2 JSON 一致）；`check_v28.py` 883 项 PASS 0 失败（在 v0.27 的 851 项基础上更新版本锚点与 S18 行格式，新增 shifted 区间定义、同受限集合汇总、S18 sign-test p 行、固定面板移入 S18 与 §3.6 去重断言）。
- 门禁：writing_check 稿件、S17 与 S18 均通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），gate_text 稿件、S17 与 S18 均 FAIL 0 / WARN 0，writing-gate 稿件 PASS（AI 率 40.3 low，无阻断无警告）、S17 PASS_WITH_WARN（AI 率 65.0 medium，无阻断项）与 S18 PASS_WITH_WARN（AI 率 65.6 medium，无阻断项）。
- 未改：v0.27 及更早原稿、表 1 至表 6 主体、图件 1 至 5 源文件、阶段 2 原数据与结果、文献 1 至 21、Table S11 至 S16 内容、STROBE 清单、公开仓库、台账与投稿锁，未推飞书。
- 下一步：STROBE 清单更新 v0.28（含 S18 sign-test p 与固定面板数值移入 S18 的条目说明）、公开仓库同步 v0.28，随后门 B 复评 v0.28，再 Safety Science 排版、门 A 逐页目检、门 C、paper_quality_gate 与投稿。

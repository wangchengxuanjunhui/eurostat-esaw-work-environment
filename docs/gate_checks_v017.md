# 门禁核验 v0.17

- 稿件：`Manuscript_draft_v0.17.md`（438 行，6 表，5 图注，21 条文献，摘要 190 词，88,992 字符）；补充表：`Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md`（150 行，22,257 字符，Table S11 至 Table S13）。
- 回应 `对抗自审_v016.md`：
  - P1-1 / P2-1 / P2-2：Table S11 给出 2024 年 15 对与 2014 年 17 对全部 13 类的精确置换尾计数 k（2024 年 PUB、CON、IND、AGR、SERV、HLTH、WTR、AIR 8 类均为 256/32,768，HOM_IN 与 SPRT 为 3,584/32,768，OTH 为 1,280/32,768，UNDGRD 与 HPR 为 32,768/32,768；2014 年 AGR、SERV、HLTH、PUB、HOM_IN、SPRT、AIR 7 类为 512/131,072，CON 与 IND 为 2,816/131,072，WTR 8,576/131,072，OTH 19,136/131,072，UNDGRD 79,592/131,072，HPR 131,072/131,072），并列零差国家、相等与严格尾部分量，并说明重复 p 值的秩型来源；Methods §2.3 与 Table 3 表注写明统计量为配对差中位数、零差保持零且全部 2^n 分配保留、绝对值不小于观测中位（容差 1e-12）进入双侧尾部。生成脚本为 `阶段2-Eurostat作业环境/analyze_exact_perm_v017.py`。
  - P1-2：Table S12 与 §2.3、§3.5 并入阈值替代敏感性（7 个情景：无信息份额上限 0.10/0.20/0.30 与致死 13 类合计下限 10/20/30 的单改与双改；S0 基准与 v09 主口径一致）。2024 与 2014 三个主配对方向全部不变；2024 配对中位差范围 PUB +13.00 至 +15.50、CON +8.79 至 +11.31、IND −19.68 至 −18.60 百分点，2014 为 +13.80 至 +17.26、+8.25 至 +8.34、−20.92 至 −18.36；三主结局全部情景 Wilcoxon p 与 BH q 均小于 0.05（最大 p = 0.0191、最大 q = 0.031，均为 2014 CON 在 S5_ninfo10_fat10 下）。生成脚本为 `阶段2-Eurostat作业环境/analyze_threshold_sensitivity_v017.py`。
  - P1-3：§3.5 的 2014 至 2024 变化增减句全部补写并列国家数：D_GE4 工业 1、健康医疗 2、商业服务 1、居住 0、建筑 0、公共 0、农业 1；FAT 建筑 1、公共 2、农业 1；逐项与 `results_stage2.json` 的 `n_up` / `n_down` / `n_zero` 断言一致。
  - P1-4（Table 7 部分）：旧 Table 7（8 个领先类别 × 28 国 × 2 严重度）整表移入补充材料为 Table S13，正文 §3.2 的引用改为 Supplementary Table S13，正文保留 6 张表，正文不再出现 Table 7。
  - P2-4：§2.2 在负残差说明处补示例（2021 年荷兰 FAT 覆盖率 1.04）。
- 机器核对：`make_v17.py` 断言 0 失败（`make_v17_check.json`），`make_supp_v17.py` 断言 0 失败（`make_supp_v17_check.json`），`check_v17.py` 521 项 PASS 0 失败（覆盖 Table 2 Panel A、Table 3 Panel A 主列与置换 p 列及合并全有效列、Table 4 标签、摘要与关键正文数字、10 处并列值短语、阈值范围与样本量、Table S11 全部 26 行尾计数与尾部分量、Table S12 全部情景行）。
- 门禁：writing_check 稿件与补充文件均通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），gate_text 可交付（FAIL 0 / WARN 0），writing-gate 稿件 PASS（AI 率 39.7 low，无阻断项、无警告项）与补充文件 PASS_WITH_WARN（AI 率 64.5 medium，无阻断项）。
- 未改：v0.16 及更早原稿、阶段 2 原数据与原结果、v0.17 阶段 2 已生成的敏感性文件、图件 1 至 5、旧补充文件 S2 至 S9、Table S1/S10 与码本、公开仓库、台账与投稿锁，未推飞书。
- 未处理留待下轮：Figure 5 拆小倍数或分严重度面板（对抗自审_v016 P1-4 余项）、v0.17 的 STROBE 清单更新、公开仓库同步 v0.17、门 B 复评 v0.17。
- 下一步：Figure 5 小倍数或分严重度面板，随后 STROBE 清单 v0.17、公开仓库同步 v0.17、门 B 复评 v0.17、Safety Science 排版、门 A 逐页目检、门 C、paper_quality_gate 与投稿。

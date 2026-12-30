# R-03 英文升级稿 v3（JOSE）数字对账记录（2026-12-30）

- 稿件：阶段3-Eurostat作业环境/Manuscript_en_v3_JOSE.md（JOSE 改投主稿 v3，475 行，92,021 字符，93,640 字节）
- 稿件哈希：内容 LF 规范化 SHA-256 a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95（与 修订记录_en_v3_JOSE_2026-12-30.md 一致），磁盘字节（CRLF 换行）SHA-256 589c8ead26fe60a72b8e67935c99b8bae908cffb271d2e8b6e6bc082526315da
- 对账脚本：阶段3-Eurostat作业环境/check_numbers_en_v3_JOSE.py（由 check_numbers_en_v2_JOSE.py 适配 v3 文本并新增 v3 修订断言，构建脚本 _src/round010_wrkenv/build_check_numbers_en_v3_JOSE.py）
- 结果文件：阶段3-Eurostat作业环境/check_numbers_en_v3_JOSE_result.json（1,456 项检查，0 失败）
- 运行日志：阶段3-Eurostat作业环境/check_numbers_en_v3_JOSE_run.log

## 一、真源

1. 阶段2 结果：results_main_restricted_v09.json、results_main_exact_perm_v017.json、results_stage2.json、results_change_restricted_v027.json、results_threshold_sensitivity_v017.json、results_weighted_v02.json、results_benchmark_eu27_2024_v027.json、results_sector_adjust_v08.json、results_mdc_equiv_v023.json、results_re_logit_v023.json、results_paired_smallcount_v07.json。
2. 阶段3 升级结果：upgrade_U1_external_validation.json、upgrade_U2_uncertainty.json、upgrade_U3_robustness.json、upgrade_U4_implications.json。
3. 机读补充表：Table_S1_country_year_full.csv、Table_S10_country_level_all13_2024.csv、Table_S21、S22、S23、S24、S25。
4. 原始面板：阶段2-Eurostat作业环境/wrkenv_panel.csv（341 行，用于断旗标口径、clean_fat 阈值等价、份额求和与无信息份额中位复算）。
5. 加权脚本：阶段2-Eurostat作业环境/analyze_weighted_v02.py（计数加权定义核对）。

## 二、核对范围与结果

1. 结构与字数：双匿名稿头、题名、结构式摘要 199 词（不超过 200）与四标签、关键词 7 个、Introduction 736 词、Materials and methods 2,123 词、Results 3,581 词、Discussion 含 Implications 与 Limitations 与 Conclusions 1,550 词、正文合计 7,990 词不超过 8,000 词，章节齐全且顺序正确，行数 475 与 v2 相同。
2. 引用与表图：25 条 NLM 编号文献编号 1 至 25 连续、按正文首现顺序 1 至 25 编号且全部被引，其中 JOSE 本刊自引 4 条（12 Ronconi、22 Olcay、23 Izci、24 Goyal），S1、S5、S6、S8、S9、S10、S13、S15、S17 至 S25 均在正文被引，Table 1 至 6 与 Figure 1 至 5 均被正文引用，无中文，无内部标记与未填项。
3. 摘要数字：29 个国家 2014 至 2024、2024 年 D_GE4 25 国与 FAT 17 国与 15 对、八个中位份额、P1 至 P3 配对差、q 小于 0.01、post hoc 最小可检出变化 2.63 与 4.80 均与 results_main_restricted_v09 及 results_change_restricted_v027 一致。
4. 方法参数：31 国代码、15 代码与 13 类、0.20 与 20 门槛、26 与 28 与 25、22 与 13、1.04 与 1.000004 覆盖比率、341 网格、2,000 次与种子 20261224、20,000 次与种子 20261224 与 20261225、15 与 17 对、20 对、α = 0.05/13、种子 20261226、80 节点与 Haldane 0.5、软件版本、Wilson z、六乘五 30 组阈值、298 与 264 与 270 与 263 对、容差 0.05 与 0.25 与 0.05 与 0.75、2025-12-02 新闻稿日期与真源一致。
5. 第 3.1 节与 Table 1：341、298、26、28、25、23、17、15、覆盖与无信息份额、残差、断旗标 36 国年（2017 年 3、2019 年 1、2020 年 29、2022 年 1、2023 年 2）、298 有效配对国年中 34 对旗标（2020 年 27、其他年份 7）、BE 与 SE 的 2020 年在配对样本外、2020 年 28 对中 27 对旗标、2024 FAT 中位 42（4 至 830）、报告总计与 13 类合计小于 10、20、30 的国数 4、6、11 与 5、8、14、无信息超 20% 国家清单、Table 1 表注同一 17 国句，均与 results_stage2、Table S21 与 wrkenv_panel.csv 逐项一致。
6. 第 2.2 节 clean_fat 阈值等价与 Figure 1 图注：wrkenv_panel.csv 复算 2024 年 28 个有效 FAT 国中报告总计至少 20 为 22 国、13 类合计至少 20 为 20 国、两者加无信息不超过 20% 均为同一 17 国，全部 341 行两种规则给出的 clean_fat 集合完全一致，panel 的 clean_fat 列与派生集合逐行一致，报告总计至少 20 而 13 类合计低于 20 的国家仅 DK 与 IE。
7. 第 2.3 与 2.4 节与 Table 3 表注：wrkenv_panel.csv 的 src_* 列复算 298 个有效 D_GE4 国年与 298 个有效 FAT 国年 13 类份额和均为 1（最大误差 3.0e-6 与 2.0e-6），2024 年 15 个 complete pairs 的 13 类配对差合计为 0，Table 3 表注单括号文本检查通过。
8. 第 3.6 节与 Table 4：2020 年 28 对中 27 对旗标句、264 对断旗标剔除、22 对报告致死总计至少 20、报告总计分母 +13.25 与 +9.02 与 −16.41 与 2024 年 28 对行、Table 4 表注 298 减 34 得 264 与 298 减 28 得 270 与 298 减 28 减 7 得 263 算式、2020 年行名 27 of 28 pairs break-flagged，均与 results_stage2 与 upgrade_U3 一致。
9. 第 3.8 节：分母对照最大差 1.10 百分点（2024 CON 10.40 对 9.30）与全有效 28 对报告总计估计 +9.02，upgrade_U3 D_denominator 的 2024 CON sum13 10.40、total 9.30、delta −1.10 与之逐项一致。其余 30 组阈值、旗标剔除 0.35、留一 0.69 与 1.43 与 0.81 与 1.11（P1 至 P3 口径）、低计数 2.35、BH 与 Holm 与 Bonferroni、U1 的 19 个已发表百分比 0.045 与 0.228 与 0.035 与 0.625 与 3,298 至 3,322（+0.73%）与 2,824,711 与四项全等与秩相关 0.9835 与 0.9665 与 EU27 配对差 +17.61 与 +7.45 与 −12.79 均与真源一致。
10. 第 3.9 节与讨论结论：3.9 节事后汇总限定句、合并份额 65.00% 与 28.48% 与 63.83% 与 28.59%、配对差 +37.23（29.56 至 40.92）与 15/15 与范围 +5.78 至 +58.47、2014 年 +36.38（29.53 至 39.78）与 17/17、计数加权 1,498/2,602（57.57%）与 620,792/2,024,226（30.67%）、覆盖 81.63% 与 85.59% 与 80.28% 与 74.49%、恒等误差 3.0e−6 一致。讨论 FAT public-area 三国口径句与真源一致，核心数字复检全部通过。
11. Table 5 与 Table 6：Table 5 十三类八列与 results_weighted_v02 及 results_stage2 一致。Table 6 FAT 28 国与 D_GE4 28 国的报告总计与 13 类合计与无信息份额与 PUB 与 CON 与 IND 的份额和 Wilson 区间，与 Table S1 及 Table S10 逐格一致，† 标记八国（CY、DK、EE、IE、IS、LU、MT、SI）一致。

## 三、v3 修订内容逐项回源复核

1. 门 B v2 复评必改项 GLM-5.3 P1-1，第 3.4 节三处 2024 年配对计数括注统一为 15 个 complete pairs 口径。results_main_restricted_v09 的 main_paired 2024 by_category 回源：HOM_IN n=15、n_pos=3、n_neg=12，SPRT n=15、n_pos=3、n_neg=11（1 对并列），OTH n=15、n_pos=1、n_neg=11（3 对并列），OTH 的 bh_q=0.0372。正文写作 3 of 15 pairs higher and 12 lower、3 of 15 higher and 11 lower 与 1 of 15 higher and 11 lower（q = 0.0372），旧 12 对与 11 对分母措辞全文 0 命中。
2. 采纳小修 DeepSeek P2-2，第 3.8 节报告总计分母下 13 类排序句按 results_stage2 的 rank_consistency 四组实测值分列：2024 年 D_GE4 1.000、FAT 0.988（精确 0.987842），2014 年 D_GE4 0.995（精确 0.994505）、FAT 1.000，与源 JSON 逐项一致，P1 至 P3 符号未变句保留。
3. 采纳小修 GLM-5.3 P2-2，Table 1 表注删去 Section 3.2 交叉引用，只保留 Supplementary Table S17 Panel E。0.32% 与 0.00% 由 wrkenv_panel.csv 的 2024 年受限主样本（clean_ge4=1 共 25 国、clean_fat=1 共 17 国）复算：无信息份额中位 D_GE4 0.003196 即 0.32%、FAT 0.0 即 0.00%，一致。
4. 采纳小修 GLM-5.3 P2-1，第 3.2 节补 from unrounded medians。results_main_restricted_v09 的 vs_full_sample 字段 max_abs_median_diff_pp 为 1.1145 与 3.7648，按两位小数显示 1.11 与 3.76，与正文一致。
5. 采纳小修 GLM-5.3 P2-3，Table 4 表注补计数加权两种方案桥接句。核对 analyze_weighted_v02.py：Table 4 的计数加权配对差以报告致死总数为权重（w = total_fat），Table 5 的计数加权份额为各国计数合并后除以合并 13 类合计，results_weighted_v02 的 weighted_sum13_denominator 在两年两严重度合计均为 1，与表注一致。
6. 采纳小修 GLM-5.3 P2-5，三条参考文献元数据补齐。ref 4 改引 Eurostat 新闻稿 25% of fatal work accidents happened in public areas，2 December 2025，网址 https://ec.europa.eu/eurostat/web/products-eurostat-news/-/ddn-20251202-1，accessed 30 December 2026，Introduction 对应句同步改为 The official Eurostat news release on accidents at work reports，全文已无 Statistics Explained 与 statistics-explained 残留。ref 5 补为 2023;20(3):157–166 与 doi:10.22190/fuwlep2303157r。ref 21 补文章编号 28，保留 doi:10.1186/s40621-022-00387-5。
7. 采纳说明 DeepSeek P2-1，第 3.4 节全有效样本三项 all q = 0.0006 后补 in the 13-category Benjamini–Hochberg family。results_stage2 的 diff_fat_minus_ge4 2024 PUB、CON、IND 的 q_wilcoxon_bh 均为 0.0006（n=28），一致。
8. 采纳说明 DeepSeek P2-3，第 3.5 节 S3 后补 for S3 the 90% and 95% bootstrap percentile endpoints coincided。results_change_restricted_v027 的 mdc_restricted S3 的 ci90_pp 与 ci95_pp 均为 −4.95 至 4.15，S2 的 ci90 为 −2.14 至 1.34 与 ci95 为 −2.51 至 2.05 不重合，一致。

## 四、与 v2 断言的差异及更新

1. 因 v3 文本改写而更新的 v2 断言共 9 项：正文 7,955 词改 7,990 词、Introduction 740 词改 736 词、Results 3,542 词改 3,581 词、第 3.4 节 HOM_IN 与 SPRT 与 OTH 三处配对括注、第 3.4 节全有效 28 对 q 值族措辞、第 3.5 节 90% bootstrap 区间句、第 3.8 节分母排序句。Methods 2,123 词与 Discussion 1,550 词未变。
2. 新增 30 项 v3 断言，覆盖上节第 1 至 8 条全部改动：三处配对计数 n=15 与分子分母与并列数与 q 值、旧分母措辞 0 命中、rank_consistency 四组值及 0.988 与 0.995 舍入、Table 1 表注 S17 Panel E 与旧交叉引用 0 命中与受限主样本 n=25 与 17 及无信息份额中位、vs_full_sample 未舍入值与显示值与正文句、Table 4 表注桥接句与权重定义与加权份额和为 1 与加权脚本权重定义、全有效样本三项 q 值 0.0006 与族措辞、S3 端点重合句与 ci90 等于 ci95 而 S2 不等、introduction 与 ref 4 与 ref 5 与 ref 21 新元数据与旧 Statistics Explained 0 命中。
3. 本轮未发现 v3 稿件新增数字与真源不一致，稿件数字与文本无需改动。v3 稿内容 LF 规范化 SHA-256 a3e747b5… 与修订记录一致，磁盘 CRLF 原字节 SHA-256 589c8ead… 为同一内容的物理编码差异。

## 五、边界与下一步

未改 Manuscript_en_v3_JOSE.md、v2 稿与 v1 稿与旧稿、原始数据与阶段2 结果、STROBE v2、Additional file 1 v2、图件、投稿包、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-03 保持未完成。下一步按 v3 行号重建 STROBE 清单 v3 与 Additional file 1 v3（含更新后的稿件哈希），重渲染门 A v3 校样并逐页目检，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。

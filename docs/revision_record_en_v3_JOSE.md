# JOSE 英文升级稿 v3 修订记录（2026-12-30）

- 退稿处理车道 R-03，改投 International Journal of Occupational Safety and Ergonomics（JOSE）
- 对象：`Manuscript_en_v3_JOSE.md`（475 行，92,021 字符，93,165 字节，SHA-256 a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95）
- 来源：`Manuscript_en_v2_JOSE.md` 只读未改（475 行，91,689 字符，SHA-256 dd1206cf0a75a7a3fdd35a4365da34c5be8e2b7f1c364ca5842b0aeea10c8a50），构建脚本 `_src/round010_wrkenv/build_en_v3_JOSE.py`，结果 `build_en_v3_JOSE_result.json`，29 项断言 0 失败
- 对应：门 B v2 复评（DeepSeek deepseek-v4-pro、Zhipu GLM-5.3、Alibaba Qwen3.6-35B-A3B 三家有效厂商）v3 必改项与采纳的小修

## 一、逐条落实

1. 必改项 GLM-5.3 P1-1，§3.4 三处 2024 年配对计数括注口径（L111）。旧括注 3 of 12 pairs、3 of 11 与 1 of 11（q = 0.0372）改为 3 of 15 pairs higher and 12 lower、3 of 15 higher and 11 lower 与 1 of 15 higher and 11 lower（q = 0.0372），三处分母统一为 15 个 complete pairs。数字来源 `results_main_restricted_v09.json` 的 main_paired 2024 by_category：HOM_IN n=15，n_pos=3，n_neg=12，SPRT n=15，n_pos=3，n_neg=11（1 对并列），OTH n=15，n_pos=1，n_neg=11（3 对并列），BH q=0.0372。数值与结论不变。
2. 采纳小修 DeepSeek P2-2，§3.8 报告总计分母下 13 类排序句（L135）。原句写两年度两严重度排序完全相同（ρ = 1.000），与 `results_stage2.json` 的 rank_consistency 不符。改为按四组实测值分列，Spearman ρ 为 2024 年 D_GE4 1.000 与 FAT 0.988，2014 年 D_GE4 0.995 与 FAT 1.000，P1 至 P3 符号未变句保留。
3. 采纳小修 GLM-5.3 P2-2，Table 1 表注交叉引用（L275）。把 2024 年受限主样本 NINFO 中位 0.32% 与 0.00% 的出处由 (Section 3.2 and Supplementary Table S17 Panel E) 改为 (Supplementary Table S17 Panel E)。经核对该二值载于 Additional file 1 的 Table S17 Panel E（L1835），§3.2 正文无此二值。
4. 采纳小修 GLM-5.3 P2-1，§3.2 中位差 1.11 与 3.76（L101）。核对 `results_main_restricted_v09.json` 的 vs_full_sample 字段，max_abs_median_diff_pp 分别为 1.1145 与 3.7648，按两位小数分别显示为 1.11 与 3.76，主数字不改。句子补 from unrounded medians，说明由未舍入中位计算，GLM 由表中已舍入中位复算所得 1.12 与 3.77 属舍入差。
5. 采纳小修 GLM-5.3 P2-3，Table 4 表注补计数加权两种方案的桥接句（L371）。写明 Table 4 的计数加权配对差是以报告致死总数为权重的国家配对差均值，Table 5 的计数加权份额是各国计数合并后除以合并的 13 类合计。核对 `analyze_weighted_v02.py` 的权重定义：weighted paired diff 为 sum(diff × FAT total) / sum(FAT total)，Table 5 weighted share 为合并计数除以合并 SUM13。
6. 采纳小修 GLM-5.3 P2-5，三条参考文献元数据逐条核对并补全（L27 与 L202 与 L204 与 L236）。
   - ref 4 原引 Statistics Explained 页面在 2025-12-23 至 2026-01-04 期间暂停服务（本轮 2026-12-30 直读只返回服务公告），且稿内所引 8 个百分比与 U1 已核验的 Eurostat 新闻稿一致。改引 Eurostat 新闻稿 25% of fatal work accidents happened in public areas，2025-12-02 发布，网址 https://ec.europa.eu/eurostat/web/products-eurostat-news/-/ddn-20251202-1，accessed 30 December 2026，Introduction 对应句同步改为 The official Eurostat news release on accidents at work reports。该 8 项百分比的复算一致性与计数修订容差已在 U1 验证（S20）。
   - ref 5 由 Facta Univ Ser Work Living Environ Prot. 2023:157 补全为第 20 卷第 3 期 157 至 166 页，并补 doi:10.22190/fuwlep2303157r。核对来源为 Crossref 记录与期刊 PDF 首页页眉（Vol. 20, No 3, 2023, pp. 157–166）。
   - ref 21 由 Inj Epidemiol. 2022 年第 9 卷第 1 期补文章编号 28，并保留 doi:10.1186/s40621-022-00387-5。Crossref 记录 article-number 为 28，PMID 36028913。
7. 采纳说明 DeepSeek P2-1，§3.4 全有效样本 q 值族口径（L113）。28 对全有效样本三项 all q = 0.0006 后补 in the 13-category Benjamini–Hochberg family。核对 `results_stage2.json` 的 diff_fat_minus_ge4 2024 PUB、CON、IND 的 q_wilcoxon_bh 均为 0.0006（n=28），数字不改。
8. 采纳说明 DeepSeek P2-3，§3.5 S3 的 90% 与 95% bootstrap 区间端点重合（L119）。S3 后补 for S3 the 90% and 95% bootstrap percentile endpoints coincided。核对 `results_change_restricted_v027.json` 的 restricted_panel FAT CON，ci95_pp 与 ci90_pp 均为 −4.95 至 4.15（n=13 百分位 bootstrap 端点重合）。

## 二、未采信项与留待投稿时处理

- Qwen P2-1 Newcombe 区间定位，§2.4 已写 descriptive approximation 与 ignores dependence across the 13 categories，Limitations 亦有负相关说明，不改。
- Qwen P2-2 人体工效学或工位设计联系段，与 v1 不采信机制推测同理，不加无数据直接支持的机制推断。
- Qwen P2-3 Table 3 表注括号一致性，v2 已改单括号，v3 校样复核即可。
- GLM-5.3 P2-4 图片 alt text 与声明顺序，留待投稿包与投稿系统字段办理。

## 三、字数与门禁

- 摘要 199 词（上限 200），关键词 7 个，正文 7,990 词（上限 8,000，Introduction 736、Materials and methods 2,123、Results 3,581、Discussion 含含义与局限与结论 1,550），25 条 NLM 编号文献，6 表 5 图，行数 475 与 v2 相同。
- writing_check 通过（字数 77,478，引号 0，破折号 0，分号 0，省略号 0，AI 腔无），gate_text FAIL 0 与 WARN 0。

## 四、未改项与下一步

- 未改 `Manuscript_en_v2_JOSE.md` 与 v1 稿与旧稿、原始数据与阶段 2 结果、STROBE v2、Additional file 1 v2、图件、投稿包、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md。未投稿未上锁，R-03 保持未完成。
- 下一步重跑 v3 数字对账（基于 v2 检查脚本更新为 v3 断言），重建 STROBE v3 与 Additional file 1 v3（含更新后的稿件哈希），门 A v3 逐页校样与目检，随后门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读。

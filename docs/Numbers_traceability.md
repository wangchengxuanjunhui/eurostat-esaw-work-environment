# 数字溯源 · 阶段3-Eurostat作业环境 Manuscript_draft_v0.1

> 2026-12-24 ｜ 源文件：`阶段2-Eurostat作业环境/results_stage2.json`（generated 2026-12-24，seed 20261224，B=2000，置换 20000）与 `结果.md`，校验脚本 `check_numbers_v01.py`（FAILURES 0）。

| 稿件数字 | 取值 | 来源字段 |
|---|---|---|
| 潜在国年网格 | 341（31 国 × 11 年） | `sample_flow.grid` |
| 有效国年 | D_GE4 298 / FAT 298（29 国） | `completeness.D_GE4.n_valid`、`completeness.FAT.n_valid`、`composition_pooled.D_GE4.n_countries` |
| 2014 主样本 | 26 / 26 | `sample_flow.by_year.2014.valid_ge4/valid_fat` |
| 2024 主样本 | 28 / 28 | `sample_flow.by_year.2024.valid_ge4/valid_fat` |
| 2024 完整报告子集 | clean_ge4 25、clean_fat 17、complete_pair 15 | `sample_flow.by_year.2024.clean_ge4/clean_fat/complete_pair` |
| 2014 完整报告子集 | clean_ge4 23、clean_fat 17、complete_pair 17 | `sample_flow.by_year.2014.*` |
| 两年均有效国家 | 25 | `sensitivity.fixed25.n`、`sensitivity.complete_pair_change.n_pairs=13` 与 `change_2014_2024.D_GE4.n=25` |
| 覆盖比中位（全期） | D_GE4 99.28%（95.42–99.94），FAT 100.00%（90.62–100.00） | `completeness.D_GE4.cov`、`completeness.FAT.cov` |
| 覆盖比 ≥0.95 占比 | D_GE4 75.84%，FAT 69.46% | `completeness.*.cov.pct_ge_095` |
| NINFO 份额中位（全期） | D_GE4 0.72%（Q3 4.54%），FAT 0.00%（Q3 9.25%） | `completeness.*.ninfo_share.q1/q3/median` |
| NINFO 超 20% 占比 | D_GE4 10.74%，FAT 17.79% | `completeness.*.ninfo_share.pct_gt_020` |
| NINFO 最大值（全期） | FAT 87.88%（NO） | `completeness.FAT.ninfo_share.max/max_geo` |
| 残差 ≤20% | 100%（中位 0%） | `completeness.*.resid_share.pct_le_020/pct_zero`（D_GE4 77.18%、FAT 97.32%） |
| b 旗标配对国年 | 36（2017:3、2019:1、2020:29、2022:1、2023:2） | `bflag_by_year.*.pair` 求和 |
| 2024 FAT 计数 | 中位 42，最小 4（LU），最大 830（FR），<10 4 国、<20 6 国、<30 11 国 | `fat_2024_counts` |
| 2024 NINFO >20% 国家 | D_GE4 DK、FR、NO，FAT DK、FI、HR、IE、IT | `unk_gt20.ge4/fat` |
| 2024 D_GE4 构成 | IND 37.95%（26.80–42.56，CI 30.07–41.81）、SERV 19.28%、PUB 13.83%、CON 9.82%、HLTH 5.83%、AGR 3.13% 等 13 类 | `composition_2024.SUM13.D_GE4` |
| 2024 FAT 构成 | PUB 27.14%（20.39–32.13，CI 24.24–31.04）、IND 21.52%、CON 21.49%、AGR 9.09%、SERV 3.90%、HOM_IN 0.62% 等 | `composition_2024.SUM13.FAT` |
| 2024 国家极值 | D_GE4 IND 0.00 DK–55.75 LT，SERV 0.00 DK–37.57 EL，PUB 2.09 IE–24.91 EL，CON 2.94 NL–59.79 DK，HLTH 0.00 CH–27.89 NO，FAT PUB 0.00 IS–47.84 IT，IND 0.00 CY–75.00 IE，CON 0.00 IE–80.00 IS，AGR 0.00 DK–48.54 AT，SERV 0.00 CY–20.67 FR | `composition_2024.SUM13.*.min/max` |
| TOTAL 分母 2024 | D_GE4 34.35/18.34/11.39/8.47/5.50，FAT 26.30/19.72/18.17/7.85/3.27 | `composition_2024.TOTAL` |
| 秩次 Spearman（SUM13 vs TOTAL） | D_GE4 1.000，FAT 0.988 | `rank_consistency.2024_D_GE4.spearman`、`2024_FAT.spearman` |
| 2014 构成 | D_GE4 IND 37.06、SERV 17.41、PUB 13.10、CON 9.48、HLTH 4.42、AGR 4.23，FAT PUB 34.75、IND 19.46、CON 18.63、AGR 8.22、SERV 3.77 | `composition_2014.SUM13` |
| 2014↔2024 排序稳定 | D_GE4 ρ=0.978，FAT ρ=0.978，前三相同 | `stability_2014_2024` |
| 合并主样本构成 | 见 Table 3（D_GE4/FAT 各 13 类中位、Q1–Q3、CI） | `composition_pooled.D_GE4/FAT` |
| 2024 FAT−D_GE4 配对差 | PUB +13.95（24/28，CI 10.69–17.61，p 0.0003，q 0.0006），CON +10.86（24/28，5.28–15.56，p 0.0002，q 0.0006），IND −16.70（2/25，−20.57 至 −9.44，p 0.0003，q 0.0006），AGR +4.81，SERV −14.25，HLTH −5.69 等 13 类 | `diff_fat_minus_ge4.2024` |
| 2014 FAT−D_GE4 配对差 | PUB +17.60（23/26，q 0.0003），CON +8.22（20/26，q 0.0306），IND −19.81（1/26，q 0.0003），AGR +3.97，SERV −13.51，HLTH −4.34 | `diff_fat_minus_ge4.2014` |
| 合并 298 对配对差 | PUB +15.28（255/298，CI 11.05–17.44，q 0.0002），CON +9.00（246/298，q 0.0006），IND −17.69（31/298，q<0.0001），AGR +3.84，SERV −13.49，HLTH −5.16，HOM_IN −1.15，SPRT −0.68 | `diff_fat_minus_ge4.pooled` |
| 2014→2024 D_GE4 变化 | S2 IND −0.53（11 升 13 降，CI −2.71 至 1.34，p 0.4751，q 0.6547），HLTH +1.08（17/6，p 0.0727，q 0.2363），SERV +0.79（16/8，p 0.0719），HOM_IN +0.37（19/6，p 0.0615），CON −0.53，PUB −0.50，AGR −0.31 | `change_2014_2024.D_GE4` |
| 2014→2024 FAT 变化 | S3 CON +1.50（15 升 9 降，CI −2.05 至 10.23，p 0.0814，置换均值 p 0.0285，q 0.6269），PUB −1.25（9/14），AGR +0.89（13/11），其余中位 0.00 | `change_2014_2024.FAT` |
| 敏感性：TOTAL 分母 | 2024 PUB +13.25、CON +9.02、IND −16.41，2014 +15.73、+7.03、−18.59 | `sensitivity.total_diff_2024/total_diff_2014` |
| 敏感性：complete_pair | 2024 15 对 PUB +15.50（14/1，p 0.0008）、CON +10.40（p 0.0022）、IND −19.33（p 0.0022），2014 17 对 +15.91、+8.25、−18.71 | `sensitivity.complete_pair` |
| 敏感性：fat_ge20 | 2024 22 对 PUB +15.07（20/2，p 0.0001）、CON +9.60（p 0.0007）、IND −16.70（p 0.0024），2014 22 对 +17.36、+8.22、−18.63 | `sensitivity.fat_ge20` |
| 敏感性：剔 b 旗标 | 264 对 PUB +15.33（226/264）、CON +9.10（219/264）、IND −18.04（27/264）、SERV −13.51 | `sensitivity.exclude_b_pooled` |
| 2020 单列 | 28 对 PUB +10.86（25/28）、CON +7.04（22/28）、IND −14.80（4/28） | `sensitivity.year_2020` |
| 固定 25 国面板 | 2024 D_GE4 IND 39.07、SERV 17.24、PUB 13.21、CON 9.81、HLTH 5.77、AGR 3.54，FAT PUB 28.57、CON 20.00、IND 21.88、AGR 9.17、SERV 3.80、HLTH 0.00 | `sensitivity.fixed25` |
| 方向一致性 | 10/13 类同号，Spearman 0.962 | `sensitivity.direction_consistency_2014_2024` |
| 计数加权（FAT TOTAL 为权） | PUB +17.34（CI 13.54–21.66）、CON +8.30（6.04–12.31）、IND −12.90（−20.37 至 −7.06）、SERV −13.81（−15.58 至 −12.00） | `sensitivity.count_weighted_2024` |
| Wilson 区间描述（2024） | PUB 5/4/8，CON 4/3/8，IND 3/3/8（≥40% 国家数 / Wilson 下限低于 40% / FAT 计数 <20 国家数） | `sensitivity.wilson_2024` |
| clean_fat 2024 PUB 中位 | 29.63%（17 国） | `sensitivity.clean.2024.FAT.PUB` |
| 2014→2024 完整配对变化 | 13 对 D_GE4 IND +0.02（7 升 6 降），FAT CON +0.25（7 升 6 降） | `sensitivity.complete_pair_change` |

## 口径说明

- 主分母为 13 类作业环境合计（`SUM13`），官方上报 TOTAL 为敏感性分母，主样本 valid 不设 NINFO 与计数硬门槛，全量报告 NINFO 份额。
- 2024 年 D_GE4 与 FAT 各 28 国 28 对，2014 年各 26 国 26 对，合并主样本 298 对 29 国。
- b 旗标 2020 年 29 个国年（28 个有效国年加无效国 BE），剔除后 2020 年仅余 1 个有效国年，不作解读，2014 与 2024 无 b 旗标。合计 36 与 `bflag_by_year` 求和一致。
- 稿件未引入 `results_stage2.json` 与阶段 1 缓存之外的任何新数字。

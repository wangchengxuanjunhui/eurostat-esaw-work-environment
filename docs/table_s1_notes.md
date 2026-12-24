# Table S1 说明：Eurostat ESAW 作业环境全量国年表（SUM13 主分母，含 Wilson 95% CI 与 TOTAL 分母份额）

> 2026-12-24 ｜ round-010 候选 1 ｜ 对应 Gate B 对抗自审 P0.1 要求的国家层面完整表
> 生成脚本 `build_table_s1.py`（离线只读 `wrkenv_panel.csv`，不联网）→ `Table_S1_country_year_full.csv`、`Table_S1_build_check.json`

## 1. 文件与规模

- `Table_S1_country_year_full.csv`：341 行 × 162 列，UTF-8 with BOM，行按 geo 字母序、year 升序排列，首行 AT 2014，末行 UK 2024。
- sha256 前 16 位：`4c49bbca961f53a7`。
- `Table_S1_build_check.json`：39 项断言，0 失败。

## 2. 行列块

| 列块 | 列数 | 内容 |
|---|---:|---|
| identity | 4 | geo、year、flag_b_pair（国年任一严重度带 b 旗标）、complete_pair（双严重度完整报告） |
| D_GE4 block | 78 | 样本指示、旗标、计数、13 类计数、13 类 SUM13 份额与 Wilson 区间、13 类 TOTAL 分母份额 |
| FAT block | 80 | 同上，另加 fat_ge20 与 fat_ge10 两个计数门槛指示 |

每个严重度块（D_GE4 用后缀 `_ge4`，FAT 用后缀 `_fat`）依次为：

- 样本指示：`valid`、`main`、`clean`，FAT 块另有 `fat_ge20`、`fat_ge10`。
- 旗标：`flag_b`、`flag_u`、`flag_e`，沿用 Eurostat 含义（b 断序列，u 低可靠性，e 估计值）。
- 完整度：`total`（官方 TOTAL 计数）、`sum13`（13 类计数合计）、`ninfo`（无信息类别计数）、`cov`（sum13/TOTAL）、`ninfo_share`（NINFO/TOTAL）、`resid`（TOTAL − sum13 − NINFO）、`resid_share`。
- `n_<code>_<sev>`：13 类计数，code 取 ind、con、agr、serv、hlth、pub、homin、sprt、air、undgrd、wtr、hpr、oth。
- `s13_<code>_<sev>`：主分母 SUM13 下的份额，即 n_c / sum13，取值 0 至 1，保留 6 位小数。
- `wlo_<code>_<sev>` 与 `whi_<code>_<sev>`：同一份额的 Wilson 评分 95% 置信区间下限与上限，取值 0 至 1，保留 6 位小数。
- `stot_<code>_<sev>`：官方 TOTAL 分母下的敏感性份额，即 n_c / total，取值 0 至 1，保留 6 位小数。

份额与区间在 CSV 中一律用 0 至 1 的小数，乘以 100 即得百分数。

## 3. Wilson 区间公式

对分子 x、分母 n（n = sum13）、z = 1.959963984540054：

- p = x / n
- den = 1 + z² / n
- centre = (p + z² / (2n)) / den
- half = z × sqrt(p(1 − p)/n + z²/(4n²)) / den
- 下限取 max(0, centre − half)，上限取 min(1, centre + half)。

该实现与 `analysis.py` 的 `wilson_ci()` 同一公式。

## 4. 无效国年处理

- `valid = 0` 的国年，13 类份额、Wilson 区间与 TOTAL 分母份额全部留空，计数与完整度字段照原样保留。
- BE 与 SE 全期 13 类合计为零不进 valid。2014 年 EL、FI、IS 同为全 NINFO 不进 valid。UK 自 2020 年起停止上报。
- 341 个潜在国年中有效 D_GE4 为 298 个国年，有效 FAT 为 298 个国年。

## 5. 断言核对（39 项，0 失败）

- 规模与排列：341 行、162 列、31 国、11 年，首行 AT 2014，末行 UK 2024。
- 样本计数：valid D_GE4 298、FAT 298，main 与 valid 一致。2024 年 main_ge4 28、main_fat 28、clean_ge4 25、clean_fat 17、complete_pair 15、fat_ge20 22。2014 年 26、26、23、17、17、22。flag_b_pair 合计 36，2020 年 29，flag_b_ge4 35，flag_b_fat 36。
- 完整度核对：2024 年 NINFO 超 20% 的国家名单与 `results_stage2.json` 的 `unk_gt20` 一致（D_GE4 为 DK、FR、NO，FAT 为 DK、FI、HR、IE、IT）。2024 年 FAT TOTAL 低于 20 起 6 国，低于 10 起 4 国，中位与 JSON 一致。2014 年 FAT 中位与低于 20 起国家数同 JSON 一致。
- 份额恒等式：全部有效国年 13 类份额之和与 1 的最大偏差小于 5e-6，每格份额等于 round(n_c / sum13, 6)，并与阶段 2 面板 `src_*` 列逐格一致。TOTAL 分母份额 `stot_*` 与面板 `share_*` 列逐格一致。
- Wilson 区间：7748 个有效格全部满足 0 ≤ 下限 ≤ 份额 ≤ 上限 ≤ 1。2024 年 FAT 的 PUB、CON、IND 三类共 84 个国家格与 `results_stage2.json` 的 `sensitivity.wilson_2024` 逐项一致。
- 中位数复核：由 CSV 复算的 2024 年主样本与合并主样本 13 类中位（D_GE4 与 FAT 共 52 项）与 `results_stage2.json` 的 `composition_2024` 与 `composition_pooled` 完全一致。
- 抽查：2024 年 D_GE4 的工业场地份额最大值在 LT，与 JSON 的 max_geo 一致。2024 年 FAT 的公共区域份额最大值在 IT，与 JSON 的 max 一致。2024 年 NO 的覆盖率等于 JSON 的 completeness_2024 min。BE 2024 与 UK 2024 的 valid 为 0，份额留空。

## 6. 用途与后续

本 CSV 按 Gate B 对抗自审 P0.1 补齐国家层面完整表，同时按 P0.3 把 TOTAL 分母份额并列在同一行内。投稿版 Word 附表与稿件 Table S1 引用在 v0.2 排版阶段由本 CSV 生成。本步未改稿件正文、表 1 至表 6、图件、阶段 2 原结果、台账与投稿锁。

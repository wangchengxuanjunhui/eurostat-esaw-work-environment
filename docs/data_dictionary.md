# 阶段 2 · 数据字典：Eurostat ESAW 作业环境构成与严重度梯度面板（2014–2024）

> 2026-12-24 ｜ round-010 候选 1 ｜ 离线构建自阶段 1 缓存 `../阶段1-Eurostat作业环境/_cache/hsw_ph3_02_NR_all.json`（Eurostat dissemination API 原始响应，只读）
> 脚本：`build_wrkenv_panel.py` → `wrkenv_panel.csv`（341 行 × 110 列）、`dict_meta.json`、`results_stage2_build.json`（230 项断言，0 失败）

## 1. 数据来源与请求口径

- 数据集：Eurostat ESAW `hsw_ph3_02`，标题 "Accidents at work by sex, age, severity, NACE Rev. 2 activity and working environment"，API 更新时间 2026-10-21。
- 维度 9 个：`freq`（A 年度）、`wrkenv`（15 类作业环境）、`severity`（2 类：D_GE4 与 FAT）、`nace_r2`（单一取值 TOTAL）、`sex`（T）、`age`（TOTAL）、`unit`（NR 事故计数）、`geo`（34 个，含 3 个 EU 聚合码与 31 个国家）、`time`（2014–2024 共 11 年）。
- 行业范围：`nace_r2 = TOTAL`，即全行业口径（与 hsw_mi07 的 A_C-N 限制不同，本篇覆盖全部 NACE 活动，包括公共行政、教育、卫生）。
- 31 个国家：AT BE BG CH CY CZ DE DK EE EL ES FI FR HR HU IE IS IT LT LU LV MT NL NO PL PT RO SE SI SK UK。EU27_2020、EU28、EU27_2007 三个聚合码排除。
- 篇中变量 `wrkenv` 指事故发生时所在的物理场所类别，与 `deviation`（事故前偏差经过）、`modinj`（接触方式，即伤害施加方式）、`bodypart`（伤害部位）、`workstation`（hsw_ph3_01，是否在固定或移动工作站）是相互独立的变量，写作时不得混称。

## 2. 作业环境编码（wrkenv，15 类）

| 代码 | 英文名称 | 中文名称 | 是否 13 类主分析 | 短码 |
|---|---|---|---|---|
| IND | Industrial site | 工业场地 | 是 | ind |
| CON | Construction site, construction, opencast quarry, opencast mine | 建筑工地（含露天采石与露天矿） | 是 | con |
| AGR | Farming, breeding, fish farming, forest zone | 农林养殖林区 | 是 | agr |
| SERV | Tertiary activity area, office, amusement area, miscellaneous | 商业服务与办公区 | 是 | serv |
| HLTH | Health establishment | 医疗场所 | 是 | hlth |
| PUB | Public area | 公共区域 | 是 | pub |
| HOM_IN | In the home | 在住所 | 是 | homin |
| SPRT | Sports area | 运动场所 | 是 | sprt |
| AIR | In the air, elevated, excluding construction sites | 空中或高处（不含建筑工地） | 是 | air |
| UNDGRD | Underground, excluding construction sites | 地下（不含建筑工地） | 是 | undgrd |
| WTR | On/over water, excluding construction sites | 水面或水上（不含建筑工地） | 是 | wtr |
| HPR | In high pressure environments, excluding construction sites | 高压环境（不含建筑工地） | 是 | hpr |
| OTH | Other | 其他 | 是 | oth |
| NINFO | No information | 未指明 | 否，报 NINFO 份额 | 无 |
| TOTAL | Total | 官方上报合计 | 否，敏感性分母 | 无 |

- 13 类主分析集合 = 上表前 13 行。字段短码 `ind`、`con`、`agr`、`serv`、`hlth`、`pub`、`homin`、`sprt`、`air`、`undgrd`、`wtr`、`hpr`、`oth`（如 `n_ind_ge4`、`share_ind_fat`、`src_pub_fat`）。

## 3. 严重度编码（severity，2 类）

- `D_GE4`：事故后 4 个完整日历日及以上缺勤的非致死事故，字段后缀 `ge4`。
- `FAT`：致死事故（事故后 1 年内死亡），字段后缀 `fat`。
- 本数据集只含这两类严重度（阶段 1 核对 category 数 2），因此与 hsw_mi07 不同，无法再做 D4-6 等细分档的对照。

## 4. 口径定义

- 主分母 13 类合计 `s13 = sum(13 类主分析计数)`：`src_c = n_c / s13`，字段 `src_{短码}_{ge4|fat}`，为本篇主口径（阶段 1 判 GO 时锁定，回应官方文件提示的 NINFO 偏多导致 TOTAL 分母份额被低估）。
- 敏感性分母 `TOTAL`：`share_c = n_c / TOTAL`（官方上报事故总数），字段 `share_{短码}_{ge4|fat}`。
- `ninfo_share = NINFO / TOTAL`，`cov = s13 / TOTAL`，`resid = TOTAL - s13 - NINFO`，`resid_share = (TOTAL - s13 - NINFO) / TOTAL`。
- `valid`：`TOTAL > 0` 且 `s13 > 0`（两类都成立份额才可定义）。
- `main_ge4` / `main_fat`：等于 `valid_ge4` / `valid_fat`，主样本为有官方 TOTAL 且 13 类合计大于零的国年，全量报告 NINFO 份额。
- `clean_ge4`：`valid_ge4` 且 `ninfo_share_ge4 <= 0.20`。
- `clean_fat`：`valid_fat` 且 `ninfo_share_fat <= 0.20` 且 `total_fat >= 20`。
- `complete_pair`：`clean_ge4` 且 `clean_fat`，完整报告子集。
- `fat_ge20` / `fat_ge10`：`valid_fat` 且 FAT TOTAL ≥ 20 起 / ≥ 10 起。
- `flag_b_pair`：该国家年任一严重度任一单元格带 b 旗标的合并标记。旗标含义沿用 Eurostat：`b` 时间序列断点，`u` 低可靠性，`e` 估计值。全表旗标计数 b 1,095 个、u 5 个、e 9 个，u 与 e 全部落在 EU 聚合码，国家层面只有 b。
- 主比较年：2014（数据集首年）与 2024（最新完整年），两年 `flag_b_pair` 均为 0。2020 年主年度轨迹单列或剔除（见样本计数）。

## 5. 面板规模与样本计数

- 网格：31 国 × 11 年 = 341 个国年。`wrkenv_panel.csv` 341 行 × 110 列。
- 各年样本计数：

| 年份 | main_ge4 | main_fat | clean_ge4 | clean_fat | complete_pair | flag_b_pair | fat_ge20 | fat_ge10 |
|---|---|---|---|---|---|---|---|---|
| 2014 | 26 | 26 | 23 | 17 | 17 | 0 | 22 | 24 |
| 2015 | 26 | 26 | 23 | 18 | 18 | 0 | 22 | 24 |
| 2016 | 26 | 26 | 24 | 20 | 20 | 0 | 23 | 24 |
| 2017 | 26 | 26 | 23 | 16 | 16 | 3 | 21 | 23 |
| 2018 | 27 | 27 | 23 | 17 | 16 | 0 | 22 | 25 |
| 2019 | 27 | 27 | 25 | 17 | 17 | 1 | 22 | 26 |
| 2020 | 28 | 28 | 25 | 17 | 16 | 29 | 22 | 25 |
| 2021 | 28 | 28 | 25 | 17 | 16 | 0 | 21 | 24 |
| 2022 | 28 | 28 | 24 | 17 | 16 | 1 | 22 | 26 |
| 2023 | 28 | 28 | 26 | 18 | 18 | 2 | 23 | 26 |
| 2024 | 28 | 28 | 25 | 17 | 15 | 0 | 22 | 24 |

- 覆盖变化：2014–2017 年有效 26 国（缺 BE、EL、FI、IS、SE），2018 年 EL 进入（27 国），2019 年 UK 仍有数据（27 国，IS 仍缺），2020 年起 IS 进入、UK 停止（28 国，缺 BE、SE、UK）。BE 与 SE 在全部 11 年均为 TOTAL 等于 NINFO、13 类合计为零，始终不进 valid。两年都有效的国家 25 个，也是 11 年全期都有效的 25 个（AT BG CH CY CZ DE DK EE ES FR HR HU IE IT LT LU LV MT NL NO PL PT RO SI SK）。
- b 旗标：2020 年 29 国年（D_GE4 与 FAT 均为 29，含 28 个有效国年与 BE），2017 年 3 国（DE、FR、IT），2019 年 1 国（ES），2022 年 1 国（FR），2023 年 D_GE4 1 国、FAT 2 国（EL、NO），2014、2015、2016、2018、2021 与 2024 年为 0。
- 2024 年完整度：D_GE4 NINFO 份额中位 0.47%，最大 83.13%（NO），超过 20% 的 3 国为 DK、FR、NO，覆盖率最低 NO 0.1688。FAT NINFO 份额中位 0，最大 86.21%（IE），超过 20% 的 5 国为 DK、FI、HR、IE、IT，覆盖率最低 IE 0.1379。2014 年 D_GE4 超过 20% 的 3 国为 DK、FR、NO（最大 81.80%），FAT 5 国为 DK、FR、IT、NO、SK（最大 70.49%）。
- 2024 年 FAT TOTAL 中位 42 起、最小 4 起、最大 830 起（FR），低于 20 起 6 国（CY、EE、IS、LU、MT、SI），低于 10 起 4 国（CY、IS、LU、MT）。2014 年 FAT TOTAL 中位 67.5 起、最小 4 起（MT），低于 20 起 4 国（CY、EE、LU、MT），低于 10 起 2 国（CY、MT）。D_GE4 每国均远高于 10 起（2024 年最小 1,320 起），不存在小计数问题。

## 6. 字段说明（wrkenv_panel.csv）

| 字段 | 类型 | 说明 |
|---|---|---|
| geo | 字符 | 两字母国家代码 |
| year | 整数 | 年份，2014–2024 |
| flag_b_pair | 0/1 | 国年任一严重度带 b 旗标 |
| main_ge4 / main_fat | 0/1 | 等于 valid，主样本 |
| clean_ge4 / clean_fat | 0/1 | 完整报告子集（NINFO ≤ 20%，FAT 另需 TOTAL ≥ 20） |
| complete_pair | 0/1 | 双严重度完整报告 |
| fat_ge20 / fat_ge10 | 0/1 | FAT TOTAL 计数门槛子集 |
| total_ge4 / total_fat | 数值 | 官方 TOTAL 计数 |
| sum13_ge4 / sum13_fat | 数值 | 13 类作业环境计数合计 |
| ninfo_ge4 / ninfo_fat | 数值 | NINFO 计数 |
| valid_ge4 / valid_fat | 0/1 | TOTAL > 0 且 sum13 > 0 |
| cov_ge4 / cov_fat | 数值 | 覆盖比 sum13 / TOTAL |
| ninfo_share_ge4 / ninfo_share_fat | 数值 | NINFO / TOTAL |
| resid_ge4 / resid_fat | 数值 | TOTAL - sum13 - NINFO |
| resid_share_ge4 / resid_share_fat | 数值 | 残差份额 |
| flag_b_ge4 / flag_b_fat 等三组 | 0/1 | 该严重度该国年任一单元格的 b / u / e 旗标 |
| n_{短码}_{ge4\|fat} | 数值 | 13 类作业环境计数 |
| share_{短码}_{ge4\|fat} | 数值 | 敏感性分母 TOTAL 份额 |
| src_{短码}_{ge4\|fat} | 数值 | 主分母 13 类合计份额 |

## 7. 与阶段 1 的对账与口径说明

- 230 项断言全部通过：341 行网格、31 国、11 年、各年 valid 国家数与阶段 1 `coverage_by_year` 逐年相等、各年 D_GE4 与 FAT 的 b 旗标数与阶段 1 `flag_b_by_year` 逐年相等、2020 年 `flag_b_pair` 29 国、2014 与 2024 年 0 国、2024 年 NINFO 超 20% 的两组国家名单、FAT 计数门槛与国家数、2024 年 FAT TOTAL 中位 42 起与最小 4 最大 830，以及阶段 1 JSON 的 2014 与 2024 各年 13 类中位份额 26 项、2014 与 2024 年配对差中位数与为正国数 26 项、2014 至 2024 配对变化中位数 26 项逐一相等，另有 2024 年各国 FAT TOTAL 逐一相等。
- 口径说明（阶段 1 简报文字与 JSON 的表述差异）：阶段 1 简报写 2014 年 26 国缺 EL、FI、IS（含 UK），只列了 3 个缺国。按阶段 1 JSON 与本面板，2014 年 valid 为 26 国，缺的是 BE、EL、FI、IS、SE 五国（EL、FI、IS 当年 TOTAL 全为 NINFO，BE、SE 全部年份 TOTAL 等于 NINFO）。2024 年 valid 28 国，缺 BE、SE、UK。数字与阶段 1 JSON 完全一致，本节补全缺国名单，阶段 1 原始简报与 JSON 未改。
- 2024 年与 2014 年 D_GE4 与 FAT 的 valid 国家集合分别相同，因此配对差在两严重度间可用满额配对（2024 年 28 对，2014 年 26 对）。2014 与 2024 两年都有效的国家 25 个。

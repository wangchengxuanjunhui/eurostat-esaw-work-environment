# Table S1 Word 附表说明（round-010 Eurostat 作业环境）

2026-12-24 ｜ 对应 对抗自审_v02.md 的 P0-A（Table S1 未随稿提供核验）

## 文件

- Eurostat_WorkEnv_Table_S1.docx（283069 字节，横向 A4）
- Eurostat_WorkEnv_Table_S1.pdf（Word 导出，31 页）
- 生成脚本：_src\round010_wrkenv\build_table_s1_docx.py 与 convert_table_s1_pdf.py
- 校验记录：_src\round010_wrkenv\table_s1_docx_verify.json 与 table_s1_pdf_verify.json

## 结构

六部分，每部分一张表，各 341 数据行，表头跨页重复，列数 30/41/15/32/41/15。

- Part A 非致死事故 D_GE4 计数与样本指示（geo 至 nOTH）
- Part B D_GE4 13 类作业环境份额（SUM13 主分母）与 Wilson 95% 区间
- Part C D_GE4 13 类份额（官方 TOTAL 分母敏感性）
- Part D 致死事故 FAT 计数与样本指示
- Part E FAT 13 类份额（SUM13 主分母）与 Wilson 95% 区间
- Part F FAT 13 类份额（官方 TOTAL 分母敏感性）

英文列名与缩写对照写在文首 Columns 段，全名版权威表为 阶段2-Eurostat作业环境\Table_S1_country_year_full.csv（341 行 × 162 列，sha256 前 16 位 4c49bbca961f53a7）。

## 对账与校验

- 数据源 341 行 × 162 列，31 国 2014 至 2024，首行 AT 2014，末行 UK 2024
- valid D_GE4 298 与 FAT 298，main 与 valid 一致
- 2024 年 main 28 与 28，clean 25 与 17，complete_pair 15，fat_ge20 22
- 2014 年 main 26 与 26，clean 23 与 17，complete_pair 17，fat_ge20 22
- flag_b_pair 合计 36（2020 年 29），flag_b_ge4 35，flag_b_fat 36
- 无效国年份额与区间留空，0 例外
- docx 读回 6 表，各 342 行（表头 1 加数据 341），表头与首末行逐格一致，表头跨页重复标记在位
- PDF 31 页，文本块越界 0，每页表头在位，六部分起始页 1 / 7 / 12 / 17 / 22 / 27
- 目检 p01、p07、p17、p27，无裁切无重叠无缺字

## 边界

本步只生成 Word 与 PDF 附表及校验记录，未改稿件正文、表 1 至表 7、图件、阶段 2 原结果、文献、公开仓库、台账与投稿锁。

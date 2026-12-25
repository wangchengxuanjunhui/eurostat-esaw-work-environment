# 门禁核验 v0.27

- 稿件：`Manuscript_draft_v0.27.md`（450 行，6 表，5 图注，21 条文献，摘要 199 词，102,963 字符，较 v0.26 多 2,014 字符），v0.26 及更早原稿保留未改。
- 回应 `对抗自审_v026.md` 的主审 Major revision：P1-1、P1-2、P1-3 与 P2-1 至 P2-4；由 `_src/round010_wrkenv/make_v27.py` 逐项断言生成（`make_v27_check.json` 断言 0 失败）；新增补充表 `Eurostat_WorkEnv_Supplementary_Table_S17.md` 与 `Eurostat_WorkEnv_Supplementary_Table_S18.md`，分别由 `_src/round010_wrkenv/make_supp_s17_v027.py` 与 `make_supp_s18_v027.py` 从阶段 2 v0.27 JSON 生成（断言 0 失败）。
- 稿件修订：
  - P1-1 2014 至 2024 变化分析改用受限完整报告配对面板：§2.2 写明 D_GE4 n = 22、FAT n = 13，25 国固定面板降为敏感性分析；§2.3 MDC 模型改用 n = 22 与 n = 13；§3.1 补 22 国 clean_ge4 与 13 国 clean_fat 的构成；§3.5 与表 4 的 S2 改为 −0.26 个百分点（95% CI −2.51 至 2.05，Wilcoxon p = 0.7332，BH q = 0.8519），S3 改为 +0.25 个百分点（95% CI −4.95 至 4.15，p = 0.9165，q = 0.9165）；表 4 两行 n 改为 22 与 13，表注注明 25 国固定面板 −0.53 与 +1.50 及 p = 0.4751 与 0.0814 为敏感性参照。§3.5 的 MDC 改为 2.63（Bonferroni 3.91、配对 t 2.47、符号检验 9.60）与 4.80（8.06、4.30、11.74），90% 区间改为 −2.14 至 1.34 与 −4.95 至 4.15；摘要 MDC 改为 2.63 与 4.80 词数仍 199；Discussion 与 Limitations 同步改为受限面板数值并保留 25 国固定面板敏感性 2.42 与 7.24。全 13 类受限面板结果新建 Table S18（D_GE4 与 FAT 各 13 类，含升/降/平计数、Wilcoxon p 与 BH q、s 及 25 国固定面板参照行）。
  - P1-2 主基准改用同提取同分母 2024 EU27 汇总：§3.2 写入 2024 EU27 非致死 IND 36.38%、SERV 20.40%、PUB 11.59%、CON 11.34%、HLTH 7.27% 与致死 PUB 29.20%、IND 23.59%、CON 18.79%、AGR 10.78%、SERV 8.18%，并给出五类国家中位对 EU27 的差值与平移 95% 区间；写明排序 Spearman ρ 0.9835（D_GE4）与 0.9665（FAT）、前五类及顺序一致；写明比较边界（EU27 为单一计数加权汇总无抽样方差、国家集合含 CH 与 IS 或 CH 与 NO 且缺部分 EU27 成员国、NINFO 14.57% 与 12.09% 对受限主样本中位 0.32% 与 0.00%、TOTAL 与 SUM13 份额最大差 5.30 与 3.54 个百分点不得混比、未作正式检验，2023 EU27 对照降为 S14 敏感性参照）。新建 Table S17（Panel A 2024 EU27 计数与双分母份额、Panel B 与 C 两类严重度 13 类对照、Panel D 同受限国家集合计数加权对 EU27）。
  - P1-3 主文减负：表 3 表注删去精确置换尾计数 k = 256 等明细，改指向 Table S11（S11 原已载全部尾计数与零差值明细）；§2.3 删去 S1 至 S6 情景映射，改为指向 Table S12；§3.5 删去置换 p、符号检验 p 与七个阈值情景的全部细节，改为一句话指向 Table S12 并注明置换与符号检验见 Table S11 与 S18。
  - P2-1 §3.2 显式列出含零与非零全部类别：D_GE4 含零 5 类（IND、CON、PUB、UNDGRD、WTR）与 FAT 含零 6 类（IND、CON、AGR、PUB、AIR、WTR），排除零 D_GE4 8 类（AGR、SERV、HLTH、HOM_IN、SPRT、AIR、HPR、OTH）与 FAT 7 类（SERV、HLTH、HOM_IN、SPRT、UNDGRD、HPR、OTH）。
  - P2-2 表 6 标题与表注明确为摘录（extract of Supplementary Tables S10 and S13），保留主文三类重点类别。
  - P2-3 §3.5 类别与数值一一对应改写，符号计数分列（PUB −0.55、CON −0.49、AGR −0.35、IND −0.26），不再合并叙述。
  - P2-4 Discussion 末补非因果的预防与检查相关性段：说明本结果只定位致死与非致死事故构成差异较大的作业环境（公共区域、建筑工地、农林区域相对偏高，工业场地、商业服务与办公区域非致死占比更高），不识别原因、不评价干预效果，任何针对性预防或检查评估需事故机制、暴露与就业分母数据。
- 机器核对：`make_v27.py` 断言 0 失败（摘要 199 词、450 行、旧 25 对与旧措辞已移除、新数值与阶段 2 JSON 一致、S17 与 S18 存在）；`check_v27.py` 851 项 PASS 0 失败（在 v0.26 的 726 项基础上更新版本与口径锚点，新增 S17、S18、受限面板、基准边界与 P1-3 移除项对账）。
- 门禁：writing_check 稿件、S17 与 S18 均通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），gate_text 稿件、S17 与 S18 均 FAIL 0 / WARN 0，writing-gate 稿件 PASS（AI 率 40.3 low，无阻断无警告）、S17 PASS_WITH_WARN（AI 率 64.7 medium，无阻断项）与 S18 PASS_WITH_WARN（AI 率 65.4 medium，无阻断项）。
- 未改：v0.26 及更早原稿、表 1 至表 6 主体、图件 1 至 5 源文件、阶段 2 原数据与结果、文献 1 至 21、Table S11 至 S16 内容、STROBE 清单、公开仓库、台账与投稿锁，未推飞书。
- 下一步：STROBE 清单更新 v0.27（含 S17 与 S18 与受限面板口径）、公开仓库同步 v0.27，随后门 B 复评 v0.27，再 Safety Science 排版、门 A 逐页目检、门 C、paper_quality_gate 与投稿。

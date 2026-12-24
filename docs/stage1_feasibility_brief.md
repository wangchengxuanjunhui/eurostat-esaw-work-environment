# Eurostat ESAW 作业环境构成与严重度梯度：阶段 1 正式查新与可行性简报（round-010 候选 1）

> 日期：2026-12-24 ｜ 性质：阶段 1 正式查新与数据可行性核查
> 数据依据：同目录 `stage1_wrkenv_check.py`、`stage1_wrkenv_check.json`、`_cache/hsw_ph3_02_NR_all.json`（Eurostat API 只读取数，unit=NR，sex=T，age=TOTAL，nace_r2=TOTAL，severity=D_GE4 与 FAT，time 2014 至 2024 全量 11 年。未改任何稿件、台账或锁）
> 检索工具与时间：paper_search（OpenAlex、Crossref、Europe PMC、PubMed、arXiv 合并检索）与 Eurostat Statistics Explained 网页读取，2026-12-24 傍晚

## 1. 检索式与覆盖

- 检索式 A：`Eurostat ESAW working environment occupational accidents severity fatal non-fatal European countries`，OpenAlex、Crossref、Europe PMC、arXiv 返回 10 条，PubMed 无命中。
- 检索式 B：`working environment place of accident fatal non-fatal occupational injuries shares European countries comparison`，OpenAlex、Crossref、Europe PMC、arXiv 返回 10 条，PubMed 无命中。
- 检索缺口如实记录：Semantic Scholar 本轮限流未返回（Rate limited by api.semanticscholar.org），Google Scholar 未跑，写作阶段补检，不在方法中宣称全库穷尽。
- 官方产品核对：读取 Eurostat Statistics Explained 条目《Accidents at work - statistics on causes and circumstances》（页面标注 Data extracted in November 2025，Planned update 21 January 2027），其中 Working environment 一节给出 2023 年 EU 合计口径的作业环境构成，另含按 5 个 NACE 部门的示例与按年龄组的 EU 分组图。

## 2. 检出的邻近文献与官方统计产品

| 来源 | 做了什么 | 与本篇的差别 |
|---|---|---|
| [Accidents at work - statistics on causes and circumstances](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Accidents_at_work_-_statistics_on_causes_and_circumstances)（Eurostat Statistics Explained，2025 年 11 月取数，2023 年数据） | 给出 EU 合计 2023 年作业环境构成：非致死工业场地 32.0%、商业服务与办公区 17.8%、公共区域 10.2%、建筑工地 10.2%，致死公共区域 25.0%、工业场地 19.8%、建筑工地 16.9%、农林养殖林区 10.6%，另给 5 个 NACE 部门与年龄组的 EU 分组，并提示未指明比例偏高使份额被低估 | 只有 EU 合计与 5 个部门示例，不做 31 国国家层面的作业环境构成分布、国家间离散度、同国致死减非致死配对差，也不做 2014 至 2024 年同国配对变化 |
| [Descriptive analysis and a proposal for a predictive model of fatal occupational accidents in Spain](https://doi.org/10.1016/j.heliyon.2023.e22219)（Fuentes Bargues 等 2023，Heliyon） | 西班牙致死职业事故的描述分析与预测模型 | 单国，非 ESAW 跨国作业环境构成比较 |
| [European Countries Social and Working Conditions Association with Fatal and Non-fatal Occupational Accidents](https://doi.org/10.1007/978-3-319-60525-8_10)（Coelho 2017，AISC） | 欧洲各国社会与工作条件同致死和非致死事故的关联 | 分析对象是国家层面宏观条件，不是事故场所构成 |
| [Social, cultural and working conditions determinants of fatal and non-fatal occupational accidents in Europe](https://doi.org/10.31306/s.62.3.5)（Coelho 2020，Sigurnost） | 用 Eurostat 2014 年数据做社会文化与劳动条件决定因素相关分析 | 同上，不含作业环境分布 |
| [Working conditions and occupational accidents: focus on indicators of non-standard work arrangements in Belgium and Europe](https://biblio.ugent.be/publication/8538983)（Alali 2017，根特大学学位论文） | 比利时与欧洲非标准用工与职业事故 | 关注用工安排，不涉作业环境构成的国家比较 |
| [Fatal occupational accidents in the Nordic countries 2003–2008](https://doi.org/10.6027/tn2011-501)（Gústafsson 与 Tómasson 2011，TemaNord） | 北欧四国致死职业事故描述 | 地区限定，非 ESAW 全欧作业环境构成与严重度配对 |
| [Evaluation of Occupational Accidents’ Statistics in Turkey](https://doi.org/10.46660/ijeeg.v14i1.117)（Çınar 与 Şensöğüt 2023，IJEEG） | 土耳其职业事故统计评估 | 单国统计评估，非跨国构成比较 |
| [Occupational accidents in Slovak Military Forests and Estates: incidence, timing, and trends over 10 years](https://doi.org/10.3389/fpubh.2024.1369948)（Allman 等 2024，Frontiers in Public Health） | 斯洛伐克军队林业 10 年事故发生率与时间趋势 | 单国单行业，非跨国构成比较 |
| [Analysis of the causes and preventive measures of fatal fall-related accidents in the construction industry](https://doi.org/10.1016/j.asej.2022.101712)（Rafindadi 等 2022，Ain Shams Engineering Journal） | 建筑业致死坠落事故原因与预防措施综述 | 单行业致死坠落，非 ESAW 作业环境构成的国家层面配对分析 |

## 3. 查新判定

- 直接同题未检出：两组检索式在 OpenAlex、Crossref、Europe PMC、arXiv、PubMed 可返回范围内均未检出以 ESAW 作业环境（working environment，`wrkenv`）行政数据做多国、致死与非致死双口径构成比较的同行评议论文。
- 官方产品为 EU 合计口径且部门限定：Statistics Explained 只给 EU 合计与 5 个 NACE 部门的 2023 年作业环境构成，没有 31 国国家层面的构成分布、国家间离散度、同国致死减非致死的作业环境谱差，也没有 2014 至 2024 年同国配对变化。该条目同时说明未指明（no information）比例偏高会让份额成为下限，本篇把 NINFO 份额与完整报告子集列为必报项。
- 与在投论文的区分：本流水线在投 Industrial Health 稿中，0592 用 Phase III `deviation`（事故发生前偏差经过），0599 用 `modinj`（接触方式，即伤害施加方式），0596 用 `bodypart`（伤害部位），0594 用 ISCO 职业大类，0590 用企业规模，0593 用缺勤时长，0589 用总发生率跨国趋同，0600 用 NACE 行业构成，0602 用伤害类型。本篇变量为 `wrkenv`（作业环境，即事故发生时所在的场所类别，13 个有效类加 NINFO），数据集为 `hsw_ph3_02`，与上述各变量在概念与字段上均不同，须在引言明确写出作业环境与接触方式、偏差经过以及 workstation（工作站，`hsw_ph3_01`）的区别。
- 新颖性缺口定位：现有研究只到 EU 合计与单国单行业，缺少国家层面作业环境构成份额的跨国分布、同国致死与非致死配对谱差（公共区域与建筑工地、农林养殖林区在致死端份额抬高，工业场地与商业服务及办公区在非致死端占优）、2020 年断点约束下的稳健性以及 2014 至 2024 年同国配对变化。
- 官方定义提醒：working environment（wrkenv）指事故发生时所在的物理场所类别（工业场地、建筑工地、农林养殖林区、商业服务与办公区、医疗场所、公共区域等 13 类），与 workstation（hsw_ph3_01，是否在固定或移动工作站）是两个独立变量。写作时不得把二者混称。

## 4. 数据实测结果与口径风险

数据源：Eurostat `hsw_ph3_02`，label 为 Accidents at work by sex, age, severity, NACE Rev. 2 activity and working environment，更新日期 2026-10-21。维度为 freq、wrkenv（15 类：TOTAL、NINFO、IND、CON、AGR、SERV、HLTH、PUB、HOM_IN、SPRT、AIR、UNDGRD、WTR、HPR、OTH）、severity（12 类，本核查取 D_GE4 与 FAT）、nace_r2（单一取值 TOTAL，即全行业）、sex（T）、age（TOTAL）、unit（NR）、geo（31 个欧洲国家）、time（2014 至 2024 共 11 年）。旗标只有 b、u、e 三类，去重后 b 1,095 个、u 5 个、e 9 个，其中 e 与 u 旗标全部落在 EU 汇总地理代码上，国家层面只有 b 旗标。

- 样本与国家数（以官方上报 TOTAL 存在且 13 类合计大于零计）：2014 年 D_GE4 26 国、FAT 26 国，2024 年 D_GE4 28 国、FAT 28 国。2014 年缺 EL、FI、IS，含 UK。2024 年含 EL、FI、IS，不含 UK，25 国两年都有。
- 完整度：2024 年 13 类合计除以 TOTAL 的中位 0.9952（D_GE4）与 1.0000（FAT），NINFO 份额中位 0.47% 与 0。NINFO 份额最大为 83.13% 与 86.21%。NINFO 超过 20% 的国家 2024 年 D_GE4 为 3 国（DK、FR、NO），FAT 为 5 国（DK、FI、HR、IE、IT），2014 年 D_GE4 同为 3 国（DK、FR、NO），FAT 为 5 国（DK、FR、IT、NO、SK）。覆盖率最低的国家 2024 年 D_GE4 为 NO 0.1688，FAT 为 IE 0.1379，即这类国家其余类别缺报严重，主样本须并列 NINFO 份额并设完整报告子集。
- 致死端计数：2024 年 FAT TOTAL 每国中位 42 起、最小 4 起、最大 830 起，低于 20 起 6 国（CY、EE、IS、LU、MT、SI），低于 10 起 4 国（CY、IS、LU、MT）。2014 年主样本 FAT TOTAL 中位 67.5 起、最小 4 起、低于 20 起 4 国（CY、EE、LU、MT），低于 10 起 2 国（CY、MT）。D_GE4 每国均远高于 10 起，不存在小计数问题。
- 旗标：b 旗标集中在 2020 年（D_GE4 与 FAT 均为 29 个国年计数，主样本 28 国全在内，另含未进主样本的 SE），2017 年 3 个，2019 与 2022 年各 1 个，2023 年 D_GE4 1 个与 FAT 2 个，2014、2015、2016、2018、2021 与 2024 年为 0。2020 年因 b 旗标须单列或剔出主变化。
- 2024 年主值（13 类合计分母，国家中位份额）：D_GE4 为工业场地 IND 37.95%（IQR 26.80–42.56）、商业服务与办公区 SERV 19.28%（15.54–20.56）、公共区域 PUB 13.83%（10.53–17.59）、建筑工地 CON 9.82%（6.33–13.29）、医疗场所 HLTH 5.83%（3.81–7.39）、农林养殖林区 AGR 3.13%（1.89–4.54）。FAT 为公共区域 PUB 27.14%（20.39–32.13）、工业场地 IND 21.52%（13.33–25.00）、建筑工地 CON 21.49%（14.56–28.75）、农林养殖林区 AGR 9.09%（3.70–13.92）、商业服务与办公区 SERV 3.90%（0–5.56）、在住所 HOM_IN 0.62%（0–2.01）。
- 2014 年对照（13 类合计分母）：D_GE4 为 IND 37.06%、SERV 17.41%、PUB 13.10%、CON 9.48%、HLTH 4.42%、AGR 4.23%。FAT 为 PUB 34.75%、IND 19.46%、CON 18.63%、AGR 8.22%、SERV 3.77%、HOM_IN 1.17%。
- 2024 年同国年 FAT 减 D_GE4 配对差（28 对，13 类合计分母）：公共区域 PUB +13.95pp（24/28 为正）、建筑工地 CON +10.86pp（24/28）、农林养殖林区 AGR +4.81pp（22/28）、工业场地 IND −16.70pp（2/28）、商业服务与办公区 SERV −14.25pp（0/28）、医疗场所 HLTH −5.69pp（1/28）。2014 年同口径 26 对方向一致：PUB +17.60pp（23/26）、CON +8.22pp（20/26）、AGR +3.97pp（21/26）、IND −19.81pp（1/26）、SERV −13.51pp（1/26）、HLTH −4.34pp（0/26）。
- 2014 至 2024 同国配对变化（25 国）：D_GE4 中位变化最大的为医疗场所 HLTH +1.08pp（17 升 6 降）、商业服务与办公区 SERV +0.79pp（16 升）、在住所 HOM_IN +0.37pp（19 升），工业场地 IND −0.53pp（11 升 13 降）、建筑工地 CON −0.53pp（10 升）、公共区域 PUB −0.50pp（10 升）。FAT 为建筑工地 CON +1.50pp（15 升 9 降）、农林养殖林区 AGR +0.89pp（13 升），公共区域 PUB −1.25pp（9 升 14 降），其余类别中位变化为零。整体构成十年间相对稳定，非致死端医疗场所与商业服务份额小幅上升，致死端建筑工地小幅上升、公共区域小幅下降。
- 口径风险：① 致死端计数小，2024 年 6 国低于 20 起，作业环境份额不稳定，须设计数门槛或年份合并。② NINFO 极值接近 86%（IE 2024 年 FAT），个别国家几乎全部未指明，须设门槛或完整报告子集并写清排除影响。③ 与 0592、0599 同属 Phase III 编码，审稿可能视为同源切片，须在引言正面区分作业环境与 deviation、contact mode 的编码差异。④ 官方 Statistics Explained 已给 EU 合计与 5 部门示例，增量须放在国家层面异质性、同国配对差与十年变化。⑤ 生态描述性研究，不能推到个体层面。⑥ 2020 年 b 旗标覆盖全部国家年，须单列或剔除。

## 5. 阶段性结论

GO（有条件）：直接同题未检出，官方统计产品为 EU 合计口径且只看 5 个部门，本篇的国家层面构成分布、国家间离散度、同国致死与非致死配对差与 2014 至 2024 配对变化有明确增量空间，但属同数据源结局构成维度的新切片，增量偏窄，须按探索性描述定位并在引言、方法与限制中正面区分接触方式、偏差经过、伤害部位三篇在投稿。进入阶段 2 建 `阶段2-Eurostat作业环境/`，数据字典与分析计划须写入以下约束：主分母用作业环境 13 类合计并全量报告 NINFO 份额，官方上报 TOTAL 分母为敏感性。主样本为 TOTAL 存在且大于零、13 类合计大于零的国家，另报 NINFO 不超过 20% 且 FAT TOTAL 不少于 20 起的完整报告子集。主比较年 2014 与 2024，2020 年单列或剔除 b 旗标年。同国年配对用 bootstrap 与配对检验且按国家整群。主结局预指定为 2024 年 FAT 减 D_GE4 的公共区域、建筑工地、工业场地三类作业环境份额差。写作时交代 hsw_ph3_02 覆盖全行业（nace_r2=TOTAL）与 2014 至 2024 年国家覆盖变化（2014 年 26 国缺 EL、FI、IS 含 UK，2024 年 28 国含 EL、FI、IS 不含 UK）。

## 6. 下一步

阶段 2：建 `阶段2-Eurostat作业环境/`，落数据字典（hsw_ph3_02 维度、31 国代码、13 类作业环境与 NINFO 口径、b u e 旗标定义、国家覆盖与主样本流）与分析计划（主表 4 至 6 张、图 4 幅、敏感性清单与预指定结局），复用本轮缓存 `_cache/hsw_ph3_02_NR_all.json` 不再重复拉全量原始数据。目标刊按 2026-12-24 选刊新规三档：首选 Medicine (Baltimore)（SCIE，JCR Q2，新锐医学 4 区，非 Top，IF 2.0，2026-12-24 核，付费 OA 须先发 APC 确认单），备选 Journal of Occupational Medicine and Toxicology（SCIE，JCR Q2，新锐医学 3 区，非 Top，IF 3.2，2026-12-24 核），保底 Safety Science（SCIE，新锐工程技术 2 区，非 Top，IF 6.2，无 APC，2026-12-24 核）或 International Archives of Occupational and Environmental Health（SCIE，JCR Q2，中科院医学 3 区，非 Top，IF 2.7，无 APC，2026-12-24 核）。

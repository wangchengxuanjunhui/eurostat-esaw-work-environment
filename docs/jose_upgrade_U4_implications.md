# R-03 内容升级 U4：结论强度校准、作业场所安全含义与退稿意见对应增量（2026-12-30）

- 稿件：阶段3-Eurostat作业环境（round-010 候选 1，Eurostat ESAW hsw_ph3_02 作业环境构成，29 国 2014–2024）
- 目的：回应 Safety Science 退稿意见（lack of sufficient novelty、results too premature），按首选 JOSE 改投标准执行第③步内容升级 U4（结论强度与含义：不显著结果照实报，不写因果，补检查、预防与作业场所设计含义，写清与 Safety Science 退稿意见对应的实质增量）
- 脚本：`upgrade_U4_implications.py`
- 结果：`upgrade_U4_implications.json`
- 断言：62 项，0 失败（U1 至 U4 累计 252 项）
- 输入 sha256 前 16 位：wrkenv_panel `b838b8161039a480`，results_main_restricted_v09 `0e6b1ea65ab70e78`，results_change_restricted_v027 `78c82dc854537f1d`，upgrade_U1 `b0cfeb45bccee94d`，upgrade_U2 `c892c29c37cf16dd`，upgrade_U3 `d90494eabf65d65d`，Manuscript_draft_v0.34 `17d6f35400729fe5`（全文哈希见结果 JSON inputs 字段）
- 边界：只读输入，不改 v0.34 稿、原始数据、公开仓库、投稿锁与投稿台账，未投稿未上锁

## 一、方法与口径

1. **A 原稿结论强度审计**：对 v0.34 正文（References 之前，共 181 行）做 15 组因果、风险与过度声称关键词扫描，逐次命中按语境分类（否定或边界语境 caveated_or_negated、统计术语、引用他人工作 cites_other_work、官方产品名 official_or_third_party、描述性比较），并核验非检出表述（no change was detected、non-detection does not imply equivalence、minimum detectable change 等）是否在位。
2. **B 主张—证据阶梯**：5 条核心主张逐条挂接冻结结果中的效应量、95% CI、样本量、Wilcoxon p 与 BH q，标注证据层级与允许的措辞上限与禁用措辞。
3. **C 含义量化**：基于面板计数重算受限主样本重点类别中位（与 results_main_restricted_v09 最大差小于 0.01 个百分点），并新增三类致死高发场所（公共区域 PUB、建筑工地 CON、农林养殖林区 AGR）合并份额、同国同年配对差中位与 seeded bootstrap 95% CI（seed 20261224，B=2,000，按国家对重抽样）、配对符号计数、受限主样本计数加权合并构成、受限主样本对全有效样本的分类事故覆盖份额、FAT PUB 与 D_GE4 IND 国家中位跨五套规格的范围，以及同国同年 13 类配对差之和为零的恒等核验。
4. **D 措辞规则 C1 至 C7**：JOSE v1 写作、表注与 STROBE 须遵守的结论强度规则。
5. **E JOSE v1 预写英文段落**：Conclusions、Implications for occupational safety practice 与摘要结论句，并对段落内全部数字做白名单核验。
6. **F 退稿意见对应增量**：把 Safety Science 退稿原话逐句对应到 U1 至 U4 新增证据与断言计数。

## 二、A 原稿结论强度审计（v0.34 正文 181 行）

**关键词扫描结果**

| 词族 | 命中数 | 语境分类 | 判定 |
|---|---:|---|---|
| cause 族（cause/causal/causation） | 7 | 否定或边界 5，引用他人 1，官方产品名 1 | 无不适当因果声称 |
| effect（单数名词） | 1 | 否定语境 1（cannot be used to estimate the effect of any prevention or inspection measure） | 通过 |
| random-effects（统计术语） | 13 | 均为随机效应模型术语 | 通过 |
| risk | 8 | 否定或边界 8（not population or employment risks、cannot be read as the risk 等） | 通过 |
| attributable 族 | 2 | 引用他人 1（Takala 全球估计），否定语境 1 | 通过 |
| prevent 族 | 3 | 引用背景 1，否定语境 2 | 通过 |
| driver 族 | 1 | Castaldo 等他人研究转述 | 通过 |
| impact、due to、led to、determinant、prove、confirm、demonstrate | 0 | — | 无命中 |
| significant（裸用） | 1 | L145 joint test of year indicators p = 0.0073，紧接已说明非配对变化 | 列入 v1 措辞校准点 |

**非检出表述在位核验**

- no change was detected 出现 2 次（摘要与 Results L119）。
- non-detection does not imply equivalence 出现 1 次（摘要）。
- not that the composition was unchanged or equivalent to zero 出现 1 次（L119）。
- minimum detectable change 出现 7 次，2.63 与 4.80 个百分点均出现在摘要与 Results。

**v1 需处理的三处措辞点**：L145 裸用 significant 改为给出 p 值与检验对象。L1 Safety Science 版本头在 v1 重写题名页时移除。其余命中均为否定语境、他人研究转述或官方产品名，保留。

**结论**：v0.34 结论强度总体合规，未见因果化或风险化表述，主要校准空间在把 U1 至 U3 的新证据写进结论，并按 JOSE 读者补实践含义段。

## 三、B 主张—证据阶梯（5 条）

| 编号 | 核心主张 | 证据层级 | 关键统计（效应量、95% CI、n、p/q） | 允许的措辞上限 |
|---|---|---|---|---|
| CLAIM-1 | 2024 年记录致死事故集中在公共区域、工业场地、建筑工地、农林区域 | 2024 受限主样本构成中位，n=17 | PUB 29.63%（95% CI 24.40 至 32.50）、IND 22.50%（14.81 至 26.27）、CON 17.72%（14.06 至 23.20）、AGR 9.27%（7.50 至 14.81） | median share，不写风险或概率 |
| CLAIM-2 | 非致死事故集中在工业场地、商业服务与办公区、公共区域 | 2024 受限主样本构成中位，n=25 | IND 39.07%（31.42 至 42.56）、SERV 19.35%（16.17 至 19.59）、PUB 13.21%（11.05 至 17.58）、CON 9.81%（6.77 至 13.16） | 份额，非率、非每名工人风险 |
| CLAIM-3 | 同国同年 FAT 与 D_GE4 作业环境构成不同：公共区域与建筑工地 FAT 更高，工业场地 FAT 更低 | 主结局 P1 至 P3，2024 complete pairs n=15。次要 S1 2014 n=17。阈值网格 30 组与留一与多分母稳健 | P1 PUB +15.50 个百分点（12.04 至 18.18，14/15 正，p=0.0008，q=0.0033，Newcombe 单国区间 13/15 排除 0），P2 CON +10.40（2.72 至 18.78，13/15 正，p=0.0022，q=0.0048，9/15 排除 0），P3 IND −19.33（−28.81 至 −9.15，14/15 负，p=0.0022，q=0.0048，10/15 排除 0）。2014：PUB +15.91、CON +8.25、IND −18.71。阈值网格 P1 至 P3 符号与 p 小于 0.05 均为 30/30。留一构成最大位移 0.69 个百分点，配对差最大位移 P1 至 P3 为 0.81，全部重点类别为 1.20 | 写 composition difference，不写成因或风险增加 |
| CLAIM-4 | 2014 至 2024 未检出构成变化，未检出不等于等价 | 次要结局 S2 与 S3，受限配对面板 D_GE4 n=22、FAT n=13，13 类 BH 后 0 显著 | S2 IND 变化 −0.26 个百分点（−2.51 至 2.05，p=0.7332，q=0.8519，MDC 2.63）。S3 CON +0.25（−4.95 至 4.15，p=0.9165，q=0.9165，MDC 4.80）。D_GE4 变化原始显著 3 个经 BH 归零，FAT 变化原始 0 | no change was detected，附 MDC 与不等价声明 |
| CLAIM-5 | 国家层构成排序与 Eurostat 官方汇总一致，并通过外部基准核验 | 外部官方产品对照（Eurostat 新闻稿 2025-12-02、hsw_mi08 与 hsw_ph3_02 交叉核对、EU27 2024 同提取基准） | 新闻稿复算 D_GE4 最大差 0.045 个百分点，FAT 0.2282，分行业 0.6245。hsw_mi08 与 hsw_ph3_02 的 EU27 总数全等。EU27 2024 排序 Spearman D_GE4 0.9835、FAT 0.9665 | 写 consistent with，不写 validated |

## 四、C 含义量化（每 100 起分类事故与受限主样本覆盖）

**4.1 重点类别国家中位份额（%，SUM13 分母，受限主样本）**

| 类别 | 2024 D_GE4（n=25） | 2024 FAT（n=17） | 2014 D_GE4（n=23） | 2014 FAT（n=17） |
|---|---:|---:|---:|---:|
| 工业场地 IND | 39.07 | 22.50 | 39.63 | 21.28 |
| 商业服务与办公区 SERV | 19.35 | 4.55 | 18.24 | 3.31 |
| 公共区域 PUB | 13.21 | 29.63 | 13.24 | 31.71 |
| 建筑工地 CON | 9.81 | 17.72 | 8.56 | 17.49 |
| 医疗场所 HLTH | 5.77 | 0.00 | 4.36 | 0.00 |
| 农林养殖林区 AGR | 3.25 | 9.27 | 4.26 | 10.62 |
| 三类合并 PUB+CON+AGR | 28.48 | 65.00 | 28.59 | 63.83 |

- 三类致死高发场所（公共区域、建筑工地、农林区域）合计约占每 100 起已分类致死事故的 65 起，对应非致死事故约 28 起。该合并份额为国家中位口径，不是计数加权口径。

**4.2 三类合并同国同年配对差（FAT 减 D_GE4，百分点）**

| 年份 | 配对数 | 配对差中位 | bootstrap 95% CI | 正/负 | 最小至最大 |
|---|---:|---:|---|---|---|
| 2024 | 15 | +37.23 | 29.56 至 40.92 | 15 / 0 | +5.78 至 +58.47 |
| 2014 | 17 | +36.38 | 29.53 至 39.78 | 17 / 0 | +6.80 至 +50.00 |

- 2024 年 15 个配对国年全部为正，区间下限 29.56 个百分点，方向与幅度不依赖单个国家。2014 年 17 个配对国年也全部为正。

**4.3 受限主样本计数加权合并构成（2024 与 2014）**

| 年份与严重度 | 国家数 | 已分类事故总数 | 三类合并计数 | 三类合并份额 | PUB | CON | AGR |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024 FAT | 17 | 2,602 | 1,498 | 57.57% | 712（27.36%） | 485（18.64%） | 301（11.57%） |
| 2024 D_GE4 | 25 | 2,024,226 | 620,792 | 30.67% | 255,579（12.63%） | 244,838（12.10%） | 120,375（5.95%） |
| 2014 FAT | 17 | 2,397 | 1,522 | 63.50% | 806（33.63%） | 447（18.65%） | 269（11.22%） |
| 2014 D_GE4 | 23 | 2,300,059 | 664,421 | 28.89% | 312,932（13.61%） | 248,171（10.79%） | 103,318（4.49%） |

- 口径说明：该表中位类别份额先按国家求中位再报告（4.1），本表为受限主样本国家计数直接加总的合并口径，两者是不同汇总量，不能混读。

**4.4 受限主样本对全有效样本分类事故的覆盖份额（%）**

| 年份 | D_GE4 国家数与覆盖 | FAT 国家数与覆盖 |
|---|---|---|
| 2024 | 25 / 28 国，81.63% | 17 / 28 国，85.59% |
| 2014 | 23 / 26 国，80.28% | 17 / 26 国，74.49% |

**4.5 国家中位跨五套规格的范围（2024，%）**

| 类别 | main SUM13 | main TOTAL | fixed25 SUM13 | full28 SUM13 | full28 TOTAL | 范围 |
|---|---:|---:|---:|---:|---:|---|
| FAT PUB | 29.63 | 29.03 | 28.57 | 27.14 | 26.30 | 26.30 至 29.63（跨度 3.33） |
| D_GE4 IND | 39.07 | 37.03 | 39.07 | 37.95 | 34.35 | 34.35 至 39.07（跨度 4.72） |

- 方向与排序稳定，幅度随国家集与分母变动。JOSE v1 对 FAT 构成中位写范围，不只写单一主样本值。

**4.6 构成恒等核验**：同国同年 13 类配对差之和的最大绝对值为 3.0e-6（2024 与 2014，源数据六位小数舍入），即某一类别 FAT 份额更高必然对应其他类别份额更低，解释时须写明配对差是构成差异，不是可相加的风险量。

## 五、D 措辞规则（v1 与 STROBE 须遵守）

| 编号 | 名称 | 规则 |
|---|---|---|
| C1 | 禁止因果动词 | 构成差异只写 differs in composition、higher share among fatal than among non-fatal，不写 cause、effect of place、due to、leads to |
| C2 | 无分母不写风险 | 份额是 13 类已分类事故的构成比，不写 risk of、rate per worker |
| C3 | 非检出照实报 | 写 no change was detected，同时写 minimum detectable change 与 non-detection does not imply equivalence |
| C4 | 含义限于检查与设计内容 | 实践含义写成对检查清单、安全评估与作业场所设计复审内容的相关性，不写成干预效果或政策评价 |
| C5 | 幅度按规格给范围 | 方向稳定而幅度依赖规格时，FAT 构成中位写范围，如 FAT PUB 26.30 至 29.63 个百分点 |
| C6 | 不排名国家 | 国家层只报告分布与 Wilson 区间，不做国家优劣或风险排名 |
| C7 | 裸用 significant 需带检验对象 | 非主结局检验写 p 值与检验对象，不单独用 significant 一词 |

## 六、E JOSE v1 预写英文段落（已有数字白名单核验）

**Conclusions 预写段**

> Across 29 European countries with valid data in 2014–2024, recorded non-fatal occupational injuries were concentrated in industrial premises, commercial services and office areas and public areas, whereas fatal accidents were concentrated in public areas, industrial premises, construction sites and agricultural areas. Within the same country-year, the fatal working-environment profile differed from the non-fatal profile in the same direction across countries and years: in the complete-pair main sample of 15 country-years, fatal shares were higher for public areas and construction sites and lower for industrial premises, and the combined share of public areas, construction sites and agricultural areas was 37.23 percentage points higher among fatal than among non-fatal accidents (bootstrap 95% CI 29.56 to 40.92). These differences describe the composition of recorded accidents and do not identify causes or the effect of any prevention measure. No change in composition was detected between 2014 and 2024.

**Implications for occupational safety practice 预写段**

> These findings identify where the recorded fatal accident mix is concentrated and can inform the content of occupational safety practice. First, inspection checklists and workplace safety assessments for public areas, construction sites and agricultural areas could be reviewed for content relevance to fatal-event circumstances. Second, because the fatal and non-fatal profiles differ within the same country, indicators based on non-fatal accident counts alone may not reflect the places that dominate fatal events. Third, comparisons of working-environment shares should report the no-information share, small fatal counts and break-in-series flags, because the magnitude of fatal composition estimates varied across specifications. These are implications for the content of practice and reporting, not estimates of the effectiveness of any inspection or prevention measure.

**摘要结论句预写**

> Recorded fatal and non-fatal occupational accidents differed in working-environment composition within the same country-year, and no change was detected between 2014 and 2024. Comparisons by working environment should report the no-information share, small fatal counts and break-in-series flags on which the shares rest.

**核验**：Conclusions 段 10 个数字全部在白名单，Implications 段 0 个数字，摘要结论句仅 2014 与 2024。三段无 cause、causal、due to、impact、leads to、risk of 等词，无 stable、no change occurred、equivalent 等禁用非检出措辞，Implications 段含 not estimates of the effectiveness 声明，Conclusions 段含 No change in composition was detected 原句。

## 七、F 与 Safety Science 退稿意见对应的实质增量

**退稿原话一**：Although your manuscript falls within the aim and scope of this journal, it is being declined due to lack of sufficient novelty.

| 新增证据 | 内容 | 断言数 |
|---|---|---:|
| U1 外部官方基准与独立验证 | Eurostat 新闻稿 2025-12-02 复算（D_GE4 最大差 0.045、FAT 0.2282、分行业 0.6245 个百分点），hsw_mi08 与 hsw_ph3_02 EU27 总数全等，EU27 2024 同提取差 0.0 | 38 |
| U2 国家层不确定性 | Wilson 95% 区间 1,404 行，Newcombe 混合得分配对区间 1,118 行 | 36 |
| U3 六组稳健性 | 阈值网格 30 组 60 行，留一国家 104 行，SUM13 与 TOTAL 排序 Spearman 1.000，旗标剔除，BH/Holm/Bonferroni 52 行，EU27 外部排序 Spearman 0.9835 与 0.9665 | 116 |
| U4 结论强度与实践含义 | 主张证据阶梯 5 条，措辞规则 C1 至 C7，三类合并配对差与 CI，覆盖份额与规格范围，并定位为可复用的测量审计与报告规范，对应 JOSE 职业安全实践读者 | 62 |

**退稿原话二**：The research results reported are too premature for publication. More work is needed to substantiate the conclusions in your manuscript.

| 支撑项 | 当前状态 |
|---|---|
| 主结论附效应量、95% CI、样本量 | CLAIM-1 至 CLAIM-5 全部具备，P1 至 P3 同时给 bootstrap CI、Wilcoxon p、BH q 与 Newcombe 单国排除零计数 |
| 至少 3 项稳健性含外部对照 | 满足。阈值网格 P1 至 P3 在 2014 与 2024 各 30 组方向与 p 小于 0.05 均为 30/30，留一后 P1 至 P3 符号全部保持，分母对照排序 Spearman 1.000，EU27 外部对照 0.9835 与 0.9665 |
| 不显著照实报 | 满足。S2 与 S3 均给 MDC 2.63 与 4.80 个百分点，13 类经 BH 后 0 显著，不写等价 |
| 含义落到检查、预防与作业场所设计 | 满足。三类致死高发场所每 100 起已分类致死事故约 65 起，配对差 +37.23（29.56 至 40.92），15/15 为正，计数加权 1,498 / 2,602 为 57.57%，并写明不评价干预效果 |
| 风险与局限不改变 | 无就业分母、生态学设计、13 类分类、报告异质性仍在 Limitations 集中写明，新增区间用于量化而非消除这些局限 |

**累计断言**：U1 38 项、U2 36 项、U3 116 项、U4 62 项，合计 252 项，0 失败。

## 八、边界与下一步

- 本轮只读输入，未改 Manuscript_draft_v0.34_SafetyScience_submission.md 与其他 v0.x 稿、原始数据、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，任务池 R-03 保持未完成。
- 下一步执行 R-03 第③步 U5：把已核 4 条 JOSE 本刊自引（Olcay 2021、Izci 2023、Ronconi 2025、Goyal 2025）按正文首现顺序实质并入 JOSE v1 Introduction 与 Discussion。随后 U6 重写 创新性评估.md（实质自评不低于 36/40，总分不低于 90），再写 JOSE 英文升级稿 v1 并重跑数字对账、门 A 逐页、门 B 至少 3 家不同厂商、门 C、STROBE 不低于 95%、writing-gate、paper_quality_gate 与公开仓库匿名回读。

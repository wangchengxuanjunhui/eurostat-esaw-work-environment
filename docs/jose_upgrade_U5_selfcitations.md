# R-03 内容升级 U5：JOSE 本刊自引并入（2026-12-30）

- 稿件：阶段3-Eurostat作业环境（round-010 候选 1，Eurostat ESAW hsw_ph3_02 作业环境构成，29 国 2014–2024）
- 目的：按首选 JOSE 改投标准执行第③步内容升级 U5，把 4 条已核 JOSE 本刊自引按正文首现顺序实质并入 JOSE v1 的 Introduction 与 Discussion，不硬凑
- 脚本：`upgrade_U5_selfcitations.py`
- 结果：`upgrade_U5_selfcitations.json`（含 5 个改写段全文、英文新增句、NLM 条目、逐项断言）
- 断言：107 项，0 失败（U1 至 U5 累计 359 项）
- 输入 sha256 前 16 位：Manuscript_draft_v0.34 `17d6f35400729fe5`，目标刊推荐_改投_JOSE `6a6a50ddf8d3ef18`，upgrade_U4 `3a673baa46ddcf31`（全文哈希见结果 JSON inputs 字段）
- 边界：只读输入，未改 v0.34 稿、原始数据、公开仓库、投稿锁与投稿台账，未改 A 车道与 PROGRESS.md，未投稿未上锁

## 一、方法与口径

1. **元数据复核**：4 条 JOSE 自引的 DOI、PMID、作者、题名、期刊、期次年份、卷期页码经 paper_get、PubMed esummary（2026-12-30）、cite_batch（ok=4）、retraction_check（4 条均 clear）与 retraction_watch（4 条 0 changed）核验，所有摘要证据引文逐条与存储摘要做子串核验。
2. **年份口径**：Olcay 与 Izci 两篇为 online first 2021 与 2023、PubMed 期次 2022 Sep 与 2024 Mar，NLM 样式取期次年 2022 与 2024，2026-12-30 目标刊推荐原记 online-first 年 2021 与 2023，本轮统一为期次年，正文引用与 NLM 条目同步。
3. **首现顺序**：JOSE v1 用 NLM 编号制，参考文献按全稿正文首现顺序编号。每条新增句里的引用标注按正文阅读顺序（Introduction 第 3 段、第 4 段，Discussion 第 3、4、6 段）扫描首现，锁定四条 JOSE 自引的相对次序，最终编号在 v1 全稿装配时按全稿首现顺序生成。
4. **实质并入标准**：每条引文必须同时满足三项：带该文摘要中的具体发现而不是笼统的「已有研究」，与所在段落论证直接相连，删去后该句事实会缺一块。逐条列出摘要证据引文、论证挂接与可删性判断。
5. **数字白名单**：新增句中共扫描出 12 个数字 token（3,517、51%、41.6%、1,028、13%、85%、78%、45%、2017、2022、2024、2025），全部来自四条文献摘要或期次年，0 个越界。
6. **改写边界**：5 个改写段中的原文句子与全部原有引文逐条核验保留，只做新增句插入与 I-P4 一句拆分为两句，未删原文数字与论断。

## 二、A 4 条 JOSE 本刊自引元数据复核

| 次序 | 文献 | 期次年 | 卷(期):页 | DOI | PMID | OpenAlex 被引(2026-12-30) | 撤稿核对 |
|---|---|---|---:|---|---|---:|---|
| 1 | Ronconi L, Anchorena J, Paz J. The incidence and severe consequences of occupational injuries among informal workers in a developing country | 2025 | 31(2):560–567 | 10.1080/10803548.2025.2454152 | 39912721 | 7 | clear |
| 2 | Olcay ZF, Sakalli AE, Temur S, Yazici A. A study of the shift in fatal construction work-related accidents during 2012–2019 in Turkey | 2022 | 28(3):1522–1532 | 10.1080/10803548.2021.1900503 | 33687311 | 56 | clear |
| 3 | Izci FB, Gökyay O, Barlas B. Investigation of non-fatal occupational accidents and their causes in Turkish shipyards | 2024 | 30(1):33–40 | 10.1080/10803548.2022.2157545 | 36495027 | 12 | clear |
| 4 | Goyal S, Singh SK, Bhunia H. Analysing accident trends and safety factors in scrap-based steelmaking plants: a case study from Punjab, India (2017–2022) | 2025 | 31(4):1166–1177 | 10.1080/10803548.2025.2480942 | 40183323 | 0 | clear |

核验说明：

- 4 条 DOI 均属 JOSE（10.1080/10803548 前缀），期刊全称 International Journal of Occupational Safety and Ergonomics，PubMed 缩写 Int J Occup Saf Ergon，4 年期次 2022、2024、2025、2025 均在 2026 年前 5 年内。
- 4 条在 2026-12-30 的在投锁 76 条与投稿台账中 0 命中，v0.34 参考文献 21 条中无重复（4 个姓氏 0 命中）。
- retraction_check 的 clear 只表示 Crossref 无已登记撤稿或关注公告，按工具提示视为无反面证据而非有效性证明。

## 三、B 首现顺序与正文位置设计

| 改写段 | 位置 | 原文锚点 | 改写方式 | 涉及 JOSE 文献 |
|---|---|---|---|---|
| I-P3 | Introduction 第 3 段 | The official Statistics Explained product on causes and circumstances | 段末追加 1 句 | Ronconi 2025（首现 1） |
| I-P4 | Introduction 第 4 段 | Evidence on the physical circumstances of occupational accidents | 原第 2 句拆为 2 句并插入 2 句，其余原句保留 | Olcay 2022（首现 2）、Izci 2024（首现 3）、Goyal 2025（首现 4） |
| D-P3 | Discussion 第 3 段 | The findings are consistent with single-country and sector studies | The fatal fall analysis 句后插入 1 句 | Olcay 2022、Izci 2024、Goyal 2025 复引 |
| D-P4 | Discussion 第 4 段 | The contrast between fatal and non-fatal working-environment profiles | 首句群后追加 1 句 | Ronconi 2025 复引 |
| D-P6 | Discussion 第 6 段 | Between 2014 and 2024 no change in composition was detected | 段末追加 1 句 | Goyal 2025 复引 |

**首现顺序扫描结果**：Ronconi et al., 2025 → Olcay et al., 2022 → Izci et al., 2024 → Goyal et al., 2025。四条均在 Introduction 与 Discussion 两节各至少出现 1 次，每条引用频次 Ronconi 2 次、Olcay 2 次、Izci 2 次、Goyal 3 次。

## 四、C 5 个改写段的英文新增句

**I-P3（Ronconi）**：Evidence from outside Europe shows that the prevalence of occupational injuries can be similar among formal and informal workers while the socio-economic consequences fall more heavily on informal workers and their families (Ronconi et al., 2025).

**I-P4 新增句一（Olcay、Izci）**：Studies from Turkey examined the working environments of 3,517 fatal construction accidents, of which 51% occurred in building construction and 41.6% of deaths involved falls from height (Olcay et al., 2022), and the risk factors of 1,028 non-fatal accidents in Turkish shipyards, where inadequate safety equipment and non-compliance with occupational safety procedures were the most common (Izci et al., 2024).

**I-P4 新增句二（Goyal）**：In scrap-based steelmaking plants in India, fatal accidents accounted for around 13% of recorded accidents, lost-time injuries accounted for around 85% of non-fatal accidents, and non-fatal and fatal accidents decreased by 78% and 45% between 2017 and 2022 (Goyal et al., 2025).

**D-P3（Olcay、Izci、Goyal）**：Sector studies from Turkey and India show a comparable severity contrast: fatal construction accidents in Turkey were concentrated in building construction and falls from height (Olcay et al., 2022), non-fatal shipyard accidents in Turkey were attributed mainly to inadequate safety equipment and non-compliance with safety procedures (Izci et al., 2024), and about 13% of recorded accidents in scrap-based steelmaking plants in India were fatal (Goyal et al., 2025).

**D-P4（Ronconi）**：The consequences of occupational injuries also weigh more heavily on informal workers and their households even when injury prevalence is similar to that of formal workers (Ronconi et al., 2025).

**D-P6（Goyal）**：Industry case studies can show declining accident counts over shorter periods, for example 78% and 45% decreases in non-fatal and fatal accidents between 2017 and 2022 in scrap-based steelmaking plants in India (Goyal et al., 2025), whereas the present analysis examined the composition of recorded accidents and did not estimate trends in counts.

新增句合计 289 词，数字白名单 12 个 token 全部命中，0 越界，未引入四条之外的任何新文献。

## 五、D 实质并入清单

| 文献 | 正文所述具体发现 | 论证挂接 | 删去后缺什么 |
|---|---|---|---|
| Ronconi 2025 | 职业伤害发生率在正规与非正规劳动者间相近，社会经济后果对非正规劳动者及家庭更重 | Introduction 第 3 段在欧盟文献与漏报讨论后补非欧洲证据，D-P4 与 Kreshpaj 漏报文献并列支撑测量局限 | 非致死漏报与后果不均的证据线索，测量局限段少一类外部证据 |
| Olcay 2022 | 土耳其 3,517 起致死建筑事故中 51% 在建筑施工，41.6% 死亡涉高处坠落 | Introduction 单国与行业研究段的致死事故作业环境证据，D-P3 与本稿 FAT 中建筑工地份额偏高的发现呼应 | 建筑行业致死事故的场所与坠落证据，D-P3 严重度对比少一例 |
| Izci 2024 | 土耳其船厂 1,028 起非致死事故，最常见风险因素为安全装备不足与不遵守职业安全程序 | Introduction 单国与行业研究段的非致死原因证据，D-P3 支撑作业环境中的安全条件与程序因素 | 非致死事故原因与预防措施的外国证据，D-P3 缺少非致死一侧的行业研究 |
| Goyal 2025 | 印度废钢炼钢企业 2017–2022 致死事故约 13%，非致死 85% 为损失工时伤，非致死与致死事故 2017 至 2022 分别降 78% 与 45% | Introduction 行业研究严重度构成与趋势证据，D-P3 支撑致死与非致死的严重度差异，D-P6 区分 composition 无变化与行业案例计数下降 | 行业层面严重度构成与计数趋势的对照证据，D-P6 少一个 count 与 composition 口径差异的具体例子 |

四条摘要证据引文均通过子串核验，正文所述百分比与计数与摘要逐项一致（3,517、51%、41.6%、1,028、13%、85%、78%、45%）。

## 六、E NLM 参考文献条目（按正文首现顺序）

1. Ronconi L, Anchorena J, Paz J. The incidence and severe consequences of occupational injuries among informal workers in a developing country. Int J Occup Saf Ergon. 2025;31(2):560–567. doi:10.1080/10803548.2025.2454152.
2. Olcay ZF, Sakalli AE, Temur S, Yazici A. A study of the shift in fatal construction work-related accidents during 2012–2019 in Turkey. Int J Occup Saf Ergon. 2022;28(3):1522–1532. doi:10.1080/10803548.2021.1900503.
3. Izci FB, Gökyay O, Barlas B. Investigation of non-fatal occupational accidents and their causes in Turkish shipyards. Int J Occup Saf Ergon. 2024;30(1):33–40. doi:10.1080/10803548.2022.2157545.
4. Goyal S, Singh SK, Bhunia H. Analysing accident trends and safety factors in scrap-based steelmaking plants: a case study from Punjab, India (2017–2022). Int J Occup Saf Ergon. 2025;31(4):1166–1177. doi:10.1080/10803548.2025.2480942.

说明：JOSE v1 全稿装配时按全稿首现顺序统一编号，上表序号是四条 JOSE 自引之间的相对次序，最终编号以全稿首现次序为准。

## 七、F 自引计数与 Safety Science 区分

- JOSE 本刊自引 4 条，满足质量标准第六节第 10 条与 2026-12-27 用户令「每篇至少 3 条目标期刊自身文章」的硬门槛，4 条均为近 5 年（2022 至 2025）、主题直接相关、经 DOI 与 PMID 核实、正文实质引用。
- v0.34 原有 3 条 Safety Science 文献（Molinero-Ruiz 2015、Salguero-Caparrós 2015、Salminen 1992）作为 ESAW 编码信度、事故调查报告与致死非致死差异原因的方法学文献保留在正文，不再计入目标期刊自引，JOSE 自引计数全部来自本轮新并入的 4 条。
- v0.34 参考文献 21 条，4 条 JOSE 文献均为新增，无重复。

## 八、G 字数预算（须在 v1 装配时处理）

- v0.34 正文（Introduction 至 Conclusions，不含文前、声明、参考文献、表格与图注）按空白切分计 9,563 词，已超 JOSE Research Article 8,000 词上限 1,563 词。U5 新增句再增 289 词，JOSE v1 装配时须同步压缩约 1,850 词以上，且保留全部主结果数字与 U1 至 U4 升级内容。U5 不执行压缩，压缩工作留给 JOSE v1 装配轮次。

## 九、边界与下一步

- 本轮只读输入，未改 Manuscript_draft_v0.34_SafetyScience_submission.md 与其他 v0.x 稿、原始数据、STROBE、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，任务池 R-03 保持未完成。
- 下一步执行 R-03 第③步 U6：重写 创新性评估.md（实质自评不低于 36/40，总分不低于 90，四要素齐全），随后装配 JOSE 英文升级稿 v1（含 U5 的 5 个改写段并压缩至 8,000 词以内），重跑数字对账、门 A 逐页、门 B 至少 3 家不同厂商独立对抗并复评 P0 清零、门 C、STROBE 不低于 95%、writing-gate、paper_quality_gate 与公开仓库匿名回读。

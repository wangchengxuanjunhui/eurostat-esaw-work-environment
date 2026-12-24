# 独立对抗自审（Gate B）复评 — Eurostat ESAW 作业环境构成与严重度梯度（hsw_ph3_02）v0.2

- Date: 2026-12-24
- 稿件: `Manuscript_draft_v0.2.md`（380 行，7 表、4 图注、21 条引文，摘要 199 词）
- 主审: external model `deepseek-v4-pro` via DeepSeek API，脚本 `run_gateB_v02.py`，提示词 `gateB_v02_prompt.txt`，原始回复 `gateB_v02_raw_reply.txt`（prompt 20,801 tokens，completion 7,573 tokens，其中 reasoning 6,480）
- 二厂商: zhipu `glm-4-flash` via `_ops/scripts/multi_model_ask.py`，原始回复 `gateB_v02_second_vendor_raw.json`
- Verdict: 两厂商均判 **Major revision（not submission-ready）**。v0.1 的四个 P0 与 P2.1、P2.4 获确认已解决。剩余 P0 两项为：Table S1 未随稿提供以供核验，以及局限段写 adjustment not possible 与数据源含 NACE 维度矛盾。剩余 P1 四项为小死亡计数建模、重复观测建模、离散度形式化指标、完整报告子集并列主表。

## 四问回答（主审要点）

1. **贡献一句话**: 31 国 2014 至 2024 年按严重度分列并含同国年配对对比的作业环境构成描述，数字与表一致，但属增量描述，分析新颖性有限。
2. **比最笨基准强多少**: 比按严重度分列的国家份额平表多了 Table S1、计数加权欧洲聚合、配对差与分母及完整报告敏感性，但主分析仍缺 NACE 或就业结构调整、小计数正式建模、重复观测建模与围绕加权聚合的离散度正式指标。
3. **结论是否超出证据**: 大体未超出，无因果或优先序主张。directly relevant to prevention 属推断性措辞，主严重度对比结论有证据支撑。
4. **Safety Science 是否送审**: 范围符合 Eurostat 职业伤害监测，会送审，但审稿人会要求 NACE 或就业结构敏感性、小计数建模、重复观测处理与完整国年数据核验。

## 对 v0.1 十二项意见的处理核对（主审判定）

| 项 | 主审判定 | 证据位置 |
|---|---|---|
| P0.1 完整国家层面表 | Yes | §2.2 已引用 Table S1，但稿件包未附实际表文件 |
| P0.2 计数加权作主或并列 | Yes | Abstract、§2.3、§3.6、Table 7 |
| P0.3 reported-total 分母并列 | Yes | §2.1、§2.3、Table 2 Panel B、Table 6 |
| P0.4 预指定措辞中性化 | Yes | §2.3 改为 internal analysis plan prepared before the main analysis and not publicly registered |
| P1.1 NACE 或就业结构调整 | Partly | Limitations 写 adjustment was not possible，无敏感性亦无充分论证 |
| P1.2 小死亡计数建模 | No | 仍只用中位与 Wilson 区间，多项或随机效应模型仅作未来扩展提及 |
| P1.3 重复观测相关建模 | Partly | pooled 检验以国家均值为单元，未拟合混合模型或 GEE |
| P1.4 与加权 EU 聚合的正式比较 | Partly | §3.6 给出加权聚合与高于或低于聚合的国数，无正式离散度统计量 |
| P2.1 覆盖率超 100% 与零合计 | Yes | §2.2 写明比利时与瑞典零合计，覆盖率超 100% 保留原值不截断 |
| P2.2 国家层面热图或森林图 | No | 图注与图件未包含 |
| P2.3 高未知份额国年清单 | Partly | Table S1 含 no-information share，未单列高未知份额清单 |
| P2.4 OTH 与 NINFO 区分 | Yes | §2.1 定义齐全并把残差份额列为二级指标 |

二厂商 glm-4-flash 对 P0.1 至 P0.4、P2.1 至 P2.4 均判已解决，对 P1.1 判部分解决，但同时判 P1.2 与 P1.3 已解决后又把同两项列为剩余 P0 或 P1，内部不一致，仅作同向佐证。

## 新增或剩余问题（主审 P0、P1、P2）

**P0（投稿前必修）**

- P0-A 投稿包未附 Table S1 实际文件，国年层面数字当前不可在该稿件包内核验。阶段 2 `Table_S1_country_year_full.csv` 已存在，需转为 Word 附表并同步公开仓库。
- P0-B Limitations L135 写 adjustment for national industry or employment structure was not possible，但 hsw_ph3_02 数据源本身含 NACE 维度，该表述站不住。需补 NACE 部门敏感性，或改写为本次分析只调取 NACE TOTAL，说明未做行业或就业结构调整，并把理由写清。阶段 1 缓存查询参数为 nace_r2 = TOTAL，补部门敏感性需另行取数。

**P1（应修）**

- P1-A 小死亡计数改为二项、多项、随机效应或贝叶斯收缩模型，不再只靠中位与 Wilson 区间。
- P1-B pooled 配对检验用混合模型或 GEE 处理国家内重复观测，或明确论证国家均值检验足够。
- P1-C 给出围绕计数加权欧洲聚合的正式离散度指标，例如国家偏差的中位绝对偏差，不只是高于或低于聚合的计数。
- P1-D 把完整报告子集的 2024 年构成并列为主表，而不只列在 Table 6 敏感性。

**P2（可选）**

- P2-A 补国家层面热图或森林图。
- P2-B 补高未知份额国年独立清单，例如高于 20% 的全部国年。
- P2-C 说明覆盖率超 100% 时残差为负如何处理。
- P2-D 说明 count-weighted 不是就业或人口加权，并说明按事故计数加权的适用理由。

## 现稿已覆盖与缺口核对

- 计数加权与中位并列: §3.6 与 Table 7 已给出 2024 与 2014 加权份额，摘要写入加权值，P0.2 已覆盖。
- reported-total 分母与完整报告子集: §3.6 与 Table 6 已列报告中位份额与配对差，摘要与 §2.3 已把分母定位为 co-primary，P0.3 已覆盖，P1-D 仍建议把完整报告子集单列主表。
- 预指定措辞: §2.3 与 §135 已改为内部计划未公开注册，P0.4 已覆盖。
- 覆盖率与负残差: §2.2 已说明 NL 2021 FAT 1.04 与 UK 2016 D_GE4 1.000004 保留不截断，负残差的具体处理尚未写，P2.1 已覆盖，P2-C 待补。
- 数据可得性: §DECLARATIONS L147 写 Table S1 为补充表，公开仓库尚待建立，Table S1 的 Word 版与仓库均为投稿前必办，对应 P0-A。
- NACE 维度: 阶段 1 `stage1_wrkenv_check.json` 与缓存查询均为 nace_r2 = TOTAL，未取部门分层数据，P0-B 成立，需二选一处理。

## 下一步（v0.3 修订方向）

1. 处理 P0-B: 改写 Limitations 与 §2.4 的 not possible 表述，或补取 hsw_ph3_02 分 NACE 数据做部门敏感性，优先改写并把只取 TOTAL 的事实写清，若取数可行再在 v0.3 加部门敏感性。
2. 处理 P1-A、P1-B: 为 2024 年国家 FAT 份额补二项区间或随机效应收缩估计，pooled 检验补国家均值检验的合理性论证或混合模型。
3. 处理 P1-C、P1-D: 在 §3.6 与 Table 7 补正式离散度指标，把完整报告子集 2024 构成移至主表或增补 Panel。
4. 完成 Table S1 的 Word 附表、公开仓库同步、STROBE v0.2、安全工程目标刊排版与门 A 逐页目检，随后投稿。
5. 本轮未改稿件正文、表 1 至表 7、图件、阶段 2 数据与结果、文献、台账与投稿锁，未推飞书。

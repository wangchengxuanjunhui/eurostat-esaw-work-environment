# 独立对抗自审（Gate B）复评 — Eurostat ESAW 作业环境构成与严重度梯度（hsw_ph3_02）v0.10

- Date: 2026-12-24
- 稿件: `Manuscript_draft_v0.10.md`（438 行，6 表，5 图注，21 条引文，摘要 200 词，补充材料 `Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md`）
- 主审: external model `deepseek-v4-pro` via DeepSeek API，脚本 `run_gateB_v010.py`，提示词 `gateB_v010_prompt.txt`，原始回复 `gateB_v010_raw_reply.txt`（prompt 26,628 tokens，completion 6,742 tokens，其中 reasoning 5,522，回复 5,705 字符，finish_reason stop）
- 二厂商: zhipu `glm-4-flash` via `_ops/scripts/multi_model_ask.py`，原始回复 `gateB_v010_second_vendor_raw.json`
- Verdict: 主审判 **Major revision**，认可主题属 Safety Science 范围、Table 6 提供了三类焦点类别的国家原始对照，但估计量与分母仍多主并列，Table 6 只覆盖三类，Table S1 无码本。二厂商判 **Major revision**。以主审为准。

## 四问回答（主审要点）

1. **贡献一句话**: 31 国 ESAW 作业环境份额的跨国描述汇总与同国年致死对非致死对照。Tables 2 至 6 与 S1 的证据支持这一描述性贡献，不支持因果或政策主张。
2. **比最笨基准强多少**: 强于简单国家份额表，增加了未加权中位、计数加权聚合、配对严重度差、Wilson 区间与敏感性分析，Table 6 给出三类焦点类别的国家原始基准。Table 5 与 §3.6 有适当对照，但未直接展示主要中位与聚合值是否掩盖了少数离散统计量之外的国家层面离散。
3. **结论是否超出证据**: 基本未超出，避免了因果与政策措辞。主要过度主张是 novelty 句称 13 类跨国描述 has not been reported，未经系统检索，应改软。
4. **Safety Science 是否送审**: 是，范围合适且数据为欧洲统一口径。审稿人会要求更简单的主分析计划、更清楚的数据质量与小致死计数处理、更显眼的原始数据对照。

## 对 v0.8 复评意见的处理核对（主审判定）

| 项 | 主审判定 | 证据位置 |
|---|---|---|
| P0-1 砍估计量层级 | Partly | §2.3 把 GEE、混合模型、随机效应、Dirichlet 收缩与部门调整移入补充表，但仍保留 multiple co-primary 汇总与分母，reported-total 与 complete-report 子集写为 also co-primary |
| P0-2 投稿包补齐与核验 | Yes | 投稿包清单列出已完成 STROBE 清单、Table S1 docx 与 PDF、Figure 1 至 5 的 png 与 tif |
| P0-3 正文紧凑国家表 | Partly | Table 6 给出 2024 年国家致死计数、uninformative share 与 Wilson 区间，但只覆盖公共区域、建筑工地与工业场地三类 |
| P1-1 表 3 与表 4 移补充 | Yes | 旧 Tables 3 与 4 移为 Supplementary Tables S5 与 S6，正文 6 张表 |
| P1-2 已分类类别内部分母措辞 | Yes | 摘要、方法与讨论写明主分母为已分类作业环境类别的 13 类合计，不是全部报告事故 |
| P1-3 部门调整样本量与稳定性 | Partly | Table 4 与 Supplementary Table S9 给出调整后 n 与区间，但正文未充分讨论小计数国家主导或标准化估计的不稳定性 |
| P2-1 简单基准表 | Yes | Table 6 提供焦点类别国家原始份额，Table 5 与 §3.6 说明中位与加权汇总的增量 |
| P2-2 Table S1 码本 | No | 正文与投稿清单均无 Table S1 列说明或独立码本文件 |
| P2-3 小倍数国家图 | Partly | Table 6 加了 Wilson 区间，但 Figure 5 仍为三面板密集国家点图且无区间，未改小倍数 |

## 新增或剩余问题（主审 P0、P1、P2）

**P0（投稿前必修）**

1. 估计量与分母层级仍未真正减少。§2.3 把国家中位、计数加权聚合、reported-total 分母、complete-report 子集与两个配对差估计量都声明为 co-primary。每个研究问题需要一个主汇总与一个主分母，其余估计量、分母与子集全部移入敏感性分析或补充材料。

**P1（应修）**

1. Table 6 应展示全部 13 个作业环境类别，或给出全部类别的紧凑国家表与 Wilson 区间，只列 PUB、CON、IND 三类不足以构成正文的完整国家基准。
2. Table S1 的 341 x 162 结构无码本，列名与含义必须写明。
3. Figure 5 仍为三面板密集点图且无 Wilson 区间，应改为小倍数或加区间须线，非必要的国家图移入补充材料。
4. 取数日期前后不一致，方法写 2026-12-24 取数，Table 6 来源写 2026-12-21。
5. 术语不一致，Table 6 用 uninformative share，其余用 no-information share。
6. 计数加权聚合在文中反复称为 European aggregate，但只覆盖 28 或 26 个有效国家，不是 EU 或 EEA 或暴露加权估计，应改为 contributing-country aggregate。
7. 部门调整结果未清楚讨论小计数国家主导一位部门分布与标准化估计不稳定的问题。

**P2（可选）**

1. 在主估计旁给一页原始国家份额基准表，按严重度分行。
2. 压缩 Supplementary Tables S5 与 S6 中保留的年度中位材料与大量探索性配对检验，避免冲淡主线。
3. novelty 句改为 we did not identify 而非 has not been reported。

## 二厂商 glm-4-flash 结果

- Verdict: Major revision。
- 判定: P0-1、P0-2、P0-3、P1-1、P1-2、P1-3、P2-1、P2-2、P2-3 九项全部判已解决。新 P0 要求正文补国家份额基准表，新 P1 要求摘要与讨论写明 13 类内部分母，新 P2 要求更详细局限讨论。
- 该厂商同时把基准表与 13 类内部分母列为已解决与剩余项，内部自相矛盾，且与主审判定及稿件实际（Table 6 只覆盖三类、无 Table S1 码本）不符，仅作同向佐证。

## 下一步（v0.11 与投稿）

1. P0: 每个研究问题只留一个主汇总与一个主分母，国家中位与 20 对主配对差为主，reported-total、complete-report 与计数加权等降为敏感性或补充材料。
2. P1: Table 6 扩至全部 13 类或补全类别表并加 Wilson 区间，补 Table S1 码本，Figure 5 加区间或改小倍数，统一取数日期与 no-information share 术语，European aggregate 改 contributing-country aggregate，正文补部门调整小计数与稳定性说明。
3. P2: 简洁基准表述、压缩重复年度表、novelty 改 we did not identify。
4. 随后门 B 复评 v0.11、Safety Science 排版、门 A 逐页目检、门 C gate_text、paper_quality_gate 与投稿。本轮未改稿件正文、表 1 至表 6、图件、阶段 2 数据与结果、文献、补充材料、公开仓库、台账与投稿锁，未推飞书。

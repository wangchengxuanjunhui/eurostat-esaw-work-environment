# 门禁核验 v0.21

- 稿件：`Manuscript_draft_v0.21.md`（438 行，6 表，5 图注，21 条文献，摘要 190 词，92,580 字符，较 v0.20 多 297 字符），v0.20 原稿保留未改。
- 回应 `对抗自审_v020.md` 的 P1-1、P1-2、P2-1（P2-2、P2-3 已满足，原样保留）：
  - P1-1：§4 第 147 行结句 The composition changed little between 2014 and 2024. 改为 No change in composition was detected between 2014 and 2024.，与 §4 第 135 行 no change was detected 及 §3.5 的 q = 0.2363 与 0.6269 一致。
  - P1-2：§3.2 第 93 行基准段首句写明基准只限各严重度前四类（非致死：industrial premises、commercial services and office areas、public areas、construction sites；致死：public areas、industrial premises、construction sites、agricultural areas），段末补句 The benchmark contrasts cover only these four leading categories in each severity category and not the remaining nine categories.，与阶段 2 JSON 的 2024 受限主样本中位排序一致（D_GE4 前四 IND/SERV/PUB/CON，FAT 前四 PUB/IND/CON/AGR）。
  - P2-1：Table 6 表注第 423 行写明八个领先类别的选取规则 the eight highest 2024 median shares across both severity categories: IND, SERV, PUB, CON, HLTH, AGR, HOM_IN and SPRT，与 Table S13 表注一致。
  - 变更范围：仅第 1、93、147、423 四行变化，其余行与 v0.20 逐字一致。
- 机器核对：`make_v21.py` 断言 0 失败（`make_v21_check.json`，diff_lines = [1, 93, 147, 423]），`check_v21.py` 587 项 PASS 0 失败（在 v0.20 的 568 项基础上加 19 项：P1-1 结句新旧措辞、P1-2 基准限制与九类排除、P2-1 选取规则与八类代码在 Table 6 注逐项存在、S13 规则一致、四类基准等于 2024 受限主样本中位前四）。
- 门禁：writing_check 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），gate_text FAIL 0 / WARN 0，writing-gate PASS（AI 率 41.3 low，无阻断无警告）。
- 未改：v0.20 及更早原稿、表 1 至表 6、图件 1 至 5 源文件、阶段 2 原数据与结果、文献 1 至 21、补充表 S11 至 S13、STROBE 清单、公开仓库、台账与投稿锁，未推飞书。
- 下一步：STROBE 清单更新 v0.21、公开仓库同步 v0.21、门 B 复评 v0.21，随后 Safety Science 排版、门 A 逐页目检、门 C、paper_quality_gate 与投稿。

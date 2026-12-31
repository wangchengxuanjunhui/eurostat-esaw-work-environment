# 门 A 逐页目检记录 · JOSE 英文升级稿 v3.2（2026-12-31）

- 对象：`GateA_proof_Manuscript_en_v3.2_JOSE.docx`（79,571 字节，SHA-256 `edafdf75…`）与 `GateA_proof_Manuscript_en_v3.2_JOSE.pdf`（512,228 字节，SHA-256 `58641cce…`）
- 源稿：`Manuscript_en_v3.2_JOSE.md`（475 行，92,021 字符，93,165 字节，SHA-256 `a3e747b5…`，构建前后未变）
- 构建与核验：`_src/round010_wrkenv/build_gate_a_proof_jose_v3_2.py`、`render_gate_a_pages_jose_v3_2.py`、`verify_gate_a_proof_jose_v3_2.py`
- 结果：PASS。

## 一、版式与结构

- 共 31 页。第 1 至 23 页与第 31 页纵向，第 24 至 30 页横向表格页。
- 连续行号 2 至 858 共 857 个，无缺号。v3.2 与 v3 正文逐字节一致，页数与行号范围与 v3 相同。
- 页脚 Page X of 31 每页 1 次。9 个表对象 906 个非空单元格与 Markdown 表格逐格一致。表头跨页重复，行不跨页。
- 两条显示公式为 Word 原生 OMML，共 12 个 oMath 节点。
- 元核验 `gate_a_proof_jose_v3.2_meta.json`：73 项关键串全部命中，9 项残留检查全部通过，源稿未变。
- 独立核验 `verify_gate_a_proof_jose_v3.2_result.json`：17 项检查 0 失败，新增 v3.2 单一作者声明页 21 检查项。

## 二、逐页目检

以 110 dpi 渲染 p001 至 p031 并拼 16 张两页版图，全部 read_image 逐页看完，结论 PASS。

- p1 至 p20：标题、结构与摘要、引言、方法、结果与讨论各节版面正常，无溢出、无乱码。p4 两条分式公式正常显示。
- p21：Declarations 区单一作者表述落位正常，含 Declaration of interest 单数句 `The author declares no competing interests.`、CRediT 单一作者 `the sole author (anonymized for review)`、 Acknowledgements、Reporting guideline 与生成式 AI 声明单数句 `the author used an AI-based assistant`，AI 声明末句续至 p22 首行，无溢出。
- p22 至 p23：参考文献 25 条自 p22 页首起排，摘引条 4 为 Eurostat 新闻稿，条目 5 与 21 元数据完整。
- p24 至 p30：表 1 至表 6 横向页，表头与表注完整，无跨页丢列，Table 6 Panel B 在第 30 页重复表头续排。
- p31：Figure 1 至 Figure 5 图注完整，行号至 858，页脚 Page 31 of 31。
- 无模板残留，无 Weihua 或旧复数作者表述残留。

## 三、判定与边界

- v3.2 校样 31 页已全部用 read_image 逐页看完，结论 PASS，无阻断项、无溢出、无乱码、无表格跨页丢列、无模板标记残留。
- 文本检查 73/73 命中，模板标记与残留检查 9/9 通过，独立核验 17/17 通过，源稿构建前后 SHA-256 一致。
- 本轮未改 `Manuscript_en_v3.2_JOSE.md`、v3.1 及更早稿件、STROBE 清单 v3.2、Additional file 1 v3.2、数字对账 v3.2、Title Page 与 Cover Letter v3.2、投稿前检查记录 v3.2、投稿系统填报信息表 v3.2、图件、原始数据、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁。
- 下一步做门 C、writing-gate、paper_quality_gate、check_correspondence_email 复核，重建 投稿包_JOSE_v3.2 并同步公开仓库匿名回读，待 Taylor & Francis 撤稿确认后按 v3.2 单一作者兼通讯重新投稿。

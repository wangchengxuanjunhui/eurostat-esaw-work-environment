# 门 A 逐页目检记录 · JOSE 英文升级稿 v3.1（2026-12-30）

- 对象：`GateA_proof_Manuscript_en_v3.1_JOSE.docx`（79,584 字节，SHA-256 `9dc5a613…`）与 `GateA_proof_Manuscript_en_v3.1_JOSE.pdf`（512,231 字节，SHA-256 `13d0c879…`）
- 源稿：`Manuscript_en_v3.1_JOSE.md`（475 行，92,086 字符，磁盘 SHA-256 `58696b59…`，LF SHA-256 `4e622700…`，构建前后未变）
- 构建与核验：`_src/round010_wrkenv/build_gate_a_proof_jose_v3_1.py`、`render_gate_a_pages_jose_v3_1.py`、`verify_gate_a_proof_jose_v3_1.py`
- 结果：PASS。

## 一、版式与结构

- 共 31 页。第 1 至 23 页与第 31 页纵向，第 24 至 30 页横向表格页。
- 连续行号 2 至 857 共 856 个，无缺号。v3.1 声明区扩写后第 21 页行号顺延 2 行，第 22 页参考文献自页首起排，总行号因此由 v3 的 2 至 858 调整为 2 至 857，总页数仍为 31。
- 页脚 Page X of 31 每页 1 次。9 个表对象 906 个非空单元格与 Markdown 表格逐格一致。表头跨页重复，行不跨页。
- 两条显示公式为 Word 原生 OMML，共 12 个 oMath 节点。
- 元核验 `gate_a_proof_jose_v3.1_meta.json`：73 项关键串全部命中，9 项残留检查全部通过，源稿未变。
- 独立核验 `verify_gate_a_proof_jose_v3.1_result.json`：16 项检查 0 失败。

## 二、逐页目检

以 110 dpi 渲染 p001 至 p031 并拼 16 张两页版图，全部 read_image 逐页看完，结论 PASS。

- p1 至 p20：标题、结构与摘要、引言、方法、结果与讨论各节版面正常，无溢出、无乱码。p4 两条分式公式正常显示。
- p21：Declarations 区新版表述落位正常，含复数 Declaration of interest、CRediT 第一作者与通讯作者两条匿名角色、Acknowledge ments、Reporting guideline 与生成式 AI 声明，无溢出。
- p22 至 p23：参考文献 25 条自页首起排，摘引条 4 为 Eurostat 新闻稿，条目 5 与 21 元数据完整。
- p24 至 p30：表 1 至表 6 横向页，表头与表注完整，无跨页丢列。
- p31：Figure 1 至 Figure 5 图注完整，行号至 857，页脚 Page 31 of 31。
- 无模板残留。

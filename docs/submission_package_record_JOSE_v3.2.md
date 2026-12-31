# JOSE v3.2（单一作者版）投稿包组装与核验记录（R-03，2026-12-31）

> 日期：2026-12-31 08:45 ｜ 对象：退稿处理车道 R-03（阶段3-Eurostat作业环境，Manuscript_en_v3.2_JOSE.md）｜ 目标刊：International Journal of Occupational Safety and Ergonomics（JOSE，Taylor & Francis）｜ 文章类型：Research Article ｜ 审稿方式：双匿名。
> 投稿包目录：`论文流水线/阶段3-Eurostat作业环境/投稿包_JOSE_v3.2/`
> 构建脚本：`_src/round010_wrkenv/build_submission_package_JOSE_v3_2.py`，核验脚本：`_src/round010_wrkenv/verify_submission_package_JOSE_v3_2.py`，版面目检渲染脚本：`_src/round010_wrkenv/render_pkg_pages_JOSE_v3_2.py`
> 元数据：`_src/round010_wrkenv/build_submission_package_JOSE_v3_2_meta.json`，核验结果：`_src/round010_wrkenv/verify_submission_package_JOSE_v3_2_result.json`（238 项检查 0 失败）。
> 新版手册已读（2026-12-30）：本记录按 `00_运行手册.md` 第十节与第十二节及 `论文逻辑与AI使用自检_20261230.md` 产出，阶段 6 归档项 `论证链自检.md` 与 `AI使用记录.md` 已同步 v3.2 投稿包状态。

## 一、上传清单（UPLOAD_MANIFEST.json，10 项，SHA-256 与字节均已复算一致）

| 顺序 | 项目 | 文件 | 类型 | 字节 | SHA-256 前 16 位 |
|---|---|---|---:|---:|---|
| 1 | Cover Letter | `Cover_Letter_JOSE_v3.2_2026-12-31.docx` | DOCX | 39,647 | `2281301b88b2ef64` |
| 2 | Title Page | `Title_Page_JOSE_v3.2_2026-12-31.docx` | DOCX | 38,412 | `ca5a3a106d744d12` |
| 3 | Manuscript（双匿名，连续行号，单一作者声明） | `Manuscript_en_v3.2_JOSE.docx` | DOCX | 79,588 | `0f2b4343eb640ef1` |
| 4 | Additional file 1（S1 至 S25，Sections S1 至 S3） | `Additional_file_1_JOSE_v3.2.docx` | DOCX | 201,448 | `ad6da791b39df7a1` |
| 5 | STROBE checklist（34 子项，Reported 33/33） | `STROBE_checklist_v3.2_JOSE.docx` | DOCX | 51,386 | `77346498bfafbdc8` |
| 6 | Figure 1 | `Figures/Figure1.tif` | TIFF 600 dpi | 1,506,986 | `5c89523d022b6b3c` |
| 7 | Figure 2 | `Figures/Figure2.tif` | TIFF 600 dpi | 1,123,962 | `52d134005b9d25c9` |
| 8 | Figure 3 | `Figures/Figure3.tif` | TIFF 600 dpi | 1,093,096 | `556d52d496d0b797` |
| 9 | Figure 4 | `Figures/Figure4.tif` | TIFF 600 dpi | 1,294,704 | `793fdd8b28b98bad` |
| 10 | Figure 5 | `Figures/Figure5.tif` | TIFF 600 dpi | 3,261,644 | `d50622cbec32dfb0` |

- `UPLOAD_MANIFEST.json` 4,407 字节，SHA-256 `d63990cc137d02e50866f3552c7d8a3b2bf8079fcb6a09a5ce052031a06f25be`，version 为 v3.2，日期 2026-12-31，源稿 `Manuscript_en_v3.2_JOSE.md`，含期刊 ISSN 1080-3548 与 eISSN 2376-9130、文章类型 Research Article、双匿名、ScholarOne 入口与 10 项文件哈希。
- Figures 目录另有 Figure1 至 Figure5 PNG 备份 5 件，非清单项。
- Title Page 与 Cover Letter 与源 DOCX 逐字节一致（SHA-256 分别 `ca5a3a10…` 与 `2281301b…`）。

## 二、构建规格

1. **主稿 DOCX**：与门 A v3.2 校样同一构建器与同一冻结源稿（`Manuscript_en_v3.2_JOSE.md`，475 行，92,021 字符，93,165 字节，LF 规范化与磁盘 SHA-256 均为 `a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95`）。31 页，连续行号 2 至 858 共 857 个，140 个非空段落，9 个表对象 906 个非空单元格，2 条显示公式 OMML 12 个节点，6 个表题、5 条图注、25 条 NLM 文献。核心属性作者与最后修改者为空，文档标题与主题不含作者身份。
2. **Additional file 1 DOCX**：由 `Additional_file_1_JOSE_v3.2.md`（2,318 行，214,355 字节，SHA-256 `34cbcf3bb76e76d92fdd82dc91901a32e9036a7a1124986d7811619ed310bc02`）横向排版，57 页，77 个表对象，265 个内容块，S1 至 S25 标题齐全，Companion 指针指向 v3.2 主稿与 v3.2 STROBE。核心属性作者为空。
3. **STROBE checklist DOCX**：由 `STROBE_checklist_v3.2_JOSE.md`（59 行，33,590 字节，SHA-256 `f56c49c8bfb9311541534ee09797d6a5bb16dc5994e32778b40a7668b40285a7`）横向排版，6 页，2 个表对象（主表 35 行 5 列含 34 个子项，汇总表 3 列），Reported 33、N/A 1（6b）、33/33 与 97.1%，含 v3.2 revision 行与匿名检查段。核心属性作者为空。
4. **Title Page 与 Cover Letter**：Title Page 38,412 字节（SHA-256 `ca5a3a106d744d128a859db847987341ed3627226de76c3b3771d5c276033c41`）与 Cover Letter 39,647 字节（SHA-256 `2281301b88b2ef649a1309c9b5ff252bdac1eedfef7e4f45cd99531131319db8`）为 v3.2 单一作者版，原样复制，未重建。
5. **图件**：Figure1 至 Figure5 为 600 dpi RGB TIFF，与源图 SHA-256 一致，另备同名 PNG 5 件。
6. **源稿冻结**：构建前后 5 个源文件哈希未变，verify 复算一致。

## 三、独立核验（238 项检查，0 失败）

- **清单与文件**：10 项文件存在、字节与 SHA-256 与清单一致，日期 2026-12-31，version 为 v3.2，源稿 LF 哈希正确，清单文件哈希与构建元数据一致，PNG 备份 5 件存在。
- **源稿未变**：主稿磁盘与 LF 哈希、Additional 与 STROBE 哈希、Title Page 与 Cover Letter 哈希全部与冻结值一致，副本与源 DOCX 逐字节一致。
- **DOCX 卫生**：5 件均无批注、无修订痕迹、无 altChunk、无未完成或模板残留标记。
- **双匿名**：Manuscript、Additional file 1、STROBE 三件全文 XML 扫描 10 个身份词（Chengxuan、Weihua、cumt.edu.cn、16263597、两个 ORCID、wangchengxuanjunhui、github.com、School of Safety Engineering、China University of Mining）均 0 命中，核心属性作者与最后修改者为空。
- **单一作者**：Title Page 与 Cover Letter 均含 Chengxuan Wang、16263597@cumt.edu.cn、0009-0002-9609-2968 与 sole author，均含 word count 行串（7,990、199、6 tables、5 figures、25 references，Cover Letter 另有 7 keywords），均含单一作者兼通讯表述，均无 Weihua、0000-0002-2849-2786、first author、the authors、Supervision、on behalf of 与 second author 表述。
- **主稿内容**：9 表 906 单元格、OMML 12 节点、连续行号设置、140 个非空段落，标题、摘要四个标签、10 个一级节、6 个表题、5 条图注、关键数值串全部在位，无源标记残留。v3.2 单一作者声明三处在位（The author declares no competing interests、the sole author (anonymized for review)、the author used an AI-based assistant 与 takes full responsibility），Weihua、the authors declare、first author、Supervision、second author 均 0 命中。与 `GateA_proof_Manuscript_en_v3.2_JOSE.docx` 的段落与表格文本完全一致。Word 导出 PDF 31 页，行号数 400 以上。
- **Additional file 1**：77 个表对象，S1 至 S25 标题全部命中，1,404、1,118、3,298 与 CSV 文件名在位，v3.2 Companion 与 STROBE 指针在位，v3.1 指针 0 命中，无源标记残留。Word 导出 PDF 57 页，57 页全部文本块边界检查 0 越界。
- **STROBE**：2 个表对象，主表 35 行 5 列，34 个子项逐项在位，97.1% 与 33/33 在位，v3.2 revision 行与匿名检查段在位。Word 导出 PDF 6 页，文本块边界检查 0 越界。
- **图件**：5 件 TIFF 均 600 dpi RGB，与源图哈希一致，PNG 备份齐全。
- **元数据交叉核对**：元 JSON 页数 31 与 57 与 6 与 PDF 一致，表数量 9 与 77 与 2 与 DOCX 一致，源稿未变标志为真。

## 四、版面目检

1. **STROBE**：110 dpi 渲染 p001 至 p006 拼 2 张版图，全部 read_image 逐页看完。页首标题与 v3.2 revision 行正常，主表跨页表头重复，p6 Summary 标题与表体同页，页码 Page X of 6 正常，无溢出与乱码，结论 PASS。
2. **Additional file 1**：抽检 12 页（p1 至 p4、p15、p16、p24、p34、p35、p38、p52、p57）分 3 张四页版图 read_image 看完，横向宽表（17 列与 12 列）在版心内，跨页表头重复，短表与表题同页，页码 Page X of 57 正常，无溢出与乱码，结论 PASS。其余 45 页以文本块边界自动检查覆盖（0 越界）。
3. **主稿**：同源同构建器的 `GateA_proof_Manuscript_en_v3.2_JOSE.docx` 已于 2026-12-31 08:24 完成 31 页 16 张两页版图逐页 read_image 目检 PASS（见 `门A_逐页目检记录_en_v3_2_JOSE_2026-12-31.md`），本投稿包主稿 DOCX 与其段落与表格文本完全一致。

## 五、边界与下一步

未改 `Manuscript_en_v3.2_JOSE.md`、STROBE v3.2、Additional file 1 v3.2、数字对账 v3.2、Title Page 与 Cover Letter v3.2、投稿前检查记录 v3.2、投稿系统填报信息表 v3.2、图件、原始数据与阶段 2 结果，未改公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-03 保持未完成。

下一步同步公开仓库到 JOSE v3.2 材料并做匿名回读一致核验，刷新投稿前检查记录 v3.2 门禁现状，待 Taylor & Francis 撤稿确认后按 v3.2 以 Chengxuan Wang 单一作者兼通讯（16263597@cumt.edu.cn）重新投稿，拿稿号立即上锁、记投稿台账、追加 PROGRESS 并同步看板 T-0086。

# 门 A 逐页目检记录 · 阶段3-Eurostat作业环境（JOSE 改投稿 v3）

> 日期：2026-12-30 ｜ 稿件：`Manuscript_en_v3_JOSE.md`（475 行，92,021 字符，LF 规范化 SHA-256 a3e747b5，磁盘 CRLF 字节 SHA-256 589c8ead）
> 校样：`GateA_proof_Manuscript_en_v3_JOSE.docx` 与 `GateA_proof_Manuscript_en_v3_JOSE.pdf`
> 构建脚本：`_src/round010_wrkenv/build_gate_a_proof_jose_v3.py`
> 渲染脚本：`_src/round010_wrkenv/render_gate_a_pages_jose_v3.py`
> 文本检查记录：`_src/round010_wrkenv/gate_a_proof_jose_v3_meta.json`
> 独立核验脚本与结果：`_src/round010_wrkenv/verify_gate_a_proof_jose_v3.py` 与 `verify_gate_a_proof_jose_v3_result.json`

## 一、产物与哈希

| 文件 | 说明 | SHA-256 |
|---|---|---:|
| `Manuscript_en_v3_JOSE.md` | 源稿，构建前后哈希一致 | `589c8ead26fe60a72b8e67935c99b8bae908cffb271d2e8b6e6bc082526315da` |
| `GateA_proof_Manuscript_en_v3_JOSE.docx` | 79,570 字节，9 个表对象，906 个非空单元格 | `d83869f48b449440f1fcace7361344c044c2554aa144f60cdd20c5609cd98303` |
| `GateA_proof_Manuscript_en_v3_JOSE.pdf` | 31 页，512,228 字节 | `47c3d86a3dfd84afc2f982a5e7f48ff3b2e90640b76e92846ce9d20c8d4fcc56` |

版式参数：A4 纵向，页边距 2.5 cm，正文 Times New Roman 12 pt，1.5 倍行距，连续行号 2 至 858（857 个行号，无缺号无重号），页脚 Page X of 31。Tables 节横向 297×210 mm（上下 2.0 cm，左右 2.2 cm），表头跨页重复，行不跨页，表内字号按列数取 7.0 至 8.5 pt，表注 8.0 pt。Figure legends 节回到纵向。两条显示公式为 Word 原生 OMML（oMath 节点 12 个），分式与上标 TOTAL 排版正常。9 个表对象的行数依次为 21、14、14、14、7、17、14、29、29，列数依次为 2、3、5、8、5、6、9、7、6。

文本检查：73 个关键串 73/73 命中（含 v3 修订的 3 of 15 pairs higher and 12 lower、3 of 15 higher and 11 lower、0.0372、0.995、1.000、0.988、Eurostat news release、13-category Benjamini、from unrounded medians、accessed 30 December 2026），9 项模板标记与残留检查 9/9 通过（未完成标记、空白字段标记、MAINWORDCOUNT、反引号、双星号、$$、\frac、NaN 均 0 命中），源稿哈希未变。独立核验 16 项 16/16 通过：源稿磁盘字节哈希与 LF 规范化哈希、475 行、31 页、第 1 至 23 页与第 31 页纵向及第 24 至 30 页横向、每页页脚恰好 1 次、行号 2 至 858 连续、9 个 Markdown 表与 9 个 DOCX 表逐格一致、906 个非空单元格、OMML 12 个、显示公式在第 4 页、21 组页面内容锚点、ref 5 的 157 与 166 与 ref 21 的 2022;9(1):28 在位、无模板标记残留。

## 二、主稿逐页目检（31 页，全部 read_image 查看）

| 页 | 内容 | 检查结果 |
|---:|---|---|
| 1 | 篇首说明段、题名、Abstract（Purpose、Materials and methods、Results、Conclusions）、Keywords 7 个、1. Introduction 起首（行 2 至 33） | 题名三行完整，摘要四标签齐全，关键词完整，无溢出乱码。 |
| 2 | Introduction（行 34 至 66） | 双倍行距、行号连续，L49 起官方新闻稿表述与 L53 文献 [5] 衔接完整，右缘齐整无裁切。 |
| 3 | Introduction 末段、2. Materials and methods、2.1 Data source and indicators（行 67 至 99） | 节标题层级清楚，数据来源与 31 国代码完整，3,517 与 1,028 等自引示例数字完整。 |
| 4 | 2.1 余下，两条显示公式，次级指标段（行 100 至 128） | 公式 1 为 Share_c = N_c / Σ N_k，公式 2 为 Share^TOTAL_c = N_c / TOTAL，均为真分式 OMML，行号 119 与 121 正常。 |
| 5 | 2.2 Sample construction and definitions（行 129 至 161） | 样本规则与年份选择完整，clean_fat 阈值等价说明（17 国、22 对与 20 对敏感性子集）完整。 |
| 6 | 2.2 末段、2.3 Composition summary, paired contrasts and sensitivity estimators（行 162 至 194） | 估计量定义与随机种子齐全，BH 负相关与 Holm 并列说明在位。 |
| 7 | 2.3 余下、2.4 Uncertainty of country-level shares and paired differences、2.5 Robustness analyses and external validation 起首（行 195 至 226） | 软性检查、Wilson 与 Newcombe 区间及 R1 至 R5 规则完整。 |
| 8 | 2.4 余下、2.5 余下、2.6 Study size, bias and missing data 起首（行 227 至 259） | 六类稳健性、STROBE 与报告规则完整，外部新闻稿引用在位。 |
| 9 | 2.6 余下、3. Results、3.1 Sample coverage and data quality（行 260 至 292） | 341、298、28、25、17 等样本流数字完整，断旗标口径（36 国年、34 对、2020 年 27 对）清晰。 |
| 10 | 3.1 余下、3.2 Working-environment composition in 2024（行 293 至 325） | 主样本中位份额 39.07%、19.35%、13.21%、9.81%、29.63%、22.50%、17.72% 完整，L323 含 from unrounded medians 与 1.11 与 3.76。 |
| 11 | 3.2 余下、3.3 2014 composition, pooled composition and annual medians（行 326 至 358） | 2014 中位与年度中位完整，报告总计分母排序 1.000 与 0.988 改写就位。 |
| 12 | 3.3 末、3.4 Fatal versus non-fatal working-environment profile within country-years（行 359 至 391） | P1 至 P3 与配对差、q 值、HOM_IN 与 SPRT 与 OTH 的 15 对括注（3 of 15 higher and 11 lower、1 of 15 higher and 11 lower、q = 0.0372）、13-category BH 族措辞与 all q = 0.0006 完整。 |
| 13 | 3.4 余下、3.5 Changes between 2014 and 2024、3.6 Sensitivity analyses of paired differences 起首（行 392 至 424） | 最小可检测变化 2.63 与 4.80 及 90% 与 95% bootstrap 端点重合说明完整。 |
| 14 | 3.6 余下、3.7 Uncertainty of country-level shares and paired differences（行 425 至 458） | Wilson 宽度与 Newcombe 一致性结果完整。 |
| 15 | 3.7 余下、3.8 Robustness and external validation（行 459 至 491） | 30 组阈值、留一（P1 至 P3 0.81 与 1.11、S2 与 S3 跨 0）、排序四组值 1.000 与 0.988 与 0.995 与 1.000 完整。 |
| 16 | 3.8 余下、3.9 Combined share of three fatal-heavy locations（行 492 至 524） | 1.10 与 +9.02 分母口径写明，BH 与 Holm 与 Bonferroni 并列，65.00% 对 28.48%、+37.23 与 95% CI 29.56 至 40.92 完整。 |
| 17 | 3.9 末、4. Discussion 起首（行 525 至 556） | 与官方汇总及单国研究对比完整，新闻稿 32.0%、17.8%、10.2%、25.0% 等在位，1,498/2,602 与 620,792/2,024,226 完整。 |
| 18 | Discussion（行 557 至 589） | 测量特征与 2014 至 2024 未检出变化完整，引用文献 [4] 至 [12] 编号连续。 |
| 19 | Discussion 余下、Implications for occupational safety practice（行 590 至 622） | 三条实践含义齐全，局限段与 0.972 排序相关在位。 |
| 20 | Limitations、Conclusions（行 623 至 655） | 局限集中写明，结论强度未超证据，65.00% 与 37.23 与 95% CI 完整。 |
| 21 | Conclusions 末句、Declarations 8 项、Declaration of generative AI（行 656 至 692） | 声明八项与 AI 使用声明完整，S20 至 S25 补充材料清单与 S1 描述一致。 |
| 22 | References 1 至 15（行 693 至 734） | NLM 编号文献悬挂缩进正常，ref 4 为 Eurostat 新闻稿（ddn-20251202-1，accessed 30 December 2026），ref 5 含 20(3):157–166 与 doi:10.22190/fuwlep2303157r。 |
| 23 | References 16 至 25（行 735 至 760） | ref 21 含 2022;9(1):28，第 12、22、23、24 条为 JOSE 本刊自引，编号连续。 |
| 24 | Tables 节标题、Table 1（21 行）与表注（行 761 至 769） | 首行横向页，表头灰色底纹，表注含 36 国年与 34 对与 264 与 270 与 263 算式。 |
| 25 | Table 2 标题、Panel A（14 行）、Panel B（14 行）与表注（行 770 至 780） | 两面板与表注同页，Panel B 排序 1.000 与 0.988 与 1.000 与 0.972 与主文一致，无溢出。 |
| 26 | Table 3 标题、Panel A（14 行）、Panel B（7 行）与表注（行 781 至 793） | 8 列表格完整，HOM_IN 与 SPRT 与 OTH 行括注统一 15 对口径，长单元格自动换行，无列挤出页面。 |
| 27 | Table 4（17 行）与表注（行 794 至 802） | 6 列与 17 行完整，重复行名与 p 值齐全，断旗标算式与计数加权桥接句完整。 |
| 28 | Table 5（14 行）与表注（行 803 至 808） | 9 列在 25.3 cm 可用宽度内，表头折行，数值列齐全。 |
| 29 | Table 6 标题、Panel A 全 28 国（AT 至 SK）、Panel B 标题与首 8 行（AT 至 EL）（行 809 至 813） | Panel A 全 28 国完整，† 标记显示正常，Panel B 起首正常。 |
| 30 | Table 6 Panel B 续页（重复表头，ES 至 SK）与表注（行 814 至 824） | 续页表头重复，28 国齐全，表注完整，无行丢失。 |
| 31 | Figure legends 1 至 5（行 825 至 858） | 五条图注完整，Figure 1 含 22 国与 20 国与 17 国三阈值分支与 34/36 旗标说明，页脚 Page 31 of 31，版面正常收尾。 |

## 三、版式专项核验

- 行号 2 至 858 在纵向正文与横向表格节之间连续，无跳号无重号。页码 1 至 31 每页页脚出现 1 次，无重复无错页。
- 两条显示公式为 OMML 真分式，位于第 4 页行 119 与 121，分子分母与上标 TOTAL 清晰，无线性写法残留（\frac 计数 0）。
- 横向表页 24 至 30 的 9 个表对象跨页时均重复表头（Table 6 Panel B 第 30 页），每行禁止跨页切断，未出现跨页半行或列被裁切。
- 表内文字与 Markdown 源表逐格一致，906 个非空单元格无缺行缺列，表注与正文引用一致（S1、S9、S10、S13、S17、S19 至 S25）。
- v3 相对 v2 的 11 行修订在版面上均正常落位：L27 与 L49 新闻稿表述与 ref 4、§3.2 的 1.000 与 0.988 与 0.995 与 1.000 排序值、§3.4 三处 15 对括注与 q 族措辞、§3.5 S3 的 90% 与 95% 端点重合、§3.8 排序四组值、§3.9 加权桥接、ref 5 的 157–166 与 doi 与 ref 21 的 9(1):28。
- 全文无未完成标记、空白字段标记、反引号、双星号、$$ 或 NaN 残留。图件按 JOSE 投稿要求以独立文件提供，校样中保留 Figure legends 1 至 5。

## 四、判定

- 校样 31 页（正文与文献 23 页纵向、Tables 节 7 页横向、Figure legends 1 页纵向）已全部用 read_image 逐页看完，结论 PASS，无阻断项、无溢出、无乱码、无表格跨页丢列、无模板标记残留。
- 文本检查 73/73 命中，模板标记与残留检查 9/9 通过，独立核验 16/16 通过，源稿构建前后 SHA-256 一致。
- 本轮未改 `Manuscript_en_v3_JOSE.md`、v2 稿与 v1 稿与 v0.34 稿、原始数据、STROBE 清单 v3、Additional file 1 v3、图件、投稿包、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁。
- 下一步按 质量标准.md 第八节与第九节做门 C、writing-gate、paper_quality_gate 与公开仓库同步匿名回读，随后整理 JOSE 投稿包与投稿前检查记录。

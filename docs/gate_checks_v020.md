# 门禁核验 v0.20

- 稿件：`Manuscript_draft_v0.20.md`（438 行，6 表，5 图注，21 条文献，摘要 190 词，92,283 字符，较 v0.19 多 1,352 字符），v0.19 原稿保留未改。
- 回应 `对抗自审_v019.md` 的 P1-1、P1-2、P2-1、P2-2、P2-3：
  - P1-1：§3.2 的 Eurostat 2023 欧盟汇总 8 个基准差异全部补国家中位 bootstrap 95% 区间平移后的区间，并写明 EU 汇总为单一公布值、无抽样方差且为 2023 年、国家中位为 2024 年，故区间只表达国家中位绕固定参考值的 bootstrap 不确定性，不存在正式的国家层面基准表或正式检验，对照仍为描述性。8 个平移区间为 D_GE4 工业 −0.58 至 10.56、商业服务 −1.63 至 1.79、公共 0.85 至 7.38、建筑 −3.43 至 2.96 点，FAT 公共 −0.60 至 7.50、工业 −4.99 至 6.47、建筑 −2.84 至 6.30、农业 −3.10 至 4.21 点，由阶段 2 JSON 的 ci95 程序化计算并逐项断言，八个区间中七个含零，D_GE4 公共区间整体高于参考值。
  - P1-2：§4 第 135 行首句由 The 2014 to 2024 change in composition was small. 改为 Between 2014 and 2024 no change in composition was detected.，后文 a shift of this size 改为 a change of the observed magnitude。
  - P2-1：Table 6 表注开头补说明，写明 Table 6 只列三个重点类别，其余十类见 Supplementary Table S10，八类见 Supplementary Table S13。
  - P2-2：`Eurostat_WorkEnv_Supplementary_Tables_S11_S13.md` 的 Table S12 表注把 S1 至 S6 逐项阈值定义写全（S1 无信息上限 0.10、S2 0.30、S3 致死阈值 10、S4 30、S5 0.10 与 10、S6 0.30 与 30），由 `make_supp_v20.py` 重新生成，仅 Table S12 表注一行变化（22,309 字，150 行）。
  - P2-3：Data availability 句写明四组为 data and table file groups，并补一句 STROBE 清单与图件及其源数据与图注为另行提供在公开仓库的补充材料。
  - 变更范围：仅第 1、93、135、155、423 五行变化，其余行与 v0.19 逐字一致。
- 机器核对：`make_v20.py` 断言 0 失败（`make_v20_check.json`，diff_lines = [1, 93, 135, 155, 423]），`make_supp_v20.py` 断言 0 失败（`make_supp_v20_check.json`），`check_v20.py` 568 项 PASS 0 失败（在 v0.19 的 550 项基础上加 18 项：8 个平移区间与含零判断、基准局限两句、措辞软化两句、Table 6 表注指引、Availability 分离句、Table S12 表注定义与旧句删除）。
- 门禁：writing_check 稿件与补充文件均通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），gate_text 稿件与补充文件均 FAIL 0 / WARN 0，writing-gate 稿件 PASS（AI 率 41.3 low，无阻断无警告）与补充文件 PASS_WITH_WARN（AI 率 64.6 medium，超 60 警告阈值，无阻断项）。
- 未改：v0.19 及更早原稿、表 1 至表 6、图件 1 至 5 源文件、阶段 2 原数据与结果、文献 1 至 21、Table S11 与 S13、STROBE 清单、公开仓库、台账与投稿锁，未推飞书。
- 下一步：STROBE 清单更新 v0.20、公开仓库同步 v0.20、门 B 复评 v0.20，随后 Safety Science 排版、门 A 逐页目检、门 C、paper_quality_gate 与投稿。

# JOSE 英文升级稿 v3.2 STROBE 清单 v3.2 重建记录（2026-12-31）

- 退稿处理车道 R-03，单一作者重做 JOSE 投稿材料（2026-12-30 用户令（四）与（五））
- 对象：`STROBE_checklist_v3.2_JOSE.md`（59 行、33,590 字节、33,104 字符，SHA-256 f56c49c8bfb9311541534ee09797d6a5bb16dc5994e32778b40a7668b40285a7）
- 依据稿件：`Manuscript_en_v3.2_JOSE.md`（475 行、92,021 字符、93,165 字节，SHA-256 a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95，LF 行尾）
- 构建脚本：`build_strobe_v3_2_JOSE.py`（由 v3.1 脚本改写），结果 `build_strobe_v3.2_JOSE_result.json` 177 项断言 0 失败

## 一、v3.2 相对 v3.1 的重建内容

1. 行号锚点按 v3.2 文本重核。v3.2 与 v3.1 同为 475 行且仅 L180、L182、L190 三行作者表述改变，全部锚点逐条断言命中。
2. 条目说明同步 v3.2 单一作者表述：第 22 条 CRediT 记为 the sole author 承担 conceptualization、data curation、formal analysis、methodology、writing – original draft 与 writing – review & editing，双匿名下匿名为 review，Declaration of interest 记为 the author declares no competing interests（L180、L182、L190）。
3. 新增断言：v3.2 全文无 the authors 与 The authors 复数作者表述，L180 单数声明、L182 the sole author (anonymized for review)、L190 单数 AI 声明逐条断言通过，清单内 the authors、first author、corresponding author 残留扫描 0 命中。
4. 状态统计不变：34 个子项中 Reported 33、N/A 1（6b 非匹配设计）、Partial 0、Pending 0，适用子项覆盖 33/33 = 100%，全部子项 33/34 = 97.1%，均高于 95% 门槛。摘要 199 词、关键词 7、文献 25、表 6、图注 5、正文 7,990 词断言通过。

## 二、门禁

- `writing_check.py`：字数 28,118，引号对数 0，破折号 0，分号 0，省略号 0，AI 腔词无，通过（日志 `writing_check_strobe_v3.2_JOSE_20261231.txt`）。
- `gate_text.py`：FAIL 0 / WARN 0（6b 的 N/A 行列入口径清单供人眼核对，日志 `gate_text_strobe_v3.2_JOSE_20261231.txt`）。
- 清单内无作者身份、单位、邮箱、ORCID、仓库 URL 与内部流程残留，匿名化检查通过。

## 三、未改项与下一步

- 未改 `Manuscript_en_v3.2_JOSE.md`、`Manuscript_en_v3.1_JOSE.md` 与更早稿件、STROBE v3.1、Additional file 1 v3.1、数字对账 v3.1、Title Page、Cover Letter、投稿前检查记录、投稿系统填报信息表、门 A 校样、投稿包_JOSE_v3.1、原始数据与阶段 2 结果、图件、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md。未投稿未上锁，R-03 保持未完成。
- 下一步重建 Additional file 1 v3.2 与数字对账 v3.2，重做 Title Page、Cover Letter、投稿前检查记录、投稿系统填报信息表，出门 A v3.2 校样并逐页目检，重跑门 C 与 writing-gate 与 paper_quality_gate，重建 投稿包_JOSE_v3.2 并同步公开仓库匿名回读，待 Taylor & Francis 撤稿确认后按 v3.2 以 Chengxuan Wang 单一作者兼通讯（16263597@cumt.edu.cn）重新投稿并上锁记账。

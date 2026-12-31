# JOSE 英文升级稿 v3.2 Additional file 1 v3.2 重建记录（2026-12-31）

- 退稿处理车道 R-03，单一作者重做 JOSE 投稿材料（2026-12-30 用户令（四）与（五））
- 对象：`Additional_file_1_JOSE_v3.2.md`（2,318 行、214,355 字节、212,270 字符，SHA-256 34cbcf3bb76e76d92fdd82dc91901a32e9036a7a1124986d7811619ed310bc02）
- 依据稿件：`Manuscript_en_v3.2_JOSE.md`（475 行、92,021 字符、93,165 字节，SHA-256 a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95，LF 行尾）
- 配套清单：`STROBE_checklist_v3.2_JOSE.md`（59 行、33,590 字节、33,104 字符，SHA-256 f56c49c8bfb9311541534ee09797d6a5bb16dc5994e32778b40a7668b40285a7）
- 构建脚本：`build_additional_file_v3_2_JOSE.py`（由 v3.1 脚本经 `_src/round010_wrkenv/retreat_r03/make_build_additional_v3_2.py` 适配），结果 `build_additional_file_v3.2_JOSE_result.json`，177 项断言 0 失败

## 一、v3.2 相对 v3.1 的重建内容

1. 篇首与指针同步为 v3.2。Companion 行改指 `Manuscript_en_v3.2_JOSE.md`（475 行、92,021 字符、SHA-256 a3e747b5…），STROBE 指针改为 `STROBE_checklist_v3.2_JOSE.md`。
2. 源文件清单更新稿件哈希。`Manuscript_en_v3.2_JOSE.md` 记 LF 规范化 SHA-256 a3e747b5…（磁盘与 LF 一致，LF 行尾），其余 11 个源文件哈希与 v3.1 相同。STROBE v3.2 为独立补充文件，不列入本文组装清单，其哈希记入结果 JSON。
3. 正文与表格数值零改动。v3.1 与 v3.2 逐行比对仅 3 处变更（第 3、7、28 行），均为上述指针与稿件哈希。S1 至 S25 的表格、表注与机读 CSV 清单未变，10 件 CSV 行列数（合计 4,968 数据行、280 列）与 SHA-256 逐项断言通过，25 个表标题各出现一次，S1 至 S3 补充节在位。
4. 残留扫描 0 命中。无 `STROBE_checklist_v3.1` 与 `Manuscript_en_v3.1` 与 `Additional_file_1_JOSE_v3.1` 与更早版本指针，无 `JOSE v1`、`Safety Science`、`Gate B`、`round-010`、`R-03`、`v0.x` 版本号与 `_src` 路径。
5. v3.2 的变更位于稿件声明区作者表述（L180、L182、L190），冻结补充表 S20 至 S25 的原值不受影响，因此不重算表内数值。

## 二、门禁

- `writing_check.py`：字数 169,120，引号对数 1，破折号 0，分号 0，省略号 0，AI 腔词无，通过（日志 `writing_check_additional_v3.2_JOSE.txt`）。
- `gate_text.py`：FAIL 0 / WARN 0，可交付（日志 `gate_text_additional_v3.2_JOSE.txt`，样本量口径清单供人眼核对）。

## 三、未改项与下一步

- 未改 `Manuscript_en_v3.2_JOSE.md`、`STROBE_checklist_v3.2_JOSE.md`、v3.1 稿与 STROBE v3.1、Additional file 1 v3.1、更早稿件、旧稿、原始数据与阶段 2 结果、图件、投稿包、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md。未投稿未上锁，R-03 保持未完成。
- 下一步重建数字对账 v3.2，重做 Title Page、Cover Letter、投稿前检查记录、投稿系统填报信息表 v3.2，出门 A v3.2 校样并逐页目检，重跑门 C 与 writing-gate 与 paper_quality_gate，重建 投稿包_JOSE_v3.2 并同步公开仓库匿名回读，待 Taylor & Francis 撤稿确认后按 v3.2 以 Chengxuan Wang 单一作者兼通讯（16263597@cumt.edu.cn）重新投稿并上锁记账。

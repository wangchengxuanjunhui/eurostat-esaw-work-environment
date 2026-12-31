# JOSE 英文升级稿 v3.2 修订记录（2026-12-31）

- 日期：2026-12-31
- 对象：`Manuscript_en_v3.2_JOSE.md`，由 `Manuscript_en_v3.1_JOSE.md`（冻结，磁盘 SHA-256 `58696b59…`）生成
- 依据：2026-12-30 用户令（四）英文 SCI(E) 期刊一律 Chengxuan Wang 单一作者兼通讯作者，不挂杨卫华。用户令（五）实际填报通讯邮箱必须且只能是 16263597@cumt.edu.cn。R-03 原 JOSE 投稿 260298881（v3.1，Chengxuan Wang 第一作者与 Weihua Yang 通讯）已于 2026-12-31 00:10 按用户令撤稿，submission-locks 于 00:17:01 release（reason 撤稿），Taylor & Francis 撤稿确认待回（仅自动回执，看板 T-0176）。改投按单一作者重做，本稿为第一步。

## 一、三处行内修订（v3.1 复数作者表述改回单数，沿用 v3 的 the sole author 表述）

| 行号 | v3.1 表述 | v3.2 表述 | 理由 |
|---|---|---|---|
| L180 | The authors declare no competing interests. | The author declares no competing interests. | 单一作者 |
| L182 | CRediT 分第一作者（5 项）与通讯作者（Supervision 与 Writing – review & editing）两段 | Conceptualization; Data curation; Formal analysis; Methodology; Writing – original draft; Writing – review & editing: the sole author (anonymized for review). | 单一作者，双匿名下注明 the sole author |
| L190 | the authors used ... the authors reviewed ... and take full responsibility | the author used ... the author reviewed ... and takes full responsibility | 单一作者 |

## 二、未改动项

- 正文 Introduction 至 Conclusions 7,990 词（Introduction 736，Materials and methods 2,123，Results 3,581，Discussion 含含义与局限与结论 1,550）未变。
- 摘要 199 词，关键词 7 个，NLM 文献 25 条（含 4 条 JOSE 本刊自引），表 6 张，图注 5 条，475 行未变。
- 所有数值、表格、图注、参考文献与行号未变，v3.2 的 LF 正文与 v3 单一作者稿逐字节一致。
- `Manuscript_en_v3.1_JOSE.md` 保留原样未改，供追溯。

## 三、文件哈希与核验

- 输出文件：`Manuscript_en_v3.2_JOSE.md`
- 行数：475
- LF 规范化字符数：92,021
- LF 规范化字节数：93,165
- LF 规范化 SHA-256：`a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95`
- 构建脚本：`_src/round010_wrkenv/retreat_r03/build_en_v3_2_JOSE_20261231.py`，结果 `build_en_v3.2_JOSE_20261231_result.json`（48 项断言 0 失败）
- 独立核验：`verify_en_v3_2_JOSE_20261231.py`，结果 `verify_en_v3_2_JOSE_20261231_result.json`（41 项断言 0 失败，PASS）
- 文本检查：writing_check 通过（字数 77,478，破折号 0，分号 0，省略号 0，AI 腔词无），日志 `writing_check_v3.2_JOSE_20261231.txt`
- 机械检查：gate_text FAIL 0 / WARN 0，日志 `gate_text_v3.2_JOSE_20261231.txt`

## 四、新版手册归档同步

- 按 2026-12-30 新版手册更新 `AI使用记录.md` 与 `论证链自检.md` 至 v3.2，并按用户令（五）清理 AI使用记录.md 第 20 行旧通讯邮箱表述。
- 阶段 4 至 6 按新版手册执行：本稿为退稿后单一作者修订，尚未重建 STROBE v3.2、Additional file 1 v3.2、数字对账 v3.2、Title Page、Cover Letter、投稿前检查记录、投稿系统填报信息表、门 A 校样与投稿包 v3.2，未同步公开仓库，未重新投稿未上锁。

## 五、后续同步（待办）

1. 同步 STROBE v3.2、Additional file 1 v3.2、数字对账 v3.2。
2. 重做 Title Page、Cover Letter、投稿前检查记录、投稿系统填报信息表 v3.2（Chengxuan Wang 单一作者兼通讯，16263597@cumt.edu.cn）。
3. 重出门 A v3.2 校样并逐页目检，重跑门 C、writing-gate、paper_quality_gate 与 check_correspondence_email。
4. 重建 投稿包_JOSE_v3.2 与公开仓库同步并匿名回读。
5. 待 Taylor & Francis 撤稿确认（外部条件）后，按 v3.2 以单一作者重新投稿 JOSE 并立即上锁、记投稿台账、追加 PROGRESS、同步看板并标 R-03 [x]。

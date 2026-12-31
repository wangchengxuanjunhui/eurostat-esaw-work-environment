# -*- coding: utf-8 -*-
"""R-03 JOSE 英文升级稿 v3.2 单一作者署名修订（2026-12-31）。

依据 2026-12-30 用户令（四）：英文 SCI(E) 期刊一律 Chengxuan Wang 单一作者兼通讯作者，
不挂杨卫华；用户令（五）：投稿系统与材料实际填报的通讯邮箱必须且只能是 16263597@cumt.edu.cn。

R-03 原 JOSE 投稿 260298881 使用 v3.1（Chengxuan Wang 第一作者 + Weihua Yang 通讯），
已于 2026-12-31 00:10 按用户令撤稿（submission-locks 00:17:01 release，Taylor & Francis
撤稿确认待回，看板 T-0176）。本脚本由已提交并冻结的 v3.1 稿生成单一作者 v3.2 稿：
只改 L180、L182、L190 三行作者表述（复数改单数，CRediT 由第一作者与通讯作者两段改回
the sole author 一段），科学内容、数字、结构、字数、表图与参考文献零改动。

Input : 阶段3-Eurostat作业环境/Manuscript_en_v3.1_JOSE.md（冻结，磁盘 SHA-256 58696b59...）
Output: 阶段3-Eurostat作业环境/Manuscript_en_v3.2_JOSE.md
"""
import hashlib
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork"
S3 = os.path.join(ROOT, "论文流水线", "阶段3-Eurostat作业环境")
SRC = os.path.join(S3, "Manuscript_en_v3.1_JOSE.md")
DST = os.path.join(S3, "Manuscript_en_v3.2_JOSE.md")
H_RAW_31 = "58696b59c7193ee09fa340d3e1624d8dd950d7734b10ac3e72a535bf7aa8620a"
H_LF_31 = "4e622700a0667a68f54dabc789452389d4e6dbd90d930b9db701e4940341869f"
H_LF_32 = "a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95"

checks = []
fails = []


def check(cond, msg):
    checks.append({"check": msg, "pass": bool(cond)})
    if not cond:
        fails.append(msg)


def rd(p):
    return io.open(p, encoding="utf-8").read()


def word_tokens(txt):
    lines = []
    for ln in txt.splitlines():
        s = ln.strip()
        if not s or s.startswith("##") or s == "---":
            continue
        lines.append(s)
    return " ".join(lines).split()


raw = open(SRC, "rb").read()
check(hashlib.sha256(raw).hexdigest() == H_RAW_31, "v3.1 manuscript raw sha256 unchanged")
text = raw.decode("utf-8").replace("\r\n", "\n")
check(hashlib.sha256(text.encode("utf-8")).hexdigest() == H_LF_31, "v3.1 manuscript LF sha256 matches record")
lines0 = text.splitlines()
check(len(lines0) == 475, f"v3.1 lines {len(lines0)} == 475")
check(len(text) == 92086, f"v3.1 chars {len(text)} == 92086")
lines = list(lines0)


def edit(idx, old, new, label):
    n = lines[idx - 1].count(old)
    check(n == 1, f"{label} at line {idx}: expected 1 occurrence, got {n}")
    if n == 1:
        lines[idx - 1] = lines[idx - 1].replace(old, new)


edit(180,
     "- **Declaration of interest:** The authors declare no competing interests.",
     "- **Declaration of interest:** The author declares no competing interests.",
     "L180 declaration of interest singular")

edit(182,
     "- **CRediT authorship contribution statement:** Conceptualization; Data curation; Formal analysis; "
     "Methodology; Writing – original draft: the first author (anonymized for review). Supervision; "
     "Writing – review & editing: the corresponding author (anonymized for review).",
     "- **CRediT authorship contribution statement:** Conceptualization; Data curation; Formal analysis; "
     "Methodology; Writing – original draft; Writing – review & editing: the sole author (anonymized for review).",
     "L182 CRediT sole author")

edit(190,
     "During the preparation of this work the authors used an AI-based assistant to edit the language and to "
     "draft parts of the analysis code. After using this tool/service, the authors reviewed and edited the "
     "content as needed and take full responsibility for the content of the published article.",
     "During the preparation of this work the author used an AI-based assistant to edit the language and to "
     "draft parts of the analysis code. After using this tool/service, the author reviewed and edited the "
     "content as needed and takes full responsibility for the content of the published article.",
     "L190 AI declaration singular")

ms_text = "\n".join(lines) + "\n"
n_lines = len(ms_text.splitlines())
chars = len(ms_text)
bytes_lf = len(ms_text.encode("utf-8"))
sha_lf = hashlib.sha256(ms_text.encode("utf-8")).hexdigest()

check(n_lines == 475, f"v3.2 lines {n_lines} == 475")
check(chars == 92021, f"v3.2 chars {chars} == 92021")
check(bytes_lf == 93165, f"v3.2 bytes {bytes_lf} == 93165")
check(sha_lf == H_LF_32, f"v3.2 LF sha256 == v3 sole-author text ({sha_lf})")

check("the authors" not in ms_text, "plural 'the authors' removed")
check("The authors" not in ms_text, "plural 'The authors' removed")
check("the first author (anonymized for review)" not in ms_text, "two-author CRediT first-author part removed")
check("the corresponding author (anonymized for review)" not in ms_text, "two-author CRediT corresponding-author part removed")
check("Weihua" not in ms_text and "Yang" not in ms_text, "Weihua Yang absent")
check("Chengxuan" not in ms_text and "cumt.edu.cn" not in ms_text and "github.com" not in ms_text,
      "anonymization tokens absent")
check("- **Declaration of interest:** The author declares no competing interests." in ms_text,
      "singular competing interests present")
check("Conceptualization; Data curation; Formal analysis; Methodology; Writing – original draft; "
      "Writing – review & editing: the sole author (anonymized for review)." in ms_text,
      "sole-author CRediT present")
check("During the preparation of this work the author used an AI-based assistant" in ms_text,
      "singular AI-use subject present")
check("the author reviewed and edited the content as needed and takes full responsibility for the content "
      "of the published article." in ms_text, "singular AI-use responsibility present")

# unchanged scientific structure (same definitions as check_numbers_en_v3_1_JOSE.py)
T = ms_text
m_abs = T.index("## Abstract")
m_kw = T.index("**Keywords:**")
abs_text = T[m_abs:m_kw].replace("## Abstract", "").strip()
abs_words = len(abs_text.split())
check(abs_words == 199, f"abstract words unchanged 199 (got {abs_words})")
i_intro = T.index("## 1. Introduction")
i_meth = T.index("## 2. Materials and methods")
i_res = T.index("## 3. Results")
i_disc = T.index("## 4. Discussion")
i_decl = T.index("## Declarations")
wc_main = len(word_tokens(T[i_intro:i_decl]))
wc_intro = len(word_tokens(T[i_intro:i_meth]))
wc_meth = len(word_tokens(T[i_meth:i_res]))
wc_res = len(word_tokens(T[i_res:i_disc]))
wc_disc = len(word_tokens(T[i_disc:i_decl]))
check(wc_main == 7990, f"main text words unchanged 7990 (got {wc_main})")
check(wc_intro == 736, f"introduction words unchanged 736 (got {wc_intro})")
check(wc_meth == 2123, f"methods words unchanged 2123 (got {wc_meth})")
check(wc_res == 3581, f"results words unchanged 3581 (got {wc_res})")
check(wc_disc == 1550, f"discussion words unchanged 1550 (got {wc_disc})")
for i in range(1, 7):
    check(f"### Table {i}." in T, f"table {i} preserved")
for i in range(1, 6):
    check(f"**Figure {i}.**" in T, f"figure {i} legend preserved")
refs_block = T[T.index("## References"):T.index("## Tables")]
ref_lines = [l.strip() for l in refs_block.splitlines() if re.match(r"^\d+\.\s", l.strip())]
check(len(ref_lines) == 25, f"reference count 25 (got {len(ref_lines)})")
check(len([l for l in ref_lines if "Int J Occup Saf Ergon" in l]) == 4, "JOSE self-citations 4 preserved")
for s in ["Ronconi", "Olcay", "Izci", "Goyal"]:
    check(any(s in l for l in ref_lines), f"JOSE self-cite {s} preserved")

changed = [i + 1 for i, (a, b) in enumerate(zip(lines0, lines)) if a != b]
check(changed == [180, 182, 190], f"changed lines {changed} == [180, 182, 190]")

# only declarations differ: every other line identical to v3.1
check(all(a == b for i, (a, b) in enumerate(zip(lines0, lines)) if (i + 1) not in (180, 182, 190)),
      "all non-declaration lines identical to v3.1")

io.open(DST, "w", encoding="utf-8", newline="\n").write(ms_text)
check(rd(DST) == ms_text, "v3.2 manuscript roundtrip")
check(hashlib.sha256(open(SRC, "rb").read()).hexdigest() == H_RAW_31, "v3.1 manuscript untouched")

payload = {
    "input": {
        "file": os.path.basename(SRC),
        "raw_sha256": H_RAW_31,
        "lf_sha256": H_LF_31,
        "lines": len(lines0),
        "characters_lf": len(text),
    },
    "output": {
        "file": os.path.basename(DST),
        "lines": n_lines,
        "characters_lf": chars,
        "bytes_lf": bytes_lf,
        "sha256_lf": sha_lf,
        "changed_lines": changed,
        "abstract_words": abs_words,
        "main_text_words": wc_main,
        "section_words": {"Introduction": wc_intro, "Materials_and_methods": wc_meth,
                          "Results": wc_res, "Discussion_to_Conclusions": wc_disc},
    },
    "checks": len(checks),
    "failed": len(fails),
    "fails": fails,
    "verdict": "PASS" if not fails else "FAIL",
}
out_json = os.path.join(HERE, "build_en_v3.2_JOSE_20261231_result.json")
json.dump(payload, io.open(out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"checks: {len(checks)}, failed: {len(fails)}")
for f in fails[:60]:
    print("FAIL:", f)
print(f"manuscript v3.2: {n_lines} lines, {chars} chars, {bytes_lf} bytes (LF), sha256={sha_lf}")
print(f"abstract: {abs_words} words; sections: intro {wc_intro}, methods {wc_meth}, results {wc_res}, disc {wc_disc}; main {wc_main}; changed lines: {changed}")
sys.exit(0 if not fails else 1)

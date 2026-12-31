# -*- coding: utf-8 -*-
"""Independent verification of the R-03 JOSE sole-author v3.2 manuscript (2026-12-31)."""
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
V31 = os.path.join(S3, "Manuscript_en_v3.1_JOSE.md")
V32 = os.path.join(S3, "Manuscript_en_v3.2_JOSE.md")
V3 = os.path.join(S3, "Manuscript_en_v3_JOSE.md")
H_RAW_31 = "58696b59c7193ee09fa340d3e1624d8dd950d7734b10ac3e72a535bf7aa8620a"
H_LF_32 = "a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95"

checks = []
fails = []


def check(cond, msg):
    checks.append({"check": msg, "pass": bool(cond)})
    if not cond:
        fails.append(msg)


def word_tokens(txt):
    out = []
    for ln in txt.splitlines():
        s = ln.strip()
        if not s or s.startswith("##") or s == "---":
            continue
        out.append(s)
    return " ".join(out).split()


raw31 = open(V31, "rb").read()
raw32 = open(V32, "rb").read()
raw3 = open(V3, "rb").read()
check(hashlib.sha256(raw31).hexdigest() == H_RAW_31, "v3.1 frozen sha256 unchanged")
t32 = raw32.decode("utf-8")
t31 = raw31.decode("utf-8").replace("\r\n", "\n")
t3 = raw3.decode("utf-8").replace("\r\n", "\n")
check("\r" not in t32, "v3.2 uses LF newlines")
check(hashlib.sha256(t32.encode("utf-8")).hexdigest() == H_LF_32, "v3.2 LF sha256 matches build output")
check(t32 == t3, "v3.2 text equals prior sole-author v3 text (declarations restored)")
lines32 = t32.splitlines()
lines31 = t31.splitlines()
check(len(lines32) == 475, f"v3.2 line count {len(lines32)} == 475")
check(len(t32) == 92021, f"v3.2 char count {len(t32)} == 92021")
check(len(raw32) == 93165, f"v3.2 byte count {len(raw32)} == 93165")
changed = [i + 1 for i, (a, b) in enumerate(zip(lines31, lines32)) if a != b]
check(changed == [180, 182, 190], f"changed lines {changed} == [180, 182, 190]")
check(all(a == b for i, (a, b) in enumerate(zip(lines31, lines32)) if (i + 1) not in (180, 182, 190)),
      "all other lines identical to v3.1")

check("Weihua" not in t32 and "Yang" not in t32, "no Weihua or Yang in v3.2")
check("Chengxuan" not in t32, "no Chengxuan (double-anonymized) in v3.2")
check("cumt.edu.cn" not in t32 and "github.com" not in t32 and "ORCID:" not in t32,
      "no e-mail, repo URL or ORCID in v3.2")
check("the authors" not in t32 and "The authors" not in t32, "no plural authors phrasing")
check("the first author (anonymized for review)" not in t32, "two-author CRediT first-author phrase removed")
check("the corresponding author (anonymized for review)" not in t32, "two-author CRediT corresponding phrase removed")
check("- **Declaration of interest:** The author declares no competing interests." in t32,
      "singular declaration of interest")
check("- **CRediT authorship contribution statement:** Conceptualization; Data curation; Formal analysis; "
      "Methodology; Writing – original draft; Writing – review & editing: the sole author (anonymized for review)." in t32,
      "sole-author CRediT statement")
check("During the preparation of this work the author used an AI-based assistant to edit the language" in t32,
      "singular AI-use subject")
check("the author reviewed and edited the content as needed and takes full responsibility for the content "
      "of the published article." in t32, "singular AI-use responsibility")

T = t32
m_abs = T.index("## Abstract")
m_kw = T.index("**Keywords:**")
abs_text = T[m_abs:m_kw].replace("## Abstract", "").strip()
abs_words = len(abs_text.split())
check(abs_words == 199, f"abstract words {abs_words} == 199")
kw = T[m_kw:T.index("---", m_kw)].replace("**Keywords:**", "").strip()
check(len([k for k in kw.split(";") if k.strip()]) == 7, "7 keywords")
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
check(wc_main == 7990, f"main text words {wc_main} == 7990")
check(wc_intro == 736 and wc_meth == 2123 and wc_res == 3581 and wc_disc == 1550,
      f"section words unchanged: {wc_intro}/{wc_meth}/{wc_res}/{wc_disc}")
check(sum([wc_intro, wc_meth, wc_res, wc_disc]) == wc_main, "section words sum to main text")
for i in range(1, 7):
    check(f"### Table {i}." in T, f"table {i} present")
for i in range(1, 6):
    check(f"**Figure {i}.**" in T, f"figure {i} legend present")
refs_block = T[T.index("## References"):T.index("## Tables")]
ref_lines = [l.strip() for l in refs_block.splitlines() if re.match(r"^\d+\.\s", l.strip())]
check(len(ref_lines) == 25, f"25 references (got {len(ref_lines)})")
jose = [l for l in ref_lines if "Int J Occup Saf Ergon" in l]
check(len(jose) == 4, f"4 JOSE self-citations (got {len(jose)})")
for s in ["Ronconi", "Olcay", "Izci", "Goyal"]:
    check(any(s in l for l in ref_lines), f"JOSE self-citation {s} preserved")

payload = {
    "file": os.path.basename(V32),
    "sha256": H_LF_32,
    "lines": len(lines32),
    "characters_lf": len(t32),
    "bytes_lf": len(raw32),
    "changed_lines": changed,
    "checks": len(checks),
    "failed": len(fails),
    "fails": fails,
    "verdict": "PASS" if not fails else "FAIL",
}
out_json = os.path.join(HERE, "verify_en_v3_2_JOSE_20261231_result.json")
json.dump(payload, io.open(out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"checks: {len(checks)}, failed: {len(fails)}")
for f in fails:
    print("FAIL:", f)
print(f"VERDICT {payload['verdict']} | sha256={H_LF_32} | lines={len(lines32)} | chars={len(t32)} | bytes={len(raw32)}")
sys.exit(0 if not fails else 1)

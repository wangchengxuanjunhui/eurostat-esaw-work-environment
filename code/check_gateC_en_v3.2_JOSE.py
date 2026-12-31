# -*- coding: utf-8 -*-
"""Verification for R-03 JOSE v3.2 Gate C round (2026-12-31 08:32).

Checks:
  - frozen SHA-256 of 20 v3.2 deliverables / records
  - frozen prior v3.1 / v3 / v0.34 files unchanged
  - 19 gate_text logs FAIL 0 / WARN 0
  - 10 writing-gate PASS files, 9 internal records exempt for process_residue only
  - 16 writing_check logs pass with 破折号 0 / 分号 0 / 省略号 0
  - paper_quality_gate PASS 100/100 and report/log time consistency
  - check_correspondence_email PASS (12 files, 392 scanned)
  - manuscript structure / single-author statements / identity tokens
  - linked build/verify/STROBE/Additional/numbers/Gate A/Gate B/TitlePage records
  - Gate C record, updated 论证链自检.md / AI使用记录.md, task pool and progress entries
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
TOP = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = ROOT / "阶段3-Eurostat作业环境"
R3 = ROOT / "_src" / "round010_wrkenv" / "retreat_r03"
GATE = TOP / "_src" / "round010_wrkenv" / "gateC_v3_2_JOSE_20261231"
LOGS = GATE / "logs"
OUT = GATE / "check_gateC_en_v3.2_JOSE_result.json"

checks = []


def ck(cid, claim, ok, detail=""):
    checks.append({"id": cid, "claim": claim, "status": "PASS" if ok else "FAIL",
                   "detail": str(detail)[:400]})


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


EXPECT = {
    "Manuscript_en_v3.2_JOSE.md": ("a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95", 93165),
    "STROBE_checklist_v3.2_JOSE.md": ("f56c49c8bfb9311541534ee09797d6a5bb16dc5994e32778b40a7668b40285a7", 33590),
    "Additional_file_1_JOSE_v3.2.md": ("34cbcf3bb76e76d92fdd82dc91901a32e9036a7a1124986d7811619ed310bc02", 214355),
    "数字对账_en_v3_2_JOSE_2026-12-31.md": ("f44268a7fd68ac48d4cdb9c13d8d541aa2858343df8b6dd1db7bb94d2bb3667b", 1625),
    "修订记录_en_v3_2_JOSE_2026-12-31.md": ("4edf79af226082b9a1060df6d8db5f0768fd532d72e58f7bc631c45868a45bce", 4040),
    "Title_Page_JOSE_v3.2_2026-12-31.md": ("dbcfd327222319746783c7de0ac4fde092deb936b985d35e21a20014cf779c80", 4275),
    "Title_Page_JOSE_v3.2_2026-12-31.docx": ("ca5a3a106d744d128a859db847987341ed3627226de76c3b3771d5c276033c41", 38412),
    "Cover_Letter_JOSE_v3.2_2026-12-31.md": ("a17ad5ac128e65860a78ed6250e6019e52c1e10b96c7c6191b1316fc37753b9a", 7674),
    "Cover_Letter_JOSE_v3.2_2026-12-31.docx": ("2281301b88b2ef649a1309c9b5ff252bdac1eedfef7e4f45cd99531131319db8", 39647),
    "投稿前检查记录_JOSE_v3.2_2026-12-31.md": ("e87c0b93776e76eb33be59fba04ce330115ae70deba8a14d3f85405338103d48", 19537),
    "投稿系统填报信息表_JOSE_v3.2_2026-12-31.md": ("ed410b3b6982ac5377dae587bc9350d8a2dd9335fd43424f4c16cad524f38a4b", 12829),
    "TitlePage与CoverLetter制作核验记录_JOSE_v3.2_2026-12-31.md": ("dd9b66860eb2b609241345a1f59c4f705424e5ac4651f1b1aa1e014c71acd0db", 8079),
    "门A_逐页目检记录_en_v3_2_JOSE_2026-12-31.md": ("994f5995b9209fa0b13058cd8eb03a6083679ff2d60f20788cf96c10958718fb", 3262),
    "GateA_proof_Manuscript_en_v3.2_JOSE.docx": ("edafdf7543e81e5abd3c8fb397f41c483e6e8c36176c559fbc355970b0bb481e", 79571),
    "GateA_proof_Manuscript_en_v3.2_JOSE.pdf": ("58641cce168105e27724818bb2a05074b4ec56fba3765d36bf6daebaa21c34fa", 512228),
    "论证链自检.md": ("99d8ce34ffd82b238cdd4507348f1a95ecf065b975c8917457cd153478d48ccb", 21891),
    "AI使用记录.md": ("a00e003980f0261ce0177482bb6026112be22555e06ce8c0d216070cc2a11900", 14005),
    "upgrade_U15_strobe_v3_2.md": ("fcae9ce46acbb80f3891d079072142dd8a4cb7987e7a65c90f9aa788085bd536", 3148),
    "upgrade_U16_additional_v3_2.md": ("3259351e345be60f8c2a43d6e67bcce47d3fde17a7d67e0b1cf450398903b343", 3321),
    "门C_机械检查记录_en_v3_2_JOSE_2026-12-31.md": ("b78d4f705dbb0f345782d1f575697756ebee5e40ba9c4d17e46d09ba87fa8034", 7485),
}

FROZEN_PRIOR = {
    "Manuscript_en_v3.1_JOSE.md": ("58696b59c7193ee09fa340d3e1624d8dd950d7734b10ac3e72a535bf7aa8620a", 93705),
    "Manuscript_en_v3_JOSE.md": ("589c8ead26fe60a72b8e67935c99b8bae908cffb271d2e8b6e6bc082526315da", 93640),
    "Manuscript_draft_v0.34_SafetyScience_submission.md": ("17d6f35400729fe5654bf245d21e6d548cb1c4c2e9f6d3232780452926579e5e", 103186),
    "STROBE_checklist_v3.1_JOSE.md": ("3e5bd833f31644710584db51d0d5607c314f9001e36b0aa39d27a4b4c790dc50", 33580),
    "Additional_file_1_JOSE_v3.1.md": ("f166cf28548651fafe0462d83cd29aba0207848a31eb70c6dbe973778ab95711", 214355),
    "数字对账_en_v3_1_JOSE_2026-12-30.md": ("7a7d440fcc64a23dc10017c6ab35b536365c04a84123af7629d2792e6e35a15b", 1303),
    "Title_Page_JOSE_v3.1_2026-12-30.md": ("1b9689a333a9b7961537284de021871fbda04cd22f97bc4cafe20b22a540ddba", 4106),
    "Cover_Letter_JOSE_2026-12-30.md": ("99993907cb7cd9f10365db9d64e27242f2b568a6491f685ac32b2d5848c7933e", 7590),
    "投稿前检查记录_JOSE_v3.1_2026-12-30.md": ("a85ef5e804c9298da761c4616723217d3cce3d06a00a9ed2a80d07340eecf20f", 15095),
    "投稿系统填报信息表_JOSE_v3.1_2026-12-30.md": ("a9d29858e858e6c3718cc8f4c13991301591d199c6667d30906856a623a682b5", 10486),
}

for name, (h, sz) in EXPECT.items():
    p = S3 / name
    ck("H:" + name, "SHA-256 and bytes match frozen v3.2 value",
       p.exists() and sha(p) == h and p.stat().st_size == sz,
       f"{sha(p)[:16] if p.exists() else 'MISSING'} {p.stat().st_size if p.exists() else 0}")

for name, (h, sz) in FROZEN_PRIOR.items():
    p = S3 / name
    ok = p.exists() and p.stat().st_size == sz and sha(p) == h
    ck("FP:" + name, "prior frozen version unchanged",
       ok, f"{sha(p)[:16] if p.exists() else 'MISSING'} {p.stat().st_size if p.exists() else 0}")

GATED = ["manuscript", "strobe", "additional", "numbers", "revision", "title_page", "title_page_docx",
         "cover_letter", "cover_letter_docx", "precheck_record", "fillform", "tpcl_record", "gateA_record",
         "gateA_docx", "argument_chain", "ai_record", "upgrade_u15", "upgrade_u16", "gateC_record"]

# gate_text: all 19 FAIL 0 / WARN 0
for key in GATED:
    p = LOGS / f"gate_text_gateC_v3.2_{key}.txt"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    ck("GT:" + key, "gate_text FAIL 0 / WARN 0 and deliverable",
       "FAIL 0 / WARN 0" in t and "结论：可交付" in t, t[-100:])

# writing-gate PASS files (10)
WG_PASS = {
    "manuscript": "58.7", "strobe": "59.4", "additional": "58.9", "numbers": "55.6",
    "title_page": "44.7", "title_page_docx": "32.6", "cover_letter": "21.6",
    "cover_letter_docx": "21.3", "gateA_docx": "57.4", "gateC_record": "58.7",
}
for key, ai in WG_PASS.items():
    p = LOGS / f"writing_gate_gateC_v3.2_{key}.txt"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    ck("WG:" + key, f"writing-gate PASS / AI rate {ai} low / AI 腔 0 / no blocking",
       "判定: **PASS**" in t and f"AI 率: {ai}（low）" in t and "AI 腔命中: 0" in t and "## 阻断项" not in t,
       t[:260])

# writing-gate internal records: only process_residue blocking with exempt internal vocabulary
WG_EXEMPT = {
    "revision": 2, "precheck_record": 4, "fillform": 2, "tpcl_record": 2, "gateA_record": 2,
    "argument_chain": 2, "ai_record": 3, "upgrade_u15": 2, "upgrade_u16": 1,
}
for key, nblock in WG_EXEMPT.items():
    p = LOGS / f"writing_gate_gateC_v3.2_{key}.txt"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    if "## 阻断项（不改不许交付）" in t:
        block_part = t.split("## 阻断项（不改不许交付）", 1)[1]
        block_part = block_part.split("\n## ", 1)[0]
    else:
        block_part = ""
    blk = [l for l in block_part.splitlines() if l.startswith("- L")]
    ck("WGx:" + key, f"internal record writing-gate blocking only process_residue ({nblock} lines), AI 腔 0",
       "判定: **FAIL**" in t and "AI 腔命中: 0" in t and len(blk) == nblock
       and all("[process_residue]" in l for l in blk)
       and not any(re.search(r"\[(self_deprecation|self_doubt|non_claim_repetition|prebuttal)\]", l) for l in blk),
       f"blocks={len(blk)} " + " | ".join(l[:80] for l in blk[:2]))

# writing_check: 16 markdown files pass
WC_KEYS = ["manuscript", "strobe", "additional", "numbers", "revision", "title_page", "cover_letter",
           "precheck_record", "fillform", "tpcl_record", "gateA_record", "argument_chain", "ai_record",
           "upgrade_u15", "upgrade_u16", "gateC_record"]
for key in WC_KEYS:
    p = LOGS / f"writing_check_gateC_v3.2_{key}.txt"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    ck("WC:" + key, "writing_check pass, 破折号 0 / 分号 0 / 省略号 0 / AI腔词 无",
       "结论: 通过" in t and "破折号: 0" in t and "分号: 0" in t and "省略号: 0" in t and "AI腔词: 无" in t,
       t.strip()[-120:])

# paper_quality_gate
pgt = (LOGS / "paper_quality_gate_v3.2.txt").read_text(encoding="utf-8")
qg = (S3 / "Quality_gate_report.md").read_text(encoding="utf-8")
tm_log = re.search(r"时间：(\d{4}-\d{2}-\d{2} \d{2}:\d{2})", pgt)
tm_rep = re.search(r"时间：(\d{4}-\d{2}-\d{2} \d{2}:\d{2})", qg)
ck("PQG:log", "paper_quality_gate PASS 100/100 (innovation 40, academic 30, quality 30)",
   "创新性：40/40" in pgt and "学术性：30/30" in pgt and "论文质量：30/30" in pgt
   and "总分：100/100" in pgt and "结论：PASS" in pgt)
ck("PQG:report", "Quality_gate_report.md PASS 100/100, same timestamp as log, dated 2026-12-31",
   "总分：100/100" in qg and "结论：PASS" in qg and tm_log and tm_rep and tm_log.group(1) == tm_rep.group(1)
   and tm_rep.group(1).startswith("2026-12-31"), tm_rep.group(1) if tm_rep else None)

# correspondence
sys.path.insert(0, str(TOP / "_ops" / "scripts"))
import check_correspondence_email as corr  # noqa: E402
c_fails, c_confirms, c_n = corr.check_paths([str(S3)])
clog = (LOGS / "correspondence_email_v3.2.txt").read_text(encoding="utf-8")
ck("CORR:gate", "check_correspondence_email PASS: 0 fails, 12 confirming files, 392 files scanned",
   len(c_fails) == 0 and len(c_confirms) == 12 and c_n == 392,
   f"n={c_n} confirms={len(c_confirms)} fails={len(c_fails)}")
ck("CORR:log", "correspondence log [PASS], 12 files, allowed email present, no [FAIL]",
   "[PASS]" in clog and "12 个文件" in clog and "16263597@cumt.edu.cn" in clog and "[FAIL]" not in clog)

# ---------- manuscript structure ----------
raw = (S3 / "Manuscript_en_v3.2_JOSE.md").read_bytes()
T = raw.decode("utf-8").replace("\r\n", "\n")
ck("S:size", "475 lines, 92,021 LF chars, 93,165 bytes",
   len(T.splitlines()) == 475 and len(T) == 92021 and len(raw) == 93165,
   f"{len(T.splitlines())}/{len(T)}/{len(raw)}")
for h in ["## Abstract", "## 1. Introduction", "## 2. Materials and methods", "## 3. Results",
          "## 4. Discussion", "## Declarations", "## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process",
          "## References", "## Tables", "## Figure legends"]:
    ck("S:sec:" + h[:26], f"section present once: {h}", T.count(h) == 1, T.count(h))

m_abs = T.index("## Abstract")
m_kw = T.index("**Keywords:**")
abs_text = T[m_abs:m_kw].replace("## Abstract", "").strip()
ck("S:abstract", "structured abstract 199 words with 4 labels",
   len(abs_text.split()) == 199 and all(lab in abs_text for lab in
   ["**Purpose:**", "**Materials and methods:**", "**Results:**", "**Conclusions:**"]),
   len(abs_text.split()))
kw_line = T[m_kw:T.index("---", m_kw)].strip().replace("**Keywords:**", "").strip()
kws = [k.strip() for k in kw_line.split(";") if k.strip()]
ck("S:keywords", "7 keywords exact list",
   kws == ["Occupational accidents", "Working environment", "Severity", "Eurostat", "ESAW",
           "Measurement audit", "Europe"], len(kws))


def word_tokens(txt):
    out = []
    for ln in txt.splitlines():
        s = ln.strip()
        if not s or s.startswith("##") or s == "---":
            continue
        out.append(s)
    return " ".join(out).split()


i_intro = T.index("## 1. Introduction")
i_meth = T.index("## 2. Materials and methods")
i_res = T.index("## 3. Results")
i_disc = T.index("## 4. Discussion")
i_decl = T.index("## Declarations")
i_refs = T.index("## References")
i_tab = T.index("## Tables")
ck("S:words", "main text 7,990 words (736/2,123/3,581/1,550)",
   len(word_tokens(T[i_intro:i_decl])) == 7990 and len(word_tokens(T[i_intro:i_meth])) == 736
   and len(word_tokens(T[i_meth:i_res])) == 2123 and len(word_tokens(T[i_res:i_disc])) == 3581
   and len(word_tokens(T[i_disc:i_decl])) == 1550,
   f"{len(word_tokens(T[i_intro:i_decl]))}")

refs_block = T[i_refs:i_tab]
ref_lines = [l.strip() for l in refs_block.splitlines() if re.match(r"^\d+\.\s", l.strip())]
ref_nums = [int(re.match(r"^(\d+)\.", l).group(1)) for l in ref_lines]
ck("S:refs", "25 NLM references numbered 1..25 matching frozen value",
   len(ref_lines) == 25 and ref_nums == list(range(1, 26)), len(ref_lines))
jose_refs = [l for l in ref_lines if "Int J Occup Saf Ergon" in l]
ck("S:jose_selfcites", "4 JOSE self-citations (refs 12, 22, 23, 24)",
   len(jose_refs) == 4 and all(any(s in l for l in jose_refs) for s in ["Ronconi", "Olcay", "Izci", "Goyal"]),
   len(jose_refs))
cite_pat = re.compile(r"\[(\d+(?:\s*[,\-–]\s*\d+)*)\]")
cite_nums = []
for m in cite_pat.finditer(T[:i_refs]):
    for part in re.split(r",", m.group(1)):
        part = part.strip()
        if "–" in part or "-" in part:
            a, b = re.split(r"[-–]", part)
            cite_nums.extend(range(int(a), int(b) + 1))
        elif part:
            cite_nums.append(int(part))
first_seen = []
for n in cite_nums:
    if n not in first_seen:
        first_seen.append(n)
ck("S:cite_order", "citation first appearance 1..25 and all 25 cited",
   first_seen == list(range(1, 26)) and set(cite_nums) == set(range(1, 26)),
   first_seen[:5])
ck("S:display", "6 tables and 5 figure legends all cited",
   all(f"### Table {i}." in T for i in range(1, 7)) and all(f"**Figure {i}.**" in T for i in range(1, 6))
   and all(f"Table {i}" in T[i_intro:i_decl] for i in range(1, 7))
   and all(f"Figure {i}" in T[i_intro:i_decl] for i in range(1, 6)), "")
ck("S:supp_pointers", "supplementary table pointers S1..S25 core list present",
   all((f"Table {s}" in T or f"Tables {s}" in T) for s in
       ["S1", "S2", "S4", "S5", "S6", "S7", "S8", "S9", "S10", "S11", "S13", "S14", "S15", "S17", "S18",
        "S19", "S20", "S21", "S22", "S23", "S24", "S25"]), "")
ck("S:single_author", "single-author statements present",
   "The author declares no competing interests." in T
   and "the sole author (anonymized for review)" in T
   and "the author used an AI-based assistant" in T and "takes full responsibility" in T, "")
ck("S:no_old_authors", "old co-author/role tokens absent (Weihua, Yang, the authors, first author, Supervision)",
   all(x not in T for x in ["Weihua", "Yang", "the authors", "first author", "Supervision", "Chengxuan"]),
   "")
tok10 = ["Chengxuan", "cumt", "orcid.org", "ORCID:", "China University", "Xuzhou", "School of Safety",
         "16263597", "wcx15905213607", "wangchengxuan", "github.com"]
ck("S:anon_tokens", "10+ anonymization tokens zero hits", all(t not in T for t in tok10), "")
orc = re.findall(r".{0,80}ORCID.{0,140}", T, flags=re.S)
ck("S:orcid_once", "ORCID appears once only in title-page header note",
   len(orc) == 1 and "title page" in orc[0], len(orc))
ck("S:no_chinese", "no Chinese characters in English manuscript",
   len(re.findall(r"[\u4e00-\u9fff]", T)) == 0, "")
ck("S:emdash_tables", "em dash only as 10 missing-cell markers in tables",
   T.count("\u2014") == 10 and all("\u2014" in l and l.strip().startswith("|") for l in T.splitlines() if "\u2014" in l),
   T.count("\u2014"))

# ---------- linked verifications ----------
b = json.loads((R3 / "build_en_v3.2_JOSE_20261231_result.json").read_text(encoding="utf-8"))
v = json.loads((R3 / "verify_en_v3_2_JOSE_20261231_result.json").read_text(encoding="utf-8"))
ck("L:build_en", "build_en_v3.2 48 checks 0 failed PASS",
   b.get("checks") == 48 and b.get("failed") == 0 and b.get("verdict") == "PASS", b.get("checks"))
ck("L:verify_en", "verify_en_v3.2 41 checks 0 failed PASS",
   v.get("checks") == 41 and v.get("failed") == 0 and v.get("verdict") == "PASS", v.get("checks"))
st = json.loads((S3 / "build_strobe_v3.2_JOSE_result.json").read_text(encoding="utf-8"))
ck("L:strobe", "STROBE v3.2: 177 assertions 0 failed, 33 Reported + 1 N/A, 100% / 97.1%",
   st["assertions"]["total"] == 177 and st["assertions"]["failed"] == 0
   and st["output_bytes"] == 33590 and st["rows"] == 34
   and st["status_counts"] == {"Reported": 33, "Partial": 0, "Pending": 0, "N/A": 1}
   and st["applicable_reported_pct"] == 100.0 and st["all_items_reported_pct"] == 97.1,
   st["status_counts"])
ad = json.loads((S3 / "build_additional_file_v3.2_JOSE_result.json").read_text(encoding="utf-8"))
ck("L:additional", "Additional file 1 v3.2: 177 assertions 0 failed, 2,318 lines, 214,355 bytes, sha 34cbcf3b",
   ad["assertions"]["total"] == 177 and ad["assertions"]["failed"] == 0
   and ad["output_lines"] == 2318 and ad["output_bytes"] == 214355
   and ad["output_sha256"] == EXPECT["Additional_file_1_JOSE_v3.2.md"][0], ad["output_sha256"][:16])
nj = json.loads((S3 / "check_numbers_en_v3.2_JOSE_result.json").read_text(encoding="utf-8"))
ck("L:numbers", "numbers v3.2: 1,475 checks 0 failed",
   nj.get("checks_total") == 1475 and nj.get("checks_failed") == 0, nj.get("checks_total"))
aj = json.loads((TOP / "_src" / "round010_wrkenv" / "verify_gate_a_proof_jose_v3.2_result.json").read_text(encoding="utf-8"))
ck("L:gateA", "Gate A v3.2: 17 checks 0 failed, docx/pdf/source hashes match",
   aj.get("checks_total") == 17 and aj.get("checks_failed") == 0
   and aj.get("docx_sha256", "").startswith("edafdf75") and aj.get("pdf_sha256", "").startswith("58641cce")
   and aj.get("source_sha256_disk") == EXPECT["Manuscript_en_v3.2_JOSE.md"][0], aj.get("checks_total"))
g1 = json.loads((S3 / "gateB_en_v1_JOSE_meta.json").read_text(encoding="utf-8"))
g2 = json.loads((S3 / "gateB_en_v2_JOSE_meta.json").read_text(encoding="utf-8"))
ck("L:gateB", "Gate B v1 5 vendors and v2 3 vendors ok=true finish=stop",
   all(g1[k].get("ok") is True and g1[k].get("finish") == "stop" for k in ("deepseek", "kimi", "glmsf", "ling", "seed"))
   and all(g2[k].get("ok") is True and g2[k].get("finish") == "stop" for k in ("deepseek", "glmsf", "qwen")),
   "")
tp = json.loads((R3 / "titlepage_coverletter_JOSE_v3.2_meta.json").read_text(encoding="utf-8"))
ck("L:titlepage", "Title Page and Cover Letter v3.2: 94 checks 0 failed",
   tp.get("checks_total") == 94 and tp.get("checks_failed") == 0, tp.get("checks_total"))

# ---------- Gate C record ----------
rec = (S3 / "门C_机械检查记录_en_v3_2_JOSE_2026-12-31.md").read_text(encoding="utf-8")
ck("R:counts", "Gate C record states 19/19 gate_text, 10 writing-gate PASS, 16/16 writing_check, 12 correspondence files",
   "19/19 FAIL 0 与 WARN 0" in rec and "| writing-gate | 19 件 | 10 件 PASS" in rec
   and "| writing_check | 16 件 Markdown | 16/16 通过" in rec
   and "12 个文件明示通讯邮箱 16263597@cumt.edu.cn" in rec, "")
ck("R:next", "Gate C record next step is 投稿包_JOSE_v3.2 then public repo sync",
   "下一步重建 `投稿包_JOSE_v3.2`" in rec and "公开仓库同步 v3.2 并匿名回读" in rec, "")

# ---------- new-rule records ----------
ac = (S3 / "论证链自检.md").read_text(encoding="utf-8")
ar = (S3 / "AI使用记录.md").read_text(encoding="utf-8")
ck("N:ac_gateC", "论证链自检.md records Gate C v3.2 PASS and record filename, old pending phrase gone",
   "门 C v3.2 已复核 PASS（19 件 gate_text FAIL 0 与 WARN 0，16 件 writing_check 通过，writing-gate 10 件 PASS"
   in ac and "门C_机械检查记录_en_v3_2_JOSE_2026-12-31.md" in ac
   and "门 C 与投稿包 v3.2 待下一轮重建" not in ac
   and "v3.2 版已写入 `投稿前检查记录_JOSE_v3.2_2026-12-31.md`" in ac, "")
ck("N:ar_gateC", "AI使用记录.md records Gate C v3.2 PASS, 12 correspondence files, old pending phrase gone",
   "门 C v3.2 已复核 PASS（19 件 gate_text FAIL 0 与 WARN 0，16 件 writing_check 通过，writing-gate 10 件 PASS"
   in ar and "12 文件明示通讯邮箱 16263597@cumt.edu.cn" in ar
   and "门C_机械检查记录_en_v3_2_JOSE_2026-12-31.md" in ar
   and "门 C 与投稿包 v3.2 待重建" not in ar, "")

# ---------- task pool / progress ----------
pool = (ROOT / "退稿处理任务池.md").read_text(encoding="utf-8")
prog = (ROOT / "退稿处理车道进度.md").read_text(encoding="utf-8")
plines = pool.splitlines()
r03_line = plines[16]
ck("N:pool_status", "task pool R-03 status updated to 08:32 with Gate C PASS",
   "当前状态（2026-12-31 08:32 更新）" in r03_line and "门 C v3.2 已复核 PASS" in r03_line
   and "投稿包与公开仓库 v3.2 待同步" in r03_line, "")
i824 = pool.index("  - 2026-12-31 08:24 新版手册已读（2026-12-30），已完成第③步 R-03 单一作者修订第七项")
i832 = pool.index("  - 2026-12-31 08:32 新版手册已读（2026-12-30），已完成第③步 R-03 单一作者修订第八项")
i_r04 = pool.index("- [x] R-04 ")
ck("N:pool_bullet", "task pool new 08:32 bullet inserted after 08:24 and before R-04",
   i824 < i832 < i_r04 and "门C_机械检查记录_en_v3_2_JOSE_2026-12-31.md" in pool[i832:i_r04]
   and "392 个文本文件" in pool[i832:i_r04]
   and "7,485 字节、SHA-256 b78d4f70…" in pool[i832:i_r04], "")
ck("N:pool_order", "R-01 stays first open item, R-03 stays open",
   "- [ ] R-01" in pool and "- [ ] R-03" in pool and pool.index("- [ ] R-01") < pool.index("- [ ] R-03"), "")
last_line = [l for l in prog.splitlines() if l.strip()][-1]
ck("N:progress", "progress last line is 08:32 R-03 Gate C entry with 新版手册已读（2026-12-30）",
   last_line.startswith("- 2026-12-31 08:32 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-03 推进")
   and "第八项" in last_line and "门C_机械检查记录_en_v3_2_JOSE_2026-12-31.md" in last_line
   and "392 个文本文件" in last_line and "7,485 字节、SHA-256 b78d4f70…" in last_line
   and last_line.endswith("重新投稿并上锁记账。"), last_line[:160])

fails = [c for c in checks if c["status"] == "FAIL"]
res = {"checks_total": len(checks), "checks_failed": len(fails),
       "status": "PASS" if not fails else "FAIL",
       "timestamp": "2026-12-31", "checks": checks}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"checks_total": len(checks), "checks_failed": len(fails), "status": res["status"]},
                 ensure_ascii=False))
for f in fails:
    print("FAIL:", f["id"], f["claim"], f["detail"])
raise SystemExit(0 if not fails else 1)

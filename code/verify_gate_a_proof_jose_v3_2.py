# -*- coding: utf-8 -*-
"""Independent verification of the JOSE v3.2 Gate A proof (docx + pdf)."""
import hashlib
import json
import re
import sys
from pathlib import Path

import pymupdf
from docx import Document

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat作业环境")
SRC = ROOT / "Manuscript_en_v3.2_JOSE.md"
DOCX = ROOT / "GateA_proof_Manuscript_en_v3.2_JOSE.docx"
PDF = ROOT / "GateA_proof_Manuscript_en_v3.2_JOSE.pdf"
OUT = Path(__file__).resolve().parent / "verify_gate_a_proof_jose_v3.2_result.json"

checks = []


def chk(name, ok, detail=""):
    checks.append({"name": name, "ok": bool(ok), "detail": str(detail)})


def sha256(p: Path):
    return hashlib.sha256(p.read_bytes()).hexdigest()


raw_bytes = SRC.read_bytes()
raw = raw_bytes.decode("utf-8").replace("\r\n", "\n")
chk("source_disk_sha256",
    hashlib.sha256(raw_bytes).hexdigest() == "a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95",
    hashlib.sha256(raw_bytes).hexdigest())
chk("source_lf_sha256",
    hashlib.sha256(raw.encode("utf-8")).hexdigest() == "a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95",
    hashlib.sha256(raw.encode("utf-8")).hexdigest())
chk("source_lines_475", len(raw.splitlines()) == 475, len(raw.splitlines()))

doc = Document(DOCX)
d = pymupdf.open(PDF)
chk("pdf_pages_31", len(d) == 31, len(d))

# orientation: 1-23 and 31 portrait, 24-30 landscape
orient_ok = True
for i, pg in enumerate(d, 1):
    w, h = pg.rect.width, pg.rect.height
    if 24 <= i <= 30:
        if not (abs(w - 841.92) < 1 and abs(h - 595.32) < 1):
            orient_ok = False
    else:
        if not (abs(w - 595.32) < 1 and abs(h - 841.92) < 1):
            orient_ok = False
chk("page_orientation_1_23_31_portrait_24_30_landscape", orient_ok)

# footer once per page
foot_ok = True
foot_bad = []
for i, pg in enumerate(d, 1):
    t = pg.get_text()
    n = t.count(f"Page {i} of 31")
    if n != 1:
        foot_ok = False
        foot_bad.append((i, n))
chk("footer_once_per_page", foot_ok, foot_bad)

# line number continuity 2..858 from left-margin numeric words
line_nums = []
for i, pg in enumerate(d, 1):
    words = pg.get_text("words")
    for x0, y0, x1, y1, w, *_ in words:
        if w.isdigit() and x0 < 58 and y1 < pg.rect.height - 50:
            line_nums.append(int(w))
expected = list(range(2, 859))
chk("line_numbers_continuous_2_to_858", line_nums == expected,
    {"count": len(line_nums), "first": line_nums[:5], "last": line_nums[-5:],
     "missing_head": None if line_nums == expected else [
         x for x in expected[:50] if x not in line_nums][:10]})

# table text preservation against markdown
md_lines = raw.splitlines()
md_tables = []
i = 0
while i < len(md_lines):
    if md_lines[i].strip().startswith("|"):
        tbl = []
        while i < len(md_lines) and md_lines[i].strip().startswith("|"):
            tbl.append(md_lines[i].strip())
            i += 1
        rows = [r for k, r in enumerate(tbl) if k != 1]
        cells = []
        for r in rows:
            s = r.strip().strip("|")
            cells += [c.strip() for c in s.split("|")]
        md_tables.append(cells)
    else:
        i += 1
chk("md_tables_9", len(md_tables) == 9 and len(doc.tables) == 9,
    (len(md_tables), len(doc.tables)))
tbl_ok = True
tbl_detail = []
for ti, (mdc, dt) in enumerate(zip(md_tables, doc.tables), 1):
    dc = [c.text.strip() for row in dt.rows for c in row.cells]
    if len(dc) != len(mdc):
        tbl_ok = False
        tbl_detail.append((ti, "len", len(dc), len(mdc)))
        continue
    for j, (a, b) in enumerate(zip(mdc, dc)):
        aa = a.replace("**", "").replace("`", "").replace("$", "").strip()
        if aa != b:
            tbl_ok = False
            tbl_detail.append((ti, j, aa[:40], b[:40]))
            break
chk("table_cells_match_markdown", tbl_ok, tbl_detail)
nonempty = sum(1 for t in doc.tables for row in t.rows for c in row.cells if c.text.strip())
chk("table_cells_nonempty_906", nonempty == 906, nonempty)

# OMML present and fractions rendered
xml = doc.element.xml
chk("omml_nodes_12", xml.count("oMath") == 12, xml.count("oMath"))
p4 = d[3].get_text()
chk("display_equation_1_page4", "Share" in p4 and "TOTAL" in p4, p4.count("Share"))

# page content anchors (v3 pagination)
anchors = {
    1: ["Abstract", "Purpose:", "Keywords:", "1. Introduction"],
    2: ["National accident statistics", "ESAW"],
    3: ["2.1 Data source and indicators"],
    4: ["Share", "For each category"],
    10: ["3.2 Working-environment composition in 2024", "from unrounded medians"],
    12: ["3 of 15 higher and 11 lower", "0.0372", "13-category Benjamini"],
    16: ["3.9 Combined share of three fatal-heavy locations", "0.995"],
    17: ["4. Discussion"],
    19: ["Implications for occupational safety practice"],
    20: ["Limitations", "Conclusions"],
    21: ["Declarations", "Declaration of generative AI"],
    22: ["References", "25% of fatal work accidents happened in public areas"],
    24: ["Tables", "Table 1.", "341"],
    25: ["Table 2.", "Panel A.", "Panel B."],
    26: ["Table 3.", "Panel B."],
    27: ["Table 4."],
    28: ["Table 5."],
    29: ["Table 6.", "Panel A.", "Panel B."],
    30: ["Country", "Non-fatal accidents, 13-category sum"],
    31: ["Figure legends", "Figure 1.", "Figure 5."],
}
anchor_bad = []
for pno, keys in anchors.items():
    t = d[pno - 1].get_text()
    for k in keys:
        if k not in t:
            anchor_bad.append((pno, k))
chk("page_content_anchors", not anchor_bad, anchor_bad)

# v3 specific: ref 5 pages and article number 28 present; en dash normalized not checked
chk("ref5_157_166_present", "157" in d[21].get_text() and "166" in d[21].get_text(),
    "p22")
chk("ref21_article28_present", "2022;9(1):28" in d[22].get_text(), "p23")

# v3.2 sole-author declarations on page 21
p21 = re.sub(r"\s+", "", re.sub(r"(?m)^\s*\d{1,4}\s*$", "", d[20].get_text() + d[21].get_text()))
solo_keys = [
    "The author declares no competing interests",
    "the sole author (anonymized for review)",
    "the author used an AI-based assistant",
    "takes full responsibility",
]
solo_ok = all("".join(k.split()) in p21 for k in solo_keys)
chk("v3_2_sole_author_declarations_p21", solo_ok,
    [k for k in solo_keys if "".join(k.split()) not in p21])

# absent markers
full = "\n".join(pg.get_text() for pg in d)
bad_absent = [k for k in ["TODO", "TBD", "PLACEHOLDER", "MAINWORDCOUNT", "**", "$$", "\\frac", "NaN",
                          "Weihua", "weihua.yang", "The authors declare", "The authors used",
                          "the first author (anonymized", "the corresponding author (anonymized"]
              if k in full]
chk("no_template_markers", not bad_absent, bad_absent)

d.close()
passed = sum(1 for c in checks if c["ok"])
result = {
    "timestamp": __import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "checks_total": len(checks), "checks_passed": passed, "checks_failed": len(checks) - passed,
    "docx_sha256": sha256(DOCX), "pdf_sha256": sha256(PDF),
    "source_sha256_disk": sha256(SRC),
    "source_sha256_lf": hashlib.sha256(raw.encode("utf-8")).hexdigest(),
    "checks": checks,
}
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
for c in checks:
    if not c["ok"]:
        print("FAIL", c["name"], c["detail"])
print(json.dumps({k: v for k, v in result.items() if k != "checks"}, ensure_ascii=False, indent=2))

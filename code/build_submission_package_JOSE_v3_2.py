# -*- coding: utf-8 -*-
"""Assemble the JOSE v3.2 submission package (R-03, rejection-handling lane, sole-author v3.2).

Inputs (read-only):
  论文流水线/阶段3-Eurostat作业环境/Manuscript_en_v3.2_JOSE.md
  论文流水线/阶段3-Eurostat作业环境/Additional_file_1_JOSE_v3.2.md
  论文流水线/阶段3-Eurostat作业环境/STROBE_checklist_v3.2_JOSE.md
  论文流水线/阶段3-Eurostat作业环境/Title_Page_JOSE_v3.2_2026-12-31.docx
  论文流水线/阶段3-Eurostat作业环境/Cover_Letter_JOSE_v3.2_2026-12-31.docx
  论文流水线/阶段3-Eurostat作业环境/figures/Figure1..5.tif (+ .png backup)

Outputs:
  论文流水线/阶段3-Eurostat作业环境/投稿包_JOSE_v3.2/
      Manuscript_en_v3.2_JOSE.docx
      Additional_file_1_JOSE_v3.2.docx
      STROBE_checklist_v3.2_JOSE.docx
      Title_Page_JOSE_v3.2_2026-12-31.docx
      Cover_Letter_JOSE_v3.2_2026-12-31.docx
      Figures/Figure1..5.tif (+ .png)
      UPLOAD_MANIFEST.json
  _src/round010_wrkenv/pkg_JOSE_v3_2_pdf/*.pdf (Word-rendered verification copies)
  _src/round010_wrkenv/build_submission_package_JOSE_v3_2_meta.json
"""
import hashlib
import json
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_gate_a_proof_jose_v3_2 as P  # noqa: E402
from docx import Document  # noqa: E402
from docx.enum.section import WD_ORIENT  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402
from docx.shared import Cm, Pt  # noqa: E402
from docx.oxml.ns import qn  # noqa: E402

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat作业环境")
PKG = ROOT / "投稿包_JOSE_v3.2"
FIG_SRC = ROOT / "figures"
PDF_DIR = HERE / "pkg_JOSE_v3_2_pdf"
META = HERE / "build_submission_package_JOSE_v3_2_meta.json"

MS_MD = ROOT / "Manuscript_en_v3.2_JOSE.md"
ADD_MD = ROOT / "Additional_file_1_JOSE_v3.2.md"
STROBE_MD = ROOT / "STROBE_checklist_v3.2_JOSE.md"
TP_DOCX = ROOT / "Title_Page_JOSE_v3.2_2026-12-31.docx"
CL_DOCX = ROOT / "Cover_Letter_JOSE_v3.2_2026-12-31.docx"

OUT_MS = PKG / "Manuscript_en_v3.2_JOSE.docx"
OUT_ADD = PKG / "Additional_file_1_JOSE_v3.2.docx"
OUT_STROBE = PKG / "STROBE_checklist_v3.2_JOSE.docx"
OUT_TP = PKG / "Title_Page_JOSE_v3.2_2026-12-31.docx"
OUT_CL = PKG / "Cover_Letter_JOSE_v3.2_2026-12-31.docx"
OUT_MANIFEST = PKG / "UPLOAD_MANIFEST.json"

MS_SHA = "a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95"
MS_SHA_LF = "a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95"
ADD_SHA = "34cbcf3bb76e76d92fdd82dc91901a32e9036a7a1124986d7811619ed310bc02"
STROBE_SHA = "f56c49c8bfb9311541534ee09797d6a5bb16dc5994e32778b40a7668b40285a7"
TP_SHA = "ca5a3a106d744d128a859db847987341ed3627226de76c3b3771d5c276033c41"
CL_SHA = "2281301b88b2ef649a1309c9b5ff252bdac1eedfef7e4f45cd99531131319db8"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_blocks_generic(lines):
    blocks = []
    i, n = 0, len(lines)
    while i < n:
        s = lines[i].strip()
        if not s or s == "---":
            i += 1
            continue
        if s.startswith("> "):
            blocks.append(("note", s[2:].strip()))
            i += 1
            continue
        if s.startswith("|"):
            tbl = []
            while i < n and lines[i].strip().startswith("|"):
                tbl.append(lines[i].strip())
                i += 1
            blocks.append(("table", tbl))
            continue
        if s.startswith("#### "):
            blocks.append(("h3", s[5:].strip()))
            i += 1
            continue
        if s.startswith("### "):
            blocks.append(("h2", s[4:].strip()))
            i += 1
            continue
        if s.startswith("## "):
            blocks.append(("h1", s[3:].strip()))
            i += 1
            continue
        if s.startswith("# "):
            blocks.append(("title", s[2:].strip()))
            i += 1
            continue
        if s.startswith("- "):
            blocks.append(("bullet", s[2:].strip()))
            i += 1
            continue
        if re.match(r"^\d+\.\s", s):
            blocks.append(("numitem", s))
            i += 1
            continue
        para_lines = [s]
        i += 1
        while i < n:
            ns = lines[i].strip()
            if (not ns or ns == "---" or ns.startswith("|") or ns.startswith("#")
                    or ns.startswith("- ") or ns.startswith("> ")
                    or re.match(r"^\d+\.\s", ns)):
                break
            para_lines.append(ns)
            i += 1
        blocks.append(("p", " ".join(para_lines)))
    return blocks


def normalize_table(tbl):
    """Make every row of a markdown pipe table have exactly the header column count."""
    ncol = len(P.split_row(tbl[0]))
    out = []
    for idx, ln in enumerate(tbl):
        cells = P.split_row(ln)
        if idx == 1 and all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            cells = cells[:ncol] + ["---"] * max(0, ncol - len(cells))
        else:
            cells = cells[:ncol] + [""] * max(0, ncol - len(cells))
        out.append("| " + " | ".join(cells) + " |")
    return out


def table_pt_for(ncol):
    if ncol <= 3:
        return 8.5
    if ncol == 4:
        return 8.0
    if ncol == 5:
        return 7.8
    if ncol == 6:
        return 7.6
    if ncol == 7:
        return 7.3
    if ncol <= 10:
        return 6.8
    if ncol <= 13:
        return 6.2
    return 5.6


def build_supp_doc(src_md: Path, out_docx: Path, title: str, subject: str):
    lines = src_md.read_text(encoding="utf-8").splitlines()
    blocks = parse_blocks_generic(lines)
    doc = Document()
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width = Cm(29.7)
    sec.page_height = Cm(21.0)
    sec.top_margin = sec.bottom_margin = Cm(2.0)
    sec.left_margin = sec.right_margin = Cm(2.2)
    sec.header_distance = Cm(1.0)
    sec.footer_distance = Cm(1.0)
    P.add_page_number_footer(sec)
    style = doc.styles["Normal"]
    style.font.name = P.FONT
    style.font.size = Pt(10)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), P.FONT)

    counts = {}
    n_tables = 0
    for kind, val in blocks:
        counts[kind] = counts.get(kind, 0) + 1
        if kind == "title":
            P.paragraph(doc, val, size=15, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
                        before=0, after=10, line=1.15, keep_next=True)
        elif kind == "h1":
            P.paragraph(doc, val, size=12.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
                        before=10, after=4, line=1.15, keep_next=True)
        elif kind == "h2":
            P.paragraph(doc, val, size=11, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
                        before=8, after=3, line=1.15, keep_next=True)
        elif kind == "h3":
            P.paragraph(doc, val, size=10, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
                        before=6, after=2, line=1.15, keep_next=True)
        elif kind == "note":
            P.paragraph(doc, val, size=9, before=0, after=4, line=1.15,
                        align=WD_ALIGN_PARAGRAPH.LEFT, keep_together=True)
        elif kind == "bullet":
            P.paragraph(doc, val, size=9, before=0, after=1, line=1.15,
                        align=WD_ALIGN_PARAGRAPH.LEFT, left_indent=0.5, hanging=0.3)
        elif kind == "numitem":
            P.paragraph(doc, val, size=9, before=0, after=1, line=1.15,
                        align=WD_ALIGN_PARAGRAPH.LEFT, left_indent=0.5, hanging=0.5)
        elif kind == "table":
            tbl = normalize_table(val)
            ncol = len(P.split_row(tbl[0]))
            t = P.add_table(doc, tbl, table_pt=table_pt_for(ncol), total_cm=25.3)
            if len(t.rows) <= 10:
                # keep short tables (and their heading) together on one page
                for ri, row in enumerate(t.rows):
                    keep = ri < len(t.rows) - 1
                    for cell in row.cells:
                        for p in cell.paragraphs:
                            p.paragraph_format.keep_with_next = keep
            P.paragraph(doc, "", size=3, before=0, after=0, line=1.0)
            n_tables += 1
        elif kind == "p":
            P.paragraph(doc, val, size=9.5, before=0, after=3, line=1.15,
                        align=WD_ALIGN_PARAGRAPH.LEFT)
        else:
            raise ValueError(f"unexpected block type {kind}")

    doc.core_properties.title = title
    doc.core_properties.author = ""
    doc.core_properties.last_modified_by = ""
    doc.core_properties.subject = subject
    doc.core_properties.comments = ""
    doc.core_properties.keywords = ""
    doc.core_properties.category = ""
    doc.save(str(out_docx))
    return {"counts": counts, "tables": n_tables, "blocks": len(blocks)}


def main():
    for p in (MS_MD, ADD_MD, STROBE_MD, TP_DOCX, CL_DOCX):
        assert p.exists(), p
    src_hashes_before = {
        "ms": sha256(MS_MD), "add": sha256(ADD_MD), "strobe": sha256(STROBE_MD),
        "tp": sha256(TP_DOCX), "cl": sha256(CL_DOCX),
    }
    # manuscript LF sha check plus frozen source hashes
    ms_lf = hashlib.sha256(MS_MD.read_text(encoding="utf-8").encode("utf-8")).hexdigest()
    assert ms_lf == MS_SHA_LF, f"manuscript LF sha mismatch: {ms_lf}"
    assert sha256(MS_MD) == MS_SHA, "manuscript on-disk sha mismatch"
    assert sha256(ADD_MD) == ADD_SHA, "additional file sha mismatch"
    assert sha256(STROBE_MD) == STROBE_SHA, "STROBE sha mismatch"
    assert sha256(TP_DOCX) == TP_SHA, "title page sha mismatch"
    assert sha256(CL_DOCX) == CL_SHA, "cover letter sha mismatch"

    if PKG.exists():
        shutil.rmtree(PKG)
    (PKG / "Figures").mkdir(parents=True)
    PDF_DIR.mkdir(parents=True, exist_ok=True)

    # 1) Manuscript DOCX through the same builder as the Gate A proof (line numbers, tables, OMML)
    counts = P.build(MS_MD, OUT_MS)
    d = Document(str(OUT_MS))
    d.core_properties.title = "Manuscript - JOSE Research Article v3.2 (double-anonymized)"
    d.core_properties.author = ""
    d.core_properties.last_modified_by = ""
    d.core_properties.subject = "International Journal of Occupational Safety and Ergonomics submission"
    d.core_properties.comments = ""
    d.core_properties.keywords = ""
    d.core_properties.category = ""
    d.save(str(OUT_MS))
    ms_pdf = PDF_DIR / "Manuscript_en_v3.2_JOSE.pdf"
    ms_pdf_info = P.convert_to_pdf(OUT_MS, ms_pdf)

    # 2) Additional file 1 DOCX (landscape, all 77 tables)
    add_info = build_supp_doc(
        ADD_MD, OUT_ADD,
        "Additional file 1 - Supplementary Tables S1 to S25 (JOSE v3.2)",
        "International Journal of Occupational Safety and Ergonomics submission")
    add_pdf = PDF_DIR / "Additional_file_1_JOSE_v3.2.pdf"
    add_pdf_info = P.convert_to_pdf(OUT_ADD, add_pdf)

    # 3) STROBE checklist DOCX (landscape)
    strobe_info = build_supp_doc(
        STROBE_MD, OUT_STROBE,
        "STROBE checklist - Manuscript_en_v3.2_JOSE (JOSE submission)",
        "International Journal of Occupational Safety and Ergonomics submission")
    strobe_pdf = PDF_DIR / "STROBE_checklist_v3.2_JOSE.pdf"
    strobe_pdf_info = P.convert_to_pdf(OUT_STROBE, strobe_pdf)

    # 4) Title page + cover letter (copied byte-identically from the verified DOCX files)
    shutil.copy2(TP_DOCX, OUT_TP)
    shutil.copy2(CL_DOCX, OUT_CL)

    # 5) Figures: 600 dpi TIFF (manifest items) plus PNG backups
    for i in range(1, 6):
        shutil.copy2(FIG_SRC / f"Figure{i}.tif", PKG / "Figures" / f"Figure{i}.tif")
        shutil.copy2(FIG_SRC / f"Figure{i}.png", PKG / "Figures" / f"Figure{i}.png")

    # 6) Manifest
    items = [
        {"order": 1, "item": "Cover Letter", "file": "Cover_Letter_JOSE_v3.2_2026-12-31.docx",
         "type": "DOCX", "anonymized": False},
        {"order": 2, "item": "Title Page", "file": "Title_Page_JOSE_v3.2_2026-12-31.docx",
         "type": "DOCX", "anonymized": False},
        {"order": 3, "item": "Manuscript (double-anonymized, continuous line numbers)",
         "file": "Manuscript_en_v3.2_JOSE.docx", "type": "DOCX", "anonymized": True},
        {"order": 4, "item": "Additional file 1 (Supplementary Tables S1-S25, Sections S1-S3)",
         "file": "Additional_file_1_JOSE_v3.2.docx", "type": "DOCX", "anonymized": True},
        {"order": 5, "item": "STROBE checklist (34 sub-items, Report 33/33)",
         "file": "STROBE_checklist_v3.2_JOSE.docx", "type": "DOCX", "anonymized": True},
    ]
    for i in range(1, 6):
        items.append({"order": 5 + i, "item": f"Figure {i}", "file": f"Figures/Figure{i}.tif",
                      "type": "TIFF 600 dpi", "anonymized": True})
    for it in items:
        fp = PKG / it["file"]
        it["sha256"] = sha256(fp)
        it["bytes"] = fp.stat().st_size

    manifest = {
        "journal": "International Journal of Occupational Safety and Ergonomics (JOSE)",
        "publisher": "Taylor & Francis",
        "issn": "1080-3548",
        "eissn": "2376-9130",
        "article_type": "Research Article",
        "review_model": "double-anonymized",
        "submission_system": "ScholarOne https://mc.manuscriptcentral.com/tose",
        "guide_url": "https://rp.tandfonline.com/submission/create?journalCode=tose",
        "manuscript_version": "v3.2",
        "date": "2026-12-31",
        "source_manuscript": "Manuscript_en_v3.2_JOSE.md",
        "source_manuscript_lf_sha256": MS_SHA_LF,
        "upload_items": items,
        "figure_backups_png": [f"Figures/Figure{i}.png" for i in range(1, 6)],
        "notes": [
            "Manuscript DOCX built from Manuscript_en_v3.2_JOSE.md with continuous line numbers, 6 tables, 5 figure legends and 2 OMML display equations; double-anonymized; sole-author statements (v3.2).",
            "Additional file 1 DOCX built from Additional_file_1_JOSE_v3.2.md (Supplementary Tables S1-S25, Sections S1-S3, 10 machine-readable CSV listed by SHA-256).",
            "STROBE checklist DOCX built from STROBE_checklist_v3.2_JOSE.md; 33 of 33 applicable sub-items Reported, 33/34 = 97.1 percent of all sub-items.",
            "Figures are 600 dpi RGB TIFF; PNG backups in Figures/ are not separate upload items.",
            "Anonymized DOCX files carry empty core-property author fields; Title Page and Cover Letter carry author details by design.",
        ],
    }
    OUT_MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # source hashes unchanged
    src_hashes_after = {
        "ms": sha256(MS_MD), "add": sha256(ADD_MD), "strobe": sha256(STROBE_MD),
        "tp": sha256(TP_DOCX), "cl": sha256(CL_DOCX),
    }
    assert src_hashes_before == src_hashes_after, "source changed during build"

    meta = {
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "package_dir": str(PKG),
        "manifest": str(OUT_MANIFEST),
        "manifest_sha256": sha256(OUT_MANIFEST),
        "sources": {
            "Manuscript_en_v3.2_JOSE.md": {"bytes": MS_MD.stat().st_size, "sha256": src_hashes_before["ms"],
                                          "lf_sha256": ms_lf},
            "Additional_file_1_JOSE_v3.2.md": {"bytes": ADD_MD.stat().st_size,
                                               "sha256": src_hashes_before["add"]},
            "STROBE_checklist_v3.2_JOSE.md": {"bytes": STROBE_MD.stat().st_size,
                                              "sha256": src_hashes_before["strobe"]},
            "Title_Page_JOSE_v3.2_2026-12-31.docx": {"bytes": TP_DOCX.stat().st_size,
                                                     "sha256": src_hashes_before["tp"]},
            "Cover_Letter_JOSE_v3.2_2026-12-31.docx": {"bytes": CL_DOCX.stat().st_size,
                                                      "sha256": src_hashes_before["cl"]},
        },
        "docs": {
            "manuscript": {"path": str(OUT_MS), "bytes": OUT_MS.stat().st_size, "sha256": sha256(OUT_MS),
                           "pages": ms_pdf_info["pages"], "words": ms_pdf_info["words"],
                           "counts": counts, "pdf_pages": ms_pdf_info["pages"]},
            "additional_file_1": {"path": str(OUT_ADD), "bytes": OUT_ADD.stat().st_size,
                                  "sha256": sha256(OUT_ADD), "pages": add_pdf_info["pages"],
                                  "words": add_pdf_info["words"],
                                  "table_blocks": add_info["tables"], "blocks": add_info["blocks"]},
            "strobe": {"path": str(OUT_STROBE), "bytes": OUT_STROBE.stat().st_size,
                       "sha256": sha256(OUT_STROBE), "pages": strobe_pdf_info["pages"],
                       "words": strobe_pdf_info["words"],
                       "table_blocks": strobe_info["tables"], "blocks": strobe_info["blocks"]},
            "title_page": {"path": str(OUT_TP), "bytes": OUT_TP.stat().st_size, "sha256": sha256(OUT_TP)},
            "cover_letter": {"path": str(OUT_CL), "bytes": OUT_CL.stat().st_size, "sha256": sha256(OUT_CL)},
        },
        "pdfs": {"manuscript": str(ms_pdf), "additional_file_1": str(add_pdf), "strobe": str(strobe_pdf)},
        "upload_items": items,
        "source_hashes_unchanged": True,
    }
    META.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: meta[k] for k in ("generated", "package_dir", "docs", "upload_items")},
                     ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

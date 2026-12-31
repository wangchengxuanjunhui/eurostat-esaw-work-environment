# -*- coding: utf-8 -*-
"""Build JOSE v3.2 (sole-author) Title Page and Cover Letter DOCX (+ verification PDFs)
from the Markdown sources, with static content checks and hashes (2026-12-31).

Sources (read-only):
  论文流水线/阶段3-Eurostat作业环境/Title_Page_JOSE_v3.2_2026-12-31.md
  论文流水线/阶段3-Eurostat作业环境/Cover_Letter_JOSE_v3.2_2026-12-31.md
Outputs:
  论文流水线/阶段3-Eurostat作业环境/Title_Page_JOSE_v3.2_2026-12-31.docx
  论文流水线/阶段3-Eurostat作业环境/Cover_Letter_JOSE_v3.2_2026-12-31.docx
  _src/round010_wrkenv/retreat_r03/titlepage_coverletter_JOSE_v3.2_meta.json
"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = Path(__file__).resolve().parent
DESKTOP_SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round010_wrkenv")
sys.path.insert(0, str(DESKTOP_SRC))
import build_gate_a_proof_jose_v3_1 as P  # noqa: E402
from docx import Document  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402
from docx.shared import Cm, Pt  # noqa: E402
from docx.oxml.ns import qn  # noqa: E402
from docx.oxml import OxmlElement  # noqa: E402

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat作业环境")
TP_MD = ROOT / "Title_Page_JOSE_v3.2_2026-12-31.md"
CL_MD = ROOT / "Cover_Letter_JOSE_v3.2_2026-12-31.md"
TP_DOCX = ROOT / "Title_Page_JOSE_v3.2_2026-12-31.docx"
CL_DOCX = ROOT / "Cover_Letter_JOSE_v3.2_2026-12-31.docx"
TP_PDF = HERE / "Title_Page_JOSE_v3.2_2026-12-31_check.pdf"
CL_PDF = HERE / "Cover_Letter_JOSE_v3.2_2026-12-31_check.pdf"
MS = ROOT / "Manuscript_en_v3.2_JOSE.md"
MS_SHA = "a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95"
OUT = HERE / "titlepage_coverletter_JOSE_v3.2_meta.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def add_footer(section):
    footer = section.footer
    p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p.add_run("Page ")
    P.set_run_font(r1, size=9)
    for instr in ("PAGE", "NUMPAGES"):
        fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
        it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = f" {instr} "
        fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
        r = p.add_run(); P.set_run_font(r, size=9)
        r._r.append(fld1); r._r.append(it); r._r.append(fld2)
        if instr == "PAGE":
            rmid = p.add_run(" of "); P.set_run_font(rmid, size=9)


def build_doc(src: Path, dst: Path, title: str, subject: str):
    lines = src.read_text(encoding="utf-8").splitlines()
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0); sec.page_height = Cm(29.7)
    sec.top_margin = sec.bottom_margin = Cm(2.54)
    sec.left_margin = sec.right_margin = Cm(2.54)
    add_footer(sec)
    style = doc.styles["Normal"]
    style.font.name = P.FONT
    style.font.size = Pt(11.5)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), P.FONT)
    n_para = 0
    for raw in lines:
        s = raw.strip()
        if not s or s == "---":
            continue
        if s.startswith("# "):
            P.paragraph(doc, s[2:].strip(), size=14, bold=True,
                        align=WD_ALIGN_PARAGRAPH.LEFT, before=0, after=12, line=1.15,
                        keep_next=True)
        else:
            P.paragraph(doc, s, size=11.5, align=WD_ALIGN_PARAGRAPH.LEFT,
                        before=0, after=8, line=1.25, keep_together=True)
        n_para += 1
    doc.core_properties.title = title
    doc.core_properties.author = "Chengxuan Wang (sole author and corresponding author)"
    doc.core_properties.subject = subject
    doc.core_properties.comments = ""
    doc.save(str(dst))
    return {"paragraphs": n_para}


def convert_pdf(src: Path, dst: Path):
    import win32com.client as win32
    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        doc = word.Documents.Open(str(src), ReadOnly=True, AddToRecentFiles=False)
        doc.ExportAsFixedFormat(str(dst), 17)
        pages = doc.ComputeStatistics(2)
        words = doc.ComputeStatistics(0)
        doc.Close(False)
    finally:
        word.Quit()
    return {"pages": int(pages), "words": int(words)}


def docx_text(path: Path) -> str:
    d = Document(str(path))
    return "\n".join(p.text for p in d.paragraphs if p.text.strip())


def md_plain_lines(path: Path):
    out = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s == "---":
            continue
        if s.startswith("# "):
            out.append(s[2:].strip())
        else:
            out.append(s.replace("**", ""))
    return out


def main():
    ms_text = MS.read_text(encoding="utf-8")
    assert hashlib.sha256(ms_text.encode("utf-8")).hexdigest() == MS_SHA, "manuscript sha changed"
    tp_sha_before, cl_sha_before = sha256(TP_MD), sha256(CL_MD)

    build_doc(TP_MD, TP_DOCX, "Title Page - JOSE Research Article v3.2",
              "International Journal of Occupational Safety and Ergonomics submission (sole author)")
    build_doc(CL_MD, CL_DOCX, "Cover Letter - JOSE Research Article v3.2",
              "International Journal of Occupational Safety and Ergonomics submission (sole author)")
    tp_pdf = convert_pdf(TP_DOCX, TP_PDF)
    cl_pdf = convert_pdf(CL_DOCX, CL_PDF)

    checks = []
    def ck(name, cond, detail=""):
        checks.append({"name": name, "ok": bool(cond), "detail": str(detail)})

    tp_md = TP_MD.read_text(encoding="utf-8")
    cl_md = CL_MD.read_text(encoding="utf-8")
    tp_dx = docx_text(TP_DOCX)
    cl_dx = docx_text(CL_DOCX)
    ms_title = "Working-environment composition of non-fatal and fatal occupational accidents in 29 European countries with valid data, 2014–2024: a cross-country measurement audit"

    # --- Title Page (sole author) ---
    for label, text in (("md", tp_md), ("docx", tp_dx)):
        ck(f"tp_{label}_title", ms_title in text)
        ck(f"tp_{label}_research_article", "Research Article" in text)
        ck(f"tp_{label}_sole_author", "Chengxuan Wang (sole author and corresponding author)" in text)
        ck(f"tp_{label}_corresponding_line", "**Corresponding author:** Chengxuan Wang" in text or "Corresponding author: Chengxuan Wang" in text)
        ck(f"tp_{label}_orcid", "0009-0002-9609-2968" in text)
        ck(f"tp_{label}_email", "16263597@cumt.edu.cn" in text)
        ck(f"tp_{label}_affiliation", "School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China" in text)
        ck(f"tp_{label}_repo", "https://github.com/wangchengxuanjunhui/eurostat-esaw-work-environment" in text)
        ck(f"tp_{label}_strobe", "STROBE" in text)
        ck(f"tp_{label}_wordcounts", "7,990" in text and "199" in text and "6 tables" in text and "5 figures" in text and "25 references" in text)
        ck(f"tp_{label}_selfcites_note", "4 articles published in the International Journal of Occupational Safety and Ergonomics" in text)
        ck(f"tp_{label}_running_head", "WORKING ENVIRONMENT IN EUROPEAN ACCIDENTS" in text)
        ck(f"tp_{label}_single_decl", "The author declares no competing interests." in text)
        ck(f"tp_{label}_credit_sole", "the sole author" in text)
        ck(f"tp_{label}_ai_singular", "the author used" in text and "the author reviewed" in text and "takes full responsibility" in text)
        ck(f"tp_{label}_submission_declaration", "260298881" in text and text.count("260298881") == 1)
        ck(f"tp_{label}_accessed_31", "accessed 31 December 2026" in text)
        ck(f"tp_{label}_no_yang", "Weihua" not in text and "Yang" not in text and "0000-0002-2849-2786" not in text)
        ck(f"tp_{label}_no_first_or_second", "first author" not in text.lower() and "second author" not in text.lower() and "第二作者" not in text)
        ck(f"tp_{label}_no_plural", "the authors" not in text.lower() and "both authors" not in text.lower())
        ck(f"tp_{label}_no_supervision", "Supervision" not in text)
        ck(f"tp_{label}_no_on_behalf", "on behalf of" not in text.lower())
        ck(f"tp_{label}_no_old_journal", "Safety Science" not in text)

    # --- Cover Letter (sole author) ---
    for label, text in (("md", cl_md), ("docx", cl_dx)):
        ck(f"cl_{label}_date", "31 December 2026" in text)
        ck(f"cl_{label}_journal", "International Journal of Occupational Safety and Ergonomics (JOSE)" in text)
        ck(f"cl_{label}_title", ms_title in text)
        ck(f"cl_{label}_research_article", "Research Article" in text)
        ck(f"cl_{label}_scope_quote_1", '"Accidents" and "Health & Safety at Work"' in text)
        ck(f"cl_{label}_scope_quote_2", "showing how the same problems are studied and solved in different parts of the world and how the same methods can produce different results" in text)
        ck(f"cl_{label}_prior_disclosure", "SAFETY-D-26-05713" in text and text.count("SAFETY-D-26-05713") == 1)
        ck(f"cl_{label}_not_elsewhere", "not under consideration by any other journal" in text)
        ck(f"cl_{label}_withdrawal_disclosure", "260298881" in text and text.count("260298881") == 1 and "withdrawn to correct the author list" in text)
        ck(f"cl_{label}_selfcites_4names", all(n in text for n in ["Ronconi", "Olcay", "Izci", "Goyal"]))
        ck(f"cl_{label}_key_numbers", all(k in text for k in ["39.07%", "19.35%", "13.21%", "9.81%", "29.63%", "22.50%", "17.72%", "15.50", "10.40", "19.33", "65.00%", "28.48%", "37.23", "29.56", "40.92", "2.63", "4.80", "0.045", "0.228", "0.035", "0.625"]))
        ck(f"cl_{label}_wordcounts", "7,990" in text and "199" in text and "7 keywords" in text and "6 tables" in text and "5 figures" in text and "25 references" in text)
        ck(f"cl_{label}_repo", "https://github.com/wangchengxuanjunhui/eurostat-esaw-work-environment" in text and "accessed 31 December 2026" in text)
        ck(f"cl_{label}_signature", "Chengxuan Wang (sole author and corresponding author)" in text)
        ck(f"cl_{label}_single_voice", "I submit the above manuscript" in text and "the author declares no competing interests" in text)
        ck(f"cl_{label}_ai_singular", "The author reviewed and verified the content and takes full responsibility for it." in text)
        ck(f"cl_{label}_no_yang", "Weihua" not in text and "Yang" not in text and "0000-0002-2849-2786" not in text)
        ck(f"cl_{label}_no_first_or_second", "first author" not in text.lower() and "second author" not in text.lower() and "第二作者" not in text)
        ck(f"cl_{label}_no_plural", "the authors" not in text.lower() and "both authors" not in text.lower())
        ck(f"cl_{label}_no_supervision", "Supervision" not in text)
        ck(f"cl_{label}_no_on_behalf", "on behalf of" not in text.lower())

    # Every markdown line survives conversion into the DOCX paragraph stream
    for label, md_path, dx_text in (("tp", TP_MD, tp_dx), ("cl", CL_MD, cl_dx)):
        missing = [s for s in md_plain_lines(md_path) if s not in dx_text]
        ck(f"{label}_all_md_lines_in_docx", len(missing) == 0, f"missing={len(missing)}: {missing[:2]}")

    # numeric tokens in the cover letter that also occur in the manuscript (allow list for factual claims)
    ms_norm = ms_text.replace("−", "-")
    cl_norm = cl_md.replace("−", "-")
    cl_scan = cl_norm
    for pat in [r"https?://\S+", r"[\w.]+@[\w.]+", r"ORCID[^\n]*", r"SAFETY-D-26-05713", r"260298881", r"221116"]:
        cl_scan = re.sub(pat, " ", cl_scan)
    cl_nums = sorted(set(re.findall(r"\d[\d,]*(?:\.\d+)?%?", cl_scan)))
    allowed_absent = {"31", "2026", "0009", "0002", "9609", "2968", "16263597",
                      "7,990", "199", "1", "2", "3", "4", "5", "6", "7", "20", "25", "95", "2,000",
                      "1,404", "1,118", "29", "15", "17", "20261224", "250"}
    absent = [n for n in cl_nums if n not in ms_norm and n not in allowed_absent
              and n.rstrip("%") not in ms_norm and n.replace(",", "") not in ms_norm]
    ck("cl_numbers_traceable_to_manuscript", len(absent) == 0, absent)

    ck("tp_source_sha_unchanged", sha256(TP_MD) == tp_sha_before, tp_sha_before[:16])
    ck("cl_source_sha_unchanged", sha256(CL_MD) == cl_sha_before, cl_sha_before[:16])
    ck("ms_sha_unchanged", hashlib.sha256(MS.read_text(encoding="utf-8").encode("utf-8")).hexdigest() == MS_SHA)

    failed = [c for c in checks if not c["ok"]]
    meta = {
        "title_page_md": {"path": str(TP_MD), "bytes": TP_MD.stat().st_size,
                          "lines": len(tp_md.splitlines()), "sha256": sha256(TP_MD)},
        "cover_letter_md": {"path": str(CL_MD), "bytes": CL_MD.stat().st_size,
                            "lines": len(cl_md.splitlines()), "sha256": sha256(CL_MD)},
        "title_page_docx": {"path": str(TP_DOCX), "bytes": TP_DOCX.stat().st_size,
                            "sha256": sha256(TP_DOCX), "paragraphs": len([x for x in tp_dx.splitlines() if x.strip()])},
        "cover_letter_docx": {"path": str(CL_DOCX), "bytes": CL_DOCX.stat().st_size,
                              "sha256": sha256(CL_DOCX), "paragraphs": len([x for x in cl_dx.splitlines() if x.strip()])},
        "title_page_pdf": {"path": str(TP_PDF), "pages": tp_pdf["pages"], "words": tp_pdf["words"],
                           "bytes": TP_PDF.stat().st_size, "sha256": sha256(TP_PDF)},
        "cover_letter_pdf": {"path": str(CL_PDF), "pages": cl_pdf["pages"], "words": cl_pdf["words"],
                             "bytes": CL_PDF.stat().st_size, "sha256": sha256(CL_PDF)},
        "manuscript_sha256": MS_SHA,
        "checks_total": len(checks), "checks_failed": len(failed), "failed": failed,
        "checks": checks,
    }
    OUT.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: meta[k] for k in ("title_page_md", "cover_letter_md", "title_page_docx",
                                            "cover_letter_docx", "title_page_pdf", "cover_letter_pdf",
                                            "checks_total", "checks_failed", "failed")},
                     ensure_ascii=False, indent=2))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())

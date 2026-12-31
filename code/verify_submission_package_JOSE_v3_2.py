# -*- coding: utf-8 -*-
"""Independent verification of the JOSE v3.2 (sole-author) submission package (R-03)."""
import hashlib
import json
import re
import sys
import zipfile
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = Path(__file__).resolve().parent
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat作业环境")
PKG = ROOT / "投稿包_JOSE_v3.2"
PDF_DIR = HERE / "pkg_JOSE_v3_2_pdf"
OUT = HERE / "verify_submission_package_JOSE_v3_2_result.json"
META = HERE / "build_submission_package_JOSE_v3_2_meta.json"

from docx import Document  # noqa: E402
from PIL import Image  # noqa: E402
import pymupdf  # noqa: E402

checks = []


def ck(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)[:500]})


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def docx_text(path: Path) -> str:
    d = Document(str(path))
    parts = [p.text for p in d.paragraphs]
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                parts.append(c.text)
    return "\n".join(parts)


def docx_xml_all(path: Path) -> str:
    with zipfile.ZipFile(path) as z:
        return "\n".join(z.read(n).decode("utf-8", "ignore") for n in z.namelist()
                         if n.endswith(".xml"))


def main():
    manifest = json.loads((PKG / "UPLOAD_MANIFEST.json").read_text(encoding="utf-8"))
    meta = json.loads(META.read_text(encoding="utf-8"))
    items = manifest["upload_items"]

    # --- 1. manifest & files ---
    ck("manifest_items_10", len(items) == 10, len(items))
    ck("manifest_total_sha_ok", all(i["sha256"] == sha256(PKG / i["file"]) for i in items),
       [(i["file"], i["sha256"] == sha256(PKG / i["file"])) for i in items])
    ck("manifest_bytes_ok", all(i["bytes"] == (PKG / i["file"]).stat().st_size for i in items))
    ck("manifest_date", manifest["date"] == "2026-12-31")
    ck("manifest_version_v3_2", manifest["manuscript_version"] == "v3.2")
    ck("manifest_source_v3_2", manifest["source_manuscript"] == "Manuscript_en_v3.2_JOSE.md")
    ck("manifest_journal_issn", "1080-3548" in manifest["issn"] and "2376-9130" in manifest["eissn"])
    ck("manifest_ms_lf_sha", manifest["source_manuscript_lf_sha256"] ==
       "a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95")
    ck("manifest_sha_matches_meta", sha256(PKG / "UPLOAD_MANIFEST.json") == meta["manifest_sha256"])
    backups = [PKG / "Figures" / f"Figure{i}.png" for i in range(1, 6)]
    ck("png_backups_5", all(p.exists() for p in backups))

    # --- 2. source hashes unchanged ---
    ck("src_ms_sha", sha256(ROOT / "Manuscript_en_v3.2_JOSE.md") ==
       "a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95")
    ck("src_add_sha", sha256(ROOT / "Additional_file_1_JOSE_v3.2.md") ==
       "34cbcf3bb76e76d92fdd82dc91901a32e9036a7a1124986d7811619ed310bc02")
    ck("src_strobe_sha", sha256(ROOT / "STROBE_checklist_v3.2_JOSE.md") ==
       "f56c49c8bfb9311541534ee09797d6a5bb16dc5994e32778b40a7668b40285a7")
    ck("src_tp_sha", sha256(ROOT / "Title_Page_JOSE_v3.2_2026-12-31.docx") ==
       "ca5a3a106d744d128a859db847987341ed3627226de76c3b3771d5c276033c41")
    ck("src_cl_sha", sha256(ROOT / "Cover_Letter_JOSE_v3.2_2026-12-31.docx") ==
       "2281301b88b2ef649a1309c9b5ff252bdac1eedfef7e4f45cd99531131319db8")
    ck("tp_copy_identical", sha256(PKG / "Title_Page_JOSE_v3.2_2026-12-31.docx") ==
       sha256(ROOT / "Title_Page_JOSE_v3.2_2026-12-31.docx"))
    ck("cl_copy_identical", sha256(PKG / "Cover_Letter_JOSE_v3.2_2026-12-31.docx") ==
       sha256(ROOT / "Cover_Letter_JOSE_v3.2_2026-12-31.docx"))

    # --- 3. DOCX hygiene (all 5) ---
    docx_names = ["Manuscript_en_v3.2_JOSE.docx", "Additional_file_1_JOSE_v3.2.docx",
                  "STROBE_checklist_v3.2_JOSE.docx", "Title_Page_JOSE_v3.2_2026-12-31.docx",
                  "Cover_Letter_JOSE_v3.2_2026-12-31.docx"]
    for nm in docx_names:
        p = PKG / nm
        with zipfile.ZipFile(p) as z:
            names = z.namelist()
            docxml = z.read("word/document.xml").decode("utf-8", "ignore")
        ck(f"hygiene_{nm}_no_comments", not any("comments" in n for n in names))
        ck(f"hygiene_{nm}_no_tracked", "<w:ins " not in docxml and "<w:del " not in docxml)
        ck(f"hygiene_{nm}_no_altchunk", "altChunk" not in docxml)
        ck(f"hygiene_{nm}_no_todo", all(k not in docxml for k in ("TODO", "TBD", "PLACEHOLDER")))

    # --- 4. anonymization of the three anonymized docs ---
    id_tokens = ["Chengxuan", "Weihua", "cumt.edu.cn", "16263597", "0009-0002-9609-2968",
                 "0000-0002-2849-2786", "wangchengxuanjunhui", "github.com",
                 "School of Safety Engineering", "China University of Mining"]
    for nm in ("Manuscript_en_v3.2_JOSE.docx", "Additional_file_1_JOSE_v3.2.docx",
               "STROBE_checklist_v3.2_JOSE.docx"):
        p = PKG / nm
        xml_all = docx_xml_all(p)
        hits = {t: xml_all.count(t) for t in id_tokens if t in xml_all}
        ck(f"anon_{nm}_identity_zero", len(hits) == 0, hits)
        d = Document(str(p))
        ck(f"anon_{nm}_author_empty", (d.core_properties.author or "") == ""
           and (d.core_properties.last_modified_by or "") == "",
           f"author={d.core_properties.author!r}")
    # title page / cover letter carry single-author identity by design (v3.2)
    tp_xml = docx_xml_all(PKG / "Title_Page_JOSE_v3.2_2026-12-31.docx")
    cl_xml = docx_xml_all(PKG / "Cover_Letter_JOSE_v3.2_2026-12-31.docx")
    ck("tp_single_identity_present", all(t in tp_xml for t in
                                          ("Chengxuan Wang", "16263597@cumt.edu.cn",
                                           "0009-0002-9609-2968", "sole author")))
    ck("cl_single_identity_present", all(t in cl_xml for t in
                                          ("Chengxuan Wang", "16263597@cumt.edu.cn",
                                           "0009-0002-9609-2968", "sole author")))
    single_absent = ["Weihua", "0000-0002-2849-2786", "first author", "the authors",
                     "Supervision", "on behalf of", "second author"]
    tp_hits = {t: tp_xml.count(t) for t in single_absent if t in tp_xml}
    cl_hits = {t: cl_xml.count(t) for t in single_absent if t in cl_xml}
    ck("tp_no_second_author_tokens", len(tp_hits) == 0, tp_hits)
    ck("cl_no_second_author_tokens", len(cl_hits) == 0, cl_hits)
    tp_text = docx_text(PKG / "Title_Page_JOSE_v3.2_2026-12-31.docx")
    cl_text = docx_text(PKG / "Cover_Letter_JOSE_v3.2_2026-12-31.docx")
    ck("tp_wordcounts", all(s in tp_text for s in ("7,990", "199", "6 tables", "5 figures", "25 references")))
    ck("cl_wordcounts", all(s in cl_text for s in ("7,990", "199", "7 keywords", "6 tables", "5 figures", "25 references")))
    ck("tp_single_author_phrase", "sole author and corresponding author" in tp_text)
    ck("cl_single_author_phrase", "Chengxuan Wang as sole author and corresponding author" in cl_text)
    ck("tp_no_weihua_text", "Weihua" not in tp_text and "Weihua" not in cl_text)

    # --- 5. manuscript DOCX content ---
    ms_p = PKG / "Manuscript_en_v3.2_JOSE.docx"
    d = Document(str(ms_p))
    ms_paras = [p.text for p in d.paragraphs if p.text.strip()]
    ms_text = docx_text(ms_p)
    ck("ms_tables_9", len(d.tables) == 9, len(d.tables))
    ck("ms_cells_906", sum(1 for t in d.tables for r in t.rows for c in r.cells if c.text.strip()) == 906,
       sum(1 for t in d.tables for r in t.rows for c in r.cells if c.text.strip()))
    ms_xml = d.element.xml
    ck("ms_omml_12", ms_xml.count("oMath") == 12, ms_xml.count("oMath"))
    ck("ms_linenumbering", "lnNumType" in ms_xml)
    ck("ms_paras_140", len(ms_paras) == 140, len(ms_paras))
    ck("ms_title", "Working-environment composition of non-fatal and fatal occupational accidents in 29 European countries with valid data, 2014–2024: a cross-country measurement audit" in ms_text)
    for k in ["Abstract", "Purpose", "Materials and methods", "Results", "Conclusions",
              "Keywords", "1. Introduction", "2. Materials and methods", "3. Results",
              "4. Discussion", "Implications for occupational safety practice", "Limitations",
              "Declarations", "References", "Tables", "Figure legends",
              "Table 1.", "Table 2.", "Table 3.", "Table 4.", "Table 5.", "Table 6.",
              "Figure 1.", "Figure 2.", "Figure 3.", "Figure 4.", "Figure 5.",
              "199", "STROBE", "hsw_ph3_02",
              "39.07%", "19.35%", "13.21%", "9.81%", "29.63%", "22.50%", "17.72%",
              "15.50", "10.40", "19.33", "65.00%", "28.48%", "37.23", "2.63", "4.80",
              "0.9835", "0.9665", "1,404", "1,118", "3,298", "3,322", "2,824,711"]:
        ck(f"ms_has_{k[:24]}", k in ms_text, k)
    for k in ["TODO", "TBD", "PLACEHOLDER", "\\frac", "**", "`", "$$"]:
        ck(f"ms_absent_{k}", k not in ms_text, k)
    # single-author v3.2 declaration phrases in the manuscript
    ck("ms_v3_2_sole_author_decl", "The author declares no competing interests" in ms_text)
    ck("ms_v3_2_credit_sole", "the sole author (anonymized for review)" in ms_text)
    ck("ms_v3_2_ai_singular", "the author used an AI-based assistant" in ms_text
       and "takes full responsibility" in ms_text)
    for k in ["Weihua", "the authors declare", "first author", "Supervision", "second author"]:
        ck(f"ms_v3_2_absent_{k[:20]}", k not in ms_text, k)

    # identical content with Gate A proof docx of v3.2 (same builder, same source)
    proof = ROOT / "GateA_proof_Manuscript_en_v3.2_JOSE.docx"
    if proof.exists():
        pd = Document(str(proof))
        proof_text = docx_text(proof)
        ck("ms_equals_gateA_v3_2_proof_text", proof_text == ms_text,
           f"len {len(proof_text)} vs {len(ms_text)}")
        ck("ms_equals_gateA_v3_2_proof_tables", len(pd.tables) == len(d.tables))

    # manuscript PDF page count and line numbers
    ms_pdf = PDF_DIR / "Manuscript_en_v3.2_JOSE.pdf"
    pdf = pymupdf.open(str(ms_pdf))
    ck("ms_pdf_31_pages", len(pdf) == 31, len(pdf))
    full = "\n".join(pg.get_text() for pg in pdf)
    line_nums = re.findall(r"^\s*(\d{1,4})\s*$", full, re.M)
    ck("ms_pdf_has_line_numbers", len(line_nums) > 400, len(line_nums))
    pdf.close()

    # --- 6. Additional file DOCX ---
    add_p = PKG / "Additional_file_1_JOSE_v3.2.docx"
    da = Document(str(add_p))
    add_text = docx_text(add_p)
    ck("add_tables_77", len(da.tables) == 77, len(da.tables))
    ck("add_heading_title", "Additional file 1. Supplementary Tables S1 to S25 and Supplementary Sections S1 to S3" in add_text)
    for i in range(1, 26):
        ck(f"add_has_S{i}", f"Table S{i}" in add_text, f"S{i}")
    for k in ["1,404", "1,118", "3,298", "Table_S25_bh_holm_adjustment_2014_2024.csv",
              "codebook", "STROBE", "Manuscript_en_v3.2_JOSE.md",
              "STROBE_checklist_v3.2_JOSE.md"]:
        ck(f"add_has_{k[:24]}", k in add_text, k)
    for k in ["TODO", "PLACEHOLDER", "**", "`"]:
        ck(f"add_absent_{k}", k not in add_text, k)
    ck("add_no_v3_1_pointer", "Manuscript_en_v3.1_JOSE.md" not in add_text
       and "STROBE_checklist_v3.1_JOSE.md" not in add_text)
    add_pdf = PDF_DIR / "Additional_file_1_JOSE_v3.2.pdf"
    pdf = pymupdf.open(str(add_pdf))
    ck("add_pdf_57_pages", len(pdf) == 57, len(pdf))
    over = []
    for i, pg in enumerate(pdf, 1):
        r = pg.rect
        for b in pg.get_text("blocks"):
            x0, y0, x1, y1 = b[:4]
            if x1 > r.width - 20 or x0 < 20 or y1 > r.height - 15:
                over.append((i, round(x0, 1), round(x1, 1), round(y1, 1)))
    ck("add_pdf_text_within_page", len(over) == 0, over[:10])
    add_pages = len(pdf)
    pdf.close()

    # --- 7. STROBE checklist DOCX ---
    st_p = PKG / "STROBE_checklist_v3.2_JOSE.docx"
    ds = Document(str(st_p))
    st_text = docx_text(st_p)
    ck("strobe_tables_2", len(ds.tables) == 2, len(ds.tables))
    main_tbl = ds.tables[0]
    ck("strobe_main_rows_35", len(main_tbl.rows) == 35, len(main_tbl.rows))
    ck("strobe_main_cols_5", len(main_tbl.columns) == 5, len(main_tbl.columns))
    for item in ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10", "11",
                 "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c", "14a", "14b",
                 "14c", "15", "16a", "16b", "16c", "17", "18", "19", "20", "21", "22"]:
        ck(f"strobe_item_{item}", any(r.cells[0].text.strip() == item for r in main_tbl.rows))
    ck("strobe_coverage_97_1", "97.1%" in st_text and "33/33" in st_text)
    ck("strobe_anonymization_note", "Anonymization check" in st_text)
    ck("strobe_v3_2_revision", "v3.2 revision" in st_text and "Manuscript_en_v3.2_JOSE.md" in st_text)
    st_pdf = PDF_DIR / "STROBE_checklist_v3.2_JOSE.pdf"
    pdf = pymupdf.open(str(st_pdf))
    ck("strobe_pdf_6_pages", len(pdf) == 6, len(pdf))
    st_over = []
    for i, pg in enumerate(pdf, 1):
        r = pg.rect
        for b in pg.get_text("blocks"):
            x0, y0, x1, y1 = b[:4]
            if x1 > r.width - 20 or x0 < 20 or y1 > r.height - 15:
                st_over.append((i, round(x0, 1), round(x1, 1), round(y1, 1)))
    ck("strobe_pdf_text_within_page", len(st_over) == 0, st_over[:10])
    st_pages = len(pdf)
    pdf.close()

    # --- 8. Figures ---
    for i in range(1, 6):
        tif = PKG / "Figures" / f"Figure{i}.tif"
        im = Image.open(tif)
        dpi = im.info.get("dpi", (0, 0))
        ck(f"fig{i}_tif_600dpi", round(dpi[0]) == 600 and round(dpi[1]) == 600, dpi)
        ck(f"fig{i}_tif_rgb", im.mode == "RGB", im.mode)
        ck(f"fig{i}_tif_matches_src", sha256(tif) == sha256(ROOT / "figures" / f"Figure{i}.tif"))
        ck(f"fig{i}_png_backup", (PKG / "Figures" / f"Figure{i}.png").exists())

    # --- 9. meta cross-check ---
    ck("meta_ms_pages_31", meta["docs"]["manuscript"]["pages"] == 31)
    ck("meta_add_pages", meta["docs"]["additional_file_1"]["pages"] == add_pages)
    ck("meta_strobe_pages", meta["docs"]["strobe"]["pages"] == st_pages)
    ck("meta_tables_match", len(d.tables) == 9 and len(da.tables) == 77 and len(ds.tables) == 2)
    ck("meta_source_hashes_unchanged", meta.get("source_hashes_unchanged") is True)

    failed = [c for c in checks if not c["ok"]]
    res = {
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "checks_total": len(checks),
        "checks_failed": len(failed),
        "failed": failed,
        "checks": checks,
        "package_summary": {
            "manuscript": {"pages": 31, "tables": 9, "sha256": sha256(ms_p)},
            "additional_file_1": {"pages": add_pages, "tables": 77, "sha256": sha256(add_p)},
            "strobe": {"pages": st_pages, "tables": 2, "sha256": sha256(st_p)},
        },
    }
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("generated", "checks_total", "checks_failed", "failed",
                                          "package_summary")}, ensure_ascii=False, indent=2))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())

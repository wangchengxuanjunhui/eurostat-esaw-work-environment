# -*- coding: utf-8 -*-
"""round-010 candidate 1 (Eurostat ESAW working environment, hsw_ph3_02):
Build supplementary Table S1 (Word .docx, landscape, six parts) from the verified
Table_S1_country_year_full.csv (341 rows x 162 cols).

Output:
  C:\\Users\\ThinkBook\\Desktop\\MyAIWork\\论文流水线\\阶段3-Eurostat作业环境\\Eurostat_WorkEnv_Table_S1.docx
  C:\\Users\\ThinkBook\\Desktop\\MyAIWork\\_src\\round010_wrkenv\\table_s1_docx_verify.json

Offline, read-only on the CSV; no network, no edits to manuscript/data/locks.
"""
import os, csv, json, datetime
from xml.sax.saxutils import escape as xml_escape
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import parse_xml

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat作业环境"
SRC_CSV = os.path.join(BASE, "Table_S1_country_year_full.csv")
OUTDIR = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat作业环境"
OUT_DOCX = os.path.join(OUTDIR, "Eurostat_WorkEnv_Table_S1.docx")
VERIFY_JSON = r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round010_wrkenv\table_s1_docx_verify.json"
os.makedirs(OUTDIR, exist_ok=True)
os.makedirs(os.path.dirname(VERIFY_JSON), exist_ok=True)

TITLE = ("Table S1. Country-year working-environment counts, 13-category shares (SUM13 denominator), "
         "Wilson 95% confidence intervals, official reported total (TOTAL) denominator shares, data-quality "
         "indicators and sample indicators for all 341 country-years, 31 countries, 2014\u20132024")

COL_DESC = (
    "Columns (abbreviated headers; full names in Table_S1_country_year_full.csv supplied with this "
    "supplementary file): geo (country code); year (2014\u20132024); b_pair (break-in-series flag on any "
    "severity cell of the country-year, 1 = present); comp_pair (1 if the country-year met the complete-report "
    "criteria in both severity categories). Part A (non-fatal accidents with more than three calendar days of "
    "absence, D_GE4): val_ge4 (1 if total_ge4 > 0 and sum13_ge4 > 0), main_ge4 (1 in the D_GE4 main sample = "
    "all valid country-years), clean_ge4 (1 in the complete-report subset: main_ge4 = 1 and "
    "ninfo_sh_ge4 \u2264 0.20), fb_ge4/fu_ge4/fe_ge4 (break-in-series, low-reliability and estimated-value flags "
    "on the D_GE4 cells), tot_ge4 (officially reported D_GE4 total count, TOTAL), sum13_ge4 (sum of the 13 "
    "working-environment category counts), ninfo_ge4 (no-information category count, NINFO), cov_ge4 "
    "(sum13_ge4 / tot_ge4), ninfo_sh_ge4 (ninfo_ge4 / tot_ge4), resid_ge4 (tot_ge4 minus sum13_ge4 minus "
    "ninfo_ge4), res_sh_ge4 (resid_ge4 / tot_ge4), and n_IND_ge4\u2013n_OTH_ge4 (counts for the 13 "
    "working-environment categories). Part B lists the D_GE4 13-category shares under the SUM13 denominator "
    "(abbreviated headers sIND\u2013sOTH, s_c = n_c / sum13_ge4), the Wilson 95% lower limits (loIND\u2013loOTH) "
    "and the Wilson 95% upper limits (hiIND\u2013hiOTH). Part C lists the D_GE4 13-category shares under the "
    "official reported total denominator (tIND\u2013tOTH, t_c = n_c / tot_ge4). Part D (fatal accidents, FAT): "
    "val_fat (1 if total_fat > 0 and sum13_fat > 0), main_fat (1 in the FAT main sample = all valid "
    "country-years), clean_fat (1 in the complete-report subset: main_fat = 1, ninfo_sh_fat \u2264 0.20 and "
    "total_fat \u2265 20), fat_ge20 (1 if main_fat = 1 and total_fat \u2265 20), fat_ge10 (1 if main_fat = 1 "
    "and total_fat \u2265 10), fb_fat/fu_fat/fe_fat (flags on the FAT cells), tot_fat, sum13_fat, ninfo_fat, "
    "cov_fat (sum13_fat / tot_fat), ninfo_sh_fat (ninfo_fat / tot_fat), resid_fat, res_sh_fat (resid_fat / "
    "tot_fat), and n_IND_fat\u2013n_OTH_fat (counts). Part E lists the FAT shares under the SUM13 denominator "
    "(sIND\u2013sOTH, s_c = n_c / sum13_fat), Wilson 95% lower limits (loIND\u2013loOTH) and upper limits "
    "(hiIND\u2013hiOTH). Part F lists the FAT shares under the official reported total denominator "
    "(tIND\u2013tOTH, t_c = n_c / tot_fat). Working-environment categories (column suffix): IND industrial "
    "premises; CON construction sites; AGR agricultural, forestry and fishery areas; SERV commercial services "
    "and office areas; HLTH health and medical facilities; PUB public areas; HOMIN residential areas; SPRT "
    "sports facilities; AIR air or high altitude; UNDG underground locations; WTR water or water-related "
    "locations; HPR high-pressure environments; OTH other locations not elsewhere classified. Shares and "
    "interval limits are stored as fractions (0\u20131); multiply by 100 for percentages. Invalid country-years "
    "have blank shares and intervals. Wilson 95% limits use the score interval with z = 1.959963984540054, "
    "x = n_c and n = sum13."
)

# (csv suffix, short header code)
INJ = [("ind", "IND"), ("con", "CON"), ("agr", "AGR"), ("serv", "SERV"), ("hlth", "HLTH"),
       ("pub", "PUB"), ("homin", "HOMIN"), ("sprt", "SPRT"), ("air", "AIR"),
       ("undgrd", "UNDG"), ("wtr", "WTR"), ("hpr", "HPR"), ("oth", "OTH")]


def fmt_cell(v):
    v = (v or "").strip()
    if v == "":
        return ""
    try:
        f = float(v)
    except ValueError:
        return v
    if abs(f - round(f)) < 1e-9 and "." in v:
        return str(int(round(f)))
    s = v
    if "." in s and len(s.split(".")[1]) > 4:
        s = "%.4f" % f
    return s


# Part A: D_GE4 counts and indicators, 30 columns
COLS_A = (["geo", "year", "flag_b_pair", "complete_pair",
           "valid_ge4", "main_ge4", "clean_ge4", "flag_b_ge4", "flag_u_ge4", "flag_e_ge4",
           "total_ge4", "sum13_ge4", "ninfo_ge4", "cov_ge4", "ninfo_share_ge4", "resid_ge4", "resid_share_ge4"]
          + ["n_%s_ge4" % s for s, _ in INJ])
SHORT_A = (["geo", "year", "b_pair", "comp_pair",
            "val_ge4", "main_ge4", "clean_ge4", "fb_ge4", "fu_ge4", "fe_ge4",
            "tot_ge4", "sum13_ge4", "ninfo_ge4", "cov_ge4", "ninfo_sh_ge4", "resid_ge4", "res_sh_ge4"]
           + ["n" + ab for _, ab in INJ])
WIDTH_A = ([0.85, 0.60, 0.72, 0.88,
            0.72, 0.82, 0.82, 0.68, 0.68, 0.68,
            0.95, 1.00, 0.80, 0.78, 0.95, 0.78, 0.92]
           + [0.86] * 13)
FONT_A = 5.0

# Part B: D_GE4 SUM13 shares and Wilson limits, 41 columns
COLS_B = (["geo", "year"] + ["s13_%s_ge4" % s for s, _ in INJ]
          + ["wlo_%s_ge4" % s for s, _ in INJ] + ["whi_%s_ge4" % s for s, _ in INJ])
SHORT_B = (["geo", "year"] + ["s" + ab for _, ab in INJ]
           + ["lo" + ab for _, ab in INJ] + ["hi" + ab for _, ab in INJ])
WIDTH_B = [0.80, 0.60] + [0.92] * 39
FONT_B = 4.5

# Part C: D_GE4 TOTAL-denominator shares, 15 columns
COLS_C = ["geo", "year"] + ["stot_%s_ge4" % s for s, _ in INJ]
SHORT_C = ["geo", "year"] + ["t" + ab for _, ab in INJ]
WIDTH_C = [0.80, 0.60] + [0.92] * 13
FONT_C = 5.0

# Part D: FAT counts and indicators, 32 columns
COLS_D = (["geo", "year", "flag_b_pair", "complete_pair",
           "valid_fat", "main_fat", "clean_fat", "fat_ge20", "fat_ge10",
           "flag_b_fat", "flag_u_fat", "flag_e_fat",
           "total_fat", "sum13_fat", "ninfo_fat", "cov_fat", "ninfo_share_fat", "resid_fat", "resid_share_fat"]
          + ["n_%s_fat" % s for s, _ in INJ])
SHORT_D = (["geo", "year", "b_pair", "comp_pair",
            "val_fat", "main_fat", "clean_fat", "fat_ge20", "fat_ge10",
            "fb_fat", "fu_fat", "fe_fat",
            "tot_fat", "sum13_fat", "ninfo_fat", "cov_fat", "ninfo_sh_fat", "resid_fat", "res_sh_fat"]
           + ["n" + ab for _, ab in INJ])
WIDTH_D = ([0.85, 0.60, 0.72, 0.88,
            0.72, 0.82, 0.82, 0.80, 0.80,
            0.68, 0.68, 0.68,
            0.95, 1.00, 0.80, 0.78, 0.95, 0.78, 0.92]
           + [0.86] * 13)
FONT_D = 5.0

# Part E: FAT SUM13 shares and Wilson limits, 41 columns
COLS_E = (["geo", "year"] + ["s13_%s_fat" % s for s, _ in INJ]
          + ["wlo_%s_fat" % s for s, _ in INJ] + ["whi_%s_fat" % s for s, _ in INJ])
SHORT_E = (["geo", "year"] + ["s" + ab for _, ab in INJ]
           + ["lo" + ab for _, ab in INJ] + ["hi" + ab for _, ab in INJ])
WIDTH_E = [0.80, 0.60] + [0.92] * 39
FONT_E = 4.5

# Part F: FAT TOTAL-denominator shares, 15 columns
COLS_F = ["geo", "year"] + ["stot_%s_fat" % s for s, _ in INJ]
SHORT_F = ["geo", "year"] + ["t" + ab for _, ab in INJ]
WIDTH_F = [0.80, 0.60] + [0.92] * 13
FONT_F = 5.0


def add_title(d, title, col_desc):
    n = d.styles["Normal"]
    n.font.name = "Times New Roman"
    n.font.size = Pt(11)
    n.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(title); r.bold = True; r.font.size = Pt(12); r.font.name = "Times New Roman"
    p.paragraph_format.space_after = Pt(4)
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(col_desc); r.font.size = Pt(8); r.font.name = "Times New Roman"
    p.paragraph_format.space_after = Pt(4)


def add_part_heading(d, text):
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(text); r.bold = True; r.font.size = Pt(10); r.font.name = "Times New Roman"
    p.paragraph_format.space_after = Pt(2)


def insert_table(d, header, data, cols, short_headers, widths, font_size, margin_cm):
    idx = {name: i for i, name in enumerate(header)}
    for c in cols:
        assert c in idx, c
    disp = short_headers
    assert len(disp) == len(cols), (len(disp), len(cols))
    ncol = len(cols)
    usable = 29.7 - 2 * margin_cm
    tot = sum(widths)
    wcm = [w * usable / tot for w in widths]
    wdxa = [int(round(w * 567)) for w in wcm]

    def tc(text, ci, bold=False, sz=font_size * 2):
        ts = '<w:t xml:space="preserve">%s</w:t>' % xml_escape(text)
        rpr = ('<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" '
               'w:eastAsia="Times New Roman"/>%s<w:sz w:val="%d"/><w:szCs w:val="%d"/></w:rPr>'
               % ('<w:b/>' if bold else '', int(round(sz)), int(round(sz))))
        return ('<w:tc><w:tcPr><w:tcW w:w="%d" w:type="dxa"/></w:tcPr>'
                '<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="200" w:lineRule="auto"/>'
                '<w:jc w:val="left"/></w:pPr><w:r>%s%s</w:r></w:p></w:tc>' % (wdxa[ci], rpr, ts))

    tbl = ['<w:tbl><w:tblPr><w:tblW w:w="%d" w:type="dxa"/><w:tblLayout w:type="fixed"/>' % sum(wdxa),
           '<w:tblCellMar><w:top w:w="10" w:type="dxa"/><w:left w:w="25" w:type="dxa"/>'
           '<w:bottom w:w="10" w:type="dxa"/><w:right w:w="25" w:type="dxa"/></w:tblCellMar>',
           '<w:tblBorders><w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
           '<w:left w:val="nil"/><w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
           '<w:right w:val="nil"/><w:insideH w:val="single" w:sz="2" w:space="0" w:color="BFBFBF"/>'
           '<w:insideV w:val="nil"/></w:tblBorders></w:tblPr>']
    tbl.append('<w:tblGrid>' + ''.join('<w:gridCol w:w="%d"/>' % w for w in wdxa) + '</w:tblGrid>')
    tbl.append('<w:tr><w:trPr><w:tblHeader/></w:trPr>' +
               ''.join(tc(c, ci, True) for ci, c in enumerate(disp)) + '</w:tr>')
    for row in data:
        tbl.append('<w:tr>' + ''.join(tc(fmt_cell(row[idx[c]]), ci) for ci, c in enumerate(cols)) + '</w:tr>')
    tbl.append('</w:tbl>')
    body = d.element.body
    tbl_el = parse_xml(''.join(tbl).replace(
        '<w:tbl>',
        '<w:tbl xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">', 1))
    body.insert(len(body) - 1, tbl_el)


with open(SRC_CSV, encoding="utf-8-sig", newline="") as fh:
    rows = list(csv.reader(fh))
header = rows[0]
data = rows[1:]
assert len(header) == 162, len(header)
assert len(data) == 341, len(data)

d = Document()
s = d.sections[0]
s.page_width, s.page_height = Cm(29.7), Cm(21.0)
s.left_margin = s.right_margin = Cm(0.7)
s.top_margin = s.bottom_margin = Cm(1.5)
add_title(d, TITLE, COL_DESC)
parts = [
    ("Part A. Non-fatal accidents with more than three calendar days of absence (D_GE4): counts and sample indicators",
     COLS_A, SHORT_A, WIDTH_A, FONT_A),
    ("Part B. Non-fatal accidents (D_GE4): 13-category working-environment shares under the SUM13 denominator "
     "(sIND\u2013sOTH) with Wilson 95% lower (loIND\u2013loOTH) and upper (hiIND\u2013hiOTH) limits",
     COLS_B, SHORT_B, WIDTH_B, FONT_B),
    ("Part C. Non-fatal accidents (D_GE4): 13-category working-environment shares under the official reported "
     "total (TOTAL) denominator (tIND\u2013tOTH)",
     COLS_C, SHORT_C, WIDTH_C, FONT_C),
    ("Part D. Fatal accidents (FAT): counts and sample indicators",
     COLS_D, SHORT_D, WIDTH_D, FONT_D),
    ("Part E. Fatal accidents (FAT): 13-category working-environment shares under the SUM13 denominator "
     "(sIND\u2013sOTH) with Wilson 95% lower (loIND\u2013loOTH) and upper (hiIND\u2013hiOTH) limits",
     COLS_E, SHORT_E, WIDTH_E, FONT_E),
    ("Part F. Fatal accidents (FAT): 13-category working-environment shares under the official reported "
     "total (TOTAL) denominator (tIND\u2013tOTH)",
     COLS_F, SHORT_F, WIDTH_F, FONT_F),
]
for pi, (heading, cols, short, widths, fs) in enumerate(parts):
    if pi > 0:
        pb = d.add_paragraph(); pb.add_run().add_break(WD_BREAK.PAGE)
    add_part_heading(d, heading)
    insert_table(d, header, data, cols, short, widths, fs, 0.7)
_tp = d.add_paragraph()
_tp.paragraph_format.space_before = Pt(0); _tp.paragraph_format.space_after = Pt(0)
_tp.paragraph_format.line_spacing = Pt(1)
_tr = _tp.add_run(); _tr.font.size = Pt(1)
d.save(OUT_DOCX)
print("saved", OUT_DOCX, "bytes", os.path.getsize(OUT_DOCX))

# ---- reconciliation assertions against the verified CSV / stage-2 numbers ----
idx = {name: i for i, name in enumerate(header)}
col = {name: [r[idx[name]] for r in data] for name in header}


def intsum(name):
    return sum(int(float(v)) for v in col[name] if v not in ("", None))


def countries_in(name, year=None):
    return len(set(col["geo"][i] for i, v in enumerate(col[name])
                   if v not in ("", None) and float(v) == 1 and (year is None or col["year"][i] == str(year))))


def blank_share_rows(sev_tag):
    bad = 0
    for i, r in enumerate(data):
        valid = int(float(col["valid_" + sev_tag][i]))
        for c, _ in INJ:
            for pre in ("s13_", "wlo_", "whi_", "stot_"):
                v = col["%s%s_%s" % (pre, c, sev_tag)][i]
                if valid == 0 and v != "":
                    bad += 1
                if valid == 1 and v == "":
                    bad += 1
    return bad


checks = {
    "rows": len(data), "cols": len(header),
    "n_countries": len(set(col["geo"])),
    "year_min": min(int(v) for v in col["year"]), "year_max": max(int(v) for v in col["year"]),
    "first_row": [data[0][0], data[0][1]], "last_row": [data[-1][0], data[-1][1]],
    "valid_ge4": intsum("valid_ge4"), "valid_fat": intsum("valid_fat"),
    "main_ge4": intsum("main_ge4"), "main_fat": intsum("main_fat"),
    "flag_b_pair": intsum("flag_b_pair"),
    "flag_b_ge4": intsum("flag_b_ge4"), "flag_b_fat": intsum("flag_b_fat"),
    "y2024_main_ge4": countries_in("main_ge4", 2024), "y2024_main_fat": countries_in("main_fat", 2024),
    "y2024_clean_ge4": countries_in("clean_ge4", 2024), "y2024_clean_fat": countries_in("clean_fat", 2024),
    "y2024_complete_pair": countries_in("complete_pair", 2024), "y2024_fat_ge20": countries_in("fat_ge20", 2024),
    "y2014_main_ge4": countries_in("main_ge4", 2014), "y2014_main_fat": countries_in("main_fat", 2014),
    "y2014_clean_ge4": countries_in("clean_ge4", 2014), "y2014_clean_fat": countries_in("clean_fat", 2014),
    "y2014_complete_pair": countries_in("complete_pair", 2014), "y2014_fat_ge20": countries_in("fat_ge20", 2014),
    "fat_ge20_total": intsum("fat_ge20"), "fat_ge10_total": intsum("fat_ge10"),
    "blank_share_rows_ge4": blank_share_rows("ge4"), "blank_share_rows_fat": blank_share_rows("fat"),
}
print(json.dumps(checks, ensure_ascii=False))

expected = {
    "rows": 341, "cols": 162, "n_countries": 31, "year_min": 2014, "year_max": 2024,
    "first_row": ["AT", "2014"], "last_row": ["UK", "2024"],
    "valid_ge4": 298, "valid_fat": 298, "main_ge4": 298, "main_fat": 298,
    "flag_b_pair": 36, "flag_b_ge4": 35, "flag_b_fat": 36,
    "y2024_main_ge4": 28, "y2024_main_fat": 28, "y2024_clean_ge4": 25, "y2024_clean_fat": 17,
    "y2024_complete_pair": 15, "y2024_fat_ge20": 22,
    "y2014_main_ge4": 26, "y2014_main_fat": 26, "y2014_clean_ge4": 23, "y2014_clean_fat": 17,
    "y2014_complete_pair": 17, "y2014_fat_ge20": 22,
    "blank_share_rows_ge4": 0, "blank_share_rows_fat": 0,
}
for k, v in expected.items():
    assert checks[k] == v, (k, checks[k], v)

# ---- read back the docx and verify structure/content ----
doc = Document(OUT_DOCX)
assert len(doc.tables) == 6, len(doc.tables)
specs = [(COLS_A, SHORT_A), (COLS_B, SHORT_B), (COLS_C, SHORT_C),
         (COLS_D, SHORT_D), (COLS_E, SHORT_E), (COLS_F, SHORT_F)]
for ti, (tbl, (cols, short)) in enumerate(zip(doc.tables, specs)):
    n_rows = len(tbl.rows); n_cols = len(tbl.columns)
    assert n_rows == 342, (ti, n_rows)
    assert n_cols == len(cols), (ti, n_cols)
    hdr_cells = [c.text for c in tbl.rows[0].cells]
    assert hdr_cells == short, (ti, hdr_cells[:5], short[:5])
    first = [c.text for c in tbl.rows[1].cells]
    last = [c.text for c in tbl.rows[-1].cells]
    assert first[0] == "AT" and first[1] == "2014", first[:2]
    assert last[0] == "UK" and last[1] == "2024", last[:2]
    assert len(tbl.rows[0]._tr.xpath("./w:trPr/w:tblHeader")) == 1
for ti, (tbl, cols) in enumerate(zip(doc.tables, [COLS_A, COLS_B, COLS_C, COLS_D, COLS_E, COLS_F])):
    for ri, r in ((1, data[0]), (-1, data[-1])):
        d0 = {k: fmt_cell(r[idx[k]]) for k in cols}
        t0 = [c.text for c in tbl.rows[ri].cells]
        assert t0 == [d0[k] for k in cols], (ti, ri, t0[:6], [d0[k] for k in cols][:6])

verify = {
    "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "source_csv": SRC_CSV,
    "out_docx": OUT_DOCX,
    "docx_bytes": os.path.getsize(OUT_DOCX),
    "checks": checks,
    "tables": 6,
    "table_cols": [len(COLS_A), len(COLS_B), len(COLS_C), len(COLS_D), len(COLS_E), len(COLS_F)],
    "notes": ("Table S1 docx rebuilt from verified CSV in six landscape parts (A D_GE4 counts, B D_GE4 SUM13 shares "
              "with Wilson limits, C D_GE4 TOTAL-denominator shares, D FAT counts, E FAT SUM13 shares with Wilson "
              "limits, F FAT TOTAL-denominator shares), 341 data rows each, 30/41/15/32/41/15 columns; "
              "reconciliation and docx read-back assertions passed."),
}
with open(VERIFY_JSON, "w", encoding="utf-8") as fh:
    json.dump(verify, fh, ensure_ascii=False, indent=2)
print("VERIFIED; verify json ->", VERIFY_JSON)

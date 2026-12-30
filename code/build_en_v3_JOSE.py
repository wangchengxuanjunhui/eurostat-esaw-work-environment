# -*- coding: utf-8 -*-
"""Build Manuscript_en_v3_JOSE.md from v2, implementing Gate B v2 v3 fixes.

Gate B v2 (3 vendors) v3 must-fix: GLM-5.3 P1-1 (3.4 paired count parentheticals).
Adopted v3 minor fixes: 3.8 reported-total rank sentence, Table 1 note cross-ref,
3.2 unrounded medians note, Table 4 count-weighted bridge, reference 4/5/21
metadata verified via Eurostat news release and Crossref, 3.4 BH q family note,
3.5 S3 coincident percentile endpoints.

Every replacement is literal and asserted to occur exactly once. The v2 file is
read-only and is never modified. The script verifies the v3 structure and writes
a result JSON with SHA-256 digests.
"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJ = HERE.parent.parent / "论文流水线" / "阶段3-Eurostat作业环境"
V2 = PROJ / "Manuscript_en_v2_JOSE.md"
V3 = PROJ / "Manuscript_en_v3_JOSE.md"
OUT = HERE / "build_en_v3_JOSE_result.json"

src = V2.read_text(encoding="utf-8")
t = src

REPL = [
    # ---- GLM P1-1: 3.4 paired count parentheticals (denominator = 15 pairs) ----
    ("P1-1 3.4 HOM_IN/SPRT/OTH counts",
     "for residential areas the difference was −1.08 points (3 of 12 pairs), for sports facilities −0.63 (3 of 11) and for other locations −0.35 (1 of 11; q = 0.0372).",
     "for residential areas the difference was −1.08 points (3 of 15 pairs higher and 12 lower), for sports facilities −0.63 (3 of 15 higher and 11 lower) and for other locations −0.35 (1 of 15 higher and 11 lower; q = 0.0372)."),
    # ---- DeepSeek P2-1: 3.4 all q = 0.0006 family note ----
    ("P2-1 3.4 q family note",
     "the full valid sample (28 pairs: +13.95, +10.86 and −16.70 points; all q = 0.0006)",
     "the full valid sample (28 pairs: +13.95, +10.86 and −16.70 points; all q = 0.0006 in the 13-category Benjamini–Hochberg family)"),
    # ---- DeepSeek P2-3: 3.5 S3 coincident bootstrap endpoints ----
    ("P2-3 3.5 S3 CI coincidence",
     "The 90% bootstrap intervals of the paired median changes were −2.14 to 1.34 points for S2 and −4.95 to 4.15 points for S3.",
     "The 90% bootstrap intervals of the paired median changes were −2.14 to 1.34 points for S2 and −4.95 to 4.15 points for S3; for S3 the 90% and 95% bootstrap percentile endpoints coincided."),
    # ---- DeepSeek P2-2: 3.8 reported-total rank correlation values ----
    ("P2-2 3.8 rank correlation values",
     "Under the reported-total denominator the 13-category rank order was identical in both years and both severity categories (Spearman ρ = 1.000)",
     "Under the reported-total denominator the 13-category rank correlation with the main-denominator order (Spearman ρ) was 1.000 (D_GE4) and 0.988 (FAT) in 2024, and 0.995 (D_GE4) and 1.000 (FAT) in 2014"),
    # ---- GLM P2-2: Table 1 note cross-reference ----
    ("P2-2 Table1 note cross-ref",
     "(Section 3.2 and Supplementary Table S17 Panel E)",
     "(Supplementary Table S17 Panel E)"),
    # ---- GLM P2-1: 3.2 max median difference from unrounded medians ----
    ("P2-1 3.2 unrounded medians",
     "with a maximum absolute median difference of 1.11 and 3.76 percentage points (Figure 2).",
     "with a maximum absolute median difference of 1.11 and 3.76 percentage points from unrounded medians (Figure 2)."),
    # ---- GLM P2-3: Table 4 count-weighted bridge sentence ----
    ("P2-3 Table4 count-weighted bridge",
     "Count-weighted values are means with the fatal total as weight across the 28 contributing countries in 2024 and 26 in 2014.",
     "Count-weighted values are means with the fatal total as weight across the 28 contributing countries in 2024 and 26 in 2014; the count-weighted shares in Table 5 instead pool counts across countries with the 13-category sum as denominator."),
    # ---- GLM P2-5: reference 4 to the verified Eurostat news release + access date ----
    ("P2-5 ref 4 text",
     "The official Statistics Explained product on causes and circumstances of accidents at work reports a working-environment composition for the European Union aggregate in 2023 and for five selected activity sectors [4];",
     "The official Eurostat news release on accidents at work reports a working-environment composition for the European Union aggregate in 2023 and for five selected activity sectors [4];"),
    ("P2-5 ref 4 entry",
     "4. Eurostat. Accidents at work - statistics on causes and circumstances. Statistics Explained. 2025. Available from: https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Accidents_at_work_-_statistics_on_causes_and_circumstances",
     "4. Eurostat. 25% of fatal work accidents happened in public areas [news release]. 2 December 2025. Available from: https://ec.europa.eu/eurostat/web/products-eurostat-news/-/ddn-20251202-1 (accessed 30 December 2026)."),
    # ---- GLM P2-5: reference 5 volume/issue/pages/DOI (PDF header + Crossref) ----
    ("P2-5 ref 5 entry",
     "5. Rađenović T. Analysis of the accidents at work in the European Union. Facta Univ Ser Work Living Environ Prot. 2023:157.",
     "5. Rađenović T. Analysis of the accidents at work in the European Union. Facta Univ Ser Work Living Environ Prot. 2023;20(3):157–166. doi:10.22190/fuwlep2303157r."),
    # ---- GLM P2-5: reference 21 article number (Crossref article-number 28) ----
    ("P2-5 ref 21 entry",
     "21. Purola L, Kavola H, Vuola J. Occupational burn injuries in Finland 2011–2015. Inj Epidemiol. 2022;9(1). doi:10.1186/s40621-022-00387-5.",
     "21. Purola L, Kavola H, Vuola J. Occupational burn injuries in Finland 2011–2015. Inj Epidemiol. 2022;9(1):28. doi:10.1186/s40621-022-00387-5."),
]

applied = []
for label, old, new in REPL:
    cnt = t.count(old)
    if cnt != 1:
        raise SystemExit(f"FAILED {label}: old string count = {cnt}")
    t = t.replace(old, new, 1)
    applied.append(label)


# ---- structural assertions ----
def word_tokens(txt):
    lines = []
    for ln in txt.splitlines():
        s = ln.strip()
        if not s or s.startswith("##") or s == "---":
            continue
        lines.append(s)
    return " ".join(lines).split()


i_abs = t.index("## Abstract")
i_kw = t.index("**Keywords:**")
i_intro = t.index("## 1. Introduction")
i_decl = t.index("## Declarations")
i_tab = t.index("## Tables")
abs_words = len(t[i_abs:i_kw].replace("## Abstract", "").strip().split())
kw_line = t[i_kw:t.index("---", i_kw)].replace("**Keywords:**", "").strip()
kws = [k.strip() for k in kw_line.split(";") if k.strip()]
wc_main = len(word_tokens(t[i_intro:i_decl]))
wc_intro = len(word_tokens(t[i_intro:t.index("## 2. Materials and methods")]))
wc_meth = len(word_tokens(t[t.index("## 2. Materials and methods"):t.index("## 3. Results")]))
wc_res = len(word_tokens(t[t.index("## 3. Results"):t.index("## 4. Discussion")]))
wc_disc = len(word_tokens(t[t.index("## 4. Discussion"):i_decl]))

checks = []


def ck(cond, name):
    checks.append({"name": name, "ok": bool(cond)})
    if not cond:
        raise SystemExit(f"FAILED check: {name}")


ck(abs_words <= 200, f"abstract words <= 200 (got {abs_words})")
ck(len(kws) == 7, f"keywords count 7 (got {len(kws)})")
ck(wc_main <= 8000, f"main text words <= 8000 (got {wc_main})")
ck(t.count("## Tables") == 1 and t.count("### Table ") == 6, "6 tables")
ck(t.count("**Figure ") == 5, "5 figure legends")
ck(t.count("\n") == src.count("\n"), "line count unchanged (475 lines)")
ck(len(t.splitlines()) == 475, "475 lines")
ck("3 of 12 pairs" not in t, "old HOM_IN count removed")
ck("(3 of 11)" not in t, "old SPRT count removed")
ck("(1 of 11; q = 0.0372)" not in t, "old OTH count removed")
ck("3 of 15 pairs higher and 12 lower" in t, "HOM_IN 15-pair wording")
ck("3 of 15 higher and 11 lower" in t, "SPRT 15-pair wording")
ck("1 of 15 higher and 11 lower; q = 0.0372" in t, "OTH 15-pair wording")
ck("all q = 0.0006 in the 13-category Benjamini–Hochberg family" in t, "q family note")
ck("for S3 the 90% and 95% bootstrap percentile endpoints coincided" in t, "S3 CI coincidence note")
ck("identical in both years and both severity categories (Spearman ρ = 1.000)" not in t, "old rank identical removed")
ck("was 1.000 (D_GE4) and 0.988 (FAT) in 2024, and 0.995 (D_GE4) and 1.000 (FAT) in 2014" in t, "v3 rank values")
ck("(Section 3.2 and Supplementary Table S17 Panel E)" not in t, "old Table 1 note cross-ref removed")
ck("(Supplementary Table S17 Panel E)" in t, "Table 1 note cross-ref fixed")
ck("percentage points from unrounded medians (Figure 2)" in t, "unrounded medians note")
ck("the count-weighted shares in Table 5 instead pool counts across countries with the 13-category sum as denominator" in t, "Table 4 bridge sentence")
ck("Statistics Explained" not in t, "Statistics Explained removed from manuscript")
ck("25% of fatal work accidents happened in public areas [news release]. 2 December 2025" in t, "ref 4 news release")
ck("(accessed 30 December 2026)" in t, "ref 4 access date")
ck("Facta Univ Ser Work Living Environ Prot. 2023;20(3):157–166. doi:10.22190/fuwlep2303157r" in t, "ref 5 full metadata")
ck("Inj Epidemiol. 2022;9(1):28. doi:10.1186/s40621-022-00387-5" in t, "ref 21 article number")
ck("The official Eurostat news release on accidents at work reports" in t, "Intro ref 4 sentence")

# reference count and citation order
import re
refs_block = t[t.index("## References"):t.index("## Tables")]
ref_nums = [int(m.group(1)) for m in re.finditer(r"^(\d+)\. ", refs_block, flags=re.M)]
ck(ref_nums == list(range(1, 26)), f"25 references numbered 1-25 (got {len(ref_nums)})")
body_before_refs = t[:t.index("## References")]
cite_nums = set()
for grp in re.findall(r"\[(\d+(?:[,–-]\s*\d+)*)\]", body_before_refs):
    for part in grp.split(","):
        part = part.strip()
        if "–" in part or "-" in part:
            a, b = re.split(r"[–-]", part)
            cite_nums.update(range(int(a), int(b) + 1))
        elif part.isdigit():
            cite_nums.add(int(part))
ck(cite_nums == set(range(1, 26)), f"all 25 references cited (got {sorted(cite_nums)})")

V3.write_text(t, encoding="utf-8")
sha1 = hashlib.sha256(src.encode("utf-8")).hexdigest()
sha2 = hashlib.sha256(t.encode("utf-8")).hexdigest()
res = {
    "source": str(V2),
    "output": str(V3),
    "v2_sha256": sha1,
    "v3_sha256": sha2,
    "v2_chars": len(src),
    "v3_chars": len(t),
    "v3_bytes": len(t.encode("utf-8")),
    "v3_lines": len(t.splitlines()),
    "abstract_words": abs_words,
    "keywords": kws,
    "main_text_words": wc_main,
    "section_words": {"intro": wc_intro, "methods": wc_meth, "results": wc_res, "discussion": wc_disc},
    "applied_replacements": applied,
    "checks": checks,
    "checks_passed": len(checks),
    "checks_failed": 0,
}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({k: res[k] for k in ("v3_sha256", "v3_chars", "v3_bytes", "v3_lines", "abstract_words", "main_text_words", "section_words", "checks_passed")}, ensure_ascii=False, indent=2))

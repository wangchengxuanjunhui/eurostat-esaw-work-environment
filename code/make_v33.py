# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.33.md from v0.32.

Responds to Gate B v0.32 re-review (Minor revision, no P0):
- P1-1: Section 3.2 five-category EU27-vs-country-median point differences
  and shifted interval readings are replaced by a pointer to Supplementary
  Table S17 Panels B and C (values remain in S17).
- P1-2: Section 3.6 labels the count-weighted aggregate as full valid sample
  and the comparator medians as full-valid-sample (n = 28) medians, and points
  to Table 2 Panel A for the restricted main-sample medians.
- P1-3: explicit primary/secondary/exploratory statement added at the end of
  Section 3.1 and restated in the first Discussion paragraph.
- P2-1: Table 4 row labels name the reported fatal total threshold and note
  Table 3 B1 uses the 13-category fatal sum threshold.
- P2-2: bold sensitivity labels in the Table 2 title (Panel B) and Figure 2
  legend.
v0.32 is left untouched.
"""
import io
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"

raw = io.open(S3 / "Manuscript_draft_v0.32.md", encoding="utf-8").read()
orig_raw = raw
lines = raw.split("\n")
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


def rep(text, old, new, tag, count=1):
    n = text.count(old)
    need(n == count, f"{tag}: count={n}")
    if n == count:
        text = text.replace(old, new, count)
    return text


need(lines[0].startswith("> **DRAFT v0.32"), "v0.32 header anchor")
need(len(lines) == 451, f"v0.32 line count {len(lines)}")
need(len(raw) == 101122, f"v0.32 chars {len(raw)}")

# ---------------------------------------------------------------- header
NEW_HEADER = (
    "> **DRAFT v0.33 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.32 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.33 compresses the Section 3.2 EU27 benchmark contrasts to a pointer to "
    "Supplementary Table S17 Panels B and C (P1-1), clarifies the full-valid-sample count-weighted aggregate labels in "
    "Section 3.6 (P1-2), adds explicit primary, secondary and exploratory test statements to the Results and Discussion "
    "(P1-3), labels the reported fatal total threshold rows in Table 4 near the row labels (P2-1) and bolds the sensitivity "
    "labels in the Table 2 title and Figure 2 legend (P2-2). Harvard author-date citations, 6 tables, 5 figure legends, "
    "3 Safety Science self-citations. Descriptive ecological analysis; no causal claims."
)
lines[0] = NEW_HEADER
text = "\n".join(lines)

# ---------------------------------------------------------------- P1-1: compress five-category readings
OLD_P11 = (
    "For the five categories with the largest non-fatal shares in the restricted main sample, the 2024 EU27 non-fatal "
    "shares were 36.38% for industrial premises (country median 39.07%, 2.69 points higher, shifted 95% CI −4.96 to 6.18), "
    "20.40% for commercial services and office areas (19.35%, 1.05 points lower, −4.23 to −0.82), 11.59% for public areas "
    "(13.21%, 1.63 points higher, −0.54 to 5.99), 11.34% for construction sites (9.81%, 1.53 points lower, −4.57 to 1.82) "
    "and 7.27% for health and medical facilities (5.77%, 1.49 points lower, −2.43 to −0.21). For the five categories with "
    "the largest fatal shares, the 2024 EU27 fatal shares were 29.20% for public areas (country median 29.63%, 0.43 points "
    "higher, shifted 95% CI −4.80 to 3.30), 23.59% for industrial premises (22.50%, 1.09 points lower, −8.77 to 2.68), "
    "18.79% for construction sites (17.72%, 1.07 points lower, −4.73 to 4.41), 10.78% for agricultural areas (9.27%, 1.51 "
    "points lower, −3.28 to 4.03) and 8.18% for commercial services and office areas (4.55%, 3.63 points lower, −6.24 to −2.62)."
)
NEW_P11 = (
    "The 2024 EU27 shares from the same extraction, the corresponding 2024 country medians, their point differences and "
    "shifted 95% intervals for the five leading categories in each severity category are reported in Supplementary Table "
    "S17 Panels B and C."
)
text = rep(text, OLD_P11, NEW_P11, "P1-1 five-category EU27 contrasts compressed to S17 pointer")

# ---------------------------------------------------------------- P1-2: clarify labels in Section 3.6
OLD_P12 = (
    "The count-weighted contributing-country aggregate for 2024 (summed category counts divided by the summed 13-category "
    "denominator) gave D_GE4 shares of 35.85% for industrial premises, 20.35% for commercial services and office areas, "
    "11.84% for public areas and 11.92% for construction sites, against full-sample country medians of 37.95%, 19.28%, "
    "13.83% and 9.82%; for fatal accidents the count-weighted shares were 29.28% for public areas, 23.26% for industrial "
    "premises and 18.98% for construction sites, against country medians of 27.14%, 21.52% and 21.49% (Table 5)."
)
NEW_P12 = (
    "The count-weighted contributing-country aggregate of the full valid sample for 2024 (summed category counts divided "
    "by the summed 13-category denominator) gave D_GE4 shares of 35.85% for industrial premises, 20.35% for commercial "
    "services and office areas, 11.84% for public areas and 11.92% for construction sites, against full-valid-sample "
    "country medians (n = 28) of 37.95%, 19.28%, 13.83% and 9.82%; for fatal accidents the count-weighted shares were "
    "29.28% for public areas, 23.26% for industrial premises and 18.98% for construction sites, against full-valid-sample "
    "country medians (n = 28) of 27.14%, 21.52% and 21.49% (Table 5). The primary restricted main-sample country medians "
    "(25 countries for D_GE4 and 17 for FAT) are reported in Section 3.2 and Table 2 Panel A."
)
text = rep(text, OLD_P12, NEW_P12, "P1-2 Section 3.6 full-valid-sample labels")

# ---------------------------------------------------------------- P1-3: Results and Discussion statement
OLD_P13_R = (
    "the full valid sample and the 20-pair fatal-count subset were analysed as sensitivity analyses."
)
NEW_P13_R = (
    "the full valid sample and the 20-pair fatal-count subset were analysed as sensitivity analyses. Throughout the "
    "results, P1 to P3 were the primary paired outcomes, S1 to S3 were the secondary outcomes and all other "
    "category-level tests were exploratory, with Benjamini–Hochberg q values calculated within the 13 categories (Section 2.3)."
)
text = rep(text, OLD_P13_R, NEW_P13_R, "P1-3 Results primary/secondary/exploratory statement")

OLD_P13_D = "for FAT agricultural areas."
NEW_P13_D = (
    "for FAT agricultural areas. Consistent with Section 2.3, primary inference was confined to P1 to P3, S1 to S3 were "
    "secondary outcomes and all remaining category-level tests were exploratory."
)
text = rep(text, OLD_P13_D, NEW_P13_D, "P1-3 Discussion restatement")

# ---------------------------------------------------------------- P2-1: Table 4 row labels and note
text = rep(
    text,
    "| 2024 FAT ≥ 20 (reported fatal total) | 22 | +15.07 | +9.60 | −16.70 |",
    "| 2024 reported fatal total ≥ 20 (Table 3 B1 uses the 13-category fatal sum ≥ 20) | 22 | +15.07 | +9.60 | −16.70 |",
    "P2-1 Table 4 2024 threshold row label",
)
text = rep(
    text,
    "| 2014 FAT ≥ 20 (reported fatal total) | 22 | +17.36 | +8.22 | −18.63 |",
    "| 2014 reported fatal total ≥ 20 (Table 3 B1 uses the 13-category fatal sum ≥ 20) | 22 | +17.36 | +8.22 | −18.63 |",
    "P2-1 Table 4 2014 threshold row label",
)
text = rep(
    text,
    "The FAT ≥ 20 rows apply the threshold to the reported fatal total (22 pairs);",
    "The reported-fatal-total ≥ 20 rows apply the threshold to the reported fatal total (22 pairs);",
    "P2-1 Table 4 note label",
)

# ---------------------------------------------------------------- P2-2: bold sensitivity labels
text = rep(
    text,
    "### Table 2. Working-environment classified-category shares in 2024 (13-category sum denominator); Panel A: restricted main sample; Panel B: full valid sample sensitivity analysis",
    "### Table 2. Working-environment classified-category shares in 2024 (13-category sum denominator); Panel A: restricted main sample; Panel B: **full valid sample sensitivity analysis**",
    "P2-2 Table 2 title bold sensitivity",
)
text = rep(
    text,
    "**Figure 2.** Working-environment classified-category shares in 2024 (full valid sample, sensitivity; 28 countries; 13-category sum denominator).",
    "**Figure 2.** Working-environment classified-category shares in 2024 (**full valid sample, sensitivity**; 28 countries; 13-category sum denominator).",
    "P2-2 Figure 2 legend bold sensitivity",
)

# ---------------------------------------------------------------- repository snapshot v0.33
text = rep(text, "v0.32 snapshot of this manuscript.", "v0.33 snapshot of this manuscript.", "snapshot v0.33")

# ---------------------------------------------------------------- structural assertions
need("DRAFT v0.32" not in text, "stale v0.32 marker")
need("DRAFT v0.33" in text.split("\n")[0], "v0.33 header")
need(text.count("### Table ") == 6, "6 tables")
need(text.count("**Figure ") == 5, "5 figure legends")
need("v0.32 snapshot" not in text and "v0.33 snapshot" in text, "v0.33 snapshot")
need(text.count("\n") + 1 == 451, f"line count {text.count(chr(10)) + 1}")
need(text.count("31 countries") == 6, f"31 countries occurrences {text.count('31 countries')} should be 6")

ic = text.find("## Abstract")
je = text.find("**Key words:**")
abs_para = [p.strip() for p in text[ic:je].split("\n") if p.strip() and not p.startswith("##") and not p.startswith("---")]
need(len(abs_para) == 1, f"abstract paragraphs {len(abs_para)}")
aw = len(abs_para[0].split())
need(aw <= 200, f"abstract words over 200: {aw}")
need(aw == 198, f"abstract words {aw} should be 198")

# P1-1
for v_ in ("36.38%", "2.69 points higher", "−4.96 to 6.18", "29.20%", "0.43 points higher", "−6.24 to −2.62"):
    need(v_ not in text, f"P1-1 old benchmark detail {v_} removed from main text")
for v_ in ("36.38", "−4.96", "29.20", "−4.80"):
    need(v_ in io.open(S3 / "Eurostat_WorkEnv_Supplementary_Table_S17.md", encoding="utf-8").read(),
         f"P1-1 S17 retains {v_}")
need("For the five categories with the largest non-fatal shares in the restricted main sample" not in text,
     "P1-1 old five-category non-fatal sentence removed")
need("For the five categories with the largest fatal shares" not in text,
     "P1-1 old five-category fatal sentence removed")
need("The 2024 EU27 shares from the same extraction, the corresponding 2024 country medians, their point differences and "
     "shifted 95% intervals for the five leading categories in each severity category are reported in Supplementary Table "
     "S17 Panels B and C." in text, "P1-1 new S17 pointer")

# P1-2
need("The count-weighted contributing-country aggregate of the full valid sample for 2024" in text,
     "P1-2 full-valid-sample aggregate label")
need("against full-valid-sample country medians (n = 28) of 37.95%, 19.28%, 13.83% and 9.82%" in text,
     "P1-2 full-valid-sample D_GE4 medians label")
need("against full-valid-sample country medians (n = 28) of 27.14%, 21.52% and 21.49%" in text,
     "P1-2 full-valid-sample FAT medians label")
need("The primary restricted main-sample country medians (25 countries for D_GE4 and 17 for FAT) are reported in Section 3.2 "
     "and Table 2 Panel A." in text, "P1-2 restricted main-sample pointer")

# P1-3
need(text.count("exploratory") >= 3, f"P1-3 exploratory occurrences {text.count('exploratory')}")
need("Throughout the results, P1 to P3 were the primary paired outcomes, S1 to S3 were the secondary outcomes and all other "
     "category-level tests were exploratory, with Benjamini–Hochberg q values calculated within the 13 categories (Section 2.3)."
     in text, "P1-3 Results primary/secondary/exploratory statement")
need("Consistent with Section 2.3, primary inference was confined to P1 to P3, S1 to S3 were secondary outcomes and all "
     "remaining category-level tests were exploratory." in text, "P1-3 Discussion restatement")

# P2-1
need("2024 FAT ≥ 20 (reported fatal total)" not in text, "P2-1 old 2024 threshold row removed")
need("2014 FAT ≥ 20 (reported fatal total)" not in text, "P2-1 old 2014 threshold row removed")
need("| 2024 reported fatal total ≥ 20 (Table 3 B1 uses the 13-category fatal sum ≥ 20) | 22 | +15.07 | +9.60 | −16.70 |" in text,
     "P2-1 new 2024 threshold row")
need("| 2014 reported fatal total ≥ 20 (Table 3 B1 uses the 13-category fatal sum ≥ 20) | 22 | +17.36 | +8.22 | −18.63 |" in text,
     "P2-1 new 2014 threshold row")
need("The reported-fatal-total ≥ 20 rows apply the threshold to the reported fatal total (22 pairs);" in text,
     "P2-1 new Table 4 note label")

# P2-2
need("Panel B: **full valid sample sensitivity analysis**" in text, "P2-2 Table 2 title bold sensitivity")
need("**Figure 2.** Working-environment classified-category shares in 2024 (**full valid sample, sensitivity**; 28 countries; "
     "13-category sum denominator)." in text, "P2-2 Figure 2 bold sensitivity")

chk.update({
    "chars": len(text), "lines": text.count("\n") + 1, "diff_chars_vs_v32": len(text) - len(orig_raw),
    "abstract_words": aw, "fails": chk["fails"], "exploratory_occurrences": text.count("exploratory"),
})
if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.33.md", "w", encoding="utf-8", newline="\n").write(text)
json.dump({"chars_ms": len(text), "lines_ms": text.count("\n") + 1, "abstract_words": aw,
           "diff_chars_vs_v32": len(text) - len(orig_raw), "exploratory_occurrences": text.count("exploratory"),
           "fails": chk["fails"]},
          open(S3 / "make_v33_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

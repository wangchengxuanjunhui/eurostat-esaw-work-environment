# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.31.md from v0.30.

Responds to Gate B v0.30 re-review (Minor revision):
- P1-1: single machine-readable country-year sample membership file
  (Table S19, built in make_supp_s19_v031.py) cited in Sections 2.2 and 3.1
  and listed in Data availability and the Table 1 note.
- P1-2: the 13-category includes-zero and excludes-zero category lists in
  Section 3.2 are compressed to a pointer to Supplementary Table S17 Panels B
  and C.
- P1-3: the Abstract and the first sentence of Section 3.2 state that shares
  are classified-category shares (percentages of classified accidents), not
  population- or employment-based risk percentages.
- P2-1: the Section 3.7 random-effects logit triple is compressed to a
  pointer to Supplementary Table S15.
- P2-2: the Table 4 note refers to contributing countries instead of pairs.
- P2-3: the Table 1 no-information median rows are labelled as full valid
  sample values and the note points to the restricted main-sample medians.
- P2-4: the Table 2 title, Figure 2 legend and Figure 4 legend use the term
  classified-category shares.
v0.30 is left untouched.
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"

raw = io.open(S3 / "Manuscript_draft_v0.30.md", encoding="utf-8").read()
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


need(lines[0].startswith("> **DRAFT v0.30"), "v0.30 header anchor")
need(len(lines) == 451, f"v0.30 line count {len(lines)}")

# ---------------------------------------------------------------- header
NEW_HEADER = (
    "> **DRAFT v0.31 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.30 re-review).** "
    "Prepared 2026-12-25 for round-010 candidate 1. v0.31 adds the single machine-readable country-year sample membership file "
    "Table S19 (Table_S19_sample_membership_country_year.csv) and cites it in Sections 2.2 and 3.1, the Table 1 note and Data "
    "availability (P1-1), compresses the Section 3.2 includes-zero and excludes-zero category lists to a pointer to Supplementary "
    "Table S17 Panels B and C (P1-2), states in the Abstract and in the first sentence of Section 3.2 that shares are "
    "classified-category shares and not population- or employment-based risk percentages (P1-3), compresses the Section 3.7 "
    "random-effects logit triple to a pointer to Supplementary Table S15 (P2-1), refers to contributing countries in the Table 4 "
    "count-weighted note (P2-2), labels the Table 1 no-information median rows as full valid sample values (P2-3) and uses "
    "classified-category shares in the Table 2 title and the Figure 2 and Figure 4 legends (P2-4). Harvard author-date citations, "
    "6 tables, 5 figure legends, 3 Safety Science self-citations. Descriptive ecological analysis; no causal claims."
)
lines[0] = NEW_HEADER
text = "\n".join(lines)

# ---------------------------------------------------------------- Abstract P1-3
OLD_ABS = ("Shares used the 13-category sum denominator, with country medians primary and count-weighted aggregates secondary.")
NEW_ABS = ("Shares used the 13-category sum denominator, with country medians primary and count-weighted aggregates secondary. "
           "Shares are percentages of classified accidents, not population or employment risks.")
text = rep(text, OLD_ABS, NEW_ABS, "abstract classified-category shares sentence")

# ---------------------------------------------------------------- 2.2 P1-1 Table S19
OLD_22 = ("The complete country-year table (341 country-years; counts, shares with Wilson intervals, coverage and no-information "
          "share for all 13 categories) is provided as Table S1.")
NEW_22 = (OLD_22 + " A single machine-readable country-year membership table listing the full valid, restricted main-sample and "
          "complete-pair inclusions, together with the two restricted change-panel flags, is provided as Table S19 "
          "(Table_S19_sample_membership_country_year.csv).")
text = rep(text, OLD_22, NEW_22, "2.2 Table S19 citation")

# ---------------------------------------------------------------- 3.1 P1-1 Table S19
OLD_31 = "(Table_S1_codebook.md)."
NEW_31 = ("(Table_S1_codebook.md). The country-year inclusion flags for the full valid sample, the restricted main sample, the "
          "complete pairs and the 2014 to 2024 restricted change panels are listed in Table S19.")
text = rep(text, OLD_31, NEW_31, "3.1 Table S19 citation")

# ---------------------------------------------------------------- 3.2 P1-3 first sentence
OLD_32 = "Table 2 shows the 2024 cross-section for the restricted main sample."
NEW_32 = ("Table 2 shows the 2024 cross-section for the restricted main sample. All shares are classified-category shares, that "
          "is, percentages of the accidents classified within the 13 working-environment categories, and not population- or "
          "employment-based risk percentages.")
text = rep(text, OLD_32, NEW_32, "3.2 classified-category shares definition")

# ---------------------------------------------------------------- 3.2 P1-2 compress includes-zero lists
OLD_ZERO = ("Across all 13 categories, the shifted interval included zero for 5 non-fatal categories (IND, CON, PUB, UNDGRD and "
            "WTR) and 6 fatal categories (IND, CON, AGR, PUB, AIR and WTR), and excluded zero for the remaining 8 non-fatal "
            "categories (AGR, SERV, HLTH, HOM_IN, SPRT, AIR, HPR and OTH) and 7 fatal categories (SERV, HLTH, HOM_IN, SPRT, "
            "UNDGRD, HPR and OTH). ")
NEW_ZERO = ("Across all 13 categories, the shifted intervals and whether each interval included zero are given in Supplementary "
            "Table S17 Panels B and C. ")
text = rep(text, OLD_ZERO, NEW_ZERO, "3.2 includes-zero lists compressed to S17 pointer")

# ---------------------------------------------------------------- 3.7 P2-1 compress RE logit triple
OLD_37 = ("Pooled random-effects logit shares of the 2024 fatal composition in the 17-country main sample were 28.86% for public "
          "areas, 20.12% for construction sites and 22.83% for industrial premises, against country medians of 29.63%, 17.72% "
          "and 22.50%. The 28-country full valid sample and 2014 main-sample estimates, the likelihood-based estimates, the "
          "zero-cell continuity-correction comparison, the variance-boundary diagnostics and the between-block heterogeneity "
          "statistics are reported in Supplementary Table S15.")
NEW_37 = ("Pooled random-effects logit shares of the 2024 fatal composition in the 17-country main sample were 28.86% for public "
          "areas, 20.12% for construction sites and 22.83% for industrial premises; further pooled estimates and diagnostics "
          "are reported in Supplementary Table S15.")
text = rep(text, OLD_37, NEW_37, "3.7 RE logit triple compressed to S15 pointer")

# Limitations no longer repeats the Section 3.7 triple
OLD_LIM = ("the random-effects logit shares of the 2024 fatal composition were 28.86% for public areas, 20.12% for construction "
           "sites and 22.83% for industrial premises in the main sample, close to the country medians, while the rarest "
           "categories were sensitive")
NEW_LIM = ("the random-effects logit shares of the 2024 fatal composition were close to the country medians (Supplementary Table "
           "S15), while the rarest categories were sensitive")
text = rep(text, OLD_LIM, NEW_LIM, "Limitations RE logit triple removed")

# ---------------------------------------------------------------- Table 1 P2-3 full valid sample labels
OLD_T1A = "| No-information share, D_GE4 median (Q3); country-years > 20% | 0.72% (4.54%); 10.74% |"
NEW_T1A = "| No-information share, full valid sample, D_GE4 median (Q3); country-years > 20% | 0.72% (4.54%); 10.74% |"
text = rep(text, OLD_T1A, NEW_T1A, "Table 1 D_GE4 no-information row full valid sample label")
OLD_T1B = "| No-information share, FAT median (Q3); maximum; country-years > 20% | 0.00% (9.25%); 87.88%; 17.79% |"
NEW_T1B = "| No-information share, full valid sample, FAT median (Q3); maximum; country-years > 20% | 0.00% (9.25%); 87.88%; 17.79% |"
text = rep(text, OLD_T1B, NEW_T1B, "Table 1 FAT no-information row full valid sample label")

# Table 1 note additions
OLD_T1N = "the two denominators differ because some fatal records carry no working-environment code (for example in Denmark and Ireland)."
NEW_T1N = (OLD_T1N + " The two no-information share rows summarise the full valid sample. The 2024 restricted main-sample country "
           "medians are 0.32% for D_GE4 and 0.00% for FAT (Section 3.2 and Supplementary Table S17 Panel E). The country-year "
           "membership flags for the full valid, restricted main-sample and complete-pair samples are listed in Table S19.")
text = rep(text, OLD_T1N, NEW_T1N, "Table 1 note full valid sample and S17 Panel E pointer")

# ---------------------------------------------------------------- Table 2 title P2-4
OLD_T2T = "### Table 2. Working-environment composition in 2024 (13-category sum denominator); Panel A: restricted main sample; Panel B: full valid sample sensitivity analysis"
NEW_T2T = ("### Table 2. Working-environment classified-category shares in 2024 (13-category sum denominator); Panel A: restricted "
           "main sample; Panel B: full valid sample sensitivity analysis")
text = rep(text, OLD_T2T, NEW_T2T, "Table 2 title classified-category shares")

# ---------------------------------------------------------------- Table 4 note P2-2
OLD_T4N = "Count-weighted values are means with the fatal total as weight (28 pairs in 2024 and 26 in 2014)."
NEW_T4N = ("Count-weighted values are means with the fatal total as weight across the 28 contributing countries in 2024 and 26 in "
           "2014.")
text = rep(text, OLD_T4N, NEW_T4N, "Table 4 note contributing countries")

# ---------------------------------------------------------------- Figure 2 and Figure 4 legends P2-4
OLD_F2 = ("**Figure 2.** Working-environment composition in 2024 (full valid sample, sensitivity; 28 countries; 13-category sum "
          "denominator). Median percentage shares with interquartile ranges and bootstrap 95% confidence intervals for the 13 "
          "categories, shown separately for non-fatal accidents with more than three days of absence (D_GE4) and fatal accidents "
          "(FAT).")
NEW_F2 = ("**Figure 2.** Working-environment classified-category shares in 2024 (full valid sample, sensitivity; 28 countries; "
          "13-category sum denominator). Median classified-category shares, as percentages of the 13-category sum, with "
          "interquartile ranges and bootstrap 95% confidence intervals for the 13 categories, shown separately for non-fatal "
          "accidents with more than three days of absence (D_GE4) and fatal accidents (FAT).")
text = rep(text, OLD_F2, NEW_F2, "Figure 2 legend classified-category shares")
OLD_F4 = "**Figure 4.** Within-country-year difference between FAT and D_GE4 working-environment shares (percentage points):"
NEW_F4 = "**Figure 4.** Within-country-year difference between FAT and D_GE4 classified-category shares (percentage points):"
text = rep(text, OLD_F4, NEW_F4, "Figure 4 legend classified-category shares")

# ---------------------------------------------------------------- Data availability P1-1
text = rep(text, "(including Supplementary Tables S11 to S18)", "(including Supplementary Tables S11 to S19)",
           "Data availability S11 to S19")
text = rep(text, "Supplementary material comprises nine data and table file groups",
           "Supplementary material comprises ten data and table file groups", "Data availability ten groups")
OLD_DA_TAIL = ("and Table S1 with its codebook in Eurostat_WorkEnv_Table_S1.docx, Eurostat_WorkEnv_Table_S1.pdf and "
               "Table_S1_country_year_full.csv and Table_S1_codebook.md.")
NEW_DA_TAIL = ("and Table S1 with its codebook in Eurostat_WorkEnv_Table_S1.docx, Eurostat_WorkEnv_Table_S1.pdf and "
               "Table_S1_country_year_full.csv and Table_S1_codebook.md, and Table S19 in "
               "Eurostat_WorkEnv_Supplementary_Table_S19.md and its CSV version Table_S19_sample_membership_country_year.csv.")
text = rep(text, OLD_DA_TAIL, NEW_DA_TAIL, "Data availability S19 entry")
OLD_DA_CSV = ("Tables S1, S10, S17 and S18 are additionally provided as machine-readable UTF-8 CSV files whose values equal the "
              "corresponding display versions.")
NEW_DA_CSV = (OLD_DA_CSV + " Table S19 is provided as the machine-readable UTF-8 CSV file "
              "Table_S19_sample_membership_country_year.csv.")
text = rep(text, OLD_DA_CSV, NEW_DA_CSV, "Data availability S19 CSV sentence")
text = rep(text, "v0.30 snapshot of this manuscript.", "v0.31 snapshot of this manuscript.", "snapshot v0.31")

# ---------------------------------------------------------------- structural assertions
need("DRAFT v0.30" not in text, "stale v0.30 marker")
need("DRAFT v0.31" in text.split("\n")[0], "v0.31 header")
need(text.count("### Table ") == 6, "6 tables")
need(text.count("**Figure ") == 5, "5 figure legends")
need("v0.30 snapshot" not in text and "v0.31 snapshot" in text, "v0.31 snapshot")
need(text.count("\n") + 1 == 451, f"line count {text.count(chr(10)) + 1}")

ic = text.find("## Abstract")
je = text.find("**Key words:**")
abs_para = [p.strip() for p in text[ic:je].split("\n") if p.strip() and not p.startswith("##") and not p.startswith("---")]
need(len(abs_para) == 1, f"abstract paragraphs {len(abs_para)}")
aw = len(abs_para[0].split())
need(aw <= 200, f"abstract words over 200: {aw}")
need(aw == 198, f"abstract words {aw} should be 198")

# P1-1 Table S19
for fn in ("Table_S19_sample_membership_country_year.csv", "Eurostat_WorkEnv_Supplementary_Table_S19.md"):
    need((S3 / fn).exists(), f"missing {fn}")
    need(fn in text, f"Data availability names {fn}")
need("Table S19 (Table_S19_sample_membership_country_year.csv)" in text, "2.2 Table S19 citation")
need("The country-year inclusion flags for the full valid sample, the restricted main sample, the complete pairs and the 2014 to "
     "2024 restricted change panels are listed in Table S19." in text, "3.1 Table S19 citation")
need("The country-year membership flags for the full valid, restricted main-sample and complete-pair samples are listed in Table S19."
     in text, "Table 1 note Table S19 pointer")

# P1-2 zero lists compressed
need("included zero for 5 non-fatal categories" not in text, "3.2 zero counts removed")
need("excluded zero for the remaining 8 non-fatal categories" not in text, "3.2 exclude counts removed")
need("Across all 13 categories, the shifted intervals and whether each interval included zero are given in Supplementary Table S17 "
     "Panels B and C." in text, "3.2 S17 pointer sentence")

# P1-3 share definition
need("Shares are percentages of classified accidents, not population or employment risks." in abs_para[0],
     "abstract classified-category shares sentence")
need("All shares are classified-category shares, that is, percentages of the accidents classified within the 13 working-environment "
     "categories, and not population- or employment-based risk percentages." in text, "3.2 share definition")

# P2-1 3.7 triple compressed, Limitations duplicate removed
need("against country medians of 29.63%, 17.72% and 22.50%" not in text, "3.7 RE logit comparison removed")
need("Pooled random-effects logit shares of the 2024 fatal composition in the 17-country main sample were 28.86% for public "
     "areas, 20.12% for construction sites and 22.83% for industrial premises; further pooled estimates and diagnostics are "
     "reported in Supplementary Table S15." in text, "3.7 compressed pointer with triple in Results")
need(len(NEW_37) < 360, f"3.7 paragraph compressed length {len(NEW_37)}")
need(text.count("28.86% for public areas") == 1, f"RE logit triple once in main text count={text.count('28.86% for public areas')}")
need("were close to the country medians (Supplementary Table S15)" in text, "Limitations RE logit pointer to S15")
need("close to the country medians, while the rarest categories" not in text, "Limitations old RE logit triple removed")

# P2-2 Table 4 note
need("Count-weighted values are means with the fatal total as weight across the 28 contributing countries in 2024 and 26 in 2014."
     in text, "Table 4 contributing countries note")
need("(28 pairs in 2024 and 26 in 2014)" not in text, "Table 4 old pairs note removed")

# P2-3 Table 1 row labels
need("| No-information share, full valid sample, D_GE4 median (Q3); country-years > 20% | 0.72% (4.54%); 10.74% |" in text,
     "Table 1 D_GE4 row label")
need("| No-information share, full valid sample, FAT median (Q3); maximum; country-years > 20% | 0.00% (9.25%); 87.88%; 17.79% |"
     in text, "Table 1 FAT row label")
need("The 2024 restricted main-sample country medians are 0.32% for D_GE4 and 0.00% for FAT (Section 3.2 and Supplementary Table "
     "S17 Panel E)." in text, "Table 1 note S17 Panel E pointer")

# P2-4 classified-category shares in Table 2 / Figures 2 and 4
need("### Table 2. Working-environment classified-category shares in 2024 (13-category sum denominator)" in text,
     "Table 2 title classified-category shares")
need("**Figure 2.** Working-environment classified-category shares in 2024" in text, "Figure 2 legend classified-category shares")
need("Median classified-category shares, as percentages of the 13-category sum" in text, "Figure 2 legend share wording")
need("**Figure 4.** Within-country-year difference between FAT and D_GE4 classified-category shares (percentage points):" in text,
     "Figure 4 legend classified-category shares")

chk.update({
    "chars": len(text), "lines": text.count("\n") + 1, "diff_chars_vs_v30": len(text) - len(orig_raw),
    "abstract_words": aw, "fails": chk["fails"],
})
if not chk["fails"]:
    io.open(S3 / "Manuscript_draft_v0.31.md", "w", encoding="utf-8", newline="\n").write(text)
json.dump({"chars_ms": len(text), "lines_ms": text.count("\n") + 1, "abstract_words": aw,
           "diff_chars_vs_v30": len(text) - len(orig_raw), "fails": chk["fails"]},
          open(S3 / "make_v31_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

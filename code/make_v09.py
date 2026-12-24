# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.9.md from v0.8 (round-010 candidate 1, working environment hsw_ph3_02).

Responds to 对抗自审_v08.md items feasible in this round:
  - P0-3: insert Table 10 (2024 country-level focus-category table built by build_country_table_v09.py)
  - P0-2: reporting-guideline statement in present tense (completed STROBE checklist supplied)
  - P1-2: explicit wording that main shares are within the 13 classified working-environment categories
  - P1-3: sector-composition adjustment sample size and stability paragraph in Section 3.9
Remaining for v0.10: P0-1 estimator hierarchy cut and P1-1 relocation of Tables 3 and 4.

v0.8 is left untouched.
"""
import io, json, re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"

v8 = io.open(S3 / "Manuscript_draft_v0.8.md", encoding="utf-8").read()
t10 = io.open(S3 / "Table_10_country_level_2024.md", encoding="utf-8").read().strip()
chk = {"fails": []}


def need(cond, msg):
    if not cond:
        chk["fails"].append(msg)
    return cond


text = v8


def sub_once(old, new, label):
    global text
    n = text.count(old)
    need(n == 1, f"{label}: found {n}")
    if n == 1:
        text = text.replace(old, new, 1)


# 1. header
old_h = text.splitlines()[0]
new_h = (
    "> **DRAFT v0.9 — Safety Science (Elsevier) submission format (internal review draft; responding to Gate B v0.8 re-review).** "
    "Prepared 2026-12-24 for round-010 candidate 1. v0.9 begins the response to 对抗自审_v08.md: Table 10 gives the 2024 country-level "
    "shares of the three focus categories with Wilson 95% intervals, fatal counts and uninformative share; the reporting-guideline "
    "statement is in present tense with the completed STROBE checklist supplied; main shares are explicitly described as shares within "
    "the 13 classified working-environment categories; Section 3.9 reports the sample size and stability of the sector-composition adjustment. "
    "Reduction of the estimator hierarchy (P0-1) and relocation of Tables 3 and 4 (P1-1) remain for v0.10. "
    "Harvard author-date citations, 10 tables, 5 figure legends, 3 Safety Science self-citations. Descriptive ecological analysis; no causal claims."
)
sub_once(old_h, new_h, "header")

# 2. Abstract: P1-2 wording (+2 words) and two -1 trims to stay at 200
sub_once(
    "Shares of 13 working-environment categories used the 13-category sum (main) and reported total denominators;",
    "Shares of the 13 classified working-environment categories used the 13-category sum (main) and reported total denominators;",
    "abstract P1-2 wording",
)
sub_once(
    "We analysed Eurostat European Statistics on Accidents at Work data (hsw_ph3_02; all industries), 31 countries, 2014–2024.",
    "We analysed Eurostat European Statistics on Accidents at Work (hsw_ph3_02; all industries), 31 countries, 2014–2024.",
    "abstract trim 1",
)
sub_once(
    "Fatal and non-fatal working-environment profiles differed markedly.",
    "Fatal and non-fatal profiles differed markedly.",
    "abstract trim 2",
)

# 3. P0-2 reporting-guideline statement present tense
sub_once(
    "**Reporting guideline:** STROBE (von Elm et al., 2007); a STROBE checklist will accompany the submission.",
    "**Reporting guideline:** STROBE (von Elm et al., 2007); the completed STROBE checklist is provided as a supplementary file with this submission.",
    "STROBE statement",
)

# 4. P1-2 definition sentence in Section 2.1
sub_once(
    "Secondary indicators were the no-information share (NINFO divided by TOTAL), the coverage ratio (13-category sum divided by TOTAL), the residual share (one minus the coverage ratio minus the no-information share) and the within-country-year difference between the FAT share and the D_GE4 share for each category.",
    "Secondary indicators were the no-information share (NINFO divided by TOTAL), the coverage ratio (13-category sum divided by TOTAL), the residual share (one minus the coverage ratio minus the no-information share) and the within-country-year difference between the FAT share and the D_GE4 share for each category. Unless stated otherwise, shares describe the composition within the 13 classified working-environment categories of recorded accidents of the relevant severity and are not percentages of all reported accidents; shares under the reported-total denominator are reported separately.",
    "2.1 share definition",
)

# 5. P0-3 cite Table 10 in Section 3.2 (end of the third paragraph)
sub_once(
    "The rank order of the 13 categories under the two denominators was identical for D_GE4 (Spearman ρ = 1.000) and nearly identical for FAT (ρ = 0.988).",
    "The rank order of the 13 categories under the two denominators was identical for D_GE4 (Spearman ρ = 1.000) and nearly identical for FAT (ρ = 0.988). Table 10 lists the country-level 2024 shares of public areas, construction sites and industrial premises with Wilson 95% intervals, fatal accident counts and the uninformative share for all 28 countries.",
    "3.2 Table 10 citation",
)

# 6. P1-3 sector-adjustment sample size and stability in Section 3.9
sub_once(
    "In the regression sensitivity, the 2024 FAT construction-site median share rose to 26.59% under ordinary least squares and 23.06% under count-weighted least squares (observed 21.49%); all other focus-category shifts were within 3.18 points.",
    "In the regression sensitivity, the 2024 FAT construction-site median share rose to 26.59% under ordinary least squares and 23.06% under count-weighted least squares (observed 21.49%); all other focus-category shifts were within 3.18 points. The sector counts covered 26 countries in 2014 and 28 in 2024, and the ratio of the sector-summed total to the panel total had a median of 1.00 and a minimum of 0.96 (FAT 2024), with no country below 0.95. Across the 28 countries in 2024, the median absolute shift between observed and adjusted fatal shares was 3.58 points for construction sites, 1.89 for industrial premises and 2.91 for public areas, with a maximum single-country shift of 19.49 points (Iceland, construction sites), 10.27 (Denmark, industrial premises) and 15.08 (Malta, public areas); the Spearman correlation between observed and adjusted country shares was 0.777, 0.902 and 0.926.",
    "3.9 sector sample size and stability",
)

# 7. Discussion P1-2 wording
sub_once(
    "Because these shares are proportions of recorded accidents without an employment denominator, they cannot be read as the risk of an accident in a given working environment per worker;",
    "Because these shares describe the composition within the 13 classified working-environment categories of recorded accidents and carry no employment denominator, they cannot be read as the risk of an accident in a given working environment per worker;",
    "discussion P1-2 wording",
)

# 8. P0-3 insert Table 10 before Figure legends separator
anchor = "\n---\n\n## Figure legends"
n = text.count(anchor)
need(n == 1, f"figure legends anchor: {n}")
if n == 1:
    text = text.replace(anchor, "\n" + t10 + "\n" + anchor, 1)

io.open(S3 / "Manuscript_draft_v0.9.md", "w", encoding="utf-8").write(text)

# ------------------------------------------------------------------ checks
ab = re.search(r"## Abstract\s*\n(.+?)\n\n\*\*Key words", text, re.S).group(1).strip()
nwords = len(ab.split())
need(nwords == 200, f"abstract words not 200: {nwords}")
need("DRAFT v0.9" in text, "v0.9 marker missing")
need("DRAFT v0.8" not in text, "old v0.8 marker remains")
need("will accompany" not in text, "future tense reporting guideline remains")
need("completed STROBE checklist is provided as a supplementary file" in text, "STROBE present tense missing")
need("Shares of the 13 classified working-environment categories used" in ab, "abstract classified wording missing")
need("Unless stated otherwise, shares describe the composition within the 13 classified working-environment categories" in text, "2.1 classified definition missing")
need("Because these shares describe the composition within the 13 classified working-environment categories" in text, "discussion classified wording missing")
need("Table 10 lists the country-level 2024 shares" in text, "Table 10 citation missing")
need("### Table 10. Country-level 2024 shares" in text, "Table 10 heading missing")
need(text.count("### Table 10.") == 1, "single Table 10 heading")
need(t10 in text, "Table 10 content not identical to source file")
need("The sector counts covered 26 countries in 2014 and 28 in 2024" in text, "P1-3 sample size sentence missing")
need("maximum single-country shift of 19.49 points (Iceland, construction sites)" in text, "P1-3 stability sentence missing")
need(len(re.findall(r"^### Table \d+\.", text, re.M)) == 10, f"main tables {len(re.findall(r'^### Table [0-9]+[.]', text, re.M))}")
need(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "5 figure legends")
need(text.count("Table S1") == 5, f"Table S1 count {text.count('Table S1')}")
need(text.count("Table 10") >= 3, f"Table 10 mentions {text.count('Table 10')}")  # heading, panel note? + citation

chk["abstract_words"] = nwords
chk["chars"] = len(text)
chk["lines"] = text.count("\n") + 1
chk["tables"] = len(re.findall(r"^### Table \d+\.", text, re.M))
chk["figures"] = len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M))
chk["diff_chars_vs_v08"] = len(text) - len(v8)
json.dump(chk, open(S3 / "make_v09_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: chk[k] for k in chk if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
print("ABSTRACT WORDS:", nwords)

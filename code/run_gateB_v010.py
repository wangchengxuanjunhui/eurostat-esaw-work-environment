# -*- coding: utf-8 -*-
"""Gate B re-review of the v0.10 manuscript (round-010 candidate 1).
Sends the full v0.10 manuscript plus the v0.8 Gate B P0/P1/P2 list to
deepseek-v4-pro, writes gateB_v010_raw_reply.txt and gateB_v010_prompt.txt.
Key read at runtime, never logged."""
import json
import os
import re
import sys
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
MS = os.path.join(BASE, "Manuscript_draft_v0.10.md")

PRIOR = """The previous review (round 7, of v0.8) raised these items:
P0-1 Reduce the estimator hierarchy: specify one primary summary per research question (for example the country median, the count-weighted aggregate and the 20-pair primary paired difference), and move GEE, mixed models, Dirichlet-multinomial shrinkage, random-effects pooled shares and the sector regression to the Supplementary Material or delete them.
P0-2 Actually complete the submission package: change will accompany into a completed STROBE checklist, and provide the actual Table S1 and figure files with the submission instead of only declaring them.
P0-3 Add a compact 2024 country-level table in the main text showing each country's fatal counts, unknown share, category shares and Wilson intervals; Figure 5 covered only three categories and had no uncertainty.
P1-1 Move Tables 3 and 4 into the Supplementary Material or merge them; they duplicate Table 2 and Figure 3.
P1-2 Use more precise denominator wording throughout: the main shares are shares within the 13 classified working-environment categories, not shares of all reported accidents; state this explicitly in the abstract and discussion.
P1-3 Report sample size and stability of the sector adjustment; indirect standardisation pools country sector distributions and small-count countries may dominate the adjusted results; show sample size and instability.
P2-1 Add a simple benchmark table of raw national shares, or state clearly what the summary estimators add beyond that table.
P2-2 Provide a codebook for Table S1 so that its 341 rows x 162 columns are understandable.
P2-3 Consider replacing the dense Figure 5 with small-multiples country plots with Wilson intervals.
"""

INVENTORY = """
--- VERIFIED SUBMISSION PACKAGE INVENTORY (files present in the submission folder) ---
Main manuscript: Manuscript_draft_v0.10.md (438 lines, 6 tables, 5 figure legends, 21 references, 200-word abstract)
Supplementary material: Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md (26,707 bytes; Tables S2-S9, Supplementary Sections S1-S2)
Table S1 Word: Eurostat_WorkEnv_Table_S1.docx (283,069 bytes, 6 parts, 341 data rows, landscape A4)
Table S1 PDF: Eurostat_WorkEnv_Table_S1.pdf (8,839,539 bytes, 31 pages, Word export)
STROBE checklist: STROBE_checklist_v0.10.md (28,130 bytes, 34 sub-items: 33 reported, 1 not applicable)
Figures: figures/Figure1.png (647,130 bytes) and Figure1.tif (1,337,662 bytes); Figure2.png (547,355) and Figure2.tif (1,123,962); Figure3.png (765,425) and Figure3.tif (1,093,096); Figure4.png (626,938) and Figure4.tif (1,294,704); Figure5.png (817,476) and Figure5.tif (2,344,654)
Public repository: https://github.com/wangchengxuanjunhui/eurostat-esaw-work-environment (88 files at v0.10, anonymous blob verification 88/88)
"""

PROMPT_HEAD = """You are an adversarial peer reviewer for the journal Safety Science (Elsevier, SCI(E), safety science/engineering). \
You reviewed v0.1, v0.2, v0.4, v0.5, v0.6, v0.7 and v0.8 of this manuscript before; the authors now submit v0.10, which states it revises v0.8 in response to the seventh review (v0.9 was an interim revision). \
Be concrete, terse, and evidence-grounded; do not invent literature or numbers. English only.

Answer the FOUR gate questions explicitly, each in 2-4 sentences:
1. Contribution in one sentence: is it supported by the evidence actually shown?
2. How much stronger is it than the simplest reasonable benchmark (e.g. a plain table of national working-environment shares by severity), and does the main analysis contain the appropriate comparison?
3. Do the conclusions exceed what the evidence supports (especially any causal, policy, "first", or "prevention priority" claim)?
4. Would Safety Science send it for review / accept its scope, and what would reviewers demand?

Then, for each P0/P1/P2 item of the previous review listed below, state whether v0.10 resolves it (Yes / Partly / No) with the section or table that shows it.
Then list NEW or REMAINING problems as P0 (must fix before submission), P1 (should fix), P2 (nice to have), each item tight.
Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), and the top 3 concrete fixes.

Keep the whole answer under 1100 words. Structure:
## Verdict
## Answers to four gate questions
## Response to prior P0/P1/P2 items
## New or remaining P0 / P1 / P2 items
## Top 3 fixes

--- PREVIOUS REVIEW ITEMS (of v0.8) ---
""" + PRIOR + """

--- MANUSCRIPT (v0.10) ---
"""


def main():
    ms = open(MS, encoding="utf-8").read()
    prompt = PROMPT_HEAD + ms + INVENTORY
    open(os.path.join(BASE, "gateB_v010_prompt.txt"), "w", encoding="utf-8").write(prompt)
    key = ""
    s = open(os.path.expanduser("~/.dsh/.credentials.yaml"), encoding="utf-8").read()
    m = re.search(r"DEEPSEEK_API_KEY:\s*(\S+)", s)
    if m:
        key = m.group(1).strip().strip('"').strip("'")
    if not key:
        print("no DEEPSEEK_API_KEY; trying env")
        key = os.environ.get("DEEPSEEK_API_KEY", "")
    if not key:
        print("missing DEEPSEEK_API_KEY")
        return 2
    body = {
        "model": "deepseek-v4-pro",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2,
        "max_tokens": 12000,
    }
    req = urllib.request.Request(
        "https://api.deepseek.com/chat/completions",
        data=json.dumps(body).encode("utf-8"),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=420) as r:
            d = json.load(r)
        text = d["choices"][0]["message"]["content"]
        out = os.path.join(BASE, "gateB_v010_raw_reply.txt")
        open(out, "w", encoding="utf-8").write(text)
        print("OK", len(text), "chars ->", out)
        print("usage:", d.get("usage"))
        print("finish:", d["choices"][0].get("finish_reason"))
    except Exception as e:
        print("FAIL", repr(e)[:500])
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

# -*- coding: utf-8 -*-
"""Gate B re-review of the v0.14 manuscript (round-010 candidate 1).
Sends the full v0.14 manuscript plus the v0.13 Gate B P1/P2 list to
deepseek-v4-pro, writes gateB_v014_raw_reply.txt and gateB_v014_prompt.txt.
Key read at runtime, never logged."""
import json
import os
import re
import sys
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
MS = os.path.join(BASE, "Manuscript_draft_v0.14.md")

PRIOR = """The previous review (round 10, of v0.13) raised these items:
P1-1 Bring all 13 working-environment categories (or at least the eight leading ones) into a compact national benchmark table in the main text, with Wilson 95% intervals and denominator columns. Table S10 in the supplement is not enough while main-text Table 6 shows only three categories.
P1-2 Make the primary paired-difference estimator B1 lead consistently throughout the manuscript, including the first paragraph of the Discussion section 4 (which still reported full-sample A first and added B1 after), and label A as a sensitivity estimator.
P1-3 Compress the estimator and sensitivity narrative in the main text: Sections 2.3 and Results devote much space to sensitivity methods and dilute the main analysis; move the details to the Supplementary Material.
P2-1 Figure 5 is still a dense three-panel country dot plot after adding whiskers; consider small multiples or clearer separation of the two severity intervals.
P2-2 The Table 6 note should more explicitly flag the fatal denominator problems of DK and IE (13-category sum 15 and 4, reported total 32 and 29), currently easy to miss.
"""

REV_SUMMARY = """Revision note from the authors (v0.13 -> v0.14):
- P1-1: new main-text Table 7 gives the 2024 country-level shares of the eight leading working-environment categories (IND, SERV, PUB, CON, HLTH, AGR, HOM_IN, SPRT) for FAT and D_GE4 with Wilson 95% intervals and three denominator columns (reported total, 13-category sum, no-information share), all 28 countries; the other five categories and all 13 categories remain in Table S10. Section 3.2 cites Table 7.
- P1-2: Discussion section 4 first paragraph now leads with the primary B1 paired differences (+15.07, +9.60, -18.03 percentage points) and labels the full-sample A estimator as sensitivity (Section 4 second paragraph refers to the full-sample median estimator A).
- P1-3: Section 2.3 estimator and sensitivity definitions moved to new Supplementary Section S3; Section 3.5 sensitivity paragraph compressed from 3,352 to 2,320 characters while main numeric values stay in the text and Table 4.
- P2-2: Table 6 note now adds Denmark (reported total 32, 13-category sum 15, no-information share 53.1%) and Ireland (29, 4, 86.2%) denominator detail.
- P2-1: Figure 5 was not changed in this revision (noted as deferred).
"""

INVENTORY = """
--- VERIFIED SUBMISSION PACKAGE INVENTORY (files present in the submission folder) ---
Main manuscript: Manuscript_draft_v0.14.md (507 lines, 93,929 characters, 7 tables, 5 figure legends, 21 references, 200-word abstract)
Supplementary material: Eurostat_WorkEnv_Supplementary_Tables_S2_S9.md (29,180 bytes, 192 lines; Tables S2-S9, Supplementary Sections S1-S3)
Supplementary Table S10: Table_S10_country_level_all13_2024.md (44,773 bytes) and Table_S10_country_level_all13_2024.csv (43,844 bytes; 28 countries x 13 categories, FAT and D_GE4 panels, Wilson 95% intervals)
Table S1 codebook: Table_S1_codebook.md (24,769 bytes, 162 columns defined)
Table S1 Word: Eurostat_WorkEnv_Table_S1.docx (283,069 bytes, 6 parts, 341 data rows, landscape A4)
Table S1 PDF: Eurostat_WorkEnv_Table_S1.pdf (8,839,539 bytes, 31 pages, Word export)
STROBE checklist: STROBE_checklist_v0.13.md (29,489 bytes; not yet updated for v0.14)
Figures: figures/Figure1.png (647,130 bytes) and Figure1.tif (1,337,662); Figure2.png (547,355) and Figure2.tif (1,123,962); Figure3.png (765,425) and Figure3.tif (1,093,096); Figure4.png (626,938) and Figure4.tif (1,294,704); Figure5.png (943,085) and Figure5.tif (2,545,938)
Public repository: https://github.com/wangchengxuanjunhui/eurostat-esaw-work-environment (119 files at v0.13 snapshot; not yet synced to v0.14)
"""

PROMPT_HEAD = """You are an adversarial peer reviewer for the journal Safety Science (Elsevier, SCI(E), safety science/engineering). \
You reviewed v0.1, v0.2, v0.4, v0.5, v0.6, v0.7, v0.8, v0.10 and v0.13 of this manuscript before; the authors now submit v0.14, which states it revises v0.13 in response to the tenth review (the v0.13 review). \
Be concrete, terse, and evidence-grounded; do not invent literature or numbers. English only.

Answer the FOUR gate questions explicitly, each in 2-4 sentences:
1. Contribution in one sentence: is it supported by the evidence actually shown?
2. How much stronger is it than the simplest reasonable benchmark (e.g. a plain table of national working-environment shares by severity), and does the main analysis contain the appropriate comparison?
3. Do the conclusions exceed what the evidence supports (especially any causal, policy, "first", or "prevention priority" claim)?
4. Would Safety Science send it for review / accept its scope, and what would reviewers demand?

Then, for each P0/P1/P2 item of the previous review listed below, state whether v0.14 resolves it (Yes / Partly / No) with the section or table that shows it.
Then list NEW or REMAINING problems as P0 (must fix before submission), P1 (should fix), P2 (nice to have), each item tight.
Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), and the top 3 concrete fixes.

Keep the whole answer under 1100 words. Structure:
## Verdict
## Answers to four gate questions
## Response to prior P0/P1/P2 items
## New or remaining P0 / P1 / P2 items
## Top 3 fixes

--- PREVIOUS REVIEW ITEMS (of v0.13) ---
""" + PRIOR + "\n--- WHAT CHANGED FROM v0.13 TO v0.14 (author note, verify against the manuscript) ---\n" + REV_SUMMARY + """
--- MANUSCRIPT (v0.14) ---
"""


def main():
    ms = open(MS, encoding="utf-8").read()
    prompt = PROMPT_HEAD + ms + INVENTORY
    open(os.path.join(BASE, "gateB_v014_prompt.txt"), "w", encoding="utf-8").write(prompt)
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
        out = os.path.join(BASE, "gateB_v014_raw_reply.txt")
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

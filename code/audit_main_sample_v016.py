# -*- coding: utf-8 -*-
"""Main-sample label audit for Manuscript_draft_v0.16.md (Gate B v0.15 P0-1/P0-2).

Checks every country-count claim attached to 'main sample' against the Table 1
definitions: 2024 main D_GE4 25, main FAT 17, complete pairs 15; 2014 main
D_GE4 23, main FAT 17, complete pairs 17. Full valid sample: 2024 28/28 and
28 pairs; 2014 26/26 and 26 pairs; pooled 298 country-years in 29 countries.
Writes main_sample_label_audit_v016.json.
"""
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
S2 = BASE / "阶段2-Eurostat作业环境"
text = io.open(S3 / "Manuscript_draft_v0.16.md", encoding="utf-8").read()
R = json.load(open(S2 / "results_main_restricted_v09.json", encoding="utf-8"))
lines = text.split("\n")
fails = []


def need(cond, msg):
    if not cond:
        fails.append(msg)


# 1. Table 1 definitions vs JSON
need(R["main_composition"]["2024"]["D_GE4"]["n_countries"] == 25, "2024 main D_GE4 n != 25")
need(R["main_composition"]["2024"]["FAT"]["n_countries"] == 17, "2024 main FAT n != 17")
need(R["main_paired"]["2024"]["n_pairs"] == 15, "2024 main pairs != 15")
need(R["main_composition"]["2014"]["D_GE4"]["n_countries"] == 23, "2014 main D_GE4 n != 23")
need(R["main_composition"]["2014"]["FAT"]["n_countries"] == 17, "2014 main FAT n != 17")
need(R["main_paired"]["2014"]["n_pairs"] == 17, "2014 main pairs != 17")
need("| 2024 restricted main sample (primary) | clean_ge4 25 countries; clean_fat 17 countries; complete pairs 15 |" in text, "Table 1 2024 row")
need("| 2014 restricted main sample (primary) | clean_ge4 23 countries; clean_fat 17 countries; complete pairs 17 |" in text, "Table 1 2014 row")

# 2. forbidden label combinations from v0.15
forbidden = [
    "Among the FAT main-sample countries",
    "2014 main sample of 26 countries",
    "pooled main-sample composition",
    "Pooled main, break flags excluded",
]
for s in forbidden:
    need(s not in text, f"forbidden label remains: {s}")

# 3. corrected 2024 FAT range sentence uses only the 17 main FAT countries
fat17 = set(R["sets"]["2024"]["FAT"])
need(fat17 == {"AT", "BG", "CH", "CZ", "DE", "EL", "ES", "FR", "HU", "LT", "LV", "NL", "NO", "PL", "PT", "RO", "SK"}, "2024 FAT set")
country_names = {"Netherlands": "NL", "Norway": "NO", "Slovakia": "SK", "Lithuania": "LT",
                 "Latvia": "LV", "Greece": "EL", "Austria": "AT", "France": "FR"}
m = re.search(r"Among the 17 countries in the 2024 restricted main FAT sample, (.+?)\. With the official reported total", text)
need(m is not None, "P0-1 sentence anchor")
if m:
    seg = m.group(1)
    used = [v for k, v in country_names.items() if k in seg]
    need(len(used) == 8 and all(g in fat17 for g in used), f"P0-1 countries {used}")
    # obsolete full-sample names must not appear in the FAT range sentence
    for name in ["Iceland", "Cyprus", "Ireland", "Denmark", "Italy"]:
        need(name not in seg, f"P0-1 obsolete country {name} in FAT range sentence")

# 4. collect and classify every 'main sample' / 'main-sample' mention
mentions = []
for i, ln in enumerate(lines, 1):
    for mm in re.finditer(r".{0,90}(?:main sample|main-sample|main samples|main paired|complete-pair main).{0,90}", ln, re.I):
        s = mm.group(0)
        ok = True
        # wrong counts: 26/28/29/298 directly attached to main sample without full-valid qualifier
        if re.search(r"main[- ]sample of (26|28|29|298)", s):
            ok = False
        if re.search(r"(26|28|29|298) (?:countries|country-years|pairs)[^.]{0,40}main sample", s):
            ok = False
        mentions.append({"line": i, "ok": ok, "excerpt": s.strip()})
        need(ok, f"line {i} suspicious main sample count: {s.strip()}")

# 5. required corrected statements present
required = [
    "In the 2014 restricted main sample, the median D_GE4 shares in 23 countries",
    "the median FAT shares in 17 countries were 31.71%",
    "Table S5 shows the pooled composition of the full valid sample over 2014–2024.",
    "and 23 non-fatal and 17 fatal countries in the 2014 main sample (26 valid countries for each severity in the 2014 full valid sample).",
]
for s in required:
    need(s in text, f"missing corrected statement: {s[:60]}")

out = {
    "manuscript": "Manuscript_draft_v0.16.md",
    "definitions": {
        "2024": {"main_D_GE4": 25, "main_FAT": 17, "main_pairs": 15},
        "2014": {"main_D_GE4": 23, "main_FAT": 17, "main_pairs": 17},
        "full_valid": {"2024": "28/28, 28 pairs", "2014": "26/26, 26 pairs", "pooled": "298 country-years, 29 countries"},
    },
    "mentions_checked": len(mentions),
    "mentions": mentions,
    "fails": fails,
    "verdict": "PASS" if not fails else "FAIL",
}
json.dump(out, open(S3 / "main_sample_label_audit_v016.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({"mentions": len(mentions), "fails": len(fails), "verdict": out["verdict"], "fail_list": fails}, ensure_ascii=False))
if fails:
    raise SystemExit(1)

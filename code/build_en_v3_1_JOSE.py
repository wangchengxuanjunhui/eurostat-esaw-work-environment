# -*- coding: utf-8 -*-
"""Build Manuscript_en_v3.1_JOSE.md from v3: reconcile author wording with the
2026-12-27 authorship rule (Chengxuan Wang first author; Weihua Yang corresponding
author only) while keeping the manuscript double-anonymized. All replacements are
literal and asserted to occur exactly once; v3 is read-only and unchanged."""
import hashlib, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJ = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat作业环境")
V3 = PROJ / "Manuscript_en_v3_JOSE.md"
V31 = PROJ / "Manuscript_en_v3.1_JOSE.md"
OUT = HERE / "build_en_v3_1_JOSE_result.json"

raw = V3.read_bytes()
assert hashlib.sha256(raw).hexdigest() == "589c8ead26fe60a72b8e67935c99b8bae908cffb271d2e8b6e6bc082526315da"
src = raw.decode("utf-8")
t = src
REPL = [
    ("declaration of interest plural",
     "- **Declaration of interest:** The author declares no competing interests.",
     "- **Declaration of interest:** The authors declare no competing interests."),
    ("CRediT anonymized two roles",
     "- **CRediT authorship contribution statement:** Conceptualization; Data curation; Formal analysis; Methodology; Writing – original draft; Writing – review & editing: the sole author (anonymized for review).",
     "- **CRediT authorship contribution statement:** Conceptualization; Data curation; Formal analysis; Methodology; Writing – original draft: the first author (anonymized for review). Supervision; Writing – review & editing: the corresponding author (anonymized for review)."),
    ("AI declaration plural",
     "During the preparation of this work the author used an AI-based assistant to edit the language and to draft parts of the analysis code. After using this tool/service, the author reviewed and edited the content as needed and takes full responsibility for the content of the published article.",
     "During the preparation of this work the authors used an AI-based assistant to edit the language and to draft parts of the analysis code. After using this tool/service, the authors reviewed and edited the content as needed and take full responsibility for the content of the published article."),
]
for label, old, new in REPL:
    n = t.count(old)
    assert n == 1, (label, n)
    t = t.replace(old, new, 1)
assert "sole author" not in t
V31.write_bytes(t.encode("utf-8"))
raw2 = V31.read_bytes()
lf = t.replace("\r\n", "\n")
lines = lf.splitlines()
res = {
    "source": str(V3), "output": str(V31),
    "source_sha256": hashlib.sha256(src.encode("utf-8")).hexdigest(),
    "output_disk_sha256": hashlib.sha256(raw2).hexdigest(),
    "output_lf_sha256": hashlib.sha256(lf.encode("utf-8")).hexdigest(),
    "output_bytes": len(raw2), "output_chars_lf": len(lf), "output_chars_disk": len(t),
    "lines": len(lines),
    "replacements": [r[0] for r in REPL],
}
json.dump(res, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps(res, ensure_ascii=False, indent=2))

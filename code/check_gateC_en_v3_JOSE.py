# -*- coding: utf-8 -*-
"""Gate C mechanical check for Manuscript_en_v3_JOSE.md (gate_text + writing-gate + paper_quality_gate)."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
ST3 = ROOT / "论文流水线" / "阶段3-Eurostat作业环境"
MS = ST3 / "Manuscript_en_v3_JOSE.md"
GT = ST3 / "gate_text_en_v3_JOSE_gateC.txt"
WG = ROOT / "_src" / "round010_wrkenv" / "writing_gate_en_v3_JOSE.txt"
PQ = ST3 / "Quality_gate_report.md"
OUT = ROOT / "_src" / "round010_wrkenv" / "check_gateC_en_v3_JOSE_result.json"

raw = MS.read_bytes()
disk_sha = hashlib.sha256(raw).hexdigest()
text_raw = raw.decode("utf-8")
text = text_raw.replace("\r\n", "\n")
lf_sha = hashlib.sha256(text.encode("utf-8")).hexdigest()

checks = []
def chk(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": detail})

chk("manuscript_lines_475", len(text.splitlines()) == 475, str(len(text.splitlines())))
chk("manuscript_chars_92021", len(text) == 92021, str(len(text)))
chk("manuscript_lf_sha", lf_sha == "a3e747b509190726d0f7b7e96486fbd1f7033e15024be514a8eed8b9e1113f95", lf_sha[:16])
chk("manuscript_disk_sha_unchanged", disk_sha == "589c8ead26fe60a72b8e67935c99b8bae908cffb271d2e8b6e6bc082526315da", disk_sha[:16])

# identity / anonymization tokens (double-anonymized manuscript)
tokens = ["Chengxuan", "cumt", "orcid.org", "ORCID:", "China University", "Xuzhou", "School of Safety",
          "16263597", "wcx15905213607", "wangchengxuan", "github.com"]
for k in tokens:
    hits = [m.start() for m in re.finditer(re.escape(k), text, flags=re.I)]
    chk("anon_token_zero:" + k, len(hits) == 0, str(len(hits)))
# bare 'ORCID' appears only once, in the title-page pointer of the anonymized header note
orcid_occ = re.findall(r".{0,80}ORCID.{0,140}", text, flags=re.S)
chk("orcid_only_header_note", len(orcid_occ) == 1 and "title page" in orcid_occ[0], str(len(orcid_occ)))

# structure
refs = re.findall(r"^\d+\. ", text, flags=re.M)
chk("refs_25", len(refs) == 25, str(len(refs)))
tbls = re.findall(r"^### Table (\d+)\. ", text, flags=re.M)
chk("tables_6", tbls == ["1", "2", "3", "4", "5", "6"], str(tbls))
chk("figures_5", len(re.findall(r"\*\*Figure \d+\.", text)) == 5, str(len(re.findall(r"\*\*Figure \d+\.", text))))
chk("jose_selfcites_4", sum(1 for x in ["Ronconi", "Olcay", "Izci", "Goyal"] if x in text) == 4, "")

# gate_text
gt = GT.read_text(encoding="utf-8")
m = re.search(r"FAIL\s+(\d+)\s*/\s*WARN\s+(\d+)", gt)
chk("gate_text_parsed", bool(m), "")
if m:
    chk("gate_text_fail_0", int(m.group(1)) == 0, m.group(1))
    chk("gate_text_warn_0", int(m.group(2)) == 0, m.group(2))
chk("gate_text_deliverable", "可交付" in gt, "")

# writing-gate
wg = WG.read_text(encoding="utf-8")
chk("writing_gate_pass", "判定: **PASS**" in wg, "")
m2 = re.search(r"AI 率:\s*([0-9.]+)（([a-z]+)）", wg)
chk("writing_gate_ai_parsed", bool(m2), m2.group(0) if m2 else "")
if m2:
    chk("writing_gate_ai_lt_60", float(m2.group(1)) < 60, m2.group(1))
m3 = re.search(r"防御性命中:\s*(\d+)\s+AI 腔命中:\s*(\d+)", wg)
chk("writing_gate_defensive_parsed", bool(m3), m3.group(0) if m3 else "")
if m3:
    chk("writing_gate_cliche_0", int(m3.group(2)) == 0, m3.group(2))
    chk("writing_gate_defensive_1", int(m3.group(1)) == 1, m3.group(1))

# paper_quality_gate
pq = PQ.read_text(encoding="utf-8")
chk("paper_quality_pass", "结论：PASS" in pq, "")
chk("paper_quality_100", "总分：100/100" in pq, "")
chk("paper_quality_innovation_36", "创新性：40/40" in pq, "")

failed = [c for c in checks if not c["ok"]]
res = {
    "checks_total": len(checks),
    "checks_failed": len(failed),
    "failed": failed,
    "disk_sha256": disk_sha,
    "lf_sha256": lf_sha,
    "manuscript_chars": len(text),
    "manuscript_lines": len(text.splitlines()),
    "gate_text": m.group(0) if m else None,
    "writing_gate_verdict": "PASS" if "判定: **PASS**" in wg else "NOT_PASS",
    "writing_gate_ai": m2.group(1) + " " + m2.group(2) if m2 else None,
    "paper_quality_gate": "PASS 100/100" if "结论：PASS" in pq and "总分：100/100" in pq else "NOT_PASS",
    "checks": checks,
}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({k: res[k] for k in ("checks_total", "checks_failed", "failed", "disk_sha256", "lf_sha256",
                                       "gate_text", "writing_gate_verdict", "writing_gate_ai",
                                       "paper_quality_gate")}, ensure_ascii=False, indent=2))
raise SystemExit(0 if not failed else 1)

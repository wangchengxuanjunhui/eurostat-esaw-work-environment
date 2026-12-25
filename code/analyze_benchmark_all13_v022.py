# -*- coding: utf-8 -*-
"""Full 13-category benchmark contrast for Manuscript v0.22 (round-010 candidate 1).

Response to Gate B v0.21 P0-2: the benchmark paragraph of v0.21 compared
2024 restricted-main-sample country medians computed on the 13-category sum
denominator with the 2023 EU aggregate printed in the Statistics Explained
release (which uses the reported total as denominator).  This script
recomputes the 2023 EU27 aggregate from the same hsw_ph3_02 extraction
(EU27_2020, 2023, unit NR, sex T, age TOTAL, NACE TOTAL) on the SAME
13-category sum denominator for all 13 categories and both severities, and
pairs it with the 2024 restricted main-sample medians from
results_main_restricted_v09.json.  The reported-total-denominator shares are
stored for audit only (they must reproduce the v0.20 printed values:
D_GE4 IND 32.0, SERV 17.8, PUB 10.2, CON 10.2).
"""
import json
from pathlib import Path

S1 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段1-Eurostat作业环境\_cache\hsw_ph3_02_NR_all.json")
S2 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat作业环境")
CATS = ["IND", "CON", "AGR", "SERV", "HLTH", "PUB", "HOM_IN", "SPRT", "AIR", "UNDGRD", "WTR", "HPR", "OTH"]
cache = json.load(open(S1, encoding="utf-8"))
dim, order, sizes, val = cache["dimension"], cache["id"], cache["size"], cache["value"]


def get(**kw):
    pos = []
    for name in order:
        if name in kw:
            pos.append(dim[name]["category"]["index"][kw[name]])
        else:
            pos.append(0)
    n = 0
    for s, i in zip(sizes, pos):
        n = n * s + i
    return val.get(str(n), 0)


R = json.load(open(S2 / "results_main_restricted_v09.json", encoding="utf-8"))
chk = {"fails": [], "assertions": 0}


def need(cond, msg):
    chk["assertions"] += 1
    if not cond:
        chk["fails"].append(msg)
    return cond


out = {
    "purpose": "v0.22 P0-2 full 13-category benchmark contrast, same 13-category sum denominator",
    "source": "hsw_ph3_02 NR_all cache (EU27_2020 2023) + results_main_restricted_v09.json (2024)",
    "denominator": "SUM13 for both the 2023 EU27 aggregate and the 2024 restricted-main-sample country medians",
    "rows": {},
}
for sev in ("D_GE4", "FAT"):
    counts = {c: get(freq="A", wrkenv=c, severity=sev, nace_r2="TOTAL", sex="T", age="TOTAL", unit="NR",
                     geo="EU27_2020", time="2023") for c in CATS}
    total = get(freq="A", wrkenv="TOTAL", severity=sev, nace_r2="TOTAL", sex="T", age="TOTAL", unit="NR",
                geo="EU27_2020", time="2023")
    ninfo = get(freq="A", wrkenv="NINFO", severity=sev, nace_r2="TOTAL", sex="T", age="TOTAL", unit="NR",
                geo="EU27_2020", time="2023")
    s13 = sum(counts.values())
    need(len(counts) == 13 and s13 > 0, f"{sev} EU27 2023 counts")
    rows = []
    for c in CATS:
        mc = R["main_composition"]["2024"][sev][c]
        med = mc["median"] * 100
        ci = [x * 100 for x in mc["ci95"]]
        eu_s13 = counts[c] * 100 / s13
        eu_tot = counts[c] * 100 / total
        diff = med - eu_s13
        lo, hi = ci[0] - eu_s13, ci[1] - eu_s13
        rows.append({
            "cat": c, "n": mc["n"], "median": round(med, 2), "ci": [round(ci[0], 2), round(ci[1], 2)],
            "eu_s13": round(eu_s13, 2), "eu_total_audit": round(eu_tot, 2), "diff": round(diff, 2),
            "shifted_ci": [round(lo, 2), round(hi, 2)],
            "excludes_zero": bool(lo > 0 or hi < 0),
        })
    out["rows"][sev] = {"eu27_total": total, "eu27_ninfo": ninfo, "eu27_s13": s13,
                        "eu27_counts": counts, "rows": rows}
    n_ex = sum(1 for r in rows if r["excludes_zero"])
    out["rows"][sev]["n_excludes_zero"] = n_ex
    out["rows"][sev]["n_includes_zero"] = 13 - n_ex

# audit: reported-total denominator reproduces the v0.20 printed D_GE4 values
aud = {(r["cat"],): r["eu_total_audit"] for r in out["rows"]["D_GE4"]["rows"]}
need(abs(aud[("IND",)] - 32.0) < 0.05, f"audit D_GE4 IND {aud[('IND',)]}")
need(abs(aud[("SERV",)] - 17.8) < 0.05, f"audit D_GE4 SERV {aud[('SERV',)]}")
need(abs(aud[("PUB",)] - 10.2) < 0.05, f"audit D_GE4 PUB {aud[('PUB',)]}")
need(abs(aud[("CON",)] - 10.2) < 0.05, f"audit D_GE4 CON {aud[('CON',)]}")
# the same-extraction 13-category-sum benchmark differs from the reported-total
# released aggregate for D_GE4 IND (36.44 vs 32.0), so the mixed-denominator
# comparison of v0.21 is replaced, not kept alongside.
need(abs(out["rows"]["D_GE4"]["rows"][0]["eu_s13"] - 36.44) < 0.02, "EU27 s13 IND 36.44")
# constraints used in the manuscript text
need(out["rows"]["D_GE4"]["n_includes_zero"] == 5, "D_GE4 includes zero 5")
need(out["rows"]["FAT"]["n_includes_zero"] == 6, "FAT includes zero 6")
need(out["rows"]["D_GE4"]["n_excludes_zero"] + out["rows"]["D_GE4"]["n_includes_zero"] == 13, "D_GE4 13")
need(out["rows"]["FAT"]["n_excludes_zero"] + out["rows"]["FAT"]["n_includes_zero"] == 13, "FAT 13")

json.dump(out, open(S2 / "results_benchmark_all13_v022.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
chk.update({"checks_total": chk["assertions"], "checks_failed": len(chk["fails"]),
            "D_GE4_excludes_zero": out["rows"]["D_GE4"]["n_excludes_zero"],
            "FAT_excludes_zero": out["rows"]["FAT"]["n_excludes_zero"]})
json.dump(chk, open(S2 / "results_benchmark_all13_v022_check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in chk.items() if k != "fails"}, ensure_ascii=False))
print("FAILS:", len(chk["fails"]), chk["fails"])
if chk["fails"]:
    raise SystemExit(1)

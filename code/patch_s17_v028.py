# -*- coding: utf-8 -*-
"""Patch Supplementary Table S17 note for manuscript v0.28 (Gate B v0.27 P2-1).

Defines the shifted 95% interval method (country-level cluster bootstrap percentile
interval of the country median shifted by minus the EU27 aggregate) and states that
the intervals are descriptive, not formal tests.
"""
import io
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "论文流水线"
S3 = BASE / "阶段3-Eurostat作业环境"
p = S3 / "Eurostat_WorkEnv_Supplementary_Table_S17.md"
text = io.open(p, encoding="utf-8").read()

OLD = "Shifted CI = the country-median bootstrap 95% CI shifted by minus the EU27 aggregate value. "
NEW = ("Shifted CI = the country-level cluster bootstrap percentile 95% CI of the country median "
       "(2,000 country resamples, seed 20261224) shifted by minus the EU27 aggregate value; "
       "it describes the position of the country median relative to the fixed EU27 aggregate and is "
       "not a formal test. ")
assert text.count(OLD) == 1, text.count(OLD)
text = text.replace(OLD, NEW, 1)

OLD2 = "Shifted intervals that include zero do not indicate equivalence or no difference."
NEW2 = ("Shifted intervals that include zero do not indicate equivalence or no difference; "
        "the shifted intervals are descriptive uncertainty summaries and are not a formal test.")
assert text.count(OLD2) == 1, text.count(OLD2)
text = text.replace(OLD2, NEW2, 1)

assert text.count("not a formal test") == 2
assert text.count("it describes the position of the country median relative to the fixed EU27 aggregate") == 1
io.open(p, "w", encoding="utf-8").write(text)
print("patched S17", len(text))

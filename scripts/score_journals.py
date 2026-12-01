#!/usr/bin/env python3
"""D.4 weighted scoring of journals passing hard filters."""
import pandas as pd
from pathlib import Path
R = Path(__file__).resolve().parents[1] / "journal_selection"
W = dict(scope_fit=.30, speed=.20, jif_rank=.20, similarity=.15, reviewer_risk=.15)
s = pd.read_csv(R / "scores.csv")
s["weighted"] = sum(s[k] * w for k, w in W.items()).round(2)
s = s.sort_values("weighted", ascending=False)
s.to_csv(R / "scores_weighted.csv", index=False)
print(s[["nlm_ta"] + list(W) + ["weighted"]].to_string(index=False))

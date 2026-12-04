#!/usr/bin/env python3
"""Positive control for H2 (post hoc, after review cycle 2): how large must truth revisions be before the
R2 - R1 MAE contrast for persistence detects them?

Uses the stored locked-test persistence predictions (no refit; a post hoc re-read of stored predictions).
For a random fraction f of forecast cells, the R2 truth is shifted by +/- delta pp (random sign) relative to the
R1 truth; the R2 forecast is left as stored. For each (f, delta) we run S simulations and record the mean
R2 - R1 MAE difference and whether its 95% country-cluster bootstrap interval excludes zero.
-> results/positive_control.json
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
SEED, B, S = 20261201, 500, 50
rp = pd.read_csv(ROOT / "results/a4_release_predictions_full.csv.gz", dtype={"country": str})
rp = rp[(rp.split == "test") & (rp.model == "M1_persistence")]
k = ["country", "group", "target"]
r1 = rp[rp.regime == "R1"].set_index(k)[["pred", "truth"]]
r2 = rp[rp.regime == "R2"].set_index(k)[["pred", "truth"]]
j = r1.join(r2, lsuffix="_1", rsuffix="_2", how="inner").reset_index()
ae1 = (j.pred_1 - j.truth_1).abs().values
cidx = j.country.astype("category").cat.codes.values; nc = cidx.max() + 1
rng = np.random.default_rng(SEED)
def boot_ci(diff):
    s = np.bincount(cidx, weights=diff, minlength=nc); n = np.bincount(cidx, minlength=nc)
    w = rng.multinomial(nc, np.ones(nc) / nc, size=B)
    v = (w @ s) / (w @ n)
    return np.percentile(v, [2.5, 97.5])
base = (j.pred_2 - j.truth_2).abs().values - ae1
out = dict(n=int(len(j)), observed=dict(diff=float(base.mean()), ci=[float(x) for x in boot_ci(base)]), grid=[])
for f in [0.01, 0.02, 0.05, 0.10, 0.20]:
    for d in [1.0, 2.0, 5.0]:
        diffs, det = [], 0
        for _ in range(S):
            hit = rng.random(len(j)) < f
            t2 = j.truth_2.values + hit * d * rng.choice([-1, 1], len(j))
            diff = np.abs(j.pred_2.values - t2) - ae1
            lo, hi = boot_ci(diff); diffs.append(diff.mean()); det += (lo > 0) or (hi < 0)
        out["grid"].append(dict(fraction=f, delta_pp=d, mean_diff=float(np.mean(diffs)), detect_share=det / S))
        print(f, d, round(np.mean(diffs), 3), det / S)
(ROOT / "results/positive_control.json").write_text(json.dumps(out, indent=1))

"""Cluster bootstrap over countries (PREREGISTRATION §5)."""
from __future__ import annotations
import numpy as np
import pandas as pd

SEED = 20261201
B = 2000

def cluster_boot(df: pd.DataFrame, stat, cluster: str = "country", b: int = B, seed: int = SEED, return_samples: bool = False):
    """Return (estimate, lo, hi) percentile 95% CI resampling clusters with replacement."""
    est = stat(df)
    groups = {k: g for k, g in df.groupby(cluster)}
    keys = np.array(list(groups))
    rng = np.random.default_rng(seed)
    vals = []
    for _ in range(b):
        pick = rng.choice(keys, size=len(keys), replace=True)
        vals.append(stat(pd.concat([groups[k] for k in pick], ignore_index=True)))
    vals = np.asarray(vals, dtype=float)
    out = (float(est), float(np.nanpercentile(vals, 2.5)), float(np.nanpercentile(vals, 97.5)))
    return out + (vals,) if return_samples else out

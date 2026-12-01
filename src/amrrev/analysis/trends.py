"""A3 real-time vs latest trend flags (Cochran-Armitage test for trend over 4 data years)."""
from __future__ import annotations
import numpy as np
import pandas as pd
from scipy.stats import norm

def cochran_armitage(r: np.ndarray, n: np.ndarray, x: np.ndarray) -> float:
    """Two-sided p-value of the Cochran-Armitage test for linear trend in proportions r/n over scores x."""
    N, R = n.sum(), r.sum()
    p = R / N
    if p in (0, 1):
        return 1.0
    xbar = (n * x).sum() / N
    t = (x * (r - n * p)).sum()
    var = p * (1 - p) * ((n * (x - xbar) ** 2).sum())
    if var <= 0:
        return 1.0
    return float(2 * norm.sf(abs(t / np.sqrt(var))))

def classify(sub: pd.DataFrame, years, alpha=0.05, min_n=10):
    s = sub.set_index("t").reindex(years)
    if s["n_tested"].isna().any() or s["n_r"].isna().any() or (s["n_tested"] < min_n).any():
        return None
    r, n, x = s["n_r"].to_numpy(float), s["n_tested"].to_numpy(float), np.asarray(years, float)
    pval = cochran_armitage(r, n, x)
    if pval >= alpha:
        return "none"
    slope = np.polyfit(x, r / n, 1)[0]
    return "increasing" if slope > 0 else "decreasing"

def a3_flags(w: pd.DataFrame, releases=range(2017, 2025), window: int = 4) -> pd.DataFrame:
    latest = int(w["v"].max())
    lw = w[w["v"] == latest]
    rows = []
    for v in releases:
        years = list(range(v - window + 1, v + 1))
        rt = w[(w["v"] == v) & w["t"].isin(years)]
        fl = lw[lw["t"].isin(years)]
        for (c, g), sub in rt.groupby(["country", "group"]):
            a = classify(sub, years)
            b = classify(fl[(fl["country"] == c) & (fl["group"] == g)], years)
            if a is None or b is None:
                continue
            rows.append(dict(v=v, country=c, group=g, realtime=a, latest=b))
    return pd.DataFrame(rows)

def kappa(a: pd.Series, b: pd.Series) -> float:
    cats = sorted(set(a) | set(b))
    po = float((a == b).mean())
    pe = sum(float((a == k).mean()) * float((b == k).mean()) for k in cats)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0

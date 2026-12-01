"""A1 revision distributions, A2 mechanisms, O3 appearance/disappearance."""
from __future__ import annotations
import numpy as np
import pandas as pd
from ..statistics.bootstrap import cluster_boot

def primary_cells(rev: pd.DataFrame, min_n: int = 10, years=(2014, 2024)) -> pd.DataFrame:
    r = rev[(rev["t"] >= years[0]) & (rev["t"] <= years[1]) & rev["pct_r_first"].notna()]
    if min_n:
        r = r[r["n_tested_first"] >= min_n]
    return r

def a1_summary(r: pd.DataFrame, b: int = 2000) -> dict:
    x = r[r["delta"].notna()]
    ad = x["delta"].abs()
    out = dict(n_cells=int(len(x)), n_countries=int(x["country"].nunique()), n_groups=int(x["group"].nunique()),
               median_abs=float(ad.median()), q1_abs=float(ad.quantile(.25)), q3_abs=float(ad.quantile(.75)),
               p90_abs=float(ad.quantile(.9)), p99_abs=float(ad.quantile(.99)), max_abs=float(ad.max()),
               share_exact_zero=float((ad < 1e-9).mean()))
    for thr in (1, 2, 5):
        e, lo, hi = cluster_boot(x, lambda d, t=thr: float((d["delta"].abs() > t).mean()), b=b)
        out[f"share_gt{thr}pp"] = dict(est=e, lo=lo, hi=hi)
    e, lo, hi = cluster_boot(x, lambda d: float(d["delta"].mean()), b=b)
    out["mean_delta"] = dict(est=e, lo=lo, hi=hi)
    y = x[x["delta_1y"].notna()]
    e, lo, hi = cluster_boot(y, lambda d: float((d["delta_1y"].abs() > 1).mean()), b=b)
    out["share_gt1pp_1y"] = dict(est=e, lo=lo, hi=hi, n=int(len(y)))
    n = x[x["rel_n"].notna() & np.isfinite(x["rel_n"])]
    out["rel_n_median"] = float(n["rel_n"].median())
    out["share_n_changed_gt5pct"] = float((n["rel_n"].abs() > .05).mean())
    out["share_within_1pp"] = float((ad <= 1).mean())
    return out

def a1_by(r: pd.DataFrame, by: str) -> pd.DataFrame:
    x = r[r["delta"].notna()]
    g = x.groupby(by)
    return pd.DataFrame(dict(n=g.size(), median_abs=g["delta"].apply(lambda s: s.abs().median()),
                             share_gt1pp=g["delta"].apply(lambda s: (s.abs() > 1).mean()),
                             mean_delta=g["delta"].mean())).reset_index()

def o3_presence(rev: pd.DataFrame, w: pd.DataFrame, years=(2014, 2024)) -> dict:
    """Disappearance: %R in first release, missing in latest. Appearance: missing in first, present in latest."""
    latest = int(w["v"].max())
    key = ["country", "group", "t"]
    f = w[(w["v"] == w["t"]) & w["t"].between(*years)].set_index(key)["pct_r"]
    l = w[(w["v"] == latest) & w["t"].between(*years)].set_index(key)["pct_r"]
    j = pd.concat([f.rename("first"), l.rename("latest")], axis=1)
    return dict(n_union=int(len(j)), disappeared=int((j["first"].notna() & j["latest"].isna()).sum()),
                appeared=int((j["first"].isna() & j["latest"].notna()).sum()))

def a2_crosstab(r: pd.DataFrame) -> dict:
    x = r[r["delta"].notna() & r["rel_n"].notna()]
    big = x["delta"].abs() > 1
    nch = x["rel_n"].abs() > .05
    return {f"rev{int(a)}_nchg{int(b)}": int(((big == a) & (nch == b)).sum()) for a in (0, 1) for b in (0, 1)}

def a2_model(r: pd.DataFrame) -> pd.DataFrame:
    """Mixed-effects logistic P(|delta|>1) with country random intercept (Bayesian binomial GLMM, VB fit)."""
    from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM
    x = r[r["delta"].notna()].copy()
    x["y"] = (x["delta"].abs() > 1).astype(int)
    x["log_n"] = np.log(x["n_tested_first"])
    x["post2019"] = (x["t"] >= 2019).astype(int)
    m = BinomialBayesMixedGLM.from_formula("y ~ log_n + post2019 + years_since_first + C(pathogen)",
                                           {"country": "0 + C(country)"}, x)
    f = m.fit_vb()
    k = len(f.fe_mean)
    names = m.exog_names
    return pd.DataFrame(dict(term=names, log_or=f.fe_mean, sd=f.fe_sd[:k],
                             OR=np.exp(f.fe_mean), lo=np.exp(f.fe_mean - 1.96 * f.fe_sd[:k]),
                             hi=np.exp(f.fe_mean + 1.96 * f.fe_sd[:k])))

"""Amendment v2 analyses: U1 decision-level stability, U2 FWD-AMR replication, U4 sampling-noise floor."""
from __future__ import annotations
import numpy as np
import pandas as pd
from scipy.stats import norm, spearmanr
from ..statistics.bootstrap import cluster_boot
from ..data.vintages import revision_table
from . import revisions as RV, trends as TR

CLASSES = [0, 1, 5, 10, 25, 50, 100.0001]

def u1_map_classes(r: pd.DataFrame, b=2000) -> dict:
    x = r[r["delta"].notna()].copy()
    c1 = pd.cut(x["pct_r_first"], CLASSES, right=False); c2 = pd.cut(x["pct_r_latest"], CLASSES, right=False)
    x["changed"] = (c1.astype(str) != c2.astype(str))
    e, lo, hi = cluster_boot(x, lambda d: float(d["changed"].mean()), b=b)
    return dict(n=int(len(x)), share_class_changed=dict(est=e, lo=lo, hi=hi), n_changed=int(x["changed"].sum()))

def u1_rankings(r: pd.DataFrame, min_countries=10) -> dict:
    rows = []
    for (g, t), d in r[r["delta"].notna()].groupby(["group", "t"]):
        if len(d) < min_countries:
            continue
        rho = spearmanr(d["pct_r_first"], d["pct_r_latest"])[0]
        top1 = set(d.nlargest(5, "pct_r_first")["country"]); top2 = set(d.nlargest(5, "pct_r_latest")["country"])
        rows.append(dict(group=g, t=t, n=len(d), rho=rho, top5_changed=top1 != top2))
    x = pd.DataFrame(rows)
    if x.empty:
        return dict(n_group_years=0)
    return dict(n_group_years=int(len(x)), median_rho=float(x["rho"].median()), min_rho=float(x["rho"].min()),
                share_top5_changed=float(x["top5_changed"].mean()), n_top5_changed=int(x["top5_changed"].sum()))

def fwd_wide(tidy: pd.DataFrame) -> pd.DataFrame:
    t = tidy[~tidy["release"].str.startswith("CURRENT")].copy()
    t["v"] = t["release"].str[:4].astype(int)
    t["value"] = pd.to_numeric(t["value"], errors="coerce")
    w = t.pivot_table(index=["v", "country", "population", "year"], columns="kind", values="value", aggfunc="first").reset_index()
    w.columns.name = None
    w = w.rename(columns={"population": "group", "year": "t"})
    w["n_r"] = np.round(w["pct_r"] * w["n_tested"] / 100)
    w["pathogen"] = w["group"].str.split("|").str[0]
    return w

def u2_fwd(tidy: pd.DataFrame, b=2000) -> dict:
    w = fwd_wide(tidy)
    rev = revision_table(w)
    prim = RV.primary_cells(rev, min_n=10, years=(2019, 2020))
    hist = RV.primary_cells(revision_table(w, base_release=2019), min_n=10, years=(2013, 2018))
    out = dict(releases=sorted(w["v"].unique().tolist()), primary=RV.a1_summary(prim, b=b),
               historical=RV.a1_summary(hist, b=b), by_pathogen=RV.a1_by(prim, "pathogen").to_dict("records"))
    fl = TR.a3_flags(w, releases=[2019, 2020])
    if len(fl):
        fl["changed"] = fl["realtime"] != fl["latest"]
        e, lo, hi = cluster_boot(fl, lambda x: float(x["changed"].mean()), b=b)
        out["a3"] = dict(n=int(len(fl)), share_reclassified=dict(est=e, lo=lo, hi=hi), kappa=TR.kappa(fl["realtime"], fl["latest"]))
    return out

def u4_noise(w: pd.DataFrame, years=(2015, 2024), b=2000) -> dict:
    latest = int(w["v"].max())
    lw = w[(w["v"] == latest) & w["n_tested"].notna() & w["n_r"].notna() & (w["n_tested"] >= 10)]
    a = lw[["country", "group", "pathogen", "t", "n_tested", "n_r"]]
    j = a.merge(a.assign(t=a["t"] - 1), on=["country", "group", "pathogen", "t"], suffixes=("1", "2"))
    j = j[j["t"].between(years[0] - 1, years[1] - 1)]
    p1, p2 = j["n_r1"] / j["n_tested1"], j["n_r2"] / j["n_tested2"]
    p = (j["n_r1"] + j["n_r2"]) / (j["n_tested1"] + j["n_tested2"])
    se = np.sqrt(p * (1 - p) * (1 / j["n_tested1"] + 1 / j["n_tested2"]))
    j["obs_abs"] = 100 * (p2 - p1).abs()
    j["exp_abs_noise"] = 100 * np.sqrt(2 / np.pi) * se
    z = np.where(se > 0, (p2 - p1) / se.replace(0, np.nan), 0)
    j["signif"] = np.abs(np.nan_to_num(z)) > 1.96
    e, lo, hi = cluster_boot(j, lambda d: float(d["signif"].mean()), b=b)
    # minimum detectable change (80% power, two-sided 0.05) in the latest data year, assuming equal n in two years
    last = a[a["t"] == a["t"].max()].copy()
    pp = (last["n_r"] / last["n_tested"]).clip(0.005, 0.995)
    from ..statistics.power import mdc as _mdc
    last["mdc_pp"] = [100 * _mdc(float(x), float(y)) for x, y in zip(pp, last["n_tested"])]
    last["n_quartile"] = pd.qcut(last["n_tested"], 4, labels=["Q1 (smallest)", "Q2", "Q3", "Q4 (largest)"])
    return dict(n_pairs=int(len(j)), mean_obs_abs_change=float(j["obs_abs"].mean()),
                mean_expected_abs_change_noise=float(j["exp_abs_noise"].mean()),
                ratio_noise_to_observed=float(j["exp_abs_noise"].mean() / j["obs_abs"].mean()),
                share_changes_significant=dict(est=e, lo=lo, hi=hi), latest_data_year=int(last["t"].max()),
                mdc_median_pp=float(last["mdc_pp"].median()), mdc_iqr=[float(last["mdc_pp"].quantile(.25)), float(last["mdc_pp"].quantile(.75))],
                mdc_by_pathogen=last.groupby("pathogen")["mdc_pp"].median().to_dict(),
                mdc_by_n_quartile=last.groupby("n_quartile", observed=True)["mdc_pp"].median().to_dict(),
                n_cells_latest_year=int(len(last)))

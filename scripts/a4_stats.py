#!/usr/bin/env python3
"""A4 statistics (PREREGISTRATION §5) from results/a4_release_predictions_full.csv.gz -> results/a4_stats.json."""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import kendalltau
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from amrrev.statistics.bootstrap import cluster_boot

def wis(d):
    y, m = d["truth"], d["pred"]
    s = 0.5 * (y - m).abs()
    for a, k in ((0.2, 80), (0.05, 95)):
        lo, hi = d[f"lo{k}"], d[f"hi{k}"]
        s = s + (a / 2) * ((hi - lo) + (2 / a) * (lo - y).clip(lower=0) + (2 / a) * (y - hi).clip(lower=0))
    return s / 2.5

def holm(p):
    p = np.asarray(p, float); o = np.argsort(p); m = len(p); adj = np.empty(m); run = 0
    for i, j in enumerate(o):
        run = max(run, (m - i) * p[j]); adj[j] = min(run, 1)
    return adj

def main(mode="full", b=2000):
    P = pd.read_csv(ROOT / f"results/a4_release_predictions_{mode}.csv.gz")
    seedsd = P.groupby(["split", "regime", "model", "seed"]).apply(lambda d: (d.pred - d.truth).abs().mean()).groupby(level=[0, 1, 2]).std().fillna(0)
    key = ["split", "regime", "model", "country", "group", "target"]
    A = P.groupby(key, as_index=False)[["pred", "truth", "lo80", "hi80", "lo95", "hi95"]].mean()  # seed-averaged (M7)
    A["ae"] = (A.pred - A.truth).abs(); A["wis"] = wis(A)
    A["cov80"] = (A.truth >= A.lo80) & (A.truth <= A.hi80); A["cov95"] = (A.truth >= A.lo95) & (A.truth <= A.hi95)
    out = {"per_model": [], "contrast_R2_minus_R1": [], "rank_agreement": {}}
    for (sp, rg, md), d in A.groupby(["split", "regime", "model"]):
        e, lo, hi = cluster_boot(d, lambda x: float(x.ae.mean()), b=b)
        out["per_model"].append(dict(split=sp, regime=rg, model=md, n=len(d), mae=e, mae_lo=lo, mae_hi=hi,
                                     mae_seed_sd=float(seedsd.get((sp, rg, md), 0)), rmse=float(np.sqrt((d.ae ** 2).mean())),
                                     wis=float(d.wis.mean()), cov80=float(d.cov80.mean()), cov95=float(d.cov95.mean())))
    for sp in A.split.unique():
        rows = []
        for md in A.model.unique():
            r1 = A[(A.split == sp) & (A.regime == "R1") & (A.model == md)].set_index(["country", "group", "target"])
            r2 = A[(A.split == sp) & (A.regime == "R2") & (A.model == md)].set_index(["country", "group", "target"])
            j = r1[["ae"]].join(r2[["ae"]], lsuffix="_r1", rsuffix="_r2", how="inner").reset_index()
            j["diff"] = j.ae_r2 - j.ae_r1
            e, lo, hi = cluster_boot(j, lambda x: float(x["diff"].mean()), b=b)
            rng = np.random.default_rng(20261201); keys = j.country.unique(); g = {k: v for k, v in j.groupby("country")}
            boots = np.array([pd.concat([g[k] for k in rng.choice(keys, len(keys))])["diff"].mean() for _ in range(b)])
            p = float(min(1, 2 * min((boots <= 0).mean(), (boots >= 0).mean())))
            rows.append(dict(split=sp, model=md, n_paired=len(j), diff=e, lo=lo, hi=hi, p_boot=p))
        adj = holm([r["p_boot"] for r in rows])
        for r, a in zip(rows, adj): r["p_holm"] = float(a)
        out["contrast_R2_minus_R1"] += rows
        pm = pd.DataFrame([r for r in out["per_model"] if r["split"] == sp]).pivot(index="model", columns="regime", values="mae")
        out["rank_agreement"][sp] = {f"{a}_vs_{c}": float(kendalltau(pm[a], pm[c])[0]) for a, c in (("R1", "R2"), ("R1", "R3"), ("R2", "R3"))}
        out["rank_agreement"][sp]["best_model"] = {rg: str(pm[rg].idxmin()) for rg in pm.columns}
    (ROOT / "results/a4_stats.json").write_text(json.dumps(out, indent=2))
    print(pd.DataFrame(out["per_model"]).round(3).to_string()); print(pd.DataFrame(out["contrast_R2_minus_R1"]).round(4).to_string()); print(out["rank_agreement"])

if __name__ == "__main__":
    main(*(sys.argv[1:2] or ["full"]))

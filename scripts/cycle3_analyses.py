#!/usr/bin/env python3
"""Analyses added after AI-simulated review cycle 3 (post hoc). -> results/cycle3.json
1 revisions vs the sampling uncertainty of the first-release estimate itself (binomial 95% CI half-width)
2 mean revision with indicator and two-way (country x indicator) resampling
3 upper bound for the large-change rate after the 2021 release (exact binomial, ignoring clustering)
4 Holm adjustment across all 14 pre-specified forecast contrasts (both periods together)
5 external-period targets whose truth is identical in R1 and R2 by construction (target 2025)
6 positive control, finer grid: random-sign and one-directional shifts, 200 simulations
7 revised cells with unchanged tested counts
"""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import beta
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from amrrev.statistics.bootstrap import SEED, B
out = {}
key = ["country", "group", "t"]
rv = pd.read_csv(ROOT / "results/runs/a1a3/16f052fb66/seed_0/revision_table.csv.gz", dtype={"country": str}, keep_default_na=False)
for c in rv.columns:
    if c not in ("country", "group", "pathogen"):
        rv[c] = pd.to_numeric(rv[c], errors="coerce")
prim = rv[rv.t.between(2014, 2024) & rv.pct_r_first.notna() & (rv.n_tested_first >= 10) & rv.delta.notna()].copy()
ad = prim.delta.abs()
# 1 sampling uncertainty of the published first-release estimate
p = prim.pct_r_first / 100; hw = 100 * 1.96 * np.sqrt(p * (1 - p) / prim.n_tested_first)
big = ad > 1
out["vs_ci_halfwidth"] = dict(n_changed=int((ad > 1e-6).sum()), changed_outside=int(((ad > 1e-6) & (ad > hw)).sum()),
                              n_big=int(big.sum()), big_outside=int((big & (ad > hw)).sum()),
                              median_hw_big=float(hw[big].median()))
# 2 mean revision with alternative clustering
def boot_mean(df, mode, b=B, seed=SEED):
    cs, gs = sorted(df.country.unique()), sorted(df.group.unique())
    ci, gi = df.country.map({c: i for i, c in enumerate(cs)}).values, df.group.map({g: i for i, g in enumerate(gs)}).values
    S = np.zeros((len(cs), len(gs))); N = np.zeros_like(S)
    np.add.at(S, (ci, gi), df.delta.values); np.add.at(N, (ci, gi), 1)
    rng = np.random.default_rng(seed); v = []
    for _ in range(b):
        wc = np.bincount(rng.integers(0, len(cs), len(cs)), minlength=len(cs)) if mode in ("country", "two-way") else np.ones(len(cs))
        wg = np.bincount(rng.integers(0, len(gs), len(gs)), minlength=len(gs)) if mode in ("indicator", "two-way") else np.ones(len(gs))
        W = np.outer(wc, wg); v.append((W * S).sum() / (W * N).sum())
    return [float(S.sum() / N.sum()), float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]
out["mean_revision"] = {m: boot_mean(prim, m) for m in ["country", "indicator", "two-way"]}
# 3 bound after 2021
hz = json.load(open(ROOT / "results/cycle1.json"))["hazard_since_2021_release"]
k, n = hz["gt1"], hz["n"]
out["late_rate"] = dict(k=k, n=n, rate=k / n, upper95=float(beta.ppf(0.975, k + 1, n - k)), lower95=float(beta.ppf(0.025, k, n - k + 1)) if k else 0.0)
# 4 Holm across all 14 contrasts
c = pd.DataFrame(json.load(open(ROOT / "results/statistics.json"))["a4_contrast_R2_minus_R1"]).sort_values("p_boot").reset_index(drop=True)
m = len(c); adj = np.maximum.accumulate([(m - i) * pv for i, pv in enumerate(c.p_boot)]); c["p_holm14"] = np.minimum(adj, 1)
out["holm14"] = c[["split", "model", "diff", "p_boot", "p_holm14"]].head(3).to_dict("records")
out["n_sig_holm14"] = int((c.p_holm14 < 0.05).sum())
# exposed-period: unadjusted intervals excluding zero (cycle1)
ex = json.load(open(ROOT / "results/cycle1.json"))["exposed_r2_minus_r1_all_models"]
out["exposed_excl_zero"] = sorted(md for md, v in ex.items() if v["all"]["hi"] < 0 or v["all"]["lo"] > 0)
# 5 external targets identical by construction
rp = pd.read_csv(ROOT / "results/a4_release_predictions_full.csv.gz", dtype={"country": str})
e = rp[(rp.split == "external") & (rp.model == "M1_persistence")]
e1 = e[e.regime == "R1"].set_index(["country", "group", "target"]); e2 = e[e.regime == "R2"].set_index(["country", "group", "target"])
jj = e1[["truth"]].join(e2[["truth"]], lsuffix="_1", rsuffix="_2", how="inner")
out["external_targets"] = dict(n=int(len(jj)), n_2025=int((jj.index.get_level_values("target") == 2025).sum()),
                               identical_truth=int(((jj.truth_1 - jj.truth_2).abs() < 1e-9).sum()))
# 6 positive control, finer grid
t = rp[(rp.split == "test") & (rp.model == "M1_persistence")]
r1 = t[t.regime == "R1"].set_index(["country", "group", "target"])[["pred", "truth"]]
r2 = t[t.regime == "R2"].set_index(["country", "group", "target"])[["pred", "truth"]]
j = r1.join(r2, lsuffix="_1", rsuffix="_2", how="inner").reset_index()
ae1 = (j.pred_1 - j.truth_1).abs().values
cidx = j.country.astype("category").cat.codes.values; nc = cidx.max() + 1
rng = np.random.default_rng(SEED)
def boot_ci(diff, b=400):
    s = np.bincount(cidx, weights=diff, minlength=nc); nn = np.bincount(cidx, minlength=nc)
    w = rng.multinomial(nc, np.ones(nc) / nc, size=b); v = (w @ s) / (w @ nn)
    return np.percentile(v, [2.5, 97.5])
grid = []
for mode in ["random_sign", "downward"]:
    for f in [0.002, 0.005, 0.01, 0.02, 0.05, 0.10]:
        for d in [1.0, 2.0, 5.0]:
            det = 0
            for _ in range(200):
                hit = rng.random(len(j)) < f
                sign = rng.choice([-1, 1], len(j)) if mode == "random_sign" else -np.ones(len(j))
                diff = np.abs(j.pred_2.values - (j.truth_2.values + hit * d * sign)) - ae1
                lo, hi = boot_ci(diff); det += (lo > 0) or (hi < 0)
            grid.append(dict(mode=mode, fraction=f, delta_pp=d, detect_share=det / 200))
out["positive_control_fine"] = dict(n=int(len(j)), sims=200, grid=grid)
# 7 revised cells with unchanged tested counts
rel = prim.rel_n.abs()
out["big_n_unchanged"] = dict(n_big=int(big.sum()), n_unchanged=int((big & (rel <= 1e-9)).sum()))
(ROOT / "results/cycle3.json").write_text(json.dumps(out, indent=1, default=float))
print(json.dumps({k: v for k, v in out.items() if k != "positive_control_fine"}, indent=1, default=float))
for g in grid: print(g)

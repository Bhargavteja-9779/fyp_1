#!/usr/bin/env python3
"""Analyses added after AI-simulated review cycle 1 (post hoc). -> results/cycle1.json"""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT))
from amrrev.data.vintages import load_tidy, wide_cells
from amrrev.statistics.bootstrap import cluster_boot
import run_all as RA
out = {}
w = wide_cells(load_tidy()); key = ["country", "group", "t"]
# 1 exposure-matched revision: share revised > 1 pp k releases after first release (k = 1..6), data years with that exposure
first = w[(w.v == w.t) & w.pct_r.notna() & (w.n_tested >= 10) & w.t.between(2014, 2024)].set_index(key)["pct_r"]
rows = []
for k in range(1, 7):
    later = w[(w.v == w.t + k)].set_index(key)["pct_r"]
    j = pd.concat([first.rename("f"), later.rename("l")], axis=1).dropna().reset_index()
    if len(j) == 0:
        continue
    j["big"] = (j.l - j.f).abs() > 1
    e, lo, hi = cluster_boot(j, lambda z: float(z.big.mean()))
    rows.append(dict(lag=k, n=int(len(j)), data_years=f"{int(j.t.min())}-{int(j.t.max())}", share=e, lo=lo, hi=hi))
out["revision_by_lag"] = rows
# same at lag 2 split by data-year period
later = w[(w.v == w.t + 2)].set_index(key)["pct_r"]
j = pd.concat([first.rename("f"), later.rename("l")], axis=1).dropna().reset_index(); j["big"] = (j.l - j.f).abs() > 1
out["lag2_by_period"] = {p: float(x.big.mean()) for p, x in j.groupby(np.where(j.t <= 2020, "2014-2020", "2021-2023"))}
# 2 exposed-period (targets 2016-2020) R2 - R1 for all seven models
sel = json.load(open(ROOT / "results/a4_selected_full.json"))
res = {}
for md in ["M1_persistence", "M2_mean3", "M3_lintrend", "M4_ets_damped", "M5_arima", "M6_eb_shrink", "M7_gbm"]:
    preds = {}
    for rg in ["R1", "R2"]:
        full = dict(exp="a4_dev", regime=rg, model=md, mode="full", **sel[f"{rg}|{md}"]["cfg"])
        ps = [pd.read_csv(RA.run_dir("a4_dev", full, s) / "predictions.csv.gz") for s in (range(10) if md == "M7_gbm" else [0])]
        p = pd.concat(ps).groupby(["country", "group", "target"], as_index=False)[["pred", "truth"]].mean()
        p["ae"] = (p.pred - p.truth).abs(); preds[rg] = p.set_index(["country", "group", "target"])
    jj = preds["R1"][["ae"]].join(preds["R2"][["ae"]], lsuffix="_1", rsuffix="_2", how="inner").reset_index()
    jj["diff"] = jj.ae_2 - jj.ae_1
    a = cluster_boot(jj, lambda z: float(z["diff"].mean()))
    pa = jj[jj.group.str.startswith("Pseudomonas aeruginosa")]
    b = cluster_boot(pa, lambda z: float(z["diff"].mean()))
    res[md] = dict(all=dict(diff=a[0], lo=a[1], hi=a[2], n=int(len(jj))), pa=dict(diff=b[0], lo=b[1], hi=b[2], n=int(len(pa))))
out["exposed_r2_minus_r1_all_models"] = res
out["exposed_max_abs_all"] = float(max(abs(v["all"]["diff"]) for v in res.values()))
out["exposed_ci_extreme_all"] = [float(min(v["all"]["lo"] for v in res.values())), float(max(v["all"]["hi"] for v in res.values()))]
out["exposed_pa_ci_extreme"] = [float(min(v["pa"]["lo"] for v in res.values())), float(max(v["pa"]["hi"] for v in res.values()))]
# 3 combined-resistance indicator: share of its large revisions with n change vs piperacillin; mean relative n change
rv = pd.read_csv(ROOT / "results/runs/a1a3/16f052fb66/seed_0/revision_table.csv.gz", dtype={"country": str}, keep_default_na=False,
                 na_values={c: [""] for c in ["pct_r_first", "n_tested_first", "delta", "rel_n"]})
prim = rv[rv.t.between(2014, 2024) & rv.pct_r_first.notna() & (rv.n_tested_first >= 10) & rv.delta.notna()]
for g, lab in [("Pseudomonas aeruginosa|Combined", "pa_combined"), ("Pseudomonas aeruginosa|PiperacillinTazobactam", "pa_pip")]:
    x = prim[prim.group.str.startswith(g) & (prim.delta.abs() > 1)]
    out[f"{lab}_median_rel_n"] = float(x.rel_n.median())
(ROOT / "results/cycle1.json").write_text(json.dumps(out, indent=1, default=float))
print(json.dumps(out, indent=1, default=float)[:2500])

# 4 verification of C1R05 claims
TOL = 1e-6
lat = int(w.v.max())
def step(group_prefix, a, b):
    A = w[(w.v == a) & w.group.str.startswith(group_prefix) & w.t.between(2014, a)].set_index(key)
    Bq = w[(w.v == b) & w.group.str.startswith(group_prefix) & w.t.between(2014, a)].set_index(key)
    j = A[["pct_r", "n_tested"]].join(Bq[["pct_r", "n_tested"]], lsuffix="_a", rsuffix="_b", how="inner").dropna()
    d = j.pct_r_b - j.pct_r_a; dn = (j.n_tested_b - j.n_tested_a) / j.n_tested_a
    return dict(n=int(len(j)), changed=int((d.abs() > TOL).sum()), gt1=int((d.abs() > 1).sum()), gt1_down=int((d < -1).sum()),
                n_changed=int((dn.abs() > TOL).sum()), n_larger=int((dn > TOL).sum()), median_rel_n=float(dn.median()), mean_d_gt1=float(d[d.abs() > 1].mean()) if (d.abs() > 1).any() else None)
out["pip_step_2018_2019"] = step("Pseudomonas aeruginosa|PiperacillinTazobactam", 2018, 2019)
out["comb_step_2020_2021"] = step("Pseudomonas aeruginosa|Combined", 2020, 2021)
out["others_step_2020_2021_nchanged_share"] = (lambda x: x["n_changed"] / x["n"])(step("Escherichia coli", 2020, 2021))
# country concentration of changed cells
prim2 = prim.copy(); prim2["changed"] = prim2.delta.abs() > TOL
cc = prim2.groupby("country").changed.agg(["mean", "sum", "size"]).sort_values("sum", ascending=False)
out["changed_top4"] = {c: dict(share=float(r["mean"]), n=int(r["sum"])) for c, r in cc.head(4).iterrows()}
out["changed_top4_share_of_all"] = float(cc.head(4)["sum"].sum() / cc["sum"].sum())
rest = prim2[~prim2.country.isin(cc.head(4).index)]
out["unchanged_excl_top4"] = float(1 - rest.changed.mean())
# headline excluding the two P. aeruginosa indicators
ex = prim[~(prim.group.str.contains("PiperacillinTazobactam") | prim.group.str.startswith("Pseudomonas aeruginosa|Combined"))]
out["excl_pa2"] = dict(n=int(len(ex)), gt1=float((ex.delta.abs() > 1).mean()), unchanged=float((ex.delta.abs() < TOL).mean()))
# tolerance sensitivity
out["unchanged_by_tol"] = {str(t): float((prim.delta.abs() < t).mean()) for t in (1e-9, 1e-6, 0.01, 0.1)}
# FWD withdrawals and large revisions
f = pd.read_csv(ROOT / "data/interim/fwd_vintages.csv.gz", dtype={"country": str}, keep_default_na=False, na_values={"value": [""]})
f = f[~f.release.str.startswith("CURRENT")].copy(); f["v"] = f.release.str[:4].astype(int); f["value"] = pd.to_numeric(f.value, errors="coerce")
fw = f.pivot_table(index=["v", "country", "population", "year"], columns="kind", values="value", aggfunc="first").reset_index()
F1 = fw[(fw.v == fw.year) & fw.year.between(2019, 2020) & fw.pct_r.notna() & (fw.n_tested >= 10)].set_index(["country", "population", "year"])
FL = fw[fw.v == 2021].set_index(["country", "population", "year"])
jf = F1[["pct_r"]].join(FL[["pct_r"]], rsuffix="_l", how="left")
out["fwd_primary_withdrawn"] = dict(n_first=int(len(jf)), withdrawn=int(jf.pct_r_l.isna().sum()))
wdp = jf[jf.pct_r_l.isna()].reset_index()
out["fwd_withdrawn_populations"] = wdp.population.str.split("|").str[-1].value_counts().head(4).to_dict()
H1 = fw[(fw.v == 2019) & fw.year.between(2013, 2018) & fw.pct_r.notna() & (fw.n_tested >= 10)].set_index(["country", "population", "year"])
jh = H1[["pct_r"]].join(FL[["pct_r"]], rsuffix="_l", how="left")
out["fwd_hist_withdrawn"] = dict(n=int(len(jh)), withdrawn=int(jh.pct_r_l.isna().sum()))
bigh = jh[(jh.pct_r_l - jh.pct_r).abs() > 1].reset_index()
out["fwd_hist_big_populations"] = bigh.population.value_counts().to_dict(); out["fwd_hist_big_up"] = int(((bigh.pct_r_l - bigh.pct_r) > 0).sum())
(ROOT / "results/cycle1.json").write_text(json.dumps(out, indent=1, default=float))
for k in ["pip_step_2018_2019", "comb_step_2020_2021", "others_step_2020_2021_nchanged_share", "changed_top4", "changed_top4_share_of_all", "unchanged_excl_top4", "excl_pa2", "unchanged_by_tol", "fwd_primary_withdrawn", "fwd_withdrawn_populations", "fwd_hist_withdrawn", "fwd_hist_big_populations", "fwd_hist_big_up", "lag2_by_period", "exposed_max_abs_all", "exposed_ci_extreme_all", "exposed_pa_ci_extreme"]:
    print(k, json.dumps(out[k], default=float)[:400])

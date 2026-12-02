#!/usr/bin/env python3
"""Analyses added during review rounds R1–R7 (post hoc; listed in Supplementary Table S1). -> results/review_r1.json"""
import glob, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
from scipy.stats import norm
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from amrrev.data.vintages import load_tidy, wide_cells, choose_releases, REGION
from amrrev.statistics.bootstrap import cluster_boot
from amrrev.analysis import trends as TR
TOL = 1e-6
B = 2000
out = {}
d = [x for x in glob.glob(str(ROOT / "results/runs/a1a3/*/seed_0")) if (lambda c: c["tag"] == "main" and c["mode"] == "full")(yaml.safe_load(open(x + "/config.yaml")))][0]
rv = pd.read_csv(Path(d) / "revision_table.csv.gz", dtype={"country": str}, keep_default_na=False, na_values={c: [""] for c in
                 ["pct_r_first", "n_tested_first", "n_r_first", "delta", "pct_r_latest", "n_tested_latest", "n_r_latest", "pct_r_second", "rel_n", "delta_1y", "n_tested_second", "n_r_second"]})
first = rv[rv.t.between(2014, 2024) & rv.pct_r_first.notna() & (rv.n_tested_first >= 10)].copy()
prim = first[first.delta.notna()].copy()
def boot(df, f): e, lo, hi = cluster_boot(df, f, b=B); return dict(est=e, lo=lo, hi=hi)
# 1 exact-equality with tolerance
out["share_unchanged_tol"] = float((prim.delta.abs() < TOL).mean())
# 2 per-group H1 by period, with country-cluster bootstrap CIs; direction
prim["big"] = prim.delta.abs() > 1
prim["period"] = np.where(prim.t <= 2020, "2014-2020", "2021-2024")
rows = []
for (g, per), x in prim.groupby(["group", "period"]):
    r = dict(group=g, period=per, n=int(len(x)), n_big=int(x.big.sum()), share_big=float(x.big.mean()),
             mean_delta=float(x.delta.mean()), mean_delta_big=float(x.loc[x.big, "delta"].mean()) if x.big.any() else None,
             share_big_down=float((x.loc[x.big, "delta"] < 0).mean()) if x.big.any() else None)
    if x.big.sum() >= 5:
        r["ci"] = boot(x, lambda z: float((z.delta.abs() > 1).mean()))
    rows.append(r)
out["by_group_period"] = rows
out["groups_over_10pct"] = [r for r in rows if r["share_big"] > 0.10]
pa = prim[prim.pathogen == "Pseudomonas aeruginosa"]
out["pa_share_of_big"] = float(pa.big.sum() / prim.big.sum())
out["period_share_big"] = {p: boot(x, lambda z: float((z.delta.abs() > 1).mean())) for p, x in prim.groupby("period")}
# 3 release events: cells changed between consecutive releases (same data year), latest-release definition
tidy = load_tidy(); w = wide_cells(tidy)
key = ["country", "group", "t"]
trans = []
vs = sorted(w.v.unique())
for a, b in zip(vs[:-1], vs[1:]):
    A = w[(w.v == a) & w.t.between(2014, a) & w.pct_r.notna()].set_index(key)["pct_r"]
    Bb = w[(w.v == b) & w.t.between(2014, a) & w.pct_r.notna()].set_index(key)["pct_r"]
    j = pd.concat([A.rename("a"), Bb.rename("b")], axis=1).dropna()
    dd = (j.b - j.a).abs()
    trans.append(dict(from_release=int(a), to_release=int(b), n=int(len(j)), share_changed=float((dd > TOL).mean()), share_gt1=float((dd > 1).mean()), n_gt1=int((dd > 1).sum())))
out["release_transitions"] = trans
# largest single jump release for cells revised >1pp
jumps = []
for _, c in prim[prim.big].iterrows():
    s = w[(w.country == c.country) & (w.group == c.group) & (w.t == c.t) & (w.v >= c.t)].sort_values("v")[["v", "pct_r"]].dropna()
    if len(s) > 1:
        dif = s.pct_r.diff().abs(); jumps.append(int(s.v.iloc[int(dif.values[1:].argmax()) + 1]))
out["big_revision_jump_release"] = pd.Series(jumps).value_counts().sort_index().to_dict()
# 4 withdrawal decomposition
wd = first[first.delta.isna()].copy()
lat = int(w.v.max())
latest_groups = set(w[w.v == lat].group.unique())
latest_min_n = float(w[(w.v == lat) & w.pct_r.notna()].n_tested.min())
min_n_by_release = w[w.pct_r.notna()].groupby("v").n_tested.min().to_dict()
wd["cause"] = np.select([~wd.group.isin(latest_groups), wd.n_tested_first < 20], ["group discontinued", "first-release n 10-19 (publication threshold)"], "other")
out["withdrawn_causes"] = wd.cause.value_counts().to_dict()
out["latest_release_min_n_with_pct"] = latest_min_n
out["min_n_with_pct_by_release"] = {int(k): float(v) for k, v in min_n_by_release.items()}
out["discontinued_groups"] = sorted(set(wd.loc[wd.cause == "group discontinued", "group"]))
# withdrawn cells with latest counts available (pct recomputed from counts)
lw = w[w.v == lat].set_index(key)
wd2 = wd.join(lw[["n_r", "n_tested"]].rename(columns={"n_r": "n_r_lat", "n_tested": "n_tested_lat"}), on=key)
wd2 = wd2[wd2.n_tested_lat.notna() & (wd2.n_tested_lat > 0) & wd2.n_r_lat.notna()]
wd2["delta_counts"] = 100 * wd2.n_r_lat / wd2.n_tested_lat - wd2.pct_r_first
allc = pd.concat([prim[["country", "delta"]], wd2[["country"]].assign(delta=wd2.delta_counts)])
out["incl_withdrawn_with_counts"] = dict(n_added=int(len(wd2)), share_gt1=boot(allc, lambda z: float((z.delta.abs() > 1).mean())))
out["worst_case_revised_or_withdrawn"] = float((prim.big.sum() + len(wd)) / len(first))
out["worst_case_excluding_administrative"] = float((prim.big.sum() + (wd.cause == "other").sum()) / (len(prim) + (wd.cause == "other").sum()))
# 5 alternative margins
se = np.sqrt((prim.pct_r_first / 100) * (1 - prim.pct_r_first / 100) / prim.n_tested_first) * 100
out["margins"] = {f"gt_{m}pp": float((prim.delta.abs() > m).mean()) for m in (0.25, 0.5, 1, 2, 5)}
out["margins"]["relative_gt10pct_of_first"] = float(((prim.delta.abs() / prim.pct_r_first.replace(0, np.nan)) > 0.10).mean())
out["margins"]["gt_1se"] = float((prim.delta.abs() > se.replace(0, np.nan)).mean())
out["margins"]["isolate_weighted_gt1pp"] = float((prim.n_tested_first * prim.big).sum() / prim.n_tested_first.sum())
# 6 per country
pc = prim.groupby("country").big.agg(["mean", "size", "sum"]).sort_values("mean", ascending=False)
out["by_country_top"] = {c: dict(share=float(r["mean"]), n=int(r["size"])) for c, r in pc.head(6).iterrows()}
out["by_country_range"] = [float(pc["mean"].min()), float(pc["mean"].max())]
out["n_countries_zero"] = int((pc["sum"] == 0).sum())
# 7 trend agreement among windows with a trend in either version; kappa CI
fl = TR.a3_flags(w)
fl["changed"] = fl.realtime != fl.latest
tr = fl[(fl.realtime != "none") | (fl.latest != "none")]
out["a3_any_trend"] = dict(n=int(len(tr)), share_changed=boot(tr, lambda z: float(z.changed.mean())))
kb = cluster_boot(fl, lambda z: TR.kappa(z.realtime, z.latest), b=B)
out["a3_kappa_ci"] = dict(est=kb[0], lo=kb[1], hi=kb[2])
# 8 variance share on z-scale with CI; expected share significant under no change
lwc = w[(w.v == lat) & w.n_tested.notna() & w.n_r.notna() & (w.n_tested >= 10)][["country", "group", "pathogen", "t", "n_tested", "n_r"]]
j = lwc.merge(lwc.assign(t=lwc.t - 1), on=["country", "group", "pathogen", "t"], suffixes=("1", "2"))
j = j[j.t.between(2014, 2023)]
p = (j.n_r1 + j.n_r2) / (j.n_tested1 + j.n_tested2)
sez = np.sqrt(p * (1 - p) * (1 / j.n_tested1 + 1 / j.n_tested2))
j = j[sez > 0].copy(); sez = sez[sez > 0]
j["z"] = (j.n_r2 / j.n_tested2 - j.n_r1 / j.n_tested1) / sez
vz = boot(j, lambda z: float(1 / np.var(z.z)))
out["variance_share_z"] = vz
out["var_z"] = float(np.var(j.z)); out["median_abs_z"] = float(np.median(np.abs(j.z)))
out["share_sig_expected_null"] = 0.05
# 9 MDC with overdispersion and by prevalence
ex = json.load(open(ROOT / "results/extra_r0.json"))
phi = ex["dispersion_median"]
last = lwc[lwc.t == lwc.t.max()].copy()
pp_ = (last.n_r / last.n_tested).clip(0.005, 0.995)
from amrrev.statistics.power import mdc as _mdc
mdc = pd.Series([100 * _mdc(float(x), float(y)) for x, y in zip(pp_, last.n_tested)], index=last.index)
out["mdc_overdispersed_median"] = float(np.nanmedian([100 * _mdc(float(x), float(y), phi=phi) for x, y in zip(pp_, last.n_tested)]))
out["mdc_by_prevalence"] = {k: float(np.median(mdc[m])) for k, m in [("p<2%", pp_ < .02), ("2-10%", (pp_ >= .02) & (pp_ < .10)), ("10-25%", (pp_ >= .10) & (pp_ < .25)), (">=25%", pp_ >= .25)]}
out["share_cells_p_lt_2pct"] = float((pp_ < .02).mean())
# 10 within-series step for P. aeruginosa groups at 2019->2020 vs other transitions (latest release)
jj = j.copy(); jj["d"] = 100 * (jj.n_r2 / jj.n_tested2 - jj.n_r1 / jj.n_tested1)
pa2 = jj[jj.pathogen == "Pseudomonas aeruginosa"]
out["pa_step_mean_by_transition"] = {f"{int(t)}->{int(t)+1}": float(x.d.mean()) for t, x in pa2.groupby("t")}
out["other_step_mean_2019_2020"] = float(jj[(jj.pathogen != "Pseudomonas aeruginosa") & (jj.t == 2019)].d.mean())
# 11 archive duplicates
rel = sorted(set(tidy.release))
def snap(code):
    x = tidy[(tidy.release == code) & tidy.measure_code.str.endswith(".R.PROPORTION")].set_index(["country", "population", "year"])["value"]
    return x
dups = {}
for a_, b_ in [("2017.AMR.YEARLY", "2017.AMR.YEARLY.v1"), ("2021.AMR.YEARLY.V1", "2021.AMR.YEARLY.V2"), ("2015.AMR.YEARLY", "2015.AMR.YEARLY.V1"), ("2018.AMR.YEARLY.V1", "2018.AMR.YEARLY.V2"), ("2023.AMR.YEARLY.V1", "CURRENT.AMR.YEARLY")]:
    A_, B_ = snap(a_), snap(b_)
    jn = pd.concat([A_.rename("a"), B_.rename("b")], axis=1)
    dups[f"{a_} vs {b_}"] = dict(only_a=int(jn.b.isna().sum() - (jn.a.isna() & jn.b.isna()).sum()), only_b=int(jn.a.isna().sum() - (jn.a.isna() & jn.b.isna()).sum()),
                                 differ=int(((jn.a - jn.b).abs() > TOL).sum()))
out["archive_version_comparison"] = dups
(ROOT / "results/review_r1.json").write_text(json.dumps(out, indent=1, default=float))
for k in ["share_unchanged_tol", "groups_over_10pct", "pa_share_of_big", "period_share_big", "release_transitions", "big_revision_jump_release", "withdrawn_causes", "latest_release_min_n_with_pct", "min_n_with_pct_by_release", "incl_withdrawn_with_counts", "worst_case_revised_or_withdrawn", "worst_case_excluding_administrative", "margins", "by_country_top", "n_countries_zero", "a3_any_trend", "a3_kappa_ci", "variance_share_z", "var_z", "mdc_overdispersed_median", "mdc_by_prevalence", "pa_step_mean_by_transition", "other_step_mean_2019_2020", "archive_version_comparison"]:
    print(k, "=", json.dumps(out[k], default=float)[:600])

# 12 composition of 'other' withdrawals; group-level presence in latest release for those cells
oth = wd[wd.cause == "other"]
out["withdrawn_other_by_pathogen"] = oth.pathogen.value_counts().to_dict()
out["withdrawn_other_by_group_top"] = oth.group.value_counts().head(4).to_dict()
present = w[w.v == lat].groupby(["country", "group"]).size()
out["withdrawn_other_series_absent_in_latest"] = int(sum((c, g) not in present.index for c, g in zip(oth.country, oth.group)))
# 13 forecasting: Holm across 12 model-vs-persistence contrasts; isolate-weighted MAE difference
P = pd.read_csv(ROOT / "results/a4_release_predictions_full.csv.gz")
Af = P.groupby(["split", "regime", "model", "country", "group", "target"], as_index=False)[["pred", "truth"]].mean()
Af["ae"] = (Af.pred - Af.truth).abs()
nn = w[w.v == w.t][["country", "group", "t", "n_tested"]].rename(columns={"t": "target"})
Af = Af.merge(nn, on=["country", "group", "target"], how="left")
rows = []
for sp in ["test", "external"]:
    base = Af[(Af.split == sp) & (Af.regime == "R1") & (Af.model == "M1_persistence")].set_index(["country", "group", "target"])[["ae"]]
    for md in sorted(Af.model.unique()):
        if md == "M1_persistence":
            continue
        jx = Af[(Af.split == sp) & (Af.regime == "R1") & (Af.model == md)].set_index(["country", "group", "target"])[["ae", "n_tested"]].join(base, rsuffix="_p", how="inner").reset_index().dropna()
        jx["diff"] = jx.ae - jx.ae_p
        e, lo, hi, bs = cluster_boot(jx, lambda z: float(z["diff"].mean()), b=B, return_samples=True)
        pval = float(min(1, 2 * min((bs <= 0).mean(), (bs >= 0).mean())))
        ew = float((jx["diff"] * jx.n_tested).sum() / jx.n_tested.sum())
        rows.append(dict(split=sp, model=md, diff=e, lo=lo, hi=hi, p=pval, weighted_diff=ew))
ps = np.array([r["p"] for r in rows]); order = np.argsort(ps); m_ = len(ps); adj = np.empty(m_); run = 0
for i, k in enumerate(order):
    run = max(run, (m_ - i) * ps[k]); adj[k] = min(run, 1)
for r, a_ in zip(rows, adj):
    r["p_holm"] = float(a_)
out["model_vs_persistence_holm"] = rows
out["equivalence_margin_pp"] = 0.1
st = json.load(open(ROOT / "results/statistics.json"))["a4_contrast_R2_minus_R1"]
out["r2r1_within_margin"] = bool(all(max(abs(r["lo"]), abs(r["hi"])) < 0.1 for r in st))
(ROOT / "results/review_r1.json").write_text(json.dumps(out, indent=1, default=float))
print(out["withdrawn_other_by_pathogen"], out["withdrawn_other_by_group_top"], out["withdrawn_other_series_absent_in_latest"])
print([(r["split"], r["model"], round(r["diff"], 3), round(r["p_holm"], 3), round(r["weighted_diff"], 3)) for r in rows], out["r2r1_within_margin"])

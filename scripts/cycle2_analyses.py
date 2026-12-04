#!/usr/bin/env python3
"""Analyses added after AI-simulated review cycle 2 (post hoc). -> results/cycle2.json
1 withdrawn cells: are counts still published in the latest release, and does %R recomputed from them differ?
2 revision shares by data-year period (2014-2017, 2018-2020, 2021-2024), incl. withdrawn-or-revised
3 alternative clustering: indicator bootstrap and two-way (country x indicator) bootstrap of the >1 pp share
4 trend windows: exposure defined by any difference between release v and latest in the window's counts
5 per-indicator R2-R1 for persistence on exposed development targets (piperacillin-tazobactam, combined)
6 retention by country; cells first appearing after their first release
"""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT))
from amrrev.data.vintages import load_tidy, wide_cells
from amrrev.statistics.bootstrap import cluster_boot, SEED, B
import run_all as RA

out = {}
key = ["country", "group", "t"]
rv = pd.read_csv(ROOT / "results/runs/a1a3/16f052fb66/seed_0/revision_table.csv.gz", dtype={"country": str}, keep_default_na=False)
for c in rv.columns:
    if c not in ("country", "group", "pathogen"):
        rv[c] = pd.to_numeric(rv[c], errors="coerce")
first = rv[rv.t.between(2014, 2024) & rv.pct_r_first.notna() & (rv.n_tested_first >= 10)].copy()
prim = first[first.delta.notna()].copy()
wd = first[first.pct_r_latest.isna()].copy()
out["n_first"], out["n_prim"], out["n_withdrawn"] = int(len(first)), int(len(prim)), int(len(wd))

# 1 withdrawn cells with counts in the latest release
wd["has_counts"] = wd.n_tested_latest.notna() & wd.n_r_latest.notna() & (wd.n_tested_latest > 0)
wd["pct_recomp"] = 100 * wd.n_r_latest / wd.n_tested_latest
wd["d_recomp"] = wd.pct_recomp - wd.pct_r_first
hc = wd[wd.has_counts]
out["withdrawn_counts"] = dict(with_counts=int(len(hc)), without_counts=int((~wd.has_counts).sum()),
                               recomp_within_1pp=int((hc.d_recomp.abs() <= 1).sum()), recomp_gt1=int((hc.d_recomp.abs() > 1).sum()),
                               recomp_exact=int((hc.d_recomp.abs() <= 0.05).sum()))
spn = wd.group.str.startswith("Streptococcus pneumoniae|Penicillin")
out["withdrawn_counts"]["by_pathogen_group"] = {g: dict(n=int(len(x)), with_counts=int(x.has_counts.sum()))
                                                for g, x in wd.groupby(np.where(spn, "S. pneumoniae penicillin", "other"))}
# path maximum (largest deviation at any later release) for retained cells
w = wide_cells(load_tidy())
wf = w.set_index(["v"] + key)["pct_r"]
fr = prim.set_index(key)["pct_r_first"]
later = w[(w.v > w.t)].merge(prim[key + ["pct_r_first"]], on=key)
later["dev"] = (later.pct_r - later.pct_r_first).abs()
pm = later.groupby(key).dev.max().reindex(fr.index).fillna(0)
prim = prim.set_index(key).assign(path_big=pm > 1).reset_index()
alt_bad = prim.path_big.sum() + (~wd.has_counts).sum() + (hc.d_recomp.abs() > 1).sum()
out["worst_case_counts_aware"] = float(alt_bad / len(first))
out["worst_case_counts_aware_n"] = int(alt_bad)

# 2 by data-year period
def period(t):
    return np.select([t <= 2017, t <= 2020], ["2014-2017", "2018-2020"], "2021-2024")
first = first.merge(prim[key + ["path_big"]], on=key, how="left")
first["wd"] = first.pct_r_latest.isna()
first["gt1"] = (first.delta.abs() > 1) & ~first.wd
first = first.merge(wd[key + ["has_counts", "d_recomp"]], on=key, how="left")
first["wd_or_gt1"] = first.wd | first.gt1
first["truly_gone_or_gt1"] = (first.wd & ~first.has_counts.fillna(False).astype(bool)) | (first.wd & (first.d_recomp.abs() > 1)) | first.gt1
first["per"] = period(first.t)
prim["per"] = period(prim.t)
rows = {}
for p in ["2014-2017", "2018-2020", "2021-2024"]:
    a = prim[prim.per == p]; f = first[first.per == p]
    g1 = cluster_boot(a, lambda z: float((z.delta.abs() > 1).mean()))
    g2 = cluster_boot(f, lambda z: float(z.wd_or_gt1.mean()))
    g3 = cluster_boot(f, lambda z: float(z.truly_gone_or_gt1.mean()))
    rows[p] = dict(n_retained=int(len(a)), gt1=g1, n_first=int(len(f)), wd_or_gt1=g2, gone_or_gt1=g3)
out["by_period"] = rows

# 3 alternative clustering of the >1 pp share
def boot_share(df, mode, b=B, seed=SEED):
    df = df.assign(big=(df.delta.abs() > 1).astype(float))
    cs, gs = sorted(df.country.unique()), sorted(df.group.unique())
    ci, gi = {c: i for i, c in enumerate(cs)}, {g: i for i, g in enumerate(gs)}
    S = np.zeros((len(cs), len(gs))); N = np.zeros_like(S)
    np.add.at(S, (df.country.map(ci).values, df.group.map(gi).values), df.big.values)
    np.add.at(N, (df.country.map(ci).values, df.group.map(gi).values), 1)
    rng = np.random.default_rng(seed); v = []
    for _ in range(b):
        wc = np.bincount(rng.integers(0, len(cs), len(cs)), minlength=len(cs)) if mode in ("country", "two-way") else np.ones(len(cs))
        wg = np.bincount(rng.integers(0, len(gs), len(gs)), minlength=len(gs)) if mode in ("indicator", "two-way") else np.ones(len(gs))
        W = np.outer(wc, wg); v.append((W * S).sum() / (W * N).sum())
    return [float(S.sum() / N.sum()), float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]
out["gt1_clustering"] = {m: boot_share(prim, m) for m in ["country", "indicator", "two-way"]}
out["n_indicators_prim"] = int(prim.group.nunique())
pa2 = prim.group.str.startswith("Pseudomonas aeruginosa|PiperacillinTazobactam") | prim.group.str.startswith("Pseudomonas aeruginosa|Combined")
out["gt1_excl_pa2_twoway"] = boot_share(prim[~pa2], "two-way")

# 4 trend windows: exposure = any difference (R count, tested count or presence) between release v and latest in years v-3..v
fl = pd.read_csv(ROOT / "results/runs/a1a3/16f052fb66/seed_0/predictions.csv.gz", dtype={"country": str})
lat = int(w.v.max())
wv = w.set_index(["v", "country", "group", "t"])[["n_r", "n_tested"]]
def differs(r):
    for t in range(r.v - 3, r.v + 1):
        a = wv.loc[(r.v, r.country, r.group, t)] if (r.v, r.country, r.group, t) in wv.index else None
        b = wv.loc[(lat, r.country, r.group, t)] if (lat, r.country, r.group, t) in wv.index else None
        if a is None or b is None:
            return True
        if (a - b).abs().max() > 1e-6 or a.isna().any() != b.isna().any():
            return True
    return False
fl["data_differs"] = [differs(r) for r in fl.itertuples()]
fl["chg"] = fl.realtime != fl.latest
out["trend_data_differs"] = dict(n_total=int(len(fl)), n_differs=int(fl.data_differs.sum()), changed_total=int(fl.chg.sum()),
                                 changed_in_differs=int((fl.chg & fl.data_differs).sum()),
                                 changed_share_in_differs=float(fl[fl.data_differs].chg.mean()))

# 5 per-indicator persistence R2-R1 on exposed development targets
sel = json.load(open(ROOT / "results/a4_selected_full.json"))
md = "M1_persistence"; preds = {}
for rg in ["R1", "R2"]:
    full = dict(exp="a4_dev", regime=rg, model=md, mode="full", **sel[f"{rg}|{md}"]["cfg"])
    p = pd.read_csv(RA.run_dir("a4_dev", full, 0) / "predictions.csv.gz", dtype={"country": str})
    p["ae"] = (p.pred - p.truth).abs(); preds[rg] = p.set_index(["country", "group", "target"])
jj = preds["R1"][["ae"]].join(preds["R2"][["ae"]], lsuffix="_1", rsuffix="_2", how="inner").reset_index()
jj["diff"] = jj.ae_2 - jj.ae_1
res = {}
for lab, pre in [("pa_pip", "Pseudomonas aeruginosa|PiperacillinTazobactam"), ("pa_combined", "Pseudomonas aeruginosa|Combined"), ("all", "")]:
    x = jj[jj.group.str.startswith(pre)]
    e = cluster_boot(x, lambda z: float(z["diff"].mean()))
    res[lab] = dict(n=int(len(x)), diff=e[0], lo=e[1], hi=e[2], mae_r1=float(x.ae_1.mean()))
    if lab == "pa_pip":
        x19 = x[x.target == 2019]
        res[lab]["target2019"] = dict(n=int(len(x19)), diff=float(x19["diff"].mean()), mae_r1=float(x19.ae_1.mean()))
out["persistence_exposed_by_indicator"] = res

# 6 retention by country; late-appearing cells
by_c = first.groupby("country").wd.agg(["mean", "size"]).sort_values("mean", ascending=False)
out["withdrawn_by_country_top3"] = [dict(country=c, share=float(r["mean"]), n=int(r["size"])) for c, r in by_c.head(3).iterrows()]
lw = w[(w.v == lat) & w.t.between(2014, 2024) & w.pct_r.notna()].set_index(key)
fw = w[(w.v == w.t) & w.t.between(2014, 2024) & w.pct_r.notna()].set_index(key)
out["late_appearing"] = int(len(lw.index.difference(fw.index)))
out["uk_last_data_year"] = int(w[w.country == "UK"].t.max()) if (w.country == "UK").any() else None

# ---- batch 2 additions ----
from amrrev.statistics.power import mdc as _mdc
# 7 composite outcome (withdrawn or revised > 1 pp) over all data years; counts-aware version
out["composite_all"] = dict(wd_or_gt1=cluster_boot(first, lambda z: float(z.wd_or_gt1.mean())),
                            gone_or_gt1=cluster_boot(first, lambda z: float(z.truly_gone_or_gt1.mean())))
# 8 margins and tolerance
ad = prim.delta.abs()
out["margin_shares"] = {str(m): float((ad > m).mean()) for m in [0.1, 0.25, 0.5, 1.0]}
out["share_any_difference_1e6"] = float((ad > 1e-6).mean())
out["unchanged_1e12"] = float((ad <= 1e-12).mean())
tiny = prim[(ad > 1e-12) & (ad <= 1e-6)]
out["tiny_diff"] = dict(n=int(len(tiny)), data_years=sorted(map(int, tiny.t.unique())), max_abs=float(tiny.delta.abs().max()) if len(tiny) else 0.0)
# 9 O2: relative change in tested isolates among retained cells
rn = prim.rel_n.dropna()
out["o2"] = dict(n=int(len(rn)), share_abs_gt5pct=float((rn.abs() > 0.05).mean()), share_any=float((rn.abs() > 1e-9).mean()), median=float(rn.median()))
# 10 direction of trend reclassification
ch = fl[fl.chg]
out["trend_transitions"] = {f"{a}->{b}": int(n) for (a, b), n in ch.groupby(["realtime", "latest"]).size().items()}
# 11 piperacillin-tazobactam 2019 step: large changes with and without a change in tested isolates
st = w[(w.group.str.startswith("Pseudomonas aeruginosa|PiperacillinTazobactam")) & w.t.between(2014, 2018)]  # same cells as cycle1 step()
a18 = st[st.v == 2018].set_index(key); a19 = st[st.v == 2019].set_index(key)
jn = a18[["pct_r", "n_tested"]].join(a19[["pct_r", "n_tested"]], lsuffix="_a", rsuffix="_b", how="inner").dropna()
big = jn[(jn.pct_r_b - jn.pct_r_a).abs() > 1]
out["pip19_big_n_changed"] = dict(n_big=int(len(big)), with_n_change=int(((big.n_tested_b - big.n_tested_a).abs() > 1e-6).sum()))
# 12 large revisions compared with the cell's minimum detectable change (binomial, 80% power, first-release p and n)
lg = prim[ad > 1]
m = np.array([100 * _mdc(p / 100, n) for p, n in zip(lg.pct_r_first, lg.n_tested_first)])
out["large_vs_mdc"] = dict(n=int(len(lg)), exceed_mdc=int((lg.delta.abs().values > m).sum()))
# 13 R3 - R1 (real-time training, scored against latest vs first-release truth) on stored release predictions (post hoc re-read, no refit)
rp = pd.read_csv(ROOT / "results/a4_release_predictions_full.csv.gz", dtype={"country": str})
rp = rp.groupby(["split", "regime", "model", "country", "group", "target"], as_index=False)[["pred", "truth"]].mean()
rp["ae"] = (rp.pred - rp.truth).abs()
r3 = {}
for sp in ["test", "external"]:
    for md_ in sorted(rp.model.unique()):
        a = rp[(rp.split == sp) & (rp.model == md_)]
        jj3 = a[a.regime == "R1"].set_index(["country", "group", "target"])[["ae"]].join(
            a[a.regime == "R3"].set_index(["country", "group", "target"])[["ae"]], lsuffix="_1", rsuffix="_3", how="inner").reset_index()
        jj3["diff"] = jj3.ae_3 - jj3.ae_1
        e = cluster_boot(jj3, lambda z: float(z["diff"].mean()))
        r3[f"{sp}|{md_}"] = dict(n=int(len(jj3)), diff=e[0], lo=e[1], hi=e[2])
out["r3_minus_r1"] = r3
out["r3_max_abs"] = float(max(abs(v["diff"]) for v in r3.values()))
out["r3_ci_extreme"] = [float(min(v["lo"] for v in r3.values())), float(max(v["hi"] for v in r3.values()))]
# File S2: add whether isolate counts remain published in the latest release (identifiers only, no values)
s2p = ROOT / "supplementary/Supplementary_File_S2_withdrawn_cells.csv"
s2 = pd.read_csv(s2p, dtype={"country": str}, keep_default_na=False).drop(columns=["counts_in_latest_release"], errors="ignore")
s2 = s2.merge(wd[["country", "group", "t", "has_counts"]].rename(columns={"t": "data_year", "has_counts": "counts_in_latest_release"}),
              on=["country", "group", "data_year"], how="left")
assert len(s2) == len(wd) and s2.counts_in_latest_release.notna().all()
s2.to_csv(s2p, index=False)
(ROOT / "results/cycle2.json").write_text(json.dumps(out, indent=1, default=float))
print(json.dumps(out, indent=1, default=float))

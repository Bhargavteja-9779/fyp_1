#!/usr/bin/env python3
"""Analyses added after internal review rounds R08–R13 (post hoc). -> results/review_r2.json"""
import glob, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT))
from amrrev.data.vintages import load_tidy, wide_cells
from amrrev.statistics.bootstrap import cluster_boot
out = {}
tidy = load_tidy(); w = wide_cells(tidy); lat = int(w.v.max())
d = [x for x in glob.glob(str(ROOT / "results/runs/a1a3/*/seed_0")) if (lambda c: c["tag"] == "main" and c["mode"] == "full")(yaml.safe_load(open(x + "/config.yaml")))][0]
rv = pd.read_csv(Path(d) / "revision_table.csv.gz", dtype={"country": str}, keep_default_na=False,
                 na_values={c: [""] for c in ["pct_r_first", "n_tested_first", "delta", "rel_n", "n_tested_latest"]})
prim = rv[rv.t.between(2014, 2024) & rv.pct_r_first.notna() & (rv.n_tested_first >= 10) & rv.delta.notna()].copy()
prim["big"] = prim.delta.abs() > 1
# 1 breakdown of large revisions by n change, direction, pathogen group
b = prim[prim.big].copy()
b["n_changed"] = b.rel_n.abs() > 1e-9
b["dir"] = np.where(b.delta > 0, "up", "down")
b["grp"] = np.where(b.group.str.contains("PiperacillinTazobactam"), "P. aeruginosa piperacillin–tazobactam",
             np.where(b.group.str.startswith("Pseudomonas aeruginosa|Combined"), "P. aeruginosa combined resistance", "all other groups"))
tab = b.groupby(["grp", "n_changed", "dir"]).size().reset_index(name="n")
out["big_breakdown"] = tab.to_dict("records")
out["big_n_changed_share"] = float(b.n_changed.mean()); out["n_big"] = int(len(b))
out["pip_down_share"] = float((b[b.grp.str.contains("piperacillin")].delta < 0).mean())
out["comb_down_share"] = float((b[b.grp.str.contains("combined")].delta < 0).mean())
out["pip_n_changed_share"] = float(b[b.grp.str.contains("piperacillin")].n_changed.mean())
# 2 episodes: distinct country x pathogen x release-of-largest-jump among large revisions
def jump_release(c):
    s = w[(w.country == c.country) & (w.group == c.group) & (w.t == c.t) & (w.v >= c.t)].sort_values("v")[["v", "pct_r"]].dropna()
    dif = s.pct_r.diff().abs().values[1:]
    return int(s.v.iloc[int(dif.argmax()) + 1]) if len(s) > 1 else None
b["jump_v"] = [jump_release(c) for _, c in b.iterrows()]
out["n_episodes_country_pathogen_release"] = int(b.groupby(["country", "pathogen", "jump_v"]).ngroups)
out["n_episodes_country_release"] = int(b.groupby(["country", "jump_v"]).ngroups)
out["n_countries_with_big"] = int(b.country.nunique())
# 3 permutation check: max group share of >1pp revisions in 2014-2020 under random relabelling of group within period
e = prim[prim.t <= 2020].copy()
obs = e.groupby("group").big.mean().max()
rng = np.random.default_rng(20261201); mx = []
for _ in range(2000):
    perm = rng.permutation(e.big.values)
    mx.append(pd.Series(perm, index=e.index).groupby(e.group).mean().max())
out["perm_max_group_share_obs"] = float(obs); out["perm_p"] = float((np.sum(np.array(mx) >= obs) + 1) / (len(mx) + 1))
# country-cluster-respecting permutation: permute whole countries' group-label blocks is complex; report also the count of countries contributing to P. aeruginosa large revisions
pa = b[b.pathogen == "Pseudomonas aeruginosa"]
out["pa_big_countries"] = int(pa.country.nunique()); out["pa_big_top_country_share"] = float(pa.country.value_counts(normalize=True).iloc[0])
# 4 R1 vs R2 where revisions happened: development targets 2016-2020, selected configs, P. aeruginosa and all
sel = json.load(open(ROOT / "results/a4_selected_full.json"))
import run_all as RA
res = {}
for md in ["M1_persistence", "M3_lintrend", "M6_eb_shrink", "M7_gbm"]:
    preds = {}
    for rg in ["R1", "R2"]:
        cfg = sel[f"{rg}|{md}"]["cfg"]
        full = dict(exp="a4_dev", regime=rg, model=md, mode="full", **cfg)
        seeds = range(10) if md == "M7_gbm" else [0]
        ps = [pd.read_csv(RA.run_dir("a4_dev", full, s) / "predictions.csv.gz") for s in seeds]
        p = pd.concat(ps).groupby(["country", "group", "target"], as_index=False)[["pred", "truth"]].mean()
        p["ae"] = (p.pred - p.truth).abs(); preds[rg] = p.set_index(["country", "group", "target"])
    j = preds["R1"][["ae"]].join(preds["R2"][["ae"]], lsuffix="_1", rsuffix="_2", how="inner").reset_index()
    j["diff"] = j.ae_2 - j.ae_1
    allc = cluster_boot(j, lambda z: float(z["diff"].mean()))
    jp = j[j.group.str.startswith("Pseudomonas aeruginosa")]
    pac = cluster_boot(jp, lambda z: float(z["diff"].mean()))
    res[md] = dict(all=dict(n=int(len(j)), diff=allc[0], lo=allc[1], hi=allc[2]), pa=dict(n=int(len(jp)), diff=pac[0], lo=pac[1], hi=pac[2]))
out["dev_r2_minus_r1"] = res
# 5 loader equivalence: wide cells built with and without the 7 empty-country rows are identical for all analysed keys
raw = pd.read_csv(ROOT / "data/interim/earsnet_vintages.csv.gz", dtype={"country": str}, keep_default_na=False, na_values={"value": [""]})
raw["value"] = pd.to_numeric(raw["value"], errors="coerce")
w_old = wide_cells(raw)
w_old = w_old[w_old.country.str.len() == 2]
k = ["v", "country", "group", "t"]
m = w.merge(w_old, on=k, suffixes=("", "_o"), how="outer", indicator=True)
out["loader_equiv"] = dict(rows_new=int(len(w)), rows_old_country=int(len(w_old)), only_one=int((m._merge != "both").sum()),
                          max_abs_diff_pct=float((m.pct_r - m.pct_r_o).abs().max()), empty_country_rows_dropped=int((raw.country.str.len() != 2).sum()))
# 6 release label -> report year mapping (labels are the latest data year; ECDC reports data year y in year y+1)
out["release_labels"] = sorted(int(x) for x in w.v.unique())
(ROOT / "results/review_r2.json").write_text(json.dumps(out, indent=1, default=float))
print(json.dumps({k: v for k, v in out.items() if k not in ("big_breakdown",)}, indent=0, default=float)[:3000]); print(tab.to_string())

# 7 cluster-respecting check (after verification): per country, share >1pp in the two P. aeruginosa indicators vs all other groups, data years 2014-2020; Wilcoxon signed-rank across countries
from scipy.stats import wilcoxon
e2 = prim[prim.t <= 2020].copy()
e2["pa2"] = e2.group.str.contains("PiperacillinTazobactam") | e2.group.str.startswith("Pseudomonas aeruginosa|Combined")
cc = e2.groupby(["country", "pa2"]).big.mean().unstack().dropna()
wst = wilcoxon(cc[True], cc[False], alternative="greater")
out["country_level_pa_vs_other"] = dict(n_countries=int(len(cc)), n_higher=int((cc[True] > cc[False]).sum()), n_equal=int((cc[True] == cc[False]).sum()),
                                        median_pa=float(cc[True].median()), median_other=float(cc[False].median()), p_wilcoxon=float(wst.pvalue))
out["u4_cells_latest_year"] = int(json.load(open(ROOT / "results/metrics.json"))["amend2"]["u4"]["n_cells_latest_year"])
(ROOT / "results/review_r2.json").write_text(json.dumps(out, indent=1, default=float))
print(out["country_level_pa_vs_other"])

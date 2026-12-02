#!/usr/bin/env python3
"""Analyses requested in review round R0 (pre-registered items not yet reported, flow counts, and corrections).
Reads results/ and data/interim; writes results/extra_r0.json."""
import glob, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from amrrev.data.vintages import load_tidy, wide_cells
from amrrev.statistics.bootstrap import cluster_boot
out = {}
d = [x for x in glob.glob(str(ROOT / "results/runs/a1a3/*/seed_0")) if (lambda c: c["tag"] == "main" and c["mode"] == "full")(yaml.safe_load(open(x + "/config.yaml")))][0]
rv = pd.read_csv(Path(d) / "revision_table.csv.gz", dtype={"country": str}, keep_default_na=False,
                 na_values={c: [""] for c in ["pct_r_first", "n_tested_first", "delta", "pct_r_latest", "n_tested_latest", "pct_r_second", "rel_n", "delta_1y"]})
# 1) cell flow (R0-09)
f0 = rv[rv.t.between(2014, 2024)]
f1 = f0[f0.pct_r_first.notna()]
f2 = f1[f1.n_tested_first >= 10]
f3 = f2[f2.delta.notna()]
out["flow"] = dict(first_release_cells_any=int(len(f0)), with_pct=int(len(f1)), n_ge10=int(len(f2)), in_latest=int(len(f3)),
                   withdrawn=int(len(f2) - len(f3)), countries_primary=int(f3.country.nunique()), groups_primary=int(f3.group.nunique()),
                   countries_first=int(f2.country.nunique()), groups_first=int(f2.group.nunique()),
                   countries_withdrawn=sorted(f2[f2.delta.isna()].country.unique().tolist()))
w = f2[f2.delta.isna()]
out["withdrawn_by_country"] = w.country.value_counts().head(5).to_dict()
out["withdrawn_by_pathogen"] = w.pathogen.value_counts().to_dict()
out["withdrawn_top_country_share"] = float(w.country.value_counts().iloc[0] / len(w)) if len(w) else 0.0
# 2) variance share of year-on-year change attributable to sampling (R0-04): ratio of mean absolute deviations squared
m = json.load(open(ROOT / "results/metrics.json"))
u4 = m["amend2"]["u4"]
out["noise_variance_share"] = float((u4["mean_expected_abs_change_noise"] / u4["mean_obs_abs_change"]) ** 2)
# 3) A2(iii) pre-registered description: %I+R minus %R in first-release cells, by period (R0-07)
tidy = load_tidy(); wl = wide_cells(tidy)
fr = wl[(wl.v == wl.t) & wl.pct_ir.notna() & wl.pct_r.notna() & (wl.n_tested >= 10)].copy()
fr["gap"] = fr.pct_ir - fr.pct_r
fr["period"] = np.where(fr.t >= 2019, "2019+", "<=2018")
out["ir_gap"] = {f"{p}|{per}": dict(n=int(len(g)), mean_gap=float(g.gap.mean())) for (p, per), g in fr.groupby(["pathogen", "period"]) if len(g) >= 20}
out["ir_available_years"] = sorted(fr.t.unique().tolist())
# 4) S4: 2 pp threshold is reported as share_gt2pp in a1 (no extra computation); record pointer
out["s4_note"] = "S4 (2 pp threshold) = a1.share_gt2pp in results/metrics.json"
# 5) forecasting extras (R0-07, R0-08): R3 MAE, RMSE, seed SD already in metrics; external contrast restricted to target 2024
P = pd.read_csv(ROOT / "results/a4_release_predictions_full.csv.gz")
A = P.groupby(["split", "regime", "model", "country", "group", "target"], as_index=False)[["pred", "truth"]].mean()
A["ae"] = (A.pred - A.truth).abs()
e24 = A[(A.split == "external") & (A.target == 2024)]
res = {}
for md in sorted(e24.model.unique()):
    k = ["country", "group", "target"]
    j = e24[(e24.regime == "R1") & (e24.model == md)].set_index(k)[["ae"]].join(
        e24[(e24.regime == "R2") & (e24.model == md)].set_index(k)[["ae"]], lsuffix="_1", rsuffix="_2", how="inner").reset_index()
    j["diff"] = j.ae_2 - j.ae_1
    est, lo, hi = cluster_boot(j, lambda x: float(x["diff"].mean()))
    res[md] = dict(n=int(len(j)), diff=est, lo=lo, hi=hi)
out["external_2024_only_R2_minus_R1"] = res
out["external_2025_identical_truth"] = bool(np.allclose(A[(A.split == "external") & (A.target == 2025) & (A.regime == "R1")].sort_values(["model", "country", "group"]).truth.values,
                                                         A[(A.split == "external") & (A.target == 2025) & (A.regime == "R2")].sort_values(["model", "country", "group"]).truth.values))
out["max_abs_external2024_contrast"] = float(max(abs(v["diff"]) for v in res.values()))
# 6) relative size of contrasts: max |R2-R1| as % of persistence MAE
c = pd.DataFrame(json.load(open(ROOT / "results/statistics.json"))["a4_contrast_R2_minus_R1"])
a = pd.DataFrame(m["a4"])
pm = float(a[(a.split == "test") & (a.regime == "R1") & (a.model == "M1_persistence")].mae.iloc[0])
out["max_contrast_pct_of_persistence_mae"] = float(100 * c["diff"].abs().max() / pm)
(ROOT / "results/extra_r0.json").write_text(json.dumps(out, indent=1, default=float))
print(json.dumps(out, indent=1, default=float)[:3000])

# ---- verification of R0 (reopened items) ----
# 7) paired model-minus-persistence MAE (R1) with country-cluster CIs (NEW-01 / R0-08)
pp = {}
for sp in ["test", "external"]:
    base = A[(A.split == sp) & (A.regime == "R1") & (A.model == "M1_persistence")].set_index(["country", "group", "target"])[["ae"]]
    for md in sorted(A.model.unique()):
        if md == "M1_persistence":
            continue
        j = A[(A.split == sp) & (A.regime == "R1") & (A.model == md)].set_index(["country", "group", "target"])[["ae"]].join(base, rsuffix="_p", how="inner").reset_index()
        j["diff"] = j.ae - j.ae_p
        est, lo, hi = cluster_boot(j, lambda x: float(x["diff"].mean()))
        pp[f"{sp}|{md}"] = dict(n=int(len(j)), diff=est, lo=lo, hi=hi)
out["model_minus_persistence_R1"] = pp
# 8) irreducible forecast-error floor from sampling of the target year alone (R0-04)
tt = A[(A.split == "test") & (A.regime == "R1") & (A.model == "M1_persistence")][["country", "group", "target", "truth"]]
nn = wl[wl.v == wl.t][["country", "group", "t", "n_tested"]].rename(columns={"t": "target"})
tt = tt.merge(nn, on=["country", "group", "target"], how="left").dropna()
p_ = (tt.truth / 100).clip(1e-4, 1 - 1e-4)
out["target_noise_floor_mae"] = float((100 * np.sqrt(2 / np.pi) * np.sqrt(p_ * (1 - p_) / tt.n_tested)).mean())
# 9) overdispersion sensitivity for the variance share (R0-04): Pearson dispersion of residuals around per-series linear trend, latest release 2015-2024
lw2 = wl[(wl.v == wl.v.max()) & wl.t.between(2015, 2024) & (wl.n_tested >= 10) & wl.n_r.notna()]
phis = []
for _, g in lw2.groupby(["country", "group"]):
    if len(g) < 6:
        continue
    y = g.n_r / g.n_tested; x = g.t.astype(float)
    b = np.polyfit(x, y, 1); fit = np.clip(np.polyval(b, x), 1e-3, 1 - 1e-3)
    phis.append(float((((y - fit) ** 2) / (fit * (1 - fit) / g.n_tested)).sum() / (len(g) - 2)))
phi = float(np.median(phis))
out["dispersion_median"] = phi
out["dispersion_iqr"] = [float(np.percentile(phis, 25)), float(np.percentile(phis, 75))]
out["noise_variance_share_overdispersed"] = float(min(1.0, phi * out["noise_variance_share"]))
# 10) frequentist refit of correlates model with country-cluster robust SEs (R0-10)
import statsmodels.formula.api as smf
r = rv[rv.t.between(2014, 2024) & rv.pct_r_first.notna() & (rv.n_tested_first >= 10) & rv.delta.notna()].copy()
r["y"] = (r.delta.abs() > 1).astype(int); r["log_n"] = np.log(r.n_tested_first); r["post2019"] = (r.t >= 2019).astype(int)
gm = smf.glm("y ~ log_n + post2019 + years_since_first + C(pathogen)", data=r, family=__import__("statsmodels.api").api.families.Binomial()).fit(
    cov_type="cluster", cov_kwds={"groups": r.country.astype("category").cat.codes})
ci_ = gm.conf_int()
out["a2_glm_cluster"] = {k: dict(OR=float(np.exp(gm.params[k])), lo=float(np.exp(ci_.loc[k, 0])), hi=float(np.exp(ci_.loc[k, 1]))) for k in gm.params.index if k != "Intercept"}
out["a2_glm_converged"] = bool(gm.converged)
out["corr_post2019_years_since_first"] = float(np.corrcoef(r.post2019, r.years_since_first)[0, 1])
(ROOT / "results/extra_r0.json").write_text(json.dumps(out, indent=1, default=float))
print({k: out[k] for k in ["target_noise_floor_mae", "dispersion_median", "dispersion_iqr", "noise_variance_share_overdispersed", "a2_glm_converged", "corr_post2019_years_since_first"]})
print({k: (round(v["diff"], 3), round(v["lo"], 3), round(v["hi"], 3)) for k, v in pp.items()})
print({k: (round(v["OR"], 2), round(v["lo"], 2), round(v["hi"], 2)) for k, v in out["a2_glm_cluster"].items()})

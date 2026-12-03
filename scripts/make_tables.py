#!/usr/bin/env python3
"""All tables from results/ only -> tables/*.csv and tables/*.md."""
import json
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
T = ROOT / "tables"; T.mkdir(exist_ok=True)
m = json.load(open(ROOT / "results/metrics.json")); st = json.load(open(ROOT / "results/statistics.json"))
def ci(x, k=1, pct=False):
    f = 100 if pct else 1
    return f"{f*x['est']:.{k}f} ({f*x['lo']:.{k}f} to {f*x['hi']:.{k}f})"
def out(df, name):
    d = (ROOT / "supplementary") if name.startswith("tableS") else T
    df.to_csv(d / f"{name}.csv", index=False); (d / f"{name}.md").write_text(df.to_markdown(index=False) + "\n")

# Table 2: revision summary, primary and sensitivity analyses
rows = []
for tag, lab in [("main", "Primary analysis"), ("S1", "SA1 first archived version per year"),
                 ("S5", "SA5 five-year trend window"),
                 ("S6", "SA6 exclude 12 countries with > 50% change in tested isolates"), ("S7", "SA7 eight headline pathogen–antimicrobial combinations")]:
    x = m[f"a1a3_{tag}"]; a = x["a1"]
    rows.append({"Analysis": lab, "Cells": a["n_cells"],
                 "Revised > 1 pp, % (95% CI)": ci(a["share_gt1pp"], 1, True),
                 "Revised > 2 pp (SA4), % (95% CI)": ci(a["share_gt2pp"], 1, True),
                 "Mean revision, pp (95% CI)": ci(a["mean_delta"], 3),
                 "Trend class changed, % (95% CI)": ci(x["a3"]["share_reclassified"], 1, True)})
s2 = m["a1a3_S2"]["s2_historical"]
rows.append({"Analysis": "SA2 data years 2000–2013 (2014 release vs latest)", "Cells": s2["n_cells"],
             "Revised > 1 pp, % (95% CI)": ci(s2["share_gt1pp"], 1, True), "Revised > 2 pp (SA4), % (95% CI)": ci(s2["share_gt2pp"], 1, True),
             "Mean revision, pp (95% CI)": ci(s2["mean_delta"], 3), "Trend class changed, % (95% CI)": "not assessed"})
out(pd.DataFrame(rows), "table2_revisions")

# Table 3: A2 mixed model
a2 = pd.DataFrame(st["a2_model"])
a2 = a2[a2.term != "Intercept"]
a2["term"] = a2.term.str.replace(r"C\(pathogen\)\[T\.(.*)\]", r"\1 (vs Acinetobacter spp.)", regex=True) \
    .replace({"log_n": "log tested isolates in first release (per unit)", "post2019": "Data year ≥ 2019",
              "years_since_first": "Years since first release (per year)"})
X = json.load(open(ROOT / "results/extra_r0.json"))["a2_glm_cluster"]
raw = pd.DataFrame(st["a2_model"]); raw = raw[raw.term != "Intercept"]
glm = [X.get(t) for t in raw.term]
out(pd.DataFrame({"Term": a2.term,
                  "Bayesian mixed model, OR (95% CrI)": [f"{o:.2f} ({l:.2f} to {h:.2f})" for o, l, h in zip(a2.OR, a2.lo, a2.hi)],
                  "Logistic regression, country-clustered SE, OR (95% CI)": [f"{g['OR']:.2f} ({g['lo']:.2f} to {g['hi']:.2f})" if g and g["hi"] < 1e6 and g["OR"] > 1e-6 else "not estimable (no revised cells)" for g in glm]}),
    "tableS3_revision_correlates")

# Table 4: forecasting
a = pd.DataFrame(m["a4"]); c = pd.DataFrame(st["a4_contrast_R2_minus_R1"])
names = {"M1_persistence": "Persistence", "M2_mean3": "Mean of last 3 years", "M3_lintrend": "Linear trend (logit)",
         "M4_ets_damped": "Damped-trend ETS", "M5_arima": "ARIMA", "M6_eb_shrink": "Empirical-Bayes shrunk trend", "M7_gbm": "Gradient boosting (10 seeds)"}
rows = []
for sp in ["test", "external"]:
    for md in names:
        r1 = a[(a.split == sp) & (a.regime == "R1") & (a.model == md)].iloc[0]
        r2 = a[(a.split == sp) & (a.regime == "R2") & (a.model == md)].iloc[0]
        cc = c[(c.split == sp) & (c.model == md)].iloc[0]
        r3 = a[(a.split == sp) & (a.regime == "R3") & (a.model == md)].iloc[0]
        mp = json.load(open(ROOT / "results/extra_r0.json"))["model_minus_persistence_R1"].get(f"{sp}|{md}")
        rows.append({"Set": "Locked test (2021–2023)" if sp == "test" else "External (2024–2025)", "Model": names[md],
                     "n": int(r1.n), "MAE R1, pp (95% CI)": f"{r1.mae:.2f} ({r1.mae_lo:.2f} to {r1.mae_hi:.2f})",
                     "MAE R2, pp (95% CI)": f"{r2.mae:.2f} ({r2.mae_lo:.2f} to {r2.mae_hi:.2f})",
                     "MAE R3, pp": f"{r3.mae:.2f}",
                     "R2 − R1, pp (95% CI)": f"{cc['diff']:.3f} ({cc.lo:.3f} to {cc.hi:.3f})", "Holm p": f"{cc.p_holm:.3f}",
                     "Model − persistence (R1), pp (95% CI)": "reference" if mp is None else f"{mp['diff']:.2f} ({mp['lo']:.2f} to {mp['hi']:.2f})",
                     "RMSE R2, pp": f"{r2.rmse:.2f}",
                     "RMSE R1, pp": f"{r1.rmse:.2f}", "Seed SD of MAE R1": f"{r1.mae_seed_sd:.3f}", "WIS R1": f"{r1.wis:.2f}", "80% PI coverage R1": f"{r1.cov80:.2f}", "95% PI coverage R1": f"{r1.cov95:.2f}"})
out(pd.DataFrame(rows), "tableS6_forecasting")
print("tables written")

# Table 5: amendment v2
a = m["amend2"]; u1, r, u4, f = a["u1_map"], a["u1_rank"], a["u4"], a["u2_fwd"]
Yz = json.load(open(ROOT / "results/review_r1.json"))["variance_share_z"]; Yr = json.load(open(ROOT / "results/review_r1b.json"))["var_share_raw"]
rows = [
 {"Analysis": "ECDC map-class change, first vs latest release (EARS-Net)", "Result": f"{ci(u1['share_class_changed'], 1, True)} % of {u1['n']:,} cells"},
 {"Analysis": "Country ranking stability, Spearman rho (median; minimum)", "Result": f"{r['median_rho']:.3f}; {r['min_rho']:.3f} over {r['n_group_years']} group-years"},
 {"Analysis": "Change in the five highest-%R countries", "Result": f"{r['n_top5_changed']} of {r['n_group_years']} indicator–years ({100*r['share_top5_changed']:.1f}%)"},
 {"Analysis": "FWD-AMR consistency check: cells revised > 1 pp (data years 2019–2020)", "Result": f"{ci(f['primary']['share_gt1pp'], 1, True)} % of {f['primary']['n_cells']:,} cells"},
 {"Analysis": "FWD-AMR historical cells (2013–2018) revised > 1 pp", "Result": f"{ci(f['historical']['share_gt1pp'], 1, True)} % of {f['historical']['n_cells']:,} cells"},
 {"Analysis": "FWD-AMR trend assessments reclassified", "Result": f"{ci(f['a3']['share_reclassified'], 1, True)} % of {f['a3']['n']} (kappa {f['a3']['kappa']:.3f})"},
 {"Analysis": "Share of variance of year-on-year change attributable to binomial sampling: z scale (95% CI)", "Result": f"{100*Yz['est']:.0f}% ({100*Yz['lo']:.0f} to {100*Yz['hi']:.0f}%), {u4['n_pairs']:,} pairs"},
 {"Analysis": "Same, percentage-point scale (95% CI)", "Result": f"{100*Yr['est']:.0f}% ({100*Yr['lo']:.0f} to {100*Yr['hi']:.0f}%)"},
 {"Analysis": "Year-on-year changes distinguishable from noise (z-test, 5%)", "Result": f"{ci(u4['share_changes_significant'], 1, True)} %"},
 {"Analysis": f"Minimum detectable change, data year {u4['latest_data_year']} (median, IQR, pp)", "Result": f"{u4['mdc_median_pp']:.1f} ({u4['mdc_iqr'][0]:.1f} to {u4['mdc_iqr'][1]:.1f})"},
]
out(pd.DataFrame(rows), "table4_decisions_sampling")

# Table 1: data overview by data year (from the primary revision table in results/)
import glob, yaml
d = [x for x in glob.glob(str(ROOT / "results/runs/a1a3/*/seed_0")) if (lambda c: c["tag"] == "main" and c["mode"] == "full")(yaml.safe_load(open(x + "/config.yaml")))][0]
rv = pd.read_csv(Path(d) / "revision_table.csv.gz", dtype={"country": str}, keep_default_na=False, na_values={c: [""] for c in ["pct_r_first", "n_tested_first", "delta"]})
rv = rv[rv.t.between(2014, 2024) & rv.pct_r_first.notna() & (rv.n_tested_first >= 10)]
t1 = rv.groupby("t").agg(Countries=("country", "nunique"), Groups=("group", "nunique"), Cells=("group", "size"),
                         **{"Median tested isolates per cell": ("n_tested_first", "median")},
                         **{"Releases after first": ("years_since_first", "first")}).reset_index().rename(columns={"t": "Data year"})
t1["Median tested isolates per cell"] = t1["Median tested isolates per cell"].round(0).astype(int)
out(t1, "table1_data")


# Table 3 (review round 1): revision by pathogen–antimicrobial group and period; Supplementary Table S4: release transitions
Y = json.load(open(ROOT / "results/review_r1.json"))
g = pd.DataFrame(Y["by_group_period"])
piv = g.pivot_table(index="group", columns="period", values=["share_big", "n"], aggfunc="first")
rows = []
for grp in piv.index:
    e, l = piv.loc[grp, ("share_big", "2014-2020")], piv.loc[grp, ("share_big", "2021-2024")]
    ne, nl = piv.loc[grp, ("n", "2014-2020")], piv.loc[grp, ("n", "2021-2024")]
    rec = [r for r in Y["by_group_period"] if r["group"] == grp and r["period"] == "2014-2020"]
    ci = rec[0].get("ci") if rec else None
    rows.append({"Pathogen–antimicrobial group": grp.replace("|", ": "), "Cells 2014–2020": "" if pd.isna(ne) else int(ne),
                 "Revised > 1 pp 2014–2020, % (95% CI)": "" if pd.isna(e) else (f"{100*e:.1f} ({100*ci['lo']:.1f} to {100*ci['hi']:.1f})" if ci else f"{100*e:.1f}"),
                 "Cells 2021–2024": "" if pd.isna(nl) else int(nl), "Revised > 1 pp 2021–2024, %": "" if pd.isna(l) else f"{100*l:.1f}", "_sort": -(e if not pd.isna(e) else 0)})
t3 = pd.DataFrame(rows).sort_values("_sort").drop(columns="_sort")
out(t3, "table3_revision_by_group")
tr = pd.DataFrame(Y["release_transitions"])
tr = pd.DataFrame({"From release": tr.from_release, "To release": tr.to_release, "Cells compared (data years 2014 onwards)": tr.n,
                   "Changed, %": (100 * tr.share_changed).round(1), "Changed > 1 pp, %": (100 * tr.share_gt1).round(2), "Changed > 1 pp, n": tr.n_gt1})
out(tr, "tableS4_release_transitions")
# Supplementary Table S2: literature searches
sl = pd.read_csv(ROOT / "literature/search_log.csv")
s2 = sl.groupby(["source", "query"], as_index=False).agg(date=("date_utc", "min"), hits=("hit_count", "first"))
s2["date"] = s2["date"].str[:10]
out(s2[["date", "source", "query", "hits"]].rename(columns={"date": "Date", "source": "Database", "query": "Query", "hits": "Hits"}), "tableS2_searches")

# Supplementary Table S5 (review): minimum detectable year-on-year change lookup by isolates and prevalence
from scipy.stats import norm as _n
phi = json.load(open(ROOT / "results/extra_r0.json"))["dispersion_median"]
zz = _n.ppf(.975) + _n.ppf(.8)
rows = []
for n_ in (20, 50, 100, 200, 500, 1000, 2000):
    r = {"Isolates per year": n_}
    for p_ in (0.01, 0.05, 0.10, 0.25, 0.50):
        import sys as _s; _s.path.insert(0, str(ROOT / "src")); from amrrev.statistics.power import mdc as _mdc
        fm = lambda x: "not detectable" if x != x else f"{100*x:.1f}"
        r[f"p = {int(100*p_)}%: binomial / overdispersed (pp)"] = f"{fm(_mdc(p_, n_))} / {fm(_mdc(p_, n_, phi=phi))}"
    rows.append(r)
out(pd.DataFrame(rows), "tableS5_mdc_lookup")


# Supplementary Table S7: large revisions by group, change in tested isolates and direction; S8 release mapping
Q = json.load(open(ROOT / "results/review_r2.json"))
bt = pd.DataFrame(Q["big_breakdown"]).rename(columns={"grp": "Group", "n_changed": "Number tested changed", "dir": "Direction", "n": "Revisions > 1 pp"})
bt["Number tested changed"] = bt["Number tested changed"].map({True: "yes", False: "no"})
out(bt, "tableS7_large_revisions")
out(pd.DataFrame({"Release label (latest data year)": Q["release_labels"], "Year the corresponding ECDC annual data were published": [y + 1 for y in Q["release_labels"]]}), "tableS8_release_labels")

# Supplementary Table S9 (cycle 1): revision by number of releases since first release
C1 = json.load(open(ROOT / "results/cycle1.json"))
out(pd.DataFrame([{"Releases after first release": r["lag"], "Data years": r["data_years"], "Cells": r["n"],
                   "Revised > 1 pp, % (95% CI)": f"{100*r['share']:.1f} ({100*r['lo']:.1f} to {100*r['hi']:.1f})"} for r in C1["revision_by_lag"]]), "tableS9_revision_by_lag")

#!/usr/bin/env python3
"""Second set of review-stage analyses (verification of R1–R7 fixes). -> results/review_r1b.json; supplementary/withdrawn_cells.csv"""
import glob, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from amrrev.data.vintages import load_tidy, wide_cells, HEADLINE
from amrrev.models import forecast as FC
from amrrev.statistics.bootstrap import cluster_boot
out = {}
tidy = load_tidy(); w = wide_cells(tidy); lat = int(w.v.max()); key = ["country", "group", "t"]
d = [x for x in glob.glob(str(ROOT / "results/runs/a1a3/*/seed_0")) if (lambda c: c["tag"] == "main" and c["mode"] == "full")(yaml.safe_load(open(x + "/config.yaml")))][0]
rv = pd.read_csv(Path(d) / "revision_table.csv.gz", dtype={"country": str}, keep_default_na=False,
                 na_values={c: [""] for c in ["pct_r_first", "n_tested_first", "delta", "pct_r_latest", "n_tested_latest"]})
first = rv[rv.t.between(2014, 2024) & rv.pct_r_first.notna() & (rv.n_tested_first >= 10)].copy()
# 1 variance share on raw scale vs z scale, robust z
lw = w[(w.v == lat) & w.n_tested.notna() & w.n_r.notna() & (w.n_tested >= 10)][["country", "group", "pathogen", "t", "n_tested", "n_r"]]
j = lw.merge(lw.assign(t=lw.t - 1), on=["country", "group", "pathogen", "t"], suffixes=("1", "2"))
j = j[j.t.between(2014, 2023)]
p = (j.n_r1 + j.n_r2) / (j.n_tested1 + j.n_tested2)
v = p * (1 - p) * (1 / j.n_tested1 + 1 / j.n_tested2)
j = j[v > 0].copy(); v = v[v > 0]
dlt = j.n_r2 / j.n_tested2 - j.n_r1 / j.n_tested1
j["d"] = dlt; j["v"] = v
raw = cluster_boot(j, lambda z: float(z.v.mean() / np.mean(z.d ** 2)))
zz = dlt / np.sqrt(v); mad = np.median(np.abs(zz - np.median(zz))) * 1.4826
out["var_share_raw"] = dict(est=raw[0], lo=raw[1], hi=raw[2])
out["var_share_z_robust"] = float(1 / mad ** 2)
# 2 EUCAST step for P. aeruginosa piperacillin–tazobactam specifically (latest release)
jj = j.assign(dpp=100 * dlt)
pt = jj[jj.group == "Pseudomonas aeruginosa|PiperacillinTazobactam"]
out["pip_step_by_transition"] = {f"{int(t)}-{int(t)+1}": dict(mean=float(x.dpp.mean()), n=int(len(x))) for t, x in pt.groupby("t")}
out["others_step_2019_2020"] = float(jj[(jj.pathogen != "Pseudomonas aeruginosa") & (jj.t == 2019)].dpp.mean())
# 3 S. pneumoniae penicillin withdrawals: which data years are absent from the latest release
spn = first[first.delta.isna() & (first.group == "Streptococcus pneumoniae|Penicillins")]
lat_years = sorted(w[(w.v == lat) & (w.group == "Streptococcus pneumoniae|Penicillins") & w.pct_r.notna()].t.unique().tolist())
out["spn_pen_withdrawn_years"] = spn.t.value_counts().sort_index().to_dict()
out["spn_pen_latest_years"] = [int(x) for x in lat_years]
out["spn_pen_withdrawn_n_ge20"] = int((spn.n_tested_first >= 20).sum())
# 4 worst case excluding administrative (threshold + discontinued + S. pneumoniae penicillin series change)
r1 = json.load(open(ROOT / "results/review_r1.json"))
prim = first[first.delta.notna()]
big = int((prim.delta.abs() > 1).sum())
resid = r1["withdrawn_causes"]["other"] - r1["withdrawn_other_by_group_top"].get("Streptococcus pneumoniae|Penicillins", 0)
out["worst_case_excl_admin_and_spn"] = float((big + resid) / (len(prim) + resid))
# 5 withdrawn cell list (for users)
wd = first[first.delta.isna()][["country", "group", "t", "n_tested_first"]].rename(columns={"t": "data_year"})
latest_groups = set(w[w.v == lat].group.unique())
wd["cause"] = np.select([~wd.group.isin(latest_groups), wd.n_tested_first < 20, wd.group == "Streptococcus pneumoniae|Penicillins"],
                        ["group discontinued", "below publication threshold of 20 isolates (from 2021 release)", "measure changed to non-wild-type percentage"], "other")
wd = wd.drop(columns="n_tested_first")  # identifiers and cause only; withdrawn values are not republished
wd.to_csv(ROOT / "supplementary/Supplementary_File_S2_withdrawn_cells.csv", index=False)
out["withdrawn_list_rows"] = int(len(wd))
# 6 baseline year 2019 revisions for headline combinations relevant to targets
b19 = prim[(prim.t == 2019) & prim.group.isin(["Staphylococcus aureus|Meticillin (MRSA)", "Escherichia coli|Third-generation cephalosporins", "Klebsiella pneumoniae|Carbapenems"])]
out["baseline2019_target_groups"] = dict(n=int(len(b19)), n_gt1=int((b19.delta.abs() > 1).sum()), max_abs=float(b19.delta.abs().max()))
# 7 raw vs logit linear trend (test origins, R1, k=6): MAE
def lin_raw(y, k):
    p_ = 1 / (1 + np.exp(-y)); yy = p_[-k:]; x = np.arange(len(yy))
    return float(np.clip(np.polyval(np.polyfit(x, yy, 1), len(yy)), 0, 1)) * 100 if len(yy) >= 3 else float(p_[-1]) * 100
res = {"raw": [], "logit": []}
for t in (2020, 2021, 2022):
    hist, nn = FC.series_from(w, t, t); truth = FC.truth_from(w, t + 1, t + 1)
    for k_, y in hist.items():
        if k_ in truth:
            res["raw"].append(abs(lin_raw(y, 6) - truth[k_]))
            res["logit"].append(abs(float(FC.expit(FC.m3_lintrend(y, {"k": 6}))) - truth[k_]))
out["lintrend_raw_vs_logit_mae"] = {k: float(np.mean(v_)) for k, v_ in res.items()}
(ROOT / "results/review_r1b.json").write_text(json.dumps(out, indent=1, default=float))
print(json.dumps(out, indent=1, default=float))

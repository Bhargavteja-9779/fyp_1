#!/usr/bin/env python3
"""Analyses added after review C3R05 (post hoc). -> results/cycle3b.json
1 series-level exposure (country x indicator series with any cell revised >1 pp, or withdrawn, or any change)
2 pooled (all-country) estimates per indicator and data year: first release vs latest, from summed counts
3 cells first published in a release later than the one for their data year (late entries; release v holds data year v)
4 share of cells revised >1 pp by country
"""
import json, sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from amrrev.data.vintages import load_tidy, wide_cells
out = {}
rv = pd.read_csv(ROOT / "results/runs/a1a3/16f052fb66/seed_0/revision_table.csv.gz", dtype={"country": str}, keep_default_na=False)
for c in rv.columns:
    if c not in ("country", "group", "pathogen"):
        rv[c] = pd.to_numeric(rv[c], errors="coerce")
first = rv[rv.t.between(2014, 2024) & rv.pct_r_first.notna() & (rv.n_tested_first >= 10)].copy()
first["big"] = first.delta.abs() > 1
first["wd"] = first.pct_r_latest.isna()
first["any"] = (first.delta.abs() > 1e-6) | first.wd
s = first.groupby(["country", "group"]).agg(big=("big", "any"), wd=("wd", "any"), anyc=("any", "any"))
out["series"] = dict(n=int(len(s)), big=int(s.big.sum()), big_or_wd=int((s.big | s.wd).sum()), any_change=int(s.anyc.sum()))
# 2 pooled estimates: sum counts over countries present in both first and latest release for the same cell
p = first[first.n_r_first.notna() & first.n_r_latest.notna() & first.n_tested_latest.gt(0)]
g = p.groupby(["group", "t"]).agg(nf=("n_tested_first", "sum"), rf=("n_r_first", "sum"), nl=("n_tested_latest", "sum"), rl=("n_r_latest", "sum"), k=("country", "size"))
g = g[g.k >= 5]
g["d"] = 100 * (g.rl / g.nl - g.rf / g.nf)
out["pooled"] = dict(n=int(len(g)), gt1=int((g.d.abs() > 1).sum()), gt05=int((g.d.abs() > 0.5).sum()), max_abs=float(g.d.abs().max()),
                     gt1_list=[dict(group=a, t=int(b), d=round(float(v), 2)) for (a, b), v in g.d[g.d.abs() > 1].items()])
# 3 late entries
w = wide_cells(load_tidy())
w = w[w.pct_r.notna() & (w.n_tested >= 10) & w.t.between(2014, 2024)]
fv = w.groupby(["country", "group", "t"]).v.min().reset_index()
late = fv[fv.v > fv.t]
out["late_entries"] = dict(n=int(len(late)), by_country=late.country.value_counts().head(5).to_dict(),
                           by_t=late.t.value_counts().sort_index().to_dict())
# 4 by country
pr = first[first.delta.notna()]
bc = pr.groupby("country").big.agg(["mean", "size"])
out["by_country"] = {c: dict(share=round(float(r["mean"]), 4), n=int(r["size"])) for c, r in bc.iterrows()}
out["by_country_summary"] = dict(n_countries=int(len(bc)), n_zero=int((bc["mean"] == 0).sum()), max_share=float(bc["mean"].max()),
                                 top5=bc["mean"].sort_values(ascending=False).head(5).round(4).to_dict())
(ROOT / "results/cycle3b.json").write_text(json.dumps(out, indent=1, default=str))
print(json.dumps({k: v for k, v in out.items() if k != "by_country"}, indent=1, default=str))

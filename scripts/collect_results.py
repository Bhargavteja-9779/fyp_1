#!/usr/bin/env python3
"""Aggregate run outputs into results/metrics.json and results/statistics.json (single source for manuscript numbers)."""
import glob, json
from pathlib import Path
import yaml
ROOT = Path(__file__).resolve().parents[1]
def main():
    m, st = {}, {}
    for d in sorted(glob.glob(str(ROOT / "results/runs/a1a3/*/seed_0"))):
        c = yaml.safe_load(open(d + "/config.yaml"))
        if c.get("mode") != "full":
            continue
        m[f"a1a3_{c['tag']}"] = json.load(open(d + "/metrics.json"))
    for d in sorted(glob.glob(str(ROOT / "results/runs/amend2/*/seed_0"))):
        if yaml.safe_load(open(d + "/config.yaml")).get("mode") == "full":
            m["amend2"] = json.load(open(d + "/metrics.json"))
    a4 = json.load(open(ROOT / "results/a4_stats.json"))
    m["a4"] = a4["per_model"]
    sel = json.load(open(ROOT / "results/a4_selected_full.json"))
    m["a4_selected"] = sel
    st["a4_contrast_R2_minus_R1"] = a4["contrast_R2_minus_R1"]
    st["a4_rank_agreement"] = a4["rank_agreement"]
    st["a2_model"] = m["a1a3_main"].get("a2_model")
    st["a3"] = {k: v for k, v in m["a1a3_main"]["a3"].items() if k != "table"}
    st["notes"] = ("Cluster bootstrap over countries, 2000 replicates, seed 20261201; percentile 95% CIs; "
                   "A4 contrasts Holm-adjusted across 7 models within split; A2 Bayesian binomial mixed GLM (VB).")
    (ROOT / "results/metrics.json").write_text(json.dumps(m, indent=2, default=float))
    (ROOT / "results/statistics.json").write_text(json.dumps(st, indent=2, default=float))
    print("wrote metrics.json, statistics.json")
if __name__ == "__main__":
    main()

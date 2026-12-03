#!/usr/bin/env python3
"""Run all pre-registered analyses.
  python run_all.py --mode quick|full [--resume] [--only a1a3|a4_dev|a4_release] [--release --reason "..."]
Locked test/external evaluation of A4 requires --release and --reason; each access is logged in results/test_access_log.csv."""
from __future__ import annotations
import argparse, csv, datetime as dt, hashlib, json, os, platform, subprocess, sys, time
from pathlib import Path
import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from amrrev.data.vintages import load_tidy, wide_cells, revision_table, REGION, HEADLINE  # noqa: E402
from amrrev.analysis import revisions as RV, trends as TR  # noqa: E402
from amrrev.models import forecast as FC  # noqa: E402
from amrrev.statistics.bootstrap import cluster_boot  # noqa: E402

RES = ROOT / "results"
DEV_ORIGINS = list(range(2015, 2020))      # targets 2016-2020
TEST_ORIGINS = list(range(2020, 2023))     # targets 2021-2023 (locked)
EXT_ORIGINS = [2023, 2024]                 # targets 2024-2025 (external, later period)
REGIMES = ["R1", "R3", "R2"]  # R3 reuses R1 predictions; run before R2
MODELS = list(FC.GRIDS)

def chash(cfg) -> str:
    return hashlib.sha256(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:10]

def git_commit() -> str:
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip()
    except Exception:
        return "unknown"

def env_info() -> dict:
    return dict(python=platform.python_version(), platform=platform.platform(), cpu_count=os.cpu_count(),
                device="cpu", commit=git_commit(), time_utc=dt.datetime.now(dt.UTC).isoformat(timespec="seconds"))

def run_dir(exp, cfg, seed):
    d = RES / "runs" / exp / chash(cfg) / f"seed_{seed}"
    d.mkdir(parents=True, exist_ok=True)
    return d

def finish(d, cfg, metrics, preds=None, log=""):
    (d / "config.yaml").write_text(yaml.safe_dump(cfg, sort_keys=True))
    (d / "metrics.json").write_text(json.dumps(metrics, indent=2, default=float))
    if preds is not None:
        preds.to_csv(d / "predictions.csv.gz", index=False)
    (d / "log.txt").write_text(log)
    (d / "env.json").write_text(json.dumps(env_info(), indent=2))
    (d / "DONE").write_text("")

def mae(df):
    return float((df["pred"] - df["truth"]).abs().mean())

# ---------------- A1-A3 ----------------
def run_descriptive(w, mode, which="last", tag="main", b=2000, min_n=10, window=4):
    cfg = dict(exp="a1a3", which=which, tag=tag, b=b, min_n=min_n, window=window, mode=mode)
    d = run_dir("a1a3", cfg, 0)
    if (d / "DONE").exists():
        return json.loads((d / "metrics.json").read_text())
    t0 = time.time()
    if tag == "S6":  # exclude countries with >50% change in total tested isolates between consecutive years (latest release)
        lw = w[(w["v"] == w["v"].max()) & w["t"].between(2013, 2024)].groupby(["country", "t"])["n_tested"].sum().unstack()
        ch = (lw.pct_change(axis=1, fill_method=None).abs() > 0.5).any(axis=1)
        excluded = sorted(ch[ch].index); w = w[~w["country"].isin(excluded)]
    if tag == "S7":
        w = w[w["group"].isin(HEADLINE)]
    rev = revision_table(w)
    r = RV.primary_cells(rev, min_n=min_n)
    m = dict(a1=RV.a1_summary(r, b=b), o3=RV.o3_presence(rev, w), a2_crosstab=RV.a2_crosstab(r))
    m["a1_by_pathogen"] = RV.a1_by(r, "pathogen").to_dict("records")
    m["a1_by_year"] = RV.a1_by(r, "t").to_dict("records")
    m["a1_by_group"] = RV.a1_by(r, "group").to_dict("records")
    m["a1_by_region"] = RV.a1_by(r.assign(region=r["country"].map(REGION)), "region").to_dict("records")
    if tag == "S6":
        m["s6_excluded_countries"] = excluded
    try:
        m["a2_model"] = RV.a2_model(r).to_dict("records")
    except Exception as e:  # report, never hide
        m["a2_model_error"] = repr(e)
    if tag == "S2":  # historical revisions: data years 2000-2013, 2014 release vs latest
        hist = RV.primary_cells(revision_table(w, base_release=2014), min_n=min_n, years=(2000, 2013))
        m["s2_historical"] = RV.a1_summary(hist, b=b)
    fl = TR.a3_flags(w, window=window)
    if len(fl):
        fl["changed"] = fl["realtime"] != fl["latest"]
        e, lo, hi = cluster_boot(fl, lambda x: float(x["changed"].mean()), b=b)
        m["a3"] = dict(n=int(len(fl)), share_reclassified=dict(est=e, lo=lo, hi=hi),
                       kappa=TR.kappa(fl["realtime"], fl["latest"]),
                       table=pd.crosstab(fl["realtime"], fl["latest"]).to_dict())
    m["runtime_s"] = time.time() - t0
    rev.to_csv(d / "revision_table.csv.gz", index=False)
    finish(d, cfg, m, fl if len(fl) else None, log=f"cells={len(r)} flags={len(fl)}")
    return m

# ---------------- A4 ----------------
def run_forecasts(w, origins, regime, model, cfg, seed):
    return pd.concat([FC.forecast_origin(w, t, regime, model, cfg, seed) for t in origins], ignore_index=True)

def reuse_r1(w, origins, regime, model, cfg, seed, mode, exp="a4_dev", extra=None):
    """R3 uses the same training data as R1 (release t), so its point forecasts are identical by construction;
    re-score R1 predictions against the latest-release truth instead of refitting."""
    full = dict(exp=exp, regime="R1", model=model, mode=mode, **(extra or {}), **cfg)
    f = run_dir(exp, full, seed) / "predictions.csv.gz"
    if not f.exists():
        return None
    p = pd.read_csv(f)
    p = p[p["origin"].isin(origins)]
    latest = int(w["v"].max())
    out = []
    for t in sorted(p["origin"].unique()):
        truth = FC.truth_from(w, latest, t + 1)
        q = p[p["origin"] == t].copy()
        q["truth"] = [truth.get((c, g), np.nan) for c, g in zip(q["country"], q["group"])]
        out.append(q)
    p = pd.concat(out, ignore_index=True).dropna(subset=["truth"])
    p["regime"] = "R3"
    return p[[c for c in p.columns if not c.startswith(("lo", "hi"))]]

def a4_dev(w, mode):
    origins = DEV_ORIGINS if mode == "full" else DEV_ORIGINS[-2:]
    best = {}
    for regime in REGIMES:
        for model in MODELS:
            grid = FC.GRIDS[model] if mode == "full" else FC.GRIDS[model][:2]
            scores = []
            for cfg in grid:
                full = dict(exp="a4_dev", regime=regime, model=model, mode=mode, **cfg)
                seeds = range(10) if (model == "M7_gbm" and mode == "full") else [0]
                maes = []
                for s in seeds:
                    d = run_dir("a4_dev", full, s)
                    if not (d / "DONE").exists():
                        t0 = time.time()
                        p = reuse_r1(w, origins, regime, model, cfg, s, mode) if regime == "R3" else None
                        if p is None:
                            p = run_forecasts(w, origins, regime, model, cfg, s)
                        finish(d, full, dict(mae=mae(p), n=len(p), runtime_s=time.time() - t0), p)
                    maes.append(json.loads((d / "metrics.json").read_text())["mae"])
                scores.append((float(np.mean(maes)), cfg))
            sc, cfg = min(scores, key=lambda x: x[0])
            best[f"{regime}|{model}"] = dict(cfg=cfg, dev_mae=sc)
            print(regime, model, cfg, round(sc, 3), flush=True)
    (RES / f"a4_selected_{mode}.json").write_text(json.dumps(best, indent=2))
    return best

def log_access(reason, split):
    f = RES / "test_access_log.csv"
    new = not f.exists()
    with open(f, "a", newline="") as fh:
        wr = csv.writer(fh)
        if new:
            wr.writerow(["time_utc", "commit", "method_version", "split", "reason"])
        wr.writerow([dt.datetime.now(dt.UTC).isoformat(timespec="seconds"), git_commit(), "amrrev-0.1.0", split, reason])

def a4_release(w, mode, reason):
    best = json.loads((RES / f"a4_selected_{mode}.json").read_text())
    out = []
    for split, origins in (("test", TEST_ORIGINS), ("external", EXT_ORIGINS)):
        log_access(reason, split)
        for key, sel in best.items():
            regime, model = key.split("|")
            cfg = sel["cfg"]
            # residual quantiles for split-conformal intervals from development predictions
            dev_cfg = dict(exp="a4_dev", regime=regime, model=model, mode=mode, **cfg)
            seeds = range(10) if (model == "M7_gbm" and mode == "full") else [0]
            for s in seeds:
                dv = pd.read_csv(run_dir("a4_dev", dev_cfg, s) / "predictions.csv.gz")
                res = dv["truth"] - dv["pred"]
                q = {a: (float(res.quantile(a / 2)), float(res.quantile(1 - a / 2))) for a in (0.2, 0.05)}
                full = dict(exp="a4_release", split=split, regime=regime, model=model, mode=mode, **cfg)
                d = run_dir("a4_release", full, s)
                if not (d / "DONE").exists():
                    p = run_forecasts(w, origins if mode == "full" else origins[:1], regime, model, cfg, s)
                    for a, (lo, hi) in q.items():
                        p[f"lo{int(100*(1-a))}"] = p["pred"] + lo
                        p[f"hi{int(100*(1-a))}"] = p["pred"] + hi
                    finish(d, full, dict(mae=mae(p), n=len(p)), p, log=reason)
                p = pd.read_csv(d / "predictions.csv.gz")
                p["seed"] = s; p["split"] = split
                out.append(p)
    allp = pd.concat(out, ignore_index=True)
    allp.to_csv(RES / f"a4_release_predictions_{mode}.csv.gz", index=False)
    return allp

def run_amend2(w, mode, b=2000):
    from amrrev.analysis import amendment as AM
    cfg = dict(exp="amend2", b=b, mode=mode)
    d = run_dir("amend2", cfg, 0)
    if (d / "DONE").exists():
        return
    t0 = time.time()
    r = RV.primary_cells(revision_table(w), min_n=10)
    m = dict(u1_map=AM.u1_map_classes(r, b=b), u1_rank=AM.u1_rankings(r), u4=AM.u4_noise(w, b=b))
    fwd = ROOT / "data/interim/fwd_vintages.csv.gz"
    if not fwd.exists():
        print("WARNING: data/interim/fwd_vintages.csv.gz missing - run scripts/get_data_fwd.py; FWD-AMR replication (u2_fwd) skipped", flush=True)
        m["u2_fwd_missing"] = True
    if fwd.exists():
        m["u2_fwd"] = AM.u2_fwd(pd.read_csv(fwd, dtype={"country": str}, keep_default_na=False, na_values={"value": [""]}), b=b)
    m["runtime_s"] = time.time() - t0
    finish(d, cfg, m)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", default="quick", choices=["quick", "full"])
    ap.add_argument("--resume", action="store_true", default=True)
    ap.add_argument("--only", default=None)
    ap.add_argument("--release", action="store_true")
    ap.add_argument("--reason", default=None)
    ap.add_argument("--force", action="store_true", help="recompute units even if a DONE marker exists (a1a3, amend2)")
    a = ap.parse_args()
    if a.force:
        import shutil
        for exp in ("a1a3", "amend2"):
            for d in (RES / "runs" / exp).glob("*/seed_*"):
                cfg = yaml.safe_load(open(d / "config.yaml")) if (d / "config.yaml").exists() else {}
                if cfg.get("mode") == a.mode and (a.only in (None, exp)):
                    shutil.rmtree(d)
    tidy = load_tidy()
    if a.mode == "quick":  # every code path on a small subset
        keep = tidy["population"].str.startswith(("Escherichia coli", "Klebsiella pneumoniae"))
        tidy = tidy[keep & tidy["dataset_id"].notna()]
        tidy = tidy[tidy["country"].isin(sorted(tidy["country"].unique())[:8])]
    w = wide_cells(tidy)
    RES.mkdir(exist_ok=True)
    b = 2000 if a.mode == "full" else 50
    if a.only in (None, "a1a3"):
        run_descriptive(w, a.mode, b=b)
        if a.mode == "full":
            run_descriptive(wide_cells(tidy, "first"), a.mode, which="first", tag="S1", b=b)
            run_descriptive(w, a.mode, tag="S2", b=b)
            run_descriptive(w, a.mode, tag="S3", b=b, min_n=0)
            run_descriptive(w, a.mode, tag="S5", b=b, window=5)
            run_descriptive(w, a.mode, tag="S6", b=b)
            run_descriptive(w, a.mode, tag="S7", b=b)
    if a.only in (None, "amend2"):
        run_amend2(w, a.mode, b=b)
    if a.only in (None, "a4_dev"):
        a4_dev(w, a.mode)
    if a.only == "a4_release" or (a.only is None and a.release):
        if not (a.release and a.reason):
            sys.exit("Refusing locked test/external evaluation without --release and --reason")
        a4_release(w, a.mode, a.reason)

if __name__ == "__main__":
    main()

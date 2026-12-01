"""A4: one-year-ahead forecasts of %R under vintage-aware regimes (PREREGISTRATION §5).
Regimes: R1 train=release t, truth=release t+1 (first estimate of t+1)
         R2 train=latest release truncated at t, truth=latest value of t+1
         R3 train=release t, truth=latest value of t+1"""
from __future__ import annotations
import warnings
import numpy as np
import pandas as pd

EPS = 0.5
MIN_N = 10
HIST_START = 2005

def logit_p(r, n):
    p = (r + EPS) / (n + 2 * EPS)
    return np.log(p / (1 - p))

def expit(x):
    return 100 / (1 + np.exp(-x))

# ---------------- per-series models -----------------
def m1_persist(y, cfg):
    return y[-1]

def m2_mean3(y, cfg):
    return float(np.mean(y[-3:]))

def m3_lintrend(y, cfg):
    k = cfg.get("k", 5)
    yy = y[-k:]
    if len(yy) < 3:
        return yy[-1]
    x = np.arange(len(yy))
    b = np.polyfit(x, yy, 1)
    return float(np.polyval(b, len(yy)))

def m4_ets(y, cfg):
    from statsmodels.tsa.holtwinters import ExponentialSmoothing
    yy = y[-cfg.get("k", 10):]
    if len(yy) < 4:
        return yy[-1]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        try:
            f = ExponentialSmoothing(yy, trend="add", damped_trend=True, initialization_method="estimated").fit(
                damping_trend=cfg.get("phi"), optimized=True)
            return float(f.forecast(1)[0])
        except Exception:
            return yy[-1]

def m5_arima(y, cfg):
    from statsmodels.tsa.arima.model import ARIMA
    yy = y[-cfg.get("k", 10):]
    if len(yy) < 5:
        return yy[-1]
    best, bestaic = yy[-1], np.inf
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for order, trend in (((0, 1, 0), "t"), ((1, 1, 0), "t"), ((0, 1, 1), "t"), ((1, 0, 0), "c"), ((0, 1, 0), "n")):
            try:
                f = ARIMA(yy, order=order, trend=trend).fit()
                if f.aic < bestaic:
                    bestaic, best = f.aic, float(f.forecast(1)[0])
            except Exception:
                continue
    return best

SERIES_MODELS = {"M1_persistence": m1_persist, "M2_mean3": m2_mean3, "M3_lintrend": m3_lintrend,
                 "M4_ets_damped": m4_ets, "M5_arima": m5_arima}

# ---------------- pooled models -----------------
def m6_eb_predict(hist: dict, cfg) -> dict:
    """Empirical-Bayes shrinkage of per-series logit-linear slopes toward the pathogen-drug group mean slope."""
    k = cfg.get("k", 5)
    rows = []
    for key, y in hist.items():
        yy = y[-k:]
        if len(yy) < 3:
            rows.append((key, yy[-1], 0.0, np.inf, yy[-1], len(yy))); continue
        x = np.arange(len(yy)); xc = x - x.mean()
        b = (xc * (yy - yy.mean())).sum() / (xc ** 2).sum()
        resid = yy - (yy.mean() + b * xc)
        se2 = (resid ** 2).sum() / max(len(yy) - 2, 1) / (xc ** 2).sum()
        rows.append((key, yy.mean(), b, se2, yy.mean() + b * (x[-1] + 1 - x.mean()), len(yy)))
    d = pd.DataFrame(rows, columns=["key", "level", "b", "se2", "raw", "len"])
    d["group"] = [k_[1] for k_ in d["key"]]
    out = {}
    for g, s in d.groupby("group"):
        ok = np.isfinite(s["se2"])
        mb = s.loc[ok, "b"].mean() if ok.any() else 0.0
        tau2 = max(s.loc[ok, "b"].var() - s.loc[ok, "se2"].mean(), 1e-6) if ok.sum() > 2 else 1e-6
        for _, r in s.iterrows():
            if not np.isfinite(r["se2"]):
                out[r["key"]] = r["raw"]; continue
            wgt = tau2 / (tau2 + r["se2"])
            bs = wgt * r["b"] + (1 - wgt) * mb
            out[r["key"]] = r["level"] + bs * ((r["len"] - 1) / 2 + 1)
    return out

def _features(y, n):
    lag = lambda j: y[-j] if len(y) >= j else y[0]
    return [lag(1), lag(2), lag(3), lag(1) - lag(2), np.mean(y[-3:]), np.log(n[-1] + 1), len(y)]

def m7_gbm_predict(train_hist: dict, train_n: dict, pred_hist: dict, pred_n: dict, cfg, seed=0) -> dict:
    """Pooled LightGBM on logit %R; training pairs built inside the training vintage only."""
    import lightgbm as lgb
    X, Y, G = [], [], []
    groups = sorted({k[1] for k in list(train_hist) + list(pred_hist)})
    gid = {g: i for i, g in enumerate(groups)}
    for key, y in train_hist.items():
        n = train_n[key]
        for j in range(3, len(y)):
            X.append(_features(y[:j], n[:j]) + [gid[key[1]]]); Y.append(y[j] - y[j - 1])
    if len(X) < 50:
        return {k: v[-1] for k, v in pred_hist.items()}
    model = lgb.LGBMRegressor(n_estimators=cfg.get("n_estimators", 200), learning_rate=cfg.get("lr", 0.05),
                              num_leaves=cfg.get("num_leaves", 15), min_child_samples=cfg.get("min_child", 20),
                              subsample=0.8, subsample_freq=1, colsample_bytree=0.9, random_state=seed, verbose=-1)
    model.fit(np.asarray(X, float), np.asarray(Y, float))
    keys = list(pred_hist)
    Xp = np.asarray([_features(pred_hist[k], pred_n[k]) + [gid[k[1]]] for k in keys], float)
    d = model.predict(Xp)
    return {k: pred_hist[k][-1] + d[i] for i, k in enumerate(keys)}

GRIDS = {
    "M1_persistence": [{}], "M2_mean3": [{}],
    "M3_lintrend": [{"k": k} for k in (3, 4, 5, 6, 8)],
    "M4_ets_damped": [{"k": k, "phi": phi} for k in (6, 10) for phi in (None, 0.8, 0.9)],
    "M5_arima": [{"k": k} for k in (6, 8, 10)],
    "M6_eb_shrink": [{"k": k} for k in (3, 4, 5, 6, 8)],
    "M7_gbm": [{"n_estimators": ne, "lr": lr, "num_leaves": nl} for ne in (100, 300) for lr in (0.03, 0.1) for nl in (7, 15, 31)],
}

def _call(args):
    model, y, cfg = args
    return SERIES_MODELS[model](y, cfg)

# ---------------- data assembly -----------------
def series_from(w: pd.DataFrame, v: int, t: int):
    """Histories (logit %R, n) for each (country, group) from release v, data years HIST_START..t."""
    s = w[(w["v"] == v) & (w["t"] <= t) & (w["t"] >= HIST_START) & w["n_tested"].notna() & w["n_r"].notna()
          & (w["n_tested"] >= MIN_N)]
    hist, nn = {}, {}
    for (c, g), d in s.sort_values("t").groupby(["country", "group"]):
        if d["t"].max() != t or len(d) < 3:
            continue
        hist[(c, g)] = logit_p(d["n_r"].to_numpy(float), d["n_tested"].to_numpy(float))
        nn[(c, g)] = d["n_tested"].to_numpy(float)
    return hist, nn

def truth_from(w: pd.DataFrame, v: int, t1: int) -> dict:
    s = w[(w["v"] == v) & (w["t"] == t1) & (w["n_tested"] >= MIN_N) & w["n_r"].notna()]
    return {(r.country, r.group): 100 * r.n_r / r.n_tested for r in s.itertuples()}

def forecast_origin(w, t, regime, model, cfg, seed=0):
    latest = int(w["v"].max())
    train_v = t if regime in ("R1", "R3") else latest
    truth_v = t + 1 if regime == "R1" else latest
    hist, nn = series_from(w, train_v, t)
    truth = truth_from(w, truth_v, t + 1)
    keys = [k for k in hist if k in truth]
    hist = {k: hist[k] for k in keys}; nn = {k: nn[k] for k in keys}
    if model in SERIES_MODELS:
        if model in ("M4_ets_damped", "M5_arima") and len(keys) > 50:
            from concurrent.futures import ProcessPoolExecutor
            import os
            with ProcessPoolExecutor(max_workers=os.cpu_count()) as ex:
                vals = list(ex.map(_call, [(model, hist[k], cfg) for k in keys], chunksize=25))
            pred = dict(zip(keys, vals))
        else:
            pred = {k: SERIES_MODELS[model](hist[k], cfg) for k in keys}
    elif model == "M6_eb_shrink":
        pred = m6_eb_predict(hist, cfg)
    else:
        th, tn = series_from(w, train_v, t)
        pred = m7_gbm_predict(th, tn, hist, nn, cfg, seed)
    return pd.DataFrame([dict(country=k[0], group=k[1], origin=t, target=t + 1, regime=regime, model=model,
                              pred=float(expit(pred[k])), truth=float(truth[k])) for k in keys])

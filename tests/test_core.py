import json, subprocess, sys
from pathlib import Path
import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT))
from amrrev.data.vintages import choose_releases, revision_table
from amrrev.analysis.trends import cochran_armitage, kappa
from amrrev.models import forecast as FC
from amrrev.statistics.bootstrap import cluster_boot
import run_all as RA

def synth_w(seed=0, countries=6, groups=("E|A", "K|B"), years=range(2005, 2026), releases=range(2014, 2026)):
    rng = np.random.default_rng(seed); rows = []
    for c in range(countries):
        for g in groups:
            base = rng.uniform(.05, .4); slope = rng.normal(0, .01)
            truth = {t: min(max(base + slope * (t - 2005), .01), .95) for t in years}
            nmax = {t: int(rng.integers(50, 500)) for t in years}
            for v in releases:
                for t in years:
                    if t > v: continue
                    n = nmax[t] if v > t else int(nmax[t] * rng.uniform(.8, 1))  # late reporting
                    r = rng.binomial(n, truth[t])
                    rows.append(dict(v=v, country=f"C{c}", group=g, t=t, n_tested=n, n_r=r, pct_r=100 * r / n,
                                     pathogen=g.split("|")[0], pct_ir=np.nan, n_i=np.nan, n_s=np.nan))
    return pd.DataFrame(rows)

def test_release_choice():
    codes = ["2015.AMR.YEARLY", "2015.AMR.YEARLY.V1", "2018.AMR.YEARLY.V1", "2018.AMR.YEARLY.V2", "CURRENT.AMR.YEARLY"]
    assert choose_releases(codes) == {2015: "2015.AMR.YEARLY.V1", 2018: "2018.AMR.YEARLY.V2"}
    assert choose_releases(codes, "first") == {2015: "2015.AMR.YEARLY", 2018: "2018.AMR.YEARLY.V1"}

def test_split_disjoint():
    tgt = lambda o: {x + 1 for x in o}
    assert not (tgt(RA.DEV_ORIGINS) & tgt(RA.TEST_ORIGINS)) and not (tgt(RA.TEST_ORIGINS) & tgt(RA.EXT_ORIGINS))
    assert max(tgt(RA.DEV_ORIGINS)) < min(tgt(RA.TEST_ORIGINS)) < min(tgt(RA.EXT_ORIGINS))

def test_no_future_data():
    w = synth_w()
    hist, nn = FC.series_from(w, 2018, 2017)
    s = w[(w.v == 2018) & (w.t <= 2017) & (w.t >= FC.HIST_START)]
    for (c, g), y in hist.items():
        assert len(y) == len(s[(s.country == c) & (s.group == g)])  # only years <= origin from the chosen release

def test_revision_table_first_release():
    w = synth_w()
    rev = revision_table(w)
    row = rev[(rev.country == "C0") & (rev.group == "E|A") & (rev.t == 2016)].iloc[0]
    f = w[(w.v == 2016) & (w.t == 2016) & (w.country == "C0") & (w.group == "E|A")].pct_r.iloc[0]
    assert row.pct_r_first == pytest.approx(f)

def test_cochran_armitage_known():
    r = np.array([10, 20, 30, 40.]); n = np.array([100.] * 4); x = np.arange(4.)
    assert cochran_armitage(r, n, x) < 1e-6
    assert cochran_armitage(np.array([20, 20, 20, 20.]), n, x) == pytest.approx(1.0)

def test_kappa_perfect():
    a = pd.Series(["none", "increasing", "decreasing"]); assert kappa(a, a) == pytest.approx(1.0)

def test_bootstrap_deterministic():
    df = pd.DataFrame(dict(country=list("aabbcc"), x=[1, 2, 3, 4, 5, 6.]))
    assert cluster_boot(df, lambda d: d.x.mean(), b=50) == cluster_boot(df, lambda d: d.x.mean(), b=50)

def test_gbm_deterministic():
    w = synth_w()
    a = FC.forecast_origin(w, 2019, "R1", "M7_gbm", FC.GRIDS["M7_gbm"][0], seed=3)
    b = FC.forecast_origin(w, 2019, "R1", "M7_gbm", FC.GRIDS["M7_gbm"][0], seed=3)
    assert np.allclose(a.pred, b.pred)

def test_regime_truth_sources():
    w = synth_w()
    r1 = FC.forecast_origin(w, 2019, "R1", "M1_persistence", {})
    r2 = FC.forecast_origin(w, 2019, "R2", "M1_persistence", {})
    k = ("C0", "E|A")
    t1 = w[(w.v == 2020) & (w.t == 2020) & (w.country == k[0]) & (w.group == k[1])]
    t2 = w[(w.v == 2025) & (w.t == 2020) & (w.country == k[0]) & (w.group == k[1])]
    assert r1[(r1.country == k[0]) & (r1.group == k[1])].truth.iloc[0] == pytest.approx(100 * t1.n_r.iloc[0] / t1.n_tested.iloc[0])
    assert r2[(r2.country == k[0]) & (r2.group == k[1])].truth.iloc[0] == pytest.approx(100 * t2.n_r.iloc[0] / t2.n_tested.iloc[0])

def test_release_path_synthetic(tmp_path, monkeypatch):
    monkeypatch.setattr(RA, "RES", tmp_path)
    monkeypatch.setattr(RA, "MODELS", ["M1_persistence", "M6_eb_shrink"])
    w = synth_w()
    RA.a4_dev(w, "quick")
    p = RA.a4_release(w, "quick", "unit test on synthetic data")
    assert {"lo80", "hi80", "lo95", "hi95"} <= set(p.columns)
    log = pd.read_csv(tmp_path / "test_access_log.csv")
    assert set(log.split) == {"test", "external"}

def test_release_refused_without_reason():
    r = subprocess.run([sys.executable, str(ROOT / "run_all.py"), "--mode", "quick", "--only", "a4_release"],
                       capture_output=True, text=True, cwd=ROOT)
    assert r.returncode != 0 and "Refusing" in (r.stderr + r.stdout)

def test_wis_and_holm_and_mdc():
    sys.path.insert(0, str(ROOT / "scripts"))
    import a4_stats as S
    d = pd.DataFrame(dict(truth=[5.0], pred=[5.0], lo80=[4.0], hi80=[6.0], lo95=[3.0], hi95=[7.0]))
    # perfect median, truth inside both intervals: WIS = (0.1*2 + 0.025*4)/2.5
    assert float(S.wis(d).iloc[0]) == pytest.approx((0.1 * 2 + 0.025 * 4) / 2.5)
    adj = S.holm([0.01, 0.04, 0.03])
    assert list(np.round(adj, 3)) == [0.03, 0.06, 0.06]
    from amrrev.statistics.power import mdc as _mdc
    assert 0.11 < _mdc(0.1, 100) < 0.16

def test_r3_equals_r1_point_forecasts_for_series_models():
    w = synth_w()
    for md in ["M1_persistence", "M3_lintrend"]:
        a = FC.forecast_origin(w, 2019, "R1", md, FC.GRIDS[md][0]).set_index(["country", "group"]).pred
        b = FC.forecast_origin(w, 2019, "R3", md, FC.GRIDS[md][0]).set_index(["country", "group"]).pred
        common = a.index.intersection(b.index)
        assert np.allclose(a[common], b[common])

def test_mdc_has_nominal_power_by_simulation():
    from scipy.stats import norm
    rng = np.random.default_rng(1); n, p = 200, 0.2
    from amrrev.statistics.power import mdc as _mdc
    mdc = _mdc(p, n)
    a = rng.binomial(n, p, 4000) / n; b = rng.binomial(n, p + mdc, 4000) / n
    pp = (a + b) / 2; z = (b - a) / np.sqrt(pp * (1 - pp) * 2 / n)
    assert 0.74 < float((np.abs(z) > 1.96).mean()) < 0.86

def test_no_leakage_from_future_releases():
    w = synth_w(); w2 = w.copy()
    fut = w2.v > 2019
    w2.loc[fut, "n_r"] = (w2.loc[fut, "n_tested"] * 0.9).round()   # corrupt all later releases
    a = FC.forecast_origin(w, 2019, "R1", "M3_lintrend", {"k": 5}).set_index(["country", "group"]).pred
    hist_a, _ = FC.series_from(w, 2019, 2019); hist_b, _ = FC.series_from(w2, 2019, 2019)
    for k in hist_a:
        assert np.allclose(hist_a[k], hist_b[k])   # training inputs for origin 2019 are unaffected by later releases

#!/usr/bin/env python3
"""Every number used in the manuscript, computed from results/*.json -> results/manuscript_values.json.
The manuscript refers to these only through {{name}} placeholders (Part I.3)."""
import json
from pathlib import Path
import pandas as pd
R = Path(__file__).resolve().parents[1] / "results"
m = json.load(open(R / "metrics.json")); st = json.load(open(R / "statistics.json"))
V = {}
def pct(x, k=1): return f"{100*x:.{k}f}"
def ci(x, k=1, p=True, unit="%"):
    f = 100 if p else 1
    return f"{f*x['est']:.{k}f}{unit} (95% CI {f*x['lo']:.{k}f} to {f*x['hi']:.{k}f}{unit})"
def num(x, k=0): return f"{x:,.{k}f}"
a, a3 = m["a1a3_main"]["a1"], m["a1a3_main"]["a3"]
V.update(n_cells=num(a["n_cells"]), n_countries=num(a["n_countries"]), n_groups=num(a["n_groups"]),
         within1=pct(a["share_within_1pp"]), gt1=ci(a["share_gt1pp"]), gt2=ci(a["share_gt2pp"]), gt5=ci(a["share_gt5pp"], 2),
         gt1_1y=ci(a["share_gt1pp_1y"]), mean_delta=ci(a["mean_delta"], 3, False, " pp"), p99=f"{a['p99_abs']:.1f}",
         max_abs=f"{a['max_abs']:.1f}", zero=pct(a["share_exact_zero"]), ntested_changed=pct(a["share_n_changed_gt5pct"]),
         o3_union=num(m["a1a3_main"]["o3"]["n_union"]), o3_dis=num(m["a1a3_main"]["o3"]["disappeared"]),
         o3_dis_pct=pct(m["a1a3_main"]["o3"]["disappeared"] / m["a1a3_main"]["o3"]["n_union"]),
         o3_app=num(m["a1a3_main"]["o3"]["appeared"]))
x = m["a1a3_main"]["a2_crosstab"]
big = x["rev1_nchg0"] + x["rev1_nchg1"]
V.update(rev_big=num(big), rev_big_with_n=num(x["rev1_nchg1"]), rev_big_with_n_pct=pct(x["rev1_nchg1"] / big, 0),
         nchg_no_rev=num(x["rev0_nchg1"]))
bp = {r["pathogen"]: r for r in m["a1a3_main"]["a1_by_pathogen"]}
V.update(pa_gt1=pct(bp["Pseudomonas aeruginosa"]["share_gt1pp"]), ec_gt1=pct(bp["Escherichia coli"]["share_gt1pp"]),
         spn_gt1=pct(bp["Streptococcus pneumoniae"]["share_gt1pp"]))
by = {r["t"]: r for r in m["a1a3_main"]["a1_by_year"]}
V.update(y2014_gt1=pct(by[2014]["share_gt1pp"]), y2022_gt1=pct(by[2022]["share_gt1pp"]), y2024_gt1=pct(by[2024]["share_gt1pp"]))
reg = {r["region"]: r for r in m["a1a3_main"]["a1_by_region"]}
V.update(reg_north=pct(reg["North"]["share_gt1pp"]), reg_south=pct(reg["South"]["share_gt1pp"]))
a2 = {r["term"]: r for r in st["a2_model"]}
def orr(t): r = a2[t]; return f"{r['OR']:.2f} (95% CrI {r['lo']:.2f} to {r['hi']:.2f})"
V.update(or_pa=orr("C(pathogen)[T.Pseudomonas aeruginosa]"), or_post2019=orr("post2019"), or_years=orr("years_since_first"), or_logn=orr("log_n"))
tb = a3["table"]
V.update(a3_n=num(a3["n"]), a3_reclass=ci(a3["share_reclassified"]), a3_kappa=f"{a3['kappa']:.3f}",
         a3_inc_to_none=num(tb["none"]["increasing"]), a3_dec_to_none=num(tb["none"]["decreasing"]),
         a3_none_to_change=num(tb["increasing"]["none"] + tb["decreasing"]["none"]),
         a3_reversal=num(tb["decreasing"]["increasing"] + tb["increasing"]["decreasing"]))
for tag in ["S1", "S5", "S6", "S7"]:
    s = m[f"a1a3_{tag}"]
    V[f"{tag}_gt1"] = ci(s["a1"]["share_gt1pp"]); V[f"{tag}_reclass"] = ci(s["a3"]["share_reclassified"]); V[f"{tag}_cells"] = num(s["a1"]["n_cells"])
V["S6_n_excl"] = num(len(m["a1a3_S6"]["s6_excluded_countries"]))
s2 = m["a1a3_S2"]["s2_historical"]; V.update(S2_cells=num(s2["n_cells"]), S2_gt1=ci(s2["share_gt1pp"]), S2_gt5=ci(s2["share_gt5pp"], 2))
am = m["amend2"]; u1, rk, u4, f = am["u1_map"], am["u1_rank"], am["u4"], am["u2_fwd"]
V.update(map_changed=ci(u1["share_class_changed"]), rank_rho_min=f"{rk['min_rho']:.2f}", rank_n=num(rk["n_group_years"]),
         top5_changed=pct(rk["share_top5_changed"]), top5_n=num(rk["n_top5_changed"]),
         fwd_cells=num(f["primary"]["n_cells"]), fwd_within1=pct(f["primary"]["share_within_1pp"]), fwd_gt1=ci(f["primary"]["share_gt1pp"]),
         fwd_hist_cells=num(f["historical"]["n_cells"]), fwd_hist_gt1=ci(f["historical"]["share_gt1pp"]),
         fwd_a3_n=num(f["a3"]["n"]), fwd_a3_reclass=ci(f["a3"]["share_reclassified"]), fwd_kappa=f"{f['a3']['kappa']:.3f}",
         noise_pairs=num(u4["n_pairs"]), noise_obs=f"{u4['mean_obs_abs_change']:.2f}", noise_exp=f"{u4['mean_expected_abs_change_noise']:.2f}",
         noise_ratio=pct(u4["ratio_noise_to_observed"], 0), noise_signif=ci(u4["share_changes_significant"]),
         mdc_year=str(u4["latest_data_year"]), mdc_median=f"{u4['mdc_median_pp']:.1f}",
         mdc_iqr=f"{u4['mdc_iqr'][0]:.1f} to {u4['mdc_iqr'][1]:.1f}", mdc_q1=f"{u4['mdc_by_n_quartile']['Q1 (smallest)']:.1f}",
         mdc_q4=f"{u4['mdc_by_n_quartile']['Q4 (largest)']:.1f}", mdc_ec=f"{u4['mdc_by_pathogen']['Escherichia coli']:.1f}",
         mdc_acin=f"{u4['mdc_by_pathogen']['Acinetobacter spp.']:.1f}")
A = pd.DataFrame(m["a4"]); C = pd.DataFrame(st["a4_contrast_R2_minus_R1"])
def mae(sp, rg, md): r = A[(A.split == sp) & (A.regime == rg) & (A.model == md)].iloc[0]; return f"{r.mae:.2f} pp (95% CI {r.mae_lo:.2f} to {r.mae_hi:.2f})"
V.update(test_n=num(A[(A.split == "test") & (A.regime == "R1")].n.iloc[0]), ext_n=num(A[(A.split == "external") & (A.regime == "R1")].n.iloc[0]),
         test_persist=mae("test", "R1", "M1_persistence"), test_gbm=mae("test", "R1", "M7_gbm"), test_lin=mae("test", "R1", "M3_lintrend"),
         ext_persist=mae("external", "R1", "M1_persistence"), ext_gbm=mae("external", "R1", "M7_gbm"),
         max_abs_contrast=f"{C['diff'].abs().max():.3f}", n_holm_sig=num((C.p_holm < 0.05).sum()))
sig = C[C.p_holm < 0.05]
NM = {"M1_persistence": "persistence", "M2_mean3": "the 3-year mean", "M3_lintrend": "the linear trend", "M4_ets_damped": "damped ETS",
      "M5_arima": "ARIMA", "M6_eb_shrink": "the empirical-Bayes shrunk trend", "M7_gbm": "gradient boosting"}
V["holm_sig_desc"] = "; ".join(f"{NM[r.model]} on the {r.split} set, {r['diff']:+.3f} pp (95% CI {r.lo:.3f} to {r.hi:.3f}; Holm-adjusted p = {r.p_holm:.3f})" for _, r in sig.iterrows())
ra = st["a4_rank_agreement"]; V.update(tau_test=f"{ra['test']['R1_vs_R2']:.2f}", tau_ext=f"{ra['external']['R1_vs_R2']:.2f}")
T = A[(A.split == "test") & (A.regime == "R1")]
V.update(cov80_min=f"{T.cov80.min():.2f}", cov80_max=f"{T.cov80.max():.2f}", cov95_min=f"{T.cov95.min():.2f}", cov95_max=f"{T.cov95.max():.2f}")
acc = pd.read_csv(R / "test_access_log.csv"); V["n_test_access"] = num(len(acc))
(R / "manuscript_values.json").write_text(json.dumps(V, indent=1, ensure_ascii=False))
print(len(V), "values"); [print(k, "=", v) for k, v in V.items()]

# ---- values added for review round R0 (results/extra_r0.json) ----
X = json.load(open(R / "extra_r0.json")); fl = X["flow"]
V.update(flow_first=num(fl["n_ge10"]), flow_primary=num(fl["in_latest"]), flow_withdrawn=num(fl["withdrawn"]),
         flow_withdrawn_pct=pct(fl["withdrawn"] / fl["n_ge10"]), groups_first=num(fl["groups_first"]),
         withdrawn_spn=num(X["withdrawn_by_pathogen"].get("Streptococcus pneumoniae", 0)),
         withdrawn_spn_pct=pct(X["withdrawn_by_pathogen"].get("Streptococcus pneumoniae", 0) / fl["withdrawn"], 0),
         noise_var_share=pct(X["noise_variance_share"], 0),
         ir_pa=f"{X['ir_gap']['Pseudomonas aeruginosa|<=2018']['mean_gap']:.1f}", ir_ec=f"{X['ir_gap']['Escherichia coli|<=2018']['mean_gap']:.1f}",
         ir_spn=f"{X['ir_gap']['Streptococcus pneumoniae|<=2018']['mean_gap']:.1f}",
         ext24_max=f"{X['max_abs_external2024_contrast']:.3f}", contrast_pct_mae=f"{X['max_contrast_pct_of_persistence_mae']:.1f}")
A3 = A[(A.split == "test") & (A.regime == "R3")]
V.update(test_r3_persist=mae("test", "R3", "M1_persistence"), gbm_seed_sd=f"{A[(A.model == 'M7_gbm') & (A.split == 'test') & (A.regime == 'R1')].mae_seed_sd.iloc[0]:.3f}",
         test_rmse_persist=f"{A[(A.split == 'test') & (A.regime == 'R1') & (A.model == 'M1_persistence')].rmse.iloc[0]:.2f}",
         test_rmse_gbm=f"{A[(A.split == 'test') & (A.regime == 'R1') & (A.model == 'M7_gbm')].rmse.iloc[0]:.2f}")
V["share_gt2_s4"] = V["gt2"]
(R / "manuscript_values.json").write_text(json.dumps(V, indent=1, ensure_ascii=False))

# ---- values for R0 verification fixes ----
X = json.load(open(R / "extra_r0.json"))
mp = X["model_minus_persistence_R1"]
def d(k): v = mp[k]; return f"{v['diff']:+.2f} pp (95% CI {v['lo']:.2f} to {v['hi']:.2f})"
V.update(gbm_minus_persist_test=d("test|M7_gbm"), gbm_minus_persist_ext=d("external|M7_gbm"),
         arima_minus_persist_test=d("test|M5_arima"), lin_minus_persist_test=d("test|M3_lintrend"), ets_minus_persist_test=d("test|M4_ets_damped"),
         n_worse_than_persist=num(sum(1 for v in mp.values() if v["lo"] > 0)), n_contrasts_persist=num(len(mp)),
         n_better_than_persist=num(sum(1 for v in mp.values() if v["hi"] < 0)),
         target_floor=f"{X['target_noise_floor_mae']:.2f}", phi=f"{X['dispersion_median']:.1f}",
         phi_iqr=f"{X['dispersion_iqr'][0]:.1f} to {X['dispersion_iqr'][1]:.1f}",
         r_collinear=f"{X['corr_post2019_years_since_first']:.2f}")
g = X["a2_glm_cluster"]
def go(k): v = g[k]; return f"{v['OR']:.2f} (95% CI {v['lo']:.2f} to {v['hi']:.2f})"
V.update(glm_pa=go("C(pathogen)[T.Pseudomonas aeruginosa]"), glm_post2019=go("post2019"), glm_years=go("years_since_first"), glm_logn=go("log_n"))
pa = {r["pathogen"]: r for r in m["a1a3_main"]["a1_by_pathogen"]}
V["max_other_pathogen_gt1"] = pct(max(r["share_gt1pp"] for k, r in pa.items() if k != "Pseudomonas aeruginosa"))
V.pop("o3_union", None)
(R / "manuscript_values.json").write_text(json.dumps(V, indent=1, ensure_ascii=False))

# ---- values for review rounds R1–R7 (results/review_r1.json) ----
Y = json.load(open(R / "review_r1.json"))
def c2(x, k=1): return f"{100*x['est']:.{k}f}% (95% CI {100*x['lo']:.{k}f} to {100*x['hi']:.{k}f}%)"
g10 = sorted(Y["groups_over_10pct"], key=lambda r: -r["share_big"])
pip = [r for r in g10 if "Piperacillin" in r["group"]][0]; comb = [r for r in g10 if "Combined" in r["group"]][0]
V.update(unchanged_tol=pct(Y["share_unchanged_tol"]), pa_comb_share=c2(comb["ci"], 0), pa_pip_share=c2(pip["ci"], 0),
         pa_pip_n=num(pip["n"]), pa_comb_n=num(comb["n"]), pa_pip_down=pct(pip["share_big_down"], 0), pa_pip_mean_big=f"{pip['mean_delta_big']:.1f}",
         n_groups_over10=num(len(g10)), pa_share_big=pct(Y["pa_share_of_big"], 0),
         period_early=c2(Y["period_share_big"]["2014-2020"]), period_late=c2(Y["period_share_big"]["2021-2024"]))
jr = Y["big_revision_jump_release"]; nb = sum(jr.values())
V.update(jump_2019=num(jr.get("2019", 0)), jump_2021=num(jr.get("2021", 0)), jump_n=num(nb), jump_2019_2021_pct=pct((jr.get("2019", 0) + jr.get("2021", 0)) / nb, 0))
tr = {f"{t['from_release']}-{t['to_release']}": t for t in Y["release_transitions"]}
V.update(tr1819_changed=pct(tr["2018-2019"]["share_changed"]), tr2021_changed=pct(tr["2020-2021"]["share_changed"]),
         tr_other_max=pct(max(t["share_changed"] for k, t in tr.items() if k not in ("2018-2019", "2020-2021"))))
wc = Y["withdrawn_causes"]; wo = Y["withdrawn_other_by_group_top"]
V.update(wd_threshold=num(wc.get("first-release n 10-19 (publication threshold)", 0)), wd_discontinued=num(wc.get("group discontinued", 0)),
         wd_spn_pen=num(wo.get("Streptococcus pneumoniae|Penicillins", 0)),
         wd_residual=num(wc.get("other", 0) - wo.get("Streptococcus pneumoniae|Penicillins", 0)),
         incl_wd_n=num(Y["incl_withdrawn_with_counts"]["n_added"]), incl_wd_gt1=c2(Y["incl_withdrawn_with_counts"]["share_gt1"]),
         worst_case=pct(Y["worst_case_revised_or_withdrawn"]), worst_case_nonadmin=pct(Y["worst_case_excluding_administrative"]))
mg = Y["margins"]
V.update(m025=pct(mg["gt_0.25pp"]), m05=pct(mg["gt_0.5pp"]), m_rel=pct(mg["relative_gt10pct_of_first"]), m_se=pct(mg["gt_1se"]), m_w=pct(mg["isolate_weighted_gt1pp"]))
ct = Y["by_country_top"]; top = list(ct.items())[0]
V.update(cty_top=f"{top[0]}", cty_top_share=pct(top[1]["share"]), cty_zero=num(Y["n_countries_zero"]))
V.update(a3_trend_n=num(Y["a3_any_trend"]["n"]), a3_trend_changed=c2(Y["a3_any_trend"]["share_changed"]),
         a3_kappa_ci=f"{Y['a3_kappa_ci']['est']:.3f} (95% CI {Y['a3_kappa_ci']['lo']:.3f} to {Y['a3_kappa_ci']['hi']:.3f})")
V.update(vs_z=c2(Y["variance_share_z"], 0), var_z=f"{Y['var_z']:.2f}", mdc_od=f"{Y['mdc_overdispersed_median']:.1f}",
         mdc_p2=f"{Y['mdc_by_prevalence']['p<2%']:.1f}", mdc_p25=f"{Y['mdc_by_prevalence']['>=25%']:.1f}")
mv = Y["model_vs_persistence_holm"]
V.update(n_worse_holm=num(sum(1 for r in mv if r["p_holm"] < 0.05 and r["diff"] > 0)), n_better_holm=num(sum(1 for r in mv if r["p_holm"] < 0.05 and r["diff"] < 0)),
         n_mv=num(len(mv)), eq_margin=f"{Y['equivalence_margin_pp']:.1f}")
gbw = [r for r in mv if r["model"] == "M7_gbm"]
V.update(gbm_w_test=f"{[r for r in gbw if r['split']=='test'][0]['weighted_diff']:+.2f}", gbm_w_ext=f"{[r for r in gbw if r['split']=='external'][0]['weighted_diff']:+.2f}")
pa_steps = Y["pa_step_mean_by_transition"]
V.update(pa_step_1920=f"{pa_steps['2019->2020']:.1f}", pa_step_range=f"{min(pa_steps.values()):.1f} to {max(pa_steps.values()):.1f}")
av = Y["archive_version_comparison"]
V.update(dup_2018_only=num(av["2018.AMR.YEARLY.V1 vs 2018.AMR.YEARLY.V2"]["only_a"]), dup_2015_differ=num(av["2015.AMR.YEARLY vs 2015.AMR.YEARLY.V1"]["differ"]))
(R / "manuscript_values.json").write_text(json.dumps(V, indent=1, ensure_ascii=False))

# ---- verification of R1–R7 (results/review_r1b.json) ----
Z = json.load(open(R / "review_r1b.json"))
V.update(vs_raw=c2(Z["var_share_raw"], 0), vs_z_robust=pct(Z["var_share_z_robust"], 0),
         pip_step_1920=f"{Z['pip_step_by_transition']['2019-2020']['mean']:+.1f}",
         pip_step_range=f"{min(v['mean'] for v in Z['pip_step_by_transition'].values()):+.1f} to {max(v['mean'] for v in Z['pip_step_by_transition'].values()):+.1f}",
         others_step_1920=f"{Z['others_step_2019_2020']:+.1f}", worst_case_nonadmin=pct(Z["worst_case_excl_admin_and_spn"]),
         base19_n=num(Z["baseline2019_target_groups"]["n"]), base19_gt1=num(Z["baseline2019_target_groups"]["n_gt1"]),
         base19_max=f"{Z['baseline2019_target_groups']['max_abs']:.1f}",
         lin_raw=f"{Z['lintrend_raw_vs_logit_mae']['raw']:.2f}", lin_logit=f"{Z['lintrend_raw_vs_logit_mae']['logit']:.2f}")
for k in ["zero", "noise_var_share", "noise_ratio", "noise_obs", "noise_exp", "pa_step_1920", "pa_step_range", "o3_dis_pct"]:
    V.pop(k, None)
(R / "manuscript_values.json").write_text(json.dumps(V, indent=1, ensure_ascii=False))

# ---- values for review rounds R08–R13 (results/review_r2.json) ----
Q = json.load(open(R / "review_r2.json"))
dv = Q["dev_r2_minus_r1"]
V.update(big_nchg_pct=pct(Q["big_n_changed_share"], 0), pip_nchg_pct=pct(Q["pip_n_changed_share"], 0), comb_down_pct=pct(Q["comb_down_share"], 0),
         n_episodes=num(Q["n_episodes_country_pathogen_release"]), n_big_countries=num(Q["n_countries_with_big"]),
         perm_p=f"{Q['perm_p']:.4f}", pa_big_countries=num(Q["pa_big_countries"]), pa_top_country=pct(Q["pa_big_top_country_share"], 0),
         dev_max_all=f"{max(abs(v['all']['diff']) for v in dv.values()):.2f}",
         dev_pa_range=f"{min(v['pa']['lo'] for v in dv.values()):.2f} to {max(v['pa']['hi'] for v in dv.values()):.2f}")
(R / "manuscript_values.json").write_text(json.dumps(V, indent=1, ensure_ascii=False))

# ---- verification of R09–R13 ----
Q = json.load(open(R / "review_r2.json")); cl = Q["country_level_pa_vs_other"]
V.update(cl_n=num(cl["n_countries"]), cl_higher=num(cl["n_higher"]), cl_equal=num(cl["n_equal"]), cl_p=f"{cl['p_wilcoxon']:.1e}".replace("e-0", " × 10^-"),
         u4_cells=num(Q["u4_cells_latest_year"]), pa_lin_dev=f"{Q['dev_r2_minus_r1']['M3_lintrend']['pa']['diff']:+.2f}")
V["cl_p"] = f"{cl['p_wilcoxon']:.6f}"
(R / "manuscript_values.json").write_text(json.dumps(V, indent=1, ensure_ascii=False))

# ---- cycle 1 (results/cycle1.json) ----
C1 = json.load(open(R / "cycle1.json"))
lg = {r["lag"]: r for r in C1["revision_by_lag"]}
def lc(r): return f"{100*r['share']:.1f}% (95% CI {100*r['lo']:.1f} to {100*r['hi']:.1f}%)"
V.update(lag1=lc(lg[1]), lag2=lc(lg[2]), lag4=lc(lg[4]), lag2_early=pct(C1["lag2_by_period"]["2014-2020"]), lag2_late=pct(C1["lag2_by_period"]["2021-2023"]))
ps, cs = C1["pip_step_2018_2019"], C1["comb_step_2020_2021"]
V.update(pip19_gt1=num(ps["gt1"]), pip19_down=num(ps["gt1_down"]), pip19_n=num(ps["n"]), pip19_nchg=num(ps["n_changed"]), pip19_mean=f"{ps['mean_d_gt1']:.1f}",
         comb21_n=num(cs["n"]), comb21_changed=num(cs["changed"]), comb21_nchg=num(cs["n_changed"]), comb21_larger=num(cs["n_larger"]),
         comb21_relN=f"{100*cs['median_rel_n']:.1f}", comb21_gt1=num(cs["gt1"]), others21_nchg=pct(C1["others_step_2020_2021_nchanged_share"]))
t4 = C1["changed_top4"]
V.update(top4_names=", ".join(t4.keys()), top4_share=pct(C1["changed_top4_share_of_all"], 0), unchanged_excl_top4=pct(C1["unchanged_excl_top4"]),
         excl_pa2_gt1=pct(C1["excl_pa2"]["gt1"]), excl_pa2_unch=pct(C1["excl_pa2"]["unchanged"]),
         fwd_wd=num(C1["fwd_primary_withdrawn"]["withdrawn"]), fwd_first=num(C1["fwd_primary_withdrawn"]["n_first"]),
         fwd_hist_wd=num(C1["fwd_hist_withdrawn"]["withdrawn"]), fwd_hist_n=num(C1["fwd_hist_withdrawn"]["n"]), fwd_hist_big=num(sum(C1["fwd_hist_big_populations"].values())),
         exp_max=f"{C1['exposed_max_abs_all']:.2f}", exp_ci=f"{C1['exposed_ci_extreme_all'][0]:.2f} to {C1['exposed_ci_extreme_all'][1]:.2f}",
         exp_pa_ci=f"{C1['exposed_pa_ci_extreme'][0]:.2f} to {C1['exposed_pa_ci_extreme'][1]:.2f}")
(R / "manuscript_values.json").write_text(json.dumps(V, indent=1, ensure_ascii=False))

# ---- cycle 1 batch 2 ----
C1 = json.load(open(R / "cycle1.json"))
hz = C1["hazard_since_2021_release"]
V.update(path_max=pct(C1["path_max_gt1"]), worst_path=pct(C1["worst_case_path_or_withdrawn"]), hz_n=num(hz["n"]), hz_gt1=num(hz["gt1"]),
         pa_all=pct(C1["pa_all_groups_gt1"]), non_pa=pct(C1["non_pa_gt1"]), ge5_gt1=pct(C1["gt1_among_first_ge5"]), lt1_share=pct(C1["share_first_lt1"]),
         trend_exp_n=num(C1["trend_exposed"]["n"]), trend_exp_changed=pct(C1["trend_exposed"]["changed"]))
peak = max(C1["release_step_hazard"], key=lambda h: h["gt1"] / max(h["n"], 1))
V["hz_pre_max"] = pct(max(h["gt1"] / h["n"] for h in C1["release_step_hazard"] if int(h["step"][:4]) < 2021))
(R / "manuscript_values.json").write_text(json.dumps(V, indent=1, ensure_ascii=False))

for k in ["perm_p", "cl_p", "cl_n", "cl_higher", "cl_equal"]:
    V.pop(k, None)
(R / "manuscript_values.json").write_text(json.dumps(V, indent=1, ensure_ascii=False))

# ---- cycle 2 (results/cycle2.json) ----
C2 = json.load(open(R / "cycle2.json"))
def ci3(x, d=1): return f"{100*x[0]:.{d}f}% (95% CI {100*x[1]:.{d}f} to {100*x[2]:.{d}f}%)"
wc = C2["withdrawn_counts"]; bp = C2["by_period"]; cl = C2["gt1_clustering"]; td = C2["trend_data_differs"]; pe = C2["persistence_exposed_by_indicator"]
V.update(wd_counts=num(wc["with_counts"]), wd_nocounts=num(wc["without_counts"]), wd_recomp_le1=num(wc["recomp_within_1pp"]), wd_recomp_gt1=num(wc["recomp_gt1"]),
         worst_counts=pct(C2["worst_case_counts_aware"]),
         p1417_gt1=ci3(bp["2014-2017"]["gt1"]), p1820_gt1=ci3(bp["2018-2020"]["gt1"]), p2124_gt1=ci3(bp["2021-2024"]["gt1"]),
         p1417_wd=ci3(bp["2014-2017"]["wd_or_gt1"]), p1417_gone=ci3(bp["2014-2017"]["gone_or_gt1"]), p1820_wd=ci3(bp["2018-2020"]["wd_or_gt1"]),
         p1417_nfirst=num(bp["2014-2017"]["n_first"]),
         gt1_ci_ind=f"{100*cl['indicator'][1]:.1f} to {100*cl['indicator'][2]:.1f}%", gt1_ci_two=f"{100*cl['two-way'][1]:.1f} to {100*cl['two-way'][2]:.1f}%",
         n_ind_prim=num(C2["n_indicators_prim"]), excl_pa2_two=ci3(C2["gt1_excl_pa2_twoway"]),
         trend_diff_n=num(td["n_differs"]), trend_diff_changed=pct(td["changed_share_in_differs"]), trend_changed_total=num(td["changed_total"]),
         trend_changed_in_diff=num(td["changed_in_differs"]),
         pip_pers=f"{pe['pa_pip']['diff']:.2f} pp (95% CI {pe['pa_pip']['lo']:.2f} to {pe['pa_pip']['hi']:.3f})", pip_pers_rel=pct(abs(pe['pa_pip']['diff']) / pe['pa_pip']['mae_r1'], 0),
         pip_pers_n=num(pe["pa_pip"]["n"]),
         comb_pers=f"{pe['pa_combined']['diff']:.2f} pp (95% CI {pe['pa_combined']['lo']:.2f} to {pe['pa_combined']['hi']:.2f})",
         all_pers=f"{pe['all']['diff']:.2f} pp (95% CI {pe['all']['lo']:.2f} to {pe['all']['hi']:.2f})",
         wd_top3=", ".join(f"{x['country']} {100*x['share']:.0f}%" for x in C2["withdrawn_by_country_top3"]), late_appearing=num(C2["late_appearing"]),
         uk_last=str(C2["uk_last_data_year"]), spn_total=num(wc["by_pathogen_group"]["S. pneumoniae penicillin"]["n"]),
         spn_thr=num(wc["by_pathogen_group"]["S. pneumoniae penicillin"]["n"] - int(str(V["wd_spn_pen"]).replace(",", ""))))
(R / "manuscript_values.json").write_text(json.dumps(V, indent=1, ensure_ascii=False))

# ---- cycle 2 batch 2 ----
C2 = json.load(open(R / "cycle2.json"))
ca, ms, tr = C2["composite_all"], C2["margin_shares"], C2["trend_transitions"]
V.update(comp_all=ci3(ca["wd_or_gt1"]), comp_gone_all=ci3(ca["gone_or_gt1"]), m01=pct(ms["0.1"]), m025=pct(ms["0.25"]),
         any_diff=pct(C2["share_any_difference_1e6"]), unch_1e12=pct(C2["unchanged_1e12"]), tiny_n=num(C2["tiny_diff"]["n"]),
         o2_gt5=pct(C2["o2"]["share_abs_gt5pct"]),
         tr_to_none=num(tr.get("decreasing->none", 0) + tr.get("increasing->none", 0)), tr_from_none=num(tr.get("none->decreasing", 0) + tr.get("none->increasing", 0)),
         tr_reversed=num(tr.get("increasing->decreasing", 0) + tr.get("decreasing->increasing", 0)),
         pip19_big=num(C2["pip19_big_n_changed"]["n_big"]), pip19_big_nchg=num(C2["pip19_big_n_changed"]["with_n_change"]),
         large_n=num(C2["large_vs_mdc"]["n"]), large_exceed_mdc=num(C2["large_vs_mdc"]["exceed_mdc"]),
         r3_max=f"{C2['r3_max_abs']:.3f}", r3_ci=f"{C2['r3_ci_extreme'][0]:.3f} to {C2['r3_ci_extreme'][1]:.3f}")
(R / "manuscript_values.json").write_text(json.dumps(V, indent=1, ensure_ascii=False))

# ---- positive control (results/positive_control.json) ----
PC = json.load(open(R / "positive_control.json"))
def pc_min(d):
    ok = [g["fraction"] for g in PC["grid"] if g["delta_pp"] == d and g["detect_share"] >= 0.8]
    return pct(min(ok), 0) if ok else "none tested"
V.update(pc_f5=pc_min(5.0), pc_f2=pc_min(2.0), pc_f1=pc_min(1.0), pc_n=num(PC["n"]),
         pip19_pers=f"{C2['persistence_exposed_by_indicator']['pa_pip']['target2019']['diff']:.2f}",
         pip19_pers_n=num(C2["persistence_exposed_by_indicator"]["pa_pip"]["target2019"]["n"]))
(R / "manuscript_values.json").write_text(json.dumps(V, indent=1, ensure_ascii=False))

# ---- cycle 3 (results/cycle3.json, results/report_crosscheck.json) ----
C3 = json.load(open(R / "cycle3.json")); XC = json.load(open(R / "report_crosscheck.json"))
vh, mr, lr, et = C3["vs_ci_halfwidth"], C3["mean_revision"], C3["late_rate"], C3["external_targets"]
def pcf(mode, d):
    ok = [g["fraction"] for g in C3["positive_control_fine"]["grid"] if g["mode"] == mode and g["delta_pp"] == d and g["detect_share"] >= 0.8]
    return f"{100*min(ok):g}" if ok else "none tested"
V.update(big_outside_ci=num(vh["big_outside"]), big_n3=num(vh["n_big"]), chg_n=num(vh["n_changed"]), chg_outside_ci=num(vh["changed_outside"]),
         mean_rev_two=f"{mr['two-way'][1]:.3f} to {mr['two-way'][2]:.3f} pp",
         late_upper=f"{100*lr['upper95']:.2f}", late_rate=f"{100*lr['rate']:.2f}",
         holm14_n=num(C3["n_sig_holm14"]), ext_n=num(et["n"]), ext_2025=num(et["n_2025"]), ext_ident=num(et["identical_truth"]),
         pcd_f5=pcf("downward", 5.0), pcd_f2=pcf("downward", 2.0), pcd_f1=pcf("downward", 1.0), pc_sims=num(C3["positive_control_fine"]["sims"]),
         big_n_unch=num(C3["big_n_unchanged"]["n_unchanged"]),
         xc_n=num(XC["n_matched"]), xc_agree=num(XC["both_agree"]), xc_small=num(XC["disagreement_classes"]["small_n_same_pct"]),
         xc_art=num(XC["disagreement_classes"]["text_extraction_artefact"]), xc_sub=num(XC["disagreement_classes"]["substantive"]),
         xc_groups=num(len(XC["groups"])), xc_agree_pct=pct(XC["both_agree"] / XC["n_matched"]))
(R / "manuscript_values.json").write_text(json.dumps(V, indent=1, ensure_ascii=False))

# ---- cycle 3 batch 1b (results/cycle3b.json; review C3R05) ----
C3B = json.load(open(R / "cycle3b.json"))
se, po, le, cs = C3B["series"], C3B["pooled"], C3B["late_entries"], C3B["by_country_summary"]
V.update(ser_n=num(se["n"]), ser_big=num(se["big"]), ser_big_pct=pct(se["big"] / se["n"]), ser_bigwd=num(se["big_or_wd"]),
         ser_bigwd_pct=pct(se["big_or_wd"] / se["n"]), ser_any_pct=pct(se["any_change"] / se["n"]),
         pool_n=num(po["n"]), pool_gt1=num(po["gt1"]), pool_max=f"{po['max_abs']:.1f}",
         pool_pip=num(sum(1 for x in po["gt1_list"] if x["group"].startswith("Pseudomonas"))),
         pool_acb=num(sum(1 for x in po["gt1_list"] if x["group"].startswith("Acinetobacter"))),
         late_n=num(le["n"]), cty3_n=num(cs["n_countries"]), cty3_zero=num(cs["n_zero"]), cty3_max=pct(cs["max_share"]),
         cty3_top=" and ".join(f"{100*v:.1f}%" for v in list(cs["top5"].values())[:3]).replace(" and ", ", ", 1))
(R / "manuscript_values.json").write_text(json.dumps(V, indent=1, ensure_ascii=False))

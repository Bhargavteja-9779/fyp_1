# Review R04 — methodologist and code auditor

## Summary of the paper
The authors compile the archived annual EARS-Net releases (2014–2025) from the ECDC Surveillance Atlas and compare each country × pathogen–antimicrobial group × data-year percentage resistant (%R) in its first release with the latest release. They find that 1.6% of 8,894 retained cells moved by more than 1 pp, that 5.3% of first-release cells were withdrawn, and that 4-year trend classes, map classes and country rankings almost never change. A seven-model, three-regime (R1 real-time, R2 latest-data, R3 mixed) forecasting experiment shows that the data version barely changes MAE (at most 0.013 pp) and that no model beats persistence. A replication on three FWD-AMR releases and an analysis of sampling noise (minimum detectable change about 4.6 pp) complete the paper. I read the code (src/amrrev, run_all.py, scripts/*, tests/) against the Methods (manuscript sections 2.1–2.9) and the pre-registration.

## Code audit: what I verified as correct
- Cochran–Armitage statistic and variance (src/amrrev/analysis/trends.py:7-18) match the textbook form (T = Σx(r−np), Var = p(1−p)Σn(x−x̄)²); p-value two-sided normal. Cohen's kappa (trends.py:44-49 of the same file) is correct.
- WIS (scripts/a4_stats.py:12-18): 0.5|y−m| plus Σ(α/2)·IS_α, divided by K+0.5 = 2.5, is the standard formula. Holm (a4_stats.py:20-24) is correct.
- MDC (src/amrrev/analysis/amendment.py:72-75) equals (z0.975+z0.80)·√(2p(1−p)/n) as documented; the binomial noise expectation 100·√(2/π)·√(p(1−p)(1/n1+1/n2)) (amendment.py:65-70) is as documented.
- Release choice (src/amrrev/data/vintages.py:16-23) picks the highest V-suffix; first/latest/one-year definitions (vintages.py:63-84) match section 2.3. Published %R equals 100·R/n in all cells I checked, so using derived truth in forecasting (forecast.py:153) is harmless.
- Leakage: I found no leakage of future vintages or future data years into training or tuning for R1/R2/R3. series_from filters v and t ≤ origin (forecast.py:139-149); GBM training pairs end at data year t (forecast.py:110-113); dev origins/targets, test and external origins are disjoint (run_all.py:20-22; tests/test_core.py:36-39). Dev intervals use dev residuals only (run_all.py:165-171). All 11 unit tests pass (38 s).
- A direct computation of the variance share (mean noise variance / mean squared observed change) gives 0.496, in line with the paper's MAD-ratio figure of about 50%.

## Contradictions between Methods text and code (file:line)
1. Section 2.6 "persistence (last value)" and "mean of the last three years": the code forecasts expit of the logit of (r+0.5)/(n+1) (forecast.py:14-16, 22-26), i.e. a Jeffreys-smoothed last value and a mean on the logit scale. Truth is the raw 100·r/n (forecast.py:153). The persistence benchmark is therefore not the last observed %R in cells with 0% or small n. On the test targets I measured raw-last-value MAE 3.250 versus smoothed 3.260 pp (same cells, my own recomputation), so the effect is small but the benchmark is mis-described. Table S1 describes the logit(r+0.5)/(n+1) transform for the linear trend only.
2. Section 2.6 "same tuning budget" (pre-registration section 5) versus grids of 1, 1, 5, 6, 3, 5 and 12 configurations (forecast.py:125-132). The Methods says only "at most 20".
3. Section 2.6 "run with ten random seeds": accuracy is reported for the seed-averaged forecast, an ensemble of ten LightGBM models (a4_stats.py:30), while every other model is a single deterministic forecast. Tuning (run_all.py:130, 141) used the mean of single-seed MAEs. The Methods does not say the ten seeds were averaged before scoring.
4. Section 2.6 "empirical-Bayes model … country-group random intercept and slope (binomial GLMM approximation)" in the pre-registration versus per-series OLS slopes on the logit scale, shrunk with a method-of-moments tau² (forecast.py:72-98). The manuscript wording matches the code. The deviation list (Table S1, D1–D9) does not record the change from the pre-registered model, nor the dropped "country encodings" for M7 (forecast.py:113 uses group only) nor the move from a fixed 5-year window to a tuned k for M3.
5. Section 2.6 "R3 … training as in R1": the dev R3 forecasts are R1 forecasts re-scored (run_all.py:101-119, 136-138), but the release R3 forecasts are refitted (run_all.py:175). For M6 the two are not identical: m6_eb_predict is called on hist restricted to keys with a truth value (forecast.py:161-162, 173), so the group mean slope and tau² depend on which series have a target in the truth release, and that set differs between R1 (release t+1) and R3 (latest). D6 ("identical training data by construction") is false for M6. R3 dev cells are also restricted to R1's key set (run_all.py:112-117).
6. Section 3.1 "One year after first release, 0.8% … and the number of tested isolates had changed by more than 5% in 5.7%": the 5.7% is the first-to-latest change (revisions.py:28-30; vintages.py:82), not a one-year change.
7. Section 2.9 "the only family of hypothesis tests used for a claim was adjusted": the 12 model-minus-persistence contrasts (scripts/extra_analyses.py:69-80) are unadjusted and drive the sentences "8 of 12 less accurate … none more accurate" (manuscript_values.py:99-100). The same file computes further analyses on the locked test predictions after the test run (extra_analyses.py:44-60), against "each evaluated once".
8. Section 2.8 "data years 2015–2024" for the overdispersion step versus pairs spanning data years 2014–2024 (amendment.py:63 keeps t in 2014..2023 as the earlier year); minor, but the pairs and dispersion windows differ.

## Issues

**R04-01 — MODERATE — H2 "not supported" has no equivalence margin and the Holm result rests on bootstrap p-values with resolution 1/2000.**
Location: a4_stats.py:44-52; Methods 2.6; Results 3.4.
Evidence: the p-value is 2·min(P(boot ≤ 0), P(boot ≥ 0)) from 2,000 resamples of about 30 countries. Zero events gives p = 0; the single "significant" contrast (EB, test set, p_holm 0.021) corresponds to about 6 of 2,000 resamples, with Monte Carlo SE of the order of 0.01 after the ×7 Holm factor. The comment says "centred-percentile", but the code inverts the uncentred percentile CI.
Why it matters: the claim that the data version "did not affect evaluation" needs a pre-specified margin (H1 has ±1 pp; H2 has none), and a null from tests of exactly zero is not evidence of equivalence. A 0.012 pp difference being "significant" while 0.013 pp is "negligible" shows the framing is inconsistent.
Fix: use p = (1+k)/(B+1) with B ≥ 10,000, or a sign-flip permutation by country; pre-specify (or justify post hoc and label as such) a margin such as 0.1 pp or 5% of persistence MAE and report TOST or CI-within-margin; state that the conclusion is about equivalence within the margin.
New analysis: yes (cheap, predictions are stored).

**R04-02 — MODERATE — Real-time vintage is defined by "last version", which can include post-release corrections; sensitivity S1 does not cover the forecasting experiment.**
Location: vintages.py:10, 16-23; run_all.py:221; Methods 2.2, 2.6.
Evidence: for 2015, 2017, 2018 and 2021 the second version is used as "release t". Publication dates of versions are not in the data table, so a "release t" V2 may have been issued after release t+1. R1 and A3 are called "real time" but use it. S1 (first version) is run only for A1–A3 (run_all.py:221), not for R1/R3. Release names also change format in 2024 (SDW_007) and 2025 (SDW9); order() returns 0 for both (vintages.py:20-22), so tie-breaking would silently depend on sort order if a second version existed.
Why it matters: leakage of later information into "real-time" data would bias the headline toward stability.
Fix: tabulate publication/retrieval dates per version; rerun A3 and the R1/R3 forecasting contrast with first versions (the four affected years only) and report; make choose_releases fail loudly on unparsed suffixes.
New analysis: yes (moderate, forecasting dev/test would have to be rerun only for origins at 2015, 2017, 2018, 2021 — do not touch the locked test, so report as post hoc).

**R04-03 — MODERATE — Cell set for forecasting is conditioned on future information; M6 uses it in estimation; R3 shortcut not equivalent.**
Location: forecast.py:151-153, 161-162, 173; run_all.py:101-119.
Evidence: keys = series that have a target with n ≥ 10 (forecast.py:161). The forecast set therefore excludes series whose target denominator is small, and the group-mean slope/tau² of M6 are computed only among series with a target. R1, R2 and R3 evaluate different sets (R1 vs R3 differ in which truth release must contain the cell); R2−R1 is restricted to the intersection but the per-regime MAEs in Table 4 are not.
Why it matters: forecast accuracy is reported only for series that will be observed with n ≥ 10 one year later; small-n targets are where noise is largest and the benchmark most favourable. For M6 this is a (mild) look-ahead; for all models it is selection on a post-origin variable.
Fix: define the forecast set from information at the origin (series with ≥ 3 years history ending at t) and score on whichever of them have a target; run M6 on the origin-defined pool; refit R3 for M6 in dev rather than reusing R1; report the number of excluded series per origin.
New analysis: yes.

**R04-04 — MODERATE — Tuning fairness and the GBM ensemble.**
Location: forecast.py:125-132; run_all.py:121-146; a4_stats.py:30; results/a4_selected_full.json.
Evidence: budgets are 1/1/5/6/3/5/12 configurations; GBM is tuned on a 10-seed mean and scored as a 10-seed ensemble; selected GBM settings sit at the grid edge (lr 0.03, 300 trees for R1/R3); R2 selected num_leaves 15 where R1/R3 selected 7, so the GBM R2−R1 contrast mixes a data-version effect with a hyperparameter change. Configurations are chosen on only five origins.
Why it matters: the paper's conclusion "no model improved on persistence" and the GBM "tie" depend on how fairly the comparators were tuned; unequal budgets and an ensemble advantage favour GBM, but under-tuning (edge of grid, no feature choices) disfavours it.
Fix: report single-seed GBM accuracy next to the ensemble; fix the regime-specific configuration contrast by evaluating all regimes with the R1-selected configuration as a robustness check; extend the GBM grid beyond the edge; state grid sizes in Methods.
New analysis: yes (dev-only for tuning; the locked test would need a declared second access).

**R04-05 — MODERATE — Bootstrap clusters only by country although revisions are release-level events.**
Location: bootstrap.py:9-21; revisions.py:13-31; a4_stats.py:35, 46; Methods 2.9.
Evidence: revisions arise when ECDC re-extracts or restates a whole release; all countries share the release/data-year. Only countries (≈30) are resampled; one seed is used for every call (bootstrap.py:5), so CIs across analyses share resamples. Percentile intervals with ≈30 clusters are known to be anticonservative at proportions near 1–2% (the lower bound of share>5pp is 0.04%).
Why it matters: the CIs "1.1 to 2.2%" and the forecasting CIs are narrower than the dependence supports; year-level shocks (COVID) also affect forecast errors across countries.
Fix: two-way (country × data year/release) cluster bootstrap or a wild/Bayesian bootstrap; at minimum report year-clustered intervals as a sensitivity; use BCa or exact methods for small proportions.
New analysis: yes (cheap).

**R04-06 — MODERATE — Trend-reclassification outcome is close to uninformative by construction, and direction is not taken from the test statistic.**
Location: trends.py:20-29 (slope at line 28), 31-48; Methods 2.5; Results 3.3.
Evidence: classification direction is the sign of an unweighted OLS slope of proportions (trends.py:28), while significance comes from the weighted Cochran–Armitage T. In my recomputation over the 2017–2024 windows, 8 of about 4,200 significant windows (0.2%) have sign(T) ≠ sign(slope), which is comparable to the reported 0.6% total reclassification and bigger than the single "reversal". Windows of 4 years with n ≥ 10 in each year have little power, so most assessments are "none" in both versions; 76% of cells are numerically unchanged, so a kappa of 0.987 is expected before the question is asked.
Why it matters: "0.6% reclassified" is presented as decision stability, but the denominator is dominated by unchanged or powerless windows.
Fix: take direction from sign(T); report agreement among windows with a significant trend in either version, stratified by n (e.g. median n per year), and compare to a null where noise is re-simulated from the counts (parametric resampling of r|n) so the reader sees how much reclassification pure sampling would cause.
New analysis: yes.

**R04-07 — MODERATE — Correlates model: variational Bayes intervals are over-confident and the Discussion leans on the non-robust version.**
Location: revisions.py:57-71 (fit_vb at 66, sd from fe_sd); extra_analyses.py:100-109; Results 3.2; Discussion paragraph 2.
Evidence: 146 events, about 33 coefficients (29 groups' pathogens plus covariates), mean-field VB (known to underestimate posterior SDs). CrI for P. aeruginosa 3.77–5.71 versus 0.98–9.84 for the clustered GLM. The model is fitted only on cells that survive (withdrawn cells excluded) and uses years_since_first and post2019 with r = −0.87.
Why it matters: the Discussion says "Revisions clustered in P. aeruginosa" and links to EUCAST changes while the robust analysis cannot exclude OR = 1. 
Fix: lead with a penalized (Firth) or exact/MCMC logistic model with country random effect and report posterior from HMC; drop one of the collinear time terms; state events per parameter; temper the Discussion.
New analysis: yes.

**R04-08 — MODERATE — "Locked test, evaluated once" is a command-line convention, and post hoc analyses were later run on the test predictions.**
Location: run_all.py:148-155, 157-185, 231-234; scripts/extra_analyses.py:44-60 and 69-86; Methods 2.6.
Evidence: the lock is the presence of two flags; the reason string is free text; the log has two rows (test 03:12, external 04:09) at different commits, and runs are resumable (DONE markers), so re-execution would add rows without recomputing. The test predictions were afterwards used for paired comparisons with persistence, the sampling floor and the 2024-only contrast. The data frame `w` contains all targets for every code path.
Why it matters: the paper says the locked period was evaluated once; what is true is that the model selection was frozen before test predictions were produced, and several additional unadjusted analyses were added afterwards. That should be said exactly.
Fix: reword Methods ("model selection frozen; post hoc test-period analyses are labelled as such"); add multiplicity treatment or label as exploratory; hash the selection file and predictions at release time and report the hashes.
New analysis: no.

**R04-09 — MODERATE — Sampling-noise section: interpretation of the 16.3% and the floor.**
Location: amendment.py:58-71; extra_analyses.py:33, 82-99; Methods 2.8; Results 3.6.
Evidence: (a) each of 8,481 pair tests is performed at α = 0.05 with low power in small cells, so "only 16.3% distinguishable" combines true stability and power and is not an estimate of the share of changes that are noise; 5% would be significant under the null. (b) The target-noise floor of 1.35 pp uses the observed p̂ clipped to 1e-4 as the truth (extra_analyses.py:82-86), which is biased downward when p̂ = 0 or 1 (6.6% of origin values are exactly 0 in the test set), and it ignores the sampling noise of the last observed value, so it is not the floor for persistence (about √2 larger for a persistence forecast). (c) The variance share uses a ratio of mean absolute values; with kurtosis ≈ 16 in the observed changes this is an approximation (my direct variance ratio is 0.496, so the number holds), but the phrase "so the binomial figure is a lower bound" is true only for sampling variance, while the dispersion φ (median 2.1, extra_analyses.py:87-99) also absorbs real non-linear change, so "essentially all" is unsupported. (d) MDC clips p to [0.005, 0.995] (amendment.py:73) and uses a normal approximation with null variance in both years; for small n and small p the nominal 80% power is not achieved.
Why it matters: these numbers form the second headline ("4.6 pp") of the paper and the explanation of why no model beats persistence.
Fix: use a beta-binomial / random-effects estimate of between-year true variance (method of moments or REML on logit scale with known sampling variances); report the floor for persistence (variance of difference), use exact (Wilson/mid-p) or simulation-based MDC, and drop "essentially all".
New analysis: yes.

**R04-10 — MINOR — Prediction intervals are additive, homoscedastic and unbounded.**
Location: run_all.py:165-178; a4_stats.py:12-18, 30-32.
Evidence: lo/hi are pred ± pooled dev residual quantiles in pp, independent of p and n, not clipped to [0, 100], and calibrated on residuals of the configuration that was selected on those same residuals. Interval bounds are seed-averaged for GBM. Column names derive from int(100*(1-a)) (run_all.py:177-178), which works only because of floating-point luck. WIS only reported for R1 in Table 4.
Why it matters: coverage near nominal is by construction in pooled data; conditional coverage (small n, p near 0) is not examined, and WIS comparisons among models mostly track point accuracy.
Fix: clip bounds; stratify coverage by n and p; use round(); report WIS for R2/R3.
New analysis: minor.

**R04-11 — MINOR — Series with gaps are treated as equally spaced, ARIMA AIC comparison across differencing orders.**
Location: forecast.py:59-63, 144-148.
Evidence: series_from keeps only years with n ≥ 10 and requires the last year = t, but intermediate missing years are dropped and arrays treated as annual steps (lags, slopes, ARIMA). The five ARIMA candidates mix d = 0 and d = 1, whose AICs are not comparable.
Fix: reindex to calendar years and drop series with gaps or interpolate explicitly; compare AIC only within d, or use a fixed order chosen on the dev set.
New analysis: sensitivity.

**R04-12 — MINOR — Withdrawn cells conflate withdrawal and suppression; ties in top-5 ranking.**
Location: revisions.py:7-11, 41-46; amendment.py:25.
Evidence: a cell is "withdrawn" if %R is missing in the latest release, including when the latest n is < 10 (suppressed) — no check distinguishes them. nlargest(5) breaks ties by row order, so "top-5 changed" depends on order when several countries have the same %R (e.g. 0%).
Fix: split withdrawn into absent and suppressed; use a tie-aware comparison.
New analysis: minor.

**R04-13 — MINOR — Unrecorded deviations from the pre-registration.**
Location: Table S1 versus PREREGISTRATION §5 and code (forecast.py:72-98, 113, 125-132).
Evidence: M6 GLMM → EB slopes; M7 country encodings dropped; M3 fixed 5 years → tuned; equal tuning budget not met; logit smoothing EPS; seed aggregation mean ± SD → ensemble mean. Only D1–D9 are listed.
Fix: add D10–D14 with timestamps (or say they were made precise before any result, if that is true and verifiable from git).
New analysis: no.

**R04-14 — MINOR — Tests do not cover the claims that matter.**
Location: tests/test_core.py:41-46, 73-81.
Evidence: test_no_future_data only compares the series length; there is no test that changing values for data years > origin (in any release) leaves R1/R2/R3 forecasts unchanged, none for WIS, Holm, MDC, noise expectation, the R3/R1 identity, ties, or the logit smoothing; test_regime_truth_sources hard-codes 2025/2020.
Fix: add a perturbation test (scramble all rows with t > origin and all releases > t for R1/R3 and assert identical predictions), property tests of CA against scipy chi-square trend test and of WIS against a reference implementation, a simulation check that the MDC achieves ≈ 80% power.
New analysis: no.

## Scores (1–10)
- Novelty: 4
- Rigour: 5
- Statistics: 5
- Reproducibility: 7
- Clarity: 7
- Journal fit: 6

## Why only some issues are MAJOR
I raise no FATAL or MAJOR issue because my audit found no leakage and no outright coding error in the primary analyses; the primary descriptive results are computed correctly and the code reproduces them. The eight MODERATE issues together (real-time definition, selection on the future, tuning fairness, dependence, power-driven trend stability, VB inference, lock wording, noise-floor interpretation) are numerous and affect how strongly the conclusions can be worded.

## Recommendation
Major revision (borderline reject): the code is sound and reproducible, but the conclusions are worded more strongly than the methods support, and the Methods text mis-describes several implementation details.

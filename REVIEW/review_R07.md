# Review R07 (competing AMR-forecasting / surveillance-analytics researcher, sceptical)

Scripts and raw outputs for every number marked [ran]: /tmp/claude-0/-home-user-fyp-1/301f856f-d4e7-5473-bf6c-bbd9ab36e71b/scratchpad/r07/ (r07_revision.py, r07_persist_horizon.py, r07_forecast_controls.py, r07_nawarebaseline.py, r07_logit.py, r07_trend.py; persist_horizon.csv). Inputs: results/runs/a1a3/16f052fb66/seed_0/revision_table.csv.gz (primary set reproduced: 8,894 cells) and results/a4_release_predictions_full.csv.gz.

## Summary
The authors collect 12 archived EARS-Net releases, compare first-release with latest-release country x group x year resistance percentages, and find that 1.6% of 8,894 cells moved by more than 1 pp, that 4-year Cochran-Armitage trend classes rarely change (0.6%), and that evaluating seven one-year-ahead forecasters on real-time versus latest data changes MAE by at most 0.013 pp, with no model beating last-value persistence. A second ECDC stream replicates the revision result, and a sampling-variation analysis puts the median minimum detectable annual change at 4.6 pp. They conclude that first-release figures are reliable for the uses examined and that the pre-registered hypotheses (H1 revisions non-negligible; H2 data version affects forecast evaluation) are unsupported. The data work is careful and the code is open. My concern is that each headline conclusion is partly a product of a design choice (margin, averaging over strata, latest-as-truth with short exposure, one horizon, persistence as the only hurdle, unweighted MAE). Where I could test the choice from the stored outputs I did, and I report the numbers. Most conclusions survive in direction. Several are stated more strongly than the evidence allows, and one (H2) cannot fail.

## Control analyses run (summary table)
| Analysis choice | Control | Result | Settles it? |
|---|---|---|---|
| 1 pp margin, absolute | Margin curve; relative revision; revision in binomial-SE units [ran] | |Δ|>0.25 / 0.5 / 1 / 2 pp: 4.4 / 2.8 / 1.6 / 0.9% of cells. Relative revision (|Δ|/max(%R,1)) >10%: 1.5%, >25%: 0.3%. |Δ| > 0.5 SE: 2.9%, > 1 SE: 1.3% (median first-release SE 1.25 pp). | Yes: conclusion robust to margin; margin should still be justified and shown as a curve. |
| Average over cells | Per-group revision rates [ran] | Two P. aeruginosa groups (piperacillin-tazobactam; combined resistance) hold 96 of the 146 revisions >1 pp (66%). Within them 15.2% and 16.9% of cells moved >1 pp (24.2% / 26.1% for data years 2014-2020; 25% pooled, 14.7% >2 pp, 2.9% >5 pp). 77 of 856 country-group series had any >1 pp revision. | Yes: headline is a mixture of never-revised and frequently revised groups. |
| Latest release as truth | Revision rate by years since first release; persistence R1/R2/R3 on every origin with targets of >=6 years' exposure [ran] | >1 pp rate: 0.06% (data years 2023-24), 1.2% (2020-22), 2.1% (2017-19), 2.6% (2014-16). Mean absolute revision of a forecast target: 0.053 pp, i.e. 1.8% of persistence error (2.90 pp). Persistence R2-R1, targets 2015-2019: -0.009 pp (95% CI -0.028 to 0.015); R3-R1 +0.006 (-0.010 to 0.022). | Yes for persistence. H2 null is guaranteed by the bound below. |
| One-year horizon | Persistence at h = 1-4 [ran] | MAE R1 2.90 / 3.59 / 4.09 / 4.55 pp for h = 1..4; R2-R1 -0.005 / -0.006 / +0.003 / -0.002 pp, all CIs include 0 (one subset, h=2 targets 2015-19, -0.017 (-0.032 to -0.002)). | Partly: persistence only; other models not run (needs the A4 pipeline). |
| Tuning budget handicaps ML | (a) Selected GBM configuration vs grid; (b) dev vs test gap; (c) non-ML n-aware shrinkage benchmark [ran] | (a) Selected GBM = n_estimators 300, lr 0.03, num_leaves 7: three edges of the 12-cell grid at once. (b) GBM beat persistence on dev by 0.165 pp (2.942 vs 3.107, 5.3%) but by 0.03 pp on test and 0.00 pp external. (c) On latest-release series (2014-2025 history only, dev targets 2018-20): shrinking the last value toward the 4-year mean with weight set by binomial variance gave MAE 2.827 vs persistence 2.932 in 2021-23, difference -0.106 pp (95% CI -0.199 to -0.027), but +0.095 (-0.024 to 0.252) in 2024-25. | No: the "nothing beats persistence" statement is regime dependent; see R07-03. |
| Persistence as comparator | Blends and ensembles from the stored predictions (R1, seed-averaged GBM) [ran] | Test period, difference vs persistence: GBM -0.031 (-0.144 to 0.076); persistence+GBM mean -0.059 (-0.121 to 0.004); persistence+mean-of-3 -0.082 (-0.201 to 0.034). External: persistence+GBM -0.034 (-0.094 to 0.019); persistence+mean-of-3 +0.152 (0.028 to 0.280). | Shows persistence is hard to beat by more than ~0.1 pp, not that it cannot be beaten. |
| Unweighted MAE | n-stratified and n-weighted errors [ran] | Persistence MAE by quartile of isolates at origin: 5.85 / 2.96 / 1.95 / 1.19 pp; smallest quartile = 49% of all absolute error. n-weighted MAE: persistence 1.14, GBM 1.18 (GBM minus persistence +0.024 test, +0.054 external; unweighted -0.031, +0.001). | Metric choice flips the sign of the GBM-persistence point estimate. |
| Logit transformation | Linear trend on raw % (clipped) vs logit (eps 0.5), latest-release series [ran] | k=5, test: 3.349 vs 3.349; external 3.298 vs 3.342. Cells with last value <=2% or >=98%: persistence 0.76, raw 0.80, logit 0.84. | Yes: logit is not what makes trend models lose to persistence. |
| Cochran-Armitage on 4 years | Re-implementation on first vs latest counts; synthetic positive control [ran] | Positive control: shifting only the final window year by +/-1 pp flips class in 16.8% of 13,164 windows, versus 0.6% observed. Proxy design (all four window years at first-release values) gives 1.4% class change among 6,533 windows, 4.3% of windows with a trend in either version, kappa 0.971 overall and 0.916 among windows with a trend in either. 68% of windows are "no trend". | Test is sensitive; low reclassification reflects rare revision. But see R07-08. |
| n >= 10 rule | Withdrawn cells as instability [ran] | 498 withdrawn cells (344 S. pneumoniae). Counting them as unstable gives 6.9% (primary 1.6%). Withdrawals by data year 2014-2021: 87, 84, 81, 84, 52, 44, 42, 24. | Cannot be settled: ECDC does not publish cells with n < 10. |

## Issues

### R07-01 (MAJOR) "First-release estimates were reliable" averages over very unequal strata
Location: Abstract; 3.1; 3.2; Discussion para 1 and 4; Table 2 (S7).
Evidence [ran]: 96 of the 146 revisions >1 pp are in two P. aeruginosa groups (piperacillin-tazobactam, combined resistance). In those two groups 15.2% and 16.9% of cells were revised by >1 pp (24-26% for data years up to 2020), above the pre-registered 10% threshold, and 2.9% by >5 pp in the pooled subset. Five of six P. aeruginosa groups outside those two are essentially never revised. The S7 "headline" set (0.4%) omits P. aeruginosa piperacillin-tazobactam and the combined indicator, which are exactly the groups with problems. Mean revision in the two groups is -0.42 pp (revisions skew downward, consistent with reclassification).
Why it matters: a reader using pip-tazo or the multidrug-resistance indicator of P. aeruginosa from a first release is told the numbers are reliable; for them 1 in 4 older cells moved by more than 1 pp. The pooled 1.6% is diluted by about 8,300 cells in groups that are almost never revised.
Fix: Report per-group revision rates (with CIs) in Table 2 or a new supplementary table; state in the abstract that the result does not hold for these two groups; re-word "reliable for the uses examined" to "reliable except for ..."; add a pooled-minus-affected-groups row. Also give the mean signed revision for these groups.
New analysis: no (stored outputs suffice; script r07_revision.py, lines for P. aeruginosa).

### R07-02 (MAJOR) H2 cannot fail; the forecasting null is a corollary of H1, and no equivalence margin was set for it
Location: 2.1 (H2); 2.6; 3.4 ("H2 was not supported"); Abstract.
Evidence [ran]: the difference between R3 and R1 for any forecast is bounded in absolute value by the revision of the target, so |MAE_R3 - MAE_R1| <= mean |target revision| = 0.053 pp (1.8% of the 2.90 pp persistence error). R2-R1 adds training-data revision, bounded the same way. Any result on H2 therefore follows from H1. H1 itself was set up against a 10% threshold, but H2 ("changes measured accuracy or model ranking") has no margin, so "not supported" is judged only against zero, with Holm-adjusted tests on differences of 0.001-0.013 pp.
Why it matters: the manuscript presents H2 as independent evidence; it is arithmetic. A reader may take "data version does not matter for AMR forecasting" as a general finding, whereas it holds only because EARS-Net rarely revises.
Fix: say in 2.1/3.4 that H2 is bounded by H1 and report the bound; state an equivalence margin (for example 0.1 pp or 3% of persistence MAE) and conclude equivalence against it; drop the Holm testing of micro-differences or label it descriptive; note that the paper does not test whether the approach would detect revision effects in a system with larger backfill (a synthetic positive control, e.g. inject revisions with SD 1-2 pp and show the evaluation detects them).
New analysis: small (bound is arithmetic; margin is a rewrite; synthetic control optional).

### R07-03 (MAJOR) "No model was more accurate than carrying forward the last value" is stronger than the evidence; tuning is asymmetric
Location: Abstract; 3.4; Discussion para 3; 2.6 (tuning grid).
Evidence [ran + stored]: (i) the point estimate for GBM is below persistence in the test period (3.01 vs 3.04), as are blends (persistence+mean-of-3 -0.082 pp, CI -0.201 to 0.034; persistence+GBM -0.059, CI -0.121 to 0.004); "none was more accurate" is a statement about significance, and CIs on paired differences of ±0.1 pp cannot exclude gains of 3%. (ii) On development targets GBM beat persistence by 0.165 pp (5.3%), shrinking to 0.03 and 0.00 on test and external, which suggests either regime change (2020-2023) or selection optimism; the manuscript does not discuss it. (iii) The selected GBM configuration sits at three grid edges (most trees, lowest learning rate, fewest leaves), so the grid does not bracket the optimum; the grid has 12 cells, GBM features exclude country, other series and covariates; persistence has zero tuning. (iv) A non-ML benchmark that exploits the sampling-noise argument in 3.6 (shrink the last value toward the recent mean with weight proportional to binomial variance; two parameters tuned on 2018-20 targets) beat persistence by 0.106 pp (CI -0.199 to -0.027) in 2021-23 on the latest-release series, and lost by 0.095 pp (CI -0.024 to 0.252) in 2024-25. So the ordering depends on period, and the modelling family the authors' own sampling analysis suggests was not included. M4 (damped trend) and M3/M5 are trend extrapolators; there is no simple exponential smoothing or n-aware level model.
Why it matters: it is the main message for the forecasting community. The stronger and defensible claim is "no model improved on persistence by more than about 0.1 pp (3-4%) in both periods", which is practically useful but different.
Fix: rewrite to the equivalence/non-inferiority form with margins; widen the GBM grid and add a nested rolling-origin tuning with matched budgets, or describe the grid limitation; add SES and an n-aware shrinkage model as comparators (and a persistence+mean-of-3 blend); discuss the dev-to-test shrinkage; show forecast-origin-by-origin MAE (2021, 2022, 2023, 2024, 2025) to display period dependence.
New analysis: yes (modest; my control used latest-release series with history from 2014 only, so it should be rerun in the A4 pipeline).

### R07-04 (MODERATE) Unweighted MAE is dominated by the smallest cells; the "sampling floor" and model ordering depend on this
Location: 2.6, 3.4, Table 4.
Evidence [ran]: persistence MAE by quartile of tested isolates at origin is 5.85, 2.96, 1.95, 1.19 pp; the smallest quartile contributes 49% of total absolute error. n-weighted MAE is 1.14 (persistence), 1.18 (GBM), 1.39 (EB), 1.58 (linear trend); GBM minus persistence is +0.024 (test) and +0.054 (external) n-weighted, against -0.031 and +0.001 unweighted. Prediction intervals have constant width per model (e.g. lo95 = -3.5 for a prediction of 8.2) and are not truncated at 0 or 100, so coverage near nominal is marginal only and the WIS rewards no heteroscedastic modelling.
Why it matters: "accuracy" here is mostly accuracy in Cyprus/Malta/Iceland-sized series; a reader using EU-level or large-country figures sees a different picture, and the interval metrics say little about calibration where it matters.
Fix: add n-stratified and n-weighted MAE (and a binomial-scaled error) to Table 4 or a supplementary table; compute conditional (by n and by %R) coverage; clip or use variance-scaled intervals.
New analysis: small (stored predictions suffice; script r07_forecast_controls.py).

### R07-05 (MODERATE) Latest release as "truth" has little exposure for the forecast targets, and the latest release is itself not final
Location: 2.3, 2.6, 3.1, 3.4.
Evidence [ran]: revision probability is strongly increasing in age: >1 pp in 0.06% of 2023-24 cells, 1.2% of 2020-22, 2.1% of 2017-19, 2.6% of 2014-16; the S2 historical analysis gives 3.3% for data years 2000-2013. The locked test targets (2021-23) and external targets (2024-25) have had 0-4 years to be revised, so R3 vs R1 compares first estimates with nearly first estimates. Revisions occur as discrete events (zero >1 pp revisions for data years 2022-2023, 21-25 per year for 2014-2020), so extrapolating the next year's revision from the past is uncertain. My control (persistence at origins whose targets have >=6 years of exposure, 2015-2019) reproduces the null (R2-R1 -0.009 pp (95% CI -0.028 to 0.015); R3-R1 +0.006 (-0.010 to 0.022)), so the substantive conclusion holds, but only for persistence.
Why it matters: the claim "the data version did not affect evaluation" is stated for the whole test period without noting that it was a near-vacuous test of revision for those years.
Fix: report exposure of each target year next to Table 4; add the old-target control (all models if possible, otherwise persistence) to the supplement; temper "revised" language: the 2025 release is the latest, not final.
New analysis: small for persistence (done), moderate for all models.

### R07-06 (MODERATE) The 1 pp margin and the absolute scale are not justified, and withdrawals sit outside the headline
Location: 2.3; 3.1; 2.1 (H1); Table 2.
Evidence [ran]: margin curve: |Δ|>0.25 pp 4.4%, >0.5 pp 2.8%, >1 pp 1.6%, >2 pp 0.9% (S4 only gives 2 pp). Relative to the cell's own binomial SE (median 1.25 pp), |Δ| >0.5 SE in 2.9% and >1 SE in 1.3%. Relative to %R (floored at 1): >10% in 1.5%, >25% in 0.3% (2.1% and 0.5% among cells below 10% resistance). Cells with %R <=1 are almost never revised (0.09% >1 pp), so the absolute margin is automatically lenient where relative change would be largest. If the 498 withdrawn cells are counted as unstable the figure is 6.9%, still under 10%, but withdrawals are concentrated in early years (87, 84, 81, 84, 52, 44, 42, 24 for data years 2014-2021) and ECDC suppresses n < 10.
Why it matters: a 1 pp margin is arbitrary when forecast MAE is ~3 pp and the sampling SE is ~1.2 pp; the manuscript does not say where 1 pp came from. The conclusion does survive under every alternative I tried.
Fix: show the margin curve (0.25-5 pp), a relative-revision row, and revision in SE units, and say why 1 pp was chosen; add "revised or withdrawn" as a combined indicator.
New analysis: no (script r07_revision.py).

### R07-07 (MODERATE) Cochran-Armitage over four years: reclassification metric is mostly sensitive to what happened after release v, and the test ignores overdispersion
Location: 2.5, 3.3, Table 2, Figure 4.
Evidence [ran]: the "real-time" window uses release-v values for years v-3..v-1, which already incorporate revisions made before v, so the 0.6% counts only the subsequent revisions; a first-release-only proxy for all four window years gives 1.4% class change (6,533 windows) and 4.3% of the 2,106 windows with a trend in either version, with kappa 0.916 among those (0.971 overall, inflated by the 68% "no trend" class). The test treats counts as binomial, but the manuscript's own median dispersion is 2.1, so CA "trends" are anti-conservative and a third of windows are flagged. Positive control: shifting only the latest window year by +/-1 pp flips class in 16.8% of windows, so the metric is not insensitive; low reclassification reflects rare revisions, not low power. 14% of assessments have p between 0.02 and 0.10 (borderline), of which 5.7% flipped in the proxy.
Why it matters: kappa 0.987 and 0.6% look better than the decision-relevant conditional agreement. Reporting a different (and defensible) design would give a 2-7x larger number.
Fix: report conditional agreement (retention of "increasing"/"decreasing" classes), the borderline-p share, an overdispersion-adjusted trend test or slope-based criterion, and clarify that release-v already contains partial revision; give the positive-control number.
New analysis: small (needs release-v window values, which the authors have; my proxy used first-release values).

### R07-08 (MODERATE) One-year horizon only
Location: 2.6, 3.4, Discussion.
Evidence [ran]: persistence MAE rises from 2.90 (h=1) to 3.59, 4.09, 4.55 pp (h=2-4); the R2-R1 contrast stays within ±0.006 pp overall and every CI includes zero, apart from a single subset (h=2, targets 2015-19: -0.017 (-0.032 to -0.002)). Only persistence could be tested from stored outputs; trend models have more room to differ at longer horizons, and 2030-target monitoring is multi-year.
Why it matters: the abstract and the final paragraph speak of "forecasting" in general.
Fix: add h = 2-3 for all seven models or confine the claims to h = 1 in the abstract; report my persistence control in the supplement.
New analysis: yes for the full model set.

### R07-09 (MINOR) The 76.3% "equal to first release" figure is a floating-point artefact
Location: 3.1.
Evidence [ran]: strictly nonzero differences are 23.9% of the 8,894 cells, but the median among them is 9e-9 pp; the share with |Δ|>1e-6 pp is 10.4%, and 89.3% of cells have identical resistant and tested counts. The series jump to 85% "nonzero" for data years 10-11 releases back (2014-2015), which is the same artefact (percentages recomputed from counts).
Why it matters: the text understates stability and the unequal tolerance may confuse readers.
Fix: report equality with a tolerance (|Δ|<0.01 pp: 90.4%) or on counts.
New analysis: no.

### R07-10 (MINOR) Logit transformation is not the cause of poor trend-model performance
Location: 2.6, 3.4.
Evidence [ran]: linear trend on raw %R (clipped to 0-100) vs logit (eps 0.5): MAE 3.349 vs 3.349 (k=5, test), 3.298 vs 3.342 (external); at the extremes (last value <=2% or >=98%, 1,074 forecasts) 0.80 vs 0.84 vs persistence 0.76. Report it to pre-empt the objection; eps = 0.5 is arbitrary but immaterial.
Fix: one supplementary sentence or row.
New analysis: no (done).

### R07-11 (MINOR) Variance share of sampling is bracketed too loosely to support "at least half"
Location: 2.8, 3.6, Discussion.
Evidence: the squared ratio (2.18/3.09)^2 = 0.50 is a lower bound under strict binomial sampling; with the median dispersion 2.1 the share approaches 100%, but dispersion around a linear trend also absorbs real non-linear change (acknowledged). The interval "between about 50% and nearly all" carries no information about whether true change exists, and the 10-isolate cut removes the noisiest cells, so the MDC of 4.6 pp is a floor.
Fix: say the lower bound only; or fit a random-walk-plus-noise state space model with binomial observation error and report the signal variance directly.
New analysis: moderate (optional).

## Positives (kept short)
Open code, pre-registration with timestamps, ECDC archive retrieved with checksums, honest labelling of post-hoc analyses, replication in a second stream, explicit access log for the test set. The paper is clearly written.

## Scores (1-10)
Novelty 6; Rigour 6; Statistics 5; Reproducibility 8; Clarity 7; Journal fit 7.

## Recommendation
Major revision. Mainly: stratify the headline by group (R07-01), restate H2 as bounded by H1 with an equivalence margin (R07-02), and weaken or properly test "no model beats persistence" (R07-03).

## Biosafety boundary
No organism/gene/mutation-level analysis requested; none needed.

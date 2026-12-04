# Supplementary Table S1. Deviations from and amendments to the pre-specified protocol
Source: the protocol file in the code repository (version-controlled). Protocol version 1: commit 36d91d1 (2026-12-01). Amendment v2 registered in commit 8cf69dc (2026-12-02 08:21 UTC); its results were committed in aaf3204 (08:25 UTC). Deviation D7 was written into the protocol file before the consistency check was run but was committed together with the results (aaf3204), so its timing rests on the in-file timestamp only. Deviations D1–D7 are recorded in the protocol file with dates (D5–D7 with times); D8 onwards were identified later and are recorded only in this table. The only data access before protocol v1 was a feasibility count of cells (18,380 country–group–year cells with %R in any release, 17,524 in at least two releases; data/DATASETS.md); no percentages, revisions or trends were computed. The code of that count was not kept. The test-access log records, for each locked evaluation, the code commit checked out when the evaluation ran; the external evaluation therefore lists a commit made before its own timestamp.

| ID | When (relative to results) | Change | Reason | Effect on conclusions |
|---|---|---|---|---|
| D1 | Before any forecasting result | Prediction intervals for all models from development residual quantiles | Comparable interval coverage and weighted interval score across models | None expected; applies equally to all models |
| D2 | Before any forecasting result | Hyperparameters selected within each regime | Protocol did not specify the regime | None; regime contrasts use each regime's own best configuration |
| D3 | Before any forecasting result | ARIMA order chosen by AIC among five candidates | Computation time | Possible small loss of ARIMA accuracy; ARIMA not among best models |
| D4 | Before any forecasting result | Series need ≥ 3 years of history with ≥ 10 isolates; history from 2005 | Stable model fitting | Restricts forecast set to well-observed series |
| D5 | After primary descriptive results | Sensitivity analysis S3 (include cells with < 10 isolates) is vacuous | First releases never contain %R for cells with fewer than 10 isolates (from the 2021 release the threshold is 20 and applies to all years) | None; reported as vacuous |
| D6 | Recorded in the protocol before R3 summaries were inspected; partial development runs had been committed 13 seconds earlier, so the timing cannot be independently verified | R3 development forecasts reuse R1 point forecasts | Identical training data by construction | None on point forecasts; R3 cells restricted to those with truth in both releases |
| D7 | Before the consistency check was run | FWD-AMR consistency check restricted to releases 2019–2021 | Later archived releases contain no data | Shorter consistency check; stated as limitation |
| Amendment v2 | After primary results and benchmark scoring | Added decision-level stability (map classes, rankings), FWD-AMR consistency check, sampling-noise floor and minimum detectable change | AI-generated benchmark scoring (not journal peer review) identified a largely null headline, single data source and no decision-level consequences | Adds analyses; primary results unchanged. Amendment analyses are reported as post hoc additions registered before being run |
| D8 | After primary results (identified during AI-simulated internal review) | Correlates model used pathogen (not pathogen–antimicrobial group) as fixed effect, fitted as a Bayesian binomial mixed model by variational Bayes with default priors | Several groups had no revised cells, making group effects inestimable | Interpretation at pathogen level only |
| D9 | Identified during AI-simulated internal review | Pre-registered description of %I+R vs %R around 2019 not possible: %I+R published only for data years 2014–2017 | Data availability | Described for 2014–2017 only |

## Model implementation details (pre-registered descriptions made precise)
| Model | Implementation |
|---|---|
| Linear trend | Ordinary least squares on logit((r+0.5)/(n+1)) over the last k years, k chosen from 3, 4, 5, 6, 8 |
| Empirical-Bayes shrunk trend | Per-series logit-linear slope shrunk toward the pathogen–antimicrobial group mean slope with weight tau^2/(tau^2+se^2); tau^2 estimated by moments; window k from 3, 4, 5, 6, 8 |
| Damped ETS | statsmodels ExponentialSmoothing, additive damped trend, damping estimated or fixed at 0.8 or 0.9, window 6 or 10 years |
| ARIMA | Lowest AIC among (0,1,0)+drift, (1,1,0)+drift, (0,1,1)+drift, (1,0,0)+mean, (0,1,0); window 6, 8 or 10 years |
| Gradient boosting | LightGBM regression of the one-year change in logit %R on lags 1–3, last change, 3-year mean, log tested isolates, series length and group; trained on all within-vintage pairs; 12 configurations; 10 seeds |

## Further differences between protocol and implementation (identified by an AI-simulated code audit)
| ID | Change | Effect |
|---|---|---|
| D10 | Empirical-Bayes model (M6) implemented as per-series logit-linear slopes shrunk to the group mean, not a binomial GLMM | Different model class from protocol; it was neither best nor worst |
| D11 | Gradient boosting (M7) did not use country encodings; tuned on single-seed MAE, evaluated as a 10-seed average | Possible small advantage or disadvantage for M7 |
| D12 | Linear-trend window (M3) tuned over 3–8 years rather than fixed at 5 | Tuning favours M3 slightly |
| D13 | Tuning budgets differed between models (1 to 12 configurations) | Unequal tuning; persistence (untuned) was not beaten |
| D14 | Persistence and mean of last 3 years computed after a continuity correction (0.5 isolates) on the logit scale | MAE differs from the raw last value by about 0.01 pp |
| D15 | R3 development forecasts reuse R1 point forecasts; for M6 the shrinkage pool depends on the target set, so the reuse is not exactly identical for M6 | Affects only R3 hyperparameter selection for M6; R3 release forecasts were refitted |
| D16 | Minimum detectable change recomputed with the two-proportion formula including the variance under the alternative (the first version used the null variance only and gave about 73% rather than 80% power in simulation); identified by a unit test added after AI-simulated internal review | Minimum detectable changes about 10–20% larger than in the first version |
| D17 | Region subgroup: the protocol said 'ECDC geographic groupings'; the code used the United Nations geoscheme (Northern, Western, Southern, Eastern Europe). The region results were computed but omitted from earlier drafts; now reported in Results 3.2 | Wording and grouping only |
| D18 | Data loader changed after the release run to drop 7 rows without a country code; a check showed identical analysis tables (0 cells differ; scripts/review_r2_analyses.py) | None |
| D19 | Post hoc period split of data years (2014–2020 vs 2021–2024; lag analysis 2014–2020 vs 2021–2023) differs from the protocol's period variable (data year ≤ 2018 vs ≥ 2019, used only in the mixed model) | Descriptive; the contrast is confounded with exposure to the 2019 and 2021 releases, as stated in the manuscript |
| D20 | After AI-simulated review cycle 2: data-year periods 2014–2017, 2018–2020 and 2021–2024; a withdrawal bound that uses isolate counts still published in the latest release; intervals from resampling indicators and from countries and indicators jointly | Descriptive; the 10% H1 threshold is exceeded only by the bound counting every withdrawal as a change, for data years 2014–2017 |
| D21 | Trend windows 'containing a changed cell' redefined as windows whose resistant or tested counts differ between release v and the latest release in any year (the earlier definition compared first and latest releases only and missed differences in intermediate releases) | Explains all 41 reclassified assessments |
| D22 | The ±0.1 pp equivalence margin for R2 − R1, chosen after the results, was dropped; exposed-period forecasts are now reported per P. aeruginosa indicator for persistence; the variance-share estimates moved from Table 4 to Supplementary Text S1 | Reporting only |
| D23 | After the cycle-2 verification: positive-control simulation for H2 on stored test-period persistence predictions (scripts/positive_control.py; no refit) | Supports calling H2 inconclusive: only revisions far more frequent or larger than observed would have been detected |
| D24 | After AI-simulated review cycle 3: the minimum-detectable-change yardstick was replaced as headline benchmark by the half-width of the 95% binomial interval of the first-release estimate; mean revision with indicator and two-way resampling; exact upper bound for the large-change rate after the 2021 release; Holm adjustment across all 14 forecast contrasts; external targets with identical truth by construction; finer positive-control grid with one-directional shifts (scripts/cycle3_analyses.py) | Descriptive and sensitivity only; no conclusion changed |
| D25 | Archived values checked against the country tables of ECDC's printed report on 2018 data (scripts/report_crosscheck.py; report PDF saved by hand) | Archive-integrity check; disagreements reported in Results 3.1 and Limitations |
| D26 | After review C3R05: series-level exposure, pooled all-country estimates from published counts, late-entry cells, and shares by country (scripts/cycle3b_analyses.py) | Descriptive only |

## Analyses added after AI-simulated internal review (post hoc; not pre-specified)
First set committed in b723f6b (scripts/review_r1_analyses.py); second set (variance share on the percentage-point scale, robust share, piperacillin–tazobactam step, S. pneumoniae measure change, baseline-year revisions, raw versus logit trend, list of withdrawn cells) in the commit following it (scripts/review_r1b_analyses.py).
Revision proportions by pathogen–antimicrobial group and period, by country and by release transition; release of the largest jump for each large revision; withdrawal causes; inclusion of withdrawn cells using latest-release counts; worst-case bound; alternative margins (0.25 and 0.5 pp, relative 10%, one binomial standard error, isolate-weighted); trend agreement among assessments with a trend in either version and a bootstrap interval for kappa; variance share from the z-statistic; minimum detectable change with overdispersion and by prevalence; within-series step for P. aeruginosa; comparison of archived versions; frequentist refit of the correlates model; paired comparisons of each model with persistence (Holm-adjusted), isolate-weighted differences, external contrast restricted to 2024 targets, equivalence margin of ±0.1 pp, and target-year sampling floor. The forecasting additions re-used stored predictions from the single locked test and external evaluations; no model was refitted or re-selected.

Third set (after internal review rounds R08–R13; scripts/review_r2_analyses.py): breakdown of large revisions by change in tested isolates and direction, revision episodes, permutation test, first-release versus revised forecasts on 2016–2020 targets, loader equivalence check, release-label mapping.

## Pre-protocol data access
Before the protocol was committed, the data were accessed once to count cells present in more than one release (17,524 of 18,380 cells with a published %R; STATE/DECISIONS.md D-007). This count bears on the feasibility of the revision and withdrawal outcomes; no revision magnitude, direction or withdrawal count was computed before the protocol.

## Scripts implementing post hoc analyses (first commit)
| Script | First commit | Content |
|---|---|---|
| scripts/extra_analyses.py | 6472390 | cell flow, withdrawal composition, I+R description, 2024-only contrast, model-vs-persistence, dispersion, frequentist refit |
| scripts/review_r1_analyses.py | b723f6b | per-indicator, per-release, per-country breakdowns; withdrawal causes; margins; trend agreement among trend-showing windows; z-scale variance share; MDC by prevalence |
| scripts/review_r1b_analyses.py | caef201 | percentage-point variance share; piperacillin–tazobactam step; measure change; baseline-year revisions; raw vs logit; withdrawn-cell list |
| scripts/review_r2_analyses.py | becf248 | breakdown by change in tested isolates; episodes; permutation and country-level tests (no longer reported as p-values); exposed-period forecasts for four models; loader check |
| scripts/cycle1_analyses.py | 6306655 | revision by number of later releases; exposed-period forecasts for all seven models; release-step changes; path maximum; pathogen-level contrast; floor effect; windows containing changed cells; verification of reviewer claims |
| scripts/cycle2_analyses.py | 90de866 | withdrawn cells with published counts; data-year periods; indicator and two-way resampling; trend windows by data difference; per-indicator persistence on exposed targets; withdrawal by country; late-appearing cells |
| scripts/search_cycle2.py | 7613015 | supplementary searches in Europe PMC, OpenAlex and Crossref (4 December 2026) |
| scripts/positive_control.py | 3a04f3b | H2 positive control: injected truth revisions, detection share by fraction and size |
| scripts/cycle3_analyses.py | 148731c | Cycle-3 sensitivity analyses (D24) |
| scripts/report_crosscheck.py | dcce3af | Comparison with the printed 2018 report (D25) |
| scripts/cycle3b_analyses.py | 180b698 | Series, pooled, country and late-entry summaries (D26) |

The locked test and external predictions were scored once each by run_all.py (two logged accesses). The stored predictions were later re-read by scripts/extra_analyses.py, review_r1_analyses.py, review_r2_analyses.py, cycle1_analyses.py, cycle2_analyses.py, positive_control.py and cycle3_analyses.py for post hoc summaries; these reads were not logged, and no model was refitted or reselected.

# Supplementary Table S1. Deviations from and amendments to the pre-registered protocol
Source: the protocol file in the code repository (version-controlled). Protocol version 1: commit 36d91d1 (2026-12-01). Amendment v2 registered in commit 8cf69dc (2026-12-02 08:21 UTC); its results were committed in aaf3204 (08:25 UTC). Deviation D7 was written into the protocol file before the replication was run but was committed together with the results (aaf3204), so its timing rests on the in-file timestamp only. All deviation entries carry timestamps in the protocol file.

| ID | When (relative to results) | Change | Reason | Effect on conclusions |
|---|---|---|---|---|
| D1 | Before any forecasting result | Prediction intervals for all models from development residual quantiles | Comparable interval coverage and weighted interval score across models | None expected; applies equally to all models |
| D2 | Before any forecasting result | Hyperparameters selected within each regime | Protocol did not specify the regime | None; regime contrasts use each regime's own best configuration |
| D3 | Before any forecasting result | ARIMA order chosen by AIC among five candidates | Computation time | Possible small loss of ARIMA accuracy; ARIMA not among best models |
| D4 | Before any forecasting result | Series need ≥ 3 years of history with ≥ 10 isolates; history from 2005 | Stable model fitting | Restricts forecast set to well-observed series |
| D5 | After primary descriptive results | Sensitivity analysis S3 (include cells with < 10 isolates) is vacuous | ECDC does not publish %R for such cells | None; reported as vacuous |
| D6 | Before any R3 or R2-vs-R1 comparison was inspected | R3 development forecasts reuse R1 point forecasts | Identical training data by construction | None on point forecasts; R3 cells restricted to those with truth in both releases |
| D7 | Before the replication was run | FWD-AMR replication restricted to releases 2019–2021 | Later archived releases contain no data | Shorter replication; stated as limitation |
| Amendment v2 | After primary results and benchmark scoring | Added decision-level stability (map classes, rankings), FWD-AMR replication, sampling-noise floor and minimum detectable change | Independent scoring identified a largely null headline, single data source and no decision-level consequences | Adds analyses; primary results unchanged. Amendment analyses are reported as post hoc additions registered before being run |
| D8 | After primary results (identified during internal review) | Correlates model used pathogen (not pathogen–antimicrobial group) as fixed effect, fitted as a Bayesian binomial mixed model by variational Bayes with default priors | Several groups had no revised cells, making group effects inestimable | Interpretation at pathogen level only |
| D9 | Identified during internal review | Pre-registered description of %I+R vs %R around 2019 not possible: %I+R published only for data years 2014–2017 | Data availability | Described for 2014–2017 only |

## Model implementation details (pre-registered descriptions made precise)
| Model | Implementation |
|---|---|
| Linear trend | Ordinary least squares on logit((r+0.5)/(n+1)) over the last k years, k chosen from 3, 4, 5, 6, 8 |
| Empirical-Bayes shrunk trend | Per-series logit-linear slope shrunk toward the pathogen–antimicrobial group mean slope with weight tau^2/(tau^2+se^2); tau^2 estimated by moments; window k from 3, 4, 5, 6, 8 |
| Damped ETS | statsmodels ExponentialSmoothing, additive damped trend, damping estimated or fixed at 0.8 or 0.9, window 6 or 10 years |
| ARIMA | Lowest AIC among (0,1,0)+drift, (1,1,0)+drift, (0,1,1)+drift, (1,0,0)+mean, (0,1,0); window 6, 8 or 10 years |
| Gradient boosting | LightGBM regression of the one-year change in logit %R on lags 1–3, last change, 3-year mean, log tested isolates, series length and group; trained on all within-vintage pairs; 12 configurations; 10 seeds |

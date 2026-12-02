# Supplementary Table S1. Deviations from and amendments to the pre-registered protocol
Source: experiments/PREREGISTRATION.md (version-controlled; timestamps in the file and git history).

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
| D8 | After primary results (reported in review round R0) | Correlates model used pathogen (not pathogen–antimicrobial group) as fixed effect, fitted as a Bayesian binomial mixed model by variational Bayes with default priors | Several groups had no revised cells, making group effects inestimable | Interpretation at pathogen level only |
| D9 | Review round R0 | Pre-registered description of %I+R vs %R around 2019 not possible: %I+R published only for data years 2014–2017 | Data availability | Described for 2014–2017 only |

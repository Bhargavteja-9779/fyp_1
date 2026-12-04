# PREREGISTRATION — Real-time reliability of European antimicrobial-resistance surveillance (EARS-Net)

Version: v1 (written 2026-12-01, before any revision magnitude, trend flag or forecast error was computed; see STATE/DECISIONS.md D-007 for the only pre-registration data access: counting overlapping cells).

## 1. Hypotheses
Main hypothesis (H1): country-level EARS-Net estimates of the percentage of resistant invasive isolates (%R) published in the first annual release for a data year are revised in later releases by more than a negligible amount (|Δ| > 1 percentage point, pp) in at least 10% of country × pathogen–drug × year cells, and these revisions change real-time trend classifications in at least 10% of assessments.
Secondary hypothesis (H2): evaluating AMR forecasting models against final (latest-release) data rather than against the data available in real time changes estimated accuracy (mean absolute error, MAE) and can change the ranking of models.
Failure (H1 not supported): ≥ 90% of cells within ±1 pp AND trend reclassification < 10% (upper 95% CI bound < 10%) → reported as evidence that first releases are reliable for these uses (equivalence margin ±1 pp).

## 2. Research questions → analyses
- RQ1 How large and in which direction are revisions of %R and of the number of tested isolates between the first release and later releases? → A1 revision distributions.
- RQ2 Which characteristics of a cell are associated with larger revisions (isolate count, country, pathogen–drug group, data year, period around the EUCAST 2019 redefinition of 'I'), and are revisions accompanied by changes in tested-isolate counts (late reporting / changing laboratory participation) or not (reinterpretation)? → A2 mechanism analysis.
- RQ3 Do real-time trend assessments (as available when each report was published) agree with assessments of the same window using the latest data? → A3 trend-flag reclassification.
- RQ4 Does the choice of evaluation data (real-time vs final) and training data (vintage vs final) change the measured accuracy and ranking of forecasting models of next-year %R? → A4 vintage-aware forecast evaluation.

## 3. Data
- Source: ECDC Surveillance Atlas (EARS-Net), all archived annual AMR releases retrieved via `scripts/get_data.py` on 2026-12-01 (checksums in data/checksums.sha256).
- Release index: release labelled by its latest data year v ∈ {2014,…,2025}. Where a year has several versions (2015, 2017, 2018, 2021), the **last version** (highest suffix: 2015.V1, 2017.v1, 2018.V2, 2021.V2) is the release of record; sensitivity S1 uses the first version. CURRENT.AMR.YEARLY is excluded (duplicate of 2023).
- Cell: country c × pathogen–drug group g (31 groups with %R; data-quality and combined-resistance groups included as groups; 'Data quality' populations excluded from outcomes) × data year t.
- First-release estimate: value in release v = t. Latest estimate: value in release 2025. One-year revision: release t+1 minus release t.
- Inclusion: data years t = 2014–2024 (have a first release and ≥1 later release); cells with %R reported in release t. Data years ≤ 2013 enter only the "historical revision" description (S2).
- Exclusions: cells with tested isolates n < 10 in the first release are excluded from the primary analysis (ECDC flags small numbers); included in sensitivity S3.
- Countries: all 30 EU/EEA countries present (UK until it left EARS-Net; its cells count while present).

## 4. Outcomes
- O1 Revision of %R: Δ = %R(latest) − %R(first) in pp; absolute |Δ|; also one-year revision.
- O2 Relative revision of tested isolates: (n_latest − n_first)/n_first.
- O3 Cell disappearance/appearance: value present in first release but missing in latest (and vice versa).
- O4 Trend flag (A3): for release v and each (c, g), Cochran–Armitage test for linear trend in R/n over data years v−3…v (4 years, all reported), two-sided α = 0.05, classified increasing / decreasing / no significant trend; computed on release v (real time) and on release 2025 for the same window. Windows require n ≥ 10 in all 4 years in both versions.
- O5 Forecast error (A4): one-year-ahead forecasts of %R for year t+1 made with data available at release t.

## 5. Analyses
A1: median, IQR, 90th/99th percentile of |Δ|; share of cells with |Δ| > 1, > 2, > 5 pp; mean Δ (bias). 95% CIs by cluster bootstrap resampling countries (2,000 replicates, seed 20261201). Stratified by pathogen–drug group and by data year. Same for O2, O3.
A2: (i) cross-tab of %R revision (> 1 pp yes/no) vs tested-count change (|relative change| > 5% yes/no); (ii) mixed-effects logistic model: P(|Δ| > 1 pp) ~ log(n_first) + pathogen–drug group + period (t ≤ 2018 vs ≥ 2019) + years since first release (latest − t) + (1 | country); report ORs with 95% CIs; (iii) for groups with I-category reporting, change in %I+R vs %R around 2019 described only (no causal claim).
A3: proportion of (c, g, v) assessments whose class differs between real-time and latest data, with cluster-bootstrap 95% CI; Cohen's kappa; direction of reclassification (e.g., real-time 'increasing' → final 'none'). Releases v = 2017–2024 (windows need 4 years; v = 2025 has no later release).
A4: Models (identical inputs, same tuning budget = grid of ≤ 20 configurations each chosen by development MAE):
  M1 persistence (last value); M2 mean of last 3 years; M3 linear trend on logit %R over last 5 years; M4 damped-trend exponential smoothing (ETS) on logit %R; M5 ARIMA (auto order, AIC, max p,q = 2) on logit %R; M6 pooled empirical-Bayes logit-linear model with country-group random intercept and slope (binomial GLMM approximation); M7 gradient boosting (LightGBM) pooled across series with lags 1–3 of %R, log n, group and country encodings.
  Training/evaluation regimes: (R1) real-time: train on release t, evaluate against first-release value of t+1 (release t+1); (R2) common practice: train on latest release truncated at t, evaluate against latest value of t+1; (R3) mixed: train real-time, evaluate against latest. Primary metric MAE (pp); secondary RMSE, 80% and 95% interval coverage and weighted interval score for probabilistic models (M3–M7; M1–M2 intervals from empirical residual quantiles in development).
  Splits (temporal, locked): development forecast targets t+1 = 2016–2020; locked test targets 2021–2023; external (later-period) set target 2024–2025. Hyperparameters chosen on development only. Test and external evaluations run only via `run_all.py --release --reason` and logged in results/test_access_log.csv.
  Comparison: MAE difference R2 − R1 per model with paired cluster bootstrap CI (countries); model ranking agreement (Kendall's τ) between regimes; Holm correction across the 7 models for the R2 vs R1 contrast.
Seeds: bootstrap seed 20261201; M7 run with 10 seeds (0–9), mean ± SD reported.

## 6. Sensitivity analyses
S1 first instead of last version for multi-version years; S2 historical revisions for data years 2000–2013 (between 2014 and 2025 releases); S3 include n < 10 cells; S4 threshold 2 pp instead of 1 pp for H1; S5 trend window 5 years instead of 4; S6 exclude countries that changed laboratory networks substantially (|relative n change| > 50% between consecutive data years in the latest release); S7 restrict to the 8 'headline' pathogen–drug combinations used in ECDC summaries (E. coli 3GC, E. coli FQ, K. pneumoniae 3GC, K. pneumoniae carbapenems, P. aeruginosa carbapenems, Acinetobacter carbapenems, MRSA, E. faecium vancomycin).
Subgroups: by pathogen, by country region (ECDC geographic groupings: North, West, South, East as in EU vocabularies), by data year.

## 7. Multiplicity, missing data, stopping
- Inference focuses on estimation with CIs; the only family of hypothesis tests used for claims (A4 R2 vs R1, 7 models) is Holm-adjusted. A3 uses tests per assessment as the object of study (emulating surveillance practice), not for inference.
- Missing values are not imputed; disappearance/appearance is an outcome (O3).
- No stopping rule needed (complete census of releases).

## 8. Biosafety & ethics
Aggregated, public, country-level surveillance data; no individual data; no organism/gene-level analysis (Part B2 satisfied).

## Deviations
(none yet)
- 2026-12-01 (before any A4 result was computed) D1: prediction intervals for **all** models are taken from empirical development-residual quantiles (split-conformal, per model × regime, in pp), instead of model-native intervals for M3–M7, so that interval coverage and weighted interval score (80% and 95% central intervals + point forecast) are comparable across models. D2: hyperparameters are selected separately within each regime by development MAE of that regime (the pre-registration did not specify the regime). D3: M5 ARIMA order selected by AIC among (0,1,0)+drift, (1,1,0)+drift, (0,1,1)+drift, (1,0,0)+mean, (0,1,0) without drift, for speed. D4: series require ≥ 3 years of history with n ≥ 10 ending at the origin year; history starts 2005.
- 2026-12-01T17:07:29Z D5 (after A1-A3 ran): S3 (include n < 10) is vacuous — ECDC does not publish %R for cells with fewer than 10 isolates, so S3 reproduces the primary cell set exactly. Reported as such. No other change.
- 2026-12-01T22:12:53Z D6 (before any R3 or R2-vs-R1 comparison was inspected): in development, R3 forecasts reuse R1 point forecasts (identical training data) re-scored against latest-release truth; R3 cells are therefore the subset with truth in both release t+1 and the latest release. Release runs refit R3 directly.

## Amendment v2 — 2026-12-02T08:21:06Z (E.6.5 upgrades; written after experiments-v1, before any of the analyses below were run)
Motivation: independent benchmark scoring (benchmark/our_scores.csv) found the main weaknesses to be a largely null headline, a single surveillance system, and no decision-level consequences. These analyses are labelled 'amendment v2' in the paper.
- U1 Decision-level stability (EARS-Net, primary cell set): (a) ECDC map-class reclassification: %R classes [0,1), [1,5), [5,10), [10,25), [25,50), [50,100] — share of cells whose class differs between first and latest release, cluster-bootstrap 95% CI; (b) country ranking stability: for each pathogen–drug group × data year with ≥ 10 countries, Spearman ρ between first-release and latest country %R; median ρ and share of group-years where any country enters or leaves the five highest-%R countries.
- U2 Replication in a second surveillance system: ECDC FWD-AMR (human isolates of non-typhoidal Salmonella spp. and Campylobacter jejuni / coli, population 'All' serovars/species, every antimicrobial reported), archived releases 2019–2024 (last version per year; CURRENT excluded). Outcome %R = 'Clinically resistant (R) isolates percentage'; tested count = 'Total tested isolates'; R count derived as round(%R × tested / 100). Same A1 (|Δ| > 1 pp share, CIs) and A3 (4-year Cochran–Armitage window; releases 2022–2023, the only ones with a later release and 4 data years) as the primary analysis, n ≥ 10.
- U4 Sampling-noise floor (EARS-Net latest release, consecutive data-year pairs 2015–2024, n ≥ 10 both years): (a) expected absolute year-on-year change under no true change, E|Δ| = 100·sqrt(2/π)·sqrt(p(1−p)(1/n₁+1/n₂)) with pooled p, compared with the observed persistence-forecast MAE on the locked test targets (already computed; no new test access); (b) share of year-on-year changes significant by the two-proportion z-test (two-sided α = 0.05) — the remainder are indistinguishable from sampling noise; (c) minimum detectable year-on-year change (80% power, α = 0.05) per country–group in the latest data year, summarised by pathogen and by quartile of tested isolates.
- Figure: paired R2 − R1 MAE differences with 95% CIs (replaces overlapping unpaired intervals as the key forecast panel).
- Not adopted: a revision-risk prediction model (scorer's upgrade 3). Reason: outcome prevalence 1.6% and small absolute revisions make a predictor of limited practical use; recorded in DECISIONS.
- 2026-12-02T08:24:20Z D7 (before running U2): the ECDC atlas archive holds FWD-AMR content only for releases 2019.V2, 2020.V1 and 2021.V2 (2022-2024 archived datasets return no populations; CURRENT duplicates 2020). U2 therefore uses latest = 2021 release; first-release cells for data years 2019-2020; historical revisions of 2013-2018 between the 2019 and 2021 releases; A3 windows for releases 2019 and 2020 vs 2021. CURRENT excluded.

## Note on later deviations (appended 2026-12-04)
The "(none yet)" line above dates from v1. Deviations D1–D7 are listed in this file; D8 onwards (including all analyses added after AI-simulated internal reviews) are listed with their timing in supplementary/Table_S1_deviations.md, which gives commit identifiers for the post hoc analysis scripts.

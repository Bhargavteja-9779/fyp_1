# Review C2R03 (Statistician / epidemiologist)

## Summary of the paper
The authors download every archived EARS-Net release in the ECDC Surveillance Atlas and compare each country x indicator x data-year %R at first release with the latest (2025) release. They report that 1.6% of 8,894 retained cells moved by more than 1 pp, so the self-set 10% threshold (H1) was not reached. Changes cluster in two P. aeruginosa indicators at the 2019 and 2021 releases. Trend, map-class and ranking assessments rarely change. Forecast accuracy (7 models) barely differs whether data are first-release or revised (H2), and no model beats persistence. Post hoc sections add withdrawn cells, a second ECDC stream (FWD-AMR) and a sampling-noise and minimum-detectable-change analysis. The protocol is self-registered, and the internal reviews were AI-simulated (disclosed).

I recomputed these from data/interim/earsnet_vintages.csv.gz and src/: 8,894 cells; share >1 pp = 1.64%, >2 pp = 0.87%, >5 pp = 0.17%; mean revision -0.022 pp; country-bootstrap CI 1.15 to 2.19%. I also recomputed the 8,481 year-on-year pairs, the 16.3% significant by z-test, and the S5 minimum-detectable-change values (10.0, 12.4 and 26.7 pp). All of these reproduce. Two derived numbers differ slightly: the z-variance share is 37.3% (reported 36%), and 89.2% of cells never differ from first release at any release (manuscript text says "nine in ten never changed" and 89.6% unchanged first vs latest). The arithmetic is sound. My criticisms concern estimands, dependence, the construction of H2, and inferential reporting.

## Issues

### C2R03-01 MAJOR - Unit of analysis and dependence: the headline proportion is a mixture over exposure, and the CIs ignore the dominant clustering
- Location: Abstract, 2.4, 3.1, Table 2, Fig 2B (Wilson intervals), Table 3.
- Evidence: 146 cells >1 pp collapse into 63 country x pathogen x release episodes (review_r2.json). 126 of 146 trace to two indicators (Table 3: 26.1% and 24.2% in 2014-2020 versus about 0 to 3% elsewhere). The pooled 1.6% is therefore a weighted average of "cell-year exposed to a 2019/2021 event" and "not exposed". Because the cell is exposed to 11 releases for 2014 and 1 for 2024, the number reflects the archive's calendar composition (Table 1; S9: 0.8% after one release, 2.2% after six), not a property of a release or indicator.
- The country-resampling bootstrap respects between-country variation but treats the 29 indicators as fixed. When I cluster on indicator, the same estimate gives 0.5 to 3.3% instead of 1.1 to 2.2%. Fig 2B uses Wilson cell-independent intervals, and the 2014-2020 columns in Table 3 inherit within-indicator dependence.
- Why it matters: H1 ("at least 10% of cells") is a straw threshold for an estimand dominated by 2 of 29 strata and 2 release events. The right inferential target is the per-indicator, per-release hazard.
- Fix: make the primary estimand the cumulative proportion by indicator (or pathogen) with CIs from a two-way or hierarchical model, or by cluster bootstrap over indicators and countries. Report the indicator-clustered CI beside the country-clustered one. Replace Wilson in Fig 2B. State the exposure standardisation (cells by number of later releases) in the headline, not only in S9.
- New analysis: yes (small).

### C2R03-02 MAJOR - H2 as pre-registered could not be rejected by design, and the rescue analysis is post hoc on tuning data with a post hoc margin
- Location: Abstract, 2.6, 3.4, S6, S3B.
- Evidence: the locked test (targets 2021-2023) and external (2024-2025) evaluations are barely exposed to revisions (only 11 of 30,977 steps after 2021). Targets for 2025 have a single release, so R1 and R2 are identical there by construction. A null R2 - R1 contrast (|diff| <= 0.013 pp) was therefore almost guaranteed.
- The informative analysis (2016-2020 targets) is post hoc and sits on the development targets used to select hyperparameters per regime (D2).
- The abstract says "changed ... by at most 0.03 pp (95% intervals -0.06 to 0.03)". 0.03 is the largest point estimate across models, not a bound. It belongs to the gradient-boosting model, whose interval (-0.057 to -0.001) excludes zero. The P. aeruginosa interval (-0.13 to +0.41) exceeds the ±0.1 pp equivalence margin, which was "chosen after the results". Equivalence is therefore not shown for the one stratum where revisions occurred.
- The Holm-significant EB result (+0.012 pp, p = 0.021) technically meets the pre-registered wording of H2 ("changes estimated accuracy"). It was neutralised by the post hoc margin.
- 7 models x (all, P. aeruginosa) are not adjusted for multiplicity in the exposed analysis.
- No power or precision calculation exists for the MAE contrast. Persistence MAE is 3.04 pp against a sampling floor of 1.35 pp, so forecast comparisons have little ability to detect anything.
- Fix:
  - State in the abstract that the locked evaluation was essentially unexposed and that the exposed analysis is post hoc on development targets.
  - Report the maximum absolute interval bound (0.06; 0.41 for P. aeruginosa), not "at most 0.03".
  - Say "H2 not rejected / not testable on the locked data", not "not supported" (or revise to "evidence of no meaningful difference except P. aeruginosa, where it is imprecise").
  - Apply Holm across the exposed analysis, or label it descriptive.
  - Give a simple precision statement for the paired MAE difference.
- New analysis: minor.

### C2R03-03 MAJOR - Inferential reporting contradicts the stated policy (post hoc significance, unadjusted, no equivalence testing)
- Location: 2.7 and 3.4 ("8 of 12 model-period comparisons were significantly less accurate", "No model was significantly more accurate than persistence"), S6 column "Model - persistence".
- Evidence: Methods say "differences were Holm-adjusted" and "no p-values reported for post hoc breakdowns". The model-versus-persistence intervals are unadjusted percentile intervals from about 30 resampled countries, 12 tests, post hoc (S1 lists them under post hoc additions). Eight "significant" findings are asserted from them. "Not significantly better" is read as "no better" with no equivalence margin. D12/D13 report unequal tuning (1 to 12 configurations; persistence untuned), so the contrast is not a clean model comparison.
- Conversely, a permutation p (0.0005) and a Wilcoxon p (4e-6) for the P. aeruginosa concentration were computed (review_r2.json) and "no longer reported". Inferential statements are made or withheld inconsistently.
- Fix: either report adjusted p-values (Holm) for the 12 contrasts and say so, or remove "significantly" and describe intervals. State once, in 2.7, which comparisons are inferential. Do not claim "no model more accurate" without an equivalence margin or a power statement.
- New analysis: no (re-label or Holm over stored contrasts).

### C2R03-04 MAJOR - The pre-registered correlates analysis (RQ2/A2) was replaced by a model whose reported uncertainty is not credible
- Location: Supplementary Table S3, D8, 2.4.
- Evidence: the variational-Bayes mixed model reports OR for log tested isolates 0.76 (0.74 to 0.79). The country-clustered logistic model gives 1.11 (0.89 to 1.40), the opposite direction. P. aeruginosa is 4.64 (3.77 to 5.71) versus 3.10 (0.98 to 9.84). With 146 events and 30 clusters, mean-field VB credible intervals this narrow are an artefact (known underestimation of posterior variance).
- "Years since first release" (OR 1.33 per year) is collinear with data year (r = -0.87 per cases cited) and with exposure to the 2019/2021 events. "Data year >= 2019" (OR 1.92) cannot be interpreted separately.
- S. pneumoniae is "not estimable" in one column and OR 0.09 in the other. The text says the model "proved unstable across specifications", but the number of specifications tried is not given.
- The model includes no release-event term. Revision depends on which release steps a cell passed through, so it is mis-specified for the actual mechanism.
- Why it matters: RQ2 (what predicts revision, and whether revisions reflect late reporting or reinterpretation) is effectively unanswered. Table S3 gives readers precise-looking but unreliable odds ratios.
- Fix: delete the VB column or refit with MCMC or Firth/penalised GLMM with indicator and release-event structure; report the number of specifications tried; put a warning in the table footnote; give the collinearity diagnostics in the table itself.
- New analysis: yes.

### C2R03-05 MODERATE - Sampling-noise and variance-share results are non-identifiable and presented as headline numbers
- Location: Table 4, Supplementary Text S1, Abstract-level framing ("stability" vs noise).
- Evidence: three incompatible values are given: 36% (z scale), 50% (pp scale) and "essentially all" (dispersion 2.1). Table 4 reports the first two as if they were estimates of a quantity. I recomputed var(z) = 2.68 (share 37%, heavy-tailed). A MAD-based robust variance is 1.89 (share about 53%). 3.8% of pairs have SE = 0 (both cells 0%) and are set to z = 0, which depresses var(z). The 16.3% "distinguishable from noise" assumes binomial variance although dispersion is 2.1, so the nominal 5% null is wrong.
- The MDC (median 5.4 pp) assumes equal n in both years and clips p to 0.5-99.5%. It is a precision statement, not evidence about the study's hypothesis.
- Why it matters: these numbers invite the reading "half of year-to-year variation is noise" which the authors themselves say is not identifiable.
- Fix: move to supplement or keep one scale with an overdispersion-adjusted test. State the zero-SE handling. Drop "share of variance attributable" from Table 4. Tie MDC explicitly to the 1 pp margin (the margin is about 5x below the median MDC, so first-release estimates cannot be validated against a 1 pp truth by any single-year data).
- New analysis: minor.

### C2R03-06 MODERATE - FWD-AMR "consistency check" is not comparable to the EARS-Net primary estimand
- Location: 2.2, Table 4, Discussion limitation paragraph.
- Evidence: per D7, only releases 2019, 2020 and 2021 hold FWD content. FWD cells for data years 2019-2020 are compared across one or two release steps. The comparable EARS-Net figure is the one-release proportion (0.8%, gt1_1y), not 1.6%. The 0.6% is 4 cells; the CI is 0.0 to 1.3%. The trend check (0.5% of 592) is about 3 events. The historical check (10 large revisions, all one Salmonella indicator) is a single event. This cannot "replicate" or "be consistent with" a cumulative 11-step estimand. The pre-registered U2 (replication, releases 2019-2024) was reduced by D7 without a stated change in the claim.
- Fix: compare like with like (same number of release steps), or rename to "descriptive, underpowered", and remove any wording implying support for generalisation.
- New analysis: minor.

### C2R03-07 MODERATE - Trend-reclassification estimand: overlapping windows, low-power 4-point test, ignored overdispersion, uninformative kappa
- Location: 2.5, 3.3, S2 figure, Table 2.
- Evidence: 6,578 assessments are windows of 4 years for each country x indicator. A given series appears in up to 8 overlapping windows, which are highly dependent. 4,477 of them (68%) show no trend in either version, so kappa of 0.987 is dominated by the shared "none" class. Only 1,270 windows (19%) contain a changed cell; most reclassifications arise there (about 2.8%). The Cochran-Armitage test ignores overdispersion (phi about 2.1), so many "trends" are noise. A flip then indicates fragility of a noisy flag, not of a decision. The 4-point test has little power, so absence of reclassification may reflect absence of any detectable trend.
- Fix: state the estimand as the conditional proportion among exposed windows (2.8%, report its CI) as the primary result, and kappa conditional on a trend in either. Add a sensitivity with overdispersion-adjusted test or ECDC's own method if available.
- New analysis: minor.

### C2R03-08 MODERATE - Pre-registration status, forking paths and causal wording
- Location: 2.1, Table S1, Abstract Results, 3.2, Discussion.
- Evidence:
  - The protocol file's own "Deviations" section reads "(none yet)" until D7, and D8-D19 exist only in a supplementary table, so the registry and the table can diverge. D6, D7 timing "cannot be independently verified".
  - Amendment v2 was added after seeing a null headline and in response to an AI benchmark that criticised the null. The hypothesis thresholds (1 pp, 10%) were "set without external benchmark".
  - The central finding (P. aeruginosa, the 2019/2021 releases) was identified from the data, with dozens of post hoc breakdowns (by indicator, release, country, region, period, lag, margin and others) and an unreported number of correlates specifications. The claim "concentrated in P. aeruginosa" is exploratory by the authors' own admission, yet appears in the abstract and Conclusions as a finding.
  - The abstract says P. aeruginosa changes occurred "through a downward revision ... and a change in the inclusion rule". This is causal and mechanistic. Discussion says the mechanism "remains unconfirmed", and 3.2 says the inclusion-rule change was never announced.
  - "Coincided with ECDC's requirement for EUCAST breakpoints" is a temporal coincidence of two events.
- Fix: label the abstract's second-half findings "post hoc"; replace "through" with "coinciding with / consistent with"; list the count of analyses; add Table S1 deviations into the protocol file or state the divergence in the main text.
- New analysis: no.

### C2R03-09 MODERATE - Selection into the analysis set (informative withdrawal) and "never changed" wording
- Location: Abstract, 2.3, 3.1, Discussion paragraph 1.
- Evidence: 498 of 9,392 first-release cells (5.3%) are dropped from the headline because they have no latest value. 166 were dropped by the raised threshold (first n 10-19); 210 by a change of measure; 113 by group discontinuation. The 89.6% "unchanged" and 1.6% are conditional on survival. Small-n cells are probably the least stable, and their removal biases the primary estimate downward (worst-case 7.2% shown, but the headline is the conditional figure). The Discussion says "nine in ten retained estimates never changed", but 89.6% is first-versus-latest. At the stored 1e-9 tolerance only 76.3% are unchanged, and 13% of cells differ by 1e-9 to 1e-6 (rounding or recalculation of stored decimals); 89.2% never differ at any release.
- Fix: report the unconditional primary (withdrawn as separate outcome, or inverse-probability weighted) next to the conditional one in the abstract; define "unchanged" with its tolerance in the abstract; say "was identical at latest release" not "never changed", or use the any-release figure.
- New analysis: no (numbers exist).

### C2R03-10 MINOR - Decision-level metrics are dominated by unchanged cells
- Location: 3.3, Table 4.
- Evidence: median Spearman 1.000 is an artefact of 89.6% unchanged cells. Map class (0.5%) and top-5 changes (5 of 319 group-years) are reported on all cells. For the exposed 2014-2020 P. aeruginosa series the corresponding values are not given.
- Fix: report for the two affected indicators and for exposed years.
- New analysis: minor.

### C2R03-11 MINOR - Reporting inconsistencies
- Evidence: n_groups 31 (text), 30, 29 (Table 1 and manuscript_values); paired n for test is 2,478 in statistics.json versus 2,482 in Table S6; Fig 2B Wilson versus country bootstrap elsewhere; percentile bootstrap CIs truncated at 0.0 for rare events with about 30 clusters (use BCa or report the count of events); variance share 36% in text versus 37.3% from the code on the stored data.
- Fix: harmonise and state the number of events beside every proportion below 2%.

### C2R03-12 MINOR - Choice of forecast metric and baseline
- Evidence: MAE in raw pp mixes series of very different prevalence and n; heavy-tailed errors (RMSE 5.6 vs MAE 3.0). Persistence is untuned while the others have up to 12 configurations (D13), and the EB and GBM models deviate from protocol (D10-D11).
- Fix: add a scale-free or n-weighted version as sensitivity; state that the protocol forecasting models differ from the registered ones.

## Why the count of MAJOR+MODERATE issues is not smaller
There are 4 MAJOR and 5 MODERATE issues. The arithmetic is accurate. The problems are in estimands, dependence, post hoc inference and the design of the H2 test.

## Scores (1-10)
Novelty 5; Rigour 4; Statistics 4; Reproducibility 7; Clarity 6; Journal fit 5.

## Recommendation
Major revision. The core descriptive finding (almost all large revisions are in two indicators and two releases) is credible and reproducible. The headline hypothesis tests, the H2 conclusion, the correlates model and the inferential language need to be reframed or redone before publication.

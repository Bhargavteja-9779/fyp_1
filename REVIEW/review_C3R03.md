# Review C3R03 (statistician / epidemiologist)

## Summary
The paper compares first-release EARS-Net country x indicator x year resistance percentages (data years 2014-2024) with the 2025 release. It reports that 89.6% of the 8,894 retained cells were unchanged and 1.6% moved by more than 1 pp, below a self-chosen 10% threshold. A further 5.3% of first-release cells were withdrawn. Large revisions cluster in two *P. aeruginosa* indicators at the 2019 and 2021 releases. Trend classes, map classes and rankings rarely change. A forecasting comparison on first-release versus revised data is called inconclusive because the locked test periods were hardly revised. I recomputed from data/interim and results/runs: 9,392 first cells, 8,894 retained, 498 withdrawn, 146 above 1 pp (1.64%), 89.58% unchanged at 1e-6 (76.07% at 1e-12), mean -0.0220 pp, country-bootstrap CI 1.15 to 2.19%, indicator-bootstrap CI 0.49 to 3.33%, two-way CI 0.37 to 3.43%, 6.86% composite, and the Table S4 hazard of 11 events in 30,977 cell-steps. All of these reproduce. The arithmetic is sound; the problems are in inference, framing and the forecasting arm.

## Issues

**C3R03-01 MAJOR. The "minimum detectable change" benchmark is logically invalid for revisions, yet it supports the abstract's conclusion.**
- Location: Abstract (3 of 146), Results 3.1, Discussion para 1, Supplementary Text S1, scripts/cycle2_analyses.py lines 163-166.
- Evidence: a revision is a change in the published value for the same data year, based largely on the same isolates. Binomial sampling noise between two independent years is not its null. The script compares each |revision| with the 80%-power year-on-year MDC computed at the cell's first-release p and n. The cell's own n sets the MDC (median 5.4 pp).
- Why it matters: "almost all changes were smaller than the year-on-year change the data can reliably detect" reads as reassurance that revisions are inconsequential. A 2 pp downward shift in a piperacillin-tazobactam series is not made trivial by wide sampling intervals. The text itself admits it is "only a yardstick".
- Fix: remove the MDC comparison from the Abstract and Conclusions. Keep it only as context in Supplementary Text S1. Use decision-relevant benchmarks instead: map classes, EU-target thresholds, trend classes.
- New analysis: no.

**C3R03-02 MAJOR. H2 was untestable by construction. The positive control shows near-zero power for the revisions that actually occurred, the disclosure is incomplete, and the Discussion overreaches.**
- Location: Methods 2.6, Results 3.4, Discussion para 3, scripts/positive_control.py, results/positive_control.json, Table S6.
- Evidence:
  - The contrast is a paired MAE difference with a standard error of about 0.007 pp (CI -0.018 to 0.011).
  - Only 0.28% of 2021-2024 cells were revised by more than 1 pp. In the grid, 1% of targets shifted by 1 pp gives 0.0% detection and 2% shifted by 2 pp gives 8%. The observed regime is below the grid.
  - The external set has n = 1,669, of which 819 are 2024 targets (results/extra_r0.json). The other 850 are 2025 targets, whose truth is identical in R1 and R2 because there is no later release. Half of the external contrast is zero by construction. This is not stated in the manuscript. The external 0.81 rank agreement and "at most 0.013 pp" statements are partly vacuous.
  - Positive-control design: random-sign shifts only; the R2 training data are not shifted; S = 50 simulations and B = 500 bootstrap replicates, so detect_share has a binomial SE of up to about 0.07. The "80%" thresholds are read off a coarse grid. Real revisions are directional (pip-tazo -3.2 pp on average).
  - Discussion: "The forecasting analysis shows that ... forecast evaluations are hardly affected by data version". This contradicts the paper's own power statement. Decision D22 dropped the ±0.1 pp equivalence margin, so neither equivalence nor superiority can be claimed.
- Fix: state that H2 was not testable on the locked periods. Report the external contrast for 2024 targets only (the 2025 targets are uninformative). Re-run the positive control with directional shifts and with revised training data, S >= 500. Change "shows" to "in these data did not differ, but the design could not detect realistic revisions". Shorten the H2 text in the Abstract accordingly.
- New analysis: yes (small, on stored predictions).

**C3R03-03 MAJOR. Cluster inference is inconsistent. The mean-revision CI and most other intervals use country clustering only, which the authors' own two-way analysis shows to be inadequate.**
- Location: Abstract/Results 3.1 (mean -0.022 pp), Table 2, Table 3, period CIs, trend CIs, kappa CI, FWD CIs.
- Evidence: I recomputed the mean revision with indicators as clusters: 95% CI about -0.060 to 0.00002 pp, versus the reported -0.038 to -0.007. The mean is driven by the two *P. aeruginosa* indicators. Indicator-level SD of the >1 pp share is 0.0074 versus 0.0027 by country (2.8 times). Only the >1 pp primary share and the ex-PA subset get two-way intervals. With 29 indicators, of which 2 carry the effect, and a percentile bootstrap, the intervals are fragile. For 2021-2024 the interval "0.0 to 0.8" rests on 9 events. Fig 2B Wilson intervals treat cells as independent (disclosed).
- Why it matters: the reported mean implies a significant systematic downward bias. That is not supported once release-wide events are the cluster.
- Fix: report two-way or indicator-by-release cluster CIs for every headline interval (mean, 2 pp, 5 pp, periods, trend, kappa). Use exact or Bayesian intervals for rare-event proportions. Drop "significant bias" language and say that direction is determined by the two indicators.
- New analysis: yes.

**C3R03-04 MAJOR. The headline estimand is a pooled proportion with no stable interpretation, and it is conditioned on survival.**
- Location: Title, Abstract, Results 3.1-3.2, Discussion.
- Evidence:
  - The 89.6% and 1.6% pool cells exposed to 1 release (2024) with cells exposed to 11 releases (2014). The authors acknowledge this in the Limitations, but the Title and Abstract rely on the pooled figure.
  - "Unchanged" depends on a post hoc tolerance (89.6% at 1e-6, 76.1% at 1e-12; the artefact claim is unverified against raw storage).
  - The 1.6% is conditioned on retention. Withdrawn cells (5.3%) outnumber the revised cells (1.6%) three to one. SA2 (data years 2000-2013) gives 3.3% above 1 pp and 0.82% above 5 pp, five times the primary share above 5 pp (0.17%).
  - The post-2021 "stability" claim is absence of events: 0 large events in 4 release steps against 2 in 7 earlier. No hazard comparison or upper bound is given (rule of three: the hazard cannot be bounded tightly).
  - The title "mostly stable" is therefore a function of the denominator.
- Fix: make the per-release-step hazard (with an exposure-adjusted interval, by indicator) the primary descriptive estimate. Put the three-denominator version (retained, composite, ex-PA) in the abstract. Reword the title to "Most... were not revised". Report the tolerance rule as pre-specified or post hoc. Add an upper bound for the post-2021 hazard.
- New analysis: yes (simple).

**C3R03-05 MAJOR. Confounding and heterogeneity are not addressed. The pre-specified correlates question (RQ2) was abandoned and replaced by unadjusted breakdowns.**
- Location: Methods 2.4, Table S3, Results 3.2.
- Evidence:
  - The pre-specified mixed model (D8) was replaced by a variational Bayes fit. Its output is implausibly precise (years since first release OR 1.33, 95% CrI 1.30 to 1.36). It contradicts the frequentist refit: log n OR 0.76 (0.74 to 0.79) versus 1.11 (0.89 to 1.40); P. aeruginosa 4.64 (3.77 to 5.71) versus 3.10 (0.98 to 9.84).
  - Data-year period, years-since-first and release events are collinear.
  - Country heterogeneity is unexplained. From the revision table: DE, ES, NL and IT hold 14.3% of retained cells but 64.8% of changed cells (47.2% changed versus 4.3% elsewhere) and 31.5% of >1 pp cells. This is reported only as "65% of changed cells", without the denominator.
  - "Concentrated in P. aeruginosa" and "pre-2018 data years" are unadjusted pairwise contrasts. The permutation test was dropped (D21).
- Why it matters: confounding by exposure, indicator, reporting country and event timing cannot be separated. Statements of the form "because of ..." in 3.2 and 4 go beyond the data.
- Fix: replace the VB model with a single converged cluster-robust (indicator and country) model, or drop all quantitative model language. Report country shares against cell shares. Present the P. aeruginosa and 2014-2017 effects as descriptive.
- New analysis: yes.

**C3R03-06 MODERATE. Subgroup forecast results are selected on the outcome and under-reported.**
- Location: Results 3.4, Discussion para 3.
- Evidence: piperacillin-tazobactam was chosen because it was the most revised indicator. Persistence R2 - R1 is -0.20 pp (CI -0.41 to -0.004; 141 forecasts; the 2019 subset is 28 forecasts) and is described as "in the direction predicted by the vintage argument". The effect is largely a definitional break: the R1 forecast uses the old-definition level and the R1 target uses the new one. This is not forecast accuracy. cycle1.json shows that in the exposed all-series contrast two models have CIs excluding zero: gradient boosting -0.031 (-0.057 to -0.001) and mean-of-3 -0.019 (-0.034 to -0.004). The manuscript summarises the range as "-0.06 to 0.03" without noting this.
- Fix: label the subgroup as illustrative only. Say that two exposed all-series contrasts exclude zero unadjusted. Drop "predicted by the vintage argument".
- New analysis: no.

**C3R03-07 MODERATE. The rank-agreement statement is wrong in detail, and ranks are reported without uncertainty.**
- Location: Results 3.4.
- Evidence: external tau = 0.81 corresponds to two discordant pairs. I recomputed from a4_stats: persistence and GBM swap (2.909 vs 2.910 pp under R1), and mean-of-3 and ETS swap (3.5053 vs 3.5065 R1). The text says the swap was "between the two best, tied models" only. These differences are 0.001 pp, far below noise (paired SE about 0.007 pp or more).
- Fix: describe both swaps. Replace tau by a noise-aware metric (bootstrap probability of rank change), or say that tau is uninformative.
- New analysis: small.

**C3R03-08 MODERATE. Agreement with the pre-registration is thinner than the text implies, and the self-registration has no independent time-stamp.**
- Location: Methods 2.1, 2.6, Table S1, experiments/PREREGISTRATION.md.
- Evidence:
  - The protocol said equal tuning with grids of up to 20 configurations each. The implementation used 1 to 12 configurations (D13), and persistence, which is untuned, was never beaten.
  - Holm was applied within each split (7 tests), not across both splits (14 tests). The one surviving contrast (p = 0.021 across 7) would be 0.042 across 14, still below 0.05 but only just.
  - The bootstrap p-values have ties: external ETS has CI (-0.0083, 0.0005) but p = 0.755. The p-values are therefore not consistent with the CIs.
  - D6 and D7 timing "cannot be independently verified". D8-D23 are recorded only in a table after the fact.
  - The H2 decision rule did not exist before the results.
  - Five of the analyses that matter most (withdrawal composite, period split, indicator clustering, positive control, exposed forecasts) are post hoc and were added after AI-simulated review cycles. The 10% and 1 pp thresholds were set without a benchmark.
  - The paper does disclose most of this. The remaining issue is that the abstract's H1 verdict ("threshold not reached") rests on pre-specified thresholds while other conclusions rest on post hoc material.
- Fix: label every Abstract sentence as pre-specified or post hoc. Compute Holm across all 14 forecast contrasts. Replace the tie-prone p with a proper bootstrap or permutation p. Add a sentence that the arbitrary thresholds drive the H1 verdict.
- New analysis: small.

**C3R03-09 MODERATE. The withdrawal composite (6.9%, 11.6% for 2014-2017) mixes artefacts with changes, and the headline composite is not an estimate of instability.**
- Location: Abstract, Results 3.1.
- Evidence: I verified that every non-S. pneumoniae first-release cell with 10-19 isolates (161) is withdrawn, so the threshold effect is deterministic. For all 221 S. pneumoniae penicillin cells, counts are still published and the recomputed %R equals the first-release value (median difference about 1e-9, with 1 outlier at -20 pp). These cells are relabelled rather than changed. The 11.6% figure for 2014-2017 therefore counts roughly 330 deterministic or relabelled cells as "changes". The "counts-aware" 5.8% is the better figure and should be the primary composite.
- Fix: move the "counts-aware" composite to the Abstract. Present the all-withdrawal composite as an upper bound.
- New analysis: no.

**C3R03-10 MODERATE. The trend analysis does not test its pre-specified claim strongly.**
- Location: Methods 2.5, Results 3.3.
- Evidence: Cochran-Armitage over four years ignores overdispersion (median dispersion 2.1). Windows overlap, so assessments are not independent. 69% of assessments have no trend in either version, so kappa is high by construction. The real-time window uses release v for earlier years and not their own first releases, which should be stated. CIs are by country only. The 2.0% among trend-showing windows and 5.1% among changed-count windows are post hoc denominators. The emulation is not validated against ECDC's own flags.
- Fix: compare against a published ECDC trend where one exists, or say that H1's second arm was not tested for ECDC's actual procedure. Report indicator-clustered CIs for the changes.
- New analysis: yes.

**C3R03-11 MINOR. Presentation of inference.**
- Table 2 pads the SA1 and SA5 rows with figures that are identical or near-identical to the primary row. SA5 changes only the trend column; its cell count and >1 pp share are copied.
- Test n is given as 2,482 in Table S6 for MAE, but the paired contrasts use 2,478.
- Percentile intervals with lower bound 0.0 for rare events (Results 3.1, Table 3) are cosmetically wrong.
- The 1e-6 tolerance and the "storage-precision artefact" are asserted without showing the raw data.
- Fix: collapse the padded rows. Footnote n. Use exact intervals for rare events.
- New analysis: no.

**C3R03-12 MINOR. Causal and overall language.**
- The 2019 mechanism is hedged well. But "because of a raised publication threshold" (Abstract) is an assignment rule, not an ECDC statement. The sequential cause-order rule (2.3) is not shown to be mutually exclusive.
- The final sentence, "concentrated ... in data years before 2018", mixes exposure with year.
- Fix: soften to "were consistent with".
- New analysis: no.

## Sample size / power
The study is a census, so there is no sample-size problem for H1. The effective sample size for revision events is about 63 country-pathogen-release episodes, or 2 indicator events. That is what the two-way CI (0.4 to 3.3%) reflects. For H2 there is no a priori power calculation. The post hoc positive control shows power near zero at observed revision rates (C3R03-02).

## Recomputed headline numbers
- 8,894 retained, 146 above 1 pp, 1.64%; country CI 1.15 to 2.19 (reported 1.1 to 2.2).
- Two-way CI 0.37 to 3.43 (reported 0.4 to 3.3, same seed family).
- Composite 644/9,392 = 6.86%.
- Hazard 11/30,977 from Table S4.
- Mean -0.0220 pp reproduces. Its indicator-cluster CI (-0.060 to +0.00002) does not support the reported interval (C3R03-03).
- Share of retained cells in DE, ES, NL and IT: 14.3%. Share of changed cells: 64.8%.

## Scores (1-10)
Novelty 5; rigour 5; statistics 4; reproducibility 8; clarity 6; journal fit 6.

## Recommendation
Major revision. The descriptive core is reproducible and honestly bounded. The inferential framing (MDC reassurance, mean-revision CI, H2, pooled estimand, unadjusted attributions) needs to be tightened before publication. There are 5 MAJOR and 5 MODERATE issues.

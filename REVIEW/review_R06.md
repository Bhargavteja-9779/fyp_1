# Review R06 (public-health surveillance practitioner: national AMR focal point / ECDC analyst)

Manuscript: "Reliability of first-release antimicrobial resistance surveillance estimates in Europe: an analysis of archived annual releases, 2014-2025" (manuscript_filled.md). Focus: deployment, practical value, cost of adoption, and policy overclaiming.

## Summary of the paper
The authors downloaded every archived annual EARS-Net release from the ECDC Surveillance Atlas and compared each country x pathogen-drug x year percentage resistant (%R) at first release with its value in the 2025 release. 98.4% of 8,894 matched cells moved by 1 pp or less. 5.3% of first-release cells vanished from later releases, mostly S. pneumoniae. Real-time trend classes (Cochran-Armitage, 4-year window) rarely changed (0.6%). Persistence matched or beat six other forecasting models, and the data version barely changed forecast scoring. A post-hoc amendment adds a sampling analysis. It finds that binomial sampling explains at least about half of year-on-year change, that 16.3% of changes exceed binomial noise, and that the median minimum detectable change (MDC) is 4.6 pp. The authors conclude that first-release data can be used as published after a check for withdrawn cells, and that ECDC should print confidence intervals or MDCs beside each estimate.

## What I could use as a practitioner, and what I could not
Useful: the revision census is reassuring and credible in direction. A focal point can say "do not wait for the next release". The one-line message that annual country changes of a few pp are mostly noise is also correct and worth saying.
Not usable as written: the three recommended items (CIs, MDCs, withdrawn-cell check) are either trivial to derive from data already published, not tied to any decision, or not operationalised. The 2030-target discussion is detached from the analysis.

## Issues

### R06-01 MAJOR - The paper's central practical recommendation (CIs/MDCs) is essentially "use binomial CIs", and the paper's own data show binomial CIs are too narrow
Location: Abstract last sentence; Discussion para 4; Section 3.6; final summary.
Evidence: The Atlas already publishes N tested and %R, so a Wilson/Clopper-Pearson interval is a one-line calculation for any user. The MDC is a deterministic function of n and p (formula in 2.8) and carries no information beyond them. Section 3.6 reports median Pearson dispersion of 2.1 (IQR 1.2-4.1), meaning real scatter is on average about 1.45 times (sqrt 2.1) wider than binomial and in the upper quartile more than double. The Discussion still recommends printing binomial CIs/MDCs. Following that advice would understate uncertainty for a typical country-series and would give false comfort to the readers it is meant to help. The paper never compares "binomial CI only" against the richer package. It also never shows that readers misled by the absence of CIs would have decided differently.
Why it matters: ECDC or a national focal point would adopt the cheapest option, and that option is the biased one.
Fix: (a) State plainly that the recommendation reduces to showing the Wilson interval and tell readers it is a lower bound on uncertainty. (b) Offer a concrete, tested alternative: either an overdispersion-inflated interval (multiplier from the group-level dispersion distribution) or an empirical interval from historical year-to-year scatter, and report its coverage against next-year observed values (a coverage check is already feasible with your forecast residuals: 80%/95% interval coverage for persistence is 0.82/0.95, so an empirical interval around persistence is a ready-made practical product). (c) Add a "binomial CI only" row to Table 5 showing how many of the 'distinguishable' changes survive each option.
New analysis needed: yes, modest (reuses existing outputs).

### R06-02 MAJOR - Stability finding may partly reflect how the Atlas archives data, not how surveillance data behave; what a revision is remains unidentified
Location: 2.2 ("ECDC does not document whether each release re-extracts all historical years"); 3.1 (76.3% of cells identical).
Evidence: 76.3% of cells are exactly unchanged after up to 11 years, yet the paper cannot say whether historical years were re-extracted in each release. If many older years were simply carried forward from the original extraction, "no revision" is an artefact and the headline (98.4% within 1 pp) overstates stability. The only evidence for re-extraction is that some values changed. Revision rates are not shown by release (which releases changed any historical value at all?).
Why it matters: A practitioner needs to know whether "stable" means "ECDC rarely corrects data" or "ECDC rarely re-pulls data". The policy message ("use first release as published") differs.
Fix: Report, for each release pair, the share of historical cells that changed at all (any nonzero difference) and the share of releases in which any historical value changed. Restrict the headline to release pairs where re-extraction is evidenced, and say what fraction of the archive that is. Rephrase "reliable" accordingly.
New analysis needed: yes, simple tabulation.

### R06-03 MAJOR - The 2030 target and policy discussion is not backed by any analysis, and the cell that matters (2019 baseline vs latest) is not examined
Location: Introduction para 1 ("monitoring of the 2023 Council Recommendation targets for 2030"); Discussion para 4; Conclusion.
Evidence: The authors concede the 2030 targets are relative reductions in incidence, not %R, so MDCs "do not translate directly". The paper nevertheless frames its relevance through the targets and recommends multi-year averages or pooled indicators for targets, with no test of that advice. The 2019 baseline is the key reference for target tracking, yet revision of 2019-year cells (up to six years of exposure, spanning the 2019 EUCAST redefinition the authors invoke) is not reported separately. Section 3.2 shows revisions are higher for data year >= 2019 (OR 1.92, though not robust). Incidence-based indicators use denominators (population, bed-days) that the paper did not touch.
Why it matters: Readers in a ministry will read "first releases are reliable" as covering target monitoring. The study provides no evidence on that.
Fix: Either (a) remove target language from Introduction, Abstract-level framing and Conclusion, and state in the Discussion that the study says nothing on incidence targets, or (b) report the revision distribution for the 2019 data year in the 2025 release (and for the target-relevant pathogen-drug pairs: MRSA, 3GC-resistant E. coli, carbapenem-resistant K. pneumoniae) as a baseline-stability result. Remove the untested multi-year-averaging prescription or test it (does a 3-year pooled %R reduce MDC, and by how much, given observed n?).
New analysis needed: (b) yes, small.

### R06-04 MAJOR - The "withdrawn-cell check" is not operational and its decision impact is unquantified
Location: Abstract; 3.1; Discussion para 4 and Conclusion ("after checking for withdrawn cells").
Evidence: 5.3% of first-release cells (498; 69% S. pneumoniae) disappear, a rate three times the 1.6% revision rate, yet the conclusion is carried by the 98.4% and the check is mentioned as a proviso. A user can only detect withdrawal by holding the earlier release and diffing it against the new one; the Atlas offers no flag, and the paper offers no tool, script interface, or flagged list (the repository DOI is a placeholder). The cause is undocumented (the authors say so), so a user cannot tell whether a withdrawn cell means a data problem, a suppression below n = 10, or a regrouping. Withdrawn cells are excluded from the trend/map/ranking agreement analyses (3.3), so those 99.4%/99.5% agreement figures are conditional on survival. The decision effect of the withdrawal (e.g. a country losing its S. pneumoniae line or trend) is not analysed.
Why it matters: The most frequent form of instability is the one excluded from the decision analysis.
Fix: (a) Report agreement/decision loss counting a withdrawn cell as a decision failure (e.g. "decision-relevant stability" including withdrawals). (b) Characterise withdrawals: which belong to groups dropped for all countries (regrouping) vs single-country cells (possibly a real correction); report n at first release for withdrawn cells. (c) Publish the list of withdrawn cells and a short script or spreadsheet recipe in the supplement, so the "check" can actually be done.
New analysis needed: yes, tabulation.

### R06-05 MAJOR - The variance-share result spans "about 50%" to "essentially all", and the 16.3% figure is a power statement presented as a noise share
Location: Abstract; 2.8; 3.6; Discussion para 1.
Evidence: The abstract reports sampling accounts for "between about 50% (binomial sampling) and nearly all (allowing for overdispersion)" of change variance. That is no estimate at all for a decision maker, and the dispersion bound is called "generous". Separately, "only 16.3% of individual changes exceeded binomial variation" is presented as evidence that most changes are noise, but a two-proportion z-test at alpha = 0.05 has low power in cells with small n (median n is small; MDC up to 13.7 pp in the lowest quartile), so many genuine changes are non-significant. The statement "at least half of the variance... reflects sampling" rests on a ratio of mean absolute changes squared, which assumes normal, zero-mean changes; with the heavy tails visible in RMSE (5.6) against MAE (3.0) that approximation is not safe. The expected-vs-observed MAE ratio also mixes years in which real change (e.g. COVID, 2019 EUCAST) happened.
Why it matters: This is the quantitative basis for the paper's sole actionable message.
Fix: Estimate the variance share properly with a random-effects (beta-binomial or binomial GLMM) decomposition per pathogen-drug group, giving between-year true variance and its CI, and report the share by n stratum. Replace the "16.3% distinguishable" with the share by n quartile and note power. Drop the "essentially all" wording or support it.
New analysis needed: yes.

### R06-06 MODERATE - Absolute 1 pp threshold is inappropriate for the low-prevalence combinations that drive policy
Location: 2.3 (pre-specified 1 pp), 3.1, S7.
Evidence: A 1 pp revision is negligible at 40% resistance but is a 20-100% relative change when %R is 1-5% (carbapenem-resistant K. pneumoniae, E. coli carbapenem, VRE in many countries). The headline-combination analysis (S7) reports only >1 pp and p99 = 0.52 pp, without stratification by prevalence. The ECDC map classes are coarse (<1, 1-<5, ...), so 0.5% map-class change is mechanically low.
Why it matters: A focal point in a country with 2% carbapenem resistance needs relative stability.
Fix: Add revision by baseline %R stratum (<5, 5-<25, >=25) in both absolute and relative terms, and the share of low-%R cells whose map class or 2x relative level changed.
New analysis needed: yes, quick.

### R06-07 MODERATE - Cells with fewer than 10 isolates are excluded, which removes the countries for which the recommendation matters most
Location: 2.3, Limitations.
Evidence: ECDC suppresses %R for n < 10 and the MDC is reported only from published cells. Small countries (Malta, Cyprus, Iceland, Luxembourg, Estonia, Latvia, etc.) have most of the large-MDC cells; the share of suppressed cells and of country-pathogen-drug lines that can never show a detectable annual change is not reported. S3 "reproduced the primary set" only because suppressed cells have no %R.
Fix: Report, per pathogen-drug group, the share of country-years with n < 10 (not published) and with MDC > 10 pp; state how many countries can detect a 5 pp change at all for each headline pair. This is the table a focal point would use.
New analysis needed: yes, counts only.

### R06-08 MODERATE - Cost, feasibility and worked example of adoption are absent
Location: Discussion para 4.
Evidence: The paper says "annual reports could show binomial confidence intervals or minimum detectable changes", but gives no format, no worked example for a named country-pathogen pair, no table of MDC as a function of n and p, and no discussion of who would produce it. A published lookup (MDC by n and %R) would cost an analyst almost nothing and would be the most directly useful product; its absence is a missed deliverable. The MDC is also computed at the observed p, so it varies with the noise it is meant to bound (it is largest at p = 0.5), and it assumes equal n in both years, which is rarely the case.
Fix: Add a supplementary lookup table and a figure with a worked example (e.g., one small and one large country for one headline pair), and give MDC at fixed reference p (such as the group median) or a range. State adoption cost honestly (data already available; computation trivial; risk is misinterpretation).
New analysis needed: no (presentation).

### R06-09 MODERATE - "Reliable" is used for stability only; the conclusion invites misuse
Location: Title, Abstract ("First-release estimates were reliable for the uses examined"), Conclusion.
Evidence: What is measured is change between published versions. Corrections before first release, representativeness, laboratory coverage and testing practice are outside scope (the authors say so in Limitations). A reader will take "reliable" as accuracy. Also "uses examined" are 4-year Cochran-Armitage trends, coarse map classes, and rank order, not any actual national decision rule (e.g. alert thresholds, target attainment, antibiogram/empirical guideline cut-offs such as 10-20%).
Fix: Retitle ("Stability of ... between annual releases"), replace "reliable" by "stable" throughout, and name the decision rules actually examined. Add a threshold-crossing analysis for guideline-relevant cut-offs (e.g. 10%, 20%, 25%) showing how often a cell crossed the line between first and latest release.
New analysis needed: yes, small (threshold crossing).

### R06-10 MODERATE - Forecasting section has little practitioner value as framed and its pandemic confound limits the "persistence wins" conclusion
Location: 3.4; Discussion para 3.
Evidence: Few surveillance units forecast one-year-ahead country %R. The finding "persistence is as good as anything" is useful but is estimated on a test period (2021-2023) dominated by COVID-era sampling and testing disruption. The "sampling floor" of 1.35 pp assumes the true p is known and the forecast error at persistence is 3.0 pp, so more than half of persistence error is unexplained by sampling, which contradicts the "nothing can be predicted" reading in 3.6 ("consistent with the difficulty of improving on persistence").
Fix: Present persistence plus an empirical interval as the practical baseline, quantify how much of its 3.0 pp error is sampling (about 1.35 under the model) vs unexplained (the rest), and temper the causal sentence in 3.6.
New analysis needed: no.

### R06-11 MINOR - Placeholders and traceability that block adoption
Location: Data availability statement ("[REPOSITORY DOI TO BE INSERTED...]"); "Analysis code ... written ... with generative AI".
Evidence: No repository, so neither the withdrawn-cell diff nor the sampling calculator can be reused by a focal point.
Fix: Provide the DOI and a minimal documented R/Excel/Python recipe that, given two release files, outputs withdrawn cells and cells revised by more than a user-set pp; and, given n and p, outputs the Wilson interval and MDC.
New analysis needed: no.

## Does the conclusion change any decision?
Mostly it confirms current practice: use first release now (decision unchanged), treat small annual changes with caution (already common advice), do not buy a complicated forecaster (persistence suffices). The only potentially decision-changing items (withdrawals, low-prevalence relative stability, small-country detectability, 2019 baseline stability, threshold crossings) are either weakly handled or untested. The paper's own estimate that binomial CIs are too narrow undermines its headline recommendation.

## Is a simple baseline nearly as good as everything offered?
Yes, in practice. "Show a Wilson 95% CI next to each %R and diff the new release against the old one for missing cells" delivers essentially all of the usable content: MDC is a transform of the CI width, and the variance-share and forecasting results do not alter any action. The paper must show what the extra machinery adds beyond that baseline (R06-01), or concede it adds little.

## Scores (1-10)
- Novelty: 5 (revision census of EARS-Net is new; the content is a negative/null finding with limited surprise)
- Rigour: 5
- Statistics: 5 (bootstrap by country is sound; variance-share approximation and dispersion handling weak)
- Reproducibility: 5 (code described, repository DOI missing)
- Clarity: 7
- Journal fit (Frontiers in Public Health, Original Research): 6

## Recommendation
Major revision. The core stability finding is probably true but its meaning (re-extraction, withdrawals, low-prevalence cells, 2019 baseline) needs establishing, and the practical recommendations must be corrected for the paper's own overdispersion finding, tied to concrete decisions, and stripped of untested target claims.

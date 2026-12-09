# Review C3R07 (competing researcher: are the conclusions products of analytic choices?)

## Summary of the paper
The authors compare the first-release EARS-Net country-level %R for data years 2014-2024 (archived ECDC Atlas datasets) with the latest (2025) release. They report that 89.6% of 8,894 surviving cells are unchanged and 1.6% moved by more than 1 pp, below their self-set 10% threshold. Revisions are concentrated in two *P. aeruginosa* indicators at the 2019 and 2021 releases. Another 5.3% of first-release cells lost their published %R. Trend, map and ranking classes rarely change. Forecast accuracy is almost unaffected by data version, and H2 is declared inconclusive because test targets were hardly revised. The protocol is self-registered, and AI wrote the protocol, code, reviews and text.

## What I re-ran
I rebuilt the revision table from data/interim/earsnet_vintages.csv.gz with the repository code. I reproduced 8,894 cells, 1.64% above 1 pp, 146 large revisions, the PA concentration (5.5% vs 0.65% elsewhere), and the release-step profile (2019: 74-75 and 2021: 74-75 large changes; 2022: 0; 2023: 8; 2024: 2; 2025: 1). Unit tests (15) pass and check_numbers reports 378 matched numbers. The arithmetic is sound. My concerns are about what the numbers are allowed to mean.

Robustness of the headline to denominator and threshold, from my re-run (share of cells above 1 pp): first %R >= 1: 1.86%; >= 5: 2.16%; data years <= 2018: 2.38%; >= 2019: 1.02%; >= 2021: 0.28%; excluding the two PA indicators: 0.65%. The data-year 2000-2013 sensitivity analysis (SA2, Table 2) gives 3.3% above 1 pp and 2.0% above 2 pp, about double the primary. So the "1.6%" is not a stable quantity: it is a mixture of lag exposure, indicator and archive-era effects. The qualitative message (most cells do not move by more than 1 pp) is robust. The size of the number, and the word "stable", are not.

## Issues

**C3R07-01 | MAJOR | Archive provenance for the oldest first releases is not validated, yet those releases drive the weakest results.**
- Location: Methods 2.2, Results 3.1, Limitations.
- Evidence: the only integrity check is the archived 2018 release against the 2018 report (data years 2015-2018). Releases 2014-2017, which supply the first-release values for data years 2014-2017, were never compared with their own reports. Those are the years where withdrawals-as-changes reach 11.6%, above the 10% threshold. The Methods say 1,201 cells of 2014-2015 differ only at 1e-8 pp, a storage-precision artefact, which suggests those releases passed through a different processing pipeline from later ones. The Atlas gives no publication dates, and the 2024 and 2025 dataset codes carry non-standard suffixes (SDW_007, SDW9). Atlas dataset IDs 353/354 for 2014 suggest the old releases were loaded retrospectively. The paper presents these as "first releases as published" without evidence.
- Why it matters: if the early archives were rebuilt on upload, the study measures Atlas re-processing, not publication revisions, and its 2014-2017 numbers and the "older data years less stable" claim are uninterpretable.
- Fix: validate the 2014, 2016 and 2017 releases against at least one contemporaneous ECDC report each (or state that this is impossible and downgrade the first-release label to "earliest archived version"). Report ECDC's statement on when each dataset was loaded into the Atlas. Rename "first release" accordingly in the title, abstract and definitions.
- New analysis: yes (report cross-check for 2014-2017 releases).

**C3R07-02 | MAJOR | The "stable" headline rests on a denominator choice that excludes the cases that did change in kind, and the pre-specified threshold is crossed under a defensible alternative.**
- Location: Abstract, 3.1, Discussion.
- Evidence: the 1.6% is conditioned on survival (a %R published in both versions). Counting withdrawals gives 6.9% overall and 11.6% for 2014-2017; the largest-deviation-at-any-release version gives 7.2%. Any change at all affects 10.4% of cells (23.9% at 1e-12 tolerance). The pre-registration treated disappearance as an outcome (O3), not as an exclusion, and set a 10% criterion. The title and Conclusions then say "mostly stable", and the Abstract says the "threshold was not reached". For the oldest years, the paper's own bound is reached.
- Why it matters: H1 is decided by an analytic choice (survivor-only denominator, 10 isolate floor, 1 pp absolute margin) that the authors fixed. The reader cannot tell which verdict is primary.
- Fix: state in the Abstract that H1 is not supported for survivors but is supported/crossed for 2014-2017 when withdrawals count, and give both verdicts equal prominence. Remove "mostly stable" from the title or qualify it with "retained estimates". Make the pre-registered O3 outcome the co-primary result.
- New analysis: no (numbers exist).

**C3R07-03 | MAJOR | "Most changes lay within the sampling uncertainty" is a non sequitur and is used as reassurance in the Abstract and Conclusions.**
- Location: Abstract Conclusions, 3.1 (36 of 927 changed beyond the half-width; 31 of 146), Discussion.
- Evidence: the comparison is |change| vs a Wald half-width of the first estimate (scripts/cycle3_analyses.py line 28). Revisions arise from re-uploads, changed isolate sets and recalculation, not independent sampling, so a change smaller than the CI is not "noise". The half-width is mechanically large for small n and p near 50%. Wald gives zero width at p = 0 or 100%, which biases the other way. The dominant revisions are directional (46 of 47 piperacillin-tazobactam changes downward, mean -3.2 pp), that is systematic bias with sampling-size-independent origin. Mean revision is negative and the CI excludes zero.
- Why it matters: it converts a systematic, indicator-specific shift into "within noise" for the reader, and it feeds the Conclusions.
- Fix: delete the sentence from the Abstract Conclusions; in 3.1 retain it only as "changes larger than the half-width occurred in x cells", using Wilson intervals, and add that directionality means within-CI shifts are still bias. Report the revisions as a signed, indicator-wise bias.
- New analysis: minor (Wilson half-width).

**C3R07-04 | MAJOR | H2 is untestable by design, and the pre-specified test is reported with a headline that sounds like a finding.**
- Location: Abstract, 2.6, 3.4, Discussion paragraph 3.
- Evidence: locked test targets 2021-2023 and external 2024-2025 have 4 or fewer releases; per my step table, practically no large revision occurs after the 2021 release (11 of 30,977 steps). The R2-R1 contrasts are between 0.000 and 0.013 pp in a persistence MAE of about 3 pp. The positive control shows the test would only detect revisions several times more frequent than any that occurred. The effective H2 test (2016-2020 targets) was also the tuning set, selected post hoc, and uses unadjusted subgroups.
- Why it matters: H2 was framed as a hypothesis with a design that could not reject it. Reporting "inconclusive" is right, but the one significant Holm contrast (EB shrunk, +0.012 pp, p = 0.021) is ornamental and its sign is opposite to the vintage argument yet is discussed as a finding.
- Fix: say in the Abstract and Methods that H2 was untestable on the locked periods before data were seen (it was knowable from the release-step profile). Drop the +0.012 pp contrast from the text or label it as a practically null effect. A properly powered H2 test requires a rolling-origin design over exposed years with the tuning separated (nested), which should be listed as the next step.
- New analysis: recommended (rolling-origin over 2016-2020 with tuning on a disjoint block).

**C3R07-05 | MAJOR | The pooled share mixes exposure windows and a handful of events, so the headline is a function of the observation window, not a property of EARS-Net.**
- Location: Abstract, 3.1, 3.2, Table 2, Figure 2C.
- Evidence: my per-lag table gives 0.1% above 1 pp at lags 1, 0% at lags 2-3, then 1.0-3.1% at lags 4-11; these reflect the same two PA events at the 2019 and 2021 releases. 96 of 146 large revisions are two PA indicators, which are themselves partly overlapping (the combined-resistance indicator contains the pip-taz component). Under country resampling the CI is 1.1-2.2%; under indicator resampling 0.5-3.3%, and with only 31 overlapping indicator clusters that bootstrap is lumpy. The 11 of 30,977 post-2021 steps have the bound "ignoring clustering".
- Why it matters: the 1.6% is not transferable to future releases, and an equally valid description is "two indicators were rewritten, otherwise essentially nothing changed". The recent steps include 8 changes in the 2023 step and 2 in 2024 that are not examined, so "no event since 2021" is under-evidenced.
- Fix: lead with the step-wise hazard (per-release rate) and indicator-level table, not the pooled share. Identify the 2023 (8) and 2024 (2) changes. Give a PA-excluded primary alongside the all-indicator number in the Abstract. Remove claims about "older data years less stable" except as a lag-exposure statement.
- New analysis: small (describe the 2023 step).

**C3R07-06 | MODERATE | "Lost percentage" (5.3%) is inflated by relabelling and a retroactive threshold, and the three withdrawal bounds are not reconciled.**
- Location: 3.1, Discussion.
- Evidence: 210 of the 498 are S. pneumoniae penicillin cells whose R counts remain published (I recomputed %R from latest counts for all 221 and only 4 move by more than 1 pp). A further 166 are 10-19 isolate cells removed by a threshold of 20 that was applied retroactively. Yet the Abstract says "498 ... lost their published percentage, ... counting these as changes gave 6.9%". The text also gives 7.2% and 3.4% for other bounds. Three numbers (3.4, 6.9, 7.2) are offered for one concept.
- Why it matters: readers can choose any, and the abstract picks the one that supports "revisions at older years reach 11.6%".
- Fix: pick one primary withdrawal-inclusive definition (cells without recomputable %R, 129 plus the 11 changed, about 3.4%) and report others as bounds in a single table. Do not call retroactive threshold application a "revision".
- New analysis: no.

**C3R07-07 | MODERATE | The 1 pp absolute margin and the 10% criterion are arbitrary and the analysis does not show how conclusions move with them across the ranges users care about.**
- Location: 2.1, 2.4, 3.1.
- Evidence: 12.5% of cells have first %R < 1 and cannot move by 1 pp. Restricting to first %R >= 5 gives 2.16%; relative revisions above 10% of the first value occur in 1.2% (my re-run of first %R >= 5 agrees). Alternative margins are listed in a cut-off sentence, but no figure or table shows the full curve of share vs margin by stratum.
- Why it matters: a competing researcher with a 0.5 pp margin gets 2.8%; with 0.25 pp 4.4%; with any-difference 10%, which is the pre-specified-in-spirit line. The verdict "not reached" holds only for margins of 0.5 pp or more.
- Fix: add a supplementary curve (share vs margin, 0 to 5 pp, overall and ex-PA, with %R-stratified denominators) and state the smallest margin at which H1's 10% is crossed (any difference). Say the thresholds are conventions, not evidence-based margins (already partly said).
- New analysis: small (existing data).

**C3R07-08 | MODERATE | Forecast evaluation choices (unweighted pp MAE, pooled series, unequal tuning, persistence with a continuity correction) were not varied, so "no model beat persistence" has little support beyond these choices.**
- Location: 2.6, 3.4, Table S6.
- Evidence: MAE is unweighted in pp across cells of n >= 10, so noise from small-n cells dominates (persistence MAE 3.0 pp vs sampling floor in Supplementary Text S1). Tuning budgets range 1-12 vs a pre-specified identical grid up to 20 (D13). Gradient boosting lacks country encodings (D11). Persistence is not raw last value (D14). The claim "8 of 12 comparisons significantly less accurate after Holm" is described as pre-specified, but the pre-registration (section 7) says the only hypothesis-test family is R2 vs R1.
- Why it matters: it is presented as a finding consistent with Jeffrey et al. and suggests persistence is hard to beat, when the design makes the models weaker by protocol drift.
- Fix: label the model-versus-persistence tests as post hoc; add isolate-weighted MAE and a logit-scale or stratified-by-%R error; equalise tuning or delete the model-ranking claim.
- New analysis: moderate.

**C3R07-09 | MODERATE | Trend, map and ranking agreement are near-trivial and the paper partly concedes this, but they still headline the Abstract conclusion and H1's second arm.**
- Location: Abstract, 3.3, Table 4.
- Evidence: 5,778 of 6,578 windows have identical counts so cannot change class; kappa 0.987 and rank rho median 1.000 are produced by pooling mostly unchanged series. Windows requiring n >= 10 in all four years in both versions exclude withdrawn series. The generic Cochran-Armitage emulation ignores overdispersion and ECDC's own procedure.
- Why it matters: the second arm of H1 (10% of trend classifications) is evaluated on a procedure that is not ECDC's, so "trend classes rarely changed" does not speak to ECDC's published trend statements.
- Fix: restrict the headline to the 800 windows with changed counts (5.1%), or remove "trend classes ... rarely changed" from the Abstract; state that ECDC's published trend statements were not examined.
- New analysis: no.

**C3R07-10 | MODERATE | Second-system "replication" and external validity are over-read.**
- Location: Table 4, Discussion.
- Evidence: FWD-AMR covers 2019 and 2020 data years over one or two release steps; the EARS-Net comparator for one step is 0.8%. 35 of 735 first-release cells were withdrawn, and all 10 large historical revisions were in one Salmonella indicator.
- Why it matters: the match of 0.6% vs 0.8% is a comparison of two short-lag statistics, which the paper itself says is not a replication.
- Fix: remove FWD-AMR from the Abstract-level argument and from "replication" wording in Table 4 caption; call it a "consistency check".
- New analysis: no.

**C3R07-11 | MINOR | Overlapping indicators are counted as independent cells.**
- Location: Table 1, 2.3.
- Evidence: "combined resistance" indicators share isolates with their components; 49 + 47 large revisions are partly the same isolates.
- Fix: report the primary number with combined indicators removed.
- New analysis: trivial.

**C3R07-12 | MINOR | RQ2 (correlates of revision) is left unanswered after the pre-specified model proved unstable, and Supplementary Table S3 shows the log-n OR flips from 0.76 to 1.11 between the two fits.**
- Fix: remove RQ2 from the stated aims or state it as not answered.
- New analysis: no.

**C3R07-13 | MINOR | Self-registration plus AI-generated hypotheses, thresholds and reviews: disclosure is adequate, but the "pre-specified" labels in the Abstract and Methods should note that thresholds were AI-proposed and unbenchmarked in the Abstract itself, not only in Limitations. The repository DOI, funding, CRediT and COI sections remain placeholders.**
- Fix: complete before submission.
- New analysis: no.

## Why I raise 5 MAJOR and 5 MODERATE items
There is no fatal flaw: the figures reproduce and the code is clean. The problems are interpretive. The headline depends on denominator, withdrawal, threshold and lag-exposure choices that the paper partly discloses but does not carry into the Abstract and title, and H2 was untestable by design.

## Scores (1-10)
- Novelty: 6
- Rigour: 5
- Statistics: 5
- Reproducibility: 8
- Clarity: 6
- Journal fit: 6

## Recommendation
Major revision. If C3R07-01 (provenance of the 2014-2017 releases) cannot be resolved, I would not support publication of the "older years were less stable" claim.

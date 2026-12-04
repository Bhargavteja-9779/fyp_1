# Review C3R11 (final rejector)

## Summary of the paper
The authors compare every first-release country-level EARS-Net percentage resistant (data years 2014-2024, ECDC Surveillance Atlas archives) with the same cell in the latest (2025) release. They report that 89.6% of 8,894 retained cells are unchanged, 1.6% moved by more than 1 pp (below their self-set 10% threshold), 5.3% of first-release cells have no published percentage later, and that large revisions cluster at the 2019 and 2021 releases in two P. aeruginosa indicators. Trend, map-class and ranking assessments rarely change, and a seven-model forecasting comparison on first-release versus revised data is declared inconclusive because the locked test targets were barely revised. Most of the informative findings are post hoc, and the protocol, hypotheses, thresholds, code, internal reviews and text were produced by an AI assistant and self-registered.

## Verification performed
I recomputed the primary quantities from data/interim/earsnet_vintages.csv.gz with the repository code (8,894 cells; 89.6% unchanged at 1e-6, 76.1% at 1e-12; 146 cells >1 pp; 100 downward and 46 upward; 2021-2024 cells 0.28% >1 pp; regional and country concentration; Table S4 totals of 30,977 and 11). They reproduce. I found no arithmetic error in the main numbers. The remaining problems are therefore about validity, inference and framing, not computation.

## Fatal-reason test
I tried to establish a single FATAL flaw. The candidate was that the "first release" proxy (Atlas archives retrieved in 2026) is unvalidated, so the estimand may not be what users saw. The paper discloses this and the numbers are internally consistent, so this is not strictly fatal, and I downgrade it to MAJOR. The strongest honest rejection argument is the combination of C3R11-01 to -03: the headline "mostly stable" and the "H1 not supported" verdict rest on (a) an unvalidated vintage proxy, (b) thresholds and denominators under which the null was close to guaranteed, and (c) a "noise" benchmark that does not apply to revisions. Together with a forecasting arm that could not test its hypothesis, this leaves a thin, largely post hoc contribution. Recommendation: reject in current form.

## Issues

**C3R11-01 | MAJOR (would be FATAL if validation fails) | Methods 2.2, Limitations | Archived Atlas releases are not shown to be the vintages users saw.**
Evidence: the paper reports silent replacement of archived versions (2015: 39 cells, 2017: 2, 2018: 382), a storage-precision artefact in the 2014-2015 archives (1,201 cells differing by up to 1e-8, so these archives were produced differently from later ones), and a 20-isolate threshold applied retroactively to all years in later archives. No archived first-release value is checked against the printed ECDC annual or surveillance reports (SAR2018, AER2019, etc.), although literature/ecdc_documentation_check.md shows the authors hold these PDFs.
Why it matters: every result is a difference between an archive "first" value and a "latest" value. If archives were rebuilt after publication, the revision rate is understated or mis-timed, and the story of "release-wide events" could be Atlas-ingestion events.
Fix: compare a random sample of country-indicator values (at least the 8 headline indicators, all countries, data years 2014-2019) between the archived first release and the printed report tables; report concordance. If discordant, redefine "first release".
New analysis: yes (manual or scripted extraction from reports).

**C3R11-02 | MAJOR | Abstract Conclusions, Results 3.1, Table 4, Text S1 | The minimum-detectable-change benchmark is a category error and drives an unhedged abstract conclusion.**
Evidence: "almost all changes were smaller than the year-on-year change the data can reliably detect" (3 of 146 exceed the cell's MDC). The MDC is the difference between two independent annual samples detectable at 80% power. A revision compares two versions of the same year's estimate, largely from the same isolates, so it is not sampling noise. Median MDC is 5.4 pp (8.3 pp with overdispersion), so nearly any revision passes, and the benchmark uses 80% power. The body text concedes it is "only a yardstick of scale" but the abstract does not.
Why it matters: it makes systematic revisions (100 of 146 are downward, mean -3.2 pp for piperacillin-tazobactam in 2019) read as harmless.
Fix: delete the claim from the abstract and conclusion. If kept, compare revisions with the actual year-on-year trend slopes users interpret (e.g. share of revisions exceeding the series' median absolute annual change).
New analysis: small.

**C3R11-03 | MAJOR | Methods 2.1/2.4/2.5, Results 3.1/3.3 | The pre-specified H1 criteria are close to unreachable by construction, so "not supported" is weakly informative.**
Evidence: the 10% and 1 pp thresholds were set by the authors without benchmark. 12.5% of cells have first-release %R below 1% and 5.7% are exactly 0, where a >1 pp change is nearly impossible. The trend criterion (10% of all assessments) is applied to 6,578 assessments of which only 2,101 (32%) show a trend in either version, so 10% requires about a third of trend-bearing assessments to flip; kappa 0.987 is acknowledged to be high "by construction". 2021-2024 cells (36% of the sample) had at most four releases and 0.28% moved by >1 pp. Pooling exposed and unexposed cells dilutes the result. The exposed stratum (2014-2017) exceeds the 10% threshold (11.6%) once withdrawals are counted.
Why it matters: the title's positive claim ("mostly stable") is a statement about an arbitrary bar and a pooled mix, and flips by stratum and by whether withdrawal counts as a change. The abstract reports 0.6% trend change without the 2.0% and 5.1% conditional figures.
Fix: make the stratified, exposure-matched estimate (cells with at least 5 later releases, %R at least 5%) the headline. Justify thresholds against a user-relevant tolerance. Report trend change among trend-bearing assessments in the abstract. Soften the title.
New analysis: re-presentation only.

**C3R11-04 | MAJOR | Results 3.4, Discussion para 3, Methods 2.6 | The forecasting arm (H2) tests nothing, and the Discussion overstates it.**
Evidence: the paper states H2 is "inconclusive". Targets for 2025 are identical in R1 and R2 by construction (first release equals latest), and the 2021-2024 targets had 0-0.3% large revisions. The positive control shows power only for revisions 4-20 times more frequent or larger than observed. Yet the Discussion opens its forecasting paragraph with "shows that ... forecast evaluations are hardly affected by data version". The "exposed" analysis uses tuning targets and uncorrected subgroups (piperacillin-tazobactam p-interval -0.41 to -0.004). The side finding "8 of 12 comparisons significantly less accurate than persistence" is off-question, with unequal tuning (1 to 12 configurations, D13), seven models and D10-D12 departures from the protocol.
Why it matters: the paper carries a seven-model tournament, three regimes and a simulation for a null that was predictable from the data, inflating length and distracting from the revision question.
Fix: either move forecasting to a supplement as a feasibility note and remove it from the abstract and hypotheses, or redesign with test targets drawn from exposed years chosen before tuning. Rewrite the Discussion sentence to match "inconclusive".
New analysis: optional.

**C3R11-05 | MAJOR | Abstract, Results 3.2, Discussion, Conclusion | The informative findings are post hoc, and the final sentence contradicts the paper's own tables.**
Evidence: the P. aeruginosa concentration, the 2019/2021 events and the 11.6% figure are all post hoc, identified after the primary results from data already seen; the pre-specified correlates model failed (Table S3: log-isolates OR 0.76 (0.74-0.79) in a VB fit versus 1.11 (0.89-1.40) in the frequentist fit, i.e. unstable and overconfident), so RQ2 is unanswered. The final sentence says large revisions were concentrated "in data years before 2018", but the periods are 2.6% (2014-2017) versus 2.2% (2018-2020) with overlapping intervals, and per-year values are 2.4% for 2019 and 2.6% for 2020 (my recomputation). The real divide is 2021 onward.
Fix: correct the sentence ("data years up to 2020"). State in the abstract that all breakdowns are exploratory. Drop the Bayesian model table or report it only as failed.
New analysis: no.

**C3R11-06 | MODERATE | Table 2, Table 3, Fig 2B | Confidence intervals understate uncertainty yet remain the displayed ones.**
Evidence: country-resampling intervals are more than twice as narrow as indicator resampling (0.4-3.3 versus 1.1-2.2). Table 2, Table 3 and the secondary rows all use country resampling; Fig 2B uses Wilson intervals that treat cells as independent, as the legend admits.
Fix: use indicator-by-country resampling (or release-event clustering) throughout, drop Fig 2B intervals or replace them. Note that 29 of 8,894 cells have a changed N but unchanged %R and 86 have a changed %R with unchanged N, a distinction that bears on mechanism.
New analysis: re-run of existing code.

**C3R11-07 | MODERATE | Results 3.2, Discussion | Mechanism claims remain speculative, with a contradiction in the data.**
Evidence: the piperacillin-tazobactam change is attributed to EUCAST 2019 but "equally" to re-uploads, and ECDC documentation is silent. Across all retained cells, 86 revised cells have no change in tested isolates, which is incompatible with re-upload or late-reporting explanations and points to reinterpretation. The combined-resistance rule change is documented in the report on 2020 data while the revision appears at the 2021 release; the reason is not examined.
Fix: tabulate the revised cells by whether N changed and by country (the national laboratory breakpoint adoption timing), keep causal language out of the abstract.
New analysis: descriptive.

**C3R11-08 | MODERATE | Discussion paragraph 2 | Non-commensurable comparison with GLOBOCAN.**
"Much smaller than those reported between GLOBOCAN releases" compares an absolute 1 pp margin on proportions with relative changes of modelled cancer estimates. Use the paper's relative margin (1.7% above 10% relative) in a like-for-like statement or delete.

**C3R11-09 | MODERATE | Methods 2.1, Generative AI statement, Data availability | Provenance and accountability are incomplete for submission.**
Hypotheses, thresholds, protocol, code, internal reviews, literature checks and drafting were all AI-produced. The registration is self-held, with no external time-stamp. The feasibility count code was not kept, and D6/D7 timing cannot be verified. The AI statement leaves the model and version blank, and the author, funding, competing-interest and repository DOI statements, plus the data-licence and ethics confirmations, are placeholders. The disclosure is honest but not yet adequate for a journal submission.
Fix: complete all statements, deposit code with a DOI, state the model and version, and have named humans own the choices of thresholds and interpretation.

**C3R11-10 | MODERATE | Results 3.1, Table 1 | Withdrawn and late-appearing cells are outside the primary estimand.**
The primary analysis excludes 498 withdrawn cells (5.3%) and 58 cells present only later; the pre-registered O3 treated disappearance as an outcome. Isolate-level late reporting, the classic revision mechanism, is therefore largely invisible. Fix: report the cell-flow in the main Results as a figure, and use the composite (revised or withdrawn) as a co-primary estimate.

**C3R11-11 | MINOR | Fig 1, abstract numbers | Presentation.**
Fig 1's arrows are ambiguous (the arrow to the locked test appears to leave only the forecasting box, while its label covers both periods). Test-set n is 2,482 in Table S6 and 2,478 in the positive control and text without explanation. The stated word count (4,274) differs from my count (about 4,360 including headings). The FWD-AMR check spans one or two release steps over only releases 2019-2021 and should not be called "replication" in Table 4 (its caption does). Abstract Methods line is very long; the Results paragraph 3.1 is a wall of numbers, and a table of the main estimates would help.

**C3R11-12 | MINOR | Introduction/Discussion | Value added.**
ECDC itself states that the latest report supersedes previous ones (refs 34, 36), so the practical advice ("take all years from the latest release") is not new. The paper should say what decision or analysis would have changed had users known these results (e.g. re-analysis of one published AMR trend paper with first-release versus latest data).

## Scores (1-10)
Novelty 5; Rigour 4; Statistics 4; Reproducibility 7 (code and data present; DOI missing, archive provenance unverified); Clarity 5; Journal fit 6.

## Recommendation
Reject in current form (the case is for reject and resubmit after validating first-release provenance, re-framing the headline on exposure-matched estimates, and removing or redesigning the forecasting arm). Number of MAJOR+MODERATE issues: 10.

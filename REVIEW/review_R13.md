# Review R13 (busy reader)

Scope of first pass: title, abstract, figures and legends, table captions, last paragraph of the Introduction. Then Results and Discussion.

## 1. Busy-reader impression (before reading Results/Discussion)
- Paper audits EARS-Net (ECDC Atlas) archived releases 2014-2025 and asks whether published country-level %R changes later. Pre-registered protocol, with some analyses added post hoc.
- Headline: most estimates are stable. 89.6% unchanged, 1.6% (1.1-2.2) changed >1 pp; 5.3% of first-release cells disappeared (threshold, discontinued groups, S. pneumoniae).
- Revisions are concentrated: two P. aeruginosa indicators (about 25% of cells revised >1 pp for 2014-2020), 77% of large revisions at the 2019 and 2021 releases; almost none since 2021 (Fig 2).
- Real-time trend classes are rarely changed (2.0% among assessments with a trend; Fig 4 shows near-diagonal matrix).
- Forecasting: seven models, data version (real-time vs revised) changes MAE by at most 0.013 pp; MAE is about 3 pp (Fig 3); no model reliably beats persistence.
- Sampling variation explains about a third to a half of year-on-year variance; median minimum detectable change 5.4 pp (Fig 5A, up to about 18 pp for small cells).
- Conclusion: use latest release, check P. aeruginosa and pre-2021 data, report revision histories and uncertainty.
- Tables: none visible in the manuscript file; I could not read any table caption (see R13-01).

## 2. Comparison with Results/Discussion
The core contribution matches: a revision audit, with the forecasting-version and sampling-variation analyses as secondary parts. No mismatch about the main contribution beyond the points below.

Differences:
- Abstract and Fig 3 and Fig 5B suggest a forecasting paper with a "no model beats persistence" message. Results are stronger and different: 8 of 12 model-period comparisons were significantly WORSE than persistence after Holm adjustment, 0 better. The abstract reports only the best model (-0.03 pp, CI -0.14 to 0.08) and underclaims.
- Abstract gives trend instability as 2.0% (conditional on a trend in either version); the overall rate is 0.6% (kappa 0.987). A busy reader sees only the less flattering conditional figure, and the denominator is not defined in the abstract. Fig 4 legend gives n=6,578 but not the 2,101 denominator.
- Abstract says "1.6% changed by >1 pp" without the withdrawal-inclusive worst case of 6.9% (Results 3.1). "Stable" rests on a denominator that excludes cells that disappeared; abstract and Discussion present the 5.3% as "administrative", though the Results say S. pneumoniae penicillin (210 cells) was a change of published measure, so a continuous series was lost.
- Fig 2C legend and Discussion say "since 2021 revisions have been rare", yet legend notes that recent years have had less time to be revised; the Discussion does not carry that caveat, so stability since 2021 is partly an artefact of exposure time.
- Fig 5A caption uses data year 2025, outside the primary data-year range 2014-2024 stated everywhere else. Fig 1 includes FWD-AMR 2019-2021 though the abstract does not mention the replication stream.
- Fig 5B shows the EB-shrunk trend (locked test) interval excluding zero; the abstract's "at most 0.013 pp" is consistent but the abstract does not mention the one Holm-significant contrast.
- Discussion: "Sampling variation matters more than revision" is a comparative claim not tested directly (different metrics: pp MDC vs % cells revised).
- Discussion states "several commonly used models were less accurate than persistence", whereas the abstract says only "no model was more accurate". Same issue as above.
- Hypotheses H1/H2 appear in Results ("H1 not supported", "H2 not supported") but are never stated in the abstract, the Introduction's last paragraph or any legend. Confusing for a reader who skipped Methods.
- Introduction last paragraph says "four pre-registered questions" including ranking; the ranking result appears only as a one-clause statistic (1.6% top-five change) in the trend section, not in abstract or figures.
- Forecast accuracy is described as MAE of about 3 pp against a sampling floor of about 1.35 pp (Results only); this context for Fig 3 is absent from its legend.

## 3. Issues
| ID | Severity | Issue | Fix |
|---|---|---|---|
| R13-01 | MAJOR | No tables (or table captions) in manuscript_filled.md although Tables 1-5 are cited throughout; a reader cannot verify main numbers (cell flow, revision distribution, per-indicator revisions). | Insert tables with self-contained captions into the build, or confirm the build pipeline includes them. |
| R13-02 | MAJOR | Abstract underclaims the forecasting finding: omits that 8/12 comparisons were worse than persistence and 0 better; mismatches the Discussion's "several models less accurate than persistence". | Add "and 8 of 12 model-period comparisons were less accurate than persistence after Holm adjustment" to the abstract. |
| R13-03 | MAJOR | Headline stability numbers use different denominators (1.6% of cells present in both; 0.6% vs 2.0% for trend; 6.9% worst case with withdrawals) and the abstract gives the trend figure without its denominator, risking misreading of "stable". | State in the abstract both 0.6% (all assessments) and 2.0% (those with a trend), and the withdrawal-inclusive range 1.7-6.9%. |
| R13-04 | MINOR | H1/H2 and "four pre-registered questions" are not defined for a reader skipping Methods. | State H1/H2 in the last Introduction paragraph or drop the labels from Results. |
| R13-05 | MINOR | "Rare since 2021" confounded with exposure time (acknowledged only in Fig 2C legend). | Add the caveat to the abstract and Discussion. |
| R13-06 | MINOR | Fig 5A uses data year 2025 while other analyses use 2014-2024; not signposted in abstract. | State the 2025 basis for MDC in the abstract and Methods summary. |
| R13-07 | MINOR | Fig 3 legend gives no reference scale (sampling floor about 1.35 pp; persistence as benchmark); Fig 4 legend lacks the 2,101 denominator; Fig 5B margin label "+/-0.1 pp" is not explained in the legend. | Expand legends. |
| R13-08 | MINOR | Comparative claim "sampling variation matters more than revision" is untested (different metrics). | Soften or add a common-metric comparison. |
| R13-09 | MINOR | S. pneumoniae withdrawals (210 cells) described as "administrative"; it is a loss of a %R series, which matters to users. | Report separately in the abstract/Discussion. |
| R13-10 | MINOR | Rankings were one of the pre-registered decision types but are not shown in any figure or the abstract. | Add one sentence to abstract. |

## 4. Scores (1-10)
Novelty 6, Rigour 7, Statistics 7, Reproducibility 7, Clarity 6, Journal fit 7.

## 5. Recommendation
Minor-to-major revision. The central claim is supported and the paper is honest, but the abstract under-reports the forecasting result and mixes denominators, and tables are missing from the reviewed build.

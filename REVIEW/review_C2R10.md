# Review C2R10 (Associate Editor, Frontiers in Public Health)

## Summary
The paper compares first-release EARS-Net country-level %R estimates (data years 2014-2024) with the latest ECDC release (data to 2025). Of 9,392 first-release cells, 5.3% were withdrawn. Of the 8,894 retained cells, 89.6% were unchanged and 1.6% changed by more than 1 pp, so the self-set 10% threshold (H1) was not reached. Large revisions cluster in older data years, in the 2019 and 2021 releases and in two P. aeruginosa indicators (piperacillin-tazobactam and combined resistance). Trend, map and ranking classes rarely changed. Forecast accuracy (H2) was almost unaffected by data version on the locked periods, which were scarcely exposed to revisions, and the paper reports a small exploratory effect for piperacillin-tazobactam. Internal consistency is good: I checked the abstract, body, Tables 1-4, Table S4/S6 and results/manuscript_values.json and found no numerical mismatches (498 = 113+210+166+9; 369+129 = 498; 56+57 of 146 = 77%; 30,977 = sum of the Table S4 denominators after 2021; 8 of 12 worse-than-persistence verified from unadjusted CIs in Table S6; abstract is 338 words). The problems below are about inference, design and framing, not arithmetic. Verdict: not yet likely to survive external review without a major revision.

## Issues

**C2R10-01 | MAJOR | Abstract/Results 3.1, Methods 2.7**
Evidence: The headline "1.6% (95% CI 1.1 to 2.2%)" uses country resampling. The manuscript itself says revisions are release-wide events on whole indicators, and the indicator-resampled interval is 0.5 to 3.3% (joint 0.4 to 3.3%). Without the two P. aeruginosa indicators the estimate is 0.6%. The abstract gives only the narrow interval, and Discussion says the narrow intervals "understate uncertainty".
Why it matters: The effective sample size is closer to the number of indicator-release events (tens) than to 8,894 cells. Reviewers will call the abstract precision spurious.
Fix: Give the indicator-level or joint interval as the primary interval in the abstract, Table 2 and Section 3.1, and state the number of effective clusters. New analysis: no (already computed).

**C2R10-02 | MAJOR | Abstract, Section 3.1, H1 verdict**
Evidence: The primary estimand drops the 498 withdrawn cells (5.3%), 129 of which have no published counts at all. Including them, the largest-deviation analysis gives 7.2% (3.4% counts-based). For 2014-2017, 11.6% (95% CI 9.2 to 14.7%) exceeds the 10% threshold. Yet "H1 not supported" and "mostly stable" are the headline.
Why it matters: This is survivorship framing. Whether a series disappears or is replaced by a different measure matters more to a user than a 1.1 pp edit, and the verdict depends on an analyst choice made without a benchmark.
Fix: Make the composite "changed or no longer published as %R" a co-primary outcome in the abstract. State that H1 is met under that definition for data years 2014-2017. Moderate the title and conclusion ("stable where still published"). New analysis: no.

**C2R10-03 | MAJOR | H2 / Section 2.6, 3.4, abstract, Table S6**
Evidence: The protocol defines H2 as evaluating against final versus real-time data. Its regimes are R1 (real-time), R2 (train and score on latest) and R3 (train real-time, score on latest). The manuscript's headline contrast is R2 minus R1, and R3 appears only as an undefined column in Table S6. The pre-specified periods were barely revised (differences at most 0.013 pp), so the test could not reject H2. Even so, the text says "H2 was not supported". The only non-null finding, -0.20 pp (95% CI -0.41 to -0.004) for piperacillin-tazobactam, is post hoc and was picked because that indicator is known to be revised. It uses targets also used for tuning, shows no multiplicity control, has a lower bound of -0.004, and is placed in the abstract. The equivalence margin was dropped after the results (deviation D22).
Why it matters: This is outcome-dependent subgroup selection presented in the abstract, and a test that was underpowered by design is read as evidence of no effect. The "vintage" interpretation in the Discussion rests on a 6% MAE change with a CI touching zero.
Fix: Report R3 minus R1 (the literal H2 contrast) in the main text and define R3. Replace "not supported" with "inconclusive: periods not exposed". Remove the subgroup estimate from the abstract, or label it exploratory with its multiplicity. Add an exposed-period analysis on non-tuning data if possible. New analysis: yes (R3 summaries already exist).

**C2R10-04 | MAJOR | Section 3.2, Discussion mechanism paragraph, practical advice**
Evidence: The piperacillin-tazobactam revision is tied to EUCAST breakpoints and the 2019 requirement, but the authors "found no ECDC statement". The number of tested isolates changed in 57 cells at the 2019 release. A pure breakpoint reclassification does not change the denominator. The results file records a high share of large changes with changed N (big_nchg_pct 88, pip_nchg_pct 79). The Methods say ECDC counts only R as resistant, so the I-category explanation is not demonstrated. For combined resistance, "earlier years were recalculated" is admitted to be an inference.
Why it matters: The Discussion and the advice "do not combine releases before and after 2021" read as mechanism-based, but the data point to re-uploads or inclusion changes at least as plausibly.
Fix: Cross-tabulate direction and size of the %R change against the change in N for piperacillin-tazobactam cells and compare resistant counts and tested counts separately. Ask ECDC directly, or state plainly that the cause is unknown and soften the EUCAST link. Cite the N-change evidence in the Discussion. New analysis: yes (small, aggregate-level).

**C2R10-05 | MODERATE | Abstract, Section 3.2/3.3, Table 4**
Evidence: Revisions of at most 1 pp are compared with a median minimum detectable year-on-year change of 5.4 pp (IQR 2.6 to 10.8), and only 16.3% of year-on-year changes are distinguishable from noise. The 1 pp and 10% margins have no external anchor. The trend, map and ranking stability results (kappa 0.987, rho at least 0.96) follow almost mechanically from 89.6% of cells being identical, and the authors concede that "kappa is high partly by construction".
Why it matters: Without a benchmark, "stable" has no calibrated meaning, and the secondary analyses add little independent evidence.
Fix: Express revisions relative to sampling SE or MDC for each cell, for example the share of revisions exceeding the cell's own sampling uncertainty. Compare the trend reclassification rate with the rate expected from adding one year or from binomial noise alone. Drop or demote the kappa framing. New analysis: yes.

**C2R10-06 | MODERATE | Whole paper, Methods 2.1, Table S1**
Evidence: The central findings (P. aeruginosa, release 2019/2021, period split, indicators, withdrawal causes) are all post hoc, arising after the primary results and after AI-simulated reviews (about 22 deviations, D1-D22). The protocol is self-registered, and D6 admits the timing "cannot be independently verified". The pre-registration timestamp (1 Dec 2026) coincides with data retrieval, and the "locked" test period consisted of public data already downloaded. Table 3 ranks 29 indicators and highlights the top few without multiplicity.
Why it matters: Readers cannot tell confirmatory from exploratory, and the lock is nominal rather than enforced.
Fix: Add an explicit "pre-specified versus post hoc" marker in the abstract Results (partly there), move post hoc findings to a labelled exploratory subsection, describe the lock honestly, and give the Table 3 selection rule. New analysis: no.

**C2R10-07 | MODERATE | Abstract clarity**
Evidence: "at releases up to 2021 (11 large changes in 30,977 later estimate-release steps)" is uninterpretable without Table S4. Denominators change throughout (9,392, 8,894, 9,306, 30,977, 6,578, 2,101, 800, 3,608, 8,481). Cell-steps are repeated measures of the same cells, so 11 of 30,977 is not a proportion of independent units.
Why it matters: Frontiers readers will take away a misleading per-step rate.
Fix: Rewrite the abstract with one denominator logic, for example "after the 2021 release, 11 of 8,137 cells had a further change" or the number of cells affected. Add a denominator key table. New analysis: no.

**C2R10-08 | MODERATE | Introduction, Supplementary Table S2, Limitations**
Evidence: The central novelty claim ("no published quantification") rests on searches whose screening counts "were not recorded". The scope is a single system (EARS-Net), the policy implication is that users should use one current release, which is nearly self-evident, and no user decision is shown to change.
Why it matters: Novelty and public-health relevance (a Frontiers criterion) are thin, and the prior-art claim is not auditable.
Fix: Soften to "to our knowledge", rerun and log the searches with counts, and add a worked example where a user conclusion (a national trend or an EU-target baseline, of which only 2 of 86 changed) would differ between releases. New analysis: modest.

**C2R10-09 | MODERATE | Submission readiness, Generative AI statement, Data availability**
Evidence: The repository DOI, CRediT, funding, COI and the AI model/version are placeholders, the ethics statement says "[Authors to confirm]", and no author names appear. AI was used for journal selection, scoring against published papers, writing code, simulating the reviews and drafting. The code archive is not citable, so external reviewers cannot verify the number-filling pipeline.
Why it matters: The manuscript cannot be assessed or screened for compliance as it stands, and Frontiers needs accountable human authors.
Fix: Complete all placeholders, deposit code and derived data with a DOI before submission, and name the model version. New analysis: no.

**C2R10-10 | MINOR | References**
Evidence: Ref 36 (R forecast package) is cited for ARIMA but the analysis used Python statsmodels. Ref 30 (a S. aureus bloodstream infection trend paper) supports "EARS-Net trend analyses" and laboratory coverage. Ref 49 (an Eastern Mediterranean GLASS assessment) supports a global GLASS claim. Many 2026 items (11, 12, 26, 51) are new.
Fix: Cite statsmodels and verify that each reference supports its sentence.

**C2R10-11 | MINOR | Tables / Section 2.7, 3.4**
Evidence: Table S6 shows R3 without definition in the main text. Table S6's "model minus persistence" column has unadjusted CIs, while the text claims significance "after Holm adjustment" with no adjusted p values shown. Section 2.7 says "no p-values are reported for post hoc breakdowns" but a Holm p appears for the forecast contrast. SA3 is vacuous. Table 3 gives CIs only for the first period. Body word count is about 3,765 by my count against the stated 3,678 (the difference may be headings).
Fix: Define R3, add Holm-adjusted p values, correct the word count, and remove the vacuous SA3 from the pre-specified list.

## Three things real reviewers will demand
1. A defensible uncertainty and framing for "stable": indicator-level intervals in the headline, withdrawals included as outcomes, and revisions benchmarked against sampling noise (01, 02, 05).
2. Evidence for, or abandonment of, the breakpoint explanation for the piperacillin-tazobactam change, given that N changed (04).
3. A properly specified and honestly worded H2 test (R3 versus R1, "inconclusive", no abstract subgroup claim), plus clear separation of pre-specified and post hoc results (03, 06).

## Scores (1-10)
Novelty 4; rigour 5; statistics 5; reproducibility 6 (code and numbers pipeline good, but the DOI is a placeholder); clarity 5; journal fit 6.

## Recommendation
Major revision. The numbers are internally consistent, but the inferential claims and framing would not survive external review as written.

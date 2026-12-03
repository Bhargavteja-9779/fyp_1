# Review C1R12 (integrity, ethics, biosafety audit)
Audit rule from the coordinator: any finding is FATAL. Each finding below also carries a practical weight (how hard it is to fix) so the author can triage.

## Summary
The paper compares first-release EARS-Net country-level %R estimates (data years 2014-2024) with the latest 2025 release. It reports that most estimates are stable, that large revisions cluster in two P. aeruginosa indicators at the 2019 and 2021 releases, that trend, map and ranking assessments are stable, that forecast evaluation is insensitive to data version, and that sampling noise limits annual comparisons. Core numbers, the test-access log and the protocol timing hold up. The gaps are in the audit trail (Table S1), disclosure (AI use, data licence, feasibility probe) and wording about the "locked" test set.

## Item results
| Item | Result |
|---|---|
| Test-set accesses vs claims | PASS with a wording FINDING (C1R12-04). `results/test_access_log.csv` has 2 rows (test 03:12:07, external 04:09:22, 2 Dec). The 96 release run folders carry env.json times of 03:12 to 04:47 and commits 26227ac, 206925d and 8457e68. The forecasting code was unchanged after the release; the later `src` edits were the bootstrap `return_samples` option (29b7a18) and the loader change (D18, ae61352, disclosed). |
| Protocol and amendment timing vs commits | PASS. Prereg 36d91d1 (1 Dec 16:58) precedes the analysis code b615c47 (17:03). Amendment v2 is in 8cf69dc (2 Dec 08:21), results in aaf3204 (08:25). D5 and D6 are dated and the D7 caveat is already in S1. Residual limit: `amendment.py` was first committed with the results, and the amend2 run record was overwritten by a 14:21 re-run, so the original run time cannot be verified. |
| Table S1 completeness vs code history | FINDING C1R12-01. |
| Post hoc labelling | Mostly PASS: Section 3.2, the abstract and Methods 2.4 label breakdowns as post hoc, and the equivalence margin is stated as chosen after the results. FINDING C1R12-02 for the period and lag split. |
| Analyses chosen after seeing results without disclosure | FINDINGS C1R12-02 and C1R12-03. |
| AI-use disclosure | FINDING C1R12-05. |
| Reference verification | PASS for existence. I re-fetched 41 of 42 DOIs from Crossref (refs 1-26 and 28-43; ref 27, Kalanxhi, was not re-fetched, though `verification.csv` lists it as verified). Titles, years and first authors match; the 7 title flags were only case or markup differences. No retractions. Ref 5 has no DOI (URL checked). Minor: ref 43 has a Greek capital Kappa in "Κärki"; ref 5 says accessed 2 Dec but Methods says retrieved 1 Dec. |
| Claim checks | FINDING C1R12-07. |
| Data licence and withdrawn-cell file | `withdrawn_cells.csv` PASS: 498 rows with country, group, year and cause only, no values. FINDING C1R12-06 for the licence statement and for withdrawn values in other committed files. |
| Author checklist completeness | Mostly PASS (21 items). It misses the items in C1R12-01, 05, 06 and 08. Placeholders are still open in the manuscript (author contributions, funding, COI, ethics confirmation, repository DOI, AI model); the checklist covers them. |
| Biosafety | PASS. All content is pathogen-species by antimicrobial-class country percentages. No gene, mutation, sequence, isolate-level or protocol content. The README and prereg state the boundary. |
| Numbers | PASS. `check_numbers.py` matched 246 numbers. I also checked these cycle1.json values directly: lag-2 1.7% vs 0.3%, 47/142 and 46 downward, 167/190 and 168, 0.6% without the two indicators, FWD 35/735 and 10 revisions all in one gentamicin indicator, forecast difference at most 0.03 pp. |

## Issues
**C1R12-01 FATAL (moderate effort): Table S1 and Methods do not match the code history.**
- `scripts/cycle1_analyses.py` (commit 6306655) is missing from Table S1. It holds the lag-matched analysis, the tolerance sensitivity, the all-model R2-R1 comparison on 2016-2020 targets, the country concentration and the FWD withdrawal counts.
- `scripts/extra_analyses.py` (6472390, 1dabf99, the R0 round) is never mentioned. It computes the flow counts, the overdispersion, the GLM refit and the external-2024-only contrast. S1 assigns similar items to b723f6b.
- Methods says "four steps" and "three sets". README lists four sets plus the cycle-1 set.
- Methods says S1 lists every deviation "with commit identifiers". D8-D18 and the later sets have none.
- Fix: add a table of script, commit, date and analyses covering all of extra_analyses, review_r1, r1b, r2 and cycle1. Correct the counts. Remove "with commit identifiers" or supply them.

**C1R12-02 FATAL: post hoc period split is undisclosed as a protocol change, and the "recent years" claim is confounded.**
- Prereg A2 uses an early/late split at 2018/2019. The paper uses 2014-2020 vs 2021-2024 (Table 3) and 2014-2020 vs 2021-2023 for lag 2. The cut-off coincides with the 2021 event found in the data.
- At lag 2, data years up to 2019 were exposed to the 2019 and 2021 releases by construction. The contrast therefore reflects the two events, not a trend toward stability.
- Section 3.1 does not mark the lag analysis post hoc inline. The abstract conclusion says "especially recent ones". The Discussion says "even with equal time since publication".
- Fix: add the split to Table S1 as a deviation, label it post hoc in 3.1, and reword the abstract and Discussion to "data years after 2020 had not been exposed to the 2019 and 2021 releases".

**C1R12-03 FATAL (small): the feasibility probe is undisclosed in the paper.**
- STATE/DECISIONS D-007 and the prereg header record that cells were counted (17,524 present in 2 or more releases of 18,380) before preregistration. The data were downloaded 2 minutes earlier (bb5452a).
- The count bears on O3 (cell disappearance). The manuscript and S1 say the protocol came "before any outcome was computed".
- Fix: add a one-line disclosure in Methods 2.1 and S1.

**C1R12-04 FATAL (wording): "evaluated once each" overstates the lock.**
- The model runs were evaluated once. The stored test and external predictions were then re-analysed repeatedly after the results were seen: the 0.1 pp margin (chosen after results), Holm comparisons with persistence, isolate weighting, the 2024-only contrast, and amendment U4 using the test MAE. Reads of stored predictions are not logged.
- Fix: say "models were fitted and scored once; stored predictions were reanalysed post hoc (Table S1)". The wording "2 logged accesses" counts only the two scoring runs. Make the lock claim plain.

**C1R12-05 FATAL: the Generative AI disclosure is incomplete against the Frontiers policy.**
- The extracted guidelines (journal_selection/author_guidelines.md, section 16) require name, version, model and source, and require the disclosure in the Acknowledgements and the Methods where it affects the analysis.
- The statement says "model and version to be stated by the authors". The model is knowable from the session and CLAUDE.md (subagents sonnet and haiku). The Acknowledgements only cross-reference, and Methods 2.1 gives no name or version.
- The analyses added after the AI benchmark scoring were motivated by it, but the motivation appears only in S1. The attestation "authors reviewed and take responsibility" is a bracketed placeholder.
- Prompt and output retention (MASTER_PROMPT.md and the transcripts) is not offered as supplementary material.
- Fix: name each model and version (main and subagents), put the full statement in Methods and Acknowledgements, and state the retained prompts.

**C1R12-06 FATAL: data licence and acknowledgement are incomplete, and the README is inaccurate.**
- The ECDC copyright page (fetched 3 Dec) licenses content under CC BY 4.0. It requires, for data in ECDC databases, the wording "Dataset provided by ECDC based on data provided by public health authorities, scientific institutes or health care providers in the relevant reporting countries and/or by WHO" and a statement that the data were adapted. Neither is in the manuscript. DATASETS.md cites the licence with no source URL.
- README says "No raw data are stored", but `results/a4_release_predictions_full.csv.gz` and 2,164 committed dev prediction files hold per-cell %R "truth" values.
- The test file includes first-release values of 24 withdrawn cells (S. pneumoniae penicillin, target 2021; 384 rows). The withdrawn-cell file is clean, but these values are republished elsewhere in the repository.
- Fix: add the ECDC wording to the Data availability statement and Acknowledgements, correct the README, and decide whether to drop or flag the withdrawn-cell rows in the committed predictions.

**C1R12-07 FATAL (moderate): the claim check is out of date and partial.**
- It was run on earlier text and numbering (commit 7f81bea). The cycle-1 text was not rechecked.
- It is abstract-only: 14 of 52 pairs are UNCHECKABLE. These include refs 14 and 15, which carry the 2019 EUCAST claim, and ref 13 for the EU target definition.
- The Introduction sentence "AMR forecasting studies ... have been evaluated retrospectively on a single data series" (refs 22-25) is unverified, because abstracts cannot show it. The Croushore vintage claim is unread.
- Fix: read the full text of refs 13, 14, 15, 22-25 and 21. Soften the single-series sentence ("to our knowledge") if it cannot be confirmed. Rerun the claim check on the current text.

**C1R12-08 FATAL (trivial): supplementary labels are inconsistent.**
- The RECORD file is titled "Supplementary File 2" but cited as S1. The withdrawn list is "File S2" with no label in its file name. "Table S2" also exists (searches).
- Fix: use one scheme and rename the files.

## Scores (1-10)
Novelty 6. Rigour 6. Statistics 6. Reproducibility 8. Clarity 7. Journal fit 8.

## Recommendation
Major revision of the audit trail. The science and numbers are consistent with the stored results. The findings concern disclosure and provenance and are fixable without new modelling. No new analysis is needed except the optional rerun in C1R12-07.

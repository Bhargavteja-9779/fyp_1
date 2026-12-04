# Review C2R12 (integrity, ethics and biosafety audit)

## Summary
The paper compares first-release EARS-Net country resistance percentages (data years 2014-2024) with the 2025 release. It finds 5.3% of cells withdrawn and 1.6% of retained cells revised by more than 1 pp, concentrated in older years, in releases up to 2021 and in two P. aeruginosa indicators. Trend, map and ranking classes rarely change. A forecasting exercise on first-release versus revised data (7 models, locked test and external periods) shows tiny accuracy differences. The protocol was self-registered in git, then extended by an amendment and about 20 post hoc deviations produced under AI-simulated review. I audited the test-access log, protocol timing, seeds, citation checks, licences, disclosure risk, reporting completeness and biosafety.

## What checked out (no finding)
- Test-access log: two rows (test 03:12:07, external 04:09:22 on 2026-12-02). The DONE-file mtimes of the 21 test and 21 external run folders match these times, and no release-split folder predates the first row. The first row's commit hash (26227ac) precedes it. The log was only appended to. The claim of "2 logged accesses" is consistent with the files. The unlogged later re-reads are disclosed in Table S1.
- Protocol v1 text: `git diff 36d91d1 HEAD` on the protocol shows additions only, so Sections 1-8 were not rewritten after the fact.
- Biosafety: the protocol, code and manuscript contain only aggregated country-level data. No organism, gene, mutation or sequence analysis. Clean.
- Small-cell disclosure: S2 lists country, group, year and cause without counts. Supplementary tables are aggregates. The underlying cells are already public ECDC values. No risk found.
- Numbers: check_numbers.py reports 291 numbers, 0 unmatched. Table 1 cells sum to 9,392. The 11 of 30,977 late cell-steps reproduce from Table S4.

## Issues

### C2R12-01 (MAJOR) H2 is declared "not supported" with no pre-specified criterion, against the paper's own significant results
Location: Abstract/Intro H2; Results 3.4; Discussion.
Evidence: The protocol states H2 as "evaluating on final data ... changes estimated accuracy (MAE) and can change the ranking". It names no support threshold. The ±0.1 pp equivalence margin was invented after the results and then dropped (D22). results/statistics.json shows one Holm-significant R2-R1 contrast (M6, test, +0.012 pp, p_holm 0.021). In the external period the best model is persistence under R1 but gradient boosting under R2, with Kendall tau 0.81 between the R1 and R2 rankings. The exposed-period piperacillin-tazobactam contrast excludes zero (-0.20 pp, CI -0.41 to -0.004). On the literal wording the data show a statistically detectable accuracy change and a ranking change. The paper reports the verdict "not supported", which rests on a post hoc judgement of magnitude.
Why it matters: this is an outcome-label choice made after seeing the results, in the direction of the paper's "stable" headline.
Fix: report H2 as "no practically important change on the locked periods (all |diff| <= 0.013 pp), with a nominally significant ranking change in the external period and one Holm-significant contrast". State that no support criterion was pre-specified. Put the Kendall tau values in the main text.
New analysis: no.

### C2R12-02 (MAJOR) Claim-level citation check is stale and partial, yet the manuscript and AI statement assert references were checked
Location: manuscript/references/claim_check.csv and claim_check_summary.md; AI statement; Data availability.
Evidence: The last commit touching claim_check.* is 9d61cfc, "wip: claim-check rerun in progress (partial, not final)", at 21:18. The manuscript was then changed at 21:27 (90de866, "citation wording"). Several PARTIAL rows quote sentences that no longer exist in the manuscript (refs 25-30 "have worked with a single...", ref 32 "was recalculated under a stricter..."). So the check does not describe the current text. It still lists 13 PARTIAL and 8 UNCHECKABLE rows (simonsen2018, ecdcatlas, cooke2025, kahlmeter2017 twice, aupaix2024, croushore2001). These carry load-bearing claims: the vintage argument (24), EUCAST redefinition (14, 15), and EARS-Net description (4, 5). verification.csv confirms DOI existence only (53 Crossref hits, 5 URL-200 hits) and does not compare titles or authors with the citing text. The AI statement says "references were checked against their DOI records or web pages".
Why it matters: the paper makes a verification claim that its own audit trail does not support.
Fix: rerun the claim check on the current manuscript. Resolve or soften every PARTIAL and UNCHECKABLE sentence (full text or the ECDC pages for 4, 5, 14, 15, 24). Rewrite the AI statement to say what was checked (existence, abstract-level support). Commit the final files.
New analysis: no.

### C2R12-03 (MODERATE) The registration claims in the manuscript exceed what Table S1 and git support
Location: Methods 2.1 ("Supplementary Table S1 lists every deviation ... with commit identifiers"); Table S1.
Evidence: Table S1 gives commit identifiers only for the amendment, the script-first-commit table and a few sets. D1-D22 have no per-row commit. The intro paragraph says "D8-D19 were identified later and are recorded only in this table", but D20-D22 exist. D1-D4 are labelled "before any forecasting result" with a date only. The protocol file received them in af166e1 (17:07), together with the A1-A3 results (the protocol edit was committed alongside them). D5 and the amendment motivation (benchmark scoring after results) are admitted. D7's timestamp is unverifiable (disclosed). The protocol was never deposited in an independent registry. The "pre-registration" is therefore a time-stamped self-description edited by the analyst, and "before any outcome was computed" cannot be verified for D1-D4 or D6.
Why it matters: the paper uses the terms "pre-specified" and "registered" heavily.
Fix: add a commit column to every row. Correct the D8-D19 text. Say "self-registered in version control, not independently time-stamped". Rename the amendment analyses "post hoc-registered".
New analysis: no.

### C2R12-04 (MODERATE) The only pre-protocol data access cannot be reproduced and rests on a file readers do not see
Location: Protocol header, Table S1 "Pre-protocol data access", DATASETS.md.
Evidence: The count "17,524 of 18,380 cells" is cited to STATE/DECISIONS.md D-007. No script or commit contains the probe code, and `git log -S17524` finds only the decision file and later docs. The probe was run before the downloader commit (bb5452a, 16:56) and the protocol (16:58). The "kill test" commit 2f950ec also precedes both.
Why it matters: the claim "no revision magnitude, direction or withdrawal count was computed before the protocol" is asserted, not auditable. A cell-overlap count requires a first-versus-later comparison of cell presence, which is close to O3.
Fix: commit the probe script and its output, or state that it is unrecoverable. Cite a public file, not an internal log.
New analysis: no.

### C2R12-05 (MODERATE) The "locked test" claim rests on a log that captures only the first scoring
Location: Methods 2.6; results/test_access_log.csv; Table S1 last paragraph.
Evidence: The log has two rows. At least six scripts later re-read the stored test and external predictions (extra_analyses, review_r1, review_r2, cycle1, cycle2, a4_stats). None is logged. Post hoc contrasts, an equivalence margin, a 2024-only external contrast and per-indicator tests were all chosen after viewing the locked results. The log stores no hash of the prediction file. A loader change (D18) was made after the release run.
Why it matters: the lock is described as protecting test integrity, but its only function here was to delay the first look. The reported test results are not used for tuning, so the harm is limited, but "scored once" overstates.
Fix: log the post hoc reads, or state that the lock covers model selection only. Record the SHA-256 of the stored predictions in the log. Phrase it as "scored once for model selection; re-analysed post hoc".
New analysis: no.

### C2R12-06 (MODERATE) The AI and authorship statements are incomplete and leave accountability open
Location: Generative AI statement; Author contributions; Ethics; Funding; COI; Data availability.
Evidence: The model name and version are left as "to be stated". The CRediT, funding and COI statements are placeholders. The ethics statement says "[Authors to confirm]". The repository DOI is a placeholder. "The authors reviewed and take responsibility" is bracketed. The statement says Claude was used to "draft the text" but does not say that AI chose the hypothesis, set the thresholds, wrote and self-registered the protocol, and decided on the amendment after scoring its own paper against a benchmark it assembled. No human decision-maker is identified in any section.
Why it matters: Frontiers requires a complete disclosure, and the reader cannot tell who is accountable for the design.
Fix: name the model, version and date, list the AI's role in design decisions, and complete the human-authored declarations before submission.
New analysis: no.

### C2R12-07 (MODERATE) Several pre-specified outputs are not in the main paper
Location: Results 3.4; protocol A2/A3/A4.
Evidence: "R3" and "Kendall" do not appear in the main text, and "RMSE" and the interval score appear only in Table S6. The protocol listed the R3 regime, Kendall tau, direction of trend reclassification, O2 (tested-count revision) and the mixed-model ORs. The mixed model was dropped as unstable (shown in S3), which is acceptable. The ranking outcome that most directly addresses H2 (tau 0.81 externally) is omitted from the text (see 01).
Fix: add a short table or sentence listing each pre-specified output and where it is reported, or state that it was dropped and why.
New analysis: no.

### C2R12-08 (MINOR) The licence statement is stated as fact but was only AI-verified
Location: Data availability; DATASETS.md.
Evidence: The manuscript asserts "ECDC's reuse terms (CC BY 4.0)". DATASETS.md says "Authors to confirm current wording" and sources the terms to an AI audit reading the copyright page. The raw data are not redistributed (gitignored), which is good. Derived results containing published country percentages will be released, which is covered by attribution.
Fix: have the authors confirm the terms, cite the ECDC copyright URL and access date, and record the Atlas web-service terms.
New analysis: no.

### C2R12-09 (MINOR) Seeds for post hoc analyses are not reported
Location: Methods 2.7; Table S1.
Evidence: The bootstrap seed 20261201 and the M7 seeds 0-9 are documented. cycle2_analyses.py takes a seed argument and review_r2_analyses.py sets its own inline generator. Neither seed is in the manuscript or S1. The M7 hyperparameters were selected on seed 0 only (disclosed as D11).
Fix: list the seeds for every post hoc script in S1.
New analysis: no.

## Biosafety and ethics verdict
No organism-, gene-, mutation- or sequence-level work is present or implied. Public aggregate data only. Ethics wording is acceptable once the authors confirm it.

## Why only two MAJOR issues
I found no genuine integrity breach. The log, run-folder times and protocol text agree with the claims, and most weaknesses are already disclosed. The two MAJOR items are an outcome verdict chosen post hoc (01) and a verification claim not backed by current files (02). Five MODERATE issues concern provenance and completeness.

## Scores (1-10)
Novelty 5; rigour 5; statistics 5; reproducibility 6; clarity 7; journal fit 6.

## Recommendation
Major revision.

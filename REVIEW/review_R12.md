# Integrity, ethics and biosafety audit, round R12 (reviewer R12)

Scope: process audit using the git history, results/test_access_log.csv, STATE/LOG.md, STATE/DECISIONS.md (permitted exception), plus manuscript/build/manuscript_filled.md, supplementary/, experiments/PREREGISTRATION.md, REVIEW/similarity_report.md, manuscript/references/verification.csv, journal_selection/author_guidelines.md, data/DATASETS.md, src/, run_all.py. Nothing was edited except this file and issues_R12.csv.

## 1. Summary of the paper
The paper compares first-release and latest-release EARS-Net country-level resistance percentages (8,894 comparable cells, 2014-2025 releases) and finds most are stable (98.4% within 1 pp), with revisions concentrated in two P. aeruginosa indicators and two release events. It finds that real-time trend, map-class and ranking assessments are almost unchanged, that the data version does not change one-year-ahead forecast accuracy (no model beats persistence), that a FWD-AMR replication gives similar stability, and that binomial sampling noise rather than revision limits the interpretation of annual changes. The audit below tests whether the process claims made in the paper (self-registered protocol, single locked test evaluation, complete reporting, verified references, AI disclosure, data reuse, biosafety) are supported by the repository record.

## 2. Item-by-item audit

### (1) Test-set access log vs claims: PASS (with a caution)
- results/test_access_log.csv has exactly 2 rows: split=test at 2026-12-02T03:12:07 (commit 26227ac) and split=external at 04:09:22 (commit 8457e68), both with reason "prereg v1 release run". The manuscript (Section 2.6) states "2 logged accesses". Consistent.
- Dev selection file results/a4_selected_full.json was last committed in 26227ac (03:11:55), before the first logged access. Between 26227ac and HEAD, `git diff --stat` shows no change in src/amrrev/models or other src/amrrev/analysis modules (only the new file analysis/amendment.py, plus vintages.py and bootstrap.py, see R12-05). No re-selection of hyperparameters or models after test results is visible. The log in STATE/LOG.md ("Fixed nothing in models after release") agrees.
- Caution (no finding): the lock is a command-line flag in run_all.py (--release --reason), not a technical barrier; and the stored test and external predictions were re-read for many post hoc analyses (paired comparisons with persistence, equivalence margin, restriction to 2024 targets, isolate weighting). These are not logged as accesses, but they are disclosed in Methods 2.6 and Table S1 and no model was refitted.

### (2) Pre-registration timing: PASS with caveats; one inaccuracy is raised under R12-03
- Protocol v1: commit 36d91d1, 2026-12-01 16:58:10. First outcome results: af166e1, 17:07:29 (A1-A3). Analysis code: b615c47, 17:03:37. Test/external: 2026-12-02 03:12 onward. Protocol precedes all outcomes. The only prior data access (counting 17,524 overlapping cells) is recorded as D-007 and referenced in the protocol header.
- Amendment v2: commit 8cf69dc, 2026-12-02 08:21:06, after A4 release results (29b7a18, 08:16:13) and after the A1-A3 results; its results are in aaf3204 at 08:25:49. The amendment's own text says it was written after experiments-v1, and the manuscript and Table S1 label it post hoc. D7 (08:24:20) was committed with the results (aaf3204); Table S1 states this. Honest.
- Caveat: the registration is a self-managed git repository; remote tag pushes were refused (D-006), so there is no independent timestamp. The manuscript says "self-registered rather than deposited in an independent registry", which is accurate.

### (3) Deviations in Table S1 vs actual code changes: FINDING (R12-03, R12-04, R12-05)
- Verified consistent: D1-D4 (present in b615c47-era protocol), D5 (af166e1), D6 (3411f9c), D7 (aaf3204), the amendment, and D10-D16 (checked against the model descriptions in Table S1 and the code diff; D16 matches power.py change).
- Not consistent: see R12-03 (S1 header claim), R12-04 (region subgroup), R12-05 (loader change).

### (4) Seeds and selective reporting: FINDING (R12-04)
- Bootstrap seed 20261201 fixed in src/amrrev/statistics/bootstrap.py; M7 10 seeds (0-9) as pre-registered; dev tuning on single-seed MAE is disclosed (D11).
- Sensitivity analyses S1-S7, A2 cross-tab, A2 mixed model (reported as unstable, S3), Kendall tau, Holm contrasts, coverage, WIS, RMSE all appear in the manuscript or supplement. The pre-registered "by country region" subgroup was computed (results/metrics.json: a1a3_main/a1_by_region, plus S6 and S7 versions) but is not reported anywhere in the manuscript, tables or supplement. See R12-04.

### (5) Similarity report: FINDING (R12-06)
The report (5 shared 8-grams, all organisation names) was generated at 14:09:55 and filed in b723f6b (14:10:02); the manuscript was rewritten after that (manuscript_filled.md modified 14:22:59; verification commit caef201 at 14:23:00). The comparison covers only PubMed abstracts of the 36 cited references, and 13 of 36 rows are "empty abstract", "abstract not in PubMed" or "no DOI" (simonsen2018, cooke2025, oecd2023, kahlmeter2017, aupaix2024, cusack2019, croushore2001, jeffrey2020, armitage1955, hyndman2008, gneiting2007, fieldwelsh2007, ecdcatlas). It does not compare against the ECDC and EUCAST source text that the Methods and Introduction paraphrase, nor against full texts. It therefore cannot support a statement that the text does not copy sources. I did not find evidence of copying, but absence of copying is not established by this report.

### (6) Citation verification: FINDING (R12-07)
All 50 rows of verification.csv have status verified_crossref (49) or verified_url_200 (1), and all 36 cited references are among them, so existence of each DOI is established. However "verified" means only that the DOI resolves in Crossref (scripts/verify_refs.py checks HTTP 200, not title/author agreement with the cited claim, and the ECDC atlas entry is "verified" by a 200 response). Whether each reference supports the sentence citing it is unchecked (the author checklist item 8 is still open). Example: ref 36 (Sarhan et al., Mass Gathering Medicine) is the sole support for the statement that WHO GLASS data quality and completeness vary between countries; the journal name does not suggest an obvious fit and no claim-level check is recorded.

### (7) Generative-AI statement vs Frontiers policy: FINDING (R12-01, R12-02)
journal_selection/author_guidelines.md section 16 requires disclosure of "tool, version, purpose and verification", the name, version, model and source in acknowledgements and methods, and disclosure of uses affecting methods or analysis. The statement says "model and version to be stated by the authors" (placeholder). It omits other AI uses recorded in the repository (CLAUDE.md and DECISIONS D-003: cheaper subagents for timeline sampling, literature extraction, citation checks; STATE/LOG: AI scoring of 20 benchmark papers and AI-generated "reviews"). See R12-01 and R12-02.

### (8) Data licence and small-cell disclosure: FINDING (R12-08)
- Individual-level disclosure: the data are country-level aggregates already published by ECDC; the smallest published cell has n >= 10 isolates. No individual or institutional identifiers. Risk of re-identification is negligible. PASS.
- Licence: data/DATASETS.md states "ECDC data reuse permitted with acknowledgement ... Human to confirm wording"; nothing in the repository shows the licence text was read from ECDC. The manuscript asserts the reuse basis as fact.
- Republication of withdrawn cells: supplementary/withdrawn_cells.csv lists 498 cells that ECDC removed from the current release, including 174 with n < 20 (the manuscript reports 166 withdrawn because of the raised publication threshold of 20), giving exact n and %R. This republishes values the data owner suppressed, without a statement of permission.

### (9) Biosafety boundary: PASS
Keyword search of the manuscript, src/, scripts/, README and DATASETS for gene, mutation, plasmid, sequence-level, genome terms found only the word "generation" (third-generation cephalosporins) and species/drug-class names. Data are aggregated percentages of resistant isolates by country, species and antimicrobial class; no gene, mutation, mechanism, strain or sequence content, and no new organism-level analysis is requested. Part B2 is satisfied.

## 3. Issues (all FATAL by the audit convention)

**R12-01 (FATAL) AI-generated review rounds are presented as peer review.**
Location: manuscript Methods 2.4/2.6 ("During review we added ..."), supplementary/Table_S1_deviations.md heading "Analyses added during peer review", D8/D9 "identified during internal review", amendment row "Independent scoring identified ...".
Evidence: no journal has reviewed the work; the "reviews" R0-R7 in REVIEW/ and the benchmark scoring that triggered the amendment were produced by AI agents (STATE/LOG: "J R1-R7: 71 issues", "independent sonnet scorer"; DECISIONS D-008). The manuscript never says so.
Why it matters: readers and the journal would infer external expert peer review; this misstates the evidentiary and independence status of the process and is an integrity and Frontiers AI-disclosure problem.
Fix: replace with "during internal revision informed by AI-simulated reviewers" (or similar), state that these were generated by a language model, and drop "independent" for the scoring or say "scored by a separate AI agent". No new analysis.

**R12-02 (FATAL) Generative-AI statement incomplete against Frontiers policy.**
Location: Generative AI statement; Methods 2.9.
Evidence: placeholder "model and version to be stated by the authors"; no mention of subagent models, benchmark scoring, AI reviewing, or retained prompts/outputs; claim that "the authors reviewed and take responsibility" is an unverified assertion written by the AI.
Why: Frontiers requires tool, version, model, source, purpose and verification, and records of prompts/outputs may be requested.
Fix: authors insert exact model IDs for the main session and each subagent, list every purpose (code, analysis, literature extraction, reference retrieval, scoring, internal review, drafting), deposit prompts/outputs, and confirm the human-review sentence only if true. No new analysis.

**R12-03 (FATAL) Table S1 misstates the timestamp status of deviations, and D6's timing claim cannot be verified.**
Location: Table S1 header ("All deviation entries carry timestamps in the protocol file"); D6; D8-D16.
Evidence: experiments/PREREGISTRATION.md ends at D7. D1-D4 carry a date only ("2026-12-01"), not a time. D8-D16 are absent from the protocol file and exist only in Table S1 (written in caef201, 14:23, after the reviews). D6 states "before any R3 or R2-vs-R1 comparison was inspected" but partial A4 development runs, including all regimes, were committed at 2953d2a (17:14) and 9d9a895 (22:12:40), 13 seconds before D6 (22:12:53), and run_all.py's development step prints MAE per regime x model.
Why: the claim of contemporaneous registration is stronger than the record supports.
Fix: reword S1 to say which entries were recorded contemporaneously (D1-D7, date or time) and which were written retrospectively (D8-D16, post hoc), and soften D6 to "recorded before R3 test results; development MAEs by regime were visible". No new analysis.

**R12-04 (FATAL) A pre-registered subgroup analysis (country region) was run and not reported; its definition differs from the protocol.**
Location: PREREGISTRATION.md section 6 "Subgroups: by country region (ECDC geographic groupings)"; src/amrrev/data/vintages.py REGION (comment: UN geoscheme); results/metrics.json a1_by_region; manuscript and Table S1.
Evidence: share >1 pp by region in the primary set: North 0.5%, South 2.6%, East 1.9% (n = 2,761; 2,399; 1,908), West also computed. A search for "region" or "geoscheme" finds no reporting in manuscript/tables/supplement; Table S1 does not list the changed definition (UK classified North; Liechtenstein West).
Why: selective omission of a pre-registered analysis; undisclosed definition change.
Fix: report the regional table (supplement) and add a deviation entry for the regional definition. A reporting change only; numbers already exist.

**R12-05 (FATAL) Data-loader change after the locked release run is not disclosed.**
Location: src/amrrev/data/vintages.py (commit ae61352, 08:19:32, after the release run 03:12-08:16 and results commit 29b7a18); Table S1.
Evidence: load_tidy now drops rows without a 2-letter country code (7 rows, per code comment) and changes NA parsing. STATE/LOG says the main A1-A3 re-run reproduced bit-identically, but nothing shows the A4 release forecasts were regenerated or that the change has no effect on them. The manuscript says the locked evaluation was run "once".
Why: any code change after the locked evaluation must be disclosed with an equivalence check.
Fix: add a Table S1 row; recompute (without logging a new test access, in a scratch run) or document that the 7 rows lack a country and cannot enter any series. A small check is needed.

**R12-06 (FATAL) Similarity evidence is stale and too narrow to support a no-copying claim.**
Location: REVIEW/similarity_report.md (generated 14:09:55) vs manuscript_filled.md (14:22:59).
Evidence: see item (5): compares only against abstracts of cited papers, 13 of 36 uncheckable, no check against ECDC/EUCAST pages or full texts, and predates the last manuscript edits.
Fix: rerun on the final text, include full text of open-access sources and the ECDC/EUCAST pages paraphrased in the Methods, and report 0 or explained overlaps. New check needed.

**R12-07 (FATAL) "Verified" references are verified for existence only.**
Location: manuscript/references/verification.csv; manuscript reference list; scripts/verify_refs.py.
Evidence: see item (6). No claim-level verification is recorded; the author checklist item 8 is open. Ref 36 is the only support for a GLASS statement.
Fix: for each of the 36 cited references, record in the CSV that the cited claim was checked against the abstract or full text (or remove the citation); retitle the status "doi_resolves" until then. No new analysis.

**R12-08 (FATAL) Data-reuse licence unverified; withdrawn cells republished.**
Location: data/DATASETS.md line 4; manuscript 2.10; supplementary/withdrawn_cells.csv.
Evidence: see item (8). The supplement republishes 498 cells ECDC removed from its current release, 174 of them with n < 20, with exact n and %R.
Fix: read the ECDC legal notice and quote it in the Data availability statement; either obtain ECDC confirmation or remove the exact values of cells below the current threshold (keep counts and reasons). No new analysis.

## 4. Scores (integrity-weighted, 1-10)
Novelty not assessed (N/A). Rigour of process 6. Statistics not assessed (N/A). Reproducibility and transparency of process 8. Clarity of process disclosure 5. Journal-policy compliance (AI, data, ethics) 4.

## 5. Recommendation
Major revision of the disclosure and reporting layer before submission. The integrity core is sound (single logged test/external run, no model changes after it, protocol precedes outcomes, amendment honestly labelled post hoc, no biosafety content), but the issues above are misstatements or omissions that must be corrected. Fewer than 5 MAJOR/MODERATE issues are raised because by convention every finding in this role is FATAL; the eight findings are all process-integrity items.

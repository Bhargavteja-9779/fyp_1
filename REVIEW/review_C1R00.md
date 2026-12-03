# Handling-editor desk check C1R00 (Frontiers in Public Health, Original Research)

## Summary of the paper
The authors retrieved every archived annual EARS-Net release from the ECDC Surveillance Atlas and compared each first-release country x pathogen-antimicrobial x data-year percentage resistant (2014-2024) with the latest (2025) release. Most retained estimates (98.4%) moved by 1 pp or less; withdrawals (5.3%) were mostly explained by a raised publication threshold, discontinued groups and a changed S. pneumoniae measure. Large revisions concentrate in two P. aeruginosa indicators at two releases (2019, 2021). Trend, map-class and ranking assessments almost never change. Seven one-year-ahead forecasting models score almost identically on first-release and revised data, none beats persistence, and binomial sampling noise gives a median minimum detectable year-on-year change of 5.4 pp. A second ECDC stream (food- and waterborne AMR) is used as a replication.

## Desk-check verdict
Scope: fits Frontiers in Public Health (surveillance, infectious disease, data quality). Article type: Original Research is appropriate; main text is about 3,200 words, far below the 12,000 limit, and 3 figures plus 4 tables raise no limit issue (no Original Research limit was found). Worth sending to external review: yes, after the administrative fixes below and a tightening of the abstract and forecasting claims. I checked the headline numbers (withdrawn counts, 1.6%, 146 large revisions, 56+57 at two releases = 77%, 63 episodes, 8 of 12 worse than persistence, one Holm-significant contrast, MDC 5.4/8.3) against results/manuscript_values.json and supplementary tables S6/S7; they match. Required statements: ethics statement present (also in Methods 2.9); data availability, CRediT, funding, COI, generative-AI statement are present as clearly marked placeholders listed in the author checklist (not flagged as defects). RECORD checklist is supplied (File S2) with sensible mapping. Keywords: 7 (within 5-8). Reference style is numbered (Vancouver-like), which is allowed; the journal-specific style was NOT FOUND in the guidelines file, so authors must confirm.

## Issues

**C1R00-01 | MAJOR | Forecasting component (H2) is close to uninformative by construction and is over-weighted in the abstract.**
Location: Abstract; Sections 2.6, 3.4; Table S6.
Evidence: Table S6 shows external-period (2024-2025) R2-R1 differences of -0.001 to -0.006 pp. Targets for 2024 and 2025 have had one release or none after first publication, so R1 and R2 are nearly the same data. The locked test period (2021-2023) is after the 2021 re-extraction, and H1 already shows that only 1.6% of cells moved by more than 1 pp. A MAE difference of at most 0.013 pp therefore follows almost mechanically from H1. The only informative contrast (2016-2020 targets, exposed to the 2019 and 2021 releases) is demoted to a secondary sentence, and for P. aeruginosa series it is imprecise (-0.13 to 0.41 pp).
Why it matters: "H2 was not supported" and "data version barely mattered" read as an independent finding, but the design could hardly have produced a different result. The persistence-baseline comparison (8 of 12 worse) is a separate paper's worth of material that is unrelated to revision stability and dilutes the title's question.
Fix: lead the forecasting section with the 2016-2020 (revision-exposed) analysis, state in the abstract and Section 3.4 that the locked and external periods had little revision exposure, and shorten the abstract's forecasting sentence to one clause. Consider moving the model-versus-persistence comparison to the supplement or removing it.
New analysis: no (re-ordering and reporting; the data exist).

**C1R00-02 | MODERATE | The abstract says "pre-specified protocol" without the caveats that the Discussion discloses.**
Location: Abstract sentence 3; Section 2.1; Table S1.
Evidence: the protocol was self-registered in a repository, not an independent registry. An amendment (decision-level stability, replication, sampling variation) was written after the primary results and after AI benchmark scoring; D5-D7 and D6 timing cannot be independently verified; the P. aeruginosa concentration, which is the central positive finding, was found in analyses added after the primary results. Protocol v1 (2026-12-01) and the whole study date from two to three days before the draft.
Why it matters: "pre-specified" in the abstract signals confirmatory status to a reader who sees only the abstract.
Fix: in the abstract write "following a self-registered protocol; analyses of where revisions concentrated, replication and sampling variation were added after the primary results". Label the P. aeruginosa result as exploratory in Results 3.2 and in the abstract.
New analysis: no.

**C1R00-03 | MODERATE | Evidence for concentration is overstated because cells are clustered in very few re-extraction events.**
Location: Section 3.2; Discussion paragraph 1 ("a concentration unlikely to arise by chance").
Evidence: 146 large revisions form 63 country-pathogen-release episodes, 77% at two releases. The permutation test (p = 0.0005) reassigns revised status across cells and the text itself says it ignores clustering. The minimum attainable p with 2,000 permutations is about 0.0005. The country-level Wilcoxon p = 0.000004 treats 29 countries as independent although the revisions share two ECDC release events.
Why it matters: the effective number of independent events is small (two releases), so the quantified certainty is not justified, even if the descriptive pattern is real.
Fix: replace "unlikely to arise by chance" with a descriptive statement, or run the permutation at the episode (country x pathogen x release) level, and report p-values only with that caveat. Drop the sixth-decimal Wilcoxon p-value.
New analysis: yes, small (episode-level permutation using existing data).

**C1R00-04 | MODERATE | Mechanism speculation about the EUCAST 2019 redefinition is not supported by the data and may be logically inconsistent.**
Location: Section 4, paragraph 2; Introduction paragraph 2; author checklist item 13.
Evidence: the text says the uniformly downward piperacillin-tazobactam revisions "are also consistent with reinterpretation ... after EUCAST's 2019 redefinition of the intermediate category". If %R counts only resistant (R) isolates, relabelling I as "susceptible, increased exposure" does not alter R counts unless breakpoints or the I-handling changed. Also, 10 large pip-tazo revisions had no change in tested isolates (Table S7), while 53% of combined-resistance revisions were upward. The authors say ECDC documentation would settle it but do not report having consulted it.
Why it matters: an editor cannot accept a clinical mechanism that rests on an unchecked premise, and it is the only substantive "why" in the paper.
Fix: read ECDC's EARS-Net release notes or annual report methods sections and the EUCAST breakpoint tables for P. aeruginosa across 2018-2021, then either cite what changed or delete the sentence and present the mechanism only as unknown. Have a clinical microbiologist check this passage.
New analysis: no (documentation check).

**C1R00-05 | MODERATE | Generative AI use is not described in the Methods as Frontiers requires.**
Location: Section 2.1 and the Generative AI statement; Acknowledgments.
Evidence: Frontiers policies ask authors to describe AI uses affecting methods, analysis or interpretation in the Methods section and to disclose tool, version, purpose and verification. The Methods mention only that internal reviews were AI-simulated. The statement says Claude wrote and ran the analysis code, retrieved literature and drafted the text, but Methods 2.1-2.8 never say so. Model and version are a marked placeholder (accepted). The guidelines also encourage uploading prompts and outputs as supplementary files; nothing is offered.
Why it matters: incomplete AI disclosure is a research-integrity check that can stop the manuscript before review.
Fix: add one Methods paragraph (code generation, analysis execution, reference retrieval, verification by number-checking script and DOI checks, human review) and offer prompts, outputs and verification logs as supplementary material. Consider moving the "AI benchmark scoring" and "simulated reviews" details to Table S1 and describing them in plain terms in the main text.
New analysis: no.

**C1R00-06 | MODERATE | Data availability: no deposited snapshot of the analysed data, and the source archive's stability and licence are unaddressed.**
Location: Data availability statement; Section 2.2; checklist items 4 and 11.
Evidence: the statement points to the live Atlas and to code that downloads every archived release. The authors say they could not verify archives are unchanged since publication, and the Atlas web service can change or disappear. Frontiers expects the minimal dataset underlying the findings to be available and may request raw data. The repository DOI is a marked placeholder (accepted), but nothing says the downloaded raw files will be archived with checksums.
Why it matters: the whole study measures differences between archived versions, so a later change to the archive silently makes the paper unreproducible.
Fix: deposit the downloaded raw release files (with SHA-256 checksums and retrieval date) and the derived cell-level table on Zenodo or Figshare, subject to ECDC's reuse terms, and quote those terms in the statement.
New analysis: no.

**C1R00-07 | MODERATE | Editorial risk under Frontiers' policy on computational studies of public data is not pre-empted.**
Location: Section 2.9; submission scope statement (not drafted).
Evidence: the policies text recorded in journal_selection/author_guidelines.md (section 12) says manuscripts consisting solely of computational analyses of public data may be required to include validation, and that this may extend to secondary datasets. This study is a secondary analysis of public data. The only external check is the FWD-AMR replication, which the authors describe as "essentially one re-extraction".
Why it matters: an integrity or editor check could return the paper on policy grounds before review.
Fix: say explicitly in the scope statement and Methods that the data are public aggregates of national surveillance, not clinical-cohort or bioinformatics analyses, that the replication in a second ECDC stream and the sensitivity analyses serve as internal validation, and ask the journal editor in advance if unsure.
New analysis: no.

**C1R00-08 | MINOR | Figure 1 is never cited in the text; supplementary file numbering has a gap.**
Location: Results/Methods; Data availability; Section 2.1.
Evidence: no occurrence of "Figure 1" in the main text; "Supplementary File S2" (RECORD) and "S3" (withdrawn cells) exist but no "File S1"; Table 4 combines unrelated analyses (map classes, FWD-AMR replication, sampling variation) under one caption.
Fix: cite Figure 1 in Section 2.1; renumber the supplementary files consecutively; split Table 4 or retitle it with sub-panels.
New analysis: no.

**C1R00-09 | MINOR | Abstract format and density.**
Location: Abstract (298 words).
Evidence: a single unlabelled paragraph; Frontiers asks for a structured abstract (IMRAD style) in one paragraph, and no word limit was found for Original Research (marked NOT FOUND in the guidelines file). It packs about 20 numerical results, and forecasting detail takes a third of it.
Fix: add run-in labels (Background, Methods, Results, Conclusions), cut to roughly 250 words, and confirm the limit in the submission system.
New analysis: no.

**C1R00-10 | MINOR | Front-page and submission items missing from the draft and from the author checklist.**
Evidence: Frontiers asks for word count and number of figures and tables on the first page and for a 200-word scope statement; neither is drafted or listed in AUTHOR_VERIFICATION_CHECKLIST.md. Line and page numbers are also required in the submitted file.
Fix: add a first-page line (about 3,200 words main text; 3 figures, 4 tables, 5 supplementary figures/tables as appropriate), draft the scope statement and add both items to the checklist.
New analysis: no.

**C1R00-11 | MINOR | Novelty statement lacks the grey-literature caveat that the project's own novelty map records.**
Location: Introduction paragraph 2 ("To our knowledge, no study has quantified ...").
Evidence: literature/novelty_map.md notes that grey literature (ECDC methods notes, Atlas change logs) was not searched. The manuscript sentence omits this.
Fix: say "in the peer-reviewed literature we searched (Table S2)" and cite any ECDC document describing revision policy.
New analysis: no.

**C1R00-12 | MINOR | Abstract wording on forecasting overstates a null.**
Location: Abstract, forecasting sentence; Section 3.4.
Evidence: "no model was more accurate than carrying forward the last value", but gradient boosting has a lower point MAE on the test set (3.01 vs 3.04; difference -0.03 pp, CI -0.14 to 0.08).
Fix: "no model was significantly more accurate than persistence".
New analysis: no.

**C1R00-13 | MINOR | Practical recommendations are not evaluated.**
Location: Section 4 paragraph 5; Abstract last sentence.
Evidence: the advice to treat a change as a signal only if it exceeds the MDC (median 5.4 pp) uses a power-based detection threshold as a decision rule, ignores clustering (acknowledged) and has not been tested against anything; "check revision histories for P. aeruginosa indicators and pre-2021 data" generalises from two re-extraction events and cannot be known to apply to future releases.
Fix: phrase these as suggestions, note that the MDC is conservative and approximate, and make the P. aeruginosa advice conditional on the two observed events.
New analysis: no.

## Scores (1-10)
Novelty 6; rigour 6; statistics 6; reproducibility 7; clarity 6; journal fit 7.

## Recommendation
Major revision before external review (send to review: yes, once C1R00-01 to -07 are handled). Six MODERATE and one MAJOR issue were raised; most are reporting, framing and policy-compliance fixes rather than flaws in the numbers, which I could reproduce from the stored results.

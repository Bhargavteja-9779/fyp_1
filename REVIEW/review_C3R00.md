# Review C3R00: Editor desk check (Frontiers in Public Health, Original Research)

## Summary of the paper
The authors retrieved every archived annual EARS-Net release from the ECDC Surveillance Atlas and compared each country x indicator x data-year percentage resistant (%R) as first published with the value in the latest (2025) release. Of 8,894 retained cells, 89.6% were unchanged and 1.6% moved by more than 1 pp; a further 5.3% of first-release cells have no %R in the latest release. Large revisions cluster at the 2019 and 2021 releases and in two *P. aeruginosa* indicators. Trend, map-class and ranking assessments rarely change. A forecasting comparison (first-release vs revised data) is declared inconclusive because the locked test periods were hardly revised. Hypothesis thresholds were set by an AI assistant and self-registered in a git repository; the manuscript discloses heavy AI use, including AI-simulated internal reviews.

## Desk-check verdict
Scope: public-health surveillance data quality; in scope. Article type: Original Research is acceptable (about 4,300 words Introduction to Discussion, 2 figures and 4 tables, 53 references, 7 keywords, Vancouver-style numbered references; all within the stated limits; Frontiers' limit on abstract length, title length and figure/table count for Original Research is NOT FOUND in author_guidelines.md). The paper is not ready to be sent to reviewers as it stands: mandatory statements are placeholders (C3R00-01), the Frontiers policy on computational-only studies of public data is not addressed (C3R00-02), and the framing of pre-registration and of the headline claim is stronger than the evidence (C3R00-03, -04). These are fixable, so I do not recommend outright rejection.

## Issues

### C3R00-01 | MAJOR | Mandatory author-only items are still placeholders (single issue)
- Location: Data availability (repository DOI), Ethics statement ("[Authors to confirm]"), Author contributions, Funding, Conflict of interest, Generative AI statement (model/version; "[Authors to confirm]"), manuscript/AUTHOR_VERIFICATION_CHECKLIST.md items 4, 9-11, 16-19, 22.
- Evidence: bracketed placeholders in manuscript_filled.md; the CC BY 4.0 reuse claim is marked "authors to confirm"; no full-text similarity report exists (checklist item 17 says the existing one covers only abstracts of cited papers); scope statement (200 words) and alt text not written.
- Why it matters: Frontiers' integrity checks stop incomplete statements before review (author_guidelines.md sections 10, 12-16). Because the text and repository were largely AI-written and the repository is presumably public, a full-text similarity check is needed to separate self-overlap with the repository/Zenodo deposit from genuine overlap with ECDC report text.
- Fix: complete all items in one pass; state the repository copy of the manuscript in the similarity-check notes.
- New analysis: no.

### C3R00-02 | MAJOR | Computational study of public data without independent validation; archive integrity unverified
- Location: Section 2.2 ("We could not independently verify that archived datasets are unchanged"), Section 2.2 last sentence ("internal validation"), Section 4 limitations.
- Evidence: author_guidelines.md section 12 states that manuscripts consisting solely of computational studies of public data must include validation. The only validation offered is internal (sensitivity analyses) plus a weak FWD-AMR check that the paper itself calls "not a replication". The whole study rests on the assumption that the archived Atlas datasets are exactly what ECDC published at each release; the authors' own checklist (item 23) lists the annex-table comparison as undone.
- Why it matters: if an archived "release" was regenerated after publication, first-vs-latest differences would be artefacts; this is a desk-rejection risk and a threat to every number.
- Fix: before submission compare a random sample of at least 100 cells per early release (2014-2019) with the annex tables of the corresponding ECDC annual reports and report the agreement in Methods/Results; justify in the scope statement why the study is validated.
- New analysis: yes (small, mechanical; population-level only).

### C3R00-03 | MAJOR | "Self-registered", AI-set and externally untimestamped protocol presented as a pre-specified test
- Location: Abstract Methods ("self-registered protocol"), Sections 2.1 and 4 limitations.
- Evidence: the protocol is a file in a git repository, not in a registry; hypotheses and the 1 pp / 10% thresholds were proposed by the AI assistant with no external benchmark; an amendment was written after primary results; a large fraction of reported analyses is post hoc. The abstract's phrase "the pre-specified 10% threshold was not reached" and "H1 not supported" read as a confirmatory result.
- Why it matters: "registered" implies an independent time-stamp (Frontiers/CONSORT-style readers will assume a registry). Git history is rewritable. The 10% cut-off is arbitrary, so the confirmatory verdict is only as strong as the cut-off.
- Fix: replace "self-registered" in the abstract by "a protocol committed to a version-controlled repository without external time-stamping"; deposit the protocol on OSF before submission with a real timestamp (checklist item 7) or drop the confirmatory wording; justify 1 pp and 10% by the sampling-noise benchmark or present the work as descriptive.
- New analysis: no.

### C3R00-04 | MODERATE | Title and abstract conclusion are stronger than the evidence
- Location: Title ("mostly stable"), Abstract Conclusions ("almost all changes were smaller than the year-on-year change the data can reliably detect").
- Evidence: 1.6% is conditional on the 8,894 cells that survived; the 498 withdrawn cells (5.3%) are exactly where change is most likely and are excluded from the denominator. Counting withdrawals gives 6.9% overall and 11.6% for 2014-2017, above the 10% threshold. Section 3.1 itself says the minimum-detectable-change comparison "is only a yardstick of scale" (a revision of one year's estimate is not sampling noise between two years), yet the abstract uses it as the conclusion.
- Why it matters: readers of title and abstract only will conclude that older data are reliable; the paper's own data say 2014-2017 estimates are not.
- Fix: put the withdrawal rate in the Results sentence of the abstract's conclusion; drop the MDC statement from the abstract or reword as sampling context; consider "mostly unchanged where still published".
- New analysis: no.

### C3R00-05 | MODERATE | Final conclusion contradicts Figure 2C and Section 3.1
- Location: Discussion last sentence ("in data years before 2018"); Section 3.1 period shares; Figure 2C.
- Evidence: 2014-2017 cells 2.6% revised and 2018-2020 cells 2.2%; Figure 2C shows 1.6% (2018), 2.4% (2019) and 2.6% (2020), and the drop occurs at 2021. The concentration is by release exposure (releases up to 2021), not "before 2018".
- Fix: replace with "data years up to 2020"; check the abstract and discussion for the same slip.
- New analysis: no.

### C3R00-06 | MODERATE | Forecasting arm (H2) is a design failure that dilutes a descriptive paper
- Location: Sections 2.6 and 3.4, Abstract Results, Supplementary Figure S3, Table S6.
- Evidence: H2 was untestable by design (test and external targets scarcely revised; positive control shows detection only at revision rates not observed); tuning budgets unequal (1 to 12 configurations); the exploratory exposed-period comparison reuses tuning targets; 8 of 12 comparisons are significantly worse than persistence; the one significant contrast is 0.012 pp.
- Why it matters: half of the stated hypotheses is "inconclusive", the text on it is dense and the main results sit in the supplement.
- Fix: shorten to a paragraph in the main text with one main-text table of the exposed-period results, or move H2 wholly to the supplement and frame the paper as H1-only with H2 reported as an inconclusive secondary.
- New analysis: no.

### C3R00-07 | MODERATE | Main-text content depends on supplements; weak figures; no participant flow
- Location: Figures 1-2, Table 4, Supplementary Text S1 and Table S2.
- Evidence: the headline "3 of 146 exceed the minimum detectable change" and all forecast results are supplement-only. Figure 1 is a generic box diagram with no data and a misaligned arrow; the RECORD checklist cites Table 1/Figure 1 as the flow although the 9,392 to 8,894 flow and withdrawal causes are only prose. Table 4 mixes unrelated analyses (maps, FWD-AMR, noise). Figure 2C joins years with a line and no uncertainty; the FWD-AMR window is "2019-2021" in Figure 1 but "2019-2020" in Table 4.
- Fix: replace Figure 1 with a cell-flow diagram (9,392 cells, withdrawal causes, 8,894 retained); split Table 4; give the MDC result a main-text table row; use points with intervals in Figure 2C; harmonise the FWD-AMR years.
- New analysis: no.

### C3R00-08 | MODERATE | Results and abstract are hard to read
- Location: Abstract (345 words excluding labels, 351 with; Frontiers limit NOT FOUND in the guideline file, 350 is common); Section 3.1 (a single paragraph of roughly 900 words and more than 60 figures); Section 2.4.
- Evidence: the abstract carries nested CIs, a post hoc breakdown and a withdrawn-cell composite; Section 3.1 stacks main, sensitivity and post hoc results without sub-headings.
- Fix: abstract to at most 300 words with 4-5 headline numbers; split 3.1 into sub-headings (primary result, withdrawn cells, sensitivity and alternatives, by period); move alternative-margin numbers to Table 2.
- New analysis: no.

### C3R00-09 | MODERATE | Citations not verified against full text; padding references
- Location: Introduction paragraphs 1-2; references 14, 15, 24-26; author checklist items 15, 18, 24.
- Evidence: 8 references uncheckable from abstracts and 4 with no retrievable abstract; PARTIAL support for 13 sentence-reference pairs before rewording. Several references (GLOBOCAN revisions, European fiscal statistics, economic data vintages, EHR pilots) are analogies, not evidence on AMR. The EUCAST "I" redefinition (14, 15) underpins the breakpoint explanation.
- Why it matters: "grounding in existing literature" is a VALID criterion; unverified support for a key mechanism is a rejection ground if a reviewer checks.
- Fix: verify the 12 flagged references from full text and drop any that do not support the sentence; cut at least the fiscal and cancer analogies to one sentence.
- New analysis: no.

### C3R00-10 | MODERATE | Literature-search claim of novelty is not reproducible
- Location: Introduction last paragraph, Section 4 ("search screening counts were not recorded"), Supplementary Table S2.
- Evidence: the novelty claim ("no study quantified...") rests on searches run on the day of submission with no hit counts or screening log.
- Fix: rerun with recorded query strings, hit counts and the screening decision per hit; state what grey literature (ECDC/Eurosurveillance notes on data updates) was checked.
- New analysis: no.

### C3R00-11 | MINOR | RECORD checklist locations are coarse and miss missing-data handling
- Location: Supplementary File S1.
- Evidence: locations are section numbers only (no page/line numbers); STROBE item 12(c) missing data (withdrawn cells, 58 cells published only later, UK data to 2019) is not mapped; item 6 maps to "cells" although 6.1 asks about selection algorithms.
- Fix: add line numbers once the manuscript has them and map 12(c) to Section 3.1.
- New analysis: no.

### C3R00-12 | MINOR | Submission formatting does not meet Frontiers rules
- Location: manuscript/Final_Manuscript.docx.
- Evidence: no line numbering in the section properties (Frontiers requires page and line numbers); 1.25 in side margins; running title and 28-word title (title advice: concise; length limit NOT FOUND); keyword "breakpoints" is not a study variable; many non-standard abbreviations (SA1-SA7, R1/R2/R3, MDC, pp, %R).
- Fix: apply the Frontiers Word template; trim the title (e.g. "Stability of published European AMR surveillance estimates across annual releases, 2014-2024"); define abbreviations once; remove the unused keyword.
- New analysis: no.

### C3R00-13 | MINOR | AI disclosure lacks retained-record statement
- Location: Generative AI statement, Section 2.1.
- Evidence: Frontiers asks authors to retain prompts, outputs and verification records and encourages uploading them; the manuscript describes AI-simulated reviews that shaped the post hoc analyses but does not say where the review text can be inspected. (Model/version placeholder is covered in C3R00-01.)
- Fix: add one sentence that the review texts and revision log are in the repository and cite the commit; consider uploading them as supplementary material.
- New analysis: no.

## Scores (1-10)
- Novelty: 5
- Rigour: 5
- Statistics: 6
- Reproducibility: 7
- Clarity: 5
- Journal fit: 6

## Recommendation
Major revision (return to authors before reviewer assignment). Do not send to review until C3R00-01, -02 and -03 are resolved. I raised 3 MAJOR and 7 MODERATE issues; no FATAL issue, because scope, article type, word and display-item limits are met and the data and code are open.

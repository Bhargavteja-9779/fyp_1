# Review R09: writing and presentation (Frontiers in Public Health, Original Research)

Reviewer role: structure, terminology, figures/tables, title/abstract, Frontiers formatting, phrasing, citation spot-check, RECORD checklist.

## Summary of the paper
The authors retrieved every archived annual EARS-Net release from the ECDC Surveillance Atlas (2014-2025) and compared first-release with latest-release country-level percentages resistant (%R) for data years 2014-2024. About 90% of 8,894 comparable estimates were unchanged and 1.6% moved by more than 1 pp, with changes concentrated in two Pseudomonas aeruginosa indicators and at the 2019 and 2021 releases. First- versus latest-release data barely affected emulated trend classifications or one-year-ahead forecast accuracy (seven models, none clearly better than persistence), and binomial sampling explains roughly a third to a half of year-on-year variance (median minimum detectable change 5.4 pp). The science is competently reported and the numbers I cross-checked (cell flow 9,392 -> 498 + 8,894; withdrawal causes sum to 498; Figure 4 counts sum to 6,578 with 41 reclassified = 0.6%; Table 1 sums to 9,392) are internally consistent. My concerns are the framing and wording (review-stage language, "pre-registered", "real-time"), citation fit for several sentences, dense Methods/Results, table and figure readability, and unfinished submission elements.

## Tool output
`python3 scripts/style_lint.py`: "sentences 172, mean length 27.8, SD 17.1; em dashes 0 / style_lint: OK". Lint is clean, but note it measures sentence-length statistics and dashes only; it does not catch the terminology and framing problems below. Manual counts: abstract 326 words, single paragraph (limit 350 met); title 16 words; main text (Introduction to Discussion) about 4,000 words (limit 12,000); 7 keywords (5-8 required). No banned or buzz phrases found ("novel", "crucial", "landscape", "delve", "highlight", "underscore", "leverage", "comprehensive" are all absent); "significant" appears twice and "robust" twice, in appropriate statistical senses. "revis*" occurs 69 times, which is high but inherent to the topic.

## Issues

**R09-01 | MAJOR | Abstract, Sections 1, 2.4, 2.5, 2.6, 4 | Process narration of an internal "peer review" in a first-submission manuscript.**
Evidence: "analyses added after the primary results or during review are labelled as such" (Abstract); "during peer review (per-indicator and per-release breakdowns, withdrawal causes and alternative margins)" (Section 1); "During review we added ..." (2.4, 2.5, 2.6); "several analyses were added after the primary results or during review" (Section 4); "review-stage analyses" (2.3).
Why it matters: this paper has not been peer reviewed. Readers and editors will read "during peer review" as a claim about a prior journal review, which is false or at best confusing; it also clutters the Methods with project history.
Fix: replace every "during review / review-stage" by "post hoc (added after the primary results)" or "exploratory", state once in 2.1 that these analyses are listed in Supplementary Table S1, and delete the history from the Abstract. No new analysis.

**R09-02 | MAJOR | Abstract, Section 1 ("four pre-registered questions"), 3.2 ("pre-registered 10% threshold") vs Section 2.1 | "Pre-registered" overclaims.**
Evidence: 2.1 itself says "The protocol was self-registered rather than deposited in an independent registry", and Section 4 lists self-registration as a limitation.
Why it matters: "pre-registered" conventionally implies a time-stamped independent registry (OSF, etc.); a reviewer will treat the abstract wording as overclaiming, and Frontiers checks for this kind of mismatch.
Fix: use "pre-specified in a version-controlled protocol (self-registered; commit history in Supplementary Table S1)" in the Abstract, Introduction and Results; reserve "pre-registered" for nothing, or deposit the protocol in OSF with its original timestamp before submission. No new analysis.

**R09-03 | MODERATE | Throughout (Abstract, 2.5, 2.6, Figures 3-4, Table 4) | "Real time" is a misnomer for first-release annual data.**
Evidence: "real-time trend assessments", "real-time (R1)"; the first release for data year t is published roughly 11 months after the year ends, and the "real-time" trend window is v-3 to v from a release already published.
Why it matters: forecasting/nowcasting readers (the real-reviewer pattern "validation does not match intended use") will expect a simulated real-time pipeline with delays; the paper actually compares "as first published" with "as later revised". The mixed use of "real time" (4 times), "real-time" (14), "first-release" (15) and "revised"/"latest" also leaves several labels for the same contrast.
Fix: define once "first-release (as first published) versus latest-release data" and use "first-release" everywhere (R1 = first-release, R2 = latest-release); if "real-time" is kept, say in 2.1 that it means "data available at first publication". Pure wording; no new analysis.

**R09-04 | MODERATE | 2.3, 2.4, Results, Discussion, Abstract | Unit and outcome vocabulary is not fixed.**
Evidence: the same object is called "cell", "estimate", "indicator" (Abstract: "two P. aeruginosa indicators ... 26% of estimates"), "group", "series", "combination", "combined-resistance cells"; "absent from the latest release" (Abstract, 3.1), "withdrawn" (2.4, Supplementary File S3), "removed" (Discussion), "discontinued"; "resistant" / "%R" / "resistance" / "non-susceptible (I+R)" / "non-wild-type" for different quantities, with %I+R and the S. pneumoniae non-wild-type measure introduced without a statement of how they differ from %R.
Why it matters: the headline contrast (two P. aeruginosa indicators vs the rest) depends on readers knowing that an "indicator" is a pathogen-antimicrobial group and a "cell" is a country-year within it.
Fix: add a 4-row glossary in 2.3 (cell = country x group x data year, an estimate = the %R in a cell; indicator = pathogen-antimicrobial group; withdrawn = present in first but not latest release; non-susceptible = I+R); then use only these words. Say "percentage resistant" (not "resistance") when meaning %R. Wording only.

**R09-05 | MODERATE | Abstract | Abstract is unstructured, omits key intervals, and uses vague quantifiers.**
Evidence: no IMRAD signposting although Frontiers advises a structured single paragraph; "89.6% unchanged", "5.3% absent", "77% of large revisions", "at most 0.013 pp", "5.4 pp" carry no CI (the 5.4 pp has an IQR in the text, not in the abstract); "between about a third and a half of the variance" hides the actual 36% (95% CI 29 to 45) and 50% (42 to 57); "CI" and "pp" abbreviations are minimal but "pp" is defined only inline; the result that 8 of 12 model-period comparisons were less accurate than persistence (3.4) is absent, while "no model was detectably more accurate" is stated; no design word ("retrospective") or conclusion about generalisability; the limitation that the replication stream rests on one re-extraction is absent.
Why it matters: the abstract is the part most readers use; numbers without intervals contradict the paper's own estimation-first stance.
Fix: add run-in labels (Background, Methods, Results, Conclusions) within one paragraph; give CIs for 89.6%, 5.3%, 77%, and the 36%/50% shares; replace "between about a third and a half" with the two numbers; add the 8/12 result in one clause; keep within 350 words (currently 326; trim the protocol sentence to make room). Wording only.

**R09-06 | MODERATE | Title | Title is accurate but under-informative and misses the main searchable term.**
Evidence: "Between-release stability of country-level antimicrobial resistance estimates in Europe: an analysis of archived surveillance releases, 2014-2025" (16 words). It omits "EARS-Net" (the term users search), omits the second and third objectives (trend, forecast evaluation, sampling variation), says "an analysis of ..." (Frontiers discourages empty descriptors), and "2014-2025" conflicts with primary data years 2014-2024.
Fix (example, 19 words): "Between-release revisions of EARS-Net antimicrobial resistance percentages in Europe, 2014-2025: effects on trend assessment, forecast evaluation and detectable change". If a result is preferred: "Published EARS-Net resistance estimates are mostly stable between releases, but revisions cluster in two indicators". Add "EARS-Net" to keywords (currently 7; one more allowed). Wording only.

**R09-07 | MAJOR | Section 4 paragraph 2 (refs 13, 14, in manuscript numbering) | Mechanism sentence is not supported by the cited papers.**
Evidence: "The downward revisions of P. aeruginosa piperacillin-tazobactam resistance coincided with releases that followed EUCAST's redefinition of the intermediate category and subsequent breakpoint changes for P. aeruginosa (13, 14)". Ref 13 (Kahlmeter, Clin Microbiol Infect 2017) is a short editorial about a proposal to change the "I" category; PubMed holds no abstract and it says nothing about P. aeruginosa or EARS-Net. Ref 14 (Aupaix 2024) is a short laboratory letter on the impact of "susceptible, increased exposure" on AST evaluation, again with no P. aeruginosa-specific breakpoint evidence (matrix.csv gap column: "link to national/EU aggregate %R series not shown"). The same two papers plus refs 15-16 are used in the Introduction for "laboratories report late, national networks change composition, earlier submissions are corrected, and interpretive criteria change", of which only the last is addressed by any of the four (Brown 2015 on EUCAST adoption, Cusack 2019 on CLSI-EUCAST discrepancies).
Why it matters: the Discussion's only explanatory hypothesis for the paper's main finding rests on references that do not show the claim; a reviewer who checks will downgrade trust in the whole reference list.
Fix: cite an authoritative source for the actual P. aeruginosa piperacillin-tazobactam breakpoint change (EUCAST breakpoint tables/change log, or ECDC/EARS-Net technical documentation), say explicitly that the link is a hypothesis, and split the Introduction sentence so that each clause has a reference that addresses it (late reporting/composition/correction: ECDC or EARS-Net methodology; interpretive criteria: 13, 15, 16). No new analysis.

**R09-08 | MODERATE | Sections 1, 4 (refs 10, 12, 20-26, 36) | Further citation-fit problems from the 20-citation spot-check.**
Checked against matrix.csv and PubMed abstracts (manuscript numbering):
- Ref 1 Murray, 2 Cassini, 3 Naghavi: support the burden sentence; Cassini supports concentration of burden in few combinations. OK.
- Ref 4 Simonsen: general EARS-Net overview; the specific details cited to it in 2.2 (first isolate per patient and year, blood and CSF only, eight species, %R definition) are not in the matrix and should cite ECDC's EARS-Net protocol/report instead. Weak.
- Ref 5 ECDC Atlas: dataset; fine.
- Ref 9 Giske 2026 (EU 2030 targets): supports "targets" and that resistance is reported as incidence. OK.
- Ref 10 Hogberg 2026: PubMed abstract is a survey of national antimicrobial CONSUMPTION and stewardship targets (ESAC-Net). It is cited with ref 9 for "the 2030 targets are expressed as incidence rather than as percentages" (Section 4). Does not support that sentence.
- Ref 12 OECD 2023: matrix notes "content not verified by us"; remove or verify before citing.
- Refs 20-24 for "Forecasting studies of European AMR data have used a single data version": Colson 2019 is an expert-judgement elicitation for four European countries; Alvarez-Uria 2018 is a global ResistanceMap model; Hashiguchi covers OECD/EU/G20. None of the abstracts says which data vintage was used (matrix gap column: "abstract does not state vintage-aware evaluation"), so this is an inference about absence, stated as fact. Reword to "none of these studies reports whether data vintage was considered" and cite only those that analysed European data.
- Ref 24 Jeffrey 2020: abstract (Europe 2012-2016) says the naive model was consistently most accurate; supports the Discussion sentence. OK.
- Ref 25 Gagliotti 2021: within-release trend analysis; supports. OK.
- Ref 26 Karagiannidou 2023: a Greek hospital-laboratory survey of testing and reporting practices, not an analysis of EARS-Net representativeness as the Introduction implies. Reword ("testing and reporting practices behind national data").
- Ref 27 Kalanxhi 2021: US Surveillance Network data; abstract does show cluster-robust CIs perform better than independence-based CIs, so it supports the clustering statement but note it is US laboratory data.
- Ref 34 Wolffram, 35 Mellor: nowcasting of weekly/daily reporting delays; support "recent counts routinely revised". OK.
- Ref 36 Sarhan 2025: assessment of GLASS-AMR in WHO's Eastern Mediterranean Region only, cited for GLASS data quality in general. Say "in the Eastern Mediterranean Region" or find a global GLASS source.
- Refs 17 Croushore, 28 Armitage, 29 Hyndman, 33 Field: standard methods references, appropriate (Hyndman-Khandakar uses AICc with KPSS differencing, so "AIC" in 2.6 should say what was actually done).
Fix: as above. No new analysis.

**R09-09 | MODERATE | Tables 1-5 | Table readability and consistency.**
Evidence: Table 2 has 10 columns and a row label "Primary (last version per year, n >= 10, 4-year window) (S4 = column > 2 pp)" that is cryptic; the S2 row has blank trend columns; Table 4 has 15 columns (MAE R1/R2/R3, RMSE R1/R2, seed SD, WIS, two coverage columns) and cannot be read at 8 pt on one page; Table 3 gives CIs only for the first rows, mixes decimals ("1.7", "1", "0.9", "0.0") and the second period has no CI; Table 5 mixes "% of cells", "rho", "kappa" and "pp" in a single Result column with inconsistent CI formats ("(0.3 to 0.8) %" vs "36% (29 to 45%)"); Table 1 is cited (3.1) for the cell flow 9,392 -> 498 absent -> 8,894 but contains neither the absent count nor the 8,894.
Fix: move Table 4 interval/coverage/seed/RMSE columns to a supplementary table and keep Set, Model, n, MAE R1, MAE R2, R2-R1 (95% CI), model minus persistence (95% CI); split Table 2 into primary-results and sensitivity-analysis tables with plain-language row labels; format all proportions to one decimal and all CIs as "x (y to z)"; add absent and analysed counts to Table 1 (or a flow row); split Table 5 into three small tables or add a column for the metric. No new analysis.

**R09-10 | MODERATE | Figures 1-5 (all PNG/TIFF viewed) | Figure design and caption problems.**
- Fig 1 (design): the single arrow from "Cells" ends between the second and third analysis boxes, so it does not show that all four analyses derive from the same cells; the diagram lists topics but not the first/latest release logic, the 10-isolate filter or numbers (9,392 -> 8,894), which the cell flow needs (RECORD item 13 relies on it). No panel/legend for colours.
- Fig 2: panel B (percentage of cells by pathogen) has no n or CI; the pathogen order is by revision rate but the key finding is groups (two indicators), not pathogens, so the panel hides the main message that Table 3 carries; panel C plots a point per data year without noting the smaller number of releases after 2020; axis tick for 2024 absent; histogram bins are coarse and in A the log axis makes the central spike look tiny (state in caption that the ±1 pp band holds 98.4%).
- Fig 3: unpaired CIs overlap almost completely for all models and regimes, so the figure conveys nothing the paired Fig 5B does not; consider dropping or showing difference from persistence.
- Fig 3 vs Fig 5B reuse the same blue/orange for different variables (R1/R2 in Fig 3, locked test/external in Fig 5B), a known source of misreading; use different palettes.
- Fig 4: confusion matrix has no panel title or percentage normalisation; fine for counts but caption should state the agreement (99.4%) and the three off-diagonal cells that matter (11/14/9/6).
- Fig 5A: single bars with no uncertainty and the quartile boundaries (isolate counts) are not given; the dashed-margin label "±0.1 pp margin" in 5B sits cropped at the top edge.
- Format: TIFFs are RGBA, 300 dpi; Frontiers requires RGB (the alpha channel can trigger rejection at production). Widths (2151 px = 182 mm; 922 px = 78 mm) are within 85/180 mm. Panel labels A/B in Figure 3 are embedded in the image titles ("A Locked test"); Frontiers asks for panels labelled without embedding over the image. No alt text provided though encouraged.
Fix: as above; regenerate figures from existing results, no new analysis.

**R09-11 | MODERATE | Sections 2.4, 2.6, 3.1 | Dense paragraphs and Methods mixed with limitations.**
Evidence: Section 2.6 is about 400 words in one paragraph covering seven models, three regimes, tuning, test locking, intervals, missing-year handling, AIC approximations, model combinations and multiple-comparison families; 2.4 is a single paragraph listing 12 outcomes; 3.1 packs roughly 25 numbers into one paragraph; limitations are scattered ("Series could contain missing years ... AIC, which is approximate. Combinations of models were not evaluated." in Methods; "Because recent targets have had little time to be revised, H2 had limited scope" in Methods). Frontiers Methods must allow replication, but readers are told what to think before results.
Fix: split 2.6 into 2.6 (models), 2.7 (regimes and evaluation design), with limitations moved to Section 4; use a table for the 12 pre-specified vs post hoc outcomes; break 3.1 into "withdrawn cells", "revision size", "sensitivity to margin". Wording and structure only.

**R09-12 | MODERATE | Section 3.2, penultimate sentence | Statement is internally unclear and appears to contradict its conclusion.**
Evidence: "the mean year-on-year change in P. aeruginosa piperacillin-tazobactam resistance from 2019 to 2020 was +0.9 pp (range across transitions -1.6 to +0.9 pp; other pathogens +0.6 pp), so no distinct step at the time of the EUCAST changes was visible". The 2019-2020 value equals the upper end of the range, i.e. the largest transition, yet the conclusion is "no distinct step". The comparison "other pathogens +0.6" also lacks a unit of comparison (which transition, which pathogens).
Fix: rewrite with explicit numbers per transition (or a supplementary figure), and state what was expected under the EUCAST-change hypothesis. Wording; possibly one extra descriptive table from existing results.

**R09-13 | MODERATE | Whole manuscript and supplement | Label collisions: "S1-S7" used for both sensitivity analyses and supplementary items.**
Evidence: "in sensitivity analysis S1, the first [version]", "S4 = column > 2 pp", "S5, 0.6%", "(S2)" for historical years, alongside "Supplementary Table S1" (deviations), "Supplementary Table S2" (searches), "Supplementary Table S3" (revision correlates), "Supplementary Table S4" (release transitions), "Supplementary Table S5" (minimum detectable change lookup), "Supplementary File S2" (RECORD checklist, but the checklist file title says "Supplementary File 2"), "Supplementary File S3" (withdrawn cells, file name withdrawn_cells.csv). A reader seeing "S4" cannot tell whether it is the 2 pp sensitivity analysis or the release-transition table.
Fix: rename sensitivity analyses SA1-SA7 (or Sens-1...), and name supplements consistently (Supplementary Table S1-S5, Supplementary File S1-S2) with one numbering sequence. Wording only.

**R09-14 | MODERATE | Front/back matter | Frontiers formatting gaps and submission placeholders.**
Evidence against author_guidelines.md: (a) manuscript lacks title-page author list, affiliations, corresponding author; (b) word count and number of figures/tables should appear on the first page (not present; about 4,000 main-text words, 5 figures, 5 tables); (c) 200-word scope/contribution statement not prepared; (d) placeholders remain: repository DOI in the Data availability statement, ethics confirmation, CRediT, funding, conflict of interest, and the generative-AI statement ("model and version to be stated"): the guideline requires name, version, model and source in Acknowledgements and Methods; 2.9 gives only "Claude, Anthropic"; (e) reference style is a hybrid (Vancouver numbering, but journal/volume format "2022;399(10325):629-655" rather than Frontiers' "Lancet (2022) 399:629-655"; confirm which style Frontiers in Public Health requires; several entries lack page numbers or article numbers; ECDC Atlas entry lacks a version); (f) Discussion has no future directions despite the guideline; (g) abstract is not structured; (h) Ethics statement belongs in Methods (present at 2.10) but the wording should follow the auto-generated style; (i) Figures must be RGB (see R09-10); (j) no alt text.
Fix: complete the placeholders and add the items above; confirm reference style with the Frontiers help centre. No new analysis.

**R09-15 | MODERATE | Section 4 paragraphs 4 and 5 | Comparative claim and advice not fully supported.**
Evidence: "Sampling variation matters more than revision for most indicators" compares two different quantities (the variance share of year-on-year change vs the proportion of estimates revised by more than 1 pp), on different populations; the revisions measured here cannot be added to sampling variance on any common scale. The advice that "users can generally rely on the latest published figures" while recommending users check between releases is partly circular: the study shows first-release values are also mostly reliable.
Fix: either put both on a common scale (e.g. compare the 99th percentile absolute revision, 1.81 pp, with the median minimum detectable change 5.4 pp, which is already available) or soften to "for most indicators, the median minimum detectable change (5.4 pp) is larger than almost all revisions (99th percentile 1.8 pp)". Rewrite the recommendation as concrete user guidance. Uses existing results; no new analysis.

**R09-16 | MINOR | 2.2 and throughout | Release labelling is potentially confusing.**
Evidence: "a release is labelled by its most recent data year", yet "2025 release" and "data year 2025" and "targets 2024-2025" are mixed; ECDC annual reports are usually named for the publication year covering the previous data year, so readers may map "2019 release" to a different report. Primary data years are 2014-2024 while the title and abstract say 2014-2025.
Fix: add a 12-row mini table (release label, ECDC report year, last data year, n cells) to Supplementary Table S1 or Table 1; make the title/abstract state "data years 2014-2024 (releases 2014-2025)".

**R09-17 | MINOR | Section 3.2 and 4 | Repetition.**
Evidence: "country-level aggregates cannot distinguish it from other corrections. Aggregated data cannot confirm this mechanism" (consecutive sentences in 4, paragraph 2), plus "Mechanisms could not be separated in aggregated data" in the limitations. Also Section 3.4 repeats "H2 was not supported" and Section 4 paragraph 1 re-lists results already in Results.
Fix: say it once, and shorten the first Discussion paragraph to the three key findings.

**R09-18 | MINOR | RECORD checklist (supplementary/RECORD_checklist.md) | Mostly complete, a few entries overstate.**
All 22 STROBE items and RECORD 1.1-1.3, 6.1-6.3, 7.1, 12.1-12.3, 13.1, 19.1 and 22.1 are listed and section numbers 2.1-2.10, 3.1-3.6, 4 match the current manuscript. Weaknesses: (1) RECORD 12.1 points to 2.2 for "extent of investigator access" but 2.2 does not say so explicitly; (2) RECORD 22.1 points to the Data availability statement, which still contains a placeholder DOI, so it is currently unmet; (3) RECORD 19.1 points generically to "Section 4 (limitations)" although only the archive-completeness limitation fits; (4) RECORD 1.1/1.2 refer to a title wording ("antimicrobial resistance surveillance estimates") that differs from the actual title; (5) locations are section-level only, while Frontiers/EQUATOR expects page or line numbers; (6) item 12(e) sensitivity analyses and item 16(b) category boundaries are covered only implicitly; (7) file title "Supplementary File 2" vs "File S2" (see R09-13).
Fix: add one sentence to 2.2 on investigator access, fill the repository DOI, update 1.1/1.2 text, add line numbers once the final PDF exists.

## Items checked and found acceptable
Abstract length and single paragraph; title length (16 words); 7 keywords; section order (Abstract, Introduction, Materials and Methods, Results, Discussion) and numbered subheadings in Methods and Results with an unsubdivided Introduction; figure and table citations in numerical order; captions at the end; no footnotes; no em dashes; no promotional phrases; internally consistent counts in the sections I cross-checked.

## Is a new analysis needed?
No. All issues are editorial or presentational; R09-12 and R09-15 can use existing result files.

## Counts
MAJOR 3 (R09-01, R09-02, R09-07); MODERATE 12 (R09-03 to R09-06, R09-08 to R09-15); MINOR 3 (R09-16 to R09-18).

## Scores (1-10)
- Novelty: 6
- Rigour: 7
- Statistics: 7
- Reproducibility: 7 (repository DOI placeholder, otherwise strong)
- Clarity: 5
- Journal fit: 6

## Recommendation
Major revision (writing, framing and citation-fit issues; no new data needed).

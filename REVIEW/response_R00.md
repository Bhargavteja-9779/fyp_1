# Response to review R0 (editor desk check)
All changes are in the commit tagged review-R0. Numbers come from results/ via scripts/manuscript_values.py; new analyses in scripts/extra_analyses.py -> results/extra_r0.json.

| Issue | Response | Change |
|---|---|---|
| R0-01 FATAL placeholders | Author-only items (names, affiliations, CRediT, funding, conflicts, repository DOI, institutional ethics confirmation) cannot be completed by the analysts; all are explicit placeholders and listed in manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. Ethics statement now in Frontiers' standard wording. Word count is reported at build. | Statements rewritten; human items flagged |
| R0-02 MAJOR AI disclosure | Full disclosure (tool, purpose, verification) in the Generative AI statement, Methods 2.9 and Acknowledgments; model/version must be inserted by authors (checklist item 9). Internal file reference removed. | Text |
| R0-03 MAJOR overstated headline | Withdrawn cells now reported in Abstract, 2.3 and 3.1 (498 cells, 69% S. pneumoniae); S2, S4, S6, S7 reported in 3.1 and Discussion; "almost never" replaced by "rarely" with qualifications. | New analysis (flow, withdrawn by pathogen) |
| R0-04 MAJOR noise interpretation | Reworded: about half of the variance of year-on-year change is attributable to sampling (new quantity, Methods 2.8); "compatible with chance" claims removed. | New quantity |
| R0-05 MAJOR causal title | New title: "Reliability of first-release antimicrobial resistance surveillance estimates in Europe: an analysis of archived annual releases, 2014–2025". Conclusions reworded without causal contrast. | Title, conclusions |
| R0-06 MAJOR pre-registration | H1 and H2 stated in 2.1 and reported as not supported in 3.1, 3.4, Abstract and Discussion; registration in a version-controlled repository disclosed as a limitation; amendment timing stated. Independent OSF deposit recommended to authors (checklist item 7). | Text |
| R0-07 MODERATE unreported pre-registered analyses | R3, RMSE, seed SD now reported (3.4, Table 4); S4 reported (2.4, 3.1); I-category description reported (3.2) with the data limitation; model implementation added to Table S1 (D8, D9). | Table 4 columns, text |
| R0-08 MODERATE 2025 targets / pairing | 2025 identity disclosed (2.6); 2024-only external contrast reported; contrasts expressed relative to persistence MAE; Table 4 caption explains paired vs unpaired. | New analysis |
| R0-09 MODERATE counts | Cell flow reconciled (2.3, 3.1, Table 1 caption): first-release cells, withdrawn cells, primary cells; group and country counts at each stage. | New flow numbers |
| R0-10 MODERATE 2019 claim / priors / EUCAST date | Abstract no longer claims 2019 concentration; adjusted association explained in 3.2; priors stated (2.4); EUCAST dates made consistent (2019 redefinition; later breakpoint changes). | Text |
| R0-11 MODERATE replication overstated | Replication compared with one-year EARS-Net revisions and described as "consistent within a short archive". | Text |
| R0-12 MODERATE archive semantics / uncited mechanisms | Archive semantics described (2.2); uncited claim about pre-publication validation removed. | Text |
| R0-13 MODERATE forecast generalisation | Conclusions limited to one-year horizons and annual series; COVID-19 test period noted. | Text |
| R0-14 MINOR references | Corporate authors and HTML fixed in the formatter; all references re-verified via Crossref. | scripts/verify_refs.py |
| R0-15 MINOR figures | Figure 1 relabelled in plain words, not clipped; Figure 5 panel label and legend fixed; legends rewritten. | Figures |
| R0-16 MINOR abstract/title | Single-paragraph abstract; title 16 words. | Text |
| R0-17 MINOR tables | Table headers fixed; captions with abbreviations in DOCX; supplementary numbering S1/S2 consistent. | Tables |
| R0-18 MINOR 13.7 pp statement | Corrected: median in the lowest quartile, not a threshold for a quarter of cells. | Text |
| R0-19 MINOR plagiarism | Similarity report (REVIEW/similarity_report.md): 5 shared 8-grams, organisation names only; no preprint. | Report |

## Second response (after independent verification, REVIEW/verification_R00.md)
| Item | Change |
|---|---|
| R0-04 | Overdispersion sensitivity added (median Pearson dispersion around per-series linear trends; variance share reported as a range from the binomial lower bound); target-year sampling floor for forecast MAE reported; "movement" wording replaced by "variance". |
| R0-06 | Commit hashes and times for protocol v1, amendment registration and results added to Table S1; abstract labels amendment analyses as added after primary results. |
| R0-07 | Table 4 now has MAE for R1, R2, R3, RMSE for R1 and R2, seed SD; Table 2 labels the > 2 pp column as S4; Table S1 adds model implementation details. |
| R0-08 / NEW-01 | Paired model-minus-persistence MAE differences with country-clustered CIs added (Methods 2.6, Results 3.4, Table 4); claim now "no model more accurate; several less accurate". Table 4 caption explains paired vs unpaired values. |
| R0-10 | Frequentist refit (logistic regression, country-clustered SE) added to Table 3 and Results 3.2; collinearity reported (r); text now states the correlates are imprecise and model-dependent. |
| R0-14 | Misplaced citations removed from the generalisability sentence; citation wording for refs on representativeness adjusted. An ECDC EARS-Net web page could not be machine-verified (HTTP 429) and was therefore not cited. |
| R0-15 | Figure 1 redrawn (no clipping, plain labels). |
| R0-16 | Abstract is a single paragraph of 338 words (Frontiers limit 350); run-in headings are not required by the guidelines extracted — justified. |
| R0-17 | Table captions are in the DOCX; Table 5 labels without pipes; RECORD checklist updated to the new title and sections. |
| NEW-02 | Stale value removed from manuscript_values.json (the 9,881 figure in extra_r0.json is the count before requiring a published %R and is not used). |
| NEW-03 | Internal wording removed from Table S1. |
| NEW-04 | "Not supported" used throughout; evaluative wording removed. |
| NEW-05 | Discussion states that the older-year difference is consistent with longer exposure to revision. |
| NEW-06 | RECORD checklist updated. |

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

# Author verification checklist (must be completed by the human authors before submission)
The analyses, references and text were produced with the help of an AI assistant. Human authors are fully accountable for everything below.

1. Journal metrics: confirm in Clarivate JCR that Frontiers in Public Health is Q1 in at least one category (public mirror reported 83.1 percentile, PEOH) and that it is not on hold in Web of Science (Master Journal List, ISSN 2296-2565).
2. Fees: APC CHF 3,150 (A-type); check waivers/institutional agreements.
3. Author guidelines: re-check items marked NOT FOUND in journal_selection/author_guidelines.md (abstract word limit, title length, running title, reference style, figure limits).
4. Data reuse: confirm ECDC's current reuse/copyright wording for Surveillance Atlas data and adapt the Data availability statement.
5. Ethics: confirm with your institution that no ethics review is needed for public aggregated data.
6. Reproduce: run README steps (get_data, run_all, a4_stats, collect_results, make_tables, make_figures, build_manuscript) and confirm numbers match.
7. Pre-registration: optionally deposit experiments/PREREGISTRATION.md (with its git history) on OSF; state the timestamps honestly (the amendment was registered after primary results).
8. References: spot-check every reference in manuscript/references/verification.csv against the publisher page; confirm each citation supports the sentence where it is used.
9. Generative AI statement: complete it in Frontiers' required form, naming the tool (Claude, Anthropic), model/version used, purpose (code, analysis, reference retrieval, drafting) and how outputs were verified.
10. Authorship, CRediT roles, affiliations, funding, conflicts of interest: complete all placeholders.
11. Code deposit: archive the repository on Zenodo and insert the DOI in the Data availability statement.
12. Suggested reviewers in the cover letter: choose people without conflicts.
13. Read the whole manuscript for clinical/epidemiological accuracy (breakpoint statements about P. aeruginosa and EUCAST 2019/2020 in particular).
14. Confirm no simultaneous submission elsewhere.
15. Citations whose support could not be checked from abstracts (manuscript/references/claim_check.csv, verdict UNCHECKABLE: editorials, letters, classic papers, the ECDC Atlas) must be checked against full text, in particular the EUCAST 'susceptible, increased exposure' references used in the Introduction and Discussion.
16. Generative-AI disclosure: the internal reviews described in the manuscript were simulated by an AI assistant; make sure this is stated in the submission system as Frontiers requires.
17. Run a full-text similarity check (e.g. iThenticate) before submission; REVIEW/similarity_report.md covers only abstracts of cited papers.
18. manuscript/references/claim_check.csv (abstract-based) was re-run on the current text on 2026-12-03; 8 references remain uncheckable from abstracts and 13 sentence–reference pairs were PARTIAL before rewording; verify against full texts.
19. Title page: add word count, figure/table counts and (if requested by the submission system) a scope statement.
20. Consult ECDC release documentation for the 2019 and 2021 releases (P. aeruginosa piperacillin–tazobactam recalculation; combined-resistance indicator definition) and update the Discussion if it explains the changes.
21. If ECDC's reuse terms allow, deposit a snapshot of the tidy archived data (data/interim/*.csv.gz) with the code on Zenodo, since the Atlas archive may change.
22. Submission system fields: write the 200-word non-technical scope statement ("contribution to the field") and alt text for Figures 1–2; decide whether to post a preprint and state it.
23. Check a sample of archived Atlas values against the annex tables of the corresponding ECDC annual reports (archive integrity could not be verified independently).
24. Verify against full texts the references that had no retrievable abstract in the 4 December 2026 claim check: kahlmeter2017 (EUCAST 'I' redefinition), aupaix2024 (laboratory reporting consequences), croushore2001 (data vintages), cooke2025 (EU 2030 targets).

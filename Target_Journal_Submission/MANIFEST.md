# Submission package (Frontiers in Public Health, Original Research)

## upload/ — files to upload
| File | Purpose |
|---|---|
| Final_Manuscript.docx / .pdf | Main manuscript (built by scripts/build_manuscript.py; PDF rendered by LibreOffice) |
| cover_letter.docx | Cover letter (scripts/make_cover_letter.py) |
| Supplementary_Material.docx | Text S1, Tables S1–S9, RECORD checklist (File S1), Figures S1–S3 |
| Supplementary_File_S2_withdrawn_cells.csv | Cell-level withdrawn-cell data (File S2) |
| fig1_design.tiff, fig2_revisions.tiff | Main figures |

## Rest of the package (repository paths)
- journal_selection/: selected_journal.md, journal_comparison.md, journal_verification.md, author_guidelines.md, timeline_samples/
- manuscript/: AUTHOR_VERIFICATION_CHECKLIST.md (HUMAN items to complete before upload), references/
- code: src/, scripts/, experiments/, tests/, run_all.py, requirements.txt, README.md
- results/: *.json, test_access_log.csv, runs/
- figures/, tables/, supplementary/
- REVIEW/: review_*.md, response_*.md, issues.csv, verification_*.md, similarity_report.md, final_audit.md, rejection_risk.md

## Before uploading (authors)
Complete every item in manuscript/AUTHOR_VERIFICATION_CHECKLIST.md: author names and affiliations, CRediT, funding, competing interests, ethics confirmation, AI model and version, repository/data DOI, ECDC licence, similarity check, suggested reviewers and specialty section in the cover letter. Then rebuild (python scripts/build_manuscript.py; python scripts/make_cover_letter.py) and regenerate upload/.

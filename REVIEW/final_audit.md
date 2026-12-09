# Final consistency audit (K.1)

All manuscript numbers are filled from results files by scripts/manuscript_values.py and checked by scripts/check_numbers.py (OK on the final build). References are verified by DOI or URL (manuscript/references/verification.csv; 0 failures).

| Claim | Evidence (results file) | Analysis script | Table/Figure | Citation |
|---|---|---|---|---|
| 89.6% of 8,894 retained first-release estimates unchanged; 1.6% revised >1 pp (two-way CI 0.4–3.3%) | results/runs/a1a3/.../revision_table.csv.gz, statistics.json, cycle2.json | run_all.py (A1), cycle2_analyses.py | Table 2, Fig 2A | — |
| 498 of 9,392 (5.3%) lost their percentage; composite outcomes | cycle2.json | cycle2_analyses.py | Table 1, File S2 | ecdc_aer2019/2020 |
| Archived values match printed 2018 report for 99.3% of 2,196 values | report_crosscheck.json | report_crosscheck.py | Results 3.1 | ecdc_sar2018 |
| Large revisions concentrated at 2019 and 2021 releases in two P. aeruginosa indicators; 11 of 30,977 steps after 2021 | cycle1.json, cycle3.json | cycle1_analyses.py, cycle3_analyses.py | Table 3, Fig 2B–C, Table S4 | — |
| Series, pooled and country summaries | cycle3b.json | cycle3b_analyses.py | Results 3.1 | — |
| Trend classes changed in 0.6% | statistics.json | run_all.py (A3) | Table 2, Fig S2 | armitage1955 |
| H2 inconclusive; positive control | statistics.json, positive_control.json, cycle3.json | run_all.py (A4), positive_control.py | Table 4, Table S6, Fig S1, S3B | croushore2001 |
| No prior quantification for AMR surveillance | literature/search_log.csv | search_cycle2.py | Table S2 | globocan2026, decastro2013, croushore2011 |

Deviations from the protocol: Table S1 (D1–D26). Open reviewer issues: REVIEW/issues.csv and rejection_risk.md.

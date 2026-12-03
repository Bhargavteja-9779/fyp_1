# Response to R08 (reproduction)
| Issue | Change |
|---|---|
| R08-01/02 MAJOR | Forecasting release predictions and the development predictions of the selected configurations (48 files, 4.5 MB) are now committed; a4_stats.py and review_r2_analyses.py run from a clean clone. |
| R08-03 | `--force` option recomputes committed a1a3/amend2 runs; README explains that run folders are keyed by configuration, not code version. |
| R08-04 | `get_data.py --verify` no longer overwrites the committed checksum; `get_data_fwd.py --verify` added. Raw-file byte checksums are not stable (gzip timestamps); content checksums are the reproducibility contract (stated in README). |
| R08-05 | README states ~6 min for quick mode and that quick outputs are not committed; amend2 prints a warning and records `u2_fwd_missing` if FWD-AMR data are absent. |
| R08-06 | Tolerance (~1e-5 relative, VB mixed model only) documented in README. |
| R08-07 | Project-process scripts listed in README; Makefile targets aligned with the pipeline; setup_env.sh no longer hides install errors. |
| R08-08 | tabulate and requests pinned. Only Python 3.13 tested — stated in README. |
| R08-09 | verify_refs/style_lint/similarity run by authors at each build (logs in commits); DOCX byte differences are timestamps — numbers are checked by check_numbers.py. |

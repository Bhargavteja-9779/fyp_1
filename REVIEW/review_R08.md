# Review R08 — computational reproduction (Frontiers in Public Health, Original Research)

Clean clone of /home/user/fyp_1 (final test at commit c69467c; earlier passes at 7599775, 7f81bea, 707735a), fresh venv, Python 3.13.18, README only. Scripts not run: a4_dev (multi-hour, excluded by instruction), verify_refs.py (Crossref), style_lint.py, similarity_check.py.

## Summary
The paper measures how EARS-Net country-level %R values change between ECDC's archived annual releases (2014–2025), relates revisions to isolate numbers and country, evaluates how revisions alter trend flags, and shows that forecast evaluation depends on which release is used as truth. It is built on a scripted pipeline from raw Atlas API downloads to manuscript numbers. Reproduction succeeds for the data, the descriptive and sensitivity analyses, all committed result JSONs, tables, figures and the filled manuscript. It fails or needs manual workarounds at the forecasting stage, because files the README presumes are gitignored.

## Outcome by step (time)
| Step | Result | Time |
|---|---|---|
| pip install -r requirements.txt | OK, all pinned versions resolve on 3.13 | 25 s |
| get_data.py (17 EARS-Net releases) | OK. First attempt was killed by a session interruption; get_data.py resumed (skips existing files). Both parts together about 12 min. Tidy table has 1,199,627 rows. | ~12 min |
| get_data.py --verify (c69467c) | "content checksum MATCHES": downloaded content is identical to the authors'. The old byte-level data/checksums.sha256 failed 17/17, because gzip stores a timestamp. The authors fixed this in 707735a. | 13 s |
| get_data_fwd.py | OK. Weakness: no --verify option, and it silently overwrites checksums_fwd.sha256. | 66 s |
| run_all.py --mode quick | OK, but 5.6 min on first run (README says ~2 min). Writes untracked run folders and results/a4_selected_quick.json into the tree. | 5.6 min |
| pytest -q tests | 15 passed | 5–12 s |
| run_all.py --mode full --only a1a3 | README command alone does nothing, because committed DONE markers skip it (7 s). With results/runs/a1a3 deleted: runs in ~3–4 min. | 3–4 min |
| run_all.py --mode full --only amend2 | Same DONE-skip. After deletion, regenerated in 13 s. Without get_data_fwd.py first, u2_fwd is silently dropped from the output. | 13 s |
| a4_release --release | FAILS: FileNotFoundError on results/runs/a4_dev/*/predictions.csv.gz (gitignored). It also writes a test_access_log.csv line before failing. | – |
| a4_stats.py full | FAILS from clean clone: results/a4_release_predictions_full.csv.gz is absent (*.gz is gitignored; it is produced only by a4_release). | – |
| a4_stats.py after I rebuilt that file by concatenating the committed results/runs/a4_release/*/predictions.csv.gz, adding seed and split | Output identical to committed a4_stats.json (0 diffs at 1e-6) | 90 s |
| collect_results, extra_analyses, review_r1, review_r1b | OK. Outputs identical to committed JSONs. | 0.3 s / 31 s / 82 s / 8 s |
| review_r2_analyses.py | FAILS: needs a4_dev predictions, which are not in git. Not testable. | – |
| manuscript_values, make_tables, make_figures, build_manuscript, check_numbers | OK. manuscript_values.json, metrics.json, statistics.json, extra_r0/review_r1/review_r1b.json match the committed files (0 diffs, tol 1e-6). git diff shows no change in tables/*, figures/*, supplementary/*, manuscript/build/*. check_numbers: 262 numbers, 0 unmatched. Only Final_Manuscript.docx differs (binary, probably embedded timestamps). | seconds |

## What differs: a1a3 and amend2 regenerated from raw data
I deleted the committed run folders and recomputed (at 707735a, the same code as c69467c for these steps). For each of the 7 a1a3 metrics.json files, 45–55 numeric fields differ. All of them are in `a2_model` (the mixed model: log_or, sd, OR, lo, hi) plus `runtime_s`.
- Maximum absolute difference 1.4e-5. This was an upper CI bound of about 11.6, so the relative difference is about 1e-6.
- Maximum relative difference 6.5e-6, and typically 1e-7 to 1e-6.
- The authors' claim of "~1e-7" is therefore roughly right but slightly optimistic; the true worst case is about 6e-6 relative. This is variational-fit or optimizer noise and is irrelevant to every reported value.
- No string, count, flag or structural field differs. Regenerated tables and figures were byte-identical in tables/ and figures/ (an earlier pass, diff -rq).
- amend2 (map/rank stability, FWD replication, sampling): identical to committed (0 differences) once get_data_fwd.py had been run.
- At commit 7599775 four committed a1a3 folders lacked the `a1_by_region` key that the code emits, so committed outputs lagged the code. This was fixed in 707735a.

## Issues
**R08-01 MAJOR.** Location: README step `a4_release` and `a4_stats.py`. Evidence: a4_stats.py raises FileNotFoundError on results/a4_release_predictions_full.csv.gz; a4_release raises FileNotFoundError on a4_dev predictions. Both file families are matched by .gitignore (`*.gz`, a4_dev predictions). Why it matters: the headline forecasting results (Table/Fig forecasting, bootstrap statistics) cannot be reproduced by a reader from the repository, and extra_analyses, review_r1 and review_r2 depend on the same file. Fix: commit results/a4_release_predictions_full.csv.gz (about 200k rows) and the a4_dev predictions (or a Zenodo archive with a hash), or add a documented `scripts/rebuild_release_predictions.py` (my concatenation recipe reproduces a4_stats.json exactly). New analysis: no.

**R08-02 MAJOR.** Location: scripts/review_r2_analyses.py (README step). Evidence: FileNotFoundError on results/runs/a4_dev/88f1755556/seed_0/predictions.csv.gz. Why it matters: the fourth post hoc set, which the manuscript cites, is unverifiable by third parties; results/review_r2.json could not be regenerated or compared. Fix: as R08-01, or archive the a4_dev predictions with checksums. New analysis: no.

**R08-03 MODERATE.** Location: run_all.py resume logic and README. Evidence: with committed DONE markers, `run_all.py --mode full --only a1a3` finishes in 7 s and recomputes nothing; the run hash covers only the config, not the code. The earlier committed a1a3 metrics lacked `a1_by_region`, so committed results can be stale relative to the code. Why it matters: a reader following the README believes they reproduced the results but only re-read cached files. Fix: document `rm -r results/runs/a1a3 results/runs/amend2` (or add `--force`), and include a code or version hash in the run hash. New analysis: no.

**R08-04 MODERATE.** Location: scripts/get_data.py `--verify`. Evidence: `--verify` calls write_content_checksum(), which overwrites data/checksums.sha256 even on mismatch, so a second run reports MATCHES. It hashes only the derived tidy table, not the raw API files. get_data_fwd.py has neither verification nor protection. Why it matters: the integrity check is weak and can erase the evidence it is meant to protect. Fix: compute the hash, compare, and write only with an explicit `--update`; hash the raw JSON content too; add `--verify` to get_data_fwd.py. New analysis: no.

**R08-05 MODERATE.** Location: README "Reproduce". Evidence: quick mode takes 5.6 min on this machine (README: ~2 min) and writes untracked folders under results/runs/ and results/a4_selected_quick.json into the working tree. The README also does not warn that get_data_fwd.py must precede amend2 (otherwise `u2_fwd` is silently omitted, with no error). Fix: write quick-mode output to a temp or `results_quick/` directory; fail loudly if the FWD file is missing; correct the timings. New analysis: no.

**R08-06 MINOR.** Location: a1a3 metrics `a2_model`. Evidence: regenerated values differ by up to 1.4e-5 absolute, 6.5e-6 relative from committed values (about 1e-6 typical). Fix: state a tolerance in the README or tests; add a test that compares regenerated key numbers to results/*.json. New analysis: no.

**R08-07 MINOR.** Location: README, scripts/ and Makefile. Evidence: not mentioned in README: benchmark_compare.py, journal_timelines*.py, lit_search.py, pm_search.py, score_journals.py, make_journal_comparison.py, verify_state.py. The Makefile `tables`/`full` targets omit a4_release, a4_stats, the post hoc scripts, manuscript_values and build_manuscript, so `make` does not reproduce the paper. setup_env.sh swallows `pip install -e .` errors (`|| true`). Fix: one-line README note listing project-management scripts as out of scope, and a Makefile `all` target that matches the README. New analysis: no.

**R08-08 MINOR.** Location: requirements.txt. Evidence: `tabulate` and `requests` are unpinned and transitive dependencies are not locked; only Python 3.13 was tested. Fix: pin the two and add a lock file. New analysis: no.

**R08-09 MINOR.** Location: README steps `verify_refs.py`, `style_lint.py`, `similarity_check.py`. Evidence: not run in this review (Crossref network dependency; low reproduction value). Final_Manuscript.docx differs binary-wise after rebuild while build/manuscript_filled.md does not. Fix: note that the .docx is not byte-reproducible. New analysis: no.

Fewer than five MAJOR issues: the reproduction breaks in only one place (forecast prediction files). Everything upstream of it matches exactly.

## Scores (1–10)
Novelty n/a for this role (5). Rigour 7. Statistics 7. Reproducibility 6 (data, descriptive and manuscript layer 9; forecasting layer 3). Clarity 7. Journal fit 7.

## Recommendation
Minor revision for the reproducibility package: commit or archive the gitignored forecast prediction files (R08-01, R08-02) and fix the checksum and resume behaviour (R08-03, R08-04). Everything else reproduced.

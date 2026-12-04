# Between-release stability of European antimicrobial-resistance surveillance estimates (EARS-Net)

Reproducible analysis of how country-level EARS-Net estimates of the percentage of resistant invasive isolates change between ECDC's archived annual releases (2014–2025), and what those changes mean for real-time trend assessment and for evaluating forecasts.

## Reproduce
```bash
bash scripts/setup_env.sh                         # pinned Python dependencies (Python 3.13 tested)
python scripts/get_data.py                         # all archived EARS-Net releases from the ECDC Atlas API (~10 min)
python scripts/get_data.py --verify                # content checksum must MATCH data/checksums.sha256
python scripts/get_data_fwd.py                     # FWD-AMR releases (replication); --verify checks its content checksum
python run_all.py --mode quick                     # CPU smoke test touching every code path (~6 min; writes to results/runs, quick-mode outputs are not committed)
pytest -q tests                                    # unit tests (~10 s)
python run_all.py --mode full --only a1a3 --force  # revisions, trend flags, sensitivity analyses (~5 min); --force recomputes committed runs
python run_all.py --mode full --only amend2 --force # amendment: map/rank stability, FWD replication, sampling (~1 min; needs get_data_fwd.py)
python run_all.py --mode full --only a4_dev        # forecasting development (several hours on 4 CPUs; resumable)
python run_all.py --mode full --only a4_release --release --reason "<why>"   # locked test/external evaluation (logged)
python scripts/a4_stats.py full                    # forecasting statistics
python scripts/collect_results.py                  # results/metrics.json, statistics.json
python scripts/extra_analyses.py                   # post hoc analyses, first set   -> results/extra_r0.json
python scripts/review_r1_analyses.py               # post hoc analyses, second set  -> results/review_r1.json
python scripts/review_r1b_analyses.py              # post hoc analyses, third set   -> results/review_r1b.json
python scripts/review_r2_analyses.py               # post hoc analyses, fourth set  -> results/review_r2.json
python scripts/cycle1_analyses.py                  # post hoc analyses, fifth set   -> results/cycle1.json
python scripts/manuscript_values.py                # every manuscript number        -> results/manuscript_values.json
python scripts/make_tables.py && python scripts/make_figures.py
python scripts/verify_refs.py                      # reference metadata via Crossref
python scripts/build_manuscript.py                 # manuscript/Final_Manuscript.docx and build/manuscript_filled.md
python scripts/check_numbers.py && python scripts/style_lint.py && python scripts/similarity_check.py
```
Committed results include the forecasting predictions needed downstream (results/a4_release_predictions_full.csv.gz and the development predictions of the selected configurations), so a4_stats.py and review_r2_analyses.py run from a clean clone without the multi-hour development step. The mixed model (variational Bayes) reproduces to a relative tolerance of about 1e-5; everything else reproduces exactly. Run folders are keyed by configuration, not code version; use --force after changing code.

Runs are resumable: finished units have a `DONE` marker under `results/runs/` and are skipped. The forecasting
release step refuses to run without `--release` and a reason, and logs each access in `results/test_access_log.csv`.
Gzip files embed a timestamp, so checksums of the downloaded files differ between downloads; the committed checksum covers the derived tidy table, not the raw API responses.

## Other scripts
Project-process scripts (not needed to reproduce results): `journal_timelines.py`, `journal_timelines_topic.py`, `score_journals.py`, `make_journal_comparison.py` (journal selection); `lit_search.py`, `pm_search.py` (literature search logging); `benchmark_compare.py` (benchmark gate); `verify_state.py` (project state check).

## Layout
`src/amrrev/` package (data, analysis, models, statistics) · `run_all.py` entry point · `experiments/PREREGISTRATION.md` · `results/` machine-generated outputs (the only source of manuscript numbers) · `tables/`, `figures/` generated from `results/` · `journal_selection/`, `literature/`, `benchmark/`, `REVIEW/` project records · `STATE/` resumable project state.

## Data
ECDC Surveillance Atlas of Infectious Diseases (EARS-Net), reused with acknowledgement of the source. Raw downloads are not stored in this repository (re-download with scripts/get_data.py); committed derived results include published country-level percentages (for example forecast truth values), reused under ECDC's CC BY 4.0 terms with the attribution given in the manuscript. See `data/DATASETS.md`.

## Licence
Code: MIT (see LICENSE). Derived tables follow the ECDC reuse conditions.

# Real-time reliability of European antimicrobial-resistance surveillance (EARS-Net)

Reproducible analysis of how country-level EARS-Net estimates of the percentage of resistant invasive isolates change between ECDC's archived annual releases (2014–2025), and what those changes mean for real-time trend assessment and for evaluating forecasts.

## Reproduce
```bash
bash scripts/setup_env.sh          # pinned Python dependencies
python scripts/get_data.py          # downloads all archived releases from the ECDC Surveillance Atlas API (~10 min)
python run_all.py --mode quick      # CPU smoke test touching every code path (~2 min)
python run_all.py --mode full --only a1a3     # revisions, mechanisms, trend flags, sensitivity analyses (~10 min)
python run_all.py --mode full --only a4_dev   # forecasting development/tuning (several hours on 4 CPUs; resumable)
python run_all.py --mode full --only a4_release --release --reason "<why>"   # locked test/external evaluation (logged)
python scripts/a4_stats.py full && python scripts/collect_results.py
python scripts/make_tables.py && python scripts/make_figures.py
pytest -q tests
```
Runs are resumable: finished units have a `DONE` marker under `results/runs/` and are skipped.

## Layout
`src/amrrev/` package (data, analysis, models, statistics) · `run_all.py` entry point · `experiments/PREREGISTRATION.md` · `results/` machine-generated outputs (the only source of manuscript numbers) · `tables/`, `figures/` generated from `results/` · `journal_selection/`, `literature/`, `benchmark/`, `REVIEW/` project records · `STATE/` resumable project state.

## Data
ECDC Surveillance Atlas of Infectious Diseases (EARS-Net), reused with acknowledgement of the source. No raw data are stored in this repository; see `data/DATASETS.md`.

## Licence
Code: MIT (see LICENSE). Derived tables follow the ECDC reuse conditions.

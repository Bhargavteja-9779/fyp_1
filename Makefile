.PHONY: setup data quick full tables figures test
setup: ; bash scripts/setup_env.sh
data: ; python scripts/get_data.py && python scripts/get_data.py --verify && python scripts/get_data_fwd.py
quick: ; python run_all.py --mode quick
full: ; python run_all.py --mode full --only a1a3 && python run_all.py --mode full --only amend2 && python run_all.py --mode full --only a4_dev
tables: ; python scripts/a4_stats.py full && python scripts/collect_results.py && python scripts/extra_analyses.py && python scripts/review_r1_analyses.py && python scripts/review_r1b_analyses.py && python scripts/review_r2_analyses.py && python scripts/cycle1_analyses.py && python scripts/manuscript_values.py && python scripts/make_tables.py
figures: ; python scripts/make_figures.py
test: ; pytest -q tests
manuscript: ; python scripts/build_manuscript.py && python scripts/check_numbers.py && python scripts/style_lint.py

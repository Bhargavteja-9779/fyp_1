.PHONY: setup data quick full tables figures test
setup: ; bash scripts/setup_env.sh
data: ; python scripts/get_data.py
quick: ; python run_all.py --mode quick
full: ; python run_all.py --mode full --only a1a3 && python run_all.py --mode full --only a4_dev
tables: ; python scripts/collect_results.py && python scripts/make_tables.py
figures: ; python scripts/make_figures.py
test: ; pytest -q tests

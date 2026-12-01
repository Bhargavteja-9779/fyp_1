# HANDOFF
## Done
- P0 journal: Frontiers in Public Health (median 68 d; Q1 PEOH per public JCR mirror — HUMAN TO CONFIRM in JCR). Author guidelines in journal_selection/author_guidelines.md.
- P3 topic: real-time reliability of EARS-Net (revisions between archived annual releases 2014–2025). Data: scripts/get_data.py (ECDC atlas API).
- P5 pre-registration v1 (experiments/PREREGISTRATION.md, local tag prereg-v1).
- P6 code: src/amrrev, run_all.py (--release lock), tests (11 pass). Full A1–A3 done: revisions negligible (H1 not supported) — see LOG.
## Running
- `python run_all.py --mode full --only a4_dev` (background, log results/a4_dev_full.log; resumable: rerun same command, DONE folders skipped). ARIMA/ETS fits are the slow part (~1–2 h on 4 CPUs).
- Subagents (may be lost on restart): literature matrix -> literature/matrix.csv + prior_art_search.md; benchmark -> benchmark/reference_set.csv + rubric_scores.csv. If files are missing, re-run those tasks.
## Next three actions
1. When A4 dev completes: `python run_all.py --mode full --only a4_release --release --reason "prereg release run v1"`; commit results.
2. Novelty map + E.6 gate (benchmark/). Since H1 is null, run E.6.5 novelty iteration (pre-register amendment before running anything new).
3. Candidate upgrade: power/detectability of country-level progress toward EU 2030 AMR targets using EARS-Net counts and observed overdispersion.
## Known problems
- Remote git tags refused (403) -> tags local only, listed in STATE/tags.md.
- Europe PMC API intermittently times out; PubMed logger used.
## HUMAN BLOCKERS
- None blocking. To confirm before submission: official JCR quartile of Frontiers in Public Health; APC CHF 3,150.

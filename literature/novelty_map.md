# Novelty map (E.5) — 2026-12-01
Evidence: literature/prior_art_search.md (36 logged queries, PubMed + Europe PMC), literature/matrix.csv (64 rows), benchmark/rubric_scores.csv (20 Front Public Health papers).

| Work | Contribution | What it does not do |
|---|---|---|
| Sergounioti 2026, Stud Health Technol Inform (PMID 42394107) | Forecasting/event prediction on annual EARS-Net series | Uses one data version; no vintage-aware evaluation; no revision analysis |
| Colson 2019, PLoS One (PMID 31276536) | Expert judgement vs statistical forecasts of EARS-Net resistance | Single vintage; no revision analysis |
| GRAM/IHME (Naghavi 2024 Lancet) | Global AMR burden with forecasts to 2050 | Modelled estimates; each release recomputes history, not studied as revisions |
| Tang 2025, PLoS Comput Biol (PMID 41264651, Delphi-RF) | Forecasting revisions (backfill) in COVID-19, dengue, ILI streams | Not AMR; weekly reporting streams, not annual AMR surveillance |
| COVID-19/influenza nowcasting and real-time forecast-evaluation literature (cluster D, 19 rows) | Vintage-aware evaluation, backfill correction | Not AMR |
| Gagliotti 2021 Euro Surveill (PMID 34794536) | Fixed laboratory cohort and blood-culture-rate adjustment for EARS-Net trends | Coverage adjustment within a release; no between-release revision |
| Cusack 2019 CMI (PMID 30910717); Brown 2015 Euro Surveill (PMID 25613780) | Breakpoint discrepancies / EUCAST adoption affecting surveillance | No quantification of release-to-release changes |
| Giske 2026 Euro Surveill (PMID 43059457) | EU 2030 target status from 2025 data | Uses one release; reliability of first-release status not assessed |
| Front Public Health benchmark set (20 papers) | Mostly GBD/hospital trend analyses | None analyses revisions, vintages or real-time reliability; none shares code |

**Proposed study — specific elements no listed work has:**
1. First census of between-release revisions of a major AMR surveillance system (12 archived EARS-Net releases, 30 countries, 31 pathogen–drug groups), with revision magnitude, direction, cell withdrawal, and identified correlates (pathogen, post-2019 breakpoint era, age of data).
2. Emulation of real-time trend assessment against latest-data assessment (reclassification rate, kappa).
3. Vintage-aware evaluation protocol for AMR forecasting (real-time vs final-data training and truth), with 7 models incl. naive baselines.
Evidence of absence: prior_art_search.md verdict "no paper quantifies revisions between releases of AMR surveillance data"; benchmark subagent found no such paper in the journal. Caveat: grey literature (ECDC methods notes, atlas change logs) not searched — R2 reviewer must re-check.
The main finding (negligible revisions) is a reliability result, so 'novel' claims must be limited to the analysis, not to a surprising effect.

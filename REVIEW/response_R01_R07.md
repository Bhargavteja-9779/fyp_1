# Response to reviews R01–R07 (first full review round)
All changes are in the commit tagged review-R1. New analyses: scripts/review_r1_analyses.py -> results/review_r1.json (all labelled post hoc in Supplementary Table S1). Manuscript numbers are filled from results by scripts/manuscript_values.py.

## Theme A — "reliable" overstated; heterogeneity hidden by pooling (R01-01, R01-03, R01-04, R05-01, R05-02, R05-08, R05-10, R07-01, R06-09, R02-03)
Reframed as between-release *stability* (new title). New Table 3 reports revision >1 pp by pathogen–antimicrobial group and period: two P. aeruginosa indicators exceed the pre-registered 10% threshold for data years 2014–2020 (combined resistance 26%, piperacillin–tazobactam 24%); stated in Abstract, Results 3.2 and Discussion. Release-transition analysis (Supplementary Table S4) and jump-release analysis show 77% of large revisions at the 2019 and 2021 releases; 2014–2020 vs 2021–2024 rates reported. Within-series step for P. aeruginosa at 2019→2020 examined (none visible). Mechanism language softened.

## Theme B — withdrawn cells (R01-02, R03-04, R05-03, R05-12, R06-04, R06-07, R04-12, R02-03)
Withdrawals decomposed: raised publication threshold (10→20 isolates from the 2021 release, retroactive), discontinued groups, truncated S. pneumoniae penicillin series, 9 other. Incorrect statement that ECDC suppresses <10 isolates in the latest release corrected. Sensitivity including withdrawn cells with latest counts and worst-case bound reported.

## Theme C — margins and scales (R01-03, R03-03, R05-06, R06-06, R07-06, R07-09)
Alternative margins (0.25, 0.5 pp, relative 10%, one SE, isolate-weighted) reported in Results 3.1. Floating-point artefact fixed: unchanged share now uses a 1e-6 pp tolerance (89.6%, not 76.3%).

## Theme D — sampling variance argument (R03-01, R03-02, R03-07, R04-09, R06-05, R07-11, R02-04, R01-05)
Variance share now estimated from the variance of binomial z-statistics with a bootstrap CI (36%, 29–45%), replacing the mean-absolute-change approximation; "nearly all" claim removed; 16.3% significant compared with 5% expected; MDC reported with overdispersion and by prevalence; Kalanxhi 2021 cited on CI under-coverage; MDC lookup table (Supplementary Table S5).

## Theme E — correlates model (R03-05, R04-07, R05-07)
Mixed model moved to Supplementary Table S3 with the frequentist refit; main text uses stratified proportions.

## Theme F — trend agreement (R01-07, R03-10, R05-09, R07-07, R04-06)
Agreement among assessments with a trend in either version (2.0%) and kappa CI added; emulation explicitly not ECDC's procedure. (R07's first-release-only proxy window is a different estimand; noted, not adopted.) Overdispersion of the CA test noted as limitation of emulated flags.

## Theme G — forecasting (R03-08, R03-09, R04-01, R04-02, R04-03, R04-04, R04-08, R04-10, R04-11, R07-02, R07-03, R07-04, R07-05, R07-08, R01-08, R06-10, R02-01, R02-06)
Jeffrey 2020 cited; finding recast as confirmation. H2's limited scope stated. Equivalence margin ±0.1 pp (post hoc) – all contrasts within. Model-vs-persistence Holm-adjusted across 12; isolate-weighted differences; post hoc re-use of stored test predictions disclosed; implementation deviations (continuity-corrected persistence, tuning budgets, seed averaging, M6/M7/M3 changes, R3 reuse for M6) listed (D10–D15). Weak citations (influenza/COVID hubs, ML review) removed. Longer horizons and other models: limitation (R07 showed persistence null holds to h=4).

## Theme H — archive validity and replication (R05-04, R05-05, R04-02, R02-05)
Archive version comparison reported (2021 identical, 2017 differ by 2 cells, 2018 by 382 cells of one group, 2015 by 39 cells); unverifiable snapshot integrity stated as limitation. FWD-AMR 2020 and 2021 releases identical (verified, 3,093 cells), so the replication is described as one re-extraction, consistency not generalisation.

## Theme I — prior art and search reporting (R02-01, R02-02, R02-05, R02-07)
Search table (Supplementary Table S2); "to our knowledge"; Jeffrey 2020 and Kalanxhi 2021 added. ECDC re-extraction policy: could not be verified (ECDC site rate-limited automated access); stated.

## Theme J — pre-registration and reporting (R01-10, R03-11, R03-14, R04-13, R03-13, R01-11, R01-12, R06-03, R01-06, R03-12, R05-11, R06-08, R06-11, R04-14, R04-05)
Self-registration disclosed; all deviations and post hoc analyses in Table S1 with commit identifiers; abstract labels added analyses; 2030 targets described as incidence-based; causal wording removed; "use as published" advice made conditional (P. aeruginosa, pre-2021 data, threshold-affected series); unit tests extended (WIS, Holm, MDC, R3/R1 identity); country-cluster bootstrap limitation noted. Not done: clustering by release (few releases), spot-check against PDF reports (ECDC site rate-limited) — limitations.

## Declined / out of scope
R01-06 incidence analysis for 2030 targets: incidence denominators (population coverage) are not in the Atlas; Introduction corrected instead. R06-03 2019 baseline-year revisions for targets: same reason. No biosafety-boundary requests were made.

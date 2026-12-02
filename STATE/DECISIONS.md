# DECISIONS
## 2026-12-01T16:14:10Z D-001 Project identity
Repo name fyp_1 -> N=1, project_id amr_1. Alternative: none (prompt rule C.1.1).
## 2026-12-01T16:14:10Z D-002 Network environment
Created personal cloud environment "fyp_1" limited to exact hosts needed (bibliographic APIs, DOI resolver, ECDC/WHO/OWID/World Bank data). Alternative: unrestricted network (rejected: broader than needed); editing Default env (rejected: Default is shared by all user repos).
## 2026-12-01T16:14:10Z D-003 Model routing
Bulk mechanical work (timeline sampling, extraction, citation checks) delegated to cheaper subagents; design, pre-registration and review synthesis stay in main session. Reason: user asked to save tokens.
## 2026-12-01T16:27:06Z D-004 Target journal: Frontiers in Public Health
Alternatives (weighted D.4 score): Front Public Health 4.35; Front Microbiol 3.45 (faster, 59 d, but AMR content mostly laboratory/genomic); Lancet Infect Dis 3.45 (very high rejection risk); Int J Med Inform 3.15 (5 AMR papers in 24 m). 42 other candidates rejected on measured median > 90 d or unmeasurable speed. Fallback: Int J Infect Dis (AMR subset 68.5 d, overall 93 d). Quartile from public JCR mirror (83.1 percentile PEOH) + publisher JIF 4.1; human must confirm in JCR. Environment hosts expanded to journal-metric/publisher sites for verification.
## 2026-12-01T16:35:40Z D-005 Topic: real-time reliability of EARS-Net (revisions between annual releases) and decision consequences
Alternatives: #3 2030-target attainment (indicator not reconstructable from open atlas data), #13 testing-intensity bias (weak identification; kept as mechanism), #6 synthetic control of policies, #2 forecasting (partly done; folded in as vintage-aware evaluation). Reason: highest weighted score 4.55; no prior AMR revision study found; open data; low compute; strong journal fit. E.2b: N=1 -> position 1; siblings have not chosen.
## 2026-12-01T16:35:40Z D-006 Europe PMC timeouts -> added PubMed E-utilities logger (scripts/pm_search.py). Remote tag pushes refused (HTTP 403 from git proxy) -> tags kept locally and listed in STATE/tags.md.
## 2026-12-01T16:56:37Z D-007 Feasibility probe (transparency note)
Before pre-registration, counted cells only (no revision magnitudes or directions computed): 17,524 country-year-group %R cells present in >=2 releases. Purpose: confirm the study is feasible. No outcome statistic was inspected.
## 2026-12-02T08:21:06Z D-008 E.6 gate v1 passed (total 38 vs reference median 26.5; independent sonnet scorer) but adopt upgrades U1, U2, U4 (amendment v2) to address reviewer-level weaknesses (null headline, single system, no decision consequences). Rejected: revision-risk predictor (low prevalence, limited use).

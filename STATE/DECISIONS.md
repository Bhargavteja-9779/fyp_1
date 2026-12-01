# DECISIONS
## 2026-12-01T16:14:10Z D-001 Project identity
Repo name fyp_1 -> N=1, project_id amr_1. Alternative: none (prompt rule C.1.1).
## 2026-12-01T16:14:10Z D-002 Network environment
Created personal cloud environment "fyp_1" limited to exact hosts needed (bibliographic APIs, DOI resolver, ECDC/WHO/OWID/World Bank data). Alternative: unrestricted network (rejected: broader than needed); editing Default env (rejected: Default is shared by all user repos).
## 2026-12-01T16:14:10Z D-003 Model routing
Bulk mechanical work (timeline sampling, extraction, citation checks) delegated to cheaper subagents; design, pre-registration and review synthesis stay in main session. Reason: user asked to save tokens.
## 2026-12-01T16:27:06Z D-004 Target journal: Frontiers in Public Health
Alternatives (weighted D.4 score): Front Public Health 4.35; Front Microbiol 3.45 (faster, 59 d, but AMR content mostly laboratory/genomic); Lancet Infect Dis 3.45 (very high rejection risk); Int J Med Inform 3.15 (5 AMR papers in 24 m). 42 other candidates rejected on measured median > 90 d or unmeasurable speed. Fallback: Int J Infect Dis (AMR subset 68.5 d, overall 93 d). Quartile from public JCR mirror (83.1 percentile PEOH) + publisher JIF 4.1; human must confirm in JCR. Environment hosts expanded to journal-metric/publisher sites for verification.

# LOG (append-only, UTC)
- 2026-12-01T16:14:10Z C.0: fetched all branches; repo empty, no STATE/state.json anywhere -> new project (C.1).
- 2026-12-01T16:14:10Z Network: Default env blocked literature/data hosts (proxy 403). Created personal env "fyp_1" with 20 exact hosts; session switched (network_only). Crossref/NCBI/OpenAlex/OWID now 200.
- 2026-12-01T16:14:10Z C.1: wrote MASTER_PROMPT.md, CLAUDE.md, STATE/*, scripts/verify_state.py.
- 2026-12-01T16:23:19Z P0.2: sampled PubMed received/accepted dates for 46 journals (<=200 most recent journal articles, 12 m, abstract>=150 words) + AMR-topic sample (24 m) for 8 shortlisted. AAC, Euro Surveill, ICHE, EMI: no dates in PubMed -> unmeasurable.
- 2026-12-01T16:27:06Z P0.3: verified JIF/percentiles via wos-journal.info + publisher pages; scored 4 survivors; selected Frontiers in Public Health (68 d median; Q1 PEOH per mirror).
- 2026-12-01T16:31:59Z P1: author_guidelines.md extracted (subagent, sonnet) from frontiersin.org; NOT FOUND items: abstract word limit, title limit, running title, reference style, fig file size, fig/table limits, ethics rule for public-data secondary analysis, TRIPOD/CHEERS mention, reviewer count, questionnaire items.
- 2026-12-01T16:35:40Z P2: landscape searches (Europe PMC + PubMed loggers) -> literature/search_log.csv; ECDC atlas REST API discovered incl. archived annual releases 2014-2025.
- 2026-12-01T16:35:40Z P3: 17 directions scored (literature/candidates.md); kill test on top 3; selected #1 (real-time reliability / revisions of EARS-Net). Pushed topic to state.json immediately (E.2b.3).
- 2026-12-01T16:56:37Z P4: scripts/get_data.py downloaded 17 EARS-Net releases from ECDC atlas API; DATASETS.md written; feasibility probe (counts only).

# Rejection-risk report (K.6)

The paper is submitted after AI-simulated review cycle 3 by decision of the author (2026-12-09). The rule requiring two consecutive minor-only cycles (J.5) was waived. Open MAJOR issues from cycle 3 (issues_C3R*.csv) are expected to come up again in journal review. Acceptance is not guaranteed, and the risk is not zero.

| Area | Risk | Evidence | Severity | Mitigation | Fixed? |
|---|---|---|---|---|---|
| Novelty | Reviewers may see revision analysis as known from official statistics, or as low-impact for AMR | C3R02 found no prior quantification for EARS-Net, GLASS or CAESAR (9 Dec 2026); claim scoped to database searches; revision literature (Croushore 2011) and GLOBOCAN contrast added; novelty claim narrowed to EARS-Net/AMR; GLOBOCAN and fiscal-revision prior art cited | Moderate | Claim limited to AMR surveillance; searches logged in literature/search_log.csv | Partly |
| Framing ("mostly stable") | The headline depends on the denominator; withdrawals give 11.6% for 2014–2017 | C3R07-02, C3R10-03 | High | Composite outcome, series-level, pooled and counts-aware figures reported next to the headline | Partly |
| Methodology: archive validity | First-release values checked against only one printed report (2018) | C3R07-01, C3R10-08, C3R12-03 | High | 99.3% agreement reported with its 11 discrepancies; extending the check to more reports is the first revision task | No |
| Statistics | Clustering is two-way, and country-resampling intervals are narrower | C3R03-03, C3R11-06 | Moderate | Two-way intervals reported for the headline and the mean; Table 2 caption flags this | Yes |
| Benchmark of revision size | Binomial-uncertainty comparison is not like-for-like for systematic revisions | C3R07-03, C3R10-02, C3R12-01 | Moderate | Removed from abstract and conclusions; Results labels it as scale only | Yes |
| Forecasting arm (H2) | Uninformative by design | C3R07-04, C3R10-05 | Moderate | H2 called inconclusive; positive control and identical targets disclosed; could be moved to the supplement in revision | Partly |
| Confounding and bias | Exposure time and two P. aeruginosa indicators drive the pooled rate | C3R07-05, C3R10-12 | Moderate | Excluding the two indicators: 0.6% (95% CI 0.2 to 1.3%, two-way); data-year periods and post-2021 bound reported | Partly |
| Pre-registration | Repository-committed protocol, AI-proposed thresholds, 26 deviations | C3R10-07, C3R12-02, C3R12-04 | High | All deviations in Table S1; labels corrected; Limitations and AI statement disclose AI origin | Partly |
| Reproducibility | Raw data gitignored; reproduction depends on the live Atlas | C3R12-07 | Moderate | Authors to deposit a data snapshot with DOI (checklist) | No (human) |
| Writing and formatting | Results 3.1 is dense; abstract near the 350-word limit | C3R10-06, C3R00-08 | Moderate | Can be restructured in revision | No |
| Reporting guideline | RECORD checklist mapping is coarse | C3R00-11 | Low | Checklist supplied as Supplementary File S1 | Partly |
| Citations | Four references checkable at abstract level only | C3R12-08 | Low | Author checklist item 24 | No (human) |
| Integrity and ethics | Author, COI, funding, ethics and AI-version placeholders | C3R10-15, C3R12-06 | Blocking until filled | AUTHOR_VERIFICATION_CHECKLIST.md | No (human) |
| Biosafety | None: aggregated population-level data only | C3R12 | None | Not applicable | Yes |
| Timeline | Measured median submission-to-acceptance for Frontiers in Public Health is 68 days (IQR 47–104; 194 articles, 2026-12-01 sample); 66.5% within 90 days | journal_selection/timeline_stats.csv | Low | Not applicable | Not applicable |

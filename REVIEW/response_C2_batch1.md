# Response to cycle 2, batch 1 (C2R00, C2R03, C2R05, C2R11) and claim check

New analyses: scripts/cycle2_analyses.py -> results/cycle2.json (post hoc; Table S1 D20–D22). All numbers below are filled from results files in the manuscript.

## Substantive changes
| Issues | Action |
|---|---|
| C2R05-01, C2R00 (S2 note), C2R05-09 | Withdrawn cells checked against counts still published in the 2025 release: counts remain for 369 of 498; %R recomputed from them is within 1 pp of the first release for 358; 129 have no counts. Added a counts-aware bound (3.4%). "Withdrawn" now defined explicitly as "no published %R, whether or not counts remain". The cause order in 2.3 is corrected to the order used by the code (discontinued, threshold, measure, other); 221 S. pneumoniae penicillin cells, 11 counted under the threshold; the 9 "other" are P. aeruginosa combined-resistance cells. File S2 gains a column `counts_in_latest_release` (identifiers only). |
| C2R05-02, C2R03-01, C2R11-04 | Revision shares by data-year period (2014–2017, 2018–2020, 2021–2024) with CIs in Results 3.1 and the abstract. The statement "H1 not supported under any definition" is replaced: the 10% threshold is exceeded only by the bound counting every withdrawal as a change, for data years 2014–2017 (11.6%); counts-aware 5.8%. Exposure differences between data years are a stated limitation. |
| C2R03-01, C2R05-03, C2R11-10 | Indicator-resampling (0.5–3.3%) and two-way country × indicator resampling (0.4–3.3%) intervals reported next to the country interval; Discussion states that country intervals understate uncertainty because revisions are release-wide events. Share without the two P. aeruginosa indicators reported with the two-way interval. Fig 2B legend states the Wilson intervals treat cells as independent. |
| C2R11-05, C2R03-07 | Trend reconciliation: exposure redefined as any difference in counts between release v and the latest release in the window (the earlier first-vs-latest definition missed intermediate-release differences). All 41 reclassified assessments fall in the 800 such windows (5.1%). Kappa caveat added (overlapping windows, mostly "none"). D21. |
| C2R11-01, C2R03-02, C2R05-04, C2R05-05, C2R11-15, C2R00-06 | H2: Methods and Results now state that the locked periods were scarcely exposed and test H2 only weakly. Exposed-target analysis reported per P. aeruginosa indicator for persistence: piperacillin–tazobactam −0.20 pp (95% CI −0.41 to −0.004; 6% of MAE), combined indicator 0.09 pp (−0.39 to 0.55), overall −0.02 pp. Noted that these targets were also used for tuning (exploratory). The post hoc ±0.1 pp equivalence margin is dropped from text and Figure S3B (D22). The abstract sentence is rewritten with intervals. Discussion interprets the piperacillin–tazobactam result in the vintage framework. |
| C2R11-02, C2R03-02 | The Holm-significant EB contrast on the test set is now reported in Results 3.4. |
| C2R03-03 | The model-vs-persistence comparisons were already Holm-adjusted (results/review_r2.json `model_vs_persistence_holm`; 8 of 12); the text now says so explicitly. The unequal tuning budget (D13) remains disclosed in Table S1. Withheld permutation/Wilcoxon p-values concern post hoc breakdowns and stay unreported by the stated policy. |
| C2R03-04, C2R05-12 | The text now states that the unstable correlates model does not answer RQ2, which is answered descriptively by release-step and indicator breakdowns; Table S3 keeps both specifications. |
| C2R03-05 | Variance-share rows removed from Table 4 (they remain in Supplementary Text S1 with the non-identifiability statement). |
| C2R03-06, C2R05-06 | FWD-AMR is called a weak consistency check, not a replication, with the comparable EARS-Net one-release figure (0.8%) in the text and Table 4. |
| C2R03-08, C2R00-09, C2R11-06 | PREREGISTRATION.md gains an appended pointer to Table S1 for D8 onwards. The abstract now says "a stricter, ECDC-documented inclusion rule" (documented) without claiming the recalculation mechanism; the Discussion states the recalculation is inferred. Post hoc status of all breakdowns was already stated in 2.1 and the abstract Methods. |
| C2R11-07 | Inconsistency fixed: Results 3.2 now says no ECDC text states that earlier years were recalculated (the rule change itself is in footnotes). |
| C2R05-07 | Withdrawal by country (IS 28%, LV 13%, MT 13%) and 58 late-appearing cells reported in 3.1. |
| C2R05-11 | UK coverage (data years to 2019) added to limitations. |
| C2R00-10 | SA2 described as comparing 2014 and latest releases rather than first releases. |
| C2R00-03 | RECORD checklist locations corrected (Figure 2 only; Sections 3.2–3.4; Supplementary Tables S3–S9, Figures S1–S3; title items). |
| C2R00-04 | Title changed to a declarative, abbreviation-free title stating design, region and period. |
| C2R00-05 | Word count, figure and table counts are now on the first page (computed by the build). The 200-word scope statement is a submission-system field: added to the author checklist. |
| C2R00-12 | Figure 2C is now cited in Results 3.2. |
| Claim check (13 PARTIAL) | Refs 2, 17, 20, 25–29, 30, 31, 32 sentences reworded or citations adjusted (see manuscript diff); reference formatter fixed (capitalised author names, print year, stray spaces); key lin2023 renamed kim2023 to match the first author. |

## Not changed (with reason)
| Issues | Reason |
|---|---|
| C2R00-01, C2R00-02, C2R00-07, C2R11-12 | Author-only items (DOI, CRediT, funding, COI, ethics authority, AI model/version, accountability): remain HUMAN BLOCKERS in manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. |
| C2R00-08 | Full-text similarity check requires a licensed service: HUMAN BLOCKER (already in checklist). Preprint status: author decision, added to checklist. |
| C2R11-08 | Comparison of archived values with ECDC report tables: the report PDFs could not be parsed reliably for annex tables in this environment; listed as a limitation ("archive integrity could not be verified independently") and as an author verification item. |
| C2R11-09, C2R11-11 | Scope/novelty judgements. Sampling material is already confined to Supplementary Text S1; forecasting is kept as the pre-specified H2 analysis, now with an explicit statement of its weak test. Screening counts not recorded is a stated limitation. |
| C2R00-11 | Figure 1 legibility and alt text: checked at final size; Frontiers collects alt text in the submission system (added to checklist). DOCX tables are editable Word tables. |
| C2R03-09 (1e-6 tolerance) | Tolerance reflects storage rounding (D-record); 76.3% at 1e-9 reflects float noise in stored decimals, not revisions. |
| C2R03-10, C2R03-11, C2R03-12, C2R05-08, C2R05-10, C2R11-13, C2R11-14 | Minor; the CURRENT dataset (= 2023 release) is now named as excluded in 2.2; 31 vs 29 groups explained in the Table 1 caption (two S. pneumoniae groups without %R in the latest release); raw-pp MAE is the pre-specified metric. |

# Response to cycle 2, batch 2 (C2R02, C2R07, C2R10, C2R12)

New analyses were added to scripts/cycle2_analyses.py (section "batch 2 additions") and written to results/cycle2.json. All numbers are filled from the results files.

## Substantive changes
| Issues | Action |
|---|---|
| C2R10-01, C2R07-06 | The abstract now gives the interval from resampling indicators and countries jointly (0.4 to 3.3%) next to the country interval. |
| C2R10-02, C2R07-02 | The composite outcome (withdrawn, or revised by more than 1 pp) is in the abstract and Results 3.1 for all data years (6.9%, 95% CI 5.5 to 8.6%) and for 2014–2017 (11.6%). A counts-aware version is also given: 3.0% overall and 5.8% for 2014–2017. The text says the 10% threshold is exceeded only by the composite, and only for 2014–2017. It is not made co-primary after the fact, because the protocol defined the primary outcome. |
| C2R10-05, C2R07-01 | Revisions are now benchmarked against sampling noise: only 3 of 146 revisions above 1 pp exceeded the cell's minimum detectable year-on-year change. Results 3.1 now reports the full margin range: any difference 10.4%, above 0.1 pp 6.4%, above 0.25 pp 4.4%, above 0.5 pp 2.8%. The Discussion says the agreement measures are high partly by construction. |
| C2R10-03, C2R12-01, C2R07-05, C2R02-09 | H2 is now called "inconclusive", not "not supported". The text states that the protocol had no decision rule and that the locked targets were scarcely revised. R3 is defined in the Methods and reported in Results 3.4: R3 − R1 changed MAE by at most 0.003 pp. Kendall's τ is reported for both periods, together with the external-period change of best model (persistence under R1, gradient boosting under R2). The piperacillin–tazobactam subgroup was removed from the abstract and is labelled in Results as exploratory and unadjusted, on tuning targets. A positive-control simulation is proposed in the Discussion (not run; see below). The abstract's forecasting sentence is now a single sentence. |
| C2R10-04 | Mechanism softened. 37 of the 47 large piperacillin–tazobactam changes at the 2019 release coincided with changed tested counts, so the text now says reprocessed or re-uploaded data are an equally plausible explanation. The Discussion is aligned. |
| C2R07-03 | "Stable for recent data years" was removed. The abstract conclusion and Discussion now say that data years after 2021 have not yet been exposed to a comparable event. |
| C2R07-04 | Unequal tuning budgets (1 to 12 configurations; D13) are stated in the Methods. "No model beats persistence" is limited to the seven models compared. |
| C2R07-07 | The Table 3 caption flags the combined-resistance indicator as a documented definitional change. The *S. pneumoniae* penicillin measure change is already counted under withdrawn cells, not under revisions. |
| C2R07-08 | The 2.3 definition now explains the tolerance: 1,201 cells of data years 2014–2015 differ by at most 10⁻⁸ pp, and 76.1% of cells would count as unchanged at a 10⁻¹² tolerance. |
| C2R12-07 | Previously missing pre-specified outputs are now reported: O2 (tested isolates changed by more than 5% in 5.7% of cells), the direction of trend reclassification (20 trends disappeared, 20 appeared, 1 reversed), R3, and Kendall's τ. |
| C2R02-01 | New prior art is cited after verifying its DOI and abstract: the GLOBOCAN release-stability study (Int J Cancer 2026) and the European fiscal-revisions paper (J Money Credit Bank 2013). The novelty claim is narrowed to "EARS-Net or other AMR surveillance estimates", and the Discussion compares the size of revisions with GLOBOCAN. The two preprints and the WUENIC paper were not cited. The WUENIC paper concerns coverage gaps, not the size of revisions. |
| C2R02-02 | New searches were run and logged on 4 December 2026 with scripts/search_cycle2.py: 8 queries across Europe PMC, OpenAlex and Crossref, including *P. aeruginosa*/piperacillin, cross-release stability and WUENIC queries. The top 20 results per query were screened by title, and the results are in literature/search_log.csv and Table S2. The Introduction now names the databases and dates exactly. |
| C2R02-04, C2R02-06 | The cited COVID-19 and weekly-reporting work is now described as backfill of weekly counts. The premise "used as soon as they appear" now reads "used for current assessments when they are published". |
| C2R02-08, C2R10-10 | Ref hyndman2008 is cited for information-criterion order selection, not for software. Ref aupaix2024 is cited for the laboratory-reporting consequence, not for the redefinition. |
| C2R12-03 | Section 2.1 now says Table S1 gives timing for every deviation and commit identifiers for the protocol and the analysis scripts. The stale "D8–D19" text now reads "D8 onwards". |
| C2R12-04 | The pre-protocol feasibility count (18,380 and 17,524 cells) is described in the Table S1 header and data/DATASETS.md. Table S1 notes that the count's code was not kept. |
| C2R12-06 | The AI statement now says that the AI proposed the question, hypotheses and thresholds, wrote the protocol and amendment, and that the amendment followed an AI benchmark scoring. The Limitations say the same. |
| C2R12-08 | The licence wording is marked "as stated on ECDC's copyright page; authors to confirm". It stays on the author checklist. |
| C2R12-09, C2R10-11 | The Methods state that seeds for all resampling are fixed in the code, and the p-value policy sentence is aligned with the Holm p-values that are reported. |

## Not changed, with reasons
| Issues | Reason |
|---|---|
| C2R12-02 | The claim-check files committed as "wip" at 21:18 already held the final output; the next commit found nothing new to commit. The text has changed since then, so a re-check of every changed citation sentence is running as an independent agent. Its results overwrite manuscript/references/claim_check.csv and claim_check_summary.md. |
| C2R12-05 | Re-reads of stored locked predictions are disclosed in Table S1. No refit or reselection took place. Hashing the prediction file afterwards would not show anything new. |
| C2R07-05 (positive-control simulation), C2R07-04 (stronger naive baselines) | Not run in this cycle. They are stated as limitations and future work. The forecasting component is secondary, and its results do not change the paper's main conclusions. |
| C2R07-09 | The difference in trend counts (6,230 vs 6,578) comes from the reviewer's independent emulation, which used different window-eligibility handling. The reclassification share matches (0.64%). Sensitivity to α and window length was confirmed by the reviewer. |
| C2R02-07 | The scope is already limited to EARS-Net in the title, Conclusions and Limitations, and transfer to GLASS or national systems is stated as uncertain. |
| C2R02-03, C2R02-05, C2R10-08, C2R07-10 | Wording has been tightened where noted above. Screening counts for the 1 December searches were not recorded, which remains a stated limitation. |
| Placeholders (C2R10-09, C2R07-11) | These are author-only items and remain HUMAN BLOCKERS in the checklist. |

## After verification_C2 (re-opened and partially fixed items)
| Issues | Action |
|---|---|
| C2R03-02, C2R07-05, C2R11-01, C2R12-01 | Ran the positive-control simulation: scripts/positive_control.py, results/positive_control.json (D23). On the 2,478 test-period persistence forecasts, injected truth revisions were detected in at least 80% of simulations only when ≥2% of targets were revised by 5 pp, ≥5% by 2 pp or ≥20% by 1 pp. H2 "inconclusive" now rests on this evidence (Results 3.4). |
| C2R05-04 | The 2019-target piperacillin–tazobactam subset (−0.47 pp, 28 forecasts) is now reported. The Discussion no longer reads the subgroup as support for the vintage argument. |
| C2R07-03 | "and recent data years" removed from the closing sentence. |
| New problem 3 (MDC benchmark) | The benchmark is now described as a yardstick of scale, and the abstract and Discussion wording are aligned. |
| C2R12-03, new problem 5 | Section 2.1 and the protocol note now claim commit identifiers only for the protocol and the post hoc scripts, which Table S1 lists. The note date is corrected to 2026-12-04. |
| C2R07-04 | Not run: equal tuning budgets and a stronger naive baseline. The paper discloses this and limits its claim to the seven models; forecasting is secondary to the paper's aim. |
| C2R03-08 | Every post hoc analysis is listed in Table S1 (D8–D23 and the script table), so no separate count is given. |
| C2R12-02 | The claim re-check on the current text is running; its output replaces claim_check.csv and claim_check_summary.md. |
| C2R12-02 (completed) | Claim re-check on commit 7613015: 67 SUPPORTS, 5 PARTIAL, 1 DOES NOT SUPPORT, 6 UNCHECKABLE. Fixes: simonsen2018 (no EARS-Net content in the abstract) replaced by ECDC's EARS-Net page (quote added to literature/ecdc_documentation_check.md Q9); the hogberg2026 sentence reworded to the existence of national targets; cusack2019 now "not harmonised"; the archival claim also points to Table S8; the threshold claim now cites AER2019 and AER2020. The 4 references with no abstract are on the author checklist (item 24). |

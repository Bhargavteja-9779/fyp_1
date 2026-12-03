# Verification of revisions R09-R13 (independent verifier; STATE/ not read)

Files checked: manuscript/build/manuscript_filled.md, figures/*.png and *.tiff, supplementary/*, results/review_r2.json, review_r1.json, review_r1b.json, manuscript_values.json, metrics.json, statistics.json, a4_stats.json, scripts/review_r2_analyses.py, experiments/PREREGISTRATION.md, git log, claim_check*.md/csv, README.md, AUTHOR_VERIFICATION_CHECKLIST.md.

Totals (58 issues): CLOSED 31, CLOSED-JUSTIFIED 17, REOPEN 10.

## 1. Issue table

| id | verdict | evidence | remaining action |
|---|---|---|---|
| R09-01 | CLOSED | No "during peer review" wording; Methods 2.1 defines three labelled groups of later analyses and says reviews were AI-simulated. | none |
| R09-02 | CLOSED | "pre-specified" used throughout the manuscript; "pre-registered" gone from Abstract, Introduction and Results. Residual use in Table S1 is logged as NEW-R2-03. | see NEW-R2-03 |
| R09-03 | REOPEN | Manuscript text is clean, but Fig 1 still says "Real-time trend, map-class..." and "Forecasts under real-time vs revised data"; Fig S1 legend "Real-time training and truth (R1)"; Fig S2 axis "Trend class in real time"; README title "Real-time reliability". | Relabel figure text and README to "first-release"; regenerate PNG/TIFF. |
| R09-04 | CLOSED | Section 2.3 defines cell, estimate, indicator, first-release, latest, revision, withdrawn; usage is consistent in text. | none |
| R09-05 | CLOSED-JUSTIFIED | Abstract has CIs, retained/withdrawn/worst-case figures and "8 of 12". Unstructured form is acceptable for Frontiers. Word count 286 as claimed. | none |
| R09-06 | CLOSED | Title now says "archived EARS-Net releases for data years 2014-2024", matching the data. Secondary objectives not in the title, which is acceptable. | none |
| R09-07 | CLOSED-JUSTIFIED | The unsupported P. aeruginosa breakpoint sentence was removed. The EUCAST 2019 claim (refs 14, 15) is still UNCHECKABLE (no abstracts), and is flagged in checklist item 15. | Authors read the full texts of refs 14 and 15. |
| R09-08 | CLOSED | Ref 11 is used only for consumption targets; OECD removed; "single data version" claim reworded; Sarhan limited to GLASS reporting variation. | none |
| R09-09 | CLOSED | Tables 1-4 are present in the build, Table 2 is narrowed and the old Tables 4/5 are removed. Table 1 row sum is 9,392, as in the text. | none |
| R09-10 | CLOSED-JUSTIFIED | TIFFs are all RGB (checked); Wilson CIs are in Fig 2B; Fig 3 is a new MDC + paired-difference figure. Fig 1 arrows still do not clearly show that the analyses branch from the cells box. Alt text is not provided. | Alt text at submission; clarify the Fig 1 arrows. |
| R09-11 | CLOSED | Results are five short sections; limitations are in Discussion. Methods 2.4 is still long but readable. | none |
| R09-12 | CLOSED | Piperacillin-tazobactam 2019-2020 step +0.88 pp (r1b pip_step), the largest of its transitions (range -1.63 to +0.88); others +0.62. Text matches. | none |
| R09-13 | CLOSED | Sensitivity analyses are SA1-SA7; supplementary items are Table S1-S8. | none |
| R09-14 | CLOSED-JUSTIFIED | Placeholders (DOI, CRediT, funding, COI, AI model/version) are author-only and listed in the checklist. | Authors complete them. |
| R09-15 | REOPEN | The Results comparisons were removed, but Discussion para 4 still says sampling variation is "a separate and larger practical constraint", and the closing sentence calls 5.4 pp "the more common limit". These are non-commensurable (pp MDC vs % of cells revised), and the response says such comparisons were removed. | Delete "larger"/"more common limit", or add a common-metric comparison. |
| R09-16 | CLOSED | Table S8 maps release label to publication year. | none |
| R09-17 | CLOSED | Repetition in Discussion is reduced. | none |
| R09-18 | REOPEN | RECORD_checklist.md locations are stale: it cites "Tables 2, 5", "Tables 2-5", "Figures 2-5", "Sections 3.5, 3.6". The manuscript has Tables 1-4, Figures 1-3 and sections up to 3.5. | Update the item locations. |
| R10-01 | CLOSED | Forecasting detail moved to Table S6 / Fig S1-S2; abstract 286 words; five results sections. | none |
| R10-02 | REOPEN | Same residual as R09-15: Discussion still claims sampling is "larger" than revision, and the 36-50% variance share remains in the main text with only "Neither accounts for clustering". | Same fix as R09-15. |
| R10-03 | CLOSED | The abstract reports 5.3% withdrawn, 6.9% worst case, and that the S. pneumoniae measure changed. Discussion states that series is no longer available as %R. | none |
| R10-04 | CLOSED | Self-registered protocol stated in 2.1 and in the limitations; "pre-specified" used. | none |
| R10-05 | CLOSED-JUSTIFIED | Quasi-binomial test declined; limitation retained ("emulates a generic procedure"); kappa and the 2.0% conditional rate are reported. | none |
| R10-06 | CLOSED | "Expected when revisions are this rare" and the unequal-tuning limitation are stated; D13 is in Table S1. | none |
| R10-07 | CLOSED-JUSTIFIED | Mechanism language is "consistent with"; archive integrity is stated as unverifiable. | none |
| R10-08 | CLOSED-JUSTIFIED | Placeholders are author-only; old Figs 3 and 4 removed or moved. | Authors complete the placeholders. |
| R10-09 | REOPEN | EARS-Net sampling frame, coverage and laboratory-participation changes are still not described in Methods 2.2 or the limitations. The response does not address this item. | Add 2-3 sentences, or justify the decline in the response. |
| R10-10 | REOPEN | Table 4 still shows "1.6 % of group-years (5)" with the count unexplained (text gives 319). The 2025 MDC basis is now explicit. | Write "5 of 319 group-years". |
| R11-01 | CLOSED-JUSTIFIED | Archive provenance is now an explicit limitation; anchoring to ECDC documentation is listed as future work. Cannot be done offline. | none |
| R11-02 | CLOSED | Table S7 reproduces review_r2.json big_breakdown (146 total; 88.4% with changed n). | none |
| R11-03 | CLOSED | Exposed-target (2016-2020) R1/R2 comparison added; max pooled |diff| 0.031 pp, P. aeruginosa interval -0.13 to 0.41 (json matches). See NEW-R2-02 on how this is worded. | none |
| R11-04 | CLOSED | "Pre-specified"; the P. aeruginosa finding is labelled post hoc; a max-over-groups permutation test is used (p = 0.0005 matches json). See NEW-R2-04 on its assumptions. | none |
| R11-05 | CLOSED | Abstract gives 1.6%, 5.3% and 6.9%. | none |
| R11-06 | CLOSED | Variance share is demoted to a secondary result; MDC is described as ignoring clustering. | none |
| R11-07 | CLOSED-JUSTIFIED | Forecasting moved to the supplement; unequal tuning and constant-width intervals are disclosed (D1, D13); ranking claims dropped. | none |
| R11-08 | CLOSED | 63 country-pathogen-release episodes reported (json 63). | none |
| R11-09 | CLOSED-JUSTIFIED | Limitation stated; the kappa is accompanied by the conditional 2.0% (n = 2,101). | none |
| R11-10 | CLOSED | FWD-AMR is described as essentially one re-extraction, in one sentence. | none |
| R11-11 | CLOSED-JUSTIFIED | Placeholders are author-only; ref 36 replaced (now Bastos, with Sarhan as ref 41 for GLASS only). | Authors complete the placeholders. |
| R11-12 | CLOSED | Concrete decision rule added (signal only above the MDC; Table S5). | none |
| R12-01 | REOPEN | The manuscript and the AI statement are now plain (reviews AI-simulated, not peer review). But Table S1 "Amendment v2" row still says "Independent scoring identified a largely null headline", which is exactly what R12-01 asked to remove; the D8 and D9 rows say "internal review" without "AI". | Replace "Independent scoring" with "scoring by a separate AI agent"; say "AI-simulated internal review" in D8/D9. |
| R12-02 | CLOSED-JUSTIFIED | The statement lists code, literature retrieval, journal selection, benchmark scoring, simulated reviews and drafting. It does not name the model/version, does not name the subagent models (CLAUDE.md routes work to sonnet/haiku), and it asserts "the authors reviewed and take responsibility". | Authors add exact model IDs for the main session and each subagent, deposit prompts/outputs if requested, and keep the responsibility sentence only if true (extend checklist item 9). See NEW-R2-05. |
| R12-03 | CLOSED | Table S1 timing statements checked against git log and PREREGISTRATION.md. v1 = 36d91d1 (12-01 16:58:10) matches. D1-D4 first appear in b615c47 (17:03:37), date-only, before any A4 result. D5 is timed 17:07:29Z. D6 is 22:12:53 and the partial dev runs in 9d9a895 are at 22:12:40, so the 13 s gap is correct. D7 is timed 08:24:20Z in the file and committed with results in aaf3204 (08:25:49), as stated. Amendment v2 is 8cf69dc (08:21:06). D8-D18 appear only in S1, as stated. | Minor: the header says "D6 and D7 with times", but D5 also has a time (understatement only). |
| R12-04 | CLOSED-JUSTIFIED | Region subgroup reported in Results 3.2 as a range (North 0.5% to South 2.6%; json 0.54% / 2.63%) and D17 discloses the UN geoscheme. The East (1.9%) and West (1.7%) values are not shown anywhere. | Optional: add the four-region table to the supplement. |
| R12-05 | CLOSED | D18 is added. loader_equiv: 174,926 rows in both, 0 mismatched keys, max difference 0.0 pp, 7 empty-country rows dropped (json matches). The check compares wide cells, not forecasts, but the 7 rows have no country and cannot enter a series. | none |
| R12-06 | CLOSED-JUSTIFIED | The report covers the final text (43 refs, 6 shared 8-grams, all names). It still compares only against abstracts, and 13+ refs have none. It does not state that it cannot establish absence of copying. | Run an institutional/Frontiers similarity tool on the final text; add a scope-limit sentence to the report and a checklist item. |
| R12-07 | CLOSED-JUSTIFIED | claim_check.csv has 52 pairs from abstracts only: 24 SUPPORTS, 13 PARTIAL, 1 DOES NOT SUPPORT, 14 UNCHECKABLE. All DOES NOT SUPPORT and PARTIAL items were fixed (section 3). The UNCHECKABLE items are flagged in checklist item 15. | Authors check the full texts. The csv uses the pre-renumbering ref numbers (see NEW-R2-06). |
| R12-08 | CLOSED-JUSTIFIED | withdrawn_cells.csv now has only country, group, year and cause (498 rows, no values). The ECDC reuse wording remains an author item (checklist item 4). | Authors confirm the ECDC licence text. |
| R13-01 | CLOSED | Tables 1-4 with captions are in the build. | none |
| R13-02 | CLOSED | The abstract says "8 of 12 model-period comparisons were less accurate" (json: 8 Holm-significant of 12, 11 of 12 positive). See NEW-R2-02 on wording. | none |
| R13-03 | CLOSED | The abstract defines 0.6% (all) vs 2.0% (with a trend) and 1.6% vs 6.9%. | none |
| R13-04 | CLOSED | H1 and H2 are defined in the last Introduction paragraph. | none |
| R13-05 | CLOSED | The exposure-time caveat is in Discussion ("recent data have also had less time to change") and in the Fig 2C legend. | none |
| R13-06 | CLOSED | "Data year 2025" is stated in Results 3.5, Fig 3 legend and Table 4. | none |
| R13-07 | REOPEN | Fig 3 legend has the margin and the persistence MAE of about 3 pp. It does not give the denominator for 3A (855 cells) or the sampling floor, and the Fig S2 legend gives n = 6,578 but not the 2,101 conditional denominator. | Add these to the legends. |
| R13-08 | REOPEN | Same residual as R09-15 and R10-02. | Same fix. |
| R13-09 | CLOSED-JUSTIFIED | Abstract names the change of published measure; Discussion states the S. pneumoniae %R series is lost; the 210 cells are broken out in Results 3.1. | none |
| R13-10 | REOPEN | Map-class and ranking stability (the pre-specified decision types) are absent from the abstract (it covers trend only) and from all figures; they appear only in Table 4 and one Results sentence. | Add one abstract sentence (0.5% map-class change; rank rho at least 0.96). |

## 2. Number spot-checks against JSON (all match unless noted)

1. 146 large revisions, 88% with a changed n (review_r2: n_big 146; 0.8836).
2. 63 episodes (review_r2).
3. Permutation p = 0.0005 (0.000500), 26 countries, top-country share 12% (review_r2).
4. Piperacillin-tazobactam large revisions all downward, mean -3.2 pp (review_r1: share_big_down 1.0, mean_delta_big -3.206); combined-resistance 53% downward (0.531).
5. 26% (16-37) and 24% (14-35) P. aeruginosa cells, n = 188 and 194 (review_r1 groups_over_10pct).
6. 56 large revisions at the 2019 release and 57 at the 2021 release (review_r1 big_revision_jump_release).
7. 6.7% changed at the 2018-2019 transition; the maximum elsewhere is 2.4% (review_r1 release_transitions). Note: this is share changed at all, not share over 1 pp, which the sentence leaves ambiguous.
8. Withdrawn: 166 + 113 + 219 = 498; 210 S. pneumoniae + 9 other (review_r1 withdrawn_causes, r1b).
9. Worst case 6.9% (0.0686); excluding administrative causes and the S. pneumoniae change 1.7% (r1b 0.0174).
10. Alternative margins: 2.8% / 1.7% / 1.2% (review_r1 margins).
11. 2 of 86 baseline-2019 estimates (r1b baseline2019_target_groups).
12. Piperacillin-tazobactam step +0.9 (0.878), range -1.6 to +0.9, others +0.6 (r1b).
13. Trend: 6,578; 0.6% (0.3-1.0); kappa 0.987 (0.980-0.994); 2,101 with a trend; 2.0% (1.0-3.0) (review_r1 and manuscript_values).
14. Map 0.5% (43 cells), ranking rho min 0.959, 319 group-years, top-5 changed 5 = 1.57% (metrics amend2).
15. Variance share 36% (29-45) z; 50% (42-57) raw; 8,481 pairs; 16.3% (13.6-19.1) significant (metrics amend2, review_r1, r1b).
16. MDC median 5.4 (2.6-10.8), overdispersed 8.3, quartiles 1.66 and 18.38 (metrics amend2).
17. Persistence test MAE 3.04 (2.42-3.68); GBM minus persistence -0.03 (-0.14, 0.08); 8 Holm-significant worse of 12 (review_r1 model_vs_persistence_holm).
18. Maximum R2-R1 difference 0.013 pp (a4_stats -0.0133); 0.03 pp pooled on exposed targets (review_r2 dev: max 0.031).
19. Revised more than 1 pp: 1.6 (1.1-2.2), more than 2 pp 0.9, more than 5 pp 0.17, mean -0.022; SA2 3.3% of 7,200; SA6 5,387 cells with 12 countries excluded; SA7 0.4% of 2,501 (manuscript_values).
20. Table 1 data-year counts sum to 9,392; the FWD figures 700 / 0.6% and 592 / kappa 0.989 match.
21. Region 0.5% (0.543) and 2.6% (2.626) (metrics a1_by_region).

No mismatch found.

## 3. Claim-check problems and their fixes in the manuscript

| Original verdict (ref) | Fix verified in the text |
|---|---|
| DOES NOT SUPPORT, Gagliotti (26) | Reworded to "EARS-Net trend analyses have addressed changing coverage by restricting to consistently reporting laboratories (26)". Fixed. |
| PARTIAL, Cassini/GBD | Split into "leading cause... worldwide (1, 2)" (Murray, GBD 2024) and "EU/EEA (3)" (Cassini). The concentration claim is dropped. Fixed. |
| PARTIAL, refs 8-10 | Now "ecological analyses of AMU and resistance (8)... also examined in systematic reviews and global ecological studies (9, 10)". Fixed. |
| PARTIAL, Karagiannidou | Now only "testing practices differ between laboratories (18)". Fixed. |
| PARTIAL, Tang and Niu used for "revised-data forecasts look more accurate" | Now "first-reported values are routinely revised (19, 20)"; the vintage claim is kept on Croushore (21). Fixed. |
| PARTIAL, AMR forecasting refs "do not report data version" | Replaced by "evaluated retrospectively on a single data series", with Jeffrey (24) as European and Alvarez-Uria (25) as global. Partly fixed; the new negative claim is itself unverified (NEW-R2-06). |
| PARTIAL, Niu as a nowcasting method | Now cited only for backfill (19, 20); nowcasting is cited as 34-37. Fixed. |
| UNCHECKABLE, refs 4, 14, 15 and others | Not resolvable offline; flagged in checklist item 15. |

## 4. NEW problems introduced by the revision

| id | severity | problem | fix |
|---|---|---|---|
| NEW-R2-01 | MODERATE | Stale cross-references in the supplement: RECORD checklist cites Tables 2, 5, Figures 2-5, Sections 3.5-3.6 (see R09-18). Table S1 and Table S3 may carry similar legacy numbering. | Re-map all supplementary cross-references to the final structure. |
| NEW-R2-02 | MODERATE | H2 reporting is incomplete. (a) One R2-R1 contrast is Holm-significant (EB-shrunk trend, test period, +0.012 pp, p = 0.021; Table S6, manuscript_values holm_sig_desc) but Results 3.4 and the abstract never mention it. (b) The model-ranking component of H2 is not reported at all, although statistics.json shows the best model on the external period changes from persistence (R1) to gradient boosting (R2), with rank agreement 0.81. (c) "H2 was not supported" and "barely mattered, even for targets exposed to the revision events" sit beside a P. aeruginosa linear-trend point estimate of +0.10 pp (interval up to 0.41 pp), which is outside the pre-declared ±0.1 margin. (d) "8 of 12 ... less accurate" omits that this means significantly worse after Holm adjustment (11 of 12 point estimates are worse). | State the Holm-significant contrast and the ranking result; say "significantly less accurate"; qualify "barely mattered" for P. aeruginosa. |
| NEW-R2-03 | MINOR | Table S1 title and D9 still say "pre-registered", and the D1-D18 row labels mix "pre-registered" and "pre-specified". Table S1 is also internally out of order (D15 after D18). | Use "pre-specified" and reorder. |
| NEW-R2-04 | MODERATE | The permutation test (p = 0.0005) reassigns revised status across individual cells, ignoring country-by-release clustering (63 episodes, 45 country-release units; the script comment concedes "complex"). The p-value is therefore anti-conservative, while the Discussion says the concentration is "unlikely to arise by chance". Methods 2.4 does not say clustering is ignored. | Permute within country-release blocks or state the limitation and soften the wording. |
| NEW-R2-05 | MODERATE | The Generative AI statement says "The authors reviewed and take responsibility for the full content". That is a human attestation written by the AI before any human review. | Authors confirm or delete it. |
| NEW-R2-06 | MINOR | claim_check.csv uses the pre-renumbering reference numbers (e.g. 20 = Tang, 25 = Jeffrey; the manuscript now has 19 = Tang, 24 = Jeffrey) and was not rerun on the revised sentences. The new Introduction claim "evaluated retrospectively on a single data series" for refs 22-25 has no claim-level check. | Rerun or remap the check on the final text. |
| NEW-R2-07 | MINOR | Table S1 header says D6 and D7 carry times; D5 does too. Also the test_access_log.csv timestamp for the external run (04:09:22) is later than its stated commit 8457e68 (03:14:56 in git), so log and git clocks are inconsistent. | Correct the header; the authors explain or note the log-clock discrepancy. |
| NEW-R2-08 | MINOR | The ambiguous "6.7% of cells changed at the 2018-to-2019 transition" sits in a paragraph on revisions over 1 pp. It is the share changed at all (over 1 pp is 1.7%). | Say "changed by any amount". |
| NEW-R2-09 | MINOR | The similarity-check scope limitation is not written into REVIEW/similarity_report.md, and no checklist item asks the authors to run a full-text similarity tool. | Add both. |

## 5. Summary
CLOSED 31, CLOSED-JUSTIFIED 17, REOPEN 10.

REOPEN: R09-03, R09-15, R09-18, R10-02, R10-09, R10-10, R12-01, R13-07, R13-08, R13-10.

Most significant new problems: NEW-R2-02, NEW-R2-04, NEW-R2-05, NEW-R2-01.

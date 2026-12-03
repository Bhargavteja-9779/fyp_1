# Review C1R05 (data and generalisation reviewer)

## Summary
The paper compares first-release EARS-Net country-level %R (data years 2014-2024, 9,392 cells with n>=10) with the 2025 release. It reports that 498 cells were withdrawn, that 89.6% of the 8,894 retained cells are unchanged and 1.6% changed by more than 1 pp. It reports that revisions concentrate in two P. aeruginosa indicators (data years 2014-2020), that trend, map and ranking decisions are stable, and that forecast evaluation barely depends on data version. A food- and waterborne (FWD-AMR) stream is used as replication. I re-derived the headline numbers from revision_table.csv.gz and earsnet_vintages.csv.gz. The counts reproduce (9,392 / 498 / 8,894 / 89.58% / 1.64%), but the interpretation of the P. aeruginosa pocket, the "nine in ten" framing, the withdrawal causes and the FWD replication do not hold up as written.

Scripts: /tmp/claude-0/-home-user-fyp-1/301f856f-d4e7-5473-bf6c-bbd9ab36e71b/scratchpad/c1r05/a1.py ... a12.py.

## Issues

### C1R05-01 MAJOR - The P. aeruginosa "pocket" is two unrelated events, and one looks like a definition change, not a "re-extraction"
Location: Results 3.2; Discussion para 2; Abstract.
Evidence (from the vintages, release-to-release steps, cells with n>=20, data years 2014-2020):
- Combined resistance: the 2020->2021 release step changes 167 of 190 cells (88%) in %R. The tested-isolate denominator changes in 168 of 199 (84%) and is never larger (89% lower, median -7%). Only 48 cells move by more than 1 pp. Every other group has its denominator changed in only 1-2% of cells at that step. Other steps for this indicator: 2018->2019 has 5 large changes, 2019->2020 has 1.
- Piperacillin-tazobactam: 46 of 139 cells change by more than 1 pp at 2018->2019, all downward (mean -3.4, median -2.5). The denominator changes in only 56 of 139. Other steps have 0-2 large changes.
- So the "two releases" are two different mechanisms: a pip-taz reinterpretation in 2019 (n mostly unchanged) and a combined-indicator recalculation in 2021 that hits almost every historical cell and shrinks the denominator. A change that acts on the whole indicator across all countries is a definition or algorithm change.
- The text's "occasional re-extraction of historical data", "resubmission of historical data" and the permutation test (p=0.0005) do not distinguish this. The permutation test only shows that revisions are non-random, not that they are data corrections.
- The 9 "other" withdrawals (see 03) all belong to this same combined indicator.
Why it matters: the central generalisation ("analysts should compare earlier releases for P. aeruginosa") is right, but the stated mechanism is unsupported and probably wrong for the combined indicator.
Fix: Report the release step, denominator change and %R change per indicator (table above). Describe the combined-indicator event as a probable change in the indicator's computation (for example the requirement that at least three agents were tested), and say it was not documented in the sources you checked. Remove "re-extraction" and "resubmission" as the main explanation. Present the pip-taz and combined events separately in the Abstract.
New analysis needed: no, the numbers above come from existing data.

### C1R05-02 MAJOR - "Nine in ten retained estimates never changed" is a pooled figure driven by four countries and is mostly denominator drift
Location: Abstract; 3.1; Discussion para 1.
Evidence:
- The pooled share is 89.58% at tolerance 1e-6. It is robust to the tolerance: 78.2% at 1e-9 (floating-point noise), 89.7% at 1e-3, 90.4% at 0.01, 93.6% at 0.1, 97.4% at 0.5.
- By country, DE has 75% of cells changed, ES 49%, NL 44%, IT 21%, IE 11%, and all others below 9%. These four countries hold 65% of all changed cells (DE alone 26%).
- Excluding DE/ES/NL/IT, 95.7% are unchanged (1.3% above 1 pp); excluding only DE, 92.0%.
- DE has 100% of cells changed in 8 of 11 data years. The changes are small (median |d|=0.09 pp) and accompany a median +6% denominator change in 99.6% of changed cells. This is systematic re-submission at country level, not random correction.
- 29 of the 927 changed cells have an unchanged %R but a changed denominator, and no cell has the same counts with a different %R.
- "Never changed" is only tested against the latest release. Intermediate changes that were later reverted are not captured (pct_r_second exists but is not used for this).
Why it matters: a reader will read "nine in ten" as a property of every country. It is a mix of near-total stability in about 20 countries and near-total small revisions in 3-4.
Fix: Add "(unchanged in 25 of 30 countries for at least 90% of cells; DE, ES and NL for 25-56%)", report the per-country distribution, and replace "never changed" with "equal to the latest release". Report the any-change rate with and without the four countries as a sensitivity analysis.
New analysis needed: no.

### C1R05-03 MODERATE - Withdrawal causes are classified with an inconsistent priority rule, and 'other' is not 'other'
Location: 3.1; supplementary/withdrawn_cells.csv.
Evidence: the 498 rows match the table cell for cell (498/498 matched). The category totals are 166 / 113 / 210 / 9, but:
- 11 S. pneumoniae Penicillins cells with first n 10-19 are labelled "threshold", although the group also changed measure (latest n is below 20 for them, so both causes apply).
- 6 cells of the discontinued S. pneumoniae combined group with first n 10-19 are labelled "discontinued". The same situation is labelled differently in the two groups.
- Of the 9 "other", 4 (EE 2016 n 56->17, IS 2019 22->2, LU 2019 56->19, LV 2020 43->5) are withdrawn because the latest-release n fell below 20: threshold applied to the revised denominator. The other 5 are 2020 combined P. aeruginosa cells with no row at all in the 2025 release (EE, HR, IS, IT with n=4,593, LT).
- Of the 166 "threshold" cells, 155 have a latest n (all below 20). For 11 no latest row exists, so the cause is assumed, not observed.
- The claim in the Discussion that withdrawals were "almost always for documented administrative or definitional reasons" relies on documentation I did not see cited; the causes are inferred from the data.
Fix: Use one explicit priority rule, or allow multiple causes. Re-label the 4 as "threshold applied to revised n", and describe the 5 as "unexplained, same indicator as the revision pocket". Cite the ECDC documentation or drop "documented". Note that 166 cells are withdrawn by construction (first n 10-19, with a threshold that rose to 20), so the 5.3% depends on the primary n>=10 rule; retained cells all have first n>=20 (zero retained cells with n 10-19).
New analysis needed: no.

### C1R05-04 MAJOR - The FWD-AMR "replication" is not a replication and its statements are incomplete
Location: Abstract/3.1 (0.6% of 700 cells), Table 4, Limitations.
Evidence (re-computed from fwd_vintages.csv.gz; the counts 700 / 4 large and 2,165 / 10 large reproduce):
- Only three releases exist (2019 V2, 2020 V1, 2021 V2). CURRENT.FWD.AMR.YEARLY is byte-identical in content to 2020.V1, so it adds nothing. The "latest" release is 2021, not 2025, and the "first" data years 2019-2020 are compared with a release 1-2 years later. The windows are not comparable with the EARS-Net design.
- Withdrawals are not reported: 35 of 735 primary cells (4.8%) and 193 of 2,358 historical cells (8.2%) are withdrawn. All are the Campylobacter combined (ciprofloxacin+erythromycin) indicator (C. jejuni 107, C. coli 86 historical; 20 and 15 in primary). That is a discontinued or redefined indicator, comparable to the EARS-Net combined indicator.
- The 10 historical large revisions are all Salmonella gentamicin, all upward (0 to 8.7 pp, 0.8 to 2.8 pp and so on), all with an identical denominator. Gentamicin cells (212 retained) are changed in 19.8% (all upward); the other 1,953 retained cells have no revision above 1 pp. This is a single-drug reinterpretation (a breakpoint or interpretation change), not "essentially one re-extraction".
- Of the 4 primary large revisions, 2 are gentamicin and 2 are one France cell duplicated in two quinolone rows (identical values), so the effective number is 3.
Why it matters: the FWD stream shows that the same kind of event (a definition or interpretation change in one indicator) generates the revisions there too. That supports the interpretation in 01, not the "stable everywhere" reading.
Fix: Describe the FWD stream as a descriptive supplement with 3 releases. Report withdrawals (4.8% / 8.2%) and their indicator. Report the gentamicin finding. Drop "replication".
New analysis needed: no.

### C1R05-05 MODERATE - The EUCAST reinterpretation explanation for pip-taz is not checked against the data
Location: Discussion para 2.
Evidence: the pip-taz revisions are downward in 46 of 46 large cells, but the denominator changes in only 56 of 139 cells at that release step, so a large share of the revisions have an unchanged n. The text cites EUCAST 2019 redefinition of "intermediate" as consistent, but R is not obviously affected by the redefinition of I; the manuscript does not show that the R breakpoint changed. I could not verify EUCAST documents here (no access), so I mark this as not verified.
Fix: Either cite the specific breakpoint change for P. aeruginosa pip-taz that moves R, or write "cause unknown".
New analysis needed: no. A literature check only.

### C1R05-06 MODERATE - The robustness of the concentration finding to dropping the combined indicator is not reported, and the headline excludes withdrawals that belong to the pocket
Location: 3.2.
Evidence: excluding both P. aeruginosa indicators the unchanged share is 91.9% (vs 89.6%) and the share above 1 pp falls from 1.64% to 0.60%. The 9 pocket-related withdrawals (and the 4 cells whose n collapsed) are excluded from the revision statistics but would add to the pocket (188 combined cells).
Fix: Report headline statistics with and without the two indicators, and count the pocket-related withdrawals in the pocket proportion.
New analysis needed: no.

### C1R05-07 MINOR - Cohort definition details
Table has 31 countries (LI included, with no primary cells), the text says 30. Release-of-record uses the last version within a year (V2 for 2018 and 2021). Whether the V1 versus V2 choice matters is stated as S1 but I did not recheck it. The 2018 V1 release (48k rows) is much smaller than V2 (68k rows), so first-release for 2018 is V2 by choice.
Fix: state it in the Methods.

## Checks I could not complete
- Did not verify EUCAST breakpoint documents or ECDC release notes (no external access).
- Did not rerun the forecasting analyses, the permutation test, the trend/map/ranking analyses or the bootstrap confidence intervals (outside my role).
- Did not recheck sensitivity analyses SA1-SA4 or the V1/V2 release choice.

## Scores (1-10)
Novelty 6, rigour 5, statistics 6, reproducibility 8 (counts reproduce exactly), clarity 6, journal fit 7.

## Recommendation
Major revision.

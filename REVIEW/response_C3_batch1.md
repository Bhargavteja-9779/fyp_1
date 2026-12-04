# Response to cycle 3, batch 1 (C3R00, C3R03, C3R05, C3R11)

New analyses: scripts/cycle3_analyses.py → results/cycle3.json (D24), scripts/report_crosscheck.py → results/report_crosscheck.json (D25), scripts/cycle3b_analyses.py → results/cycle3b.json (D26). Every number in the text is filled from these files.

## Substantive changes
| Issues | Action |
|---|---|
| C3R00-02, C3R11-01, C3R05-01 | Archive integrity was checked against an external source. The archived 2018 release was compared with the country tables of ECDC's printed report on 2018 data (data years 2015–2018). Tested isolates and %R matched for 2,180 of 2,196 values (99.3%, 20 indicators). 4 values differed by four isolates with the same %R, and 1 was a text-extraction error. 11 values (Latvia 2017, Iceland 2018) had far fewer isolates in the archived release than in the report, and later releases restored them. This is reported in Methods 2.2, Results 3.1 and Limitations, and the abstract opens with it. The Methods now state that the Atlas gives no publication dates and that releases were assigned from their dataset codes, two of which have non-standard suffixes. The README now says the committed checksum covers the derived table, not the raw responses. |
| C3R03-01, C3R11-02, C3R05-05, C3R00-04 | The minimum-detectable-change yardstick was removed from the abstract, Results and Discussion. Revisions are now compared with the sampling uncertainty of the published estimate itself (half-width of its 95% binomial interval). 36 of 927 changed cells, and 31 of 146 revisions above 1 pp, exceeded it. The abstract conclusion now reads "most changes lay within the sampling uncertainty of the published estimate". |
| C3R00-05, C3R11-05, C3R05-08, C3R03-12 | "Data years before 2018" was corrected to "before 2021", consistent with Figure 2C and the period results. |
| C3R03-03, C3R11-06 | The mean revision now has a two-way interval (−0.071 to 0.004 pp). The Table 2 caption states that country-resampling intervals ignore clustering by indicator. |
| C3R03-02, C3R11-04, C3R00-06 | Results 3.4 now discloses that 1,628 of 1,669 external targets, including all 850 for 2025, have identical R1 and R2 truth by construction. A finer positive control with one-directional shifts (200 simulations per setting) needed at least 2% of targets shifted by 5 pp, 5% by 2 pp or 10% by 1 pp. The Discussion now says the analysis could detect only effects much larger than the revisions that occurred. |
| C3R03-06 | The exposed-period intervals for the three-year mean and gradient boosting that exclude zero are now reported, labelled as unadjusted. |
| C3R03-07 | The τ description now names the two swaps of nearly tied models. |
| C3R03-08 | One contrast remains significant with Holm adjustment across all 14 contrasts. In the abstract, the breakdowns are labelled as post hoc ("Post hoc, most large revisions…"; the Methods sentence says they were added after the primary results). |
| C3R00-03 | "Self-registered" was replaced by "committed to a version-controlled repository (not externally registered)". |
| C3R11-07 | The mechanism timing is clarified: earlier years' values changed one release after the 2019 change. 17 of the 146 large revisions had unchanged tested counts, so re-uploads do not explain all of them. |
| C3R11-08 | The GLOBOCAN comparison was removed. |
| C3R05-02 | Series-level exposure was added: 8.4% of 920 country–indicator series had a revision above 1 pp, 20.8% had one or a withdrawal, and 39.6% had any change. |
| C3R05-03 | Pooled all-country estimates were added: 9 of 327 indicator–year estimates changed by more than 1 pp (at most 1.5 pp), comprising five piperacillin–tazobactam years and four *Acinetobacter* indicators for 2021. |
| C3R05-04, C3R11-10 | The 58 late-appearing cells are identified (Slovenia, data years 2018–2019) and their exclusion is stated. |
| C3R05-07, C3R03-05 | The country range was added: 0 in 4 of 30 countries, up to 5.6% (Spain, Italy and Greece highest). Cell data are in File S2. |
| C3R03-11, C3R11-11 | n is explained: 2,478 forecasts have targets under both regimes, while Table S6 counts R1 forecasts (2,482). The Figure 1 label for FWD-AMR now says "releases 2019–2021" (data years in Table 4). |
| C3R00-08 | The abstract was rewritten and shortened. |
| C3R00-13 | The AI statement says that full session logs were not retained and that the repository history, review files and responses record every AI-generated step. |
| Late-rate bound (C3R03-04) | The rate after the 2021 release is now given with an exact upper 95% bound (0.06%, ignoring clustering), and the abstract keeps "not yet been exposed to a comparable event". |

## Not changed, with reasons
| Issues | Reason |
|---|---|
| C3R00-01, C3R11-09 | These are author-only items (HUMAN BLOCKERS in AUTHOR_VERIFICATION_CHECKLIST.md). |
| C3R00-09 | Full-text citation checks are author checklist item 24. Abstract-level claim checks are in claim_check.csv. |
| C3R00-10 | The searches of 4 December are logged with hit counts in literature/search_log.csv. The unrecorded screening for 1 December is a stated limitation. |
| C3R03-05 | The correlates model is reported as failed in Table S1. A causal analysis of revision determinants is outside the descriptive aim, and the concentration by country and indicator is now reported. |
| C3R05-06 | The coverage-stratified analysis is small (about 2.2% vs 0.5%) and exploratory. It is not added, to avoid another post hoc subgroup. |
| C3R03-09, C3R05-11 | The composite is reported together with the counts-aware alternative in Results 3.1. The withdrawal causes are itemised. |
| C3R03-10 | Trend emulation follows the ECDC method described in the reports. Overdispersion and overlapping windows are stated limitations. |
| C3R11-03 | The H1 threshold and denominator were pre-specified. Withdrawals, series-level and pooled views are now reported alongside. |
| C3R05-10 | Locking protected model selection from the test data, not from knowledge of revisions. The revision tables were computed before the release step, as the Table S1 timeline shows. H2 is called inconclusive, which does not depend on this protection. |
| C3R11-12 | The ECDC statement is cited. This paper adds the size and timing of revisions, which the statement does not give. |
| C3R00-07, C3R00-11, C3R00-12 | Formatting items (cell-flow diagram, RECORD item mapping, line numbering) are deferred to the final packaging step (Part K). |

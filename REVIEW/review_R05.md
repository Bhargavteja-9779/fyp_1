# Review R01 (reviewer R05: data validity and generalisation) — Frontiers in Public Health, Original Research

## Summary of the paper
The authors compare first-release and latest-release (2025) country-level resistance percentages (%R) for EARS-Net data years 2014–2024, using archived annual releases of the ECDC Surveillance Atlas. They report that 98.4% of 8,894 cells moved by at most 1 pp. Real-time trend classes, map classes and rankings rarely changed. Forecast accuracy was almost the same on real-time and revised data, and no model beat persistence. A food- and waterborne (FWD-AMR) stream is said to replicate this. Sampling variation is said to account for at least half of year-on-year change. They conclude that first-release figures are reliable for the uses examined.

I re-ran new analyses on `results/runs/a1a3/16f052fb66/seed_0/revision_table.csv.gz`, `data/interim/earsnet_vintages.csv.gz` and `data/interim/fwd_vintages.csv.gz`. Scripts are in `/tmp/claude-0/-home-user-fyp-1/301f856f-d4e7-5473-bf6c-bbd9ab36e71b/scratchpad/r05/` (a1–a12.py). My central finding is that the pooled 1.6% is an average of a stable majority and a small, systematic, one-directional revision pocket. That pocket is 2.5 times the pre-registered 10% threshold. The "withdrawn" cells are mostly administrative artefacts, and the sensitivity analysis that should have addressed them is vacuous. The headline conclusion survives for most of the data, but the unqualified "reliable for the uses examined" does not.

## Issues

### R05-01 — MAJOR — The pooled 1.6% hides a systematic, one-directional revision pocket that exceeds the pre-registered threshold
- **Location:** Abstract; Sections 3.1–3.2; Table 2; Figure 2B; the "H1 not supported" statements.
- **Evidence (my re-analysis of the revision table; first-release data years 2014–2020, where 4–11 years of revision exposure exist):**
  - *P. aeruginosa* piperacillin-tazobactam: 24.2% of cells (194 cells) revised by more than 1 pp, 17.0% by more than 2 pp, with 90th percentile |Δ| of 8.9 pp.
  - All 47 revisions above 1 pp in this group were downward (mean −3.2 pp), so this is directional drift, not noise.
  - *P. aeruginosa* "combined resistance" group: 26% of 2014–2020 cells and 18.5% of all cells. The 10% threshold is exceeded in this group, and in the pip-taz group over 2014–2020 data years.
  - Over data years 2014–2020 the pooled rate is 2.5% (1.6% is diluted by 2021–2024 cells, which had no time to be revised and show 0.0–1.0%).
  - *P. aeruginosa* contributes 69.5% of the above-1-pp revisions in 2014–2020 (8.4% of its cells, against 1.0% for all other groups).
- **Why it matters:** Eight headline combinations (S7) give 0.4%, which is the number readers will carry away. But a ministry or ecological study using pip-taz or "multidrug-resistant *P. aeruginosa*" would have received a first-release figure biased high by several pp in about a quarter of country-years. The paper's own Discussion attributes this to EUCAST 2019 changes. That is a known, predictable and directional break, not "reliability".
- **Fix:**
  - Make group-level (pathogen–drug) revision rates the primary presentation. Add a table of the rate of revision above 1 pp and above 2 pp, the mean signed Δ, the 90th percentile |Δ| and the number of cells, for each of the 29 groups. Stratify by first-release year (2014–2020 versus 2021–2024).
  - Report H1 per group. State plainly that H1's 10% threshold is exceeded for the *P. aeruginosa* pip-taz and combined groups.
  - Soften the Abstract and final sentence ("First-release estimates were reliable for the uses examined") to "for most groups; not for *P. aeruginosa* pip-taz and combined resistance, where later releases lowered first-release values".
- **New analysis needed:** Yes (cheap; a groupby on existing outputs).

### R05-02 — MAJOR — Revisions occur at two release events; the low revision rate in later years reflects ECDC extraction practice and is not shown to generalise
- **Location:** Sections 2.2, 3.1, 4. The "one-year revision 0.8%" and "years since first release" analysis. Discussion on "ECDC does not document whether releases re-extract".
- **Evidence (vintages file; consecutive-release comparison of historical cells present in both):**
  - 2018→2019: 5.6% of 12,158 cells changed, 278 by more than 1 pp (2.3%).
  - 2020→2021: 4.8% changed, 152 by more than 1 pp (1.1%).
  - Every other release transition: 0.2–0.8% changed, 0–33 cells above 1 pp. Releases 2022→2025 changed 0–8 cells above 1 pp.
  - Of the 150 first→latest revisions above 1 pp, 113 (75%) have their largest single jump at the 2019 or 2021 release (56 and 57). The 2020 release accounts for 13.
  - In FWD-AMR, 2020→2021 changed 0 of 3,093 cells (n tested also identical).
- **Why it matters:**
  - The archive has the character of a few batch re-extractions, not of continuously updated late reports. The finding "stable" in 2022–2025 is partly that ECDC was not re-extracting historical data, so the cell exposure ("years since first release") is confounded with release events.
  - The statement that revisions accumulate with years since first release (OR 1.33 per year) is largely an artefact of whether a re-extraction event happened to follow.
  - A future release containing another batch event (new EUCAST tables, new ECDC pipeline) would reproduce a 2019-type shock. The paper presents the system as "stable" without this caveat.
- **Fix:**
  - Add a figure and table of changes by release transition, as above.
  - Replace the generic "years since first release" with release-event exposure (a covariate for which events the cell experienced).
  - State in Abstract and Discussion that most revisions occurred at two release events (2019, 2021).
  - Restrict the stability claim to the observed archive.
- **New analysis needed:** Yes (cheap).

### R05-03 — MAJOR — The "withdrawn" cells are mostly administrative artefacts, and the S3 sensitivity analysis does not address the selection that results
- **Location:** Abstract; Sections 2.3, 3.1, 4 ("about one in twenty first-release cells was later withdrawn"); "ECDC does not publish %R for cells with fewer than 10 isolates"; S3.
- **Evidence:**
  - **Suppression threshold changed.** In the 2014–2020 releases the minimum n of a published %R cell is 10 (2018: 538 cells with n of 10–19 present; 2019: 552; 2020: 555). From the 2021 release onward the minimum is 20, applied retroactively. All 172 first-release cells with n of 10–19 are "withdrawn", and zero are retained. No cell with first-release n of 20 or more but latest n below 20 exists among retained cells.
  - **Group discontinuations.** 334 of the 498 withdrawn cells are two *S. pneumoniae* groups (penicillins, 221; combined non-susceptibility, 113) that were withdrawn at the group level. Both groups are 100% withdrawn. The combined group was dropped at the 2018 V2 release (355 cells in 2017→2018); penicillins were dropped at the 2022 release (439 cells). There is a "penicillin non-wild-type" measure in the same archive, so this is a redefinition, not a loss of data. The 2018 V1 contained these 389 cells that V2 lacks (see below).
  - These two causes overlap (some *S. pneumoniae* cells also have n of 10–19) and together account for almost all of the 498. Outside the discontinued groups, only 9 of 8,903 cells with first-release n of 20 or more (0.1%) are absent from the latest release, which is the only plausibly genuine withdrawal.
  - **The paper's own statement is wrong for the latest release.** "ECDC does not publish %R for cells with fewer than 10 isolates" is false for the latest release (threshold 20). S3 (min_n = 0) "reproduced the primary set" only because the first-release data never contain below-10 cells, so it is vacuous as a check on small-cell revision.
  - **Small cells are unobserved in the primary estimate.** Cells first published with n of 10–19 are 100% excluded from the revision rate, yet counts remain available for 155 of them (n_r_latest/n_tested_latest). Using the counts, the share revised by more than 1 pp is 3.2% (bootstrap CI 0.0–9.5%; n = 155). For non-discontinued groups 2.8% (n = 144). The point estimate is about twice the headline, with an interval too wide to exclude 10%. Revision by first-release n shows no monotone pattern in the retained cells (n 30 or less: 0.0%; n 50–100: 3.0%; n above 1,000: 1.1%).
  - Adding all withdrawn cells with counts (n = 9,263) gives 1.69% (95% CI 1.21–2.25), so the headline is robust to the 363 withdrawn cells with latest counts. The problem is interpretation and the small-n tail, not the headline rate.
- **Why it matters:** "5.3% withdrawn" reads as a data-quality warning. In reality it is two methodological decisions (a disclosure threshold and a drug-group redefinition). The advice to "check for withdrawn cells" is therefore not actionable as written, and the primary estimate conditions on n of 20 or more.
- **Fix:**
  - Decompose withdrawn cells into (i) group discontinued or redefined, (ii) suppressed under the post-2021 threshold of 20, (iii) other. Report each.
  - Correct the "<10" statement and describe the threshold change.
  - Re-do S3 using the latest-release counts to include cells with n of 10–19 (and the sub-10 count cells, flagged), with an interval.
  - Present the n_first of 20 or more estimate as the primary and the n of 10–19 estimate as a separate stratum.
  - Tone down "withdrawal of cells was more common than revision" in 3.1.
- **New analysis needed:** Yes (done in outline above; formalise).

### R05-04 — MAJOR — The snapshot validity of the archive is asserted, not demonstrated, and some "versions" are duplicates
- **Location:** Section 2.2 ("ECDC does not document whether each release re-extracts all historical years"); sensitivity S1; the "latest = 2025 release" definition.
- **Evidence:**
  - 2021 V1 and V2 are identical in all 14,178 cells; 2017 v1 equals 2017 (only 2 extra cells); 2023 V1 equals `CURRENT` (the CURRENT dataset ends in data year 2023, so it is not "current"); FWD CURRENT equals the 2020 release. 2015 V1 vs final differ in 39 of 9,889 cells. So "four years have two archived versions" is largely duplication, and the S1 (first version) check can only differ for 2015 and 2018.
  - 2018 V1 holds 389 cells (382 of them *S. pneumoniae* combined non-susceptibility) that V2 lacks. The paper uses V2 for the data year 2018 first release (881 cells in V1 against 852 in V2), which silently removes cells and shifts the denominator of the 5.3%.
  - No evidence is given that a release labelled 2019 was frozen in 2019. The retrieval date is 2026-12-01 for all, and the archive might have been rebuilt retrospectively by ECDC (the 2018→2019 and 2020→2021 events suggest re-extraction). Real-time validity of "first release" cannot be established from the archive alone. Data years where release date is unknown might have been backfilled.
- **Why it matters:** The paper's central premise is that the archive contains genuine point-in-time snapshots. If a release was rebuilt after publication, "first release" is not what readers saw, and revisions are understated. This is the top threat to validity of the whole design.
- **Fix:**
  - Cross-validate at least a sample of first-release values against the PDF/published annual report tables or Eurosurveillance/ECDC report text for several years (a manual spot-check, say 30 cells, not an organism-level analysis). Report agreement.
  - Report the dataset-version differences listed above.
  - Use the first version in the main analysis for data year 2018 or justify V2; give the number of cells that differ.
  - Rename the CURRENT dataset in all text; do not call it "current".
- **New analysis needed:** Yes (manual spot-check against published reports; version table).

### R05-05 — MAJOR — The FWD-AMR "replication" is effectively one re-extraction event and cannot establish generalisation
- **Location:** Section 2.7, 3.5; Abstract ("replicated the revision analysis").
- **Evidence (fwd_vintages):**
  - 2019→2020: 3.4% of 2,541 cells changed, 0.55% by more than 1 pp, 39 denominators changed, 228 cells dropped, 552 new.
  - 2020→2021: 0 of 3,093 cells changed (none, and no n changes), so the 2021 value of every 2019–2020 data year is the 2020 value, except for 4 of 376 cells in data year 2019 (the 1-pp changes all arise from the 2019→2020 step).
  - The 2013–2018 comparison (2019 vs 2021) is the same single event: 10 of 2,165 cells above 1 pp.
  - The 0.6% "FWD" and 0.8% "EARS-Net one-year" are different horizons and different event structures, and 0.6% (95% CI 0.0 to 1.3%) is compatible with H1's 10% only trivially, since the sample consists of two or three data years.
  - 228 cells were dropped (8.2% of the 2019 cells, more than the EARS-Net 5.3%); the paper does not report FWD withdrawal.
  - FWD cells have n as low as 1 (median n 282; 13% below 30). The threshold applied for FWD is not stated, and FWD's suppression rule is unknown.
- **Why it matters:** A claim of replication needs an independent set of re-extractions. Here three releases give one event. The EARS-Net pattern (revisions at isolated events) means the FWD replication cannot tell whether 2019→2020 was a "typical" or "quiet" transition.
- **Fix:** Rename "replication" to "exploratory check in a short archive"; report cells dropped and new; state the min-n rule used; remove "replicated" from the Abstract; drop the claim of consistency with the one-year EARS-Net revision.
- **New analysis needed:** No (re-reporting); a note on the FWD suppression rule.

### R05-06 — MODERATE — "Reliable" is judged with an absolute 1 pp margin; relative and sampling-scaled views are not shown
- **Location:** Sections 2.3 and 3.1; Discussion.
- **Evidence (my re-analysis):**
  - Relative revision: for cells with first-release %R above 0 and up to 1%, 3.6% have a relative revision above 10% (1.2% above 25%); for 1–5%, 4.1% and 1.0%. Above 50%: 0.0% above 10%. The absolute 1-pp rule makes low-prevalence groups look stable by construction (0.0% above 1 pp for 0–1% cells against 4.1% relative above 10%).
  - Count-based view: among cells with %R up to 5% and at least one resistant isolate (n = 1,874), the number of resistant isolates changed in 8.2% of cells and by more than 10% in 4.7%. For carbapenem, vancomycin and MRSA groups at 5% or less (n = 850), 3.8% changed by more than 10%. For cells above 5%, 3.7%. So relative revisions of resistant counts are not larger in low-prevalence cells, which is reassuring; this should be stated.
  - Isolate-weighted: 0.74% of isolates sit in cells revised above 1 pp (against 1.69% of cells), so the headline is not driven by tiny cells.
  - Revision above 1 binomial standard error of the first estimate: 1.26% of cells (above 2 SE: 0.38%).
  - Worst countries: ES 5.6% of cells above 1 pp (18 cells), IT 4.4%, EL 3.9% (largest revision 12.9 pp), PL 3.4%, SK 3.1%; Northern Europe 0.5% (as in the paper). Spain and Italy account for 32 of 153 large revisions. LV has a 22.2 pp revision in a small cell.
- **Why it matters:** A reader in a low-prevalence setting or in a specific country gets country-specific, not pooled, reliability. The conclusion is favourable but should be shown by prevalence band and country.
- **Fix:** Add (a) revisions in relative terms and SE units, (b) the isolate-weighted share, (c) a per-country table with the number of cells and maximum |Δ| to supplementary material. Report the 99th percentile of the standardised revision.
- **New analysis needed:** Yes (cheap; I have the code).

### R05-07 — MODERATE — Statistical inference around the headline hides heterogeneity; the mixed model is unreliable and the sensitivity is acknowledged only partly
- **Location:** Section 3.2, Table 3.
- **Evidence:** The paper itself shows OR for *P. aeruginosa* 4.64 (CrI 3.77–5.71) against 3.10 (0.98–9.84) with clustered SE, and a reversal of the isolate-count association. Because revisions are driven by two release events and two groups (R05-01, R05-02), a country random intercept with group-pooled fixed effects is misspecified (group × release-event interaction is the mechanism). Variational Bayes with default priors is also unvalidated.
- **Fix:** Fit group (or pathogen×drug) × release-event, or drop the formal model and present stratified proportions with country-bootstrap intervals. Remove the "correlates" claim for isolate count.
- **New analysis needed:** Yes (replace the model or tabulate).

### R05-08 — MODERATE — Sampling/testing bias across countries and the first-isolate rule are asserted but cannot be verified; their direction matters for "reliability"
- **Location:** Section 2.2 ("retaining the first isolate per patient, pathogen and year"); Section 4 limitations.
- **Evidence:** Dedup status is taken from the ECDC protocol, with no check. Denominator changes exceed 5% in 5.7% of cells, and 414 cells changed their denominator by more than 5% with a %R change of 1 pp or less (so resubmission or deduplication changes are common and invisible in %R). Revision frequency varies tenfold by country (0.5% to 5.6%). Countries differ in blood-culture rates, laboratory coverage and breakpoint systems (EUCAST/CLSI), which could be the mechanism behind ES/IT/EL/PL. Population coverage and sampling are not used as stratifiers (the vintage file contains age/gender completeness measures that could be used as a data-quality covariate).
- **Why it matters:** "Stable" in aggregate says nothing about whether the stable value is representative. The paper rightly limits itself to stability, but the Abstract and Discussion drift to "reliable".
- **Fix:** Use "stable" (not "reliable") throughout, define reliability as stability between releases, and state that the paper says nothing about accuracy or representativeness. Add a country-level table of revision rate with median n and coverage covariate. Report the completeness measures.
- **New analysis needed:** Yes (small).

### R05-09 — MODERATE — Trend-agreement metric dominated by the null class; agreement is overstated as a decision metric
- **Location:** Section 3.3; kappa 0.987.
- **Evidence (my reimplementation of Cochran-Armitage on the stored counts, 6,230 assessments, close to the paper's 6,578):** 0.64% changed class (the paper's 0.6%). However, 68% of assessments are "no detectable trend" in real time. Among assessments with a trend in either version (n = 2,014), 2.0% changed class; among real-time trends, 1.0% changed. Kappa of 0.987 is driven by the null class. The test also treats isolates as independent while the paper's own median dispersion is 2.1, so the "no trend" class is a low-power null and the class boundary is noisy (the paper does not discuss this in 3.3). In the *P. aeruginosa* pip-taz and combined groups the class change rate is 1.5%, so revision of values does not translate to class change, but this is conditional on a low-power test.
- **Fix:** Report agreement among assessments with a non-null class in either version (about 2%), and the version of the test with overdispersion; present the null-class share. Keep the conclusion but qualify it.
- **New analysis needed:** Yes (cheap).

### R05-10 — MODERATE — Generalisation claims in the Discussion exceed the evidence (single system, one latest release, short archive; temporal shift not addressed)
- **Location:** Abstract last sentences; Discussion paragraphs 1, 4 and 6.
- **Evidence:** The study uses a single archive with two re-extraction events (R05-02), a "latest" release that is itself provisional (2025 releases will be revised by 2026–2030 ones; the 2024 cells already show 0.12% above 1 pp), and a latest release that is 2025 (data year 2025 included, with no revision possible). Whether releases from 2014–2020 behave like those from 2021 onward is not tested: first-release years 2014–2020 give 2.5% above 1 pp against 0.3% for 2021–2024 (pooled; 2022–2023: 0 of 1,598 cells). The recent period is where the policy question lies, and its low rate rests on only 0–3 years of subsequent releases and on ECDC not having re-extracted since 2021.
- **Fix:** Add a "temporal stability" paragraph and a per-first-release-year table in the main text (the cell counts above 1 pp by t: 25, 26, 17, 20, 13, 19, 21, 8, 0, 0, 1). Qualify "reliable" as "for the releases observed", and say that the next re-extraction event could change this. Remove the sentence implying use of first-release data without waiting for later releases for P. aeruginosa groups.
- **New analysis needed:** No (re-reporting).

### R05-11 — MINOR — Subgroup reporting and multiplicity
- **Location:** Sections 3.2, 3.5.
- **Evidence:** Regional (0.5% Northern to 2.6% Southern), pathogen, and year subgroups are reported without intervals and without multiplicity control; the S7 "eight headline combinations" gives 0.4% with a lower CI bound of 0.0% (a boundary-bootstrapped interval).
- **Fix:** Give intervals for all reported subgroup rates; use a proportion method that is valid near zero (Wilson/Jeffreys). Say that subgroup findings are descriptive.
- **New analysis needed:** No.

### R05-12 — MINOR — Terminology and data-description errors
- **Location:** Sections 2.2, 2.3, 3.1.
- **Evidence:** CURRENT is not current; "ECDC does not publish %R for smaller cells" refers to n below 10 but the live threshold is 20; "withdrawn" is used for both group discontinuation and suppression; the 2018 V1/V2 duplication and the use of V2 for first release are not mentioned in the Methods; "years since first release" is correlated with release events.
- **Fix:** Correct as in R05-03/04; define "withdrawn", "suppressed" and "discontinued" separately.
- **New analysis needed:** No.

## Items I checked that held up
- The headline rate (1.6%) is robust to adding the 363 withdrawn cells with latest counts (1.69%, 95% CI 1.21–2.25) and to isolate weighting (0.74%).
- Mean signed Δ is small overall (−0.02 pp), but this masks the −3.2 pp mean in the large pip-taz revisions (R05-01).
- Trend-class stability was reproduced (0.64%; R05-09).
- Larger first-release n does not mean larger revision (1.97% for the smallest quartile against 1.17% for the largest).
- Out of scope (biosafety): organism/gene/mutation-level analyses to explain pip-taz drift are not requested.

## Scores (1–10)
- Novelty: 6
- Rigour: 4
- Statistics: 5
- Reproducibility: 7
- Clarity: 6
- Journal fit: 6

## Recommendation
Major revision. The headline stability result is probably right for most groups and is reproducible. But the paper over-generalises: it hides a directional revision pocket above its own pre-registered threshold (*P. aeruginosa* pip-taz and combined groups), interprets administrative events as withdrawal and instability, treats the archive as point-in-time without verification, and overstates the FWD "replication".

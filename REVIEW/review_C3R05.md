# Review C3R05 (role: data and generalisation)

## Summary
The paper compares every first-release country-level EARS-Net %R (data years 2014-2024) with the latest ECDC Surveillance Atlas release (data to 2025). It finds 89.6% unchanged and 1.6% revised by more than 1 pp, concentrated in two P. aeruginosa indicators at the 2019 and 2021 releases. 5.3% of cells lost their published percentage. Trend, map and ranking assessments rarely changed, and forecast evaluation on first-release versus revised data was inconclusive. I re-derived the headline numbers from data/interim and they replicate (8,894 retained cells, 146 above 1 pp, 498 withdrawn, 0.6% without the two P. aeruginosa indicators, 58 cells appearing only later). The weaknesses are in how well the data identity, the unit of analysis and the generalisation claims are supported. All new analyses used read-only Python on data/interim (scratch in /tmp/c3r05/).

## Issues

**C3R05-01 (MAJOR) Identity and immutability of the reference release are unverified.**
- Location: Methods 2.2; Supplementary Table S8; data/DATASETS.md; data/checksums.sha256.
- Evidence:
  - The raw Atlas metadata carries only Code, Id, IsDefault and Label (checked in data/raw/*.json.gz). There is no publication date, so Table S8 (release label -> publication year) is inferred from labels.
  - No dataset has IsDefault=true.
  - The "CURRENT" pointer lags: EARS-Net CURRENT equals the 2023 release (the paper notes this), and FWD-AMR CURRENT equals the 2020 release (0 differing cells; my check), although 2024/2025 (EARS-Net) and 2021 (FWD) exist. The Atlas's own "current" is therefore not the dataset used as the reference standard.
  - The 2024 and 2025 reference datasets carry non-standard codes (SDW_007, SDW9) versus YEARLY.V1 up to 2023. This is never explained, and it coincides with a different row structure.
  - The committed checksum covers only the derived tidy table (I confirmed it matches). It is not a checksum of the raw API responses, as README says ("SHA-256 of raw files"). It shows the re-download matches the first download, not that the archive equals what was published. Raw files are not committed.
  - No first-release value was spot-checked against the ECDC annual report tables, even though these reports were read for mechanisms.
- Why it matters: every result is a difference between two archive snapshots. If an archived release was regenerated after publication, "first release" is not first, and the 89.6% could be an artefact.
- Fix: archive the raw responses with per-file hashes in a DOI repository. Report the GetDatasets listing and the retrieval date of each code, and Wayback or ECDC dates where available. Explain the SDW naming. Cross-check at least 30 cells per early release (2014-2018) against the published report tables. Correct the README wording.
- New analysis: yes (a validation sample).

**C3R05-02 (MODERATE) Cell-level shares understate exposure at the series level, the unit users consume.**
- Location: Abstract; Results 3.1; Discussion practical advice.
- Evidence (my computation over 920 country x indicator series with at least one first-release cell):
  - 8.4% contain at least one cell revised by more than 1 pp.
  - 13.2% contain a withdrawn cell.
  - 12.2% contain a cell revised by more than 1 pp or withdrawn without counts or with a recomputed change above 1 pp.
  - 20.8% contain either a revision above 1 pp or a withdrawal.
  - 27.7% contain any change.
  - The cell-level analogue of the 12.2% measure is 3.0%.
  - Restricted to data years 2014-2017 series, 4.8% contain a revision above 1 pp and 8.6% a revision or withdrawal.
- Why it matters: the paper's advice is to take whole series from one release. The relevant risk is series-level, and it is about 4 times the cell-level headline.
- Fix: report series-level and country-level (series per country) shares in the main text and abstract.
- New analysis: reported here, to be integrated.

**C3R05-03 (MODERATE) No evaluation of aggregate-level (EU/EEA or pooled) stability.**
- Location: Methods 2.3; Discussion.
- Evidence:
  - The loader drops the 7 aggregate rows (2018 V1).
  - I pooled counts across countries per indicator and data year as a pseudo-aggregate. 9 of 319 (2.8%) changed by more than 1 pp and 18 (5.6%) by more than 0.5 pp, against 1.6% for cells (counts-based pooling over all published cells, first versus latest).
  - Five are P. aeruginosa piperacillin-tazobactam, data years 2014-2018 (-1.2 to -1.5 pp).
  - Four are Acinetobacter, data year 2021 (+1.1 to +1.3 pp). All four come from Italy: its tested isolates rose from 2,734 to 3,291 (+20%) at the 2023 release, two releases after first publication.
  - The isolate-weighted share of cells above 1 pp is only 0.74%, so large revisions sit in small cells. Large high-volume cells matter at pooled level.
- Why it matters: ECDC headlines, ecological studies and forecasting inputs often use pooled values. "Mostly stable" is not shown for them. A single late country re-upload shifts a pooled value by more than the threshold.
- Fix: add a pooled-level analysis (pooled and population-weighted if available) and mention late large re-uploads in 2022+ releases, which contradict "no comparable event since 2021" in spirit at pooled level.
- New analysis: reported here.

**C3R05-04 (MODERATE) A whole country-year absent from first releases is not treated as a revision.**
- Location: Results 3.1 ("58 cells were published only in later releases").
- Evidence: all 58 appearing cells are Slovenia, data years 2018 and 2019 (29 indicators each). They first appear in the 2020 release, so first-release counts of 29 countries in 2018 and 2019 (Table 1) are an incomplete frame. These cells fall outside the primary denominator, the 6.9% composite, the trend analysis (windows without a first-release value are skipped), the ranking analysis, and the R1 forecast sets (R1 series lacking the latest year are dropped).
- Why it matters: late arrival of a whole country is the most consequential completeness revision, and it is silently excluded from every stability measure. It affects the real-time users of rankings and country counts.
- Fix: add late-arriving cells to the composite bound as a separate category, state which release added them, and discuss implications for real-time rankings and top-5 changes.
- New analysis: small.

**C3R05-05 (MODERATE) The "minimum detectable change" yardstick is a non-sequitur used as a headline reassurance.**
- Location: Abstract (Results and Conclusions); Discussion first paragraph.
- Evidence:
  - "3 of 146 changes exceeded the minimum detectable year-on-year change" compares a revision of the same estimate (no sampling error) with the power-based detectability of a difference between two independent samples (the text admits this is "only a yardstick of scale").
  - The Conclusions then say "almost all changes were smaller than the year-on-year change the data can reliably detect".
  - Revisions above 1 pp are large relative to the estimate. The median of |revision|/first-release value among the 145 large revisions with a non-zero first value is 10%, with an upper quartile of 18%. The calculation also uses detectable increases from the nearer boundary, while 54% of changed cells moved downward.
- Why it matters: the reader is invited to conclude that revisions are negligible. A decision-based benchmark (class boundaries, EU target thresholds, ranking) would be defensible, and these are reported separately.
- Fix: remove the MDC statement from the Abstract and Conclusions or reframe it clearly as scale only; foreground decision-level measures.
- New analysis: no.

**C3R05-06 (MODERATE) Testing and coverage bias are not analysed, and the data show a pattern.**
- Location: Methods 2.2, Limitations.
- Evidence:
  - Only the generic statement that laboratory coverage varies is given.
  - I computed testing coverage per cell as tested isolates divided by the maximum for the same species, country and year in the first release (non-combined groups). Among non-P. aeruginosa cells, those with coverage of 80% or less (372 cells, selective testing) were revised by more than 1 pp in about 2.2%, against 0.5% for the rest (n about 5,775). The numbers are small but the direction is 4-fold.
  - The combined-resistance indicators depend on complete panel testing, and the 2021 rule change halved the usable tested counts in some cells.
  - SA6 removes 12 of 30 countries (40%) for >50% year-to-year change in tested isolates, which itself shows unstable participation. This is not discussed.
- Why it matters: stability of the published numbers is not stability of what they represent. Testing selectivity and participation drive both revisions and bias.
- Fix: report revision by testing-coverage band with CIs; add a statement on selective testing and participation changes to Limitations; report the country list for SA6.
- New analysis: reported here (exploratory).

**C3R05-07 (MODERATE) Country heterogeneity and subgroup results are under-reported; "mostly stable" is not uniform.**
- Location: Results 3.2 (region 0.5% to 2.6%).
- Evidence: share of cells revised by more than 1 pp by country: ES 5.6%, IT 4.4%, EL 3.9%, PL 3.4%, SK 3.2%, while many countries are about 0. In ES 49% of cells changed at all, in DE 75% (small changes). Large revisions are concentrated in a handful of countries (ES 18 cells, IT 14, EL 12, PL 11, SK 10 of 146). Region groupings mask this. No country table is provided. Indicator and country subgroup estimates have no multiplicity or intervals in the main text.
- Why it matters: a user in ES or IT faces a 4 to 5 times higher risk than the headline. Generalisation across countries is claimed implicitly.
- Fix: add a country-level table (cells, any change, above 1 pp, withdrawn) with intervals and state it as heterogeneity.
- New analysis: reported here.

**C3R05-08 (MODERATE) Final conclusion contradicts the paper's own period results.**
- Location: Discussion last sentence ("data years before 2018 and releases up to 2021"); Abstract.
- Evidence: share above 1 pp by data year: 3.1, 2.7, 2.1, 2.4, 1.6, 2.4, 2.6 (2014-2020), then 1.0 (2021) and 0.0, 0.0, 0.1 (2022-2024). There is no gradient before 2021 (Fig 2C shows the same), and 2018-2020 is 2.2% against 2.6% for 2014-2017. The step is at 2021, which is when data years stopped being exposed to the 2019 and 2021 release events, not "before 2018".
- Why it matters: it misleads about which years are safe, and misstates the evidence on exposure versus age.
- Fix: replace by "data years 2014-2020 (exposed to the 2019 and 2021 releases)". Add exposure-matched comparisons only (already partly in S9).
- New analysis: no.

**C3R05-09 (MODERATE) Generalisation claims exceed the evidence.**
- Location: Title ("Published antimicrobial resistance surveillance estimates in Europe"); Abstract; limitations.
- Evidence: the study covers one network (EARS-Net, invasive isolates, 8 species) through one portal. The FWD-AMR check covers 2 data years with 0.6% above 1 pp but 35 of 735 cells withdrawn and 10 large revisions in one indicator, over one or two release steps. Stability after 2021 may reflect an ECDC process change (the SDW codes) rather than genuine stability, and the paper cannot distinguish them. The forecasting external period has 850 of 1,669 targets (2025) with identical R1 and R2 truth by construction.
- Why it matters: title and abstract imply broad stability of "published AMR surveillance estimates in Europe".
- Fix: retitle to EARS-Net country-level percentages in the ECDC Atlas; restrict claims about later years to "not yet exposed"; flag the 2025 targets as uninformative for H2 in the main text.
- New analysis: no.

**C3R05-10 (MINOR) The "locked" test provides no protection for H2.**
- Location: Methods 2.6; Table S1.
- Evidence: A1 revision shares by data year (0.0-1.0% above 1 pp for 2021-2024 targets) were computed before the locked evaluation (preregistration timeline in the repository: A1-A3 on 2026-12-01, release run 2026-12-02), so the R2 minus R1 outcome was predictable. The test period was not blind and H2 was futile by design. The positive control partly addresses this.
- Fix: state that the A1 results preceded the release runs and that H2 was a priori uninformative.
- New analysis: no.

**C3R05-11 (MINOR) Withdrawal composite mixes publication-rule and measure changes with data loss.**
- Location: Abstract; Results 3.1.
- Evidence: of 498 withdrawn cells, 221 are S. pneumoniae penicillin cells whose R counts remain published and give an identical %R (the NWT measure replaced %R), and 166 are threshold-rule changes. The 11.6% composite for 2014-2017 therefore largely counts re-labelled cells. The authors give a 5.8% alternative, but the abstract leads with the larger figure.
- Fix: state both figures in parallel in the abstract.

## Scores (1-10)
Novelty 6; Rigour 6; Statistics 6; Reproducibility 5; Clarity 6; Journal fit 6.

## Recommendation
Major revision. The numerical work replicates and is carefully hedged, but the provenance of the archived releases is unverified, the cell-level headline understates series- and aggregate-level exposure, and several conclusions (MDC reassurance, "before 2018", title) go beyond the data.

# Review C2R05 (Data and generalisation)

## Summary
The paper compares first-release country-level %R values in archived ECDC Surveillance Atlas EARS-Net releases (data years 2014-2024) with the 2025 release. It reports that 5.3% of cells were "withdrawn", 1.6% of retained cells changed by more than 1 pp, and trend, map and ranking classes rarely changed. Large changes are concentrated in two P. aeruginosa indicators at the 2019 and 2021 releases. Forecast accuracy on first-release versus revised data differs by at most 0.03 pp. It concludes H1 and H2 are not supported and that EARS-Net estimates are stable. My checks used data/interim/earsnet_vintages.csv.gz and src/amrrev code, with scratch work in /tmp/c2r05/.

## Issues

**C2R05-01 (MAJOR): "Withdrawn" conflates suppressing the %R field with deleting data.** Location: Abstract, 3.1, Discussion, worst-case 7.2%, practical advice.
Evidence: in the 2025 release the R, I, S and total counts remain published for 369 of the 498 "withdrawn" cells. All 221 S. pneumoniae penicillin cells and 144 of the 155 low-n cells keep their counts. Recomputing 100*n_R/n_tested gives the first-release %R exactly for 343 of them (e.g. DE 2019 penicillin: 29/1962 = 1.478% in both). Only the 113 discontinued-group cells, 11 low-n cells and 5 "other" cells have no counts, about 1.4% of 9,392. Only 11 cells with counts differ by more than 1 pp. The main text never says counts persist, and the Supplement mentions it only as a sensitivity analysis. The text also says "withdrawn", tells users of such series to "use the replacement measures", and builds the 7.2% bound on them.
Why it matters: the withdrawal rate, the worst-case bound and the user advice are all mis-stated. Terminology and denominators are inconsistent.
Fix: rename the outcome to "%R no longer published" and report separately the cells with no data at all and the cells with %R suppressed but counts retained. Rebuild the worst-case bound on that basis. New analysis: minor, from existing data.

**C2R05-02 (MAJOR): H1 is declared unsupported "under any definition" on a pooled denominator that dilutes exposure.** Location: 3.1, Discussion, Abstract.
Evidence: the pooled figure mixes data years with 11 later releases and data years with 1 to 3. Counting withdrawn or >1 pp revised cells (same rule as the paper's own worst case) gives 11.6% (country-bootstrap 95% CI 9.2 to 14.8%) for data years 2014-2017, 9.9% for 2014-2020 and 1.0% for 2021-2024. The 10% threshold is crossed for the fully exposed years under the paper's own sensitivity definition. Excluding S. pneumoniae it is 5.7%, so the result depends on definitional suppression of one pathogen (see 01).
Why it matters: "not reached under any definition" is overstated. What is shown is that the answer depends on the definition and the years.
Fix: report all headline proportions by exposure stratum (data years 2014-2017 and 2018-2020 against 2021-2024) with both definitions. Replace "any definition" with a qualified statement. New analysis: yes, simple.

**C2R05-03 (MAJOR): Uncertainty ignores common shocks, so the CIs are too narrow.** Location: 2.7, Table 2, all CIs.
Evidence: a country cluster bootstrap cannot capture revisions applied across all countries at one release, such as the P/T 2019 and combined 2021 events. Those two indicators hold 96 of the 146 large revisions. Dropping them, the >1 pp share is 0.60% (50 cells). Resampling indicators instead of countries widens the 1.6% interval to 0.5 to 3.2%, and the withdrawn-or-revised share for 2014-2017 to 4.2 to 20.7%. Effectively there are about 2 to 4 independent revision events in the archive.
Why it matters: the "stable" conclusion cannot be projected to future releases (e.g. new EUCAST breakpoints or ECDC inclusion-rule changes). Neither the Discussion nor the Abstract frames it as a count of events.
Fix: add an indicator- or event-level interval and a leave-one-indicator-out table. Add a limitation that the number of independent events is very small. New analysis: yes, simple.

**C2R05-04 (MAJOR): H2 conclusion rests on dilution, and its informative window is the tuning set.** Location: 3.4, Abstract, Discussion.
Evidence: the "at most 0.03 pp" is a mean over cells of which 98% were never revised. I re-ran persistence for P/T only, R2 minus R1, with a country bootstrap. For targets 2016-2020 (141 cells) the difference is -0.20 pp (-0.39 to -0.02) or 5.8% of MAE. At the 2019 target (28 cells) it is -0.47 pp (-1.33 to 0.25), about 14% of MAE. The test and external periods have almost no revisions by design, and the 2025 target has identical R1 and R2 truth. The 2016-2020 targets were also used to select hyperparameters, separately per regime.
Why it matters: the data version does matter for the revised indicator, so "H2 not supported", "not distorted" and the 0.03 pp headline are too strong. The post hoc ±0.1 pp margin is also not meaningful at indicator level.
Fix: report R2 minus R1 for the revised indicators, relative to MAE and with all seven models. Soften "not distorted by data version". Acknowledge tuning on the same targets. New analysis: yes.

**C2R05-05 (MODERATE): "External" period is not external.** Location: 2.6, Fig 1, S6.
Evidence: 2024-2025 uses the same countries, indicators and system. The 2025 target comes from the very release defined as "latest", so R1 and R2 truth are identical by construction. The test and external periods are post-2021 with almost no revisions, and the pre-registered data were all downloaded in one session.
Why it matters: it is a later-time holdout only and says nothing about transport to other geographies, systems or periods with revision events.
Fix: call it "later-period holdout". Drop 2025 from the R1-R2 contrast, or report 2024 targets only (the 2024-only values are in results/extra_r0.json). New analysis: no.

**C2R05-06 (MODERATE): The second system is a weak replication.** Location: 2.2, Discussion.
Evidence: FWD-AMR archives hold only releases 2019.V2, 2020.V1 and 2021.V2. Exposure is therefore 1 to 2 steps, and the Salmonella/Campylobacter cells are not comparable to invasive-isolate EARS-Net. 35 of 735 first-release cells were withdrawn, and all large revisions were in one indicator.
Why it matters: it should not support generalisation of "stability".
Fix: describe it as a data-check only, and say so in the Abstract/Conclusions. New analysis: no.

**C2R05-07 (MODERATE): Informative missingness and non-random retention.** Location: 3.1, Table 3.
Evidence: withdrawn share varies by country: IS 28.1%, LV 12.9%, MT 12.7%, EE 11.1% against about 3% typically. Retained cells are therefore biased toward large countries and larger n. 58 cells appeared only in later releases (O3) and are excluded from the primary set. The text does not mention them.
Why it matters: late-added cells are a revision type, and small-country results do not generalise.
Fix: report appearances and the country-level withdrawal share in the main text. New analysis: no.

**C2R05-08 (MODERATE): Release identity and labels.** Location: 2.2, S8.
Evidence: CURRENT.AMR.YEARLY is identical to the 2023 release (0 differing cells, stale), which is not said in the manuscript. The release naming changes from V1/V2 to SDW_007/SDW9 for 2024/2025 with no discussion of whether these are comparable official releases. The "last version" rule treats 2018.V2 as "first release", although V2 may itself be a correction of a published V1 (V1 holds 382 cells of a group V2 drops). The 2025 publication year (2026) and checksum provenance cannot be verified.
Why it matters: the "first release" definition is uncertain, and users relying on the Atlas default would use stale data.
Fix: state the CURRENT finding and the naming-scheme change. Show primary results with the first version for 2018 (SA1 does this, 1.7%). Add a limitation. New analysis: no.

**C2R05-09 (MODERATE): Cause classification contradicts the stated order.** Location: 2.3, 3.1, S2.
Evidence: the stated order is group discontinued, change of measure, <20 threshold, other. Applying it, S. pneumoniae penicillin would be 221, not 210, because 11 of the 166 "threshold" cells are penicillin. The 9 "other" cells are all P. aeruginosa combined cells, i.e. the documented inclusion-rule change, not "other".
Fix: recompute and relabel. New analysis: trivial.

**C2R05-10 (MINOR): Trend analysis survivorship and breakpoints.** The trend comparison uses latest counts, so it is unaffected by %R suppression, and only 40 of 6,618 windows were lost. However, the earlier-published breakpoint shift (EUCAST 2019) cannot be tested because lab interpretation is not re-derived. The Introduction motivates the paper with breakpoints, but the design cannot see them (only ECDC data-handling changes). Fix: say so explicitly.

**C2R05-11 (MINOR):** UK cells exist only to data year 2017 for first releases (Table 1 drops from 30 to 29 countries). "30 countries" is heterogeneous, and this should be footnoted.

**C2R05-12 (MINOR): Time-dependent mixed-model results disagree.** Table S3 shows the log-n OR as 0.76 (Bayesian) against 1.11 (GLM), and the P. aeruginosa OR 4.64 against 3.10 (0.98 to 9.84). The text rightly calls it unstable, but the table should not be presented as correlates.

## Scores (1-10)
Novelty 6; rigour 5; statistics 4; reproducibility 8; clarity 6; journal fit 6.

## Recommendation
Major revision. There are more than 5 MAJOR/MODERATE issues. The descriptive finding is probably right for post-2021 data. The headline claims ("not reached under any definition", "withdrawn", "not distorted") are over-reach, and generalisation is limited by about 2 to 4 independent revision events.

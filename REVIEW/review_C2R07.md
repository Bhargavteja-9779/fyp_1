# Review C2R07 (competing researcher: conclusions as products of analytic choices)

## Summary
The paper compares first-release EARS-Net country x indicator x data-year resistance percentages (2014-2024) with the 2025 release. It finds 5.3% of cells withdrawn, 89.6% of retained cells unchanged and 1.6% revised by more than 1 pp, so the self-set H1 threshold of 10% was not reached. Most large revisions come from two P. aeruginosa indicators and two release events (2019, 2021). Trend classes (0.6%), map classes and rankings rarely change, and forecast accuracy (7 models vs persistence) barely differs between first-release and revised data. The authors conclude that estimates are "stable for most indicators and recent data years".

I re-ran the core analyses read-only on data/interim/earsnet_vintages.csv.gz (scratch in /tmp/c2r07/). I reproduced 9,392 first-release cells, 8,894 retained, 1.64% revised > 1 pp and 146 large revisions. The numbers are therefore computed as stated. My objections concern what the choices let the paper conclude. Several of them are decisive for the framing, though not for the arithmetic.

## What I checked and found robust (not raised as issues)
- Release of record: first vs last version of multi-version years gives 1.69% vs 1.64% > 1 pp. Using the 2024 release as "latest" gives 1.63%, and 2023 gives 1.82%. The finding does not depend on the release of record.
- n >= 10 rule: with a first-release threshold of 20 the revised share is unchanged (1.64%) and with 30 it is 1.67%. Cells with first-release n 20-29 (166 cells) had zero large revisions. The rule only changes the withdrawn share (5.3% to 3.5% at n >= 20).
- Trend test: my own Cochran-Armitage emulation gives reclassification of 0.64% at alpha 0.05, 0.45% at 0.01, 0.79% at 0.10, 0.63% with 5-year windows and 0.59% with 3-year windows. Among assessments with a trend in either version the figure is 1.7-2.3%. This is robust to alpha and window length.
- Cell matching by (population label, country, year) reproduces the authors' counts exactly.

## Issues

### C2R07-01 MAJOR - H1 as designed cannot fail, and the 1 pp margin has no decision-level anchor
Location: Sections 2.1, 2.4, 3.1, Abstract, Discussion.
Evidence: the observed upper bounds (2.2% with country resampling, 3.3% with indicator resampling) sit three to five times below the 10% threshold. The second arm (trend reclassification >= 10%) is mechanically bounded by the share of windows that contain any revision, so it is a near-certain null. Margin sweep on my reproduction, share of retained cells revised by more than the margin: 0.1 pp 6.4%, 0.25 pp 4.4%, 0.5 pp 2.8%, 1 pp 1.6%, 2 pp 0.87%, 5 pp 0.17%. 10.4% of cells differ at all (> 1e-6 pp) and 4.8% differ by 0.1-1 pp. Authors' own note: 12.5% of cells have first-release %R < 1%, where a >1 pp change is nearly impossible. A 1 pp margin is also one third of persistence MAE (3.0 pp) and about one fifth of the median minimum detectable year-on-year change (5.4 pp), so "within 1 pp" is a statement about a quantity below the noise floor of the data.
Why it matters: "stable" is a verdict about the margin and the threshold, both chosen by the authors without a benchmark. The pre-registration makes failure of H1 the expected outcome of any dataset that is mostly unrevised.
Fix: present margin-response curves (absolute and relative/SE-scaled) as the primary result in the main text, and justify the margin from a stated use (for example a fraction of forecast MAE or of the ECDC map-class width). Reword "H1 not supported" as "H1 threshold not reached; result depends on margin". Add a one-sentence statement that the 10% threshold was not informative.
New analysis needed: a figure only (data in hand).

### C2R07-02 MAJOR - Conditioning on survival: withdrawn cells are removed from the denominator, and the H1 verdict flips under the authors' own alternative
Location: Sections 2.3, 3.1.
Evidence: 498 of 9,392 first-release cells (5.3%) are excluded from the primary denominator. The authors' bound that counts every withdrawal as a change gives 11.6% for 2014-2017 (above the 10% threshold) and 7.2% overall. My composite (withdrawn or revised > 1 pp) is 6.9% overall with n >= 10 and 5.1% with n >= 20. The pre-registration lists disappearance as outcome O3, but H1 is defined only on retained cells. 210 of the withdrawals are a change of published measure (S. pneumoniae penicillin), which is arguably the largest "revision" in the dataset for that indicator.
Why it matters: the abstract headline (1.6%) is the most favourable of the available definitions, and the 2014-2017 verdict depends on a post hoc choice about which cells count.
Fix: make the composite outcome (withdrawn or revised > 1 pp, with the 129 no-count cells separated) co-primary in the abstract and Table 2, with the retained-cell figure as secondary. State plainly that the H1 verdict is definition-dependent for 2014-2017.
New analysis needed: no (already computed; change presentation).

### C2R07-03 MAJOR - "Stable for recent data years" is an exposure artefact, not a finding
Location: Abstract Conclusions, Discussion, final paragraph.
Evidence: share of cells revised > 1 pp by number of later releases (my reproduction; lag = 2025 minus data year): lag 1: 0.12%; lag 2: 0.0%; lag 3: 0.0%; lag 4: 1.0%; lag 5: 2.6%; lag 6: 2.4%. Data years 2022 and 2023 have exactly zero large revisions after two to three releases, none of which contained an event. Revisions happen at release-wide events (2019, 2021). Years 2019 and 2020, which are recent relative to those events, were revised at 2.4% and 2.6%. Only 9 of 3,215 cells for 2021-2024 were revised.
Why it matters: absence of an event in the observed window says nothing about stability under the next breakpoint or definition change. The conclusion advises users that recent data are reliable on evidence that cannot show it.
Fix: delete "recent data years" from the Conclusions and the final sentence of the Discussion; replace with a statement that recent years have had little exposure and that stability is untested against a new event. Show the lag-matched table in the main text.
New analysis needed: no.

### C2R07-04 MAJOR - Forecast comparison: unequal tuning budgets, an arguably under-tuned strongest challenger, and short-history models
Location: Section 2.6, Section 3.4, Table S6, src/amrrev/models/forecast.py (GRIDS).
Evidence: grid sizes are persistence 1, 3-year mean 1, logit-linear 5, damped ETS 6, ARIMA 3, EB shrink 5, GBM 12. Persistence and the mean are untuned by construction. The pre-registration says "same tuning budget = grid of <= 20 configurations each" but the code gives 1 to 12. For GBM the selected configuration sits on the grid boundary in all three dimensions (lr 0.03 = lowest, num_leaves 7 = lowest, n_estimators 300 = highest). On development data GBM already beats persistence (2.94 vs 3.11 pp), while on the locked test it ties (3.01 vs 3.04); the other models are significantly worse than persistence in 8 of 12 comparisons. Series need only three points (len(d) < 3 filter), so ARIMA, damped ETS and logit-linear are fitted to 3-10 annual values per series. No simple stronger baselines (for example last value shrunk toward the country-indicator mean, or a pooled-slope drift) are included.
Why it matters: "no model beats persistence" and "8 of 12 significantly worse" are statements about this particular set of weakly specified challengers. They are used in the Discussion to support Jeffrey et al.
Fix: either soften the claim to "none of these seven specified models" and delete the comparison with the literature, or add equal-budget random search (same number of configurations per model, extended grid for GBM) and one or two stronger naive baselines, then report by first-release %R stratum (near-zero series dominate MAE).
New analysis needed: yes (development-only retuning; do not touch the locked test).

### C2R07-05 MAJOR - H2 is untested by design and the exposed-period analysis supporting an effect is subgroup-driven
Location: Sections 2.6, 3.4, Abstract.
Evidence: on the locked test and external periods R2 - R1 MAE is at most 0.013 pp, which is expected since targets 2021-2025 were never exposed to the 2019 and 2021 events. The only nominally significant exposed-period effect is piperacillin-tazobactam: -0.20 pp (CI -0.41 to -0.004; 141 forecasts), the lower limit essentially zero, selected from at least seven models x several strata with no multiplicity control, on the same targets used for tuning. The abstract nevertheless reports it as a result.
Why it matters: both "H2 not supported" and the "vintage argument" statement rest on a design with essentially no power to detect the effect that was hypothesised.
Fix: add a positive-control simulation (inject the observed 2019 and 2021 revision pattern into the test-period series and report the R2 - R1 MAE shift the design would detect), move the P/T estimate out of the abstract or flag it as one of k looks, and state that H2 was untestable in the confirmatory sets.
New analysis needed: yes (simulation, small).

### C2R07-06 MODERATE - Confidence intervals understate uncertainty for the headline; effective number of independent events is tiny
Location: Section 2.7, Table 2, Abstract.
Evidence: of 146 large revisions, 96 (66%) come from two indicators (49 P. aeruginosa combined resistance, 47 piperacillin-tazobactam) at two release events (63 country-pathogen-release episodes). Excluding those two indicators the rate is 0.60% (vs 1.64%). The authors' indicator-resampling interval (0.5 to 3.3%) is twice as wide as the one in the abstract (1.1 to 2.2%).
Why it matters: the abstract interval is a country-cluster interval that the authors themselves say is too narrow; readers will quote it.
Fix: use the indicator (or indicator x country) interval as the headline interval, in the abstract and Table 2.
New analysis needed: no.

### C2R07-07 MODERATE - Definition changes are counted as data revisions through label-matching
Location: Sections 2.3, 3.1, 3.2.
Evidence: cells are matched on the population label. For P. aeruginosa combined resistance the paper itself documents a change of inclusion rule (3 to 5 groups) and %R changed in 167 of 190 cells with tested n falling in 168. The S. pneumoniae penicillin measure was replaced. These are redefinitions of the indicator, not revisions of the same quantity, yet they supply a large part of the 5.5% P. aeruginosa headline and of the "revision" counts.
Why it matters: the paper presents revision as a property of the surveillance data; for the dominant indicators it is a property of the indicator definition. Users need different advice for the two.
Fix: split large revisions into "same definition, changed data" vs "documented definition change" in Table 3, and give the headline excluding documented definition changes.
New analysis needed: no (classification from ECDC text already in hand).

### C2R07-08 MODERATE - The "89.6% unchanged" headline depends on the 1e-6 tolerance and on vintage storage precision
Location: Section 2.3, Abstract.
Evidence: my exact-comparison results: unchanged at tolerance 1e-12 is 76.1%; at 1e-9 76.3%; at 1e-6 89.6%; at 0.01 pp 90.4%; at 0.05 pp 92.2%. The 13.5% of cells in between all have |difference| 1e-9 to 1e-8 and all belong to data years 2014 and 2015 (about 74% of cells for those years), i.e. an eight-decimal storage artefact in the 2014 and 2015 first releases. The tolerance is reasonable, but the figure is quoted to three significant digits with no sensitivity statement. A further 0.8% differ by 1e-6 to 0.01 pp (display rounding), so "unchanged" mixes true no change with sub-rounding change.
Why it matters: the tolerance was chosen after seeing the data and sets the headline; it is small, but a reviewer cannot tell that from the paper.
Fix: report "unchanged to within display precision (0.01 pp)" and add one line with the tolerance sweep.
New analysis needed: no.

### C2R07-09 MODERATE - Trend assessment: denominators not reproduced, "real time" is not as published, and agreement is high by construction
Location: Sections 2.5, 3.3.
Evidence: my independent emulation yields 6,230 assessments and 2,014 with a trend (paper: 6,578 and 2,101); reclassification rates agree (0.64% vs 0.6%) but I cannot reproduce the denominator from the stated rule. The "real-time" classification uses the whole four-year window from release v, which is not what ECDC reported (ECDC uses its own method), so this measures the effect of data revision on a generic test and not on published trend statements. The Cochran-Armitage test ignores overdispersion, so many "trends" are spurious in both versions; agreement among spurious classes is not evidence that real-time decisions are reliable. The authors already note that kappa is high partly by construction.
Fix: document the inclusion rule exactly (which windows enter, handling of missing years), report the denominator reconciliation, and add an overdispersion-adjusted variant (quasi-binomial) as a sensitivity analysis.
New analysis needed: yes (small).

### C2R07-10 MINOR - Pre-registration weaknesses compound the above
Location: Section 2.1, PREREGISTRATION.md.
Evidence: thresholds set by the authors, not an independent registry, two sensitivity analyses vacuous (SA3 identical by construction), "same tuning budget" statement contradicted by the grids (see 04), and the headline findings (P. aeruginosa, release events) emerged post hoc. The paper discloses most of this.
Fix: state in the abstract methods that all results other than the primary 1.6% and trend figures are post hoc; list the budget deviation in Table S1.
New analysis needed: no.

### C2R07-11 MINOR - Submission readiness
Location: Data availability, Ethics, Author contributions, Funding, COI, AI statement.
Evidence: repository DOI, CRediT, funding, COI statements and model version are placeholders. The AI disclosure is otherwise adequate.
Fix: complete before submission.
New analysis needed: no.

## Scores (1-10)
Novelty 5; rigour 5; statistics 5; reproducibility 8 (the core counts reproduce exactly from interim data; the trend denominator does not); clarity 7; journal fit 6.

## Recommendation
Major revision. The arithmetic is sound and I could reproduce it. The interpretation ("stable", "recent years", "no model beats persistence", "H2 not supported") is more favourable than the evidence permits because the margin, threshold, denominator and forecast challenger set were chosen so that the null was the likely outcome. Issues 01-05 need analyses or rewording before publication.

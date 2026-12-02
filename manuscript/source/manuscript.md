---
title: "Sampling noise, not data revision, limits the interpretation of annual country-level antimicrobial resistance surveillance in Europe: a vintage analysis of EARS-Net releases, 2014–2025"
running_title: "Revisions and noise in European AMR surveillance"
article_type: Original Research
keywords: antimicrobial resistance; public health surveillance; EARS-Net; data quality; data revision; forecasting; minimum detectable change; Europe
---

# Abstract

**Background:** Country-level percentages of resistant invasive isolates published by the European Antimicrobial Resistance Surveillance Network (EARS-Net) guide national action plans and monitoring of European Union targets, and are usually read as soon as they appear. Whether these first-release figures are later revised, and how much year-to-year change can be distinguished from sampling variation, has not been quantified.

**Methods:** We retrieved every archived annual EARS-Net release held in the European Centre for Disease Prevention and Control Surveillance Atlas (releases 2014–2025; {{n_countries}} countries; {{n_groups}} pathogen–antimicrobial groups). Following a pre-registered protocol, we compared first-release and latest-release resistance percentages for data years 2014–2024, emulated real-time trend assessments, evaluated seven forecasting models under real-time and revised data on a locked test period (2021–2023) and a later external period (2024–2025), replicated the revision analysis in the food- and waterborne AMR surveillance stream, and estimated the change in resistance that each country could detect from one year to the next.

**Results:** Of {{n_cells}} country–group–year estimates, {{within1}}% changed by at most 1 percentage point (pp) between first and latest release; {{gt1}} changed by more than 1 pp, concentrated in *Pseudomonas aeruginosa* and data years from 2019 onwards. Real-time trend classifications agreed with those based on later data in all but {{a3_reclass}} of {{a3_n}} assessments (kappa {{a3_kappa}}), and map classes and country rankings were essentially unchanged. Training or evaluating forecasts on revised instead of real-time data changed mean absolute error by at most {{max_abs_contrast}} pp; no model was materially more accurate than carrying forward the last observed value (test-period error {{test_persist}}). Only {{noise_signif}} of year-on-year changes were distinguishable from binomial sampling variation, and the median minimum detectable annual change was {{mdc_median}} pp.

**Conclusions:** First-release EARS-Net figures are reliable for the uses examined. The binding constraint on interpreting annual country-level changes is sampling variation, which should be reported alongside each estimate and considered when setting and monitoring targets.

# 1 Introduction

Antimicrobial resistance (AMR) is a leading cause of death from bacterial infection worldwide, and its burden in the European Union and European Economic Area (EU/EEA) is concentrated in a small number of pathogen–antimicrobial combinations [@amr2022; @cassini2019; @gbd2024]. The European Antimicrobial Resistance Surveillance Network (EARS-Net), coordinated by the European Centre for Disease Prevention and Control (ECDC), collects antimicrobial susceptibility results for invasive isolates from national networks and publishes the percentage of resistant isolates per country, pathogen and antimicrobial group each year [@simonsen2018; @ecdcatlas]. These figures feed national action plans, cross-country comparisons, ecological studies of antimicrobial use and resistance, and monitoring of the 2023 Council Recommendation targets for 2030 [@goossens2005; @bell2014; @allel2023; @giske2026; @hogberg2026; @cooke2025; @oecd2023].

Decisions are taken on the figures available when each report is published. Surveillance data are, however, living data: laboratories report late, national networks change composition, earlier submissions are corrected, and interpretive criteria change, most visibly when the European Committee on Antimicrobial Susceptibility Testing (EUCAST) redefined the intermediate category as "susceptible, increased exposure" from 2019 [@kahlmeter2017; @aupaix2024; @brown2015; @cusack2019]. In other surveillance systems, the gap between first-reported and later values ("revision" or "backfill") is large enough that real-time analyses must model it explicitly, and forecasts evaluated on revised data appear more accurate than they were in real time [@croushore2001; @tang2025; @niu2026; @wolffram2023; @bastos2019; @gunther2021]. Forecasting studies of European AMR data have so far used a single data version [@colson2019; @sergounioti2026; @hashiguchi2019; @alvarezuria2018], and analyses of EARS-Net representativeness have examined laboratory coverage within a release rather than change between releases [@gagliotti2021; @karagiannidou2023]. We found no study that quantified how EARS-Net estimates change between releases or what such change would mean for the decisions those estimates support.

A second question follows directly. If revisions are small, the remaining uncertainty in an annual country-level percentage is mostly sampling variation, which depends on the number of isolates tested. How much of the year-to-year movement in published percentages exceeds that variation, and how large a change each country can detect, matter for anyone reading an annual report or setting a quantitative target, yet are not reported alongside EARS-Net figures.

We therefore assembled every archived annual EARS-Net release available in the ECDC Surveillance Atlas and asked four pre-registered questions: how large and in which direction revisions are (Section 3.1); which estimates are revised (Section 3.2); whether real-time trend assessments, map classes and country rankings agree with those made on later data (Section 3.3); and whether the data version used to train or evaluate forecasting models changes measured accuracy or model ranking (Section 3.4). An amendment, registered before it was run, added a replication in a second ECDC surveillance stream and an analysis of sampling variation (Sections 3.5–3.6). Our contributions are a census of between-release revisions in EARS-Net with their correlates (Tables 2–3, Figure 2), an emulation of real-time trend, map and ranking decisions (Figure 4, Table 5), a vintage-aware evaluation of seven forecasting approaches with a locked test period (Table 4, Figures 3 and 5B), and country-level minimum detectable changes (Figure 5A, Table 5).

# 2 Materials and methods

## 2.1 Study design and protocol

This is a retrospective analysis of routinely collected, aggregated surveillance data. The protocol, including hypotheses, outcome definitions, thresholds, models, splits, bootstrap settings and sensitivity analyses, was committed to a version-controlled repository before any outcome was computed (PREREGISTRATION.md, version 1). Seven deviations and one amendment are listed with timestamps in the same file and summarised in Supplementary Table S1; the amendment (Sections 2.7–2.8) was registered after the primary results were known and is reported as such. The only data access before registration was a count of how many cells appeared in more than one release, to confirm feasibility. Reporting follows the RECORD extension of STROBE for routinely collected data (Supplementary File 2).

## 2.2 Data sources

EARS-Net collects results of antimicrobial susceptibility testing of invasive isolates (blood and cerebrospinal fluid) of eight bacterial species from national surveillance networks in EU/EEA countries; the first isolate per patient, pathogen and year is retained [@simonsen2018]. ECDC publishes country-level annual aggregates in the Surveillance Atlas of Infectious Diseases and keeps each annual release as a separate archived dataset [@ecdcatlas]. On 1 December 2026 we retrieved, through the Atlas web service, the number of tested isolates, the number of resistant isolates and the percentage resistant (%R) for every country, pathogen–antimicrobial group and data year in each archived release from 2014 to 2025. A release is labelled by its most recent data year. For the four years with two archived versions we used the last version (sensitivity analysis S1 used the first). For the replication (Section 2.7) we retrieved the same quantities from the food- and waterborne disease AMR stream (FWD-AMR) for human non-typhoidal *Salmonella* spp., *Campylobacter jejuni* and *C. coli* (all serovars or species, every antimicrobial reported). Raw responses were stored with SHA-256 checksums; the retrieval code regenerates every file.

## 2.3 Definitions

The unit of analysis is a cell: one country, one pathogen–antimicrobial group and one data year. The first-release estimate of a cell for data year *t* is its value in release *t*; the latest estimate is its value in the 2025 release; the revision Δ is the latest minus the first-release %R, in percentage points (pp). The primary analysis included data years 2014–2024 and cells with at least 10 tested isolates in the first release; ECDC does not publish %R for smaller cells, so the pre-registered sensitivity analysis including them (S3) reproduced the primary set. We pre-specified 1 pp as the margin below which a revision is negligible.

## 2.4 Revision magnitude and correlates

Outcomes were the distribution of |Δ|, the proportion of cells with |Δ| above 1, 2 and 5 pp, the mean Δ, the one-year revision (release *t*+1 minus release *t*), the proportion of cells whose number of tested isolates changed by more than 5%, and cells present in one release and absent in the other. Correlates of a revision above 1 pp were estimated with a Bayesian binomial mixed model (variational fit) with fixed effects for the logarithm of tested isolates in the first release, pathogen, data year 2019 or later (the period after the EUCAST redefinition of the intermediate category) and years elapsed since first release, and a random intercept for country.

## 2.5 Real-time trend, map and ranking decisions

For each release *v* from 2017 to 2024 and each country–group, we classified the trend over data years *v*−3 to *v* as increasing, decreasing or no significant trend using the Cochran–Armitage test for linear trend (two-sided α = 0.05) [@armitage1955], once with the data in release *v* (real time) and once with the latest data for the same window; windows required at least 10 isolates in every year of both versions. We report the proportion of assessments that changed class and Cohen's kappa. As registered in the amendment, we also report the proportion of cells whose ECDC-style map class (<1, 1–<5, 5–<10, 10–<25, 25–<50, ≥50%) differed between first and latest release, Spearman's correlation between first-release and latest country percentages within each group–year with at least 10 countries, and how often the five highest-percentage countries changed.

## 2.6 Forecasting under real-time and revised data

Each country–group's %R was forecast one year ahead with seven models: persistence (last value); mean of the last three years; a linear trend on the logit scale; damped-trend exponential smoothing; ARIMA with order selected by the Akaike information criterion among five candidates [@hyndman2008]; an empirical-Bayes model that shrinks each series' logit-linear slope toward its pathogen–antimicrobial group mean; and gradient boosting (LightGBM) pooled across series, using lagged values, recent change, the logarithm of tested isolates and the group (ten random seeds). Three regimes defined the data used: R1, training on release *t* and scoring against the first estimate of *t*+1 (what a forecaster experiences in real time); R2, training on the latest release truncated at *t* and scoring against the latest value of *t*+1 (common practice in retrospective studies); R3, training as in R1 and scoring against the latest value. Hyperparameters were selected within each regime from a grid of at most 20 configurations using forecast targets 2016–2020 only. The locked test period (targets 2021–2023) and the external period (targets 2024–2025) were evaluated once, by a script that refuses access without a logged reason; the access log records {{n_test_access}} accesses, one per set. Prediction intervals (80% and 95%) were obtained for all models from development residual quantiles. Outcomes were the mean absolute error (MAE), interval coverage and the weighted interval score [@bracher2021; @gneiting2007; @bosse2023]. The R2−R1 difference in MAE was estimated on cells present in both regimes; p-values were adjusted for seven comparisons per period by Holm's method, and agreement of model rankings was measured with Kendall's τ.

## 2.7 Replication in a second surveillance stream

The Atlas archive held FWD-AMR content only for releases 2019, 2020 and 2021 (later archived datasets returned no data and the current dataset duplicated the 2020 release), so the replication compared first-release and 2021 values for data years 2019–2020, the 2019 and 2021 releases for data years 2013–2018, and trend windows of releases 2019 and 2020. Resistant counts were derived from %R and the number tested.

## 2.8 Sampling variation and minimum detectable change

Using the latest release, for consecutive data years with at least 10 isolates in both years, we compared the observed absolute year-on-year change in %R with the change expected from binomial sampling alone if the true proportion had not changed, 100·√(2/π)·√(p(1−p)(1/n₁+1/n₂)), where p is the pooled proportion. We report the proportion of changes significant by a two-proportion z-test (two-sided α = 0.05) and, for the most recent data year, the minimum change detectable with 80% power at α = 0.05 assuming the same number of isolates in two consecutive years.

## 2.9 Statistical analysis

Confidence intervals (95%) were obtained by resampling countries with replacement (2,000 replicates, fixed seed), which respects clustering of cells within countries [@fieldwelsh2007]. Proportions and differences are reported with these intervals; inference relies on estimation, and the only family of hypothesis tests used for a claim (Section 2.6) is multiplicity-adjusted. Analyses used Python 3.13 (pandas, statsmodels, scikit-learn, LightGBM) on a 4-core CPU; the descriptive analyses ran in about 3 minutes and the forecasting development in several hours.

## 2.10 Ethics and data access

The study used publicly available, aggregated country-level data that cannot identify individuals; no ethics approval was required for this secondary analysis of public data. ECDC data are reused with acknowledgement of the source.

# 3 Results

## 3.1 How large are revisions between releases?

The primary analysis included {{n_cells}} cells from {{n_countries}} countries and {{n_groups}} pathogen–antimicrobial groups (Table 1; Table 2). In {{zero}}% of cells the latest %R equalled the first-release value, and {{within1}}% differed by at most 1 pp. Revisions above 1 pp affected {{gt1}} of cells, above 2 pp {{gt2}}, and above 5 pp {{gt5}}; the 99th percentile of |Δ| was {{p99}} pp and the largest revision {{max_abs}} pp (Figure 2A). The mean revision was {{mean_delta}}, so later releases were on average marginally lower. One year after first release, {{gt1_1y}} of cells had moved by more than 1 pp. The number of tested isolates changed by more than 5% in {{ntested_changed}}% of cells, and {{o3_dis}} of {{o3_union}} cells ({{o3_dis_pct}}%) present in a first release were absent from the latest release, while {{o3_app}} appeared later. The answer to the first question is that first-release percentages are revised rarely and by small amounts; withdrawal of cells is more common than revision of their values.

## 3.2 Which estimates are revised?

Revisions were concentrated rather than spread across the data (Figure 2B–C). More than 1 pp of revision affected {{pa_gt1}}% of *P. aeruginosa* cells, compared with {{ec_gt1}}% for *Escherichia coli* and {{spn_gt1}}% for *Streptococcus pneumoniae*. In the mixed model (Table 3), the odds of a revision above 1 pp were higher for *P. aeruginosa* (odds ratio {{or_pa}}, relative to *Acinetobacter* spp.) and for data years from 2019 onwards ({{or_post2019}}), increased with each year elapsed since first release ({{or_years}}) and decreased with the number of isolates tested ({{or_logn}} per log unit). Of the {{rev_big}} cells revised by more than 1 pp, {{rev_big_with_n}} ({{rev_big_with_n_pct}}%) also had a change of more than 5% in tested isolates, consistent with late or corrected submissions; the remainder changed classification without changing the denominator. Conversely, {{nchg_no_rev}} cells had their denominator change by more than 5% without a %R revision above 1 pp. By region, the proportion ranged from {{reg_north}}% in Northern to {{reg_south}}% in Southern Europe. Data years 2022–2024 have had less time to be revised, which accounts for their lower proportions (Figure 2C).

## 3.3 Do real-time decisions agree with decisions on later data?

Of {{a3_n}} trend assessments, {{a3_reclass}} changed class when recomputed on later data (kappa {{a3_kappa}}; Figure 4): {{a3_inc_to_none}} real-time increasing trends and {{a3_dec_to_none}} decreasing trends became non-significant, {{a3_none_to_change}} assessments without a detectable trend became increasing or decreasing, and {{a3_reversal}} reversed direction. Map classes changed for {{map_changed}} of cells. Within each group–year, the Spearman correlation between first-release and latest country percentages was at least {{rank_rho_min}} across {{rank_n}} group–years, and the five highest-percentage countries changed in {{top5_changed}}% ({{top5_n}}) of them (Table 5). Decisions that depend on direction of trend, map category or ranking would almost never have been altered by waiting for revised data.

## 3.4 Does the data version change forecast accuracy?

On the locked test period ({{test_n}} forecasts per model and regime), MAE ranged from {{test_gbm}} for gradient boosting to {{test_lin}} for the linear trend; persistence achieved {{test_persist}} (Table 4, Figure 3). In the external period, persistence ({{ext_persist}}) and gradient boosting ({{ext_gbm}}) were indistinguishable. Moving from real-time (R1) to revised data (R2) changed MAE by at most {{max_abs_contrast}} pp for any model (Figure 5B); after Holm adjustment one of fourteen contrasts differed from zero, {{holm_sig_desc}}, a difference too small to matter. Model rankings agreed between regimes (Kendall's τ {{tau_test}} in the test period, {{tau_ext}} in the external period, where persistence and gradient boosting were tied). Empirical 80% intervals covered {{cov80_min}}–{{cov80_max}} and 95% intervals {{cov95_min}}–{{cov95_max}} of test outcomes. For annual EARS-Net percentages, therefore, the data version does not affect forecast evaluation, and no model improves materially on carrying the last value forward.

## 3.5 Does the finding replicate in a second surveillance stream?

In FWD-AMR, {{fwd_within1}}% of {{fwd_cells}} first-release cells for data years 2019–2020 were within 1 pp of the 2021 release (above 1 pp: {{fwd_gt1}}); for data years 2013–2018, {{fwd_hist_gt1}} of {{fwd_hist_cells}} cells changed by more than 1 pp between the 2019 and 2021 releases, and {{fwd_a3_reclass}} of {{fwd_a3_n}} trend assessments changed class (kappa {{fwd_kappa}}). The replication supports the main result within the shorter archive available.

## 3.6 How much year-to-year change can be distinguished from sampling variation?

Across {{noise_pairs}} consecutive-year pairs, the mean absolute change in %R was {{noise_obs}} pp, whereas sampling variation alone would produce {{noise_exp}} pp ({{noise_ratio}}% of the observed value). Only {{noise_signif}} of year-on-year changes were statistically distinguishable from sampling variation (Table 5). For data year {{mdc_year}}, the median minimum detectable change was {{mdc_median}} pp (interquartile range {{mdc_iqr}}), from {{mdc_q4}} pp in the quartile of cells with the most isolates to {{mdc_q1}} pp in the quartile with the fewest (Figure 5A); it was {{mdc_ec}} pp for *E. coli* and {{mdc_acin}} pp for *Acinetobacter* spp. Most annual movement in country-level percentages is thus compatible with chance, which also explains why persistence forecasts were hard to beat.

# 4 Discussion

Across eleven data years and the full set of archived releases, EARS-Net country-level resistance percentages were almost never revised by more than 1 pp, and the revisions that did occur were too small and too rare to alter trend classifications, map categories, country rankings or the evaluation of forecasting models. The same held in the food- and waterborne AMR stream. The uncertainty that does matter for annual interpretation is sampling variation: fewer than one in five year-on-year changes exceeded it, and for a quarter of country–group combinations only a change of more than {{mdc_q1}} pp could be detected reliably.

This picture differs from that in weekly infectious-disease surveillance, where reporting delays routinely change recent counts and where nowcasting and revision forecasting have become standard tools [@tang2025; @niu2026; @wolffram2023; @mellor2025; @bastos2019; @gunther2021], and from macroeconomic data, where real-time and revised values diverge enough to change forecast evaluations [@croushore2001]. The difference is plausibly structural: EARS-Net aggregates a full year of isolates per cell, is published in the autumn of the following year, and is validated before publication, so most late reports arrive before the first release. Where revisions did occur, they clustered in *P. aeruginosa* and in data from 2019 onwards. For *P. aeruginosa*, several agents moved from the susceptible to the "susceptible, increased exposure" category in EUCAST breakpoint tables from 2020, and laboratories adopted the change at different times [@kahlmeter2017; @aupaix2024]; reclassification of submitted results is a coherent explanation, although our aggregated data cannot confirm it. The association with years since first release and the inverse association with isolate numbers are expected mechanically and are reported for completeness rather than as insight.

For forecasting, our results qualify two common practices. Retrospective evaluations of AMR forecasts usually train and score models on a single, latest data version [@colson2019; @sergounioti2026; @alvarezuria2018; @aldeyab2023]; for EARS-Net this shortcut is harmless, in contrast to settings where it inflates apparent accuracy [@croushore2001; @lopez2024]. More consequential is that six models, including gradient boosting and ARIMA, were not materially more accurate than persistence one year ahead, and the sampling analysis shows why: much of the observed change is noise that no model can predict. Claims of improved AMR forecasting at country level should be compared against persistence and judged against the sampling floor [@reich2019; @cramer2022; @mathis2024; @rabbani2026].

The practical implications concern reporting and target setting. Because first releases are reliable, analysts and policymakers need not wait for later releases or correct published figures before acting. Annual reports could, however, show binomial confidence intervals or minimum detectable changes next to each country estimate, so that readers do not interpret changes smaller than the detectable threshold as signals in countries with few isolates. The 2030 EU targets are expressed as relative reductions in incidence rather than in %R, so our minimum detectable changes do not translate directly into target detectability [@giske2026; @hogberg2026], but the same logic applies: for countries with small numbers of resistant bloodstream infections, multi-year averages or pooled indicators will be needed to tell progress from noise. Ecological analyses that relate consumption to resistance across countries and years [@goossens2005; @bell2014; @allel2023; @jiacra4] should likewise weight by, or model, the sampling variance of each country-year.

Several limitations apply. First, the archive covers releases, not every correction made between releases; revisions made before a first release are invisible, so our estimates describe the reliability of published figures, not of raw submissions. Second, ECDC suppresses %R for cells with fewer than 10 isolates, the cells in which revisions would be largest in relative terms. Third, we could not separate mechanisms such as late reporting, reclassification under new breakpoints, or changes in laboratory participation, because the aggregated data do not record them. Fourth, the replication stream had only three releases. Fifth, the minimum detectable change assumes binomial sampling of isolates and ignores between-hospital clustering and changes in blood-culturing practice, so true detection thresholds are probably larger [@gagliotti2021; @karagiannidou2023]. Sixth, the results concern country-level annual aggregates of two ECDC systems and may not transfer to WHO GLASS or to national systems with different validation processes [@sentis2026; @penalva2022].

Future work should test revision behaviour in systems with shorter publication lags, such as the quarterly and electronic health record-based surveillance now piloted in Europe [@penalva2022; @sentis2026], incorporate between-hospital clustering into detectable-change calculations, and examine target detectability with the incidence-based indicators used for the 2030 targets.

In summary, first-release EARS-Net figures can be used as published. The main constraint on interpreting annual changes is sampling variation, with a median minimum detectable change of {{mdc_median}} pp, which surveillance reports could state explicitly.

# Data availability statement

The original data are publicly available from the ECDC Surveillance Atlas of Infectious Diseases (https://atlas.ecdc.europa.eu). Code to download every archived release, run all analyses and regenerate all tables, figures and numbers in this article is available at [REPOSITORY DOI PLACEHOLDER — to be deposited on Zenodo by the authors].

# Ethics statement

Ethical approval was not required for this study, which used publicly available, aggregated and non-identifiable surveillance data, in accordance with local legislation and institutional requirements. [AUTHORS TO CONFIRM WITH THEIR INSTITUTION.]

# Author contributions

[CRediT statement to be completed by the authors.]

# Funding

[To be completed by the authors.]

# Conflict of interest

[To be completed by the authors.]

# Generative AI statement

The authors declare that generative AI was used in the creation of this manuscript. [Tool, version, purpose and verification to be stated by the authors; see AUTHOR_VERIFICATION_CHECKLIST.md: an AI coding and writing assistant (Claude, Anthropic) was used to write analysis code, run analyses, retrieve and verify references and draft text; all outputs must be checked by the authors.]

# Acknowledgments

We thank the national surveillance networks and laboratories participating in EARS-Net and the food- and waterborne disease AMR surveillance, and ECDC for maintaining public archives of each release.

# Figure legends

**Figure 1.** Study design. [Schematic: archived releases 2014–2025 → cell construction → analyses A1–A4 and amendment U1–U4.]

**Figure 2.** Revisions of EARS-Net resistance percentages between first and latest release, data years 2014–2024. (A) Distribution of revisions (latest minus first release, pp; log-scaled count axis; grey band ±1 pp). (B) Proportion of cells revised by more than 1 pp, by pathogen. (C) Proportion of cells revised by more than 1 pp, by data year; recent years have had less time to be revised.

**Figure 3.** Mean absolute error of one-year-ahead forecasts of country-level resistance percentages under real-time (R1) and revised (R2) data, by model, for the locked test period (A, targets 2021–2023) and the external period (B, targets 2024–2025). Bars are 95% confidence intervals from resampling countries.

**Figure 4.** Agreement between trend classifications made in real time and with the latest release (Cochran–Armitage test over four data years; releases 2017–2024). Cell shading is on a log scale.

**Figure 5.** (A) Median minimum detectable year-on-year change in resistance percentage (80% power, α = 0.05) by quartile of tested isolates, most recent data year. (B) Paired difference in mean absolute error between revised (R2) and real-time (R1) data for each model; bars are 95% confidence intervals from resampling countries.

# Sampling noise, not data revision, limits the interpretation of annual country-level antimicrobial resistance surveillance in Europe: a vintage analysis of EARS-Net releases, 2014–2025

Running title: Revisions and noise in European AMR surveillance

Keywords: antimicrobial resistance; public health surveillance; EARS-Net; data quality; data revision; forecasting; minimum detectable change; Europe



# Abstract

**Background:** Country-level percentages of resistant invasive isolates published by the European Antimicrobial Resistance Surveillance Network (EARS-Net) guide national action plans and monitoring of European Union targets, and are usually read as soon as they appear. Whether these first-release figures are later revised, and how much year-to-year change can be distinguished from sampling variation, has not been quantified.

**Methods:** We retrieved every archived annual EARS-Net release held in the European Centre for Disease Prevention and Control Surveillance Atlas (releases 2014–2025; 30 countries; 29 pathogen–antimicrobial groups). Following a pre-registered protocol, we compared first-release and latest-release resistance percentages for data years 2014–2024, emulated real-time trend assessments, evaluated seven forecasting models under real-time and revised data on a locked test period (2021–2023) and a later external period (2024–2025), replicated the revision analysis in the food- and waterborne AMR surveillance stream, and estimated the change in resistance that each country could detect from one year to the next.

**Results:** Of 8,894 country–group–year estimates, 98.4% changed by at most 1 percentage point (pp) between first and latest release; 1.6% (95% CI 1.1 to 2.2%) changed by more than 1 pp, concentrated in *Pseudomonas aeruginosa* and data years from 2019 onwards. Real-time trend classifications agreed with those based on later data in all but 0.6% (95% CI 0.3 to 1.0%) of 6,578 assessments (kappa 0.987), and map classes and country rankings were essentially unchanged. Training or evaluating forecasts on revised instead of real-time data changed mean absolute error by at most 0.013 pp; no model was materially more accurate than carrying forward the last observed value (test-period error 3.04 pp (95% CI 2.42 to 3.68)). Only 16.3% (95% CI 13.6 to 19.1%) of year-on-year changes were distinguishable from binomial sampling variation, and the median minimum detectable annual change was 4.6 pp.

**Conclusions:** First-release EARS-Net figures are reliable for the uses examined. The binding constraint on interpreting annual country-level changes is sampling variation, which should be reported alongside each estimate and considered when setting and monitoring targets.

# 1 Introduction

Antimicrobial resistance (AMR) is a leading cause of death from bacterial infection worldwide, and its burden in the European Union and European Economic Area (EU/EEA) is concentrated in a small number of pathogen–antimicrobial combinations (1–3). The European Antimicrobial Resistance Surveillance Network (EARS-Net), coordinated by the European Centre for Disease Prevention and Control (ECDC), collects antimicrobial susceptibility results for invasive isolates from national networks and publishes the percentage of resistant isolates per country, pathogen and antimicrobial group each year (4, 5). These figures feed national action plans, cross-country comparisons, ecological studies of antimicrobial use and resistance, and monitoring of the 2023 Council Recommendation targets for 2030 (6–12).

Decisions are taken on the figures available when each report is published. Surveillance data are, however, living data: laboratories report late, national networks change composition, earlier submissions are corrected, and interpretive criteria change, most visibly when the European Committee on Antimicrobial Susceptibility Testing (EUCAST) redefined the intermediate category as "susceptible, increased exposure" from 2019 (13–16). In other surveillance systems, the gap between first-reported and later values ("revision" or "backfill") is large enough that real-time analyses must model it explicitly, and forecasts evaluated on revised data appear more accurate than they were in real time (17–22). Forecasting studies of European AMR data have so far used a single data version (23–26), and analyses of EARS-Net representativeness have examined laboratory coverage within a release rather than change between releases (27, 28). We found no study that quantified how EARS-Net estimates change between releases or what such change would mean for the decisions those estimates support.

A second question follows directly. If revisions are small, the remaining uncertainty in an annual country-level percentage is mostly sampling variation, which depends on the number of isolates tested. How much of the year-to-year movement in published percentages exceeds that variation, and how large a change each country can detect, matter for anyone reading an annual report or setting a quantitative target, yet are not reported alongside EARS-Net figures.

We therefore assembled every archived annual EARS-Net release available in the ECDC Surveillance Atlas and asked four pre-registered questions: how large and in which direction revisions are (Section 3.1); which estimates are revised (Section 3.2); whether real-time trend assessments, map classes and country rankings agree with those made on later data (Section 3.3); and whether the data version used to train or evaluate forecasting models changes measured accuracy or model ranking (Section 3.4). An amendment, registered before it was run, added a replication in a second ECDC surveillance stream and an analysis of sampling variation (Sections 3.5–3.6). Our contributions are a census of between-release revisions in EARS-Net with their correlates (Tables 2–3, Figure 2), an emulation of real-time trend, map and ranking decisions (Figure 4, Table 5), a vintage-aware evaluation of seven forecasting approaches with a locked test period (Table 4, Figures 3 and 5B), and country-level minimum detectable changes (Figure 5A, Table 5).

# 2 Materials and methods

## 2.1 Study design and protocol

This is a retrospective analysis of routinely collected, aggregated surveillance data. The protocol, including hypotheses, outcome definitions, thresholds, models, splits, bootstrap settings and sensitivity analyses, was committed to a version-controlled repository before any outcome was computed (PREREGISTRATION.md, version 1). Seven deviations and one amendment are listed with timestamps in the same file and summarised in Supplementary Table S1; the amendment (Sections 2.7–2.8) was registered after the primary results were known and is reported as such. The only data access before registration was a count of how many cells appeared in more than one release, to confirm feasibility. Reporting follows the RECORD extension of STROBE for routinely collected data (Supplementary File 2).

## 2.2 Data sources

EARS-Net collects results of antimicrobial susceptibility testing of invasive isolates (blood and cerebrospinal fluid) of eight bacterial species from national surveillance networks in EU/EEA countries; the first isolate per patient, pathogen and year is retained (4). ECDC publishes country-level annual aggregates in the Surveillance Atlas of Infectious Diseases and keeps each annual release as a separate archived dataset (5). On 1 December 2026 we retrieved, through the Atlas web service, the number of tested isolates, the number of resistant isolates and the percentage resistant (%R) for every country, pathogen–antimicrobial group and data year in each archived release from 2014 to 2025. A release is labelled by its most recent data year. For the four years with two archived versions we used the last version (sensitivity analysis S1 used the first). For the replication (Section 2.7) we retrieved the same quantities from the food- and waterborne disease AMR stream (FWD-AMR) for human non-typhoidal *Salmonella* spp., *Campylobacter jejuni* and *C. coli* (all serovars or species, every antimicrobial reported). Raw responses were stored with SHA-256 checksums; the retrieval code regenerates every file.

## 2.3 Definitions

The unit of analysis is a cell: one country, one pathogen–antimicrobial group and one data year. The first-release estimate of a cell for data year *t* is its value in release *t*; the latest estimate is its value in the 2025 release; the revision Δ is the latest minus the first-release %R, in percentage points (pp). The primary analysis included data years 2014–2024 and cells with at least 10 tested isolates in the first release; ECDC does not publish %R for smaller cells, so the pre-registered sensitivity analysis including them (S3) reproduced the primary set. We pre-specified 1 pp as the margin below which a revision is negligible.

## 2.4 Revision magnitude and correlates

Outcomes were the distribution of |Δ|, the proportion of cells with |Δ| above 1, 2 and 5 pp, the mean Δ, the one-year revision (release *t*+1 minus release *t*), the proportion of cells whose number of tested isolates changed by more than 5%, and cells present in one release and absent in the other. Correlates of a revision above 1 pp were estimated with a Bayesian binomial mixed model (variational fit) with fixed effects for the logarithm of tested isolates in the first release, pathogen, data year 2019 or later (the period after the EUCAST redefinition of the intermediate category) and years elapsed since first release, and a random intercept for country.

## 2.5 Real-time trend, map and ranking decisions

For each release *v* from 2017 to 2024 and each country–group, we classified the trend over data years *v*−3 to *v* as increasing, decreasing or no significant trend using the Cochran–Armitage test for linear trend (two-sided α = 0.05) (29), once with the data in release *v* (real time) and once with the latest data for the same window; windows required at least 10 isolates in every year of both versions. We report the proportion of assessments that changed class and Cohen's kappa. As registered in the amendment, we also report the proportion of cells whose ECDC-style map class (<1, 1–<5, 5–<10, 10–<25, 25–<50, ≥50%) differed between first and latest release, Spearman's correlation between first-release and latest country percentages within each group–year with at least 10 countries, and how often the five highest-percentage countries changed.

## 2.6 Forecasting under real-time and revised data

Each country–group's %R was forecast one year ahead with seven models: persistence (last value); mean of the last three years; a linear trend on the logit scale; damped-trend exponential smoothing; ARIMA with order selected by the Akaike information criterion among five candidates (30); an empirical-Bayes model that shrinks each series' logit-linear slope toward its pathogen–antimicrobial group mean; and gradient boosting (LightGBM) pooled across series, using lagged values, recent change, the logarithm of tested isolates and the group (ten random seeds). Three regimes defined the data used: R1, training on release *t* and scoring against the first estimate of *t*+1 (what a forecaster experiences in real time); R2, training on the latest release truncated at *t* and scoring against the latest value of *t*+1 (common practice in retrospective studies); R3, training as in R1 and scoring against the latest value. Hyperparameters were selected within each regime from a grid of at most 20 configurations using forecast targets 2016–2020 only. The locked test period (targets 2021–2023) and the external period (targets 2024–2025) were evaluated once, by a script that refuses access without a logged reason; the access log records 2 accesses, one per set. Prediction intervals (80% and 95%) were obtained for all models from development residual quantiles. Outcomes were the mean absolute error (MAE), interval coverage and the weighted interval score (31–33). The R2−R1 difference in MAE was estimated on cells present in both regimes; p-values were adjusted for seven comparisons per period by Holm's method, and agreement of model rankings was measured with Kendall's τ.

## 2.7 Replication in a second surveillance stream

The Atlas archive held FWD-AMR content only for releases 2019, 2020 and 2021 (later archived datasets returned no data and the current dataset duplicated the 2020 release), so the replication compared first-release and 2021 values for data years 2019–2020, the 2019 and 2021 releases for data years 2013–2018, and trend windows of releases 2019 and 2020. Resistant counts were derived from %R and the number tested.

## 2.8 Sampling variation and minimum detectable change

Using the latest release, for consecutive data years with at least 10 isolates in both years, we compared the observed absolute year-on-year change in %R with the change expected from binomial sampling alone if the true proportion had not changed, 100·√(2/π)·√(p(1−p)(1/n₁+1/n₂)), where p is the pooled proportion. We report the proportion of changes significant by a two-proportion z-test (two-sided α = 0.05) and, for the most recent data year, the minimum change detectable with 80% power at α = 0.05 assuming the same number of isolates in two consecutive years.

## 2.9 Statistical analysis

Confidence intervals (95%) were obtained by resampling countries with replacement (2,000 replicates, fixed seed), which respects clustering of cells within countries (34). Proportions and differences are reported with these intervals; inference relies on estimation, and the only family of hypothesis tests used for a claim (Section 2.6) is multiplicity-adjusted. Analyses used Python 3.13 (pandas, statsmodels, scikit-learn, LightGBM) on a 4-core CPU; the descriptive analyses ran in about 3 minutes and the forecasting development in several hours.

## 2.10 Ethics and data access

The study used publicly available, aggregated country-level data that cannot identify individuals; no ethics approval was required for this secondary analysis of public data. ECDC data are reused with acknowledgement of the source.

# 3 Results

## 3.1 How large are revisions between releases?

The primary analysis included 8,894 cells from 30 countries and 29 pathogen–antimicrobial groups (Table 1; Table 2). In 76.3% of cells the latest %R equalled the first-release value, and 98.4% differed by at most 1 pp. Revisions above 1 pp affected 1.6% (95% CI 1.1 to 2.2%) of cells, above 2 pp 0.9% (95% CI 0.5 to 1.2%), and above 5 pp 0.17% (95% CI 0.04 to 0.33%); the 99th percentile of |Δ| was 1.8 pp and the largest revision 12.9 pp (Figure 2A). The mean revision was -0.022 pp (95% CI -0.038 to -0.007 pp), so later releases were on average marginally lower. One year after first release, 0.8% (95% CI 0.4 to 1.3%) of cells had moved by more than 1 pp. The number of tested isolates changed by more than 5% in 5.7% of cells, and 498 of 9,941 cells (5.0%) present in a first release were absent from the latest release, while 58 appeared later. The answer to the first question is that first-release percentages are revised rarely and by small amounts; withdrawal of cells is more common than revision of their values.

## 3.2 Which estimates are revised?

Revisions were concentrated rather than spread across the data (Figure 2B–C). More than 1 pp of revision affected 5.5% of *P. aeruginosa* cells, compared with 0.1% for *Escherichia coli* and 0.0% for *Streptococcus pneumoniae*. In the mixed model (Table 3), the odds of a revision above 1 pp were higher for *P. aeruginosa* (odds ratio 4.64 (95% CrI 3.77 to 5.71), relative to *Acinetobacter* spp.) and for data years from 2019 onwards (1.92 (95% CrI 1.44 to 2.55)), increased with each year elapsed since first release (1.33 (95% CrI 1.30 to 1.36)) and decreased with the number of isolates tested (0.76 (95% CrI 0.74 to 0.79) per log unit). Of the 146 cells revised by more than 1 pp, 94 (64%) also had a change of more than 5% in tested isolates, consistent with late or corrected submissions; the remainder changed classification without changing the denominator. Conversely, 414 cells had their denominator change by more than 5% without a %R revision above 1 pp. By region, the proportion ranged from 0.5% in Northern to 2.6% in Southern Europe. Data years 2022–2024 have had less time to be revised, which accounts for their lower proportions (Figure 2C).

## 3.3 Do real-time decisions agree with decisions on later data?

Of 6,578 trend assessments, 0.6% (95% CI 0.3 to 1.0%) changed class when recomputed on later data (kappa 0.987; Figure 4): 9 real-time increasing trends and 11 decreasing trends became non-significant, 20 assessments without a detectable trend became increasing or decreasing, and 1 reversed direction. Map classes changed for 0.5% (95% CI 0.3 to 0.8%) of cells. Within each group–year, the Spearman correlation between first-release and latest country percentages was at least 0.96 across 319 group–years, and the five highest-percentage countries changed in 1.6% (5) of them (Table 5). Decisions that depend on direction of trend, map category or ranking would almost never have been altered by waiting for revised data.

## 3.4 Does the data version change forecast accuracy?

On the locked test period (2,482 forecasts per model and regime), MAE ranged from 3.01 pp (95% CI 2.41 to 3.60) for gradient boosting to 3.51 pp (95% CI 2.88 to 4.14) for the linear trend; persistence achieved 3.04 pp (95% CI 2.42 to 3.68) (Table 4, Figure 3). In the external period, persistence (2.91 pp (95% CI 2.30 to 3.57)) and gradient boosting (2.91 pp (95% CI 2.26 to 3.61)) were indistinguishable. Moving from real-time (R1) to revised data (R2) changed MAE by at most 0.013 pp for any model (Figure 5B); after Holm adjustment one of fourteen contrasts differed from zero, the empirical-Bayes shrunk trend on the test set, +0.012 pp (95% CI 0.004 to 0.021; Holm-adjusted p = 0.021), a difference too small to matter. Model rankings agreed between regimes (Kendall's τ 1.00 in the test period, 0.81 in the external period, where persistence and gradient boosting were tied). Empirical 80% intervals covered 0.79–0.82 and 95% intervals 0.94–0.95 of test outcomes. For annual EARS-Net percentages, therefore, the data version does not affect forecast evaluation, and no model improves materially on carrying the last value forward.

## 3.5 Does the finding replicate in a second surveillance stream?

In FWD-AMR, 99.4% of 700 first-release cells for data years 2019–2020 were within 1 pp of the 2021 release (above 1 pp: 0.6% (95% CI 0.0 to 1.3%)); for data years 2013–2018, 0.5% (95% CI 0.1 to 0.9%) of 2,165 cells changed by more than 1 pp between the 2019 and 2021 releases, and 0.5% (95% CI 0.0 to 1.3%) of 592 trend assessments changed class (kappa 0.989). The replication supports the main result within the shorter archive available.

## 3.6 How much year-to-year change can be distinguished from sampling variation?

Across 8,481 consecutive-year pairs, the mean absolute change in %R was 3.09 pp, whereas sampling variation alone would produce 2.18 pp (71% of the observed value). Only 16.3% (95% CI 13.6 to 19.1%) of year-on-year changes were statistically distinguishable from sampling variation (Table 5). For data year 2025, the median minimum detectable change was 4.6 pp (interquartile range 2.2 to 8.9), from 1.6 pp in the quartile of cells with the most isolates to 13.7 pp in the quartile with the fewest (Figure 5A); it was 2.2 pp for *E. coli* and 8.9 pp for *Acinetobacter* spp. Most annual movement in country-level percentages is thus compatible with chance, which also explains why persistence forecasts were hard to beat.

# 4 Discussion

Across eleven data years and the full set of archived releases, EARS-Net country-level resistance percentages were almost never revised by more than 1 pp, and the revisions that did occur were too small and too rare to alter trend classifications, map categories, country rankings or the evaluation of forecasting models. The same held in the food- and waterborne AMR stream. The uncertainty that does matter for annual interpretation is sampling variation: fewer than one in five year-on-year changes exceeded it, and for a quarter of country–group combinations only a change of more than 13.7 pp could be detected reliably.

This picture differs from that in weekly infectious-disease surveillance, where reporting delays routinely change recent counts and where nowcasting and revision forecasting have become standard tools (18–22, 35), and from macroeconomic data, where real-time and revised values diverge enough to change forecast evaluations (17). The difference is plausibly structural: EARS-Net aggregates a full year of isolates per cell, is published in the autumn of the following year, and is validated before publication, so most late reports arrive before the first release. Where revisions did occur, they clustered in *P. aeruginosa* and in data from 2019 onwards. For *P. aeruginosa*, several agents moved from the susceptible to the "susceptible, increased exposure" category in EUCAST breakpoint tables from 2020, and laboratories adopted the change at different times (13, 14); reclassification of submitted results is a coherent explanation, although our aggregated data cannot confirm it. The association with years since first release and the inverse association with isolate numbers are expected mechanically and are reported for completeness rather than as insight.

For forecasting, our results qualify two common practices. Retrospective evaluations of AMR forecasts usually train and score models on a single, latest data version (23, 24, 26, 36); for EARS-Net this shortcut is harmless, in contrast to settings where it inflates apparent accuracy (17, 37). More consequential is that six models, including gradient boosting and ARIMA, were not materially more accurate than persistence one year ahead, and the sampling analysis shows why: much of the observed change is noise that no model can predict. Claims of improved AMR forecasting at country level should be compared against persistence and judged against the sampling floor (38–41).

The practical implications concern reporting and target setting. Because first releases are reliable, analysts and policymakers need not wait for later releases or correct published figures before acting. Annual reports could, however, show binomial confidence intervals or minimum detectable changes next to each country estimate, so that readers do not interpret changes smaller than the detectable threshold as signals in countries with few isolates. The 2030 EU targets are expressed as relative reductions in incidence rather than in %R, so our minimum detectable changes do not translate directly into target detectability (9, 10), but the same logic applies: for countries with small numbers of resistant bloodstream infections, multi-year averages or pooled indicators will be needed to tell progress from noise. Ecological analyses that relate consumption to resistance across countries and years (6–8, 42) should likewise weight by, or model, the sampling variance of each country-year.

Several limitations apply. First, the archive covers releases, not every correction made between releases; revisions made before a first release are invisible, so our estimates describe the reliability of published figures, not of raw submissions. Second, ECDC suppresses %R for cells with fewer than 10 isolates, the cells in which revisions would be largest in relative terms. Third, we could not separate mechanisms such as late reporting, reclassification under new breakpoints, or changes in laboratory participation, because the aggregated data do not record them. Fourth, the replication stream had only three releases. Fifth, the minimum detectable change assumes binomial sampling of isolates and ignores between-hospital clustering and changes in blood-culturing practice, so true detection thresholds are probably larger (27, 28). Sixth, the results concern country-level annual aggregates of two ECDC systems and may not transfer to WHO GLASS or to national systems with different validation processes (43, 44).

Future work should test revision behaviour in systems with shorter publication lags, such as the quarterly and electronic health record-based surveillance now piloted in Europe (43, 44), incorporate between-hospital clustering into detectable-change calculations, and examine target detectability with the incidence-based indicators used for the 2030 targets.

In summary, first-release EARS-Net figures can be used as published. The main constraint on interpreting annual changes is sampling variation, with a median minimum detectable change of 4.6 pp, which surveillance reports could state explicitly.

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


# References

1. Murray CJL, Ikuta KS, Sharara F, Swetschinski L, Robles Aguilar G, Gray A, et al. Global burden of bacterial antimicrobial resistance in 2019: a systematic analysis. The Lancet. 2022;399(10325):629-655. doi:10.1016/s0140-6736(21)02724-0
2. Cassini A, Högberg LD, Plachouras D, Quattrocchi A, Hoxha A, Simonsen GS, et al. Attributable deaths and disability-adjusted life-years caused by infections with antibiotic-resistant bacteria in the EU and the European Economic Area in 2015: a population-level modelling analysis. The Lancet Infectious Diseases. 2019;19(1):56-66. doi:10.1016/s1473-3099(18)30605-4
3. Naghavi M, Vollset SE, Ikuta KS, Swetschinski LR, Gray AP, Wool EE, et al. Global burden of bacterial antimicrobial resistance 1990–2021: a systematic analysis with forecasts to 2050. The Lancet. 2024;404(10459):1199-1226. doi:10.1016/s0140-6736(24)01867-1
4. Simonsen GS. Antimicrobial resistance surveillance in Europe and beyond. Eurosurveillance. 2018;23(42). doi:10.2807/1560-7917.es.2018.23.42.1800560
5. European Centre for Disease Prevention and Control. Surveillance Atlas of Infectious Diseases. Stockholm: ECDC; 2026. Available from: https://atlas.ecdc.europa.eu/public/index.aspx [accessed 02 December 2026]
6. Goossens H, Ferech M, Vander Stichele R, Elseviers M. Outpatient antibiotic use in Europe and association with resistance: a cross-national database study. The Lancet. 2005;365(9459):579-587. doi:10.1016/s0140-6736(05)17907-0
7. Bell BG, Schellevis F, Stobberingh E, Goossens H, Pringle M. A systematic review and meta-analysis of the effects of antibiotic consumption on antibiotic resistance. BMC Infect Dis. 2014;14(1):13. doi:10.1186/1471-2334-14-13
8. Allel K, Day L, Hamilton A, Lin L, Furuya-Kanamori L, Moore CE, et al. Global antimicrobial-resistance drivers: an ecological country-level study at the human–animal interface. The Lancet Planetary Health. 2023;7(4):e291-e303. doi:10.1016/s2542-5196(23)00026-8
9. Giske CG, Högberg LD, Merk H, Leung V, Plachouras D. Antimicrobial consumption and resistance targets remain largely unmet 5 years before 2030, European Union, 2019 to 2025. Eurosurveillance. 2026;31(46). doi:10.2807/1560-7917.es.2026.31.46.2600974
10. Högberg LD, Vlahović-Palčevski V, Leung VH, . Mapping nationally adopted targets for antimicrobial consumption and stewardship indicators in the human health domain, 25 European Union/European Economic Area countries, 2025. Eurosurveillance. 2026;31(34). doi:10.2807/1560-7917.es.2026.31.34.2500976
11. Cooke E, Rendi-Wagner P. Rising antimicrobial resistance in Europe: EMA and ECDC outline urgent actions to achieve EU targets. The Lancet Regional Health - Europe. 2025;59:101539. doi:10.1016/j.lanepe.2025.101539
12. . Fighting Antimicrobial Resistance in EU and EEA countries. . 2023. doi:10.1787/fdb1629f-en
13. Kahlmeter G. EUCAST proposes to change the definition and usefulness of the susceptibility category ‘Intermediate’. Clinical Microbiology and Infection. 2017;23(12):894-895. doi:10.1016/j.cmi.2017.08.015
14. Aupaix A, Mzougui S, Soleimani R. Impact of susceptible, increased exposure, a new definition of the former intermediate susceptibility category, introduced by the European Committee for Antimicrobial Susceptibility Testing on antimicrobial susceptibility testing evaluation. Clinical Microbiology and Infection. 2024;30(12):1494-1496. doi:10.1016/j.cmi.2024.07.010
15. Brown D, Cantón R, Dubreuil L, Gatermann S, Giske C, MacGowan A, et al. Widespread implementation of EUCAST breakpoints for antibacterial susceptibility testing in Europe. Eurosurveillance. 2015;20(2). doi:10.2807/1560-7917.es2015.20.2.21008
16. Cusack T, Ashley E, Ling C, Rattanavong S, Roberts T, Turner P, et al. Impact of CLSI and EUCAST breakpoint discrepancies on reporting of antimicrobial susceptibility and AMR surveillance. Clinical Microbiology and Infection. 2019;25(7):910-911. doi:10.1016/j.cmi.2019.03.007
17. Croushore D, Stark T. A real-time data set for macroeconomists. Journal of Econometrics. 2001;105(1):111-130. doi:10.1016/s0304-4076(01)00072-0
18. Tang J, Rumack A, Wilder B, Rosenfeld R. Real-time forecasting of data revisions in epidemic surveillance streams. PLoS Comput Biol. 2025;21(11):e1013709. doi:10.1371/journal.pcbi.1013709
19. Niu Y, Brouwer AF, Martin ET, Coyle JR, Eisenberg MC. Characterizing spatiotemporal patterns of case reporting backfill: a case study of COVID-19 reporting in Michigan, 2020-2024. American Journal of Epidemiology. 2026;195(11):2793-2801. doi:10.1093/aje/kwag170
20. Wolffram D, Abbott S, an der Heiden M, Funk S, Günther F, Hailer D, et al. Collaborative nowcasting of COVID-19 hospitalization incidences in Germany. PLoS Comput Biol. 2023;19(8):e1011394. doi:10.1371/journal.pcbi.1011394
21. Bastos LS, Economou T, Gomes MFC, Villela DAM, Coelho FC, Cruz OG, et al. A modelling approach for correcting reporting delays in disease surveillance data. Statistics in Medicine. 2019;38(22):4363-4377. doi:10.1002/sim.8303
22. Günther F, Bender A, Katz K, Küchenhoff H, Höhle M. Nowcasting the COVID‐19 pandemic in Bavaria. Biometrical J. 2020;63(3):490-502. doi:10.1002/bimj.202000112
23. Colson AR, Megiddo I, Alvarez-Uria G, Gandra S, Bedford T, Morton A, et al. Quantifying uncertainty about future antimicrobial resistance: Comparing structured expert judgment and statistical forecasting methods. PLoS ONE. 2019;14(7):e0219190. doi:10.1371/journal.pone.0219190
24. Sergounioti A, Feretzakis G, Vrahatis A, Kalles D. Exact Forecasting and Event-Based Prediction in Annual EARS-Net Antimicrobial Resistance Series. Studies in Health Technology and Informatics. 2026. doi:10.3233/shti260945
25. Cravo Oliveira Hashiguchi T, Ait Ouakrim D, Padget M, Cassini A, Cecchini M. Resistance proportions for eight priority antibiotic-bacterium combinations in OECD, EU/EEA and G20 countries 2000 to 2030: a modelling study. Eurosurveillance. 2019;24(20). doi:10.2807/1560-7917.es.2019.24.20.1800445
26. Alvarez-Uria G, Gandra S, Mandal S, Laxminarayan R. Global forecast of antimicrobial resistance in invasive isolates of Escherichia coli and Klebsiella pneumoniae. International Journal of Infectious Diseases. 2018;68:50-53. doi:10.1016/j.ijid.2018.01.011
27. Gagliotti C, Högberg LD, Billström H, Eckmanns T, Giske CG, Heuer OE, et al. Staphylococcus aureus bloodstream infections: diverging trends of meticillin-resistant and meticillin-susceptible isolates, EU/EEA, 2005 to 2018. Eurosurveillance. 2021;26(46). doi:10.2807/1560-7917.es.2021.26.46.2002094
28. Karagiannidou S, Kopsidas I, Polemis M, Tryfinopoulou K, Zaoutis T. Antimicrobial susceptibility testing and reporting practices of public hospital microbiology laboratories in Greece, 2022: A national observational survey and call for action. Eurosurveillance. 2023;28(34). doi:10.2807/1560-7917.es.2023.28.34.2200766
29. Armitage P. Tests for Linear Trends in Proportions and Frequencies. Biometrics. 1955;11(3):375. doi:10.2307/3001775
30. Hyndman RJ, Khandakar Y. Automatic Time Series Forecasting: The
                    <b>forecast</b>
                    Package for
                    <i>R</i>. J. Stat. Soft.. 2008;27(3). doi:10.18637/jss.v027.i03
31. Bracher J, Ray EL, Gneiting T, Reich NG. Evaluating epidemic forecasts in an interval format. PLoS Comput Biol. 2021;17(2):e1008618. doi:10.1371/journal.pcbi.1008618
32. Gneiting T, Raftery AE. Strictly Proper Scoring Rules, Prediction, and Estimation. Journal of the American Statistical Association. 2007;102(477):359-378. doi:10.1198/016214506000001437
33. Bosse NI, Abbott S, Cori A, van Leeuwen E, Bracher J, Funk S. Scoring epidemiological forecasts on transformed scales. PLoS Comput Biol. 2023;19(8):e1011393. doi:10.1371/journal.pcbi.1011393
34. Field CA, Welsh AH. Bootstrapping Clustered Data. Journal of the Royal Statistical Society Series B: Statistical Methodology. 2007;69(3):369-390. doi:10.1111/j.1467-9868.2007.00593.x
35. Mellor J, Tang ML, Finch E, Christie R, Polhill O, Overton CE, et al. An application of nowcasting methods: Cases of norovirus during the winter 2023/2024 in England. PLoS Comput Biol. 2025;21(2):e1012849. doi:10.1371/journal.pcbi.1012849
36. Aldeyab MA, Lattyak WJ. Challenges in Forecasting Antimicrobial Resistance. Emerg. Infect. Dis.. 2023;29(7). doi:10.3201/eid2907.230489
37. Lopez VK, Cramer EY, Pagano R, Drake JM, O’Dea EB, Adee M, et al. Challenges of COVID-19 Case Forecasting in the US, 2020–2021. PLoS Comput Biol. 2024;20(5):e1011200. doi:10.1371/journal.pcbi.1011200
38. Reich NG, Brooks LC, Fox SJ, Kandula S, McGowan CJ, Moore E, et al. A collaborative multiyear, multimodel assessment of seasonal influenza forecasting in the United States. Proc. Natl. Acad. Sci. U.S.A.. 2019;116(8):3146-3154. doi:10.1073/pnas.1812594116
39. Cramer EY, Ray EL, Lopez VK, Bracher J, Brennen A, Castro Rivadeneira AJ, et al. Evaluation of individual and ensemble probabilistic forecasts of COVID-19 mortality in the United States. Proc. Natl. Acad. Sci. U.S.A.. 2022;119(15):e2113561119. doi:10.1073/pnas.2113561119
40. Mathis SM, Webber AE, León TM, Murray EL, Sun M, White LA, et al. Evaluation of FluSight influenza forecasting in the 2021–22 and 2022–23 seasons with a new target laboratory-confirmed influenza hospitalizations. Nat Commun. 2024;15(1):6289. doi:10.1038/s41467-024-50601-9
41. Rabbani SA, El-Tanani M, Matalka II, Sharma S, Saini M, Kumar R. From surveillance to intelligence: a scoping review of machine learning for antimicrobial resistance surveillance intelligence across One Health. Front. Public Health. 2026;14:1922265. doi:10.3389/fpubh.2026.1922265
42. , , . Antimicrobial consumption and resistance in bacteria from humans and food‐producing animals. EFS2. 2024;22(2). doi:10.2903/j.efsa.2024.8589
43. Sentís A, Dalby T, Κärki T, Orchard F, D'Ambrosio A, Van den Nest M, et al. First steps in establishing surveillance of bloodstream infections from electronic health record derived data, EU/EEA countries, March 2023 to March 2025. Eurosurveillance. 2026;31(25). doi:10.2807/1560-7917.es.2026.31.25.2500618
44. Peñalva G, Crespo-Robledo P, Molvik M, López-Navas A, Kacelnik O, Cisneros JM, et al. A step forward in antibiotic use and resistance monitoring: a quarterly surveillance system pilot in 11 European Union/European Economic Area countries, September 2017 to May 2020. Eurosurveillance. 2022;27(46). doi:10.2807/1560-7917.es.2022.27.46.2200082

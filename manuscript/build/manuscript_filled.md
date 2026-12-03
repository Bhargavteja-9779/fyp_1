# How stable are published antimicrobial resistance surveillance estimates? An analysis of archived EARS-Net releases for data years 2014–2024

Running title: Stability of published AMR surveillance estimates

Keywords: antimicrobial resistance; public health surveillance; data quality; data revision; EARS-Net; minimum detectable change; Europe



# Abstract

**Background:** Country-level percentages of resistant invasive bacterial isolates published each year by the European Antimicrobial Resistance Surveillance Network (EARS-Net) are used as soon as they appear, but whether they change in later releases has not been measured.

**Methods:** We compared every first-release estimate for data years 2014–2024 with the latest (2025) release archived by the European Centre for Disease Prevention and Control, using a self-registered protocol. Analyses added after the primary results (labelled post hoc) examined where changes occurred, trend and map assessments, forecast evaluation and sampling variation.

**Results:** Of 9,392 first-release estimates, 498 (5.3%) were later withdrawn, mostly after a raised publication threshold, discontinued groups or a change of published measure. Of the 8,894 retained estimates, 89.6% were unchanged and 1.6% (95% CI 1.1 to 2.2%) changed by more than 1 percentage point (pp); counting every withdrawal as a change gives 6.9%. With equal time since first release (two later releases), 1.7% of estimates for data years 2014–2020 and 0.3% for 2021–2023 changed by more than 1 pp. Post hoc, most large changes came from two *Pseudomonas aeruginosa* indicators: a downward revision of piperacillin–tazobactam resistance at the 2019 release and an apparent redefinition of the combined-resistance indicator at the 2021 release; without them, 0.6% of estimates changed by more than 1 pp. Trend classes changed in 0.6% (95% CI 0.3 to 1.0%) of assessments and map classes in 0.5% (95% CI 0.3 to 0.8%) of estimates. Revised rather than first-release data altered one-year-ahead forecast error by at most 0.03 pp in revision-exposed years. The median minimum detectable year-on-year change was 5.4 pp.

**Conclusions:** Published EARS-Net estimates were stable for most indicators, especially recent ones; revisions were concentrated in two indicators and two releases. Users should check revision histories for these indicators and consider sampling uncertainty when reading annual changes.

# 1 Introduction

Antimicrobial resistance (AMR) is a leading cause of death from bacterial infection worldwide (1, 2), with a substantial burden in the European Union and European Economic Area (EU/EEA) (3). The European Antimicrobial Resistance Surveillance Network (EARS-Net), coordinated by the European Centre for Disease Prevention and Control (ECDC), publishes each year the percentage of resistant invasive isolates per country, pathogen and antimicrobial group (4, 5). These figures are used in national action plans, cross-country comparisons, analyses by age and sex (6), projections (7) and ecological analyses of antimicrobial use and resistance (8), a relationship also examined in systematic reviews and global ecological studies (9, 10). They also accompany monitoring of nationally adopted consumption and stewardship targets (11) and of the EU 2030 targets, which are themselves expressed as incidence of resistant bloodstream infections (12, 13).

Published surveillance figures can change: data may be submitted late or corrected, laboratory participation may change, and interpretive criteria may change, as when the European Committee on Antimicrobial Susceptibility Testing (EUCAST) redefined the intermediate category as "susceptible, increased exposure" in 2019 (14, 15). Adoption of breakpoint standards has changed over time (16, 17), and testing practices differ between laboratories (18). In other surveillance streams, first-reported values are routinely revised (19, 20), and in economic statistics analysts track data "vintages" because forecasts evaluated on revised data can appear more accurate than they were when made (21). AMR forecasting studies using European (22–24) and global (25) data have been evaluated retrospectively on a single data series, and EARS-Net trend analyses have addressed changing coverage by restricting to consistently reporting laboratories (26). To our knowledge, no study has quantified how EARS-Net estimates change between releases (searches in Supplementary Table S2).

Annual country-level percentages are also estimated from a finite number of isolates, so part of their year-to-year movement is sampling variation. Methods for confidence intervals around AMR surveillance proportions have been compared (27), but detectable changes are not reported alongside EARS-Net figures.

We assembled every archived annual EARS-Net release and tested two pre-specified hypotheses: that first-release percentages are revised by more than 1 percentage point in at least 10% of estimates and that revisions change at least 10% of trend classifications (H1); and that evaluating forecasts on revised rather than first-release data changes measured accuracy or model ranking (H2). We report how large changes are (Section 3.1; design in Figure 1), where and when they occur (Section 3.2), whether trend, map and ranking assessments based on first-release data agree with later data (Section 3.3), whether data version matters for forecast evaluation (Section 3.4), and how large a year-on-year change each estimate could detect (Section 3.5).

# 2 Materials and methods

## 2.1 Design and protocol

This retrospective analysis of aggregated, routinely collected surveillance data follows the RECORD extension of STROBE (Supplementary File S1). The protocol, specifying hypotheses, outcomes, thresholds, models, data splits and sensitivity analyses, was committed to a version-controlled repository before any outcome was computed; it was not deposited in an independent registry. Analyses were added later in four steps and are labelled post hoc in the text: an amendment registered after the primary results (decision-level stability, a consistency check in a second ECDC stream and sampling variation) and three sets of analyses added after AI-simulated internal reviews. These internal reviews were generated by an AI assistant (see Generative AI statement); the manuscript has not undergone external peer review. Code writing, analysis, literature and reference retrieval and drafting were also AI-assisted. The 10% threshold in H1 was set by the authors without an external benchmark. Supplementary Table S1 lists every deviation and added analysis with commit identifiers.

## 2.2 Data

EARS-Net collects antimicrobial susceptibility test results for invasive isolates (blood and cerebrospinal fluid) of eight bacterial species from national surveillance networks (4). Participating laboratories and the share of each country's hospitals and population they cover differ between countries and change over time, which is why trend analyses sometimes restrict to consistently reporting laboratories (26). ECDC publishes country-level annual aggregates in its Surveillance Atlas, where the dataset accompanying each annual report is kept as an archived dataset containing all data years published at that time (5). On 1 December 2026 we retrieved through the Atlas web service the numbers of tested and resistant isolates and the percentage resistant (%R) for every country, pathogen–antimicrobial group and data year in each archived release; a release is labelled by its latest data year and was published the following year (Supplementary Table S8). Where a year had two archived versions (2015, 2017, 2018, 2021) we used the last (first in sensitivity analysis SA1); the 2021 versions were identical, the 2017 versions differed by two cells, the 2018 versions by 382 cells of one discontinued group and the 2015 versions by 39 cells. We could not independently verify that archived datasets are unchanged since publication. For a consistency check in a second system we retrieved the same quantities for human *Salmonella* and *Campylobacter* isolates from ECDC's food- and waterborne AMR stream (FWD-AMR). The pre-specified sensitivity analyses and this check serve as internal validation of the main estimates; no external dataset of revisions exists for validation.

## 2.3 Definitions

A *cell* (or estimate) is one country, pathogen–antimicrobial group (indicator) and data year. Its *first-release* value for data year *t* comes from release *t*; its *latest* value from the 2025 release. A *revision* Δ is latest minus first-release %R in percentage points (pp); values within 10⁻⁶ pp are treated as unchanged. A cell is *withdrawn* if it has a first-release %R but none in the latest release; withdrawal causes were assigned in the order: group discontinued, change of published measure, first-release isolates below the later threshold of 20, other. The pre-specified margin for a negligible revision was 1 pp. The primary analysis included data years 2014–2024 and cells with at least 10 tested isolates in the first release (the publication threshold until the 2020 release; from the 2021 release it was 20 isolates, applied to all years).

## 2.4 Size and location of revisions

Outcomes were the distribution of |Δ|, the proportion of cells revised by more than 1, 2 (SA4) and 5 pp, the mean Δ, and withdrawn cells. Added after the primary results or review, we report proportions by pathogen–antimicrobial group and period of data year (2014–2020, 2021–2024), country, region (United Nations geoscheme), release transition and release at which the largest change occurred; the proportion revised by more than 1 pp after the same number of later releases (one to six), so that data years are compared with equal exposure to revision; changes at each release step for the two indicators that dominated; the number of distinct revision episodes (country × pathogen × release); whether the number of tested isolates changed; the country concentration of any change; withdrawal causes; alternative margins (0.25 and 0.5 pp, 10% of the first-release value, one binomial standard error, isolate-weighted); and a worst-case bound counting every withdrawn cell as revised. Pre-specified sensitivity analyses were: last versus first archived version (SA1), data years 2000–2013 (SA2), cells with fewer than 10 isolates (SA3, identical because none were published), the 2 pp margin (SA4), five-year trend windows (SA5), excluding countries with more than 50% change in tested isolates between consecutive years (SA6) and eight headline indicators (SA7). The pre-specified mixed model for correlates of revision proved unstable across specifications and is reported in Supplementary Table S3.

## 2.5 Trend, map and ranking assessments

For each release *v* from 2017 to 2024 and each country and indicator, we classified the trend over data years *v*−3 to *v* as increasing, decreasing or none with the Cochran–Armitage test (two-sided α = 0.05) (28), once with first-release data (release *v*) and once with the latest release; windows required at least 10 isolates per year. This emulates a generic assessment and does not reproduce ECDC's own trend analyses. We report the proportion of assessments that changed class (overall and among assessments with a trend in either version) and Cohen's kappa; added in the amendment, changes in ECDC map class (<1, 1–<5, 5–<10, 10–<25, 25–<50, ≥50%), Spearman correlations of country percentages, and changes in the five countries with the highest percentage.

## 2.6 Forecasting with first-release and revised data

Each series' %R was forecast one year ahead with seven models (persistence, three-year mean, logit-linear trend, damped exponential smoothing, ARIMA (29), an empirical-Bayes shrunk trend, and gradient boosting), trained and scored either on first-release data (training on release *t*, scoring against the first release of *t*+1; R1) or on revised data (training on the latest release truncated at *t*, scoring against its value of *t*+1; R2). Hyperparameters were tuned on targets 2016–2020; a locked test period (targets 2021–2023) and an external period (2024–2025) were evaluated once each (2 logged accesses). Accuracy was measured by MAE, with interval coverage and the weighted interval score as secondary measures (30–32). Details, deviations and full results are in Supplementary Tables S1 and S6 and Supplementary Figure S1. Because recent targets have had little time to be revised, we also compared R1 and R2 on the 2016–2020 targets, which were exposed to the 2019 and 2021 releases. R2−R1 differences in mean absolute error (MAE) were Holm-adjusted within period; after review we added a ±0.1 pp equivalence margin and paired comparisons of each model with persistence, Holm-adjusted across 12 comparisons.

## 2.7 Sampling variation

Added in the amendment, we computed, for consecutive data years in the latest release with at least 10 isolates in both years, the binomial z-statistic of the change; the reciprocal of its variance estimates the share of variance of standardised change attributable to binomial sampling, and the ratio of mean binomial variance to mean squared change gives the corresponding share on the percentage-point scale. For the most recent data year we computed the minimum change detectable with 80% power at α = 0.05 with the two-proportion formula (equal isolates in both years), under binomial sampling and with variance inflated by the median Pearson dispersion of series around their linear trends (2.1). Neither accounts for clustering of isolates within hospitals (27). The minimum detectable change is a design quantity describing the power of each estimate, not a test of whether a given change is real; the variance share depends on scale and is not identifiable once overdispersion is allowed for, so it is reported as a range.

## 2.8 Statistical analysis

Confidence intervals (95%) came from resampling countries with replacement (2,000 replicates) (33); bootstrap p-values were twice the smaller tail proportion. With about 30 clusters, intervals near zero are approximate. Analyses used Python 3.13 (pandas, statsmodels, scikit-learn, LightGBM).

## 2.9 Ethics

The study used publicly available, aggregated country-level data that cannot identify individuals.

# 3 Results

## 3.1 How large are changes between releases?

Of 9,392 first-release cells from 30 countries and 31 groups (Figure 1, Table 1), 498 (5.3%) were withdrawn: 113 belonged to discontinued groups, 210 were *Streptococcus pneumoniae* penicillin cells, for which the latest release publishes the percentage of non-wild-type isolates instead of %R, 166 had 10–19 isolates and fell below the later threshold, and 9 had other causes (Supplementary File S2). Of the 8,894 retained cells, 89.6% were unchanged; 1.6% (95% CI 1.1 to 2.2%) were revised by more than 1 pp, 0.9% (95% CI 0.5 to 1.2%) by more than 2 pp and 0.17% (95% CI 0.04 to 0.33%) by more than 5 pp, with a mean revision of -0.022 pp (95% CI -0.038 to -0.007 pp) (Table 2, Figure 2A). Other margins gave 2.8% above 0.5 pp, 1.7% above 10% of the first-release value and 1.2% above one binomial standard error. Counting every withdrawal as a change gave 6.9%, or 1.7% excluding withdrawals explained by the threshold, discontinued groups and the measure change. Pooled proportions mix data years with different exposure to revision; after the same number of later releases, the proportion revised by more than 1 pp was 0.8% (95% CI 0.3 to 1.3%) after one release, 1.3% (95% CI 0.7 to 2.0%) after two and 1.8% (95% CI 1.1 to 2.4%) after four (Supplementary Table S9), and after two releases it was 1.7% for data years 2014–2020 and 0.3% for 2021–2023. Small changes were concentrated: DE, ES, NL, IT accounted for 65% of all changed cells, and 95.7% of cells in the other countries were unchanged. Data years 2000–2013 were revised more often (3.3% (95% CI 2.4 to 4.1%), SA2), and other sensitivity analyses gave similar results (Table 2). Across all cells, H1 was not supported.

## 3.2 Where and when do changes occur?

Post hoc breakdowns showed that revisions were concentrated (Table 3, Figure 2B–C). For data years 2014–2020, 26% (95% CI 16 to 37%) of *Pseudomonas aeruginosa* combined-resistance cells (n = 188) and 24% (95% CI 14 to 35%) of piperacillin–tazobactam cells (n = 194) were revised by more than 1 pp; no other group exceeded 4%, and without these two indicators 0.6% of retained cells changed by more than 1 pp and 91.9% were unchanged. The two indicators changed at different releases and in different ways. At the 2019 release, 47 of 142 piperacillin–tazobactam cells changed by more than 1 pp, 46 of them downward (mean -3.2 pp), while the number of tested isolates changed in 57 cells. At the 2021 release, %R changed in 167 of 190 combined-resistance cells and the number of tested isolates changed in 168, never upward (median -6.4%), compared with 2.3% of *Escherichia coli* cells at the same release; this pattern suggests a change in how the combined indicator was defined rather than correction of data. Of 146 large revisions overall, 56 occurred at the 2019 release and 57 at the 2021 release (77%; Supplementary Tables S4 and S7, where transition counts include every release step at which a cell moved, so totals can exceed the number of cells), forming 63 country–pathogen–release episodes in 26 countries. By region, the proportion revised ranged from 0.5% (Northern Europe) to 2.6% (Southern Europe). For the three indicators used in EU targets, 2 of 86 estimates for the 2019 baseline year changed by more than 1 pp. Because these breakdowns were not pre-specified and the two indicators were identified from the data, the concentration should be regarded as descriptive and hypothesis-generating.

## 3.3 Do trend, map and ranking assessments based on first-release data agree with later data?

Of 6,578 trend assessments, 0.6% (95% CI 0.3 to 1.0%) changed class (kappa 0.987 (95% CI 0.980 to 0.994); Supplementary Figure S2); among the 2,101 assessments with a trend in either version, 2.0% (95% CI 1.0 to 3.0%) changed. Map classes changed for 0.5% (95% CI 0.3 to 0.8%) of cells; country rankings within each indicator and year correlated at least 0.96 between versions, and the five highest-ranked countries changed in 1.6% of 319 indicator–years (Table 4).

## 3.4 Does data version matter for forecast evaluation?

For targets 2016–2020, which were exposed to the 2019 and 2021 releases, using revised instead of first-release data changed the mean absolute error (MAE) of the seven models by at most 0.03 pp (95% intervals -0.06 to 0.03 pp; for *P. aeruginosa* series -0.13 to 0.41 pp). On the locked test and external periods, which had little time to be revised, changes were at most 0.013 pp, within a ±0.1 pp margin chosen after the results as about 3% of the persistence MAE (3.04 pp (95% CI 2.42 to 3.68)) (Figure 3B; Supplementary Table S6). H2 was not supported. Separately, no model was significantly more accurate than persistence, and 8 of 12 model–period comparisons were significantly less accurate after Holm adjustment.

## 3.5 How large an annual change can be detected?

The median minimum detectable year-on-year change for data year 2025 was 5.4 pp (interquartile range 2.6 to 10.8) under binomial sampling and 8.3 pp with overdispersion, from 1.7 pp in the quartile of cells with most isolates to 18.4 pp in the quartile with fewest (Figure 3A; Supplementary Table S5). Under binomial sampling, between about a third and a half of the variance of year-on-year change was attributable to sampling (36% (95% CI 29 to 45%) on the standardised scale, 50% (95% CI 42 to 57%) on the percentage-point scale), and 16.3% (95% CI 13.6 to 19.1%) of changes were significant at the 5% level (Table 4).

# 4 Discussion

Published EARS-Net country-level resistance percentages were mostly stable: nine in ten retained estimates never changed, changes rarely altered trend classes, map classes or country rankings, and recent data years were less often revised than older ones even with equal time since publication. Stability was not uniform. Two *P. aeruginosa* indicators accounted for most large revisions in data years 2014–2020, through a downward revision of piperacillin–tazobactam resistance at the 2019 release and what appears to be a redefinition of the combined-resistance indicator at the 2021 release. About one in twenty first-release estimates was later withdrawn, mostly for administrative or definitional reasons; the change of the published *S. pneumoniae* penicillin measure means that series is no longer available as %R.

These findings point to occasional recalculation of historical series at specific releases rather than continuous correction. The mechanisms cannot be identified from country-level aggregates; changes in interpretive criteria (14, 15), resubmission of historical data and redefinition of composite indicators are all possible, and ECDC documentation of each release would settle them. Such episodic revisions differ from the continuous backfill typical of weekly infectious-disease reporting (19, 20), for which dedicated nowcasting methods exist (34–37).

Using revised rather than first-release data hardly changed measured forecast accuracy, even for targets exposed to the revision events, which is expected when revisions are this rare; this part of the study therefore mainly shows that EARS-Net-based forecast evaluations are not distorted by data version. Consistent with Jeffrey and colleagues (24), no model was more accurate than persistence one year ahead, and several common time-series models were less accurate. Collaborative forecasting efforts for other infections routinely evaluate models against a naive baseline (38–40), and AMR forecasting studies could adopt the same practice. These conclusions are limited to one-year horizons, modest series lengths, unequal tuning budgets and a test period including the COVID-19 pandemic years.

Sampling variation is a separate consideration when reading annual changes. With median minimum detectable changes of about 5 pp, more with overdispersion and in small countries, an annual change of one or two points in many country estimates has low power to be distinguished from chance; this describes the precision of each estimate rather than whether any particular change is real, and multi-year trends can reveal changes that single-year comparisons miss. Binomial intervals understate this uncertainty because isolates are clustered (27).

Practical steps follow. Analysts should use the latest release and, for the two *P. aeruginosa* indicators, data years before 2021 and series affected by the publication threshold, compare against earlier releases; the withdrawn-cell list and code provided here make that check routine. Reports could flag annual changes smaller than an estimate's minimum detectable change (Supplementary Table S5) as uncertain, state which historical series were recalculated or redefined in each release, and show uncertainty intervals that allow for overdispersion.

The study has limitations. Only published releases were available, so corrections before first publication are invisible, and archive integrity could not be verified independently. Cells below the publication thresholds were unavailable. Mechanisms could not be identified from aggregates, and ECDC release documentation was not consulted. The food- and waterborne stream offered only a consistency check: its archive had three releases, 35 of 735 first-release cells were withdrawn, and all 10 large revisions of historical cells concerned one *Salmonella* indicator. The concentration in *P. aeruginosa* was identified in analyses added after the primary results. Trend assessments emulate a generic procedure and ignore overdispersion. Novelty is claimed on the basis of database searches; grey literature such as ECDC methodological notes was not systematically searched. The protocol was self-registered, several analyses were added later, the manuscript has not been externally peer reviewed, and results may not transfer to WHO GLASS, where reporting completeness and quality vary (41), or to national systems.

Future work could test revision behaviour in quarterly and electronic health record-based surveillance now being piloted in Europe (42, 43), incorporate clustering into detectable-change calculations, and link recalculations to documented methodological changes.

Overall, published EARS-Net estimates were stable for most indicators and recent releases; revisions were concentrated in two *P. aeruginosa* indicators and two releases, and annual changes should be read with each estimate's sampling precision in mind (median minimum detectable change 5.4 pp).

# Data availability statement

The original data are publicly available from the ECDC Surveillance Atlas of Infectious Diseases (https://atlas.ecdc.europa.eu). Code that downloads every archived release, runs all analyses and regenerates all tables, figures and numbers in this article, together with the protocol and its history, is available at [REPOSITORY DOI TO BE INSERTED BY THE AUTHORS BEFORE SUBMISSION]. Supplementary File S2 lists withdrawn cells by identifier and cause.

# Ethics statement

Ethical approval was not required for the study involving humans in accordance with the local legislation and institutional requirements, because the study used only publicly available, aggregated surveillance data that cannot identify individuals. [Authors to confirm with their institution.]

# Author contributions

[CRediT statement to be completed by the authors before submission.]

# Funding

[Funding statement to be completed by the authors before submission.]

# Conflict of interest

[Conflict-of-interest statement to be completed by the authors before submission.]

# Generative AI statement

The authors declare that generative AI was used in the creation of this manuscript. Claude (Anthropic; model and version to be stated by the authors) was used to: write and run the analysis code; retrieve, extract and check literature and references; select the target journal; score the study against published papers; simulate internal editorial, statistical, methodological, reproducibility and integrity reviews of drafts and verify revisions against them; and draft the text. These internal reviews were AI-generated and are not journal peer review. All numbers in the manuscript are filled automatically from stored results files and checked by a script; references were checked against their DOI records. [Authors to confirm after their own review:] The authors reviewed and take responsibility for the full content.

# Acknowledgments

We thank the national surveillance networks and laboratories participating in EARS-Net and the food- and waterborne disease AMR surveillance, and ECDC for maintaining public archives of each release. Use of generative AI is described in the Generative AI statement.

# Figure legends

**Figure 1.** Study design. Archived annual releases from the ECDC Surveillance Atlas are converted to cells (country × pathogen–antimicrobial group × data year) and first-release values are compared with the latest release for revision size and location, withdrawn cells, trend, map-class and ranking assessments, forecast evaluation with first-release and revised data, replication in the food- and waterborne stream, and sampling variation. Only the forecasting analysis uses locked test (2021–2023) and external (2024–2025) periods.

**Figure 2.** Revisions of EARS-Net resistance percentages between first and latest release, data years 2014–2024 (n = 8,894 retained cells). (A) Distribution of revisions in percentage points (count axis log-scaled; grey band ±1 percentage point). (B) Percentage of cells revised by more than 1 percentage point by pathogen, with Wilson 95% intervals; indicator-level results are in Table 3. (C) Percentage of cells revised by more than 1 percentage point by data year; recent years have had less time to be revised.

**Figure 3.** (A) Median minimum detectable year-on-year change in resistance percentage (binomial sampling, 80% power, two-sided α = 0.05, equal isolates in both years) by quartile of tested isolates per cell, data year 2025 (n = 855 cells); values with overdispersion are larger (text and Supplementary Table S5). (B) Paired difference in mean absolute error between forecasts using revised (R2) and first-release (R1) data, by model, for the locked test and external periods; bars are 95% intervals from resampling countries; dashed lines mark the ±0.1 percentage-point equivalence margin added after review. Persistence mean absolute error on the test period was 3.04 pp (95% CI 2.42 to 3.68); sampling of the target year alone implies about 1.35 pp.

**Supplementary Figure S1.** Mean absolute error of one-year-ahead forecasts by model, first-release (R1) and revised (R2) data, locked test and external periods; unpaired 95% intervals.

**Supplementary Figure S2.** Agreement between trend classifications from first-release and latest data (Cochran–Armitage test over four data years; releases 2017–2024; n = 6,578 assessments, of which 2,101 show a trend in either version); counts with log-scaled shading.


# References

1. Murray CJL, Ikuta KS, Sharara F, Swetschinski L, Robles Aguilar G, Gray A, et al. Global burden of bacterial antimicrobial resistance in 2019: a systematic analysis. The Lancet. 2022;399(10325):629-655. doi:10.1016/s0140-6736(21)02724-0
2. Naghavi M, Vollset SE, Ikuta KS, Swetschinski LR, Gray AP, Wool EE, et al. Global burden of bacterial antimicrobial resistance 1990–2021: a systematic analysis with forecasts to 2050. The Lancet. 2024;404(10459):1199-1226. doi:10.1016/s0140-6736(24)01867-1
3. Cassini A, Högberg LD, Plachouras D, Quattrocchi A, Hoxha A, Simonsen GS, et al. Attributable deaths and disability-adjusted life-years caused by infections with antibiotic-resistant bacteria in the EU and the European Economic Area in 2015: a population-level modelling analysis. The Lancet Infectious Diseases. 2019;19(1):56-66. doi:10.1016/s1473-3099(18)30605-4
4. Simonsen GS. Antimicrobial resistance surveillance in Europe and beyond. Eurosurveillance. 2018;23(42). doi:10.2807/1560-7917.es.2018.23.42.1800560
5. European Centre for Disease Prevention and Control. Surveillance Atlas of Infectious Diseases. Stockholm: ECDC; 2026. Available from: https://atlas.ecdc.europa.eu/public/index.aspx [accessed 02 December 2026]
6. Waterlow NR, Cooper BS, Robotham JV, Knight GM. Antimicrobial resistance prevalence in bloodstream infection in 29 European countries by age and sex: An observational study. PLoS Med. 2024;21(3):e1004301. doi:10.1371/journal.pmed.1004301
7. Waterlow NR, Chandler CIR, Cooper BS, Moore CE, Robotham JV, Sartorius B, et al. Combining demographic shifts with age-based resistance prevalence to estimate future antimicrobial resistance burden in Europe and implications for targets: A modelling study. PLoS Med. 2025;22(11):e1004579. doi:10.1371/journal.pmed.1004579
8. Goossens H, Ferech M, Vander Stichele R, Elseviers M. Outpatient antibiotic use in Europe and association with resistance: a cross-national database study. The Lancet. 2005;365(9459):579-587. doi:10.1016/s0140-6736(05)17907-0
9. Bell BG, Schellevis F, Stobberingh E, Goossens H, Pringle M. A systematic review and meta-analysis of the effects of antibiotic consumption on antibiotic resistance. BMC Infect Dis. 2014;14(1):13. doi:10.1186/1471-2334-14-13
10. Allel K, Day L, Hamilton A, Lin L, Furuya-Kanamori L, Moore CE, et al. Global antimicrobial-resistance drivers: an ecological country-level study at the human–animal interface. The Lancet Planetary Health. 2023;7(4):e291-e303. doi:10.1016/s2542-5196(23)00026-8
11. Högberg LD, Vlahović-Palčevski V, Leung VH, ESAC-Net study group. Mapping nationally adopted targets for antimicrobial consumption and stewardship indicators in the human health domain, 25 European Union/European Economic Area countries, 2025. Eurosurveillance. 2026;31(34). doi:10.2807/1560-7917.es.2026.31.34.2500976
12. Giske CG, Högberg LD, Merk H, Leung V, Plachouras D. Antimicrobial consumption and resistance targets remain largely unmet 5 years before 2030, European Union, 2019 to 2025. Eurosurveillance. 2026;31(46). doi:10.2807/1560-7917.es.2026.31.46.2600974
13. Cooke E, Rendi-Wagner P. Rising antimicrobial resistance in Europe: EMA and ECDC outline urgent actions to achieve EU targets. The Lancet Regional Health - Europe. 2025;59:101539. doi:10.1016/j.lanepe.2025.101539
14. Kahlmeter G. EUCAST proposes to change the definition and usefulness of the susceptibility category ‘Intermediate’. Clinical Microbiology and Infection. 2017;23(12):894-895. doi:10.1016/j.cmi.2017.08.015
15. Aupaix A, Mzougui S, Soleimani R. Impact of susceptible, increased exposure, a new definition of the former intermediate susceptibility category, introduced by the European Committee for Antimicrobial Susceptibility Testing on antimicrobial susceptibility testing evaluation. Clinical Microbiology and Infection. 2024;30(12):1494-1496. doi:10.1016/j.cmi.2024.07.010
16. Brown D, Cantón R, Dubreuil L, Gatermann S, Giske C, MacGowan A, et al. Widespread implementation of EUCAST breakpoints for antibacterial susceptibility testing in Europe. Eurosurveillance. 2015;20(2). doi:10.2807/1560-7917.es2015.20.2.21008
17. Cusack T, Ashley E, Ling C, Rattanavong S, Roberts T, Turner P, et al. Impact of CLSI and EUCAST breakpoint discrepancies on reporting of antimicrobial susceptibility and AMR surveillance. Clinical Microbiology and Infection. 2019;25(7):910-911. doi:10.1016/j.cmi.2019.03.007
18. Karagiannidou S, Kopsidas I, Polemis M, Tryfinopoulou K, Zaoutis T. Antimicrobial susceptibility testing and reporting practices of public hospital microbiology laboratories in Greece, 2022: A national observational survey and call for action. Eurosurveillance. 2023;28(34). doi:10.2807/1560-7917.es.2023.28.34.2200766
19. Tang J, Rumack A, Wilder B, Rosenfeld R. Real-time forecasting of data revisions in epidemic surveillance streams. PLoS Comput Biol. 2025;21(11):e1013709. doi:10.1371/journal.pcbi.1013709
20. Niu Y, Brouwer AF, Martin ET, Coyle JR, Eisenberg MC. Characterizing spatiotemporal patterns of case reporting backfill: a case study of COVID-19 reporting in Michigan, 2020-2024. American Journal of Epidemiology. 2026;195(11):2793-2801. doi:10.1093/aje/kwag170
21. Croushore D, Stark T. A real-time data set for macroeconomists. Journal of Econometrics. 2001;105(1):111-130. doi:10.1016/s0304-4076(01)00072-0
22. Colson AR, Megiddo I, Alvarez-Uria G, Gandra S, Bedford T, Morton A, et al. Quantifying uncertainty about future antimicrobial resistance: Comparing structured expert judgment and statistical forecasting methods. PLoS ONE. 2019;14(7):e0219190. doi:10.1371/journal.pone.0219190
23. Sergounioti A, Feretzakis G, Vrahatis A, Kalles D. Exact Forecasting and Event-Based Prediction in Annual EARS-Net Antimicrobial Resistance Series. Studies in Health Technology and Informatics. 2026. doi:10.3233/shti260945
24. Jeffrey B, Aanensen DM, Croucher NJ, Bhatt S. Predicting the future distribution of antibiotic resistance using time series forecasting and geospatial modelling. Wellcome Open Res. 2020;5:194. doi:10.12688/wellcomeopenres.16153.1
25. Alvarez-Uria G, Gandra S, Mandal S, Laxminarayan R. Global forecast of antimicrobial resistance in invasive isolates of Escherichia coli and Klebsiella pneumoniae. International Journal of Infectious Diseases. 2018;68:50-53. doi:10.1016/j.ijid.2018.01.011
26. Gagliotti C, Högberg LD, Billström H, Eckmanns T, Giske CG, Heuer OE, et al. Staphylococcus aureus bloodstream infections: diverging trends of meticillin-resistant and meticillin-susceptible isolates, EU/EEA, 2005 to 2018. Eurosurveillance. 2021;26(46). doi:10.2807/1560-7917.es.2021.26.46.2002094
27. Kalanxhi E, Osena G, Kapoor G, Klein E. Confidence interval methods for antimicrobial resistance surveillance data. Antimicrob Resist Infect Control. 2021;10(1):91. doi:10.1186/s13756-021-00960-5
28. Armitage P. Tests for Linear Trends in Proportions and Frequencies. Biometrics. 1955;11(3):375. doi:10.2307/3001775
29. Hyndman RJ, Khandakar Y. Automatic Time Series Forecasting: The forecast Package for R. J. Stat. Soft. 2008;27(3). doi:10.18637/jss.v027.i03
30. Gneiting T, Raftery AE. Strictly Proper Scoring Rules, Prediction, and Estimation. Journal of the American Statistical Association. 2007;102(477):359-378. doi:10.1198/016214506000001437
31. Bracher J, Ray EL, Gneiting T, Reich NG. Evaluating epidemic forecasts in an interval format. PLoS Comput Biol. 2021;17(2):e1008618. doi:10.1371/journal.pcbi.1008618
32. Bosse NI, Abbott S, Cori A, van Leeuwen E, Bracher J, Funk S. Scoring epidemiological forecasts on transformed scales. PLoS Comput Biol. 2023;19(8):e1011393. doi:10.1371/journal.pcbi.1011393
33. Field CA, Welsh AH. Bootstrapping Clustered Data. Journal of the Royal Statistical Society Series B: Statistical Methodology. 2007;69(3):369-390. doi:10.1111/j.1467-9868.2007.00593.x
34. Wolffram D, Abbott S, an der Heiden M, Funk S, Günther F, Hailer D, et al. Collaborative nowcasting of COVID-19 hospitalization incidences in Germany. PLoS Comput Biol. 2023;19(8):e1011394. doi:10.1371/journal.pcbi.1011394
35. Mellor J, Tang ML, Finch E, Christie R, Polhill O, Overton CE, et al. An application of nowcasting methods: Cases of norovirus during the winter 2023/2024 in England. PLoS Comput Biol. 2025;21(2):e1012849. doi:10.1371/journal.pcbi.1012849
36. Bastos LS, Economou T, Gomes MFC, Villela DAM, Coelho FC, Cruz OG, et al. A modelling approach for correcting reporting delays in disease surveillance data. Statistics in Medicine. 2019;38(22):4363-4377. doi:10.1002/sim.8303
37. Günther F, Bender A, Katz K, Küchenhoff H, Höhle M. Nowcasting the COVID‐19 pandemic in Bavaria. Biometrical J. 2020;63(3):490-502. doi:10.1002/bimj.202000112
38. Reich NG, Brooks LC, Fox SJ, Kandula S, McGowan CJ, Moore E, et al. A collaborative multiyear, multimodel assessment of seasonal influenza forecasting in the United States. Proc. Natl. Acad. Sci. U.S.A. 2019;116(8):3146-3154. doi:10.1073/pnas.1812594116
39. Cramer EY, Ray EL, Lopez VK, Bracher J, Brennen A, Castro Rivadeneira AJ, et al. Evaluation of individual and ensemble probabilistic forecasts of COVID-19 mortality in the United States. Proc. Natl. Acad. Sci. U.S.A. 2022;119(15):e2113561119. doi:10.1073/pnas.2113561119
40. Mathis SM, Webber AE, León TM, Murray EL, Sun M, White LA, et al. Evaluation of FluSight influenza forecasting in the 2021–22 and 2022–23 seasons with a new target laboratory-confirmed influenza hospitalizations. Nat Commun. 2024;15(1):6289. doi:10.1038/s41467-024-50601-9
41. Sarhan M, Koya SF, Tayler E, Amer H, Allegranzi B, Hutin Y. Implementation of GLASS-AMR: An assessment in WHO’s Eastern Mediterranean Region. Mass Gathering Medicine. 2025;4:100046. doi:10.1016/j.mgmed.2025.100046
42. Peñalva G, Crespo-Robledo P, Molvik M, López-Navas A, Kacelnik O, Cisneros JM, et al. A step forward in antibiotic use and resistance monitoring: a quarterly surveillance system pilot in 11 European Union/European Economic Area countries, September 2017 to May 2020. Eurosurveillance. 2022;27(46). doi:10.2807/1560-7917.es.2022.27.46.2200082
43. Sentís A, Dalby T, Κärki T, Orchard F, D'Ambrosio A, Van den Nest M, et al. First steps in establishing surveillance of bloodstream infections from electronic health record derived data, EU/EEA countries, March 2023 to March 2025. Eurosurveillance. 2026;31(25). doi:10.2807/1560-7917.es.2026.31.25.2500618

# Tables

**Table 1.** First-release cells by data year (at least 10 tested isolates). Withdrawn cells are counted here but excluded from revision estimates.

|   Data year |   Countries |   Groups |   Cells |   Median tested isolates per cell |   Releases after first |
|------------:|------------:|---------:|--------:|----------------------------------:|-----------------------:|
|        2014 |          30 |       31 |     900 |                               352 |                     11 |
|        2015 |          30 |       31 |     900 |                               377 |                     10 |
|        2016 |          30 |       31 |     902 |                               439 |                      9 |
|        2017 |          30 |       31 |     906 |                               454 |                      8 |
|        2018 |          29 |       30 |     852 |                               489 |                      7 |
|        2019 |          29 |       30 |     852 |                               458 |                      6 |
|        2020 |          29 |       30 |     841 |                               424 |                      5 |
|        2021 |          29 |       30 |     826 |                               512 |                      4 |
|        2022 |          29 |       29 |     810 |                               518 |                      3 |
|        2023 |          29 |       29 |     788 |                               503 |                      2 |
|        2024 |          29 |       29 |     815 |                               584 |                      1 |


**Table 2.** Revisions of EARS-Net resistance percentages between first and latest release: primary and pre-specified sensitivity analyses (SA). CI, 95% confidence interval from resampling countries; pp, percentage points; trend class change from Cochran–Armitage classification of four-year windows.

| Analysis                                                         |   Cells | Revised > 1 pp, % (95% CI)   | Revised > 2 pp (SA4), % (95% CI)   | Mean revision, pp (95% CI)   | Trend class changed, % (95% CI)   |
|:-----------------------------------------------------------------|--------:|:-----------------------------|:-----------------------------------|:-----------------------------|:----------------------------------|
| Primary analysis                                                 |    8894 | 1.6 (1.1 to 2.2)             | 0.9 (0.5 to 1.2)                   | -0.022 (-0.038 to -0.007)    | 0.6 (0.3 to 1.0)                  |
| SA1 first archived version per year                              |    8894 | 1.7 (1.2 to 2.2)             | 0.9 (0.5 to 1.2)                   | -0.023 (-0.040 to -0.008)    | 0.6 (0.3 to 1.0)                  |
| SA3 include cells with < 10 isolates (identical; none published) |    8894 | 1.6 (1.1 to 2.2)             | 0.9 (0.5 to 1.2)                   | -0.022 (-0.038 to -0.007)    | 0.6 (0.3 to 1.0)                  |
| SA5 five-year trend window                                       |    8894 | 1.6 (1.1 to 2.2)             | 0.9 (0.5 to 1.2)                   | -0.022 (-0.038 to -0.007)    | 0.6 (0.3 to 0.9)                  |
| SA6 exclude 12 countries with > 50% change in tested isolates    |    5387 | 1.6 (1.0 to 2.3)             | 0.8 (0.4 to 1.3)                   | -0.015 (-0.034 to 0.002)     | 0.5 (0.1 to 0.9)                  |
| SA7 eight headline pathogen–antimicrobial combinations           |    2501 | 0.4 (0.0 to 1.0)             | 0.2 (0.0 to 0.4)                   | -0.000 (-0.011 to 0.008)     | 0.7 (0.3 to 1.3)                  |
| SA2 data years 2000–2013 (2014 release vs latest)                |    7200 | 3.3 (2.4 to 4.1)             | 2.0 (1.4 to 2.8)                   | -0.080 (-0.127 to -0.036)    | not assessed                      |


**Table 3.** Percentage of cells revised by more than 1 percentage point, by pathogen–antimicrobial group and period of data year (added after the primary results). Confidence intervals (resampling countries) where at least five cells were revised.

| Pathogen–antimicrobial group                                                                                                     |   Cells 2014–2020 | Revised > 1 pp 2014–2020, % (95% CI)   |   Cells 2021–2024 |   Revised > 1 pp 2021–2024, % |
|:---------------------------------------------------------------------------------------------------------------------------------|------------------:|:---------------------------------------|------------------:|------------------------------:|
| Pseudomonas aeruginosa: Combined resistance (at least three of piperac. and tazob., fluoroq., ceftaz., aminogl. and carbapenems) |               188 | 26.1 (16.2 to 37.1)                    |               102 |                           0   |
| Pseudomonas aeruginosa: PiperacillinTazobactam                                                                                   |               194 | 24.2 (14.4 to 34.8)                    |               115 |                           0   |
| Enterococcus faecium: High-level gentamicin                                                                                      |               176 | 3.4 (0.6 to 7.4)                       |               103 |                           1   |
| Acinetobacter spp.: Aminoglycosides                                                                                              |               177 | 2.8 (0.0 to 6.1)                       |               100 |                           1   |
| Acinetobacter spp.: Fluoroquinolones                                                                                             |               178 | 2.8 (0.6 to 5.7)                       |               100 |                           1   |
| Klebsiella pneumoniae: Fluoroquinolones                                                                                          |               205 | 2.4 (0.5 to 4.5)                       |               115 |                           0   |
| Acinetobacter spp.: Combined resistance (fluoroquinolones, aminoglycosides and carbapenems)                                      |               177 | 1.7                                    |               100 |                           1   |
| Klebsiella pneumoniae: Combined resistance (third-generation cephalosporin, fluoroquinolones and aminoglycoside)                 |               205 | 1.5                                    |               115 |                           0   |
| Staphylococcus aureus: Meticillin (MRSA)                                                                                         |               207 | 1.4                                    |               115 |                           0.9 |
| Acinetobacter spp.: Carbapenems                                                                                                  |               178 | 1.1                                    |               101 |                           1   |
| Enterococcus faecalis: High-level gentamicin                                                                                     |               189 | 1.1                                    |               104 |                           0   |
| Klebsiella pneumoniae: Aminoglycosides                                                                                           |               205 | 1.0                                    |               115 |                           0   |
| Escherichia coli: Fluoroquinolones                                                                                               |               207 | 1.0                                    |               115 |                           0   |
| Pseudomonas aeruginosa: Ceftazidime                                                                                              |               196 | 0.5                                    |               115 |                           0.9 |
| Pseudomonas aeruginosa: Fluoroquinolones                                                                                         |               197 | 0.5                                    |               115 |                           0.9 |
| Klebsiella pneumoniae: Third-generation cephalosporins                                                                           |               205 | 0.5                                    |               115 |                           0   |
| Escherichia coli: Third-generation cephalosporins                                                                                |               207 | 0.0                                    |               115 |                           0   |
| Escherichia coli: Combined resistance (third-generation cephalosporin, fluoroquinolones and aminoglycoside)                      |               207 | 0.0                                    |               115 |                           0   |
| Escherichia coli: Carbapenems                                                                                                    |               201 | 0.0                                    |               115 |                           0   |
| Escherichia coli: Aminopenicillins                                                                                               |               201 | 0.0                                    |               111 |                           0   |
| Enterococcus faecium: Vancomycin                                                                                                 |               194 | 0.0                                    |               114 |                           0.9 |
| Escherichia coli: Aminoglycosides                                                                                                |               207 | 0.0                                    |               115 |                           0   |
| Enterococcus faecalis: Vancomycin                                                                                                |               205 | 0.0                                    |               115 |                           0   |
| Enterococcus faecium: Aminopenicillins                                                                                           |               192 | 0.0                                    |               114 |                           0   |
| Enterococcus faecalis: Aminopenicillins                                                                                          |               205 | 0.0                                    |               115 |                           0   |
| Pseudomonas aeruginosa: Carbapenems                                                                                              |               197 | 0.0                                    |               115 |                           0   |
| Klebsiella pneumoniae: Carbapenems                                                                                               |               201 | 0.0                                    |               115 |                           0   |
| Pseudomonas aeruginosa: Aminoglycosides                                                                                          |               192 | 0.0                                    |               102 |                           0   |
| Streptococcus pneumoniae: Macrolides                                                                                             |               186 | 0.0                                    |               109 |                           0   |


**Table 4.** Stability of map classes and country rankings, replication in the food- and waterborne stream, and sampling variation (amendment analyses).

| Analysis                                                                                     | Result                                  |
|:---------------------------------------------------------------------------------------------|:----------------------------------------|
| ECDC map-class change, first vs latest release (EARS-Net)                                    | 0.5 (0.3 to 0.8) % of 8,894 cells       |
| Country ranking stability, Spearman rho (median; minimum)                                    | 1.000; 0.959 over 319 group-years       |
| Change in the five highest-%R countries                                                      | 5 of 319 indicator–years (1.6%)         |
| FWD-AMR cells revised > 1 pp (data years 2019–2020)                                          | 0.6 (0.0 to 1.3) % of 700 cells         |
| FWD-AMR historical cells (2013–2018) revised > 1 pp                                          | 0.5 (0.1 to 0.9) % of 2,165 cells       |
| FWD-AMR trend assessments reclassified                                                       | 0.5 (0.0 to 1.3) % of 592 (kappa 0.989) |
| Share of variance of year-on-year change attributable to binomial sampling: z scale (95% CI) | 36% (29 to 45%), 8,481 pairs            |
| Same, percentage-point scale (95% CI)                                                        | 50% (42 to 57%)                         |
| Year-on-year changes distinguishable from noise (z-test, 5%)                                 | 16.3 (13.6 to 19.1) %                   |
| Minimum detectable change, data year 2025 (median, IQR, pp)                                  | 5.4 (2.6 to 10.8)                       |


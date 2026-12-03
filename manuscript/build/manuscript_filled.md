# How stable are published antimicrobial resistance surveillance estimates? An analysis of archived EARS-Net releases for data years 2014–2024

Running title: Stability of published AMR surveillance estimates

Keywords: antimicrobial resistance; public health surveillance; data quality; data revision; EARS-Net; breakpoints; Europe



# Abstract

**Background:** Country-level percentages of resistant invasive bacterial isolates published each year by the European Antimicrobial Resistance Surveillance Network (EARS-Net) are used as soon as they appear. We found no published quantification of how much they change in later releases.

**Methods:** Using a self-registered protocol, we compared every first-release estimate for data years 2014–2024 with the release containing data to 2025 archived by the European Centre for Disease Prevention and Control (ECDC). Breakdowns by indicator, release and country, and comparisons with ECDC report documentation, were added after the primary results.

**Results:** Of 9,392 first-release estimates, 498 (5.3%) were later withdrawn, mostly after a raised publication threshold, discontinued groups or a change of published measure. Of the 8,894 retained estimates, 89.6% were unchanged and 1.6% (95% CI 1.1 to 2.2%) changed by more than 1 percentage point (pp) (largest deviation at any later release: 2.0%; counting withdrawals as changes: 7.2%), so the pre-specified 10% threshold was not reached. Large changes occurred at releases up to 2021 and almost never afterwards (11 of 30,977 estimate-release steps). Post hoc, *Pseudomonas aeruginosa* accounted for most of them (5.5% of its estimates versus 0.7% for other pathogens), through a downward revision of piperacillin–tazobactam resistance at the 2019 release and a change in the inclusion rule of the combined-resistance indicator that is visible in ECDC report footnotes. Trend classes changed in 0.6% (95% CI 0.3 to 1.0%) of assessments (2.8% of those including a changed estimate). Using revised rather than first-release data changed one-year-ahead forecast error by at most 0.03 pp (95% intervals -0.06 to 0.03 pp; wider for *P. aeruginosa*, -0.13 to 0.41 pp).

**Conclusions:** Published EARS-Net estimates were stable for most indicators, and changes were concentrated in specific indicators and releases. Users should check revision histories for *P. aeruginosa* indicators and for data years before 2021.

# 1 Introduction

Antimicrobial resistance (AMR) is a leading cause of death from bacterial infection worldwide (1, 2), with a substantial burden in the European Union and European Economic Area (EU/EEA) (3). The European Antimicrobial Resistance Surveillance Network (EARS-Net), coordinated by the European Centre for Disease Prevention and Control (ECDC), publishes each year the percentage of resistant invasive isolates per country, pathogen and antimicrobial group (4, 5). These figures are used in national action plans, cross-country comparisons, analyses by age and sex (6), projections (7) and ecological analyses of antimicrobial use and resistance (8), a relationship also examined in systematic reviews and global ecological studies (9, 10). They also accompany monitoring of nationally adopted consumption and stewardship targets (11) and of the EU 2030 targets, which are expressed as incidence of resistant bloodstream infections (12, 13).

Published surveillance figures can change. Data may be corrected and re-uploaded by reporting countries, laboratory participation varies, and interpretive criteria change, as when the European Committee on Antimicrobial Susceptibility Testing (EUCAST) redefined the intermediate category as "susceptible, increased exposure" in 2019 (14, 15). Changes in clinical breakpoints have been shown to alter resistance trends in national and international surveillance (16–18), adoption of breakpoint standards has varied over time (19, 20), and testing practices differ between laboratories (21). In other surveillance streams first-reported values are routinely revised (22, 23), and in economic statistics analysts track data "vintages" because forecasts evaluated on revised data can appear more accurate than they were when made (24). AMR forecasting studies (25–29) and EARS-Net trend analyses (30) have worked with a single version of the data. In searches of PubMed, Europe PMC, OpenAlex and Crossref (Supplementary Table S2) we found no study that quantified how EARS-Net estimates change between releases.

We assembled every archived annual EARS-Net release and tested two pre-specified hypotheses: that first-release percentages are revised by more than 1 percentage point in at least 10% of estimates and that revisions change at least 10% of trend classifications (H1); and that evaluating forecasts on revised rather than first-release data changes measured accuracy or model ranking (H2). We report how large changes are (Section 3.1), where and when they occur (Section 3.2), whether trend, map and ranking assessments agree between versions (Section 3.3) and whether data version matters for forecast evaluation (Section 3.4). The study design is summarised in Figure 1.

# 2 Materials and methods

## 2.1 Design and protocol

This retrospective analysis of aggregated, routinely collected surveillance data follows the RECORD extension of STROBE (Supplementary File S1). The protocol was committed to a version-controlled repository before any outcome was computed and was not deposited in an independent registry; the only earlier data access was a count of how many cells appeared in more than one release, to check feasibility. Pre-specified were the hypotheses, the 1 pp margin and 10% thresholds (set by the authors without an external benchmark), the primary revision, trend and forecasting analyses and sensitivity analyses SA1–SA7. All other analyses were added later and are labelled post hoc: an amendment after the primary results (map and ranking stability, a consistency check in a second ECDC stream and sampling variation) and analyses added after AI-simulated internal reviews, including all breakdowns by indicator, release, country and period. Supplementary Table S1 lists every deviation and added analysis with commit identifiers. The internal reviews were generated by an AI assistant, which was also used for code, analysis, literature retrieval and drafting (Generative AI statement); the manuscript has not undergone external peer review.

## 2.2 Data

EARS-Net collects antimicrobial susceptibility test results for invasive isolates (blood and cerebrospinal fluid) of eight bacterial species from national surveillance networks (4). Participating laboratories and their coverage differ between countries and change over time (30). ECDC analyses results as susceptible, susceptible at increased exposure or resistant as reported by laboratories, counts only resistant isolates as resistant, and has accepted only EUCAST breakpoints from 2019 data onwards (31); countries may correct and re-upload historical data, and the latest report supersedes earlier ones (32). ECDC publishes country-level annual aggregates in its Surveillance Atlas, where the dataset accompanying each annual report is archived with all data years published at that time (5). On 1 December 2026 we retrieved through the Atlas web service the numbers of tested and resistant isolates and the percentage resistant (%R) for every country, pathogen–antimicrobial group and data year in each archived release. Releases are labelled by their latest data year (the "2025 release" contains data to 2025 and was published in 2026; Supplementary Table S8). Where a year had two archived versions (2015, 2017, 2018, 2021) we used the last (first in SA1); the 2021 versions were identical, the 2017 versions differed by two cells, the 2018 versions by 382 cells of one discontinued group and the 2015 versions by 39 cells. We could not independently verify that archived datasets are unchanged since publication. For a consistency check we retrieved the same quantities for human *Salmonella* and *Campylobacter* isolates from ECDC's food- and waterborne AMR stream (FWD-AMR). The pre-specified sensitivity analyses and this check are the study's internal validation; no external dataset of revisions exists.

## 2.3 Definitions

A *cell* (or estimate) is one country, pathogen–antimicrobial group (indicator) and data year. Its *first-release* value for data year *t* comes from release *t*; its *latest* value from the 2025 release. A *revision* Δ is latest minus first-release %R in percentage points (pp); values within 10⁻⁶ pp (rounding of stored decimals) are treated as unchanged. *Stability* means agreement with the latest release, not accuracy. A cell is *withdrawn* if it has a first-release %R but none in the latest release; causes were assigned in the order: group discontinued, change of published measure, first-release isolates below the later threshold of 20, other. The primary analysis included data years 2014–2024 and cells with at least 10 tested isolates in the first release (the publication threshold until the 2020 release (31); 20 isolates in later reports (33, 34), which in the archived data was applied to all years).

## 2.4 Size and location of revisions

Pre-specified outcomes were the proportion of cells revised by more than 1, 2 (SA4) and 5 pp, the mean revision and withdrawn cells, with sensitivity analyses for the first archived version (SA1), data years 2000–2013 (SA2), cells with fewer than 10 isolates (SA3, identical because none were published), five-year trend windows (SA5), excluding 12 countries with more than 50% change in tested isolates between consecutive years (SA6) and eight headline indicators (SA7). Post hoc we added: the largest deviation at any later release; the proportion revised after the same number of later releases; the proportion of cells changing by more than 1 pp at each release step; proportions by pathogen, indicator, country and region (United Nations geoscheme); changes at the release steps that dominated; the number of distinct revision episodes (country × pathogen × release); withdrawal causes; alternative margins; and a worst-case bound counting withdrawn cells as revised. We compared the dominant changes with ECDC annual reports (31–34). The pre-specified mixed model for correlates of revision proved unstable across specifications and is reported in Supplementary Table S3.

## 2.5 Trend, map and ranking assessments

For each release *v* from 2017 to 2024 and each country and indicator, we classified the trend over data years *v*−3 to *v* as increasing, decreasing or none with the Cochran–Armitage test (two-sided α = 0.05) (35), with first-release data (release *v*) and with the latest release; windows required at least 10 isolates per year. This generic emulation ignores overdispersion and does not reproduce ECDC's own trend analyses. We report the proportion of assessments that changed class, Cohen's kappa and, post hoc, the proportion among assessments with a trend in either version and among windows containing a changed cell; and, from the amendment, changes in ECDC map class (<1, 1–<5, 5–<10, 10–<25, 25–<50, ≥50%), Spearman correlations of country percentages and changes in the five highest-ranked countries.

## 2.6 Forecasting with first-release and revised data

Seven models (persistence, three-year mean, logit-linear trend, damped exponential smoothing, ARIMA (36), an empirical-Bayes shrunk trend and gradient boosting) forecast each series' %R one year ahead, trained and scored on first-release data (R1) or on revised data from the latest release (R2). Hyperparameters were tuned on targets 2016–2020, and a locked test period (2021–2023) and external period (2024–2025) were each scored once (2 logged accesses); stored predictions were later re-analysed post hoc without refitting. Because recent targets had little time to be revised, we compared R1 and R2 on the 2016–2020 targets exposed to the 2019 and 2021 releases. Accuracy was measured by mean absolute error (MAE) with interval scores as secondary measures (37–39); differences were Holm-adjusted, and a ±0.1 pp equivalence margin was chosen after the results. Details are in Supplementary Tables S1 and S6 and Supplementary Figures S1 and S3.

## 2.7 Statistical analysis

Confidence intervals (95%) came from resampling countries with replacement (2,000 replicates) (40); with about 30 clusters, intervals near zero are approximate. No p-values are reported for post hoc breakdowns, because the dominant indicators were identified from the data. Sampling variation and minimum detectable changes were estimated in the amendment and are reported in Supplementary Text S1. Analyses used Python 3.13 (pandas, statsmodels, scikit-learn, LightGBM).

## 2.8 Ethics

The study used publicly available, aggregated country-level data that cannot identify individuals.

# 3 Results

## 3.1 How large are changes between releases?

Of 9,392 first-release cells from 30 countries and 31 groups (Table 1), 498 (5.3%) were withdrawn: 113 belonged to discontinued groups, 210 were *Streptococcus pneumoniae* penicillin cells, for which the latest release publishes the percentage of non-wild-type isolates instead of %R, 166 had 10–19 isolates and fell below the later threshold, and 9 had other causes (Supplementary File S2). Of the 8,894 retained cells, 89.6% were unchanged; 1.6% (95% CI 1.1 to 2.2%) were revised by more than 1 pp, 0.9% (95% CI 0.5 to 1.2%) by more than 2 pp and 0.17% (95% CI 0.04 to 0.33%) by more than 5 pp, with a mean revision of -0.022 pp (95% CI -0.038 to -0.007 pp) (Table 2, Figure 2A). Post hoc, the largest deviation at any later release exceeded 1 pp for 2.0% of cells, and counting these and every withdrawal as changes gave 7.2%. Other margins gave 2.8% above 0.5 pp, 1.7% above 10% of the first-release value and 1.2% above one binomial standard error; because 12.5% of cells had a first-release %R below 1%, where a change of more than 1 pp is nearly impossible, we also note that 2.2% of cells with a first-release %R of 5% or more were revised by more than 1 pp. Data years 2000–2013 were revised more often (3.3% (95% CI 2.4 to 4.1%), SA2), and the eight headline indicators less often (0.4% (95% CI 0.0 to 1.0%), SA7). H1 was not supported under any of these definitions.

## 3.2 Where and when do changes occur?

Post hoc, the proportion of cells changing by more than 1 pp at a single release step was up to 1.7% at steps up to the 2021 release and 11 of 30,977 cell-steps afterwards (Supplementary Table S4); after the same number of later releases, data years 2014–2020 and 2021–2023 therefore differ mainly because only the former were exposed to these events (Supplementary Table S9, whose denominators are cells with a value in both the first and the later release and therefore differ from Table 1). Of 146 cells revised by more than 1 pp overall, the largest single change occurred at the 2019 release for 56 and at the 2021 release for 57 (Supplementary Table S4 counts changes at every release step, so a cell can appear at more than one step), forming 63 country–pathogen–release episodes in 26 countries. By pathogen, 5.5% of *Pseudomonas aeruginosa* cells were revised by more than 1 pp, compared with 0.7% for all other pathogens, and two *P. aeruginosa* indicators accounted for most of these (Table 3, Figure 2B). At the 2019 release, 47 of 142 piperacillin–tazobactam cells changed by more than 1 pp, 46 of them downward (mean -3.2 pp), while the number of tested isolates changed in 57 cells. This coincided with ECDC's requirement for EUCAST breakpoints from 2019 data (31); we found no ECDC statement about recalculating earlier years for this indicator. At the 2021 release, %R changed in 167 of 190 combined-resistance cells and the number of tested isolates fell in 168 (median -6.4%; never increased), compared with 2.3% of *Escherichia coli* cells. ECDC report footnotes show that the inclusion rule for this indicator changed from complete results for at least three antimicrobial groups to all five, with aminoglycosides represented by tobramycin only, from the report on 2020 data; no ECDC text announces the change, and the 2023 report did not calculate a comparison with 2019, noting that the change could affect the results (31, 32, 34). By region, the proportion revised ranged from 0.5% (Northern Europe) to 2.6% (Southern Europe), and small changes were concentrated in four countries (DE, ES, NL, IT; 65% of all changed cells). For the three indicators used in EU targets, 2 of 86 estimates for the 2019 baseline year changed by more than 1 pp.

## 3.3 Do trend, map and ranking assessments agree between versions?

Of 6,578 trend assessments, 0.6% (95% CI 0.3 to 1.0%) changed class (kappa 0.987 (95% CI 0.980 to 0.994); Supplementary Figure S2); among the 2,101 with a trend in either version, 2.0% (95% CI 1.0 to 3.0%) changed, and among the 1,270 windows containing a changed cell, 2.8%. Map classes changed for 0.5% (95% CI 0.3 to 0.8%) of cells, country rankings within each indicator and year correlated at least 0.96 between versions, and the five highest-ranked countries changed in 1.6% of 319 indicator–years (Table 4).

## 3.4 Does data version matter for forecast evaluation?

For the 2016–2020 targets exposed to the revision events, using revised instead of first-release data changed the MAE of the seven models by at most 0.03 pp (95% intervals -0.06 to 0.03 pp), but for *P. aeruginosa* series the intervals were wide (-0.13 to 0.41 pp). On the test and external periods, changes were at most 0.013 pp, with persistence MAE 3.04 pp (95% CI 2.42 to 3.68) (Supplementary Figure S3B, Table S6); model rankings were unchanged in the test period and swapped between the two best, tied models in the external period. H2 was not supported. No model was significantly more accurate than persistence, and 8 of 12 model–period comparisons were significantly less accurate.

# 4 Discussion

Published EARS-Net country-level resistance percentages were mostly stable: nine in ten retained estimates never changed, the pre-specified threshold for non-negligible revision was not reached under any definition, and trend classes, map classes and country rankings rarely changed. Changes were concentrated in time and place. Almost all large revisions occurred at releases up to 2021, and *P. aeruginosa* accounted for most of them. About one in twenty first-release estimates was later withdrawn, mostly for administrative or definitional reasons, and the *S. pneumoniae* penicillin series is no longer published as %R.

ECDC documentation explains part of this pattern. The combined-resistance indicator for *P. aeruginosa* was recalculated under a stricter inclusion rule, and ECDC did not calculate comparisons across that change (32, 34). The downward revision of piperacillin–tazobactam resistance coincided with the requirement for EUCAST breakpoints from 2019 data (31) and with EUCAST's redefinition of the intermediate category (14); breakpoint changes have shifted surveillance trends before (16–18), but we found no ECDC statement on how earlier years of this indicator were recalculated, so the mechanism remains unconfirmed. Other changes are consistent with countries correcting and re-uploading historical data, which ECDC permits (32). Such episodic recalculations differ from the continuous backfill of weekly infectious-disease reporting (22, 23), for which nowcasting methods exist (41–44).

The forecasting analysis mainly shows that EARS-Net-based forecast evaluations are not distorted by data version, which is expected given how rarely estimates changed; for *P. aeruginosa* series the evidence is imprecise. Consistent with Jeffrey and colleagues (27), no model was more accurate than persistence one year ahead. Collaborative forecasting efforts for other infections routinely compare models with a naive baseline (45–47), and AMR forecasting studies could do the same. Sampling variation is a separate limit on reading annual changes; minimum detectable changes and the share of variance attributable to binomial sampling are given in Supplementary Text S1, and binomial intervals understate uncertainty because isolates are clustered (48).

Two practical points follow. Analysts using *P. aeruginosa* piperacillin–tazobactam or combined-resistance estimates should take all years from the most recent release and not combine data from releases before and after 2021. Users of withdrawn series, especially *S. pneumoniae* penicillin %R, should use the replacement measures in current releases; the withdrawn-cell list and code provided here make such checks routine.

The study has limitations. Only published releases were available, so corrections before first publication are invisible, and archive integrity could not be verified independently. Cells below the publication thresholds were unavailable. Mechanisms could not be identified from aggregates, and the ECDC reports we could read were silent on several changes; one annual report could not be read and the EARS-Net reporting protocol was not located. Our searches found no published analysis of the *P. aeruginosa* revisions, and search screening counts were not recorded (Supplementary Table S2). The 1 pp margin is absolute and is nearly unreachable for low percentages. The food- and waterborne stream offered only a consistency check: 0.6% (95% CI 0.0 to 1.3%) of 700 retained cells changed by more than 1 pp, but 35 of 735 first-release cells were withdrawn and all 10 large revisions of historical cells concerned one *Salmonella* indicator. The concentration in *P. aeruginosa* was identified after the primary results. Trend assessments emulate a generic procedure. Grey literature was not searched systematically beyond ECDC reports, the protocol was self-registered, the manuscript has not been externally peer reviewed, and results may not transfer to WHO GLASS, where reporting completeness and quality vary (49), or to national systems.

Future work could examine revision behaviour in quarterly and electronic health record-based surveillance now being piloted in Europe (50, 51) and link recalculations to documented methodological changes.

Overall, published EARS-Net estimates were stable for most indicators; large revisions were concentrated in *P. aeruginosa* and in releases up to 2021, with 11 large changes in 30,977 cell-steps since then.

# Data availability statement

The original data are publicly available from the ECDC Surveillance Atlas of Infectious Diseases (https://atlas.ecdc.europa.eu) under ECDC's reuse terms (CC BY 4.0). Dataset provided by ECDC based on data provided by public health authorities, scientific institutes or health care providers in the relevant reporting countries and/or by WHO; the data were adapted (combined across archived releases and recalculated) by the authors, and the views expressed are not those of ECDC. Code that downloads every archived release, runs all analyses and regenerates all tables, figures and numbers in this article, together with the protocol and its history and the derived results (which include published country-level percentages), is available at [REPOSITORY DOI TO BE INSERTED BY THE AUTHORS BEFORE SUBMISSION]. Supplementary File S2 lists withdrawn cells by identifier and cause.

# Ethics statement

Ethical approval was not required for the study involving humans in accordance with the local legislation and institutional requirements, because the study used only publicly available, aggregated surveillance data that cannot identify individuals. [Authors to confirm with their institution.]

# Author contributions

[CRediT statement to be completed by the authors before submission.]

# Funding

[Funding statement to be completed by the authors before submission.]

# Conflict of interest

[Conflict-of-interest statement to be completed by the authors before submission.]

# Generative AI statement

The authors declare that generative AI was used in the creation of this manuscript. Claude (Anthropic; model and version to be stated by the authors) was used to: select the target journal; write and run the analysis code; retrieve, extract and check literature, references and ECDC documentation; score the study against published papers; simulate internal editorial, statistical, methodological, reproducibility and integrity reviews of drafts and verify revisions against them; and draft the text. The internal reviews were AI-generated and are not peer review. All numbers in the manuscript are filled automatically from stored results files and checked by a script, and references were checked against their DOI records or web pages. [Authors to confirm after their own review:] The authors reviewed and take responsibility for the full content.

# Acknowledgments

We thank the national surveillance networks and laboratories participating in EARS-Net and the food- and waterborne disease AMR surveillance, and ECDC for maintaining public archives of each release. Claude (Anthropic; model and version to be stated by the authors) was used as described in the Generative AI statement.

# Figure legends

**Figure 1.** Study design. Archived annual releases from the ECDC Surveillance Atlas are converted to cells (country × pathogen–antimicrobial group × data year), and first-release values are compared with the latest release for revision size and location, withdrawn cells, trend, map-class and ranking assessments, forecast evaluation with first-release and revised data, a consistency check in the food- and waterborne stream, and sampling variation (Supplementary Text S1). Only the forecasting analysis uses locked test (2021–2023) and external (2024–2025) periods.

**Figure 2.** Revisions of EARS-Net resistance percentages between first and latest release, data years 2014–2024 (n = 8,894 retained cells). (A) Distribution of revisions in percentage points (count axis log-scaled; grey band ±1 percentage point). (B) Percentage of cells revised by more than 1 percentage point by pathogen, with Wilson 95% intervals; indicator-level results are in Table 3. (C) Percentage of cells revised by more than 1 percentage point by data year; older years were exposed to more releases, including the 2019 and 2021 releases at which most revisions occurred.

**Supplementary Figure S1.** Mean absolute error of one-year-ahead forecasts by model, first-release (R1) and revised (R2) data, locked test and external periods; unpaired 95% intervals.

**Supplementary Figure S2.** Agreement between trend classifications from first-release and latest data (Cochran–Armitage test over four data years; releases 2017–2024; n = 6,578 assessments, of which 2,101 show a trend in either version); counts with log-scaled shading.

**Supplementary Figure S3.** (A) Median minimum detectable year-on-year change in resistance percentage (binomial sampling, 80% power, two-sided α = 0.05, equal isolates in both years) by quartile of tested isolates per cell, data year 2025 (n = 855 cells). (B) Paired difference in mean absolute error between forecasts using revised (R2) and first-release (R1) data, by model, for the locked test and external periods; bars are 95% intervals from resampling countries; dashed lines mark the ±0.1 percentage-point margin chosen after the results. Persistence mean absolute error on the test period was 3.04 pp (95% CI 2.42 to 3.68).


# References

1. Murray CJL, Ikuta KS, Sharara F, Swetschinski L, Robles Aguilar G, Gray A, et al. Global burden of bacterial antimicrobial resistance in 2019: a systematic analysis. The Lancet. 2022;399(10325):629-655. doi:10.1016/s0140-6736(21)02724-0
2. Naghavi M, Vollset SE, Ikuta KS, Swetschinski LR, Gray AP, Wool EE, et al. Global burden of bacterial antimicrobial resistance 1990–2021: a systematic analysis with forecasts to 2050. The Lancet. 2024;404(10459):1199-1226. doi:10.1016/s0140-6736(24)01867-1
3. Cassini A, Högberg LD, Plachouras D, Quattrocchi A, Hoxha A, Simonsen GS, et al. Attributable deaths and disability-adjusted life-years caused by infections with antibiotic-resistant bacteria in the EU and the European Economic Area in 2015: a population-level modelling analysis. The Lancet Infectious Diseases. 2019;19(1):56-66. doi:10.1016/s1473-3099(18)30605-4
4. Simonsen GS. Antimicrobial resistance surveillance in Europe and beyond. Eurosurveillance. 2018;23(42). doi:10.2807/1560-7917.es.2018.23.42.1800560
5. European Centre for Disease Prevention and Control. Surveillance Atlas of Infectious Diseases. Stockholm: ECDC; 2026 (data retrieved 1 December 2026). Available from: https://atlas.ecdc.europa.eu/public/index.aspx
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
16. GOOSSENS MC, CATRY B, VERHAEGEN J. Antimicrobial resistance to benzylpenicillin in invasive pneumococcal disease in Belgium, 2003–2010: the effect of altering clinical breakpoints. Epidemiol. Infect. 2012;141(3):490-495. doi:10.1017/s0950268812001057
17. van der Bij A, van Dijk K, Muilwijk J, Thijsen S, Notermans D, de Greeff S, et al. Clinical breakpoint changes and their impact on surveillance of antimicrobial resistance in Escherichia coli causing bacteraemia. Clinical Microbiology and Infection. 2012;18(11):E466-E472. doi:10.1111/j.1469-0691.2012.03996.x
18. Rennie RP, Jones RN. Effects of Breakpoint Changes on Carbapenem Susceptibility Rates of Enterobacteriaceae : Results from the SENTRY Antimicrobial Surveillance Program, United States, 2008 to 2012. Canadian Journal of Infectious Diseases and Medical Microbiology. 2014;25(5):285-287. doi:10.1155/2014/265981
19. Brown D, Cantón R, Dubreuil L, Gatermann S, Giske C, MacGowan A, et al. Widespread implementation of EUCAST breakpoints for antibacterial susceptibility testing in Europe. Eurosurveillance. 2015;20(2). doi:10.2807/1560-7917.es2015.20.2.21008
20. Cusack T, Ashley E, Ling C, Rattanavong S, Roberts T, Turner P, et al. Impact of CLSI and EUCAST breakpoint discrepancies on reporting of antimicrobial susceptibility and AMR surveillance. Clinical Microbiology and Infection. 2019;25(7):910-911. doi:10.1016/j.cmi.2019.03.007
21. Karagiannidou S, Kopsidas I, Polemis M, Tryfinopoulou K, Zaoutis T. Antimicrobial susceptibility testing and reporting practices of public hospital microbiology laboratories in Greece, 2022: A national observational survey and call for action. Eurosurveillance. 2023;28(34). doi:10.2807/1560-7917.es.2023.28.34.2200766
22. Tang J, Rumack A, Wilder B, Rosenfeld R. Real-time forecasting of data revisions in epidemic surveillance streams. PLoS Comput Biol. 2025;21(11):e1013709. doi:10.1371/journal.pcbi.1013709
23. Niu Y, Brouwer AF, Martin ET, Coyle JR, Eisenberg MC. Characterizing spatiotemporal patterns of case reporting backfill: a case study of COVID-19 reporting in Michigan, 2020-2024. American Journal of Epidemiology. 2026;195(11):2793-2801. doi:10.1093/aje/kwag170
24. Croushore D, Stark T. A real-time data set for macroeconomists. Journal of Econometrics. 2001;105(1):111-130. doi:10.1016/s0304-4076(01)00072-0
25. Colson AR, Megiddo I, Alvarez-Uria G, Gandra S, Bedford T, Morton A, et al. Quantifying uncertainty about future antimicrobial resistance: Comparing structured expert judgment and statistical forecasting methods. PLoS ONE. 2019;14(7):e0219190. doi:10.1371/journal.pone.0219190
26. Sergounioti A, Feretzakis G, Vrahatis A, Kalles D. Exact Forecasting and Event-Based Prediction in Annual EARS-Net Antimicrobial Resistance Series. Studies in Health Technology and Informatics. 2026. doi:10.3233/shti260945
27. Jeffrey B, Aanensen DM, Croucher NJ, Bhatt S. Predicting the future distribution of antibiotic resistance using time series forecasting and geospatial modelling. Wellcome Open Res. 2020;5:194. doi:10.12688/wellcomeopenres.16153.1
28. Alvarez-Uria G, Gandra S, Mandal S, Laxminarayan R. Global forecast of antimicrobial resistance in invasive isolates of Escherichia coli and Klebsiella pneumoniae. International Journal of Infectious Diseases. 2018;68:50-53. doi:10.1016/j.ijid.2018.01.011
29. Kim J, Rupasinghe R, Halev A, Huang C, Rezaei S, Clavijo MJ, et al. Predicting antimicrobial resistance of bacterial pathogens using time series analysis. Front. Microbiol. 2023;14:1160224. doi:10.3389/fmicb.2023.1160224
30. Gagliotti C, Högberg LD, Billström H, Eckmanns T, Giske CG, Heuer OE, et al. Staphylococcus aureus bloodstream infections: diverging trends of meticillin-resistant and meticillin-susceptible isolates, EU/EEA, 2005 to 2018. Eurosurveillance. 2021;26(46). doi:10.2807/1560-7917.es.2021.26.46.2002094
31. European Centre for Disease Prevention and Control. Antimicrobial resistance in the EU/EEA (EARS-Net) – Annual Epidemiological Report 2019. Stockholm: ECDC; 2020. doi:10.2900/10103. Available from: https://www.ecdc.europa.eu/en/publications-data/surveillance-antimicrobial-resistance-europe-2019
32. European Centre for Disease Prevention and Control. Antimicrobial resistance in the EU/EEA (EARS-Net) – Annual Epidemiological Report 2020. Stockholm: ECDC; 2022. Available from: https://www.ecdc.europa.eu/en/publications-data/antimicrobial-resistance-eueea-ears-net-annual-epidemiological-report-2020
33. European Centre for Disease Prevention and Control, WHO Regional Office for Europe. Antimicrobial resistance surveillance in Europe 2023 – 2021 data. Stockholm: ECDC and WHO; 2023. doi:10.2900/63495. Available from: https://www.ecdc.europa.eu/sites/default/files/documents/Antimicrobial%20resistance%20surveillance%20in%20Europe%202023%20-%202021%20data.pdf
34. European Centre for Disease Prevention and Control. Antimicrobial resistance in the EU/EEA (EARS-Net) – Annual Epidemiological Report 2023. Stockholm: ECDC; 2024. Available from: https://www.ecdc.europa.eu/sites/default/files/documents/antimicrobial-resistance-annual-epidemiological-report-EARS-Net-2023.pdf
35. Armitage P. Tests for Linear Trends in Proportions and Frequencies. Biometrics. 1955;11(3):375. doi:10.2307/3001775
36. Hyndman RJ, Khandakar Y. Automatic Time Series Forecasting: The forecast Package for R. J. Stat. Soft. 2008;27(3). doi:10.18637/jss.v027.i03
37. Gneiting T, Raftery AE. Strictly Proper Scoring Rules, Prediction, and Estimation. Journal of the American Statistical Association. 2007;102(477):359-378. doi:10.1198/016214506000001437
38. Bracher J, Ray EL, Gneiting T, Reich NG. Evaluating epidemic forecasts in an interval format. PLoS Comput Biol. 2021;17(2):e1008618. doi:10.1371/journal.pcbi.1008618
39. Bosse NI, Abbott S, Cori A, van Leeuwen E, Bracher J, Funk S. Scoring epidemiological forecasts on transformed scales. PLoS Comput Biol. 2023;19(8):e1011393. doi:10.1371/journal.pcbi.1011393
40. Field CA, Welsh AH. Bootstrapping Clustered Data. Journal of the Royal Statistical Society Series B: Statistical Methodology. 2007;69(3):369-390. doi:10.1111/j.1467-9868.2007.00593.x
41. Wolffram D, Abbott S, an der Heiden M, Funk S, Günther F, Hailer D, et al. Collaborative nowcasting of COVID-19 hospitalization incidences in Germany. PLoS Comput Biol. 2023;19(8):e1011394. doi:10.1371/journal.pcbi.1011394
42. Mellor J, Tang ML, Finch E, Christie R, Polhill O, Overton CE, et al. An application of nowcasting methods: Cases of norovirus during the winter 2023/2024 in England. PLoS Comput Biol. 2025;21(2):e1012849. doi:10.1371/journal.pcbi.1012849
43. Bastos LS, Economou T, Gomes MFC, Villela DAM, Coelho FC, Cruz OG, et al. A modelling approach for correcting reporting delays in disease surveillance data. Statistics in Medicine. 2019;38(22):4363-4377. doi:10.1002/sim.8303
44. Günther F, Bender A, Katz K, Küchenhoff H, Höhle M. Nowcasting the COVID‐19 pandemic in Bavaria. Biometrical J. 2020;63(3):490-502. doi:10.1002/bimj.202000112
45. Reich NG, Brooks LC, Fox SJ, Kandula S, McGowan CJ, Moore E, et al. A collaborative multiyear, multimodel assessment of seasonal influenza forecasting in the United States. Proc. Natl. Acad. Sci. U.S.A. 2019;116(8):3146-3154. doi:10.1073/pnas.1812594116
46. Cramer EY, Ray EL, Lopez VK, Bracher J, Brennen A, Castro Rivadeneira AJ, et al. Evaluation of individual and ensemble probabilistic forecasts of COVID-19 mortality in the United States. Proc. Natl. Acad. Sci. U.S.A. 2022;119(15):e2113561119. doi:10.1073/pnas.2113561119
47. Mathis SM, Webber AE, León TM, Murray EL, Sun M, White LA, et al. Evaluation of FluSight influenza forecasting in the 2021–22 and 2022–23 seasons with a new target laboratory-confirmed influenza hospitalizations. Nat Commun. 2024;15(1):6289. doi:10.1038/s41467-024-50601-9
48. Kalanxhi E, Osena G, Kapoor G, Klein E. Confidence interval methods for antimicrobial resistance surveillance data. Antimicrob Resist Infect Control. 2021;10(1):91. doi:10.1186/s13756-021-00960-5
49. Sarhan M, Koya SF, Tayler E, Amer H, Allegranzi B, Hutin Y. Implementation of GLASS-AMR: An assessment in WHO’s Eastern Mediterranean Region. Mass Gathering Medicine. 2025;4:100046. doi:10.1016/j.mgmed.2025.100046
50. Peñalva G, Crespo-Robledo P, Molvik M, López-Navas A, Kacelnik O, Cisneros JM, et al. A step forward in antibiotic use and resistance monitoring: a quarterly surveillance system pilot in 11 European Union/European Economic Area countries, September 2017 to May 2020. Eurosurveillance. 2022;27(46). doi:10.2807/1560-7917.es.2022.27.46.2200082
51. Sentís A, Dalby T, Kärki T, Orchard F, D'Ambrosio A, Van den Nest M, et al. First steps in establishing surveillance of bloodstream infections from electronic health record derived data, EU/EEA countries, March 2023 to March 2025. Eurosurveillance. 2026;31(25). doi:10.2807/1560-7917.es.2026.31.25.2500618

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

| Analysis                                                      |   Cells | Revised > 1 pp, % (95% CI)   | Revised > 2 pp (SA4), % (95% CI)   | Mean revision, pp (95% CI)   | Trend class changed, % (95% CI)   |
|:--------------------------------------------------------------|--------:|:-----------------------------|:-----------------------------------|:-----------------------------|:----------------------------------|
| Primary analysis                                              |    8894 | 1.6 (1.1 to 2.2)             | 0.9 (0.5 to 1.2)                   | -0.022 (-0.038 to -0.007)    | 0.6 (0.3 to 1.0)                  |
| SA1 first archived version per year                           |    8894 | 1.7 (1.2 to 2.2)             | 0.9 (0.5 to 1.2)                   | -0.023 (-0.040 to -0.008)    | 0.6 (0.3 to 1.0)                  |
| SA5 five-year trend window                                    |    8894 | 1.6 (1.1 to 2.2)             | 0.9 (0.5 to 1.2)                   | -0.022 (-0.038 to -0.007)    | 0.6 (0.3 to 0.9)                  |
| SA6 exclude 12 countries with > 50% change in tested isolates |    5387 | 1.6 (1.0 to 2.3)             | 0.8 (0.4 to 1.3)                   | -0.015 (-0.034 to 0.002)     | 0.5 (0.1 to 0.9)                  |
| SA7 eight headline pathogen–antimicrobial combinations        |    2501 | 0.4 (0.0 to 1.0)             | 0.2 (0.0 to 0.4)                   | -0.000 (-0.011 to 0.008)     | 0.7 (0.3 to 1.3)                  |
| SA2 data years 2000–2013 (2014 release vs latest)             |    7200 | 3.3 (2.4 to 4.1)             | 2.0 (1.4 to 2.8)                   | -0.080 (-0.127 to -0.036)    | not assessed                      |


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
| FWD-AMR consistency check: cells revised > 1 pp (data years 2019–2020)                       | 0.6 (0.0 to 1.3) % of 700 cells         |
| FWD-AMR historical cells (2013–2018) revised > 1 pp                                          | 0.5 (0.1 to 0.9) % of 2,165 cells       |
| FWD-AMR trend assessments reclassified                                                       | 0.5 (0.0 to 1.3) % of 592 (kappa 0.989) |
| Share of variance of year-on-year change attributable to binomial sampling: z scale (95% CI) | 36% (29 to 45%), 8,481 pairs            |
| Same, percentage-point scale (95% CI)                                                        | 50% (42 to 57%)                         |
| Year-on-year changes distinguishable from noise (z-test, 5%)                                 | 16.3 (13.6 to 19.1) %                   |
| Minimum detectable change, data year 2025 (median, IQR, pp)                                  | 5.4 (2.6 to 10.8)                       |


# Review R02: novelty and prior-art reviewer (Frontiers in Public Health, Original Research)

Manuscript: "Reliability of first-release antimicrobial resistance surveillance estimates in Europe: an analysis of archived annual releases, 2014-2025" (manuscript_filled.md). Read: manuscript, literature/novelty_map.md (to see what the authors believed), real_reviewer_patterns.md checklist. Searches below were run fresh on 2 Dec 2026.

## Summary of the paper

The authors downloaded every archived annual EARS-Net release from the ECDC Surveillance Atlas (2014-2025) and compared first-release with latest-release country x pathogen-drug x year resistance percentages. 98.4% of 8,894 matched cells moved by 1 pp or less, 5.3% of first-release cells later disappeared (mostly S. pneumoniae), real-time trend classes agreed with later-data classes in 99.4% of 6,578 assessments, and evaluating seven one-year-ahead forecasters on real-time versus revised data made no practical difference. No model beat last-value persistence. A post-hoc amendment adds a small FWD-AMR replication and a sampling-variance analysis (about half or more of year-on-year change is sampling noise; median minimum detectable change 4.6 pp). The pre-registered hypotheses (non-negligible revisions; data version matters for forecast evaluation) were not supported, so the paper is a null-result reliability audit of one data source.

## Prior-art search (fresh, run by me)

Databases: PubMed E-utilities (PM), Europe PMC REST (EPMC), OpenAlex (OA), Crossref (CR); 0.5-0.6 s between calls. 38 distinct queries, 62 query-database runs. Hit counts are the database total; "relevant" is my reading of the top 6-8 titles (and abstracts where noted).

| # | Query (abridged) | PM | EPMC | OA | CR | Relevant to the claim? |
|---|---|---|---|---|---|---|
| 1 | EARS-Net AND (revision OR revised OR backfill OR vintage) | 0 | 2368 | | | no (ear/audio noise) |
| 2 | (vintage OR real-time data OR backfill) AND AMR AND surveillance AND forecast | 5 | 186 | | | no |
| 3 | "minimum detectable" AND AMR AND surveillance | 0 | 94 | | | no |
| 4 | AMR surveillance AND (power OR sample size) AND trend detection AND isolates | 7 | 3940 | | | no |
| 5 | AMR AND forecasting AND (naive OR persistence OR benchmark) AND Europe | err | 435 | | | no |
| 6 | GLASS AND AMR AND (data quality OR reliability OR completeness) | 87 | 51,837 | | | no vintage/revision work; only coverage/quality-gap papers (e.g. 2026 composite quality index of 85 countries) |
| 7 | EARS-Net AND (data quality OR validation OR reliability OR representativeness) | err | 8265 | | | none on between-release change |
| 8 | AMR AND (random variation OR sampling variability OR funnel plot) AND surveillance AND trends | 116 | 1595 | | | no |
| 9 | surveillance AND (data revisions OR "revised data" OR preliminary) AND reliability | - | - | - | - | folded into 12 |
| 10 | "EARS-Net" AND (forecast* OR predict*) | 9 | 494 | | | YES: Sergounioti 2026, Colson 2019 (both cited); 2025 demographic-shift projection (Bayesian, single version) |
| 11 | "EARS-Net" AND (revis* OR retrospective correction OR "data quality") | 2 | 589 | | | no |
| 12 | AMR surveillance data revisions between releases vintage real-time | | | 18 | 648,567 | no AMR hit; only Tang 2025 (cited) and the CRAN package "reviser" (real-time vintages) |
| 13 | "real-time" vs revised data forecast evaluation infectious disease backfill | | 8 | 29 | | 2026 backfill-estimation evaluation for flu/COVID/RSV admissions (not cited); statistical-methods review of forecasting/nowcasting 2026 (not cited) |
| 14 | "minimum detectable" change AMR proportion isolates power | | 23 | 32 | | no |
| 15 | GLASS reliability/bias/representativeness | 1 | | 2985 | | no (industry-vs-GLASS comparison only) |
| 16 | forecasting AMR time series ARIMA Europe resistance proportion | 0 | | 192 | | YES: Jeffrey et al. 2020, Wellcome Open Res (see R02-01) |
| 17 | AMR forecast "random walk"/"no-change"/"last value" | | 1402 | 47M | | noise; preprints on AMR-gene forecasting (out of scope) |
| 18 | EARS-Net trend analysis laboratory coverage bias | 0 | 226 | | | no |
| 19 | ECDC "Surveillance Atlas" resistance historical values changes | | | 82 | 6.2M | no (only ECDC press notes) |
| 20 | data revision public health surveillance annual estimates early release | 0 | | 11,937 | | no |
| 21 | AMR AND ("funnel plot" OR "control chart" OR SPC) surveillance | 5 | 7383 | | | FUN-IT (Italy funnel-based AMR monitoring, 2025): conceptual neighbour for sampling-aware reporting, not cited |
| 22 | nowcasting AMR reporting delay laboratory | 0 | | 105 | | no |
| 23 | stability of AMR rates / detect change / number of isolates needed | 0 | | 12,649 | | no |
| 24 | WHO GLASS 2025 report data revisions | | 219 | 1823 | | no |
| 25 | "Confidence interval methods for AMR surveillance data" | 1144 | | 11 | | YES: Kalanxhi 2021 (see R02-04) |
| 26 | McSorley ESAC-Net/EARS-Net 29 EEA | 1 | | | 240,537 | single-version ecological study, nothing on revision |
| 27 | Facility-level AMR time-series forecasting (VA) | 0 | | 2838 | | single-version forecasting (US, not cited; irrelevant to Europe) |
| 28 | "Retrospective Evaluation of Backfill Estimation Models" | | | 1 | 4.2M | flu/COVID/RSV only |
| 29 | EARS-Net external quality assessment laboratory performance | 0 | 261 | | | no |
| 30 | AMR trend detection power simulation isolates required | | 466 | 2006 | | no |
| 31 | real-time macroeconomic data vintages Croushore | | | | 7.7M | economics literature exists beyond the one cited paper (Croushore 2006 handbook chapter; Clements & Galvao) |
| 32 | EARS-Net between-country isolate numbers / blood-culture bias | 0 | 36 | | | no |
| 33 | EARS-Net ML country-level one-year-ahead prediction | | 8 | 18 | | nothing new beyond refs 23-26 |
| 34 | temporal stability, restated figures, annual reports | 0 | | 4 | | no |
| 35 | Atlas download reproducibility / dataset versions | | 3 | 3 | | no |
| 36 | funnel plot / CIs / ECDC annual report methods | 0 | 7 | | | no |
| 37 | AMR forecast "naive" baseline outperforms ML | 0 | 24 | | | no (only abstract books) |
| 38 | "data vintage" epidemiology forecasting | 49 | 21,713 | | | no AMR |
| 39-40 | revisions and decision/trend classification; NHSN/CDC resubmission | 7 / 594 | 43 | 37,032 | | no |
| 41-42 | Crossref bibliographic: "revisions of published AMR surveillance estimates between annual releases", "reliability of first-release ... Europe real-time", "minimum detectable change ... country" | | | | 4.8M / 641k / 2.5M | no on-topic record |

Verdict of the search: I did not find a paper that quantifies between-release revision, real-time reliability or vintage effects for EARS-Net, GLASS or any AMR surveillance series, and none that gives a minimum detectable annual change for EARS-Net country figures. The core gap claim therefore survives my search. The gap, however, is narrow (and the answer is "revisions are small"), and the manuscript misses two directly competing or supporting AMR items found above (Jeffrey 2020; Kalanxhi 2021). Not searched by me (not reachable): ECDC technical documents, EARS-Net reporting protocol, Atlas change logs, grey literature. The authors' own novelty_map flagged this as open, and the manuscript does not close it.

## Sentence-by-sentence check of novelty claims

1. Introduction: "In our searches of PubMed and Europe PMC we found no study that quantified how EARS-Net estimates change between releases or what such change would mean for decisions." Consistent with my search. Problems: no dates, strings or number screened are reported anywhere (not in Methods, not in a supplement); OpenAlex/Crossref/preprints/grey literature not searched; and "or what such change would mean for decisions" widens the claim. Needs a search statement and softer wording (R02-02).
2. "Forecasting studies of European AMR data have used a single data version (23-26)." Probably true, but the list omits the one earlier study that benchmarked forecasters against a naive model on European annual data (Jeffrey 2020) (R02-01).
3. "In other surveillance systems the gap between first-reported and later values ... is large enough that real-time analyses must model it, and forecasts evaluated on revised data appear more accurate than they were in real time (17-22)." Ref 17 is a macroeconomics data set paper, 18-22 are weekly/daily case streams with reporting delay. This is a different data-generating process from an annual aggregate published after the year-end delay. The sentence sets up a straw man: no one would expect EARS-Net releases to behave like weekly case counts (R02-03).
4. "How much of the published year-to-year movement exceeds sampling variation, and how large a change each country can detect ... are not reported alongside EARS-Net figures." Plausibly true for the Atlas, but not verified in the text; ECDC annual reports do report trend tests (the authors use the same Cochran-Armitage approach), which is a form of sampling-aware reporting. Needs a precise statement of what ECDC publishes (R02-04).
5. Final Introduction paragraph: "The study provides a census of between-release revisions ... an emulation of real-time ... decisions ... a vintage-aware evaluation of seven forecasting approaches ... and country-level minimum detectable changes". As a list of deliverables this is fair. As novelty claims, items 3 and 4 are applications of textbook methods (real-time/vintage design from macroeconomics; two-proportion power calculation) to a new data source. The paper should say so (R02-03, R02-04).
6. Discussion: "No model was more accurate than persistence one year ahead ... Claims of improved country-level AMR forecasting should still be compared against persistence." Stated as a finding without precedent. Jeffrey et al. 2020 reached the same conclusion on European annual national data, and Sergounioti 2026 (cited) found little practical advantage for exact forecasting. Not citing them overstates novelty and misses a supporting replication (R02-01). The reference actually attached to that sentence (38-41) is influenza/COVID forecasting plus an ML scoping review (41), which does not make the persistence point.
7. Abstract and title: "reliable", "reliability". What was measured is stability of published figures between releases. The authors correctly say in Limitations that corrections before first release are invisible, but the title and final summary ("first-release EARS-Net estimates can be used as published") state more than a post-publication stability analysis can support (R02-03).
8. Discussion: "contrasts with ... macroeconomic statistics, where real-time and revised values differ enough to change forecast evaluations (17)". Supported only by Croushore & Stark 2001; the wider real-time literature is not engaged (R02-05).

## Issues

### R02-01 [MAJOR] Directly relevant prior forecasting work on EARS-Net omitted; "no model beats persistence" presented as new
Location: Introduction para 2 (refs 23-26); Discussion para 3; Section 3.4.
Evidence: Jeffrey B, Aanensen DM, Croucher NJ, Bhatt S. Predicting the future distribution of antibiotic resistance using time series forecasting and geospatial modelling. Wellcome Open Res 2020 (doi 10.12688/wellcomeopenres.16153.1) analysed annual per-country European resistance prevalence (2012-2016) and found "a naive forecasting model was consistently the most accurate of any of the forecasting models tested" and concluded annual national surveillance data "appears to be insufficient" for accurate forecasting models. It is not in the reference list (checked) nor in literature/matrix.csv or novelty_map.md (checked). Sergounioti 2026 (ref 24) also reports limited advantage of exact forecasting.
Why it matters: the paper's forecasting arm is half the paper and its headline "persistence is unbeaten" has precedent on the same data type. Omission looks like incomplete searching; reviewers will find it with one query.
Fix: Cite Jeffrey 2020 in the Introduction and Discussion; reword the persistence finding as "confirms and extends" earlier findings, by adding more models, a locked test period, 2021-2025 targets and the data-version contrast. State what is new (the R1/R2/R3 contrast). Replace refs 38-41 as support for the persistence statement with Jeffrey 2020 and Sergounioti 2026; keep 38-40 only for the general forecast-evaluation point.
New analysis needed: no.

### R02-02 [MAJOR] The "no study" claim has no reproducible search record in the manuscript
Location: Introduction para 2; Methods (no search section).
Evidence: the only statement is "our searches of PubMed and Europe PMC". No query strings, date, filters, number of records screened, or grey-literature step. The authors' literature/novelty_map.md says grey literature (ECDC methods notes, Atlas change logs) was not searched. My searches additionally covered OpenAlex and Crossref and found no contrary paper, but the gap claim in a paper whose whole contribution is an absence claim cannot rest on an unreported search.
Why it matters: novelty is the thing a reviewer will test first; an absence claim needs a documented search, and ECDC itself may document a resubmission/revision policy that makes the finding less surprising or provides the mechanism.
Fix: Add a short paragraph and a supplementary table: databases (PubMed, Europe PMC, OpenAlex, Crossref), search date, strings, hit counts, inclusion rule. Add a grey-literature step (ECDC EARS-Net reporting protocol, annual epidemiological report methods, Atlas release notes, WHO GLASS manuals) and state what ECDC says about resubmission of historical data and about when each year's data are frozen. Replace "we found no study" with "to our knowledge, no study".
New analysis needed: no (documentation only).

### R02-03 [MAJOR] Framing: the contribution is a negative post-publication stability audit, but it is positioned as a real-time reliability/backfill study
Location: Title; Abstract last sentences; Introduction para 2; Discussion para 2; Limitations.
Evidence: (a) refs 17-22 describe weekly/daily case streams with reporting lags; EARS-Net releases are annual and published after a lag, so the first release is by design the late-reports-in version. (b) The authors state that ECDC does not document whether each release re-extracts history, and that corrections before first release are invisible (Sections 2.2, 4). So the archive is not a true real-time vintage series, and "real-time" in R1/R2/R3 means "as published." (c) 5.3% of first-release cells were withdrawn and are excluded from every revision and decision statistic, so the headline 98.4% is conditional on survival; the abstract's conclusion that estimates "were reliable" does not apply to the cells where reliability is most in doubt. This is both the most interesting and the least explored result.
Why it matters: the honest novelty is "first documented audit showing ECDC rarely revises published EARS-Net figures and sometimes withdraws them". That is a narrow but legitimate finding; presenting it as filling the backfill/nowcast gap overstates it.
Fix: (1) Retitle and reword the abstract: "stability of published ... estimates between annual releases". (2) Rewrite Introduction para 2 so the comparison with weekly backfill is explicitly a contrast, not a premise. (3) Add a withdrawal analysis: which pathogen-drug groups/years/countries, whether withdrawals coincide with a group being dropped or redefined in later releases, and a worst-case bound on decision stability if withdrawn cells are treated as changed. (4) Moderate the final summary sentence ("can be used as published") to "were rarely revised after publication".
New analysis needed: yes, modest (descriptive withdrawal analysis and a bound; no new data).

### R02-04 [MODERATE] Sampling-variation arm ignores AMR-specific literature and its recommendation conflicts with it; novelty of the method is overstated
Location: Introduction para 3; Section 2.8; Discussion para 4-5.
Evidence: Kalanxhi E, Osena G, Kapoor G, Klein EY. Confidence interval methods for antimicrobial resistance surveillance data. Antimicrob Resist Infect Control 2021 (doi 10.1186/s13756-021-00960-5): methods that assume independence (Wilson, Jeffreys, logit) under-cover for pooled laboratory AMR data because of clustering; cluster-robust intervals perform better. The manuscript recommends that reports "show binomial confidence intervals or minimum detectable changes" and only notes clustering as a limitation citing refs 27-28 (coverage and practices, not interval methods). The funnel-plot approach to AMR monitoring (FUN-IT, Italy, 2025) is a neighbour that also treats between-unit variation relative to sample size. The minimum detectable change is the standard two-proportion power calculation; the variance-share estimator is an ad hoc ratio of mean absolute changes with a normality assumption, and the overdispersion result (essentially all variance explained) makes the 50% figure uninformative. Also, the claim that such information is "not reported alongside EARS-Net figures" is unverified; ECDC annual reports present trend tests.
Why it matters: a reader could take the 4.6 pp median MDC as a usable threshold; the cited literature says it is probably too optimistic and the paper's own overdispersion estimate (median 2.1) implies it is. The result is more a call for uncertainty reporting than a new method.
Fix: Cite Kalanxhi 2021 and the funnel-plot literature; recommend cluster- or overdispersion-adjusted intervals and report an overdispersion-adjusted MDC next to the binomial one (median dispersion 2.1 implies MDC about 1.45 times larger, roughly 6.7 pp); describe the MDC and variance share as applications of standard methods; document what ECDC currently publishes.
New analysis needed: minor (recompute MDC with the dispersion already estimated).

### R02-05 [MODERATE] Real-time/vintage literature engaged only superficially; no news-versus-noise test
Location: Introduction para 2; Discussion para 2.
Evidence: only Croushore & Stark 2001 represents the vintage literature. Missing: the standard "news versus noise" framework for revisions (Mankiw & Shapiro 1986; Croushore 2011, J Econ Lit review of real-time data analysis; Clements & Galvao on forecasting with vintages), the CRAN package "reviser" (revision analysis tools, 2026), and recent epi backfill evaluations (a 2026 retrospective evaluation of backfill-estimation models for flu/COVID/RSV hospital admissions; a 2026 review of forecasting/nowcasting methods). The revision statistics reported (mean -0.022 pp, MAE-type summaries) are the standard descriptive ones but the key diagnostic in that literature is whether revisions are predictable from first-release information (noise) or not (news); this is absent, so the Discussion's mechanism language ("resubmission", "reclassification") is speculation.
Why it matters: using the established framework would tie the paper to an existing literature and let the authors state what class of revision process EARS-Net has; omitting it reads as unaware of it.
Fix: Cite Croushore 2011 and Mankiw-Shapiro (or equivalent) and add the two regressions (revision on first-release value and on first-release n) alongside the existing correlates analysis; mention reviser and the 2026 backfill/nowcast reviews in one sentence.
New analysis needed: yes, small (two regressions on existing data).

### R02-06 [MINOR] Citation fit for the persistence/forecasting sentence
Location: Discussion para 3, "(38-41)".
Evidence: 38-40 are influenza/COVID forecast evaluations; 41 is an ML-for-AMR scoping review. None supports "compare AMR forecasts against persistence" specifically; Jeffrey 2020 does (R02-01).
Fix: cite the specific AMR studies for the specific claim.
New analysis needed: no.

### R02-07 [MINOR] Scope statements on GLASS and generalisability need to match the evidence
Location: Limitations last sentence; Abstract.
Evidence: the search found no GLASS vintage work at all, so nothing is known either way; the manuscript says results "may not transfer to WHO GLASS" but never states that GLASS data have not been examined for revisions, and the second stream (FWD-AMR) has only three releases. The 2026 literature on surveillance quality gaps across 85 countries (composite index) is not cited.
Fix: state explicitly that no revision analysis of GLASS exists to my/our knowledge and that GLASS publishes new data versions per call cycle, and cite one data-quality paper to place the work.
New analysis needed: no.

### Why only 3 MAJOR plus 2 MODERATE
My role is novelty. The core gap claim held up under 38 searches, so I do not invent a FATAL novelty failure. The issues above are about missing competing work, undocumented search, framing, and under-engagement with the sampling-variance and revision literatures. Statistical and design problems belong to other reviewers.

## Scores (1-10)

| Criterion | Score | Note |
|---|---|---|
| Novelty | 4 | gap is real but narrow; null result; methods are standard; key AMR forecasting precedent missing |
| Rigour | 6 | thorough sensitivity analyses and pre-registration; withdrawn cells and "real-time" construct limit inference |
| Statistics | 6 | sampling-variance share is ad hoc; MDC ignores clustering and the paper's own dispersion |
| Reproducibility | 8 | code, checksums and archive; repository DOI still a placeholder |
| Clarity | 7 | clear, but framing oversells the backfill analogy |
| Journal fit | 7 | acceptable for Frontiers in Public Health as a data-quality/surveillance study if claims are tempered |

## Recommendation

Major revision. The absence of prior work is credible, but the paper must (1) cite and position against Jeffrey 2020 and Kalanxhi 2021, (2) document the search, (3) reframe as a post-publication stability audit and analyse the withdrawn cells, and (4) engage the standard real-time revision framework.

# Candidate directions (E.2) — 2026-12-01

All candidates are population-level, computational and use public data; biosafety (Part B2) check is listed per row. Searches backing "closest work" are logged in `search_log.csv`.

Data verified accessible on 2026-12-01: ECDC Surveillance Atlas REST API (`atlas.ecdc.europa.eu/public/AtlasService/rest`) — EARS-Net country-year counts of tested/R/I/S isolates and %R for 8 bacteria × ~25 pathogen–drug groups, EU/EEA countries, 2000–2024, **plus every archived annual release (datasets 2014.AMR.YEARLY … 2025.AMR.YEARLY, distinct measure IDs per release)**; FWD-AMR (Salmonella/Campylobacter) yearly; OWID graphers (GRAM consumption, livestock use); World Bank API covariates. Credentialed sources (MIMIC-IV, Vivli/ATLAS) would require a HUMAN BLOCKER.

| # | Direction | Importance | Closest existing work | Data / access | Baselines | Gap & novelty opportunity | Compute | Leakage / confounding risk | Likely reviewer objections | Incremental risk | Journal fit | B2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **Real-time reliability of European AMR surveillance: how much do EARS-Net country estimates change between annual releases, why, and what this does to trend flags, target monitoring and forecast evaluation** | Policy decisions (EU 2030 targets, national action plans) are taken on first-release figures | Revision/nowcasting literature exists for COVID-19, influenza, GDP; no AMR-surveillance revision study found (PubMed query on revisions/real-time/vintage, 2026-12-01); forecasting of EARS-Net series: Stud Health Technol Inform 2026 (PMID 42394107) | ECDC atlas, 12 archived releases (open) | For forecasting component: persistence, drift, ETS, ARIMA, beta-binomial mixed model, GBM | First quantification of revision magnitude/direction and its decision consequences; vintage-aware forecast-evaluation protocol | Low (CPU) | Must avoid using later vintages when emulating real time; breakpoint/definition changes (EUCAST 2019 'I') confound revisions | "Revisions are small, so what?"; mechanism attribution is speculative without lab-level data | Low–moderate | High (surveillance, public-health policy) | Pass: aggregate country-year data only |
| 2 | Probabilistic forecasting of country-level %R with threshold-exceedance probabilities | Early warning | SHTI 2026 EARS-Net forecasting; GRAM 2024 global forecasts to 2050; ARIMA AWaRe forecasts 2025 | ECDC atlas | Same as #1 | Partly done; novelty only via evaluation protocol (→ fold into #1) | Low | Temporal leakage | "Another forecasting comparison" | High | Medium | Pass |
| 3 | Probability that each EU/EEA country meets the 2023 Council Recommendation 2030 AMR targets | Directly policy relevant | ECDC progress reports (descriptive) | Targets are coverage-adjusted BSI incidence; atlas lacks population coverage → incidence must be extracted from ECDC report PDFs | Linear trend extrapolation | Forecast-based attainment probabilities not found | Low | Coverage changes | Indicator reconstruction validity | Moderate | High | Pass |
| 4 | Within-country lagged consumption–resistance association (panel, negative controls) | Stewardship | Many ecological panels incl. 2026 IJAA (PMID 42409125), 2026 MRSA/pesticide panels; JAC-AMR 2023 lag review | ESAC-Net + EARS-Net | FE/RE panel, dynamic panel | Crowded | Low | Ecological fallacy, reverse causation | Crowded field | High | Medium | Pass |
| 5 | COVID-19 pandemic impact on resistance (multi-country ITS) | Moderate | ECDC reports; several 2022–2025 ITS papers | ECDC atlas | Segmented regression | Crowded | Low | Testing changes in pandemic | Done before | High | Medium | Pass |
| 6 | Synthetic-control evaluation of national stewardship policies on consumption/resistance | Stewardship policy | Country case studies; synthetic control rare in AMR | ESAC-Net, policy dates (manual coding) | ITS, DiD | Moderate | Low | Policy-date coding, few treated units | Policy timing subjective | Moderate | High | Pass |
| 7 | Age/sex patterns in resistance | — | Waterlow et al. PLoS Med 2024 (29 countries) | Requires isolate-level TESSy | — | Done | — | — | — | High | — | Pass |
| 8 | Demographic-shift projection of AMR burden | — | PLoS Med 2025 (PMID 41187143) | — | — | Done | — | — | — | High | — | Pass |
| 9 | Empiric-therapy resistance-risk prediction from EHR (MIMIC-IV) | Clinical decision | Many (Stracy 2022 Science; Kanjilal 2020 STM; MIMIC AMR models) | Credentialed (HUMAN BLOCKER) | LR, GBM, antibiogram | Crowded; also likely sibling choice | Medium | Label leakage | Single-centre | High | Medium | Pass |
| 10 | Meta-research: validation and reporting quality of ML models predicting AMR from clinical data (PROBAST+AI) | Evidence quality | Several 2023–2025 systematic reviews | Published papers | — | Partly done | Low | — | Overlap with existing reviews | Moderate–high | Medium | Pass |
| 11 | One Health: veterinary antimicrobial sales vs human resistance in zoonotic/commensal bacteria | One Health policy | JIACRA (ECDC/EFSA/EMA) reports; 2025–2026 panels | ESVAC/ESUAvet, EARS-Net | Panel models | Crowded by JIACRA | Low | Ecological | Done by agencies | High | Medium | Pass |
| 12 | Human Salmonella/Campylobacter AMR trends vs food-animal AMR | One Health | EFSA/ECDC EU summary reports | FWD-AMR atlas + EFSA | — | Mostly descriptive by agencies | Low | Sampling differences | Descriptive | High | Medium | Pass |
| 13 | Testing-intensity bias: tested isolates per capita vs reported %R and cross-country comparability | Surveillance design | Blood-culture rate studies; ECDC notes on representativeness | Atlas counts + population | — | Moderate; fits as mechanism within #1 | Low | Confounding by case-mix | Causal claims weak | Moderate | High | Pass |
| 14 | Spatial dependence / cross-border spillover of CR-K. pneumoniae prevalence | Regional coordination | Few spatial-econometric AMR papers | Atlas | Non-spatial panel | Moderate | Low | Few units (~30) | Low power | Moderate | Medium | Pass |
| 15 | Cost of surveillance expansion vs information gain (value of information) | Resource allocation | Sparse | No cost data | — | High but infeasible | — | — | Assumption-driven | — | Medium | Pass |
| 16 | Effect of EUCAST 2019 S/I/R redefinition and breakpoint revisions on reported trends | Interpretation of trends | EUCAST documents; few quantitative studies | Atlas vintages (old releases report I+R and R) | — | Moderate; fits as mechanism within #1 | Low | Lab adoption timing unknown | Mechanism unidentifiable at country level | Moderate | High | Pass |
| 17 | Gene/mutation-level resistance prediction or prioritisation | — | — | — | — | — | — | — | — | — | — | **FAIL: out of biosafety scope (B2)** — not considered |

## Scores (1–5; higher better; weights: novelty .25, decision relevance .20, feasibility/data .20, rigour potential .15, journal fit .10, low incremental risk .10)

| # | Novelty | Decision relevance | Feasibility | Rigour | Fit | Low incr. risk | Weighted |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 4 | 5 | 4 | 5 | 4 | 4.55 |
| 3 | 4 | 5 | 3 | 3 | 5 | 3 | 3.85 |
| 6 | 3 | 4 | 3 | 4 | 5 | 3 | 3.55 |
| 13 | 3 | 4 | 5 | 3 | 5 | 3 | 3.80 |
| 16 | 3 | 3 | 4 | 3 | 4 | 3 | 3.30 |
| 2 | 2 | 4 | 5 | 4 | 4 | 2 | 3.50 |
| 14 | 3 | 3 | 4 | 3 | 3 | 3 | 3.20 |
| 10 | 2 | 3 | 4 | 3 | 3 | 2 | 2.85 |
| 4 | 1 | 4 | 5 | 3 | 4 | 1 | 3.00 |
| 5 | 1 | 2 | 5 | 3 | 4 | 1 | 2.60 |
| 9 | 2 | 5 | 1 | 4 | 3 | 1 | 2.70 |
| 11 | 1 | 4 | 4 | 3 | 4 | 1 | 2.80 |
| 12 | 1 | 3 | 4 | 2 | 4 | 1 | 2.45 |
| 7, 8 | 1 | — | — | — | — | 1 | excluded (done) |
| 15 | 4 | 4 | 1 | 2 | 4 | 4 | 3.10 |

Ranked (passing E.3 shortlist): 1 > 3 > 13 > 6 > 2.

## E.3 Kill test (top 3)

**#1 Real-time reliability / revisions of EARS-Net.**
- Only a combination of known parts? Revision analysis is established in macroeconomics and infectious-disease nowcasting; applying it to annual AMR surveillance and tying it to concrete decisions (trend flags, target monitoring, forecast evaluation) is new for AMR — survives, provided the decision analyses are real, not decorative.
- Simpler method as good? The core is measurement (revision distributions) plus a protocol; simple models are the baselines of the forecasting component and may well win — that is an acceptable finding.
- Gap real? No AMR revision study found in PubMed/Europe PMC searches; R2 will re-search.
- Data too small/biased? ~30 countries × ~25 pathogen–drug groups × 10+ releases gives thousands of country-year cells observed in ≥2 releases. Surveillance coverage changes are part of the object of study, not a nuisance.
- Confounding? Descriptive/measurement design; causal language avoided; mechanisms (late reporting, lab/hospital additions, breakpoint/definition changes) are attributed only where the data identify them (e.g. tested-isolate count changes vs %R changes with fixed counts).
- Survive statistics? Revision magnitudes estimated with country-clustered bootstrap CIs; decision consequences as proportions with CIs.
- Generalise? Within EU/EEA; generalisation to GLASS discussed as limitation (GLASS vintages not openly archived).
- Research or engineering? Research: it answers whether first-release figures can be trusted for decisions.
- Depth? Revision anatomy + mechanisms + trend-flag reclassification + target-monitoring error + vintage-aware forecast evaluation with ≥5 baselines → sufficient.
- B2: pass.
**Verdict: SURVIVES.** Key risk: revisions turn out negligible. Pre-registered response: report as a reassuring, decision-relevant null with equivalence bounds, and the forecast-evaluation protocol still contributes.

**#3 Probability of meeting 2030 targets.** Indicator needs coverage-adjusted incidence that the atlas does not publish; reconstruction from report PDFs is fragile and the baseline year (2019) plus 2023 data leave very few points per country for probabilistic projection. **Verdict: does not survive as a standalone paper; folded into #1 as a secondary analysis using %R-based proxies only if it can be made valid (otherwise dropped).**

**#13 Testing-intensity bias.** Interesting but causal identification across ~30 countries is weak and the main claim would be associational. **Verdict: survives only as a mechanism analysis inside #1.**

## Selection under E.2b
Siblings (STATE/siblings.md): fyp_2 has not chosen a topic; fyp_3 empty. N=1 → position ((1−1) mod k)+1 = 1 → **#1**. Sub-area: surveillance epidemiology (methods). Siblings with higher N must avoid this question/dataset combination.

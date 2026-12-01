# Prior-art hunt: has anyone quantified revisions between releases of AMR surveillance data? (2026-12-01)

Planned study: real-time reliability of EARS-Net, i.e. how country-year %R changes between archived annual releases (2014-2025), why, and what that does to trend flags, EU 2030 target monitoring and forecast evaluation (vintage-aware vs final-data).

All searches were run through `scripts/pm_search.py` (PubMed, relevance order) or `scripts/lit_search.py` (Europe PMC) and are in `literature/search_log.csv`. The logger writes rows only for hits, so zero-hit queries (marked "0 hits") leave no rows in the log. Hit counts are as returned on 2026-12-01. Only title/abstract/metadata were read; no full texts. "NR" = not available in the abstract/record read.

## 1. Queries (PubMed = PM, Europe PMC = EPMC)

| # | Src | Query (abridged) | Hits | Relevant? |
|---|---|---|---|---|
| 1 | PM | AMR/antibiotic resistance AND surveillance AND (revision* OR "reporting delay" OR "real-time" OR vintage* OR backfill* OR "data revisions") | 497 | Top 8 logged hits off-topic (WGS surveillance, CARD database, environmental tracking); no revision study |
| 2 | PM | AMR AND surveillance AND (backfill* OR "reporting delay*" OR "late reporting" OR "data revision*") | 0 hits | none |
| 3 | PM | (EARS-Net OR "European Antimicrobial Resistance Surveillance Network") AND (revis* OR "data quality" OR completeness OR reporting) | 6 | Brown 2015, Gagliotti 2021 (context only) |
| 4 | PM | (GLASS OR "Global AMR and Use Surveillance System") AND ("data quality" OR completeness OR representativeness OR "data submission") | 92 | Upadhaya 2023 (Nepal), Kim 2024 (Kor-GLASS), Sarhan 2025 (EMR): quality attributes, no revisions |
| 5 | PM | AMR AND surveillance AND ("data vintage*" OR "real-time data" OR "real time forecast*" OR "retrospective correction") | 21 | none relevant (Uganda use of AMR data, IoT systems, etc.) |
| 6 | PM | AMR AND ("annual report*" OR "surveillance report*") AND (discrepan* OR consistency OR "differences between" OR reproducib*) AND (ECDC OR EARS-Net OR Europe*) | 2 | none (veterinary CLSI/EUCAST comparison; MIC entropy) |
| 7 | PM | EUCAST AND breakpoint* AND surveillance AND resistance AND ("I category" OR "increased exposure" OR 2019 OR redefin*) | 15 | none on surveillance effect (lab studies) |
| 8 | PM | AMR AND surveillance AND trend* AND ("data quality" OR "changes in reporting" OR "laboratory participation" OR coverage) AND (Europe* OR EARS-Net) | 7 | none relevant |
| 9 | PM | ("data revision*" OR backfill* OR "reporting delay*") AND surveillance AND (forecast* OR nowcast*) AND evaluat* | 23 | Non-AMR: Amaral 2025, Wolffram-type nowcasting, Johnson 2025 |
| 10 | PM | (forecast* OR predict* OR projection*) AND AMR AND (evaluat* OR validat*) AND "surveillance data" AND (real-time OR prospective* OR "out-of-sample") | 4 | none |
| 11 | PM | "antimicrobial resistance" AND forecast* AND (Europe* OR EU OR EARS-Net) | 13 | Sergounioti 2026, Colson 2019, Cravo Oliveira Hashiguchi 2019, Bindel 2025 |
| 12 | PM | forecast*[ti] AND resistance[ti] AND (antibiotic OR antimicrobial)[ti] | 31 | GBD 2024, Alvarez-Uria 2018, Rolff 2024, Aldeyab 2023, Sergounioti 2026 |
| 13 | PM | EARS-Net AND 2022:2026[dp] | 19 | Waterlow 2024/2025, Kinross 2022, McSorley 2025, Sergounioti 2026 |
| 14 | PM | "CLSI" AND "EUCAST" AND breakpoint* AND surveillance AND (reported OR reporting) | 19 | Cusack 2019 (breakpoint discrepancy effect on AMR surveillance; abstract NR) |
| 15 | PM | "EUCAST" AND ("susceptible, increased exposure" OR "I category" OR intermediate) AND (redefin* OR "new definition*") | 8 | Aupaix 2024, Ali 2025, Ourghanlian 2022, Van den Broucke 2025: clinical/stewardship, not surveillance series |
| 16 | PM | (nowcast* OR "reporting delay*") AND (antimicrobial OR antibiotic OR "drug-resistant" OR tuberculosis) | 12 | none on AMR (TB completeness Poland, irrelevant hits) |
| 17 | PM | AMR AND surveillance AND (prediction OR forecasting) AND (time series OR ARIMA OR machine learning) AND 2022:2026[dp] | 82 | ML at hospital/genomic level; Rabbani 2026 review |
| 18 | PM | backfill* OR "data revisions" OR "revised data" AND (influenza OR ILINet OR COVID-19) AND forecast* | 7 | Tang 2025 (Delphi-RF), Niu 2026, Brooks 2018 (non-AMR) |
| 19 | PM | (vintage* OR "real-time data") AND forecast* AND (surveillance OR epidemic* OR dengue) | 34 | Tang 2025, Lopez 2024 (non-AMR) |
| 20 | PM | ("expert judgement" OR "expert judgment") AND forecast* AND resistance | 3 | Colson 2019 |
| 21 | PM | AMR AND (target* ...) AND ("Council Recommendation" OR 2030) AND (EU OR Europe* OR EEA) | 9 | Giske 2026, Waterlow 2025 |
| 22 | PM | EARS-Net AND (trend* OR forecast* OR time series) AND 2022:2026[dp] (earlier session) | 7 | Waterlow 2024/2025, McSorley, Spain MSSA |
| 23 | EPMC | (TITLE_ABS AMR) AND EARS-Net AND (revis* OR "reporting delay*" OR "data quality" OR backfill*) | 0 hits | none |
| 24 | EPMC | AMR AND (real-time OR vintage* OR nowcast*) AND surveillance AND (forecast* OR predict*) [title/abstract] | 59 | none (AI reviews, genomic surveillance) |
| 25 | EPMC | EUCAST AND (breakpoint* OR "I category" OR SIE) AND (surveillance OR "reported resistance") AND (impact OR effect OR change*) | 14 | Cusack 2019 only on-topic |
| 26 | EPMC | AMR AND surveillance AND ("data version*" OR "data release*" OR "subsequent release*" OR "previously published" OR "data revision*") | 36 | none |
| 27 | EPMC | surveillance AND (backfill OR "reporting delay*" OR "data revision*" OR vintage*) AND (forecast* OR nowcast*) AND (evaluat* OR real-time), 2020-2026 | 23 | Tang 2025, Niu 2026, Johnson 2025, Mellor 2025, Nowcast-It 2025 (all non-AMR) |
| 28 | EPMC | TITLE_ABS EARS-Net AND ("data quality" OR "quality assurance" OR "external quality" OR completeness OR representativeness) | 1 | Brown 2015 |
| 29 | EPMC | "forecast*" AND "data revisions" AND (influenza OR COVID-19 OR dengue), 2015-2026 | 3 | Tang 2025 |
| 30 | EPMC | AMR AND surveillance AND ("first release" OR "preliminary data" OR "provisional data" OR "late-reported" OR "subsequently revised") | 955 | Noise; none relevant in top 10 |
| 31 | EPMC (full text) | "EARS-Net" AND ("previously published" OR "differ from those published" OR "retrospectively updated" OR "data have been revised" OR "late submission") | 96 | Top 10 off-topic |
| 32 | EPMC (full text) | AMR AND surveillance AND (backfill OR "data revisions" OR "revised estimates" OR "revisions to") AND (ECDC OR EARS-Net OR GLASS OR CAESAR) | 397 | Top 10 off-topic; ARIC 2025 indicator-mapping paper not about revisions |
| 33 | EPMC | (AMR) AND EARS-Net AND (forecast* OR project* OR time series), 2019-2026 | 3 | Sergounioti 2026, Waterlow 2025, Colson 2019 |
| 34 | PM | EARS-Net/AMR AND COVID-19 AND Europe* AND trend* AND (bias OR testing OR "blood culture") | 3 | none |
| 35 | EPMC | TITLE_ABS ("Antimicrobial Resistance Surveillance" AND "EU/EEA") AND (coverage OR representativeness OR "population coverage" OR incidence), 2018-2026 | 2 | Gagliotti 2021 |
| 36 | PM | "blood culture" AND (rate* OR testing) AND resistance AND (Europe* OR EARS-Net OR EU/EEA) AND surveillance | 22 | Gagliotti 2021 only on-topic |

(Queries 1, 22 and the EPMC queries on forecasting, 2030 targets, consumption and blood-culture rates from the earlier session are also in the log; further citation-lookup queries by DOI are logged but are not part of the hunt.)

## 2. Closest papers (what they did, how they differ)

1. **Tang et al. 2025, PLoS Comput Biol, PMID 41264651, doi:10.1371/journal.pcbi.1013709** - Delphi-RF, a real-time framework forecasting revisions (backfill) of surveillance values for COVID-19, dengue and ILI, counts and proportions. Differences: not AMR; high-frequency (daily/weekly) streams with a known delay structure, not annual releases of a surveillance atlas; revisions are modelled, not analysed as a decision problem for trend flags or policy targets. Methodologically the nearest template.
2. **Sergounioti et al. 2026, Stud Health Technol Inform, PMID 42394107, doi:10.3233/SHTI260945** - pooled forecasting and event-based prediction on annual EARS-Net series; concludes exact forecasting adds little and early warning of large increases is more useful. Differences: abstract does not mention data versions, revisions or vintage-aware evaluation (NR); appears to evaluate on a single series; no target monitoring.
3. **Cusack et al. 2019, Clin Microbiol Infect, PMID 30910717, doi:10.1016/j.cmi.2019.03.007** - "Impact of CLSI and EUCAST breakpoint discrepancies on reporting of antimicrobial susceptibility and AMR surveillance". Abstract not retrievable, so scope cannot be confirmed; the title indicates a comparison of breakpoint systems, not a comparison of successive releases. Differences: not a release-to-release revision analysis; no forecasting or target consequences. Relevant as mechanism evidence.
4. **Gagliotti et al. 2021, Euro Surveill, PMID 34794536, doi:10.2807/1560-7917.ES.2021.26.46.2002094** - EARS-Net S. aureus BSI trends adjusted for blood-culture rate and restricted to a fixed cohort of consistently reporting labs (MRSA% 30.2% -> 16.3%, 2005-2018). Differences: demonstrates participation/testing-intensity effects within one data extract; does not compare published releases.
5. **Brown et al. 2015, Euro Surveill, PMID 25613780, doi:10.2807/1560-7917.es2015.20.2.21008** - EUCAST breakpoint implementation across European labs using EARS-Net EQA data (61.2% EUCAST use by end of period). Differences: adoption survey only, no effect on reported %R.

Other adjacent work: Colson 2019 (PMID 31276536; expert vs statistical forecasts of EARS-Net-based resistance to 2026, no revisions), Peñalva 2022 (PMID 36398580; reporting latency in a quarterly pilot), Upadhaya 2023 (PMID 37624337; GLASS completeness/timeliness in Nepal), Sarhan 2025 (PMID 41425906; GLASS timeliness/representativeness), Rabbani 2026 (PMID 42824150; scoping review: external/temporal validation 37%, prospective 2%), Wolffram 2023 (PMID 37566642), Reich 2019 (PMID 30647115), Amaral 2025 (PMID 40029911), all non-AMR real-time evaluation work.

## 3. Verdict

**CLOSEST WORK:** Tang et al. 2025 (PMID 41264651) for the revision-quantification method, and Sergounioti et al. 2026 (PMID 42394107) for forecasting on EARS-Net; neither covers the planned combination. Cusack 2019 (PMID 30910717) and Gagliotti 2021 (PMID 34794536) are the closest AMR-surveillance papers on mechanisms (breakpoints; lab participation/testing intensity).

**Does any paper quantify revisions between releases of AMR surveillance data? No, on the evidence found.** Across 36 distinct queries (PubMed and Europe PMC, title/abstract and two full-text queries) combining AMR/EARS-Net/GLASS with revision, backfill, reporting delay, late reporting, vintage, data version, real-time, retrospective correction and report-consistency terms, no record compared successive releases of EARS-Net, GLASS or CAESAR data. The only revision-focused literature found is for COVID-19, influenza, dengue and norovirus streams. Nothing found evaluates AMR forecasts on real-time vintages, or tests whether trend flags or EU 2030 target status are stable across releases.

Caveats (the absence claim is limited):
- Only titles/abstracts (and two noisy full-text queries) were searched; a revision analysis embedded in the methods of a descriptive paper could be missed.
- Grey literature (ECDC annual epidemiological report methods notes, WHO/Europe CAESAR/GLASS technical notes, ECDC Atlas change logs, preprints) was not searched; agencies may state that earlier-year data are updated without quantifying it.
- Cusack 2019, Aupaix 2024 and several commentaries had no retrievable abstract, so their scope is inferred from titles only.
- Re-run the hunt before submission (reviewers; the log shows many 2026 records, so the field is moving).

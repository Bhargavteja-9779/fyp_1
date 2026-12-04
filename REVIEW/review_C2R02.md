# Review C2R02 - Novelty and prior art

Reviewer role: independent peer reviewer, novelty and prior art. Manuscript: "Published antimicrobial resistance surveillance estimates in Europe were mostly stable across annual releases" (manuscript_filled.md). Read: manuscript, supplementary Table S2, literature/ prior-art files, real_reviewer_patterns.md. No STATE/, benchmark/ or other REVIEW files were read.

## Summary of the paper
The authors retrieved every archived annual EARS-Net release from the ECDC Surveillance Atlas and compared each country x indicator x data-year first-release percentage resistant with the value in the latest (2025) release. 89.6% of retained cells were unchanged and 1.6% moved by more than 1 pp, below the self-set 10% threshold. Post hoc analyses locate the large revisions in older data years, releases up to 2021 and two P. aeruginosa indicators, partly matched to ECDC report footnotes. Trend class, map class and ranking assessments and a seven-model forecast evaluation (first-release vs revised data) are almost unaffected. The paper claims novelty as the first quantification of between-release revisions of EARS-Net estimates.

## My search (run 2026-12-03/04; Europe PMC REST, OpenAlex, Crossref)
Hit counts are total hits; I inspected the top 4-6 per query and any title containing revision/stability/vintage/release terms.

| # | Source | Query (abbreviated) | Hits |
|---|---|---|---|
| 1 | EPMC | ("EARS-Net" OR "European Antimicrobial Resistance Surveillance Network") AND (revision OR revised OR vintage OR "data release") | 300 |
| 2 | EPMC | AMR AND surveillance AND (vintage OR "real-time data" OR "revised data") AND forecast | 194 |
| 3 | EPMC | TITLE:("data revisions" OR "revisions to" OR "revised estimates") AND (surveillance OR notifiable) | 78 |
| 4 | EPMC | TITLE_ABS:("data vintage*") AND (health OR surveillance OR epidemic*) | 4 |
| 5 | EPMC | GLASS AND antimicrobial AND (revis* OR historical data OR resubmi* OR consistency OR data quality) | 12 |
| 6 | EPMC | (reporting delays OR retrospective updates OR backfill) AND AMR | 0 |
| 7 | EPMC | (first-reported OR provisional) AND revis* AND surveillance AND (accuracy OR reliability OR stability) | 2 |
| 8 | EPMC | WUENIC/immunization coverage AND (revis* OR successive) | 40 |
| 9 | EPMC | UNAIDS/HIV estimates AND (revis* OR successive rounds) | 54 |
| 10 | EPMC | tuberculosis AND WHO AND (revis* OR successive reports) | 4,454 (noise, nothing relevant in top 6) |
| 11 | EPMC | Global Burden of Disease AND (successive OR revisions OR between iterations) | 53 |
| 12 | EPMC | ECDC/EARS-Net AND "Surveillance Atlas" AND (compar* OR discrepan*) | 2 |
| 13 | EPMC | AMR AND (historical data OR past data) AND (revis* OR recalculat* OR restat*) | 1 |
| 14 | EPMC | (data revisions OR real-time data) AND (influenza OR COVID-19 OR dengue) AND (forecast* OR nowcast*) AND evaluat* | 18 |
| 15 | EPMC | (vintage OR real-time dataset) AND (mortality OR incidence) AND forecast* | 4 |
| 16 | EPMC | NHSN AND (revis* OR restat* OR rebaselin*) | 50 |
| 17 | EPMC | ESPAUR/UKHSA/PHE AND AMR AND (revis* OR retrospective) | 5 |
| 18 | EPMC | EARS-Net AND (data quality OR validation OR inconsistenc*) | 1 |
| 19 | EPMC | EARS-Net AND breakpoint* AND (trend* OR effect OR impact) | 0 |
| 20 | EPMC | P. aeruginosa AND EARS-Net AND (piperacillin OR combined resistance OR trend*) | 1 (unrelated ARIMA hospital paper) |
| 21 | EPMC | revisions AND (notifiable disease OR case counts OR surveillance data) AND (magnitude OR quantif*) | 3 |
| 22 | EPMC | revision AND (health/vital/mortality statistics) AND (preliminary OR provisional) | 21 |
| 23 | EPMC | GLOBOCAN AND (stability OR consecutive releases OR revisions OR between editions) | 11 |
| 24 | EPMC | GBD AND (estimates changed OR revisions) AND (version* OR iteration* OR round*) | 6 |
| 25 | EPMC | doi lookups (GLOBOCAN paper, State Cancer Profiles preprint, WUENIC 2024 revision paper) | 3 |
| 26 | OpenAlex | "stability of published surveillance estimates across data releases" | 80,775 (top hit: GLOBOCAN stability paper) |
| 27 | OpenAlex | "real-time versus revised surveillance data accuracy health statistics vintages" | 668 |
| 28 | OpenAlex | "revisions antimicrobial resistance surveillance data between annual reports EARS-Net" | 868 |
| 29 | OpenAlex | "forecasting with real-time data vintages evaluation health" | 7,859 (FRED-SD, Tang 2025) |
| 30 | OpenAlex | WHO UNICEF immunization estimates revisions between editions | 861 |
| 31 | OpenAlex | GLASS AMR data resubmission historical revisions | 4 (nothing) |
| 32 | OpenAlex | ECDC AMR data revised earlier years recalculated EARS-Net trend | 4 (nothing) |
| 33-36 | OpenAlex | TB/WHO estimate revisions; HIV/UNAIDS rounds; GBD round-to-round; Delphi versioned COVID indicators | 33,231 / 105 / 429 / 0 (nothing relevant in top 5) |
| 37-40 | Crossref | same four main phrasings as 26-28, 30 | 4.7M / 824k / 271k / 3.2M (ranking only; top hits GLOBOCAN stability, WUENIC 2024 revision paper) |
| 41 | Crossref | DOI-metadata check of 11 manuscript references (refs 11-13, 15, 20, 14, 22, 23, 26, 7, 49) | 11/11 resolve with matching titles and first authors |

Result: I did not find an EARS-Net, GLASS or national-AMR paper that quantifies between-release revisions, so the narrow claim survives. I did find the following that the manuscript neither cites nor discusses.

- Stability of GLOBOCAN Estimates Across Consecutive Releases: A Quantitative Benchmark for Global Cancer Epidemiology. Int J Cancer 2026, doi 10.1002/ijc.70773 (PMID 42839643). Paired 2022 vs 2024 releases, 185 countries, concordance and Bland-Altman, revision size related to development level. Same question ("users treat the difference between two releases as real change") for another health statistic.
- Cross-edition stability of GLOBOCAN gallbladder cancer estimates (Research Square preprint, doi 10.21203/rs.3.rs-10405040/v1).
- A versioned, analysis-ready archive of US State Cancer Profiles (medRxiv, doi 10.64898/2026.08.24.26361254): argues that overwritten prior estimates make revisions unrecoverable, the same archive-integrity concern the authors raise.
- WHO/UNICEF WUENIC literature on revised estimates (e.g. Vaccine 2026, doi 10.1016/j.vaccine.2026.128298, built on the 2024 revision); the revision behaviour of WUENIC, UNAIDS/Spectrum and WHO TB estimates is a recognised topic and is not cited.
- Real-time/vintage macro-forecasting literature beyond Croushore and Stark 2001 (e.g. Croushore 2011 J Econ Lit; FRED-SD 2022, doi 10.1016/j.ijforecast.2021.11.008).

## Check of novelty and positioning claims, one by one

1. Abstract: "We found no published quantification of how much they change in later releases." Narrowly true for EARS-Net on my searches. Unqualified wording invites the reader to think nothing comparable exists; see C2R02-01.
2. Intro: "In other surveillance streams first-reported values are routinely revised (22, 23)". Both references are weekly COVID-19 case or hospital backfill (reporting delay of incomplete counts). That is a different mechanism from re-publication of a proportion. Closer analogues (GLOBOCAN, WUENIC, population estimates) are missing; C2R02-01, -04.
3. Intro: "forecasts evaluated on revised data can appear more accurate ... (24)". Croushore and Stark 2001 is a real-time dataset paper. The claim needs a forecast-evaluation reference; C2R02-03.
4. Intro: "AMR forecasting studies (25-29) and EARS-Net trend analyses (30) have not, to our knowledge, examined whether their input data were later revised." Five forecasting papers and one S. aureus trend paper are a thin base for a universal statement; the paper never checks which release each study used; C2R02-05.
5. Intro: "In searches of PubMed, Europe PMC, OpenAlex and Crossref (Supplementary Table S2) we found no study ...". Table S2 contains only PubMed (51 rows) and Europe PMC (19 rows) queries; no OpenAlex or Crossref query appears; C2R02-02.
6. Discussion/limitations: "Our searches found no published analysis of the P. aeruginosa revisions". Table S2 contains no Pseudomonas or piperacillin query at all; C2R02-02.
7. Discussion: "Consistent with Jeffrey and colleagues (27), no model was more accurate than persistence". I checked the abstract: Jeffrey found a naive model most accurate on the European annual data. Description is correct, but it shows this finding is not new, and the forecasting arm (H2) adds little novelty beyond the vintage comparison.
8. Discussion: "results may not transfer to WHO GLASS ... or national systems". Honest, but no attempt was made to read GLASS, CAESAR, UKHSA ESPAUR or NHSN documentation on re-submission, as was done for ECDC; C2R02-07.
9. Discussion: "Such episodic recalculations differ from the continuous backfill of weekly infectious-disease reporting (22, 23)". Reasonable, but it means the cited "revision" literature is only loosely related and the paper's own positioning rests on analogy.

## Issues

**C2R02-01 (MAJOR) Closest prior art omitted; "no published quantification" framed too broadly.**
Location: Abstract Background; Introduction paragraph 2; Discussion.
Evidence: GLOBOCAN stability study (Int J Cancer 2026), GLOBOCAN gallbladder preprint, State Cancer Profiles versioned archive, WUENIC revision papers (searches 8, 23, 25-26 above). None is cited; the Introduction offers only COVID backfill (refs 22, 23) as "other streams".
Why it matters: a reader or editor who finds the GLOBOCAN paper will see that comparing two releases of a health statistic and relating revision size to country characteristics is an established design; the manuscript's novelty is then "first for EARS-Net/AMR", not "first quantification". Also these papers supply methods (Bland-Altman, concordance) and context for interpreting "stable".
Fix: add a short paragraph citing these and any WUENIC/UNAIDS/TB revision analyses; restate the claim as "to our knowledge, no study has quantified between-release revisions of AMR surveillance estimates"; add an explicit contribution statement (what differs: counts-based proportions, withdrawn cells, release-event concentration).
New analysis needed: no; literature update only.

**C2R02-02 (MAJOR) Search record does not support what the text says.**
Location: Introduction paragraph 2; Limitations; Supplementary Table S2.
Evidence: text says PubMed, Europe PMC, OpenAlex and Crossref were searched; S2 has 70 rows, all PubMed or Europe PMC, none OpenAlex or Crossref. No S2 query mentions Pseudomonas or piperacillin, yet Limitations asserts that "our searches found no published analysis of the P. aeruginosa revisions". Several S2 queries are irrelevant to revisions (scoring rules, FluSight, ESAC-Net consumption-resistance, 2030 targets, COVID ensemble forecasting); only about 15 target the claim. Hit counts of 955, 497 and 397 were screened only by top-ranked records; screening counts are admitted missing. Search date is a single day (2026-12-01) and the final manuscript is dated later; grey literature and GLASS/CAESAR/national reports are explicitly unsearched (prior_art_search.md).
Why it matters: "evidence of absence" is the paper's main positioning claim; a misdescribed and unscreened search is not reproducible and I found the GLOBOCAN item with a single OpenAlex title search.
Fix: either run and log OpenAlex and Crossref searches or delete them from the text; add Pseudomonas/piperacillin, GLOBOCAN-type "consecutive releases", WUENIC and "vintage" queries; record records screened and excluded (PRISMA-style counts); rerun the search just before submission and give the date; drop irrelevant queries from S2 or label them as background searches.
New analysis needed: yes, a repeat search.

**C2R02-03 (MODERATE) Vintage/real-time-data literature is represented by one dataset paper.**
Location: Introduction ("economic statistics ... vintages (24)"); Methods 2.6; Discussion paragraph 3.
Evidence: ref 24 (Croushore and Stark 2001) introduces the Philadelphia Fed real-time dataset; it is cited for the claim that forecasts evaluated on revised data can look more accurate. The real-time literature (e.g. Croushore 2011 "Frontiers of real-time data analysis"; FRED-SD 2022) and health examples (versioned Delphi-style repositories) are missing. The Discussion then cites ref 24 again as support ("in line with the vintage argument") for a pip-tazo difference whose confidence interval nearly touches zero (-0.41 to -0.004).
Why it matters: H2 is justified by an under-referenced argument, and a 6% MAE change on one tuning-exposed indicator is not support for it.
Fix: cite a forecast-evaluation source for the claim; soften "in line with the vintage argument" to "direction as expected, imprecise".
New analysis needed: no.

**C2R02-04 (MODERATE) Analogy to COVID backfill is mismatched and carries the weight of "other streams".**
Location: Introduction paragraph 2; Discussion paragraph 2.
Evidence: refs 22 and 23 concern reporting backfill of counts (Delphi data, Michigan COVID reporting 2020-2024); EARS-Net estimates are proportions from annual re-submissions with definition changes. Withdrawn cells, threshold changes and indicator redefinitions (the paper's own main findings) have no counterpart there.
Why it matters: it overstates the existing literature on "revision" while understating the closer analogues (C2R02-01), and it frames the paper as filling a gap in a literature it does not really belong to.
Fix: describe refs 22, 23 as reporting-delay literature; add release-to-release analogues; state in one sentence how this study differs.
New analysis needed: no.

**C2R02-05 (MODERATE) "Have not examined whether input data were later revised" is asserted, not shown.**
Location: Introduction paragraph 2.
Evidence: cited basis is five forecasting papers (25-29) and a single S. aureus trend paper (30). Other EARS-Net analyses are cited in the manuscript (6, 7, 8, 9) but not assessed; I also saw EARS-Net/ESAC-Net panel analyses in 2025-2026 (e.g. McSorley, Antibiotics 2025) not discussed. No evidence is given that these studies mixed releases, used a stated release, or reported data version.
Why it matters: this is the practical argument for the work. A small audit (how many EARS-Net analyses state the release used) would turn an assertion into a finding and would show whether the revision risk found here (P. aeruginosa, pre-2018 years) actually touches published analyses.
Fix: cite and tabulate 10-20 EARS-Net-based analyses with the release or download date they report; otherwise delete "have not examined" and say "do not report".
New analysis needed: yes, light literature audit.

**C2R02-06 (MODERATE) Motivating premise and contribution are weakly evidenced; the paper is a descriptive null/mostly-null result with partly reported mechanism.**
Location: Abstract first sentence; Introduction paragraph 1; Discussion paragraph 2.
Evidence: "used as soon as they appear" has no supporting citation (refs 6-13 use published data but nothing shows first-release use; the 2030-target papers use ECDC reports). ECDC states in its own report (ref 32) that the latest report supersedes earlier ones, so the existence of revisions is documented; the new content is the size. The Discussion concedes the P. aeruginosa mechanism is "unconfirmed" and the combined-resistance recalculation is "our inference".
Why it matters: novelty rests on magnitude only, and the interpretable finding (a documented definition change in 2020 data) is not new to ECDC readers.
Fix: state the contribution as magnitude and location of revisions, citing ECDC documentation as the reason revisions are expected; add one citation showing first-release use (e.g. a target-status paper that states the release) or remove the premise.
New analysis needed: no.

**C2R02-07 (MODERATE) Generalisation to GLASS and national systems is not examined, though the task framing implies it.**
Location: Limitations last sentence; Abstract Conclusions ("users should take time series from one current release").
Evidence: no search or reading of GLASS, CAESAR, UKHSA ESPAUR, NHSN or Nordic report documentation on historical data resubmission; ref 49 (EMRO implementation assessment) is the only GLASS evidence and concerns completeness, not revisions. Search 5, 31, 32, 17, 16 found nothing, which is itself a finding but is not reported as such.
Why it matters: the journal audience will read "AMR surveillance in Europe" as general; whether other systems publish versioned archives (so that this design is repeatable) determines the paper's methodological value.
Fix: add a short table of what each major AMR system documents about historical re-submission and archive availability, or restrict title and conclusions to ECDC EARS-Net.
New analysis needed: no (documentation check).

**C2R02-08 (MINOR) Reference accuracy and fit.**
Location: refs 15, 26, 36, 49, 30.
Evidence: all 11 DOIs I checked resolve with matching titles and authors, so no fabricated references. Fit problems: ref 36 (Hyndman and Khandakar, R forecast package) is cited for ARIMA, while Methods state analyses used Python (statsmodels); ref 15 is a laboratory testing evaluation, not a surveillance-trend study, cited for the 2019 redefinition; ref 26 is a short Studies in Health Technology and Informatics item described alongside full studies; ref 30 is a single-pathogen trend paper used as the example of "EARS-Net trend analyses" and also as a coverage reference.
Fix: cite the statsmodels/pmdarima implementation or say it follows the auto-ARIMA approach; replace or qualify ref 15; qualify ref 30.
New analysis needed: no.

**C2R02-09 (MINOR) Novelty inflation in the hypothesis set.**
Location: Introduction paragraph 3, H2.
Evidence: H2 (forecast evaluation on revised data) was untestable by the authors' own admission (locked periods "scarcely exposed"); forecasting results replicate Jeffrey 2020. Yet three of four section roadmap items present it as a main aim and the abstract devotes a third of the results to it.
Fix: present H2 as exploratory in the Introduction; shorten its weight in the Abstract.
New analysis needed: no.

## Why fewer than expected would not apply
I raise 2 MAJOR and 5 MODERATE issues. The core claim is not defeated by prior art: no AMR paper doing this exists on my searches, and references are genuine. The weaknesses are positioning, an inaccurately described search, and omitted close analogues.

## Scores (1-10)
- Novelty: 5 (new for EARS-Net/AMR; design is established elsewhere and effect is mostly null)
- Rigour: 6 (not my focus; search documentation 3)
- Statistics: 6 (not my focus)
- Reproducibility: 6 (code strong; literature search not reproducible as described)
- Clarity: 7
- Journal fit: 7

## Recommendation
Major revision (literature and positioning; no new data analysis required other than a repeat, documented search and optional release-audit).

# Review C1R02 (novelty and prior-art reviewer)

## Summary
The paper compares first-release EARS-Net country-level %R values (data years 2014-2024) with the 2025 release from the ECDC Surveillance Atlas. It finds that most retained estimates (89.6%) are unchanged and 1.6% change by more than 1 pp. Revisions concentrate in two P. aeruginosa indicators at two releases. Trend, map and ranking classes rarely change. Forecast evaluation on revised versus first-release data differs by at most 0.03 pp. Median minimum detectable year-on-year change is 5.4 pp. The central novelty claim is that no earlier study quantified between-release revisions of an AMR surveillance system.

## Prior-art check (fresh searches, run 2026-12-03; 40 queries)
Databases: PubMed E-utilities (pm), Europe PMC (epmc), OpenAlex (oa), Crossref (cr). Two calls failed (one Europe PMC timeout, one PubMed error) and are marked ERR. Hit counts are totals reported by the API. Crossref and OpenAlex free-text hit counts are not informative because their relevance search is unfiltered.

| # | DB | Query (abridged) | Hits |
|---|---|---|---|
| 1 | pm | (AMR OR EARS-Net) AND (revision* OR revised OR recalculat* OR data vintage) AND surveillance, tiab | 80 (top 8 irrelevant) |
| 2 | pm | EARS-Net AND (revised OR revision OR restated OR previously published OR historical data) | 2 (Colson 2019; Belgium pneumococcal penicillin breakpoint 2013) |
| 3 | pm | P. aeruginosa AND piperacillin* AND EARS-Net AND (breakpoint* OR trend break OR revised) | 0 |
| 4 | pm | "minimum detectable" AND AMR AND surveillance | 0 |
| 5 | pm | forecast* AND AMR AND (persistence OR naive OR random walk OR benchmark) | 5 (none relevant) |
| 6 | pm | "combined resistance" AND (EARS-Net OR ECDC) AND (definition OR redefin*) | 0 |
| 7 | pm | GLASS AND (revision* OR data quality OR consistency OR year-to-year) | 718 (noise: "GLASS" matches the material) |
| 8 | pm | NHSN OR CDC AR Threats AND (revised OR revision OR data revision) | 17 (only NHSN CAUTI definition-change paper 28330520 is on topic) |
| 9 | pm | surveillance AND (data revisions OR revised data OR real-time data) AND (reporting delay OR vintage) AND resistance | 0 |
| 10 | pm | (signal-to-noise OR statistical power OR detect* change) AND AMR AND annual AND country | 1 (irrelevant) |
| 11 | pm | EARS-Net AND (reproducib* OR data quality OR comparability OR reliab*) | 6 (Sergounioti 2026, Colson 2019; none on revisions) |
| 12 | pm | AMR AND surveillance AND (Surveillance Atlas OR ECDC atlas) AND (change* OR methodolog*) | 1 (irrelevant) |
| 13 | pm | AMR AND time series AND forecast* AND (Europe OR EARS-Net) AND (ARIMA OR exp. smoothing OR ML) | 0 |
| 14 | pm | EUCAST AND (susceptible, increased exposure OR intermediate) AND surveillance AND (trend* OR resistance percentage) | 4 (22925456, 2012, breakpoint changes and E. coli bacteraemia surveillance) |
| 15 | epmc | ABSTRACT EARS-Net AND (revision OR revised OR recalculated OR vintage) | 0 |
| 16 | epmc | EARS-Net AND (data revisions OR historical revisions OR restated OR retrospective changes) | 0 |
| 17 | epmc | "minimum detectable change" AND AMR AND surveillance | ERR (timeout) |
| 18 | epmc | AMR AND forecast* AND (real-time OR vintage) AND "revised data" | 2 (irrelevant) |
| 19 | epmc | P. aeruginosa AND piperacillin AND EARS-Net AND (trend OR decrease OR decline) | 186 (none on the 2019 revision; top 8 are single-centre studies) |
| 20 | epmc | (EARS-Net OR ECDC) AND "combined resistance" AND Pseudomonas | 108 (no paper on the indicator definition) |
| 21 | oa | EARS-Net data revisions between releases | 14,383 (noise) |
| 22 | oa | revisions of AMR surveillance estimates between annual releases | 4,280 (nothing on topic) |
| 23 | oa | forecasting AMR EARS-Net persistence baseline | 108 (nothing new) |
| 24 | oa | minimum detectable change AMR surveillance year-on-year | 35,278 (top results: Cornaglia 2004 European recommendations; no MDC paper) |
| 25 | oa | real-time versus revised data forecast evaluation surveillance annual | 21,819 (top results include a 2026 Japan influenza preprint, "surveillance data release histories", 10.64898/2026.10.09.26364706) |
| 26 | oa | P. aeruginosa pip-tazo resistance Europe trend EARS-Net 2019 breakpoint | 272 (nothing on topic) |
| 27 | cr | EARS-Net revisions data release AMR | 4,702,349 (noise; McSorley ESAC/EARS-Net analyses) |
| 28 | cr | AMR surveillance estimates revised between releases | 3,853,762 (noise) |
| 29 | cr | AMR forecasting naive persistence benchmark EARS-Net | 1,520,470 (noise; Sergounioti 2026) |
| 30 | pm | AMR AND (forecast* OR predict*) AND surveillance AND Europe* AND (ARIMA OR time series) | 3 (China 2025, 40655330; AWaRe ARIMA 2025) |
| 31 | pm | "breakpoint changes" AND surveillance AND resistance AND impact | 2 (22925456; SENTRY 25371693) |
| 32 | pm | (GBD OR Global Burden of Disease) AND revis* AND estimates AND AMR | 0 |
| 33 | pm | "data revisions" AND surveillance AND (public health OR infectious) | ERR |
| 34 | pm | AMR AND (nowcast* OR backfill OR reporting delay*) | 0 |
| 35 | pm | EARS-Net AND P. aeruginosa AND piperacillin* | 0 |
| 36 | pm | (CI OR sampling variation OR random variation) AND (EARS-Net OR resistance surveillance) AND trend* AND (power OR detect*) | 3 (irrelevant) |
| 37 | oa | surveillance data vintages revisions AMR percentages ECDC | 0 |
| 38 | oa | ECDC Surveillance Atlas EARS-Net archived releases comparison | 18 (none on topic; Wellcome Open Res industry AMR vs GLASS comparison) |
| 39 | oa | forecasting AMR Europe time series persistence no better than | 2,578 (Frontiers Microbiol 2023, 10.3389/fmicb.2023.1160224; Cell Genomics 2026, 10.1016/j.xgen.2026.101273) |
| 40 | oa | power to detect changes in resistance proportions national surveillance sample size isolates annual | 3,677 (Cornaglia 2004; BSAC survey methods 2008, 10.1093/jac/dkn349) |
| 41 | oa | P. aeruginosa combined resistance indicator EARS-Net definition change | 823 (nothing on topic) |
| 42 | oa | real-time data vintage AMR forecast evaluation first release | 65 (nothing on topic) |

Verdict. The core claim survives. I found no study that quantifies between-release revisions of EARS-Net, GLASS, CDC AR or national AMR aggregates. I found no study of the P. aeruginosa piperacillin-tazobactam or combined-resistance trend breaks, and none that reports minimum detectable change for AMR surveillance. The searches do show gaps in how the claim is worded and in the surrounding literature, listed below. The search blind spots are grey literature, which my tools cannot reach (ECDC annual epidemiological reports, Atlas release notes, ECDC/WHO technical notes), and the fact that titles and abstracts do not mention revisions that are only noted inside methods text.

## Novelty sentences checked
1. Abstract: "whether they change in later releases has not been measured." This is an unqualified universal claim. It rests on database searches only, and the Limitations section admits the grey literature was not searched. Rephrase as "we found no published quantification". See C1R02-01.
2. Introduction: "To our knowledge, no study has quantified how EARS-Net estimates change between releases (searches in Supplementary Table S2)." This is acceptable in form. It is limited to EARS-Net, which is correct. The same sentence should say that the equivalent question for GLASS, CDC AR and national systems was searched and what was found. See C1R02-06.
3. Introduction: "AMR forecasting studies using European (22-24) and global (25) data have been evaluated retrospectively on a single data series." This is a field-wide generalisation based on four papers. Several AMR forecasting papers were missed (C1R02-03). I cannot verify the "single data series" claim for them from titles.
4. Introduction: "detectable changes are not reported alongside EARS-Net figures." The statement is probably true. The prior art on sample-size and detectable-difference design for AMR surveillance is not cited (C1R02-05).
5. Discussion: "Consistent with Jeffrey ... no model was more accurate than persistence", and "AMR forecasting studies could adopt the same practice" of a naive baseline. This recommendation is based on four to five papers. The newly found forecasting papers (C1R02-03) should be checked before this is said.
6. Discussion: "Such episodic revisions differ from the continuous backfill typical of weekly infectious-disease reporting (19, 20)". This is fine as a contrast.
7. The 2019 P. aeruginosa piperacillin-tazobactam revision is interpreted as a downward revision. The manuscript never states whether the 2019 EUCAST piperacillin-tazobactam breakpoint change for P. aeruginosa is a candidate cause, although it cites EUCAST refs 14, 15 only for the "I" redefinition. My searches (queries 3, 19, 26, 35) found no paper discussing the revision. The paper should state this as an absence and name the breakpoint change as a hypothesis, not leave the reader to infer it. See C1R02-02.

## Issues

### C1R02-01 MODERATE. Absolute novelty wording in the abstract
Location: Abstract Background ("has not been measured"); Limitations ("Novelty is claimed on the basis of database searches; grey literature ... was not systematically searched").
Evidence: The abstract states an absolute. The limitations section undercuts it. Table S2 has no grey-literature query (no ECDC annual epidemiological report, Atlas release notes, WHO technical documents, Google Scholar, Embase, Scopus or Web of Science). ECDC reports commonly carry text on data differing from earlier publications, which would be evidence that revisions have been described, if not quantified.
Why it matters: A reviewer who finds one ECDC note can call the claim false. Frontiers editors check novelty claims.
Fix: Change the abstract to "we found no published quantification of whether they change". Run and report at least one grey-literature pass (ECDC Atlas "data release notes", ECDC annual epidemiological reports 2019-2024 methods sections) and say what it found. Add a one-line list of databases not searched.
New analysis needed: no (a literature check only).

### C1R02-02 MODERATE. Missing prior work on breakpoint and definition changes altering surveillance series
Location: Introduction paragraph 2 (refs 14-17); Discussion paragraph 2.
Evidence: Not cited: PMID 22925456 (2012, "Clinical breakpoint changes and their impact on surveillance of antimicrobial resistance in Escherichia coli causing bacteraemia"); PMID 25371693 (2014, SENTRY, effects of breakpoint changes on carbapenem susceptibility rates); PMID 22677465 (2013, Belgium, benzylpenicillin in invasive pneumococcal disease, effect of altering clinical breakpoints). The last is directly relevant to the S. pneumoniae penicillin series that the paper reports as withdrawn after a change in published measure. None of these appears in the manuscript or in literature/*.
Why it matters: These are the closest published quantifications of a definition change moving a surveillance resistance series. They show that the question of "series changed by a definitional step" has precedent, which narrows the novelty and gives the P. aeruginosa and S. pneumoniae findings a comparator. Their omission also weakens the piperacillin-tazobactam interpretation.
Fix: Cite them in Introduction paragraph 2 and Discussion paragraph 2. State that those studies re-interpreted raw isolate data within one centre or programme, while this study measures changes in what a surveillance system republished. State the 2019 EUCAST piperacillin-tazobactam change as a hypothesis, flagged as untested.
New analysis needed: no.

### C1R02-03 MODERATE. AMR forecasting literature incompletely covered
Location: Introduction ("AMR forecasting studies ... (22-25) ... single data series"); Discussion paragraph 3.
Evidence: Fresh hits not in the manuscript or the literature folder: Frontiers in Microbiology 2023, "Predicting antimicrobial resistance of bacterial pathogens using time series analysis" (10.3389/fmicb.2023.1160224); PMID 40655330 (2025), "Prediction Methods for Antimicrobial Resistance Trends in China"; Cell Genomics 2026 (10.1016/j.xgen.2026.101273) on forecasts to 2050; Wellcome Open Research 2024 (10.12688/wellcomeopenres.21181.2) on industry AMR data compared with GLASS. I could only see titles. Their evaluation designs (data versions, baselines) need to be read.
Why it matters: "AMR forecasting studies have been evaluated on a single data series" and "AMR forecasting studies could adopt [a naive baseline]" are claims about the field. If any of these papers already includes a persistence baseline, or already reports on revised data, the claims are wrong.
Fix: Read the four papers. Either cite them and state what baseline and data version each used, or limit the claims to the four studies cited. Add the persistence-baseline comparison to Table S2 as a search.
New analysis needed: no.

### C1R02-04 MODERATE. Vintage-aware evaluation prior art outside AMR is thin and may be dated
Location: Introduction (refs 19-21); Discussion paragraph 2-3 (refs 34-40).
Evidence: Query 25 returned a 2026 preprint on influenza forecasting that explicitly accounts for surveillance data release histories (10.64898/2026.10.09.26364706). The macroeconomic real-time data literature is represented only by Croushore and Stark 2001. Other standard real-time forecast-evaluation work (for example Croushore 2011 review; Clements and Galvão on forecasting with vintages) is known to me from background knowledge, not from my searches, so I mark it as unverified.
Why it matters: H2 is framed as testing whether data vintage affects forecast evaluation. The paper should say that this is established in economics and in epidemic nowcasting, and that the AMR finding is a null that is expected given the low revision rate. The paper partly does so ("expected when revisions are this rare"). The abstract and Introduction still imply a gap.
Fix: Add one sentence and two to three references on real-time forecast evaluation (economics review, and the Japan preprint flagged as not peer reviewed if used). Move H2 into the Discussion as "confirmatory check" language in the Introduction.
New analysis needed: no.

### C1R02-05 MODERATE. Minimum-detectable-change prior art not cited and novelty not bounded
Location: Introduction paragraph 3; Section 3.5; Discussion paragraph 4; Table S5.
Evidence: Only Kalanxhi 2021 (ref 27) is cited. Queries 24 and 40 surface the European recommendations for AMR surveillance (Cornaglia 2004, 10.1111/j.1198-743x.2004.00887.x) and BSAC survey statistical methods (10.1093/jac/dkn349), both of which discuss sample size and detectable differences. My searches for "minimum detectable" with AMR returned 0 PubMed hits (queries 4, 17 failed or empty). The concept itself (two-proportion power, least significant change) is textbook. The manuscript does not claim the formula as new, but the Introduction sentence implies a gap that is a matter of reporting practice, not of method.
Why it matters: A reader may take the 5.4 pp figure as a methodological contribution. It is a descriptive application of standard power calculations to EARS-Net sample sizes.
Fix: Cite Cornaglia 2004 and the BSAC methods paper. State explicitly that the calculation is standard and the contribution is its application to published EARS-Net sample sizes. Say that ECDC's own trend tests over several years address a different question than the year-on-year comparison here.
New analysis needed: no.

### C1R02-06 MODERATE. Search strategy does not support the broader surveillance-system framing
Location: Supplementary Table S2 (71 rows); Methods; Discussion limitations ("WHO GLASS ... national systems").
Evidence: Table S2 has 3 rows mentioning GLASS, 4 mentioning CDC, 0 for NHSN, 0 for GBD/Global Burden, and no non-PubMed/Europe PMC source (no Embase, Scopus, Web of Science, Google Scholar). The manuscript cites no work on revisions in US (CDC AR Threats, NHSN), GLASS or GBD/GRAM-type modelled estimates. My queries 7, 8, 32 returned nothing relevant for these systems (GBD and revision query: 0 hits; NHSN: one definition-change paper, 28330520, on CAUTI, not AMR).
Why it matters: The title and Conclusions imply that the paper speaks to "published AMR surveillance estimates". Evidence for non-EARS-Net systems is absent. The searches do not show that the question has not been studied elsewhere.
Fix: Either narrow the title and Conclusions to EARS-Net, or add GLASS, NHSN, CDC AR Threats and GBD/GRAM revision queries to Table S2 and report them. Add one sentence: modelled estimates such as GBD/GRAM are recomputed in each round (cite Murray 2022 and Naghavi 2024, already refs 1-2) and are a different kind of revision.
New analysis needed: no.

### C1R02-07 MINOR. Gap statement for P. aeruginosa not reported as a search result
Location: Section 3.2 and Discussion paragraph 1 ("what appears to be a redefinition").
Evidence: Queries 3, 6, 19, 20, 26, 35, 41 found no paper on the P. aeruginosa piperacillin-tazobactam revision or on the combined-resistance definition.
Why it matters: This absence supports the "apparent redefinition" language and the recommendation to check ECDC documentation, but is not stated.
Fix: Add one sentence to Section 3.2 or the limitations: "We found no published description of these changes (Table S2)", and add the queries to Table S2. Contact ECDC or obtain release notes to settle the cause, as the Discussion itself concedes.
New analysis needed: no.

### C1R02-08 MINOR. Table S2 reports "relevance" ordering and no hit counts per screened title
Location: Supplementary Table S2.
Evidence: Table S2 lists date, database, query and hits. It does not state how many records were screened or which were excluded. All queries are dated 2026-12-01.
Why it matters: A reader cannot check whether relevant papers (such as the three in C1R02-02) were seen and rejected.
Fix: Add a column for records screened and reasons for exclusion, or state that only the first 20 results per query were screened.
New analysis needed: no.

## Scores (1-10)
- Novelty: 6. The revisions census is new in my searches. It is a descriptive reliability study with a mostly null result, and the forecasting and MDC parts are applications of standard methods.
- Rigour: 6
- Statistics: 6
- Reproducibility: 7
- Clarity: 7
- Journal fit: 7

## Recommendation
Major revision. Prior-art problems are fixable by rewording and about 8 to 10 added references, plus a grey-literature check; none is fatal. This review raises 6 MAJOR+MODERATE issues (all MODERATE; I found nothing that makes the novelty claim false).

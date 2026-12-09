# Review C3R02 (novelty and prior art)

Manuscript: "Published antimicrobial resistance surveillance estimates in Europe were mostly stable across annual releases" (Frontiers in Public Health, Original Research). Role: novelty and prior art; are the literature, the novelty claim and the citations correct and used for what they support.

## Summary of the paper (my words)
The authors download every archived annual EARS-Net release from the ECDC Surveillance Atlas, compare each country-pathogen-drug-year percentage at its first release with the 2025 release, and report that about 90% of values never changed, 1.6% moved by more than 1 percentage point, and a further 5.3% lost their published percentage. Large changes cluster in two *P. aeruginosa* indicators at the 2019 and 2021 releases and are attributed (without confirmation) to EUCAST breakpoint requirements and an inclusion-rule change. Trend, map and ranking assessments rarely change, and a forecast-evaluation hypothesis (first-release versus revised data) is declared inconclusive because the test periods were barely revised. The stated novelty is that "we found no published quantification" of such revisions for AMR surveillance.

## Independent literature checks I ran (Europe PMC, OpenAlex, Crossref, 9 Dec 2026)
- I found no paper that quantifies release-to-release revisions of EARS-Net, GLASS or CAESAR percentages. Searches combining AMR/EARS-Net with revision, vintage, "previous release" and "data revisions" returned only the non-AMR revision papers already cited (Tang 2025, 10.1371/journal.pcbi.1013709; Niu 2026, 10.1093/aje/kwag170). The narrow absence claim therefore survives my check. What does not survive is the way it is documented and positioned (C3R02-01, -02, -04, -06, -10).
- Relevant prior work I found that the manuscript does not cite:
  - Croushore 2011, "Frontiers of Real-Time Data Analysis", J Econ Lit, 10.1257/jel.49.1.72 (the standard review of vintage-based evaluation; the manuscript cites only the 2001 data-set paper).
  - Mankiw & Shapiro 1986, "News or Noise? An Analysis of GNP Revisions", NBER w1939, 10.3386/w1939 (the standard framework for deciding whether a first release is an unbiased, noisy or "news" forecast of the later value).
  - OECD revision-analysis guidance, e.g. "Undertaking Revisions and Real-Time Data Analysis using the OECD Main Economic Indicators Original Release Data and Revisions Database", 10.1787/146528313656.
  - Beesley, Osthus, Del Valle 2022, "Addressing delayed case reporting in infectious disease forecast modeling", PLoS Comput Biol, 10.1371/journal.pcbi.1010115.
  - Brooks et al. 2018, "Nonmechanistic forecasts of seasonal influenza with iterative one-week-ahead distributions", PLoS Comput Biol, 10.1371/journal.pcbi.1006134 (this appears in the authors' own prior-art search file but not in the reference list).
  - Kamarthi et al., "Back2Future: Leveraging Backfill Dynamics for Improving Real-time Predictions in Future", arXiv 10.48550/arxiv.2106.04420.
- Citations I verified as correct and supportive: Jeffrey 2020 (abstract states that a naive model was the most accurate for the European annual data); GLOBOCAN stability, ijc.70773 (62.4% of country-cancer-sex cells revised by more than 10%); Kalanxhi 2021 (clustered CI methods are better than independence-based intervals); Sergounioti 2026 (abstract only; see -10). DOIs for refs 11, 12, 13, 20, 22, 23, 52, 53, 54 resolve (ref 12 resolves in OpenAlex but not yet in Crossref).

## Issues

### C3R02-01 (MAJOR) The prior-art absence claim is stated in the Abstract and Introduction but is not documented well enough to bear that weight
- Location: Abstract Background ("We found no published quantification"); Introduction last sentences of paragraph 2; Discussion limitations ("Our searches found no published analysis of the P. aeruginosa revisions, and search screening counts were not recorded"); Supplementary Table S2; literature/prior_art_search.md.
- Evidence: Table S2 lists queries with raw hit counts only. Two Crossref rows return 8,905,508 and 1,412,611 hits, which are relevance-ranked noise and cannot support absence of anything. Other rows return 96, 178, 397, 955, 1,144 and 199 (WUENIC) hits with no record of how many were screened or by whom. prior_art_search.md states that only titles and abstracts were read, that zero-hit queries are not logged, and that grey literature (ECDC method notes, WHO/Europe CAESAR and GLASS technical notes, Atlas change logs, preprints) was not searched. The claim covers "EARS-Net or other AMR surveillance estimates" (Introduction), but I find no query targeting UKHSA/ESPAUR, US NHSN/CDC, GLASS reports or national systems. The limitation sentence itself concedes that screening counts were not recorded.
- Why it matters: absence of prior work is the paper's main novelty claim, and it appears in the Abstract. A reader cannot reproduce or audit it. A revision analysis buried in the methods of a descriptive report would be invisible to title/abstract searching.
- Fix: (a) Change the Abstract and Introduction wording to "we did not identify" and limit it to EARS-Net and ECDC. (b) Drop or footnote the two Crossref rows. (c) Report, for each retained query, the number screened (e.g. top 50 by relevance) and the inclusion rule, in a short flow diagram or table. (d) Add searches in GLASS, CAESAR, ESPAUR, NHSN and national reports, and a citation-chaining step from Tang 2025, Niu 2026 and the GLOBOCAN paper. (e) State that grey literature was searched only for ECDC reports.
- New analysis needed: no (literature work only).

### C3R02-02 (MAJOR) The manuscript invokes "official statistics" as prior art but ignores that field's standard revision-analysis framework, so the metrics are ad hoc and the novelty is positioned against the wrong benchmark
- Location: Introduction (refs 24-26); Methods 2.3-2.4 (definitions, 1 pp and 10% thresholds "set by the authors without an external benchmark"); Discussion.
- Evidence: The only official-statistics citations are De Castro 2013 (fiscal data) and Croushore & Stark 2001. Revision analysis in official statistics has a settled vocabulary and tests: mean revision, mean absolute revision, root-mean-square revision, signal-to-noise ratio, and the news-versus-noise regression (Mankiw & Shapiro 1986, 10.3386/w1939; OECD revisions databases, 10.1787/146528313656; Croushore 2011, 10.1257/jel.49.1.72). The manuscript reports the mean revision (-0.022 pp) and exceedance proportions only. It never tests whether first releases are efficient (revision uncorrelated with the first-release value) or whether revisions are predictable from the first-release level, size of denominator or indicator, which is exactly what the abandoned mixed model (Supplementary Table S3) tried to do.
- Why it matters: without the standard metrics, "mostly stable" has no external yardstick and cannot be compared with other statistical systems. The 1 pp and 10% thresholds are acknowledged to be arbitrary. A methods-literate reviewer in public health or economics will ask why the established framework was not used.
- Fix: cite the three sources above; add a compact table of mean revision, mean absolute revision, RMS revision and noise-to-signal ratio (overall, by indicator, and for the two P. aeruginosa indicators separately), plus a news/noise regression of the revision on the first-release value with cluster-robust errors; justify the thresholds with reference to this literature or state plainly that they are conventions.
- New analysis needed: yes, minor and inexpensive (computed from existing cell-level data). Label as post hoc.

### C3R02-03 (MODERATE) Ref 26 (Croushore & Stark 2001) does not support the directional claim attached to it
- Location: Introduction ("forecasts evaluated on revised data can appear more accurate than they were when made (26)"); Discussion ("pointed in the direction predicted by the vintage argument (26)").
- Evidence: ref 26 is the description of the real-time data set. The review literature (Croushore 2011, 10.1257/jel.49.1.72) shows that forecast evaluation and model ranking can depend on the data vintage used; it does not establish that revised data systematically make forecasts look more accurate. The manuscript's H2 is two-sided ("changes measured accuracy or model ranking"), yet the Discussion treats a lower MAE under revised data as "the direction predicted", which gives a post hoc, unadjusted subgroup result (pip-tazo, persistence, -0.20 pp, CI -0.41 to -0.004) extra support.
- Why it matters: a citation is used to lend directional authority it does not carry, in the paragraph interpreting the only positive forecasting signal.
- Fix: cite Croushore 2011 for vintage sensitivity; rephrase the Introduction to "can differ"; delete "predicted by the vintage argument" or state the direction was not pre-specified.
- New analysis needed: no.

### C3R02-04 (MODERATE) The epidemic-forecasting backfill and real-time-evaluation literature is cited too thinly; non-AMR work already tested the analogue of H2 and is not compared
- Location: Introduction paragraph 2 (refs 22, 23, 44-47); Discussion paragraph on forecasting.
- Evidence: the reference list contains Tang 2025 and Niu 2026 (backfill characterisation) and nowcasting papers (44-47), but not Beesley 2022 (10.1371/journal.pcbi.1010115), Brooks 2018 (10.1371/journal.pcbi.1006134) or Back2Future (10.48550/arxiv.2106.04420), which examine forecast performance on real-time versus finalised data in influenza and COVID-19. The authors' own literature/prior_art_search.md lists Brooks 2018, Reich 2019 and Amaral 2025 among adjacent work, but the manuscript drops Brooks and Amaral. The Discussion does not say what the null/inconclusive H2 result adds to, or contradicts in, that literature.
- Why it matters: the claim that AMR forecasting studies "have not, to our knowledge, examined" data revisions implies a gap, but the methodological question (does evaluating on revised data change conclusions?) has precedent. Novelty should be stated as "first application to AMR surveillance" and the literature should frame expectations (revision size relative to forecast error).
- Fix: add and discuss these papers in one paragraph; state expected effect sizes from that literature versus the positive-control detection limits already computed.
- New analysis needed: no.

### C3R02-05 (MODERATE) Mechanism citations for the breakpoint explanation are mismatched with what they show
- Location: Introduction (ref 14 for "redefined the intermediate category ... in 2019", refs 16-18); Discussion (refs 14, 16-18 for the pip-tazo revision); Results 3.2.
- Evidence: ref 14 (Kahlmeter, CMI 2017;23:894) is titled "EUCAST proposes to change the definition ... of 'Intermediate'", i.e. a 2017 proposal, not the 2019 implementation. Refs 16-18 concern pneumococcal penicillin in Belgium, carbapenems in Enterobacterales (SENTRY) and E. coli in the Netherlands. None concern *P. aeruginosa* or piperacillin-tazobactam, and none show a surveillance archive retrospectively recalculating already published years, which is the mechanism the manuscript needs (the cited studies show laboratories reporting differently from the change date forward).
- Why it matters: the Discussion presents the breakpoint coincidence as "explaining part of this pattern" with ref support, but the support is for a different phenomenon. The manuscript does admit the mechanism is unconfirmed, but the citations still imply more than they show.
- Fix: cite the EUCAST breakpoint tables v9.0 (2019) or a source documenting implementation; cite 16-18 only as "breakpoint changes alter prevalence going forward"; add one sentence that none documents retrospective recalculation.
- New analysis needed: no.

### C3R02-06 (MODERATE) The closest design precedent (GLOBOCAN stability) is used once for a single number and never as a benchmark; "mostly stable" has no external comparator
- Location: Introduction (ref 24); Discussion; Results 3.1 (relative-change margins).
- Evidence: ref 24 reports that 62.4% of country-cancer-sex cells moved by more than 10% between releases, and that revision size falls with development level. The manuscript's own result for the same relative margin is 1.7% of cells (">10% of the first-release value"), a ready-made contrast that is never made. The HDI-gradient finding in ref 24 is the direct analogue of the abandoned revision-correlates model and is not discussed. The manuscript also does not note that GLOBOCAN estimates are modelled while EARS-Net values are reported laboratory proportions, which limits comparability.
- Why it matters: an audit of revisions needs a comparator to justify "stable"; the authors have one and do not use it, and the 10% threshold in H1 looks anchored to it without saying so.
- Fix: add a Discussion paragraph contrasting the two systems (observed laboratory proportions versus modelled estimates; 1.7% versus 62.4% at the 10% relative margin) with the caveat on comparability; state whether H1's 10% was informed by it.
- New analysis needed: no.

### C3R02-07 (MINOR) Cochran-Armitage trend test cited to Armitage 1955 only
- Location: Methods 2.5 (ref 38).
- Evidence: the test is conventionally credited to Cochran (1954) and Armitage (1955); ref 38 gives only the latter. More importantly, the text correctly says the emulation does not reproduce ECDC's own method but gives no citation for what ECDC actually uses, so the reader cannot judge the emulation gap.
- Fix: add Cochran 1954 and the ECDC methods source for trend classification.
- New analysis needed: no.

### C3R02-08 (MODERATE) The mechanism attribution rests on ECDC documents that were not obtained or not readable, and this is not reflected in the strength of the prose
- Location: Results 3.2; Discussion paragraph 2; Limitations ("one annual report could not be read and the EARS-Net reporting protocol was not located"); literature/ecdc_documentation_check.md.
- Evidence: the documentation check records that the AER 2022 PDF was corrupt/unreadable and that no 2021 annual epidemiological report page was found. The 2021 release is the second dominant event (167 of 190 combined-resistance cells changed), and AER 2022 is the report most likely to describe the inclusion-rule change and any recalculation of earlier years. The Results nevertheless state that the rule change "changed from complete results for at least three antimicrobial groups to all five" and the Discussion says "ECDC documentation explains part of this pattern", while earlier-year recalculation is "our inference".
- Why it matters: this is the paper's main substantive finding about causes, and the primary source for it is missing. A reader may assume the silence of the documents ECDC published is complete.
- Fix: re-obtain AER 2022 (alternative URL, Internet Archive, direct request to ECDC) and the EARS-Net reporting protocol, or tone "explains" down to "is consistent with"; email ECDC to ask directly about recalculation at the 2019 and 2021 releases and report the answer or state that it was requested.
- New analysis needed: no.

### C3R02-09 (MINOR) Several citations are peripheral and add length rather than support
- Location: Introduction paragraph 1 (refs 8-11, 13), paragraph 2 (ref 21), Discussion closing (refs 53, 54), Limitations (ref 52).
- Evidence: consumption-resistance ecology (8-10), national consumption targets (11) and a Lancet Regional Health commentary (13) do not bear on data revision. Ref 52 (GLASS-AMR in the Eastern Mediterranean Region, a single regional assessment) is used for a general claim that GLASS completeness and quality vary.
- Fix: trim or replace with sources that document the specific point (GLASS data-quality reports).
- New analysis needed: no.

### C3R02-10 (MODERATE) The statement that AMR forecasting and trend studies "have not examined whether input data were later revised" rests on abstracts, not methods
- Location: Introduction (refs 27-32); literature/prior_art_search.md ("Only title/abstract/metadata were read; no full texts").
- Evidence: five forecasting papers and one trend analysis are classified as not addressing revisions from their abstracts and metadata. The Sergounioti record has only an abstract describing "cumulative" EARS-Net series; whether the series was assembled from several releases (which would bear directly on this paper's question) cannot be determined from it. Colson 2019, Alvarez-Uria 2018, Kim 2023 and Jeffrey 2020 also state their data sources and vintage in the methods.
- Why it matters: this sentence is the justification for the H2 hypothesis; if any of these used mixed vintages, or acknowledged revisions, the gap is smaller than stated.
- Fix: read the methods of refs 27-32 and report data source, download date and release vintage for each (a small table in the supplement); reword to "none of the six describes the data version" if confirmed.
- New analysis needed: no.

## Scores (1-10)
- Novelty: 5. The absence-of-prior-work claim holds in my own searches, and the question is useful, but the contribution is a descriptive audit of one archive with a largely null result, and the positioning against official-statistics and backfill literature is thin.
- Rigour: 5
- Statistics: 5
- Reproducibility: 7
- Clarity: 5 (very dense Results, many post hoc layers)
- Journal fit: 6

## Recommendation
Major revision. The core claim of no prior quantification is plausible and I could not falsify it, but its documentation does not meet the standard needed for a novelty claim placed in the Abstract; the standard revision-analysis literature and the closest design precedent are missing or unused; and several citations are used for things they do not show. I raised 7 MAJOR+MODERATE issues (2 MAJOR, 5 MODERATE) and 2 MINOR.

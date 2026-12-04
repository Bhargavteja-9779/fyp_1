# Claim-level citation check (summary)

**Method and scope.** This check is abstract-based: for each (sentence, reference) pair the reference's abstract was retrieved (PubMed/NCBI E-utilities, Europe PMC, Crossref, OpenAlex; some from the session cache) and compared with the claim. ECDC report references (ecdc_*) were judged from the verbatim quotes in literature/ecdc_documentation_check.md, and ecdcatlas from its URL and context. Where no abstract could be retrieved the pair is UNCHECKABLE; no abstract content was invented. Full texts were not read.

**Date:** 2026-12-04. **Text covered:** manuscript/build/manuscript_filled.md as of commit 7613015 (all citing sentences re-checked; the previous claim_check.csv was superseded).

**Pairs checked:** 79 (31 citing sentences). Reference numbers follow manuscript/build/citation_order.json.

## Verdict counts

| Verdict | Count |
|---|---|
| SUPPORTS | 67 |
| PARTIAL | 5 |
| DOES NOT SUPPORT | 1 |
| UNCHECKABLE | 6 |

## Non-SUPPORTS items

### Ref 4 (simonsen2018): PARTIAL
- Section: 1 Introduction
- Sentence: The European Antimicrobial Resistance Surveillance Network (EARS-Net), coordinated by the European Centre for Disease Prevention and Control (ECDC), publishes each year the percentage of resistant invasive isolates per country, pathogen and antimicrobial group (4, 5).
- Reason: Retrieved abstract (OpenAlex, 503 characters, an editorial entitled "Antimicrobial resistance surveillance in Europe and beyond") states only that AMR is a serious threat and that systemic infections by ESBL Enterobacteriaceae and MRSA have about double the mortality. It does not describe EARS-Net or its annual publication of %R per country, pathogen and group.
- Fix: Cite ecdcatlas and an ECDC annual report (for example ecdc_aer2023 (36)) for this sentence and drop (4), or cite (4) only where the sentence needs a general statement on AMR surveillance in Europe.

### Ref 11 (hogberg2026): PARTIAL
- Section: 1 Introduction
- Sentence: They also accompany monitoring of nationally adopted consumption and stewardship targets (11) and of the EU 2030 targets, which are expressed as incidence of resistant bloodstream infections (12, 13).
- Reason: Abstract is a survey of 67 nationally adopted antimicrobial consumption (AMC) and stewardship targets in 16 EU/EEA countries and notes monitoring frameworks. It does not say that EARS-Net resistance figures accompany monitoring of these targets.
- Fix: Reword to "Consumption and stewardship targets have been adopted nationally (11), and EU 2030 targets also cover resistance (12, 13)", or drop (11) from the claim about EARS-Net figures.

### Ref 13 (cooke2025): UNCHECKABLE
- Section: 1 Introduction
- Sentence: They also accompany monitoring of nationally adopted consumption and stewardship targets (11) and of the EU 2030 targets, which are expressed as incidence of resistant bloodstream infections (12, 13).
- Reason: No abstract in Europe PMC, PubMed, Crossref or OpenAlex (PubMed 41466606 has title only: "Rising antimicrobial resistance in Europe: EMA and ECDC outline urgent actions to achieve EU targets"). Title is consistent with the EU 2030 targets but incidence-based expression cannot be verified.
- Fix: Verify against the full text; ref 12 already supports the incidence-based targets.

### Ref 14 (kahlmeter2017): UNCHECKABLE
- Section: 1 Introduction
- Sentence: Data may be corrected and re-uploaded by reporting countries, laboratory participation varies, and interpretive criteria change, as when the European Committee on Antimicrobial Susceptibility Testing (EUCAST) redefined the intermediate category as "susceptible, increased exposure" in 2019 (14), with consequences for laboratory reporting (15).
- Reason: No abstract in Europe PMC, PubMed, Crossref or OpenAlex (PubMed 28842366 has title only: "EUCAST proposes to change the definition and usefulness of the susceptibility category Intermediate"). Title is consistent with the claim but the content cannot be verified from an abstract.
- Fix: Verify against the full text (Kahlmeter et al., Clin Microbiol Infect 2017) that the 2019 redefinition as "susceptible, increased exposure" is described; or cite the EUCAST definitions document.

### Ref 15 (aupaix2024): UNCHECKABLE
- Section: 1 Introduction
- Sentence: Data may be corrected and re-uploaded by reporting countries, laboratory participation varies, and interpretive criteria change, as when the European Committee on Antimicrobial Susceptibility Testing (EUCAST) redefined the intermediate category as "susceptible, increased exposure" in 2019 (14), with consequences for laboratory reporting (15).
- Reason: No abstract in Europe PMC, PubMed, Crossref or OpenAlex (PubMed 39002664 has title only: impact of "susceptible, increased exposure" on AST evaluation). Title is consistent with "consequences for laboratory reporting" but the content cannot be verified.
- Fix: Verify against the full text that it reports consequences for laboratory reporting, not only for AST evaluation/interpretation.

### Ref 20 (cusack2019): PARTIAL
- Section: 1 Introduction
- Sentence: Changes in clinical breakpoints have altered some resistance trends in national and international surveillance (16, 17), although for most agents the effect was limited in one national *Escherichia coli* series (18); adoption of breakpoint standards has varied over time (19), CLSI and EUCAST breakpoints can classify the same isolates differently (20), and testing practices differ between laboratories (21).
- Reason: Abstract (OpenAlex, 593 characters, truncated) says CLSI and EUCAST methodologies and breakpoints "are far from harmonized" and both are recommended by GLASS. It does not state that the two systems classify the same isolates differently.
- Fix: Reword to "CLSI and EUCAST breakpoints are not harmonised (20)", or check the full text for isolate-level discordance.

### Ref 26 (croushore2001): UNCHECKABLE
- Section: 1 Introduction
- Sentence: Weekly infectious-disease surveillance counts are routinely revised as late reports arrive (22, 23); revisions between releases have been quantified for global cancer estimates, where most country estimates moved by more than 10% between two releases (24), and for European fiscal statistics (25); and in economic statistics analysts track data "vintages" because forecasts evaluated on revised data can appear more accurate than they were when made (26).
- Reason: No abstract available from Europe PMC, PubMed, Crossref or OpenAlex (Croushore & Stark, "A real-time data set for macroeconomists", J Econometrics 2001); the claim cannot be verified from an abstract.
- Fix: Verify against the full text that vintages of revised data are described and that forecast evaluation on revised data can differ; alternatively cite a source with an abstract.

### Ref 4 (simonsen2018): DOES NOT SUPPORT
- Section: 2.2 Data
- Sentence: EARS-Net collects antimicrobial susceptibility test results for invasive isolates (blood and cerebrospinal fluid) of eight bacterial species from national surveillance networks (4).
- Reason: Retrieved abstract (editorial opening, 503 characters) does not describe EARS-Net, invasive isolates (blood and cerebrospinal fluid) or the eight species.
- Fix: Replace (4) with an ECDC report that states the scope (for example ecdc_aer2023 (36)); the ECDC document check does not contain the species/specimen quote, so add the exact ECDC sentence to literature/ecdc_documentation_check.md first.

### Ref 5 (ecdcatlas): PARTIAL
- Section: 2.2 Data
- Sentence: ECDC publishes country-level annual aggregates in its Surveillance Atlas, where the dataset accompanying each annual report is archived with all data years published at that time (5).
- Reason: Judged from URL and context: the URL is the live ECDC Surveillance Atlas, which supports that ECDC publishes country-level annual aggregates there. The claim that the dataset accompanying each annual report is archived with all data years published at that time is not verifiable from the URL; it rests on the authors own retrieval.
- Fix: Reword to "...in its Surveillance Atlas (5); the Atlas web service also serves the dataset published with each annual report (our retrieval, Supplementary Table S8)", or cite the archive URLs of the releases.

### Ref 33 (ecdc_aer2019): PARTIAL
- Section: 2.3 Definitions
- Sentence: The primary analysis included data years 2014–2024 and cells with at least 10 tested isolates in the first release (the publication threshold until the 2020 release (33); 20 isolates in later reports (35, 36), which in the archived data was applied to all years).
- Reason: ECDC doc check, AER2019 p. 3: fewer than 10 isolates, percentage not displayed. This supports the threshold in the 2019 report only; the claim "until the 2020 release" also needs AER2020 p. 3 (same 10-isolate rule).
- Fix: Cite (33, 34) for the 10-isolate threshold until the 2020 release.

### Ref 14 (kahlmeter2017): UNCHECKABLE
- Section: 4 Discussion
- Sentence: The downward revision of piperacillin–tazobactam resistance coincided with the requirement for EUCAST breakpoints from 2019 data (33) and with EUCAST's redefinition of the intermediate category (14), and breakpoint changes have shifted some surveillance trends before (16–18); but tested counts also changed in most affected cells and we found no ECDC statement on how earlier years were recalculated, so the mechanism remains unconfirmed.
- Reason: No abstract available (title only, PubMed 28842366); see sentence 4.
- Fix: Verify against the full text that the redefinition of "I" as "susceptible, increased exposure" is described.

### Ref 26 (croushore2001): UNCHECKABLE
- Section: 4 Discussion
- Sentence: The design could not test H2 strongly, because the locked periods were scarcely revised; where revisions did occur, as for piperacillin–tazobactam, revised data made persistence forecasts look somewhat more accurate, in line with the vintage argument (26), but this was an unadjusted subgroup of tuning targets.
- Reason: No abstract available (Croushore & Stark 2001); see sentence 6. The "vintage argument" (forecasts evaluated on revised data appear more accurate) cannot be verified.
- Fix: Verify against the full text or cite a source with an abstract stating this.

## Notes

- Retrieved abstracts for kim2023 (animal-health AMR data), karagiannidou2023 (Greece) and simonsen2018 (editorial, 503 characters, possibly incomplete in OpenAlex) are short or off-population; verdicts rely only on what the abstract states.
- Abstracts for cooke2025, kahlmeter2017, aupaix2024 (PubMed records have titles only) and croushore2001 are not available from any permitted source, hence UNCHECKABLE rather than judged from titles.
- Statements of the form "we found no ECDC statement..." and "to our knowledge, not examined" are claims about the authors' own searches and are not tested by this check.

# Claim-level citation check (current manuscript)

Source: manuscript/build/manuscript_filled.md (51 numbered references; order from citation_order.json, DOIs from verification.csv). Method: abstracts only (PubMed esearch/efetch by DOI, then Europe PMC, Crossref, OpenAlex as fallbacks, 0.5 s between calls); ECDC reports 31-34 judged from literature/ecdc_documentation_check.md quotes; ECDC Atlas (5) judged from URL/context. Full texts were not used for verdicts. One row per citing sentence x reference.

Rows: 75  |  SUPPORTS 54  |  PARTIAL 13  |  DOES NOT SUPPORT 0  |  UNCHECKABLE 8

Note: refs 33 and 34 are now SAR2023 (2021 data) and AER2023 respectively (citation_order.json).

## PARTIAL (exact sentence, evidence, fix)

- Ref 2 (gbd2024), 1 Introduction
  - Sentence: "Antimicrobial resistance (AMR) is a leading cause of death from bacterial infection worldwide (1, 2), with a substantial burden in the European Union and European Economic Area (EU/EEA) (3)."
  - Evidence: Abstract gives 4.71 million associated / 1.14 million attributable deaths worldwide in 2021 and forecasts to 2050, but never ranks AMR as a "leading cause" of death.
  - Fix: cite (1) alone for "leading cause", or write "AMR is a major cause of death worldwide (1, 2)".

- Ref 17 (vanderhoeven2012), 1 Introduction
  - Sentence: "Changes in clinical breakpoints have been shown to alter resistance trends in national and international surveillance (16–18), adoption of breakpoint standards has varied over time (19, 20), and testing practices differ between laboratories (21)."
  - Evidence: Abstract (Dutch E. coli bacteraemia): effects of CLSI to EUCAST change "small"; "limited effect on ... time trends ... for most, but not all, agents" (substantial only for oxymino-cephalosporins). Shows breakpoint change can alter trends only for some agents.
  - Fix: "...alter resistance trends in some settings (16, 18), although effects were limited for E. coli bacteraemia (17)".

- Ref 17 (vanderhoeven2012), 4 Discussion
  - Sentence: "The downward revision of piperacillin–tazobactam resistance coincided with the requirement for EUCAST breakpoints from 2019 data (31) and with EUCAST's redefinition of the intermediate category (14); breakpoint changes have shifted surveillance trends before (16–18), but we found no ECDC statement on how earlier years of this indicator were recalculated, so the mechanism remains unconfirmed."
  - Evidence: Abstract: E. coli trends affected only for some agents ("limited effect"). FIX as in Introduction: "in some settings (16, 18); limited for E. coli (17)".
  - Fix: as in the Introduction: write "in some settings (16, 18); limited for E. coli (17)".

- Ref 20 (cusack2019), 1 Introduction
  - Sentence: "Changes in clinical breakpoints have been shown to alter resistance trends in national and international surveillance (16–18), adoption of breakpoint standards has varied over time (19, 20), and testing practices differ between laboratories (21)."
  - Evidence: Abstract (opening paragraph only): CLSI and EUCAST "far from harmonized", both recommended by GLASS. Says nothing on adoption over time.
  - Fix: drop (20) from this sentence and cite it for "differences between CLSI and EUCAST breakpoints affect AMR surveillance", e.g. in the breakpoint-effects sentence (16-18).

- Ref 25 (colson2019), 1 Introduction
  - Sentence: "AMR forecasting studies (25–29) and EARS-Net trend analyses (30) have worked with a single version of the data."
  - Evidence: Abstract: structured expert-judgement projections to 2026 for nine pathogen-antibiotic pairs in four European countries; not a data-driven EARS-Net forecast. Abstract is about AMR forecasting but cannot show which data version was used, so the claim is not assessable from the abstract.
  - Fix: verify against full texts or soften to "AMR forecasting studies (25-29) and EARS-Net trend analyses (30) do not, in their abstracts, state which data version they used".

- Ref 26 (sergounioti2026), 1 Introduction
  - Sentence: "AMR forecasting studies (25–29) and EARS-Net trend analyses (30) have worked with a single version of the data."
  - Evidence: Abstract: forecasting from EARS-Net annual time series. Abstract is about AMR forecasting but cannot show which data version was used, so the claim is not assessable from the abstract.
  - Fix: verify against full texts or soften to "AMR forecasting studies (25-29) and EARS-Net trend analyses (30) do not, in their abstracts, state which data version they used".

- Ref 27 (jeffrey2020), 1 Introduction
  - Sentence: "AMR forecasting studies (25–29) and EARS-Net trend analyses (30) have worked with a single version of the data."
  - Evidence: Abstract: annual European resistance data 2012-2016 and English data 2015-2018. Abstract is about AMR forecasting but cannot show which data version was used, so the claim is not assessable from the abstract.
  - Fix: verify against full texts or soften to "AMR forecasting studies (25-29) and EARS-Net trend analyses (30) do not, in their abstracts, state which data version they used".

- Ref 28 (alvarezuria2018), 1 Introduction
  - Sentence: "AMR forecasting studies (25–29) and EARS-Net trend analyses (30) have worked with a single version of the data."
  - Evidence: Abstract: projections for E. coli/K. pneumoniae from ResistanceMap (global data, not European). Abstract is about AMR forecasting but cannot show which data version was used, so the claim is not assessable from the abstract.
  - Fix: verify against full texts or soften to "AMR forecasting studies (25-29) and EARS-Net trend analyses (30) do not, in their abstracts, state which data version they used".

- Ref 29 (lin2023), 1 Introduction
  - Sentence: "AMR forecasting studies (25–29) and EARS-Net trend analyses (30) have worked with a single version of the data."
  - Evidence: Abstract: US farm-animal AMR time series 2010-2021 (SARIMA); not human/European data. Abstract is about AMR forecasting but cannot show which data version was used, so the claim is not assessable from the abstract.
  - Fix: verify against full texts or soften to "AMR forecasting studies (25-29) and EARS-Net trend analyses (30) do not, in their abstracts, state which data version they used". Consider removing (29) or describing it as non-European.

- Ref 30 (gagliotti2021), 1 Introduction
  - Sentence: "AMR forecasting studies (25–29) and EARS-Net trend analyses (30) have worked with a single version of the data."
  - Evidence: Abstract: EARS-Net S. aureus BSI 2005-2018 using a fixed laboratory cohort; abstract does not say a single data release was used. Abstract is about AMR forecasting but cannot show which data version was used, so the claim is not assessable from the abstract.
  - Fix: verify against full texts or soften to "AMR forecasting studies (25-29) and EARS-Net trend analyses (30) do not, in their abstracts, state which data version they used".

- Ref 30 (gagliotti2021), 2.2 Data
  - Sentence: "Participating laboratories and their coverage differ between countries and change over time (30)."
  - Evidence: Abstract analyses a "fixed cohort of laboratories consistently reporting data over the entire study period" and adjusts for blood culture set rate, implying participation varies, but this is not stated.
  - Fix: add (31), whose p.2 says: "For several countries, there have been changes in the blood culture rate, population coverage or data representativeness between 2015 and 2019".

- Ref 31 (ecdc_aer2019), 2.2 Data
  - Sentence: "ECDC analyses results as susceptible, susceptible at increased exposure or resistant as reported by laboratories, counts only resistant isolates as resistant, and has accepted only EUCAST breakpoints from 2019 data onwards (31); countries may correct and re-upload historical data, and the latest report supersedes earlier ones (32)."
  - Evidence: Quotes (AER2019): EUCAST-only from 2019 data ("EARS-Net now only accepts AST results generated using ... EUCAST clinical breakpoints", p.2); I handled as non-resistant (p.3 carbapenem example). The S/I/R "as reported by the laboratory" wording is documented in AER2020 p.3, not recorded for AER2019.
  - Fix: cite (31, 32) for the sentence.

- Ref 32 (ecdc_aer2020), 4 Discussion
  - Sentence: "The combined-resistance indicator for *P. aeruginosa* was recalculated under a stricter inclusion rule, and ECDC did not calculate comparisons across that change (32, 34)."
  - Evidence: AER2020 documents the stricter rule (p.21) but no recorded ECDC text says earlier years were recalculated; "recalculated" is inferred from the archived data (the Results sentence itself says no ECDC text announces the change).
  - Fix: "The combined-resistance indicator for P. aeruginosa changed to a stricter inclusion rule from the report on 2020 data (31, 32), and in the archived data earlier years were revised; ECDC did not calculate comparisons across that change (34)".

## DOES NOT SUPPORT

None.

## UNCHECKABLE (what was tried)

- Ref 4 (simonsen2018), 1 Introduction: "The European Antimicrobial Resistance Surveillance Network (EARS-Net), coordinated by the European Centre for Disease Prevention and Control (ECDC), publishes e..." -- Tried PubMed (PMID 30352641, no abstract), Europe PMC, Crossref (none); OpenAlex returned only an opening paragraph on AMR as a global threat and ESBL/MRSA mortality, with no statement on EARS-Net or its publications.
- Ref 4 (simonsen2018), 2.2 Data: "EARS-Net collects antimicrobial susceptibility test results for invasive isolates (blood and cerebrospinal fluid) of eight bacterial species from national surve..." -- See above: no abstract content on species (eight) or specimens (blood and CSF); OpenAlex opening paragraph silent. FIX: cite an ECDC report (31-34) for this sentence.
- Ref 5 (ecdcatlas), 2.2 Data: "ECDC publishes country-level annual aggregates in its Surveillance Atlas, where the dataset accompanying each annual report is archived with all data years publ..." -- Judged from URL/context: the Atlas is an ECDC data portal (HTTP 200), but nothing at the URL or in the retrieved material documents an archive of release-specific datasets. FIX: cite ECDC Atlas documentation, or state this is an observation made by the authors (the manuscript already says archive integrity was not verified).
- Ref 13 (cooke2025), 1 Introduction: "They also accompany monitoring of nationally adopted consumption and stewardship targets (11) and of the EU 2030 targets, which are expressed as incidence of re..." -- No abstract in PubMed/Europe PMC/Crossref/OpenAlex; Europe PMC full text exists but only abstracts were used; nothing to judge the claim on.
- Ref 14 (kahlmeter2017), 1 Introduction: "Data may be corrected and re-uploaded by reporting countries, laboratory participation varies, and interpretive criteria change, as when the European Committee ..." -- No abstract in PubMed/Europe PMC/Crossref/OpenAlex; title only ("EUCAST proposes to change the definition ... Intermediate", 2017 - a proposal, not the 2019 redefinition). FIX if kept: also cite the EUCAST 2019 breakpoint-table/definitions document.
- Ref 14 (kahlmeter2017), 4 Discussion: "The downward revision of piperacillin–tazobactam resistance coincided with the requirement for EUCAST breakpoints from 2019 data (31) and with EUCAST's redefini..." -- No abstract in PubMed/Europe PMC/Crossref/OpenAlex; title only (2017 proposal to change "Intermediate"); whether and when the redefinition took effect, and any link to pip-taz, cannot be judged from the retrieved text. FIX: cite EUCAST breakpoint-table definitions for the 2019 redefinition.
- Ref 15 (aupaix2024), 1 Introduction: "Data may be corrected and re-uploaded by reporting countries, laboratory participation varies, and interpretive criteria change, as when the European Committee ..." -- No abstract in PubMed/Europe PMC/Crossref/OpenAlex; title only (impact of "susceptible, increased exposure", a new definition of the former intermediate category); date 2019 not verifiable from abstract.
- Ref 24 (croushore2001), 1 Introduction: "In other surveillance streams first-reported values are routinely revised (22, 23), and in economic statistics analysts track data "vintages" because forecasts ..." -- No abstract in PubMed/Europe PMC/Crossref/OpenAlex; Pre-PubMed economics paper (J Econometrics 2001); only the title "A real-time data set for macroeconomists" is available, which fits but is not text read. Note: the claim "forecasts evaluated on revised data can appear more accurate" is not in any retrievable text.

## Other observations

- Ref 16 (key muller2013) is listed as "GOOSSENS MC, CATRY B, VERHAEGEN J ... Epidemiol. Infect. 2012;141(3)": author names in capitals and year 2012 vs volume 141 (2013); key name mismatch only.
- Ref 29 (key lin2023) lists first author Kim J; ref 18 title has a stray space before the colon.
- Ref 14 title is a 2017 proposal; the 2019 redefinition claim needs a source that states it.
- Europe PMC full text exists for refs 13 and 20 (OA) if the abstract-only rule is relaxed.

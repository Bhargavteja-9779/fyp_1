# ECDC documentation check: EARS-Net P. aeruginosa changes

Method: ECDC PDFs downloaded with curl (local copies in the session scratchpad, ecdcdocs/) and text-searched with pdftotext. Quotes are verbatim (line breaks removed). "p." is the PDF page number; where the printed page differs it is given as "printed p.".

## Documents searched (and cite-ready details)

| Short name | Citation | URL | DOI |
|---|---|---|---|
| AER2019 | ECDC. Antimicrobial resistance in the EU/EEA (EARS-Net) - Annual Epidemiological Report 2019. Stockholm: ECDC; November 2020. | https://www.ecdc.europa.eu/sites/default/files/documents/TQ-AC-20-001-EN-N_0.pdf (landing: https://www.ecdc.europa.eu/en/publications-data/surveillance-antimicrobial-resistance-europe-2019) | 10.2900/10103 |
| AER2020 | ECDC. Antimicrobial resistance in the EU/EEA (EARS-Net) - Annual Epidemiological Report 2020. Stockholm: ECDC; July 2022. | https://www.ecdc.europa.eu/sites/default/files/documents/AER-EARS-Net-2020.pdf (landing: https://www.ecdc.europa.eu/en/publications-data/antimicrobial-resistance-eueea-ears-net-annual-epidemiological-report-2020) | none printed |
| AER2023 | ECDC. Antimicrobial resistance in the EU/EEA (EARS-Net) - Annual Epidemiological Report 2023. Stockholm: ECDC; November 2024. | https://www.ecdc.europa.eu/sites/default/files/documents/antimicrobial-resistance-annual-epidemiological-report-EARS-Net-2023.pdf | none printed |
| SAR2018 | ECDC. Surveillance of antimicrobial resistance in Europe 2018. Stockholm: ECDC; 2019. | https://www.ecdc.europa.eu/sites/default/files/documents/surveillance-antimicrobial-resistance-Europe-2018.pdf | 10.2900/22212 |
| SAR2023 (2021 data) | ECDC and WHO Regional Office for Europe. Antimicrobial resistance surveillance in Europe 2023 - 2021 data. Stockholm: ECDC and WHO; 2023. | https://www.ecdc.europa.eu/sites/default/files/documents/Antimicrobial%20resistance%20surveillance%20in%20Europe%202023%20-%202021%20data.pdf | 10.2900/63495 (ISBN 978-92-9498-612-2) |
| Exec. summ. 2020 data | WHO Regional Office for Europe / ECDC. Surveillance of antimicrobial resistance in Europe, 2020 data. Executive summary. | https://www.ecdc.europa.eu/sites/default/files/documents/Surveillance-antimicrobial-resistance-in-Europe-2020%20data%20Exec%20summ.pdf | 10.2900/219542 |
| Exec. summ. 2021 data | ECDC and WHO Regional Office for Europe. Surveillance of antimicrobial resistance in Europe, 2021 data. Executive summary. Stockholm. | https://www.ecdc.europa.eu/sites/default/files/documents/Nov2022-ECDC-WHO-Executive-Summary_Final%20with%20identifiers.pdf | 10.2900/85311 |

Also fetched but only text-searched for key terms (not cited): AER2019 country summaries PDF.

Not obtained: (a) AER 2022 PDF (https://www.ecdc.europa.eu/sites/default/files/documents/AER-antimicrobial-resistance.pdf) downloaded but corrupt/truncated and unreadable by pdftotext, so not searched. (b) No separate "Annual Epidemiological Report for 2021" page was found (the AER-2021 URL returned 404); the 2021-data report is SAR2023 above. (c) The EARS-Net reporting protocol was not located or searched.

## Q1. Piperacillin-tazobactam percentages revised downward for 2014-2018 in the 2019-data release

Not found in AER2019, AER2020, AER2023, SAR2018, SAR2023, the two executive summaries: no document mentions a revision, recalculation, or change in breakpoints specific to piperacillin-tazobactam (P. aeruginosa or otherwise). The nearest general statements are below.

- AER2019, p. 2, "Data analysis > AST categories": "Data reported before 2019 may include results obtained using other clinical breakpoints, with different definitions of the cut-off values for the AST categories."
- AER2019, p. 2: "Starting with data collected for 2019, EARS-Net now only accepts AST results generated using the European Committee on Antimicrobial Susceptibility Testing (EUCAST) clinical breakpoints and methodology".
- AER2019, p. 2: "for a few countries, this new requirement has resulted in a lower number of laboratories included in 2019 compared to previous years."
- AER2019, p. 2: "For several countries, there have been changes in the blood culture rate, population coverage or data representativeness between 2015 and 2019, and these differences should be kept in mind when interpreting trends in AMR percentages."
- AER2019 reports P. aeruginosa piperacillin+tazobactam EU/EEA values for 2015-2019 (p. 8, Table 3): 18.1, 17.5, 16.7, 16.8, 16.9%, with N 12 498 to 19 355. (AER2019 is itself the report on 2019 data, so this is the release where 2014-2018 values were seen to change; the document gives no explanation.)
- SAR2023 (2021 data) later lists 2017-2021 values only; no comment on pip-taz revision.

## Q2. Change in the P. aeruginosa "combined resistance" indicator (2021-data release)

Relevant documentation found. The indicator wording is unchanged ("at least three of ... five groups") but the inclusion rule for isolates (footnote to the P. aeruginosa combined-resistance table) differs between reports:

- SAR2018, p. 41 (P. aeruginosa combined-resistance table footnote): "Only isolates with complete susceptibility information for at least three antimicrobial groups among piperacillin/tazobactam, fluoroquinolones, ceftazidime, aminoglycosides and carbapenems were included in the analysis."
- AER2019, p. 17 (Table 6 footnote): "Only isolates with complete susceptibility information for at least three antimicrobial groups among piperacillin + tazobactam, fluoroquinolones ... ceftazidime, aminoglycosides ... and carbapenems ... were included in the analysis. This represented 90% (18 416/20 536) of all reported P. aeruginosa isolates."
- AER2020, p. 21 (Table 6 footnote a): "Only isolates with complete susceptibility information for piperacillin-tazobactam, ceftazidime, carbapenems (imipenem or meropenem), fluoroquinolones (ciprofloxacin or levofloxacin) and aminoglycosides (tobramycin) were included in the analysis. This represented 58% (11 967/20 675) of all reported P. aeruginosa isolates."
- SAR2023, printed p. 41 (PDF p. 71) (Table 10 footnote a): "Only isolates with complete susceptibility information for piperacillin-tazobactam, ceftazidime, carbapenems (imipenem or meropenem), fluoroquinolones (ciprofloxacin or levofloxacin) and aminoglycosides (tobramycin) were included in the analysis. This represented 60.9% (13 689/22 479) of all reported P. aeruginosa isolates."
- Combined-resistance definition itself (AER2019 p. 17; AER2020 p. 21; SAR2023 p. 71 PDF): "defined as resistance to at least three of the antimicrobial groups under surveillance".

Interpretation (mine, not a quote): the footnotes show the required AST completeness moved from "at least three groups" (2018 and 2019 reports, ~90% of isolates retained) to "all five groups" (2020 and 2021-data reports, 58-61% retained). This matches the hypothesis of fewer tested isolates per cell. Note that this documented change appears in the report on 2020 data (published July 2022, data retrieved 20 September 2021); I found no document stating when it was introduced or announcing it as a change.

Related documented change in the aminoglycoside component:
- AER2020, p. 21: "previously the analysis included netilmicin, gentamicin and tobramycin, but from 2020 onwards it only includes tobramycin."
- AER2023, p. 30: "the EU/EEA population-weighted mean percentage of combined resistance, defined as resistance to at least three of the antimicrobial groups under surveillance, was not calculated due to the considerable change in the analysis as of 2020 that could affect the results when compared with 2019 (Table 3b)."
- SAR2023, printed p. 8 (PDF p. 38): "From 2020 onwards, EUCAST clinical breakpoints for aminoglycosides indicate isolates with and without acquired resistance mechanisms in systemic infections caused by E. coli, K. pneumoniae, P. aeruginosa and Acinetobacter spp." (SAR2023 Table 1, PDF p. 39, lists P. aeruginosa aminoglycoside agent as "Tobramycin" only; AER2019 p. 5 lists "Gentamicin, tobramycin or netilmicin".)

## Q3. Are previous years re-extracted/recalculated in each report?

Found (explicit statement of re-upload, not of automatic recalculation):
- AER2020, p. 3: "Correction and re-uploading of historical data by reporting countries is possible. The latest published report therefore supersedes previous reports and reflects the most recent available data."
- SAR2023, printed p. 8 (PDF p. 38): "Correction and re-uploading of historical data by reporting countries is possible. The latest published report therefore supersedes previous reports and reflects the most recent available data."
- AER2023, p. 3: "It is possible for reporting countries to correct and re-upload historical data. The latest published report therefore supersedes previous reports and reflects the most recent available data."
- Data extraction dates: AER2020 p. 3 "retrieved from TESSy on 20 September 2021"; SAR2023 "retrieved from TESSy on 13 September 2022"; AER2023 "retrieved from EpiPulse on 19 August 2024".
- Not found in AER2019 or SAR2018: no equivalent re-upload/supersede sentence (searched "supersede", "re-upload", "historical data", "retrospective", "recalculat").
- Related: SAR2018, p. 15: "This sometimes results in differences compared with the EU/EEA population-weighted means provided in reports published before 2018." (about weighting method change, not re-extraction.)

## Q4. 2019 EUCAST "I" redefinition; EUCAST v10 (2020) P. aeruginosa breakpoints; EARS-Net handling of S/I/R and pip-taz

Partly found; pip-taz and P. aeruginosa breakpoint changes: not found in AER2019, AER2020, AER2023, SAR2018, SAR2023, executive summaries 2020/2021.
- S/I/R handled as reported by laboratories. AER2020, p. 3: "the qualitative susceptibility categories - S (susceptible, standard dosing regimen), I (susceptible, increased exposure) and R (resistant) - are used, as reported by the laboratory". Isolate is resistant "when tested and interpreted as R in accordance with the clinical breakpoint criteria used by the local laboratory" (same section; also SAR2023 p. 8).
- Only R counts as resistant for single agents; I is not resistant. AER2019, p. 3: "when an isolate was 'susceptible, increased exposure' (I) to imipenem and 'resistant' (R) to meropenem, then the susceptibility to the group carbapenems ... was set to R."
- EUCAST-only requirement from 2019 data: AER2019 p. 2 (quoted in Q1); AER2020 p. 3 "Before this, the use of EUCAST breakpoints was encouraged, but results based on other interpretive criteria used by reporting countries were also accepted for analysis."
- Comparability caveat with a 2018 vs 2019 breakpoint example (K. pneumoniae/imipenem, not P. aeruginosa): SAR2023, PDF p. 181: "a Klebsiella pneumoniae isolate with an inhibition zone of 16 mm for imipenem is considered I when EUCAST breakpoints 2018 are applied, but R with EUCAST 2019 breakpoints."
- SAR2023, same page: "time trends in the AMR percentage may be affected by, or occur as a result of changes in breakpoints used by laboratories over time."
- Meningitis versus non-meningitis breakpoints (from 2021): SAR2023, printed p. 8: "EUCAST breakpoints are available for meningitis versus non-meningitis as of 2021". 
- Not found: any statement on EUCAST v10 (2020), on the 2019 redefinition of "I" as "susceptible, increased exposure" and its effect on EARS-Net data (the label "susceptible, increased exposure" is used from SAR2018 onward without explanation of the change), or on piperacillin-tazobactam breakpoints.

## Q5. Publication threshold 10 -> 20 isolates

Found, with the switch located between the 2020-data and 2021-data reports:
- SAR2018 map legends read "No data reported or fewer than 10 isolates". AER2019, p. 3: "When fewer than 10 isolates were reported for a specific bacterial species-antimicrobial group combination in a country, the AMR percentage was not displayed on the maps or in the tables presented in this report."
- AER2020, p. 3: "If fewer than 10 isolates are reported for a specific bacterial species-antimicrobial group combination in a country, the AMR percentage is not displayed in the maps or tables presented in this report."
- SAR2023 (2021 data), printed p. 9 (PDF p. 39): "If fewer than 20 isolates are reported for a specific bacterial species-antimicrobial group combination in a country, the AMR percentage is not displayed in the maps or tables presented in this report."
- AER2023, p. 5: "If fewer than 20 isolates are reported for a specific bacterial species-antimicrobial group combination in a country, percentages are not displayed in this report."
- Trend analyses used a 20-isolate minimum already in AER2019 (p. 3: "Countries reporting fewer than 20 isolates for any individual year within the period ... were not included in the analysis") and SAR2018 (p. 15).
- Not found: an explicit statement that the display threshold was raised or why. The change is only visible by comparing the reports.

## Q6. S. pneumoniae penicillin reporting changing to non-wild-type

Not found as a change: the documents searched already use "penicillin non-wild-type" from SAR2018 onward, so any switch happened before these reports (not documented in them).
- SAR2018, p. 15: "the term penicillin non-wild-type is used in this report, referring to S. pneumoniae isolates reported by the local laboratories as 'susceptible, increased exposure' (I) or resistant (R) to penicillin, assuming MICs to benzylpenicillin above those of wild-type isolates, i.e. >0.06 mg/L".
- AER2019, p. 2: same definition ("... (i.e. >0.06 mg/L)").
- AER2020, p. 3 and SAR2023, printed p. 8: same definition with "I or R to penicillin". SAR2023 footnote (Table 1): "Penicillin results are based on penicillin or, if unavailable, oxacillin." AER2019/2020 tables label it "Penicillin non-wild-type".
- Searched: SAR2018, AER2019, AER2020, AER2023, SAR2023, executive summaries; searched for "non-wild-type", "penicillin-resistant". Older reports (pre-2018) were not searched.

## Q9. EARS-Net scope (added 2026-12-04, cycle 2 claim check)
- ECDC EARS-Net data page (https://www.ecdc.europa.eu/en/about-us/networks/disease-networks-and-laboratory-networks/ears-net-data, read 2026-12-04): "EARS-Net performs surveillance of antimicrobial susceptibility of eight bacterial pathogens commonly causing infections in humans"; "Only data from invasive isolates (blood and cerebrospinal fluid) are included in EARS-Net."

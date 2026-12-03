# Independent verification of cycle 1 (C1R00, 02, 03, 05, 07, 10, 11, 12)

Verifier inputs: issues_C1R*.csv (82 issues), review_C1R*.md, response_C1_batch1/2.md, manuscript_filled.md (HEAD 41cbc28), supplementary/*, figures, literature/ecdc_documentation_check.md, results/cycle1.json, manuscript_values.json, scripts/cycle1_analyses.py, README, DATASETS.md, checklist. STATE/DECISIONS.md read only for D-007.

## Totals
CLOSED 50, CLOSED-JUSTIFIED 25, REOPEN 7 (82 issues).
REOPEN: C1R02-07, C1R02-08, C1R03-11, C1R07-04, C1R10-04, C1R10-11, C1R12-07.

## Cross-cutting checks

**Independent recomputation** (my own script on data/interim via wide_cells, not the authors' json): 9,392 first-release cells; 498 withdrawn; 8,894 retained; >1 pp 1.64%, >2 pp 0.87%, >5 pp 0.17%; unchanged 89.58%; mean -0.0220; first-release %R <1: 12.5%; >1 pp among first %R >= 5: 2.16%; P. aeruginosa 5.47% vs others 0.65%; pip-taz 2018->2019: 142 cells, 69 changed, 47 >1 pp, 46 downward, n_tested changed 57; combined 2020->2021: 190 cells, 167 changed, 48 >1 pp (24 down, 24 up), n_tested changed 168, never larger, median -6.4%. All match the manuscript.

**Numbers spot-checked against JSON/values (21, all match):** 9,392; 498 (5.3%); 8,894; 89.6% unchanged; 1.6% (1.1-2.2); 0.9%; 0.17%; mean -0.022; path maximum 2.0%; worst case 7.2% (= (180+498)/9,392); 12.5% cells <1%; 2.2% among >=5%; P. aeruginosa 5.5% vs 0.7%; hazard 11 of 30,977; step maximum 1.7% (75/4,324, Table S4); pip 47/142, 46, -3.2 pp, 57; combined 167/190, 168, -6.4%; E. coli 2.3%; top-4 countries 65% and 95.7% unchanged elsewhere; excluding the two indicators 0.6% and 91.9%; windows with changed cell 1,270, 2.8%; exposed-period forecast max 0.03 and interval -0.06 to 0.03 (json -0.0566, 0.0318); P. aeruginosa interval -0.13 to 0.41; FWD 35/735 withdrawn and 10 large historical revisions (one Salmonella-gentamicin indicator, all upward); withdrawal causes 113+210+166+9 = 498 and Supplementary File S2 has 498 rows with the same cause counts; lag table S9 (0.8, 1.3, 1.4, 1.8, 2.1, 2.2%) and lag-2 1.7% vs 0.3%; trend 6,578, 0.6%, kappa 0.987; map 0.5%; Table S4 vs text consistent. Caveat: "56 at 2019 release / 57 at 2021 release / 146 large revisions" (net first-vs-latest, release of largest jump) and Table S4's 75 and 75 (cells changing >1 pp at that step) are different counts and are not distinguished for the reader (NEW-C1-07). The json key `others_step_2020_2021_nchanged_share` is actually E. coli only (script line 72); the manuscript text is correct.

**Removed claims really gone:** "especially recent" / "recent years more stable": absent (grep) from manuscript, tables, legends; Fig 2C legend states the exposure confound; Discussion states lag contrast is confounded. P-values for post hoc concentration (permutation, Wilcoxon, cl_p): absent from manuscript and supplementary tables; Methods 2.7 says none are reported; they survive only in Table S1 text as "no longer reported" and as unused keys in manuscript_values.json. "0.6% without the two indicators" as headline: replaced by pathogen-level contrast. "77%" ambiguity: removed from abstract. EUCAST 2019 mechanism as fact: removed; now "coincided ... mechanism remains unconfirmed" (but see NEW-C1-03). "Documented" for withdrawal causes: removed; ordered priority rule in 2.3. "Evaluated once each" overstated lock: replaced by "scored once (2 logged accesses); stored predictions later re-analysed post hoc", with unlogged reads in Table S1. Residual wording: "replication" survives in Table 4 caption, Fig 1 box, Table S1 D7 and Amendment row (NEW-C1-04).

**ECDC statements versus literature/ecdc_documentation_check.md:**
- Inclusion rule "at least three" to "all five groups", tobramycin only: matches quotes (SAR2018 p.41, AER2019 p.17, AER2020 p.21; AER2020 p.21 tobramycin). OK.
- "ECDC no longer computes a trend across that change" (3.2) and "treats it as not comparable" (Discussion): the quote (AER2023 p.30) says the EU/EEA population-weighted mean was "not calculated due to the considerable change in the analysis as of 2020 that could affect the results when compared with 2019". That is the weighted mean versus 2019, not a trend, and "could affect" is weaker than "not comparable". Paraphrase slightly too strong.
- Timing: the check file says the rule is already in AER2020 (data to 2020, retrieved Sept 2021) and that no document says when it was introduced or announces it as a change. The manuscript places the observed denominator drop at the Atlas "2021 release" and then says "ECDC reports show that the inclusion rule changed", with no statement that the documented date and the observed step may differ. The abstract's "documented change" is defensible (footnotes) but should say "visible in report footnotes, not announced".
- Pip-taz: "no ECDC statement about recalculating earlier years" matches Q1 (not found). OK.
- EUCAST-only from 2019 data (31), only R counted (31), re-upload/supersede (32): match quotes.
- Threshold 10 to 20 "from the 2021 release, applied to all years (31, 33)": the quotes support 10 (AER2019) and 20 (AER2023, SAR2023 2021 data); ref 34 (SAR2023) carries the 2021-data evidence and is not cited there; "applied to all years" is inferred from data, not documented.
- "EUCAST's redefinition of the intermediate category (14, 31)": ref 31 (AER2019) does not discuss the redefinition (check file Q4: not found).
- "ECDC documentation was silent on several changes": AER2022 was corrupt and the reporting protocol not located; the caveat is not in the manuscript.

## Issue table

| id | verdict | evidence | remaining action |
|---|---|---|---|
| C1R00-01 | CLOSED-JUSTIFIED | H2 reduced to one paragraph (3.4); exposed-period analysis for all 7 models stated first; abstract gives interval; structural weakness of H2 acknowledged ("expected given how rarely estimates changed") | none |
| C1R00-02 | CLOSED | Abstract "self-registered protocol"; Methods 2.1 separates pre-specified from post hoc; "Breakdowns ... added after the primary results" | none |
| C1R00-03 | CLOSED | No p-values for concentration (2.7); "Post hoc" labels; 63 episodes in 26 countries (3.2) | none |
| C1R00-04 | CLOSED | Mechanism sentence replaced; ECDC check file exists; combined indicator tied to footnotes; pip-taz "unconfirmed" | fix NEW-C1-02/03 wording |
| C1R00-05 | CLOSED | Methods 2.1 and Generative AI statement list tasks; no external review stated | model/version is author item (see C1R12-05) |
| C1R00-06 | CLOSED-JUSTIFIED | Archive-integrity limitation stated; Data availability states data adaptation and licence; snapshot deposit is checklist 21 (depends on ECDC terms) | authors decide deposit |
| C1R00-07 | CLOSED | Methods 2.2 "pre-specified sensitivity analyses and this check are the study's internal validation" | none |
| C1R00-08 | CLOSED-JUSTIFIED | Fig 1 cited in Introduction; supplementary renumbered; Table 4 still mixes analyses but is labelled "amendment analyses" | consider splitting Table 4 |
| C1R00-09 | CLOSED | Structured abstract, 287 words incl. headings | check Frontiers limit (checklist 3) |
| C1R00-10 | CLOSED-JUSTIFIED | Checklist 19 | authors add on title page |
| C1R00-11 | CLOSED | Limitations: grey literature not searched systematically; abstract "We found no published quantification" | none |
| C1R00-12 | CLOSED | Abstract no longer states a forecasting null; reports bounded change | none |
| C1R00-13 | CLOSED | Practical points cut to two concrete ones; MDC advice removed from Discussion; S1 says MDC describes precision only | none |
| C1R02-01 | CLOSED | Absolute novelty replaced by "found no published quantification" | none |
| C1R02-02 | CLOSED | Refs 16-18 (breakpoint-change surveillance studies) cited in Intro and Discussion | none |
| C1R02-03 | CLOSED-JUSTIFIED | Kim 2023 (ref 29) added; Intro "worked with a single version" still field-wide but hedged to cited studies 25-29; China 2025 / Cell Genomics items not cited | verify refs 25-29 full text in cycle 2 |
| C1R02-04 | CLOSED-JUSTIFIED | Vintage/nowcasting refs 22-24, 41-47 present; H2 no longer framed as a gap | none |
| C1R02-05 | CLOSED-JUSTIFIED | MDC moved to Supplementary Text S1 and described as precision only; Cornaglia/BSAC not cited (abstract-only read, response explains) | none |
| C1R02-06 | CLOSED | Scope narrowed to EARS-Net (title, Overall); Table S2 includes GLASS and surveillance-system queries | none |
| C1R02-07 | REOPEN | Manuscript does not state that searches found no literature on the P. aeruginosa revisions; response silent on this item | add one sentence to Introduction/Discussion (search result for P. aeruginosa/piperacillin-tazobactam revisions) |
| C1R02-08 | REOPEN | Response says "screening counts not recorded - limitation", but neither the manuscript limitations nor tableS2_searches.md says so (grep "screen" no hit) | state in limitations or Table S2 note, or add screened/excluded counts |
| C1R03-01 | CLOSED-JUSTIFIED | Exposed period, all 7 models (3.4, cycle1.json); margin stated once as chosen after results (2.6, Fig S3 legend); H2 not a powered test, acknowledged | none |
| C1R03-02 | CLOSED | MDC no longer a threshold; S1 states "describes precision, not whether a change is real" | none |
| C1R03-03 | CLOSED | S1 and Table 4 report 36% (z) and 50% (pp) and say non-identifiable under overdispersion; removed from abstract | none |
| C1R03-04 | CLOSED | Table S9 lag-stratified, cited in 3.2; abstract exposure claim reworded | add caption in manuscript (see C1R10-11) |
| C1R03-05 | CLOSED-JUSTIFIED | Episodes (63) reported; CIs resample countries; Fig 2B still Wilson (legend says so); composite indicators not separated | optionally switch Fig 2B to cluster CIs |
| C1R03-06 | CLOSED | p-values removed (grep) | none |
| C1R03-07 | CLOSED | "Post hoc" labels in abstract and Results; 77% sentence removed | none |
| C1R03-08 | CLOSED-JUSTIFIED | Methods 2.5 "ignores overdispersion ... generic emulation"; reviewer-reported 0.56% consistent | none |
| C1R03-09 | CLOSED-JUSTIFIED | 2.4: model "unstable across specifications", Table S3 only; no mechanism language from it. S3 still shows log-n OR 0.76 (Bayes) vs 1.11 (GLM) without comment | add one-line note under S3 |
| C1R03-10 | CLOSED-JUSTIFIED | D13 documents unequal tuning; Holm family implicit | state Holm family size in 2.6 |
| C1R03-11 | REOPEN | Table S5 still contains "nan" (tableS5_mdc_lookup.md line 3); region results without CIs and SA2 baseline point not addressed in response (only S4 vs text reconciled) | replace nan with "not estimable"; note region descriptive only |
| C1R05-01 | CLOSED | Two events separated in 3.2 with counts (47/142, 46 down; 167/190, 168 n-changes) verified by recomputation | none |
| C1R05-02 | CLOSED-JUSTIFIED | Top-4 countries 65%, 95.7% unchanged elsewhere reported; "nine in ten" remains pooled in Discussion but sentence precedes concentration statements | none |
| C1R05-03 | CLOSED | Priority rule in 2.3; "documented" removed; 9 "other" reported | none |
| C1R05-04 | CLOSED | Renamed consistency check; 35/735 withdrawals and single-indicator large revisions in limitations (verified) | fix "replication" label (NEW-C1-04) |
| C1R05-05 | CLOSED | EUCAST explanation presented as coincidence, mechanism "unconfirmed"; n unchanged cells acknowledged via n-change counts | none |
| C1R05-06 | CLOSED | 0.6%/91.9% without the two indicators in values; pathogen-level 5.5% vs 0.7% in text | none |
| C1R05-07 | CLOSED | 30 countries, table 1 shows 29-30; last archived version rule stated in 2.2 with SA1 | none |
| C1R07-01 | CLOSED | Calendar-confounding stated (3.2, Fig 2C legend, Discussion); recency claim removed | none |
| C1R07-02 | CLOSED | Exposed windows (1,270 of 6,578) and 2.8% reported; Methods 2.5 | none |
| C1R07-03 | CLOSED | "0.6% minimum" claim replaced by pathogen-level contrast; path maximum 2.0%, worst case 7.2% | none |
| C1R07-04 | REOPEN | Response says P. aeruginosa exception is in the abstract; abstract forecasting sentence gives only "at most 0.03 pp (-0.06 to 0.03)" without the P. aeruginosa -0.13 to 0.41 interval (present only in 3.4) | add exception to abstract |
| C1R07-05 | CLOSED | Lag curve (Table S9) and path maximum reported | none |
| C1R07-06 | CLOSED | 12.5% below 1% and 2.2% above 5% in 3.1; limitation on absolute margin | none |
| C1R07-07 | CLOSED | "not significantly more accurate than persistence" | none |
| C1R07-08 | CLOSED-JUSTIFIED | SA5 window in Table 2; alpha/overdispersion variants not tabulated; limitation stated | optional supplementary table |
| C1R07-09 | CLOSED-JUSTIFIED | 1e-6 tolerance in 2.3; tolerance sensitivity in cycle1.json; 29 n-only changes not mentioned | none |
| C1R07-10 | CLOSED | Duplicate-version cell counts given in 2.2 (2017: 2; 2018: 382; 2015: 39; 2021 identical) | none |
| C1R10-01 | CLOSED | Four revision sections; sampling in Supplementary Text S1; forecasting one paragraph; abstract refocused | none |
| C1R10-02 | CLOSED | "especially recent" removed; replaced by release-step analysis | none |
| C1R10-03 | CLOSED | ECDC check file with page quotes; four ECDC reports cited | fix NEW-C1-02/03 |
| C1R10-04 | REOPEN | Abstract omits P. aeruginosa forecast exception (same defect as C1R07-04); margin post hoc stated in Methods and Fig S3 only | add to abstract; also name H2 outcome in abstract |
| C1R10-05 | CLOSED-JUSTIFIED | "Unchanged" defined (2.3); margin acknowledged as set by authors without benchmark (2.1); 8.8% small changes attributed to concentration in DE/ES/NL/IT, not mechanistically | none |
| C1R10-06 | CLOSED-JUSTIFIED | Overdispersion limitation stated; trend/map/ranking framed as agreement metrics | none |
| C1R10-07 | CLOSED | 2.1 separates pre-specified from post hoc; feasibility count disclosed | none |
| C1R10-08 | CLOSED | SA3 row removed from Table 2 (text notes it); SA7 in text | none |
| C1R10-09 | CLOSED | Two concrete recommendations; MDC rule removed | none |
| C1R10-10 | CLOSED-JUSTIFIED | Placeholders remain for DOI, ethics confirmation, CRediT, funding, COI, AI model/version (author-only items, checklist 9-11) | authors complete before submission |
| C1R10-11 | REOPEN | 9,306 (Table S9 lag 1) vs 9,392 (Table 1/flow) still unexplained in manuscript; Table S9 has no manuscript caption | add S9 caption: cells present in release t+1 |
| C1R10-12 | CLOSED | Release label vs publication year explained in 2.2 ("2025 release ... published in 2026"; Table S8) | none |
| C1R11-01 | CLOSED-JUSTIFIED | Contribution restated as descriptive; mechanism left unresolved and said so | none |
| C1R11-02 | CLOSED | Definition change evidenced by ECDC footnotes; abstract calls it documented | align wording (NEW-C1-02) |
| C1R11-03 | CLOSED | MDC removed as rule; headline median MDC no longer in abstract | none |
| C1R11-04 | CLOSED | Exposure-matched table and release-step analysis; "recent-data" claim removed | none |
| C1R11-05 | CLOSED | Circular Wilcoxon and permutation p removed; clustered logistic only in S3 | none |
| C1R11-06 | CLOSED | 3.2 defines net vs step counts; Table S4 consistent with text | clarify 56/57 vs 75 (NEW-C1-07) |
| C1R11-07 | CLOSED | Ranking result reduced; absent from abstract | none |
| C1R11-08 | CLOSED-JUSTIFIED | "self-registered", not independent; 10% set without benchmark; same-day registration inherent | none |
| C1R11-09 | CLOSED-JUSTIFIED | Last archived version used, SA1 first version shown in Table 2 | none |
| C1R11-10 | CLOSED | Withdrawals itemised by cause; "administrative or definitional" stated | none |
| C1R11-11 | CLOSED-JUSTIFIED | Same author-only placeholders as C1R10-10 | authors |
| C1R11-12 | CLOSED | "has not undergone external peer review" in 2.1, Limitations, AI statement | none |
| C1R11-13 | CLOSED-JUSTIFIED | Overlapping windows: approximate CIs stated (2.7), limitation | none |
| C1R12-01 | CLOSED | Table S1 lists all post hoc scripts with first commits (incl. cycle1_analyses.py 6306655, extra_analyses.py 6472390); D19 added; Methods says commit identifiers | fix stale header "D8-D18" (NEW-C1-05); README/Makefile gap is NEW-C1-01 |
| C1R12-02 | CLOSED | D19 logs 2014-2020 vs 2021-2024 split; confounding stated in 3.2 and Fig 2C legend | none |
| C1R12-03 | CLOSED | Feasibility probe in Methods 2.1 and S1 "Pre-protocol data access" (17,524 of 18,380 cells), matches STATE/DECISIONS.md D-007 and DATASETS.md | none |
| C1R12-04 | CLOSED | 2.6 "each scored once (2 logged accesses); stored predictions later re-analysed"; S1 says reads not logged | none |
| C1R12-05 | CLOSED-JUSTIFIED | Methods 2.1 and AI statement list tasks and state reviews are AI-generated; model/version and responsibility attestation are bracketed author items | authors fill before submission (hard blocker) |
| C1R12-06 | CLOSED | Data availability carries ECDC attribution wording and adaptation statement (matches DATASETS.md quote); README states derived results include published percentages | authors confirm wording (checklist 4) |
| C1R12-07 | REOPEN | Response states claim check "will be rerun in cycle 2"; claim_check.csv uses old numbering (checklist 18); new refs 16-18, 29, 31-34 not claim-checked; ECDC-statement support partly wrong (NEW-C1-03) | rerun claim-level check on current manuscript before cycle 2 |
| C1R12-08 | CLOSED-JUSTIFIED | RECORD titled File S1, withdrawn list File S2, consistent with manuscript citations; Table S1 and Text S1 share "S1" label with File S1 | consider unique numbering (NEW-C1-05) |

## NEW problems

| id | severity | problem | action |
|---|---|---|---|
| NEW-C1-01 | MODERATE | Reproducibility: README "Reproduce" list and Makefile `tables` target omit scripts/cycle1_analyses.py although manuscript_values.py and make_tables.py read results/cycle1.json; README labels sets as "first/second/third/fourth" differently from Table S1. Manuscript says code regenerates all numbers. | Add cycle1_analyses.py to README and Makefile; align set names |
| NEW-C1-02 | MODERATE | ECDC wording: (a) "ECDC no longer computes a trend across that change" and "not comparable" overstate AER2023 p.30 (weighted mean not calculated versus 2019, "could affect"); (b) documentation shows the all-five rule in AER2020, observed drop is at the 2021 release, and no ECDC document announces the change; manuscript juxtaposes them without noting this; abstract "documented" should say footnote-documented | Reword to quote closely; state timing and that no announcement was found |
| NEW-C1-03 | MINOR | Citation support: ref 31 cited for EUCAST intermediate redefinition (not in AER2019 per check file Q4); ref 34 not cited for the 2021 threshold change; "applied to all years" is data-inferred; Limitations says ECDC documentation was silent though AER2022 was unreadable and the reporting protocol not searched; redefinition of "I" cannot alter %R because only R counts (stated in 2.2) yet is offered as coinciding event | Fix citations; add the caveat; drop or qualify the "I" redefinition link |
| NEW-C1-04 | MINOR | Residual "replication" wording: Table 4 caption, Fig 1 box ("Replication in food- and waterborne stream"), Table S1 D7/Amendment row, README; Fig 1 also says "correlates" | Rename to consistency check; regenerate Fig 1 |
| NEW-C1-05 | MINOR | Table S1: header still says "D8-D18 were identified later" though D19 exists, and D19 sits between D14 and D15; three different objects labelled S1 (File, Table, Text) | Fix header and order; rename |
| NEW-C1-06 | MINOR | Responses overstate: batch 2 claims P. aeruginosa exception in abstract and a screening-count limitation; neither is present (see C1R07-04, C1R02-08) | Correct response log |
| NEW-C1-07 | MINOR | Two non-comparable "large revision" counts appear (146 net, 56 at 2019/57 at 2021, versus 75/75 cell-steps in Table S4) without a one-line distinction; json key `others_step_2020_2021_nchanged_share` is really E. coli | Add definition sentence; rename key |
| NEW-C1-08 | MINOR | Unused/leaked post hoc p-value keys (perm_p, cl_p) remain in manuscript_values.json and may be reinserted | Remove from values script |

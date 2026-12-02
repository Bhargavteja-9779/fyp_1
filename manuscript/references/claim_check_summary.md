# Citation claim check: summary

Basis: abstracts only (PubMed efetch, Europe PMC, Crossref). Full texts were not read, so PARTIAL/UNCHECKABLE often means "abstract silent", not "paper contradicts". 52 (sentence, reference) pairs across 43 references; every reference is cited at least once. Details: claim_check.csv.

| Verdict | Count |
|---|---|
| SUPPORTS | 24 |
| PARTIAL | 13 |
| DOES NOT SUPPORT | 1 |
| UNCHECKABLE | 14 |

## DOES NOT SUPPORT
- Ref 26 (Gagliotti 2021), Intro: "studies of EARS-Net representativeness have examined laboratory coverage within a release". The abstract is an S. aureus BSI trend analysis using a fixed cohort of laboratories, not a representativeness study. Fix: reword to "EARS-Net trend analyses have restricted to laboratories reporting consistently (26)", or replace with a paper that assesses coverage/representativeness.

## PARTIAL
- Ref 2 (Cassini) and Ref 3 (GBD 2024), Intro sentence (1-3): only ref 1 states AMR is a leading cause of death; no abstract states EU/EEA burden is concentrated in few combinations. Fix: split: "leading cause of death worldwide (1, 3)" and "EU/EEA burden (2)"; drop the concentration claim or support it with a figure from the full text of ref 2.
- Refs 8, 9, 10 (Goossens, Bell, Allel), "These figures are used in ... ecological studies of AMU and resistance": Goossens is ecological but the abstract does not name EARS-Net figures as the source; Bell is a systematic review, not an ecological study; Allel is ecological but uses WHO/World Bank/CDDEP data. Fix: reword to "ecological and meta-analytic studies of antimicrobial use and resistance (8-10)" and cite only studies confirmed to use EARS-Net, or check the full text of ref 8.
- Ref 18 (Karagiannidou), "practices ... changed over time (16-18)": a single 2022 cross-section shows between-laboratory differences, not change. Fix: attach to "differs between laboratories" only.
- Refs 20, 21 (Tang, Niu), "forecasts evaluated on revised data can appear more accurate than they were when made (19-21)": both show revisions/backfill and that tentative values degrade forecasting, not that revised-data evaluation flatters accuracy; neither uses "vintages". Fix: reword to "differences between first-reported and later values are common in other surveillance streams (20, 21)" and keep the vintage/real-time forecast-evaluation claim on ref 19 (uncheckable) or a macro-forecasting reference.
- Refs 22-25 (AMR forecasting studies "do not report which data version they used"): abstracts confirm these are AMR forecasting papers (22, 23, 25 use EARS-Net; 24 uses global ResistanceMap, not European data) but cannot show the negative claim. Fix: verify in full text, or soften to "do not, to our knowledge, ...", and say ref 24 is non-European.
- Ref 21 (Niu), Discussion "dedicated nowcasting methods exist (20, 21, 34-37)": ref 21 is a descriptive backfill model, not a nowcasting method. Fix: cite it only for "continuous backfill typical of reporting" or move it out of the nowcasting group.

## UNCHECKABLE (no abstract available)
Refs 4, 13, 14, 15, 17 (editorials, letters, viewpoints with no abstract in PubMed, Europe PMC or Crossref; matrix.csv confirms none retrieved), 5 (ECDC Atlas web page, not retrieved), and 19, 28, 29, 30 (classic papers with no abstract in any source; titles fit the use). Refs 14/15 carry the 2019 EUCAST "susceptible, increased exposure" claim (Introduction and Discussion) and the piperacillin-tazobactam interpretation, which therefore rests on unread text; check the full text of both before submission. Ref 4 supports two claims (annual percentage-resistant publication; eight species, blood/CSF).

# Review C3R12 — research integrity, ethics, licence, AI disclosure, pre-registration honesty, biosafety

## Summary of the paper
The paper compares each first-release EARS-Net country–indicator–year %R (data years 2014–2024) with the 2025 release in the ECDC Surveillance Atlas archive. It reports that about 90% of retained estimates are unchanged and 1.6% moved by more than 1 pp, so the self-set 10% threshold was not reached. A further 5.3% of first-release cells lost their published percentage. Large revisions cluster at the 2019 and 2021 releases in two *P. aeruginosa* indicators. Trend, map and ranking assessments rarely change. A seven-model forecast comparison on first-release versus revised data was inconclusive because the locked test periods were hardly revised. The protocol was a self-timestamped git commit written by an AI assistant, and the internal reviews were AI-simulated.

## What I checked, and what held up
- I recomputed the headline revision numbers from results/runs/a1a3/.../revision_table.csv.gz. These reproduce exactly: 9,392 first-release cells, 498 withdrawn, 8,894 retained, 89.6% unchanged, 146 above 1 pp (1.64%), 0.87% above 2 pp, 0.17% above 5 pp, mean −0.022 pp, 927 changed cells, and 36 (31 of the large ones) above the Wald half-width. I also checked the release-step table (11 of 30,977), the Table 1 totals, and the Table S6 and Table 3 entries against the text.
- Test-access log: two rows. No change to src/amrrev/models after the locked run. The later diffs concern the loader, bootstrap and amendment code.
- Biosafety: the work is aggregated, public, country-level data with no organism, gene or sequence analysis. No concern. I request no sequence-level analysis (out of scope).
- Individual privacy: no concern.
- Disclosure of post hoc status is far better than typical. My issues concern residual mislabelling, overstated assurances, and a few interpretive moves that the integrity framing does not support.

## Issues

### C3R12-01 — MAJOR — The "within sampling uncertainty" conclusion is a non sequitur, and its yardstick was changed after results
- Location: Abstract Conclusions ("most changes lay within the sampling uncertainty of the published estimate"); Results 3.1; Discussion para 1; Table S1 D24.
- Evidence:
  - Of the 927 changed cells I recompute, 532 (57%) changed by 0.25 pp or less and 781 (84%) by 1 pp or less. A change smaller than the half-width of a binomial interval is therefore almost guaranteed for any small change.
  - Every one of the 927 changed cells also has changed isolate counts. The first and latest estimates therefore share most of their isolates. The sampling variance of a difference between overlapping samples is far smaller than the full binomial interval of one of them.
  - The half-width is Wald-based. For cells with first-release %R near 0 it is about 0, so any revision there counts as "exceeding" the interval.
  - D24 shows the headline benchmark was replaced after review cycle 3 (minimum detectable change, 3 of 146 large changes exceeding it, was swapped for this half-width, with 31 of 146 exceeding it). The replacement is not pre-specified, and the justification does not address overlap.
- Why it matters: this is the one sentence in the Conclusions that reads as reassurance to users, and it is not supported. Revisions from re-uploads are not sampling error.
- Fix: delete the clause from the Abstract and Conclusions. In Results, either drop the comparison or reframe it (revisions are small relative to year-on-year noise, a different statement). If it is kept, use a variance that accounts for the shared isolates (for example a hypergeometric or paired approximation using n_first, n_latest and overlap bounds), use exact or Wilson intervals, and label it post hoc.
- New analysis needed: only if the clause is kept.

### C3R12-02 — MAJOR — Pre-specified versus post hoc labelling is wrong in both directions
- Location: Abstract Methods; 2.1; 2.4; 2.6; 3.4; Table S1; PREREGISTRATION.md §5–6.
- Evidence:
  - Over-labelled as post hoc: the protocol (A1 "stratified by pathogen–drug group and by data year"; Subgroups "by pathogen, by country region, by data year") pre-specified these. The Abstract and 2.1 say "breakdowns by indicator, release, data-year period and country were added after the primary results".
  - Under-labelled:
    - Section 2.6 places "comparisons of each model with persistence were Holm-adjusted" in the same sentence as the pre-specified R2 − R1 contrasts. The protocol has no model-versus-persistence comparison; Table S1 lists it as post hoc. Yet 3.4 ("8 of 12 significantly less accurate", "No model was significantly more accurate than persistence") and the Discussion ("Consistent with Jeffrey…") present it as a result with no label.
    - Region: the protocol said ECDC groupings and the code used the UN geoscheme (D17). The manuscript names the UN scheme but does not flag the deviation.
    - Correlates: the protocol's pre-specified mixed model (RQ2) was replaced by a variational Bayes model (D8). The manuscript says only that it "proved unstable", and no odds ratios are given in the text. The pre-specified RQ2 is effectively unanswered. The frequentist refit gives an OR for *P. aeruginosa* of 3.10 (95% CI 0.98 to 9.84), which should be shown.
  - 2.1 says thresholds were "set by the authors"; the Limitations and the AI statement say the AI assistant proposed them.
- Fix: relabel the subgroup items as pre-specified in the protocol, with the region deviation noted. Label the model-versus-persistence analysis post hoc in 2.6, 3.4 and the Discussion. Replace "authors" with the true provenance in 2.1. Report the D8 and refit results (OR with CI) in a short sentence or table.
- New analysis needed: no.

### C3R12-03 — MAJOR — "Published estimates" rests on an archive check that covers one release
- Location: Title and Abstract ("published … estimates"); 2.2; 3.1 (first paragraph); Limitations.
- Evidence:
  - The cross-check compares the archived 2018 release with the 2018 report. That validates the first-release values for data year 2018 only. First-release values for 2014–2017 and 2019–2024, which supply nearly all the revision comparisons, come from ten other releases that were never checked.
  - Where the check was run, 11 of 2,196 values (Latvia 2017 and Iceland 2018) differ substantively from what ECDC printed. Iceland 2018 is itself a first-release cell.
  - literature/ecdc_documentation_check.md shows the AER2019, AER2020, AER2023 and SAR2023 reports (the last with tables) were already in hand but not used for the cross-check.
- Why it matters: the title claims stability of "published" estimates, but the unit actually analysed is "the Atlas archived dataset". Archive-integrity errors would inflate or deflate revisions.
- Fix: extend report_crosscheck.py to the 2019-data (AER2019) and 2021-data (SAR2023) country tables. Alternatively, retitle to "archived releases" and restrict the claim in the Abstract and Discussion.
- New analysis needed: yes (or retitling).

### C3R12-04 — MODERATE — Pre-registration provenance is described more favourably than the record supports
- Location: Abstract; 2.1; 2.7; Table S1.
- Evidence:
  - The full data download and checksums (bb5452a, 16:56:37) were committed before the protocol (36d91d1, 16:58:10). The protocol already encodes archive structure learnt from that probe (31 groups, 30 countries, multi-version years, the exclusion rule). The code of the feasibility count "was not kept".
  - The A1–A3 results commit followed five minutes after the code commit (17:03 then 17:07).
  - The amendment is explicitly motivated by the null headline. D7, written three minutes after the amendment, shows part of U2 was infeasible, so the claim that U2 was untouched by data is hard to square. D6 and D7 timings are unverifiable.
  - The locked test and external predictions were re-read in at least seven unlogged post hoc scripts, although the text says "scored once".
  - No independent time-stamp exists. The author checklist item 7 (OSF deposit) is undone.
- Fix: state in 2.1 that the whole archive had been downloaded and structurally inspected before the protocol was written, that the thresholds were AI-proposed, and that the git history is the only time-stamp. Say the locked sets were re-inspected post hoc. Deposit the protocol on OSF or Zenodo if possible and say when.
- New analysis needed: no.

### C3R12-05 — MODERATE — "Numbers are checked by a script" is overstated, and small mismatches remain
- Location: Generative AI statement; scripts/check_numbers.py; Results 3.3; Table 4.
- Evidence:
  - check_numbers.py reads the .docx and builds its allowlist from every number appearing anywhere in manuscript_values.json and in all table and supplementary CSVs, plus a design-constant list including 1, 2, 3, 4, 5, 10, 20. A number passes if it exists anywhere, so mis-assigned numbers cannot be caught. I verified the headline numbers independently, and they are right.
  - Mismatches I found:
    - 3.3 says rankings correlated "at least 0.96"; Table 4 gives a minimum of 0.959.
    - Table 4's title says "replication in the food- and waterborne stream", while the Discussion says it is "not a replication".
    - cycle3b.json reports 60 late-entry Slovenian cells; the text says 58 without explaining the 2.
- Fix: correct the three items. Reword the AI statement to "headline numbers are generated from stored results and checked for presence". Preferably key each value to its template slot and make the check fail on a mismatch.
- New analysis needed: no.

### C3R12-06 — MODERATE — AI disclosure and authorship statements are placeholders, and review verification is circular
- Location: Generative AI statement; Author contributions; COI; Funding; Ethics statement; 2.1.
- Evidence:
  - No author exists, yet "the authors" decided, set and reviewed things. The model and version are "to be stated" although they are known to the pipeline. The authors' responsibility sentence is bracketed. Session logs "were not retained".
  - Hypotheses, thresholds, journal choice, code, analysis, literature search, text, and both the simulated reviews and the checking of revisions against those reviews were all done by the same model family. The disclosure does not say the review-and-verify loop is self-referential.
  - The ethics statement uses the boilerplate "study involving humans" and a bracketed instruction.
- Fix: name the model and version; state that reviewer simulation and revision verification were done by the same system without human adjudication; fill in or remove the authorship placeholders; for the ethics statement say "no human participants; public aggregate data". Remove "the authors" where the AI acted.
- New analysis needed: no.

### C3R12-07 — MODERATE — Data licence is unverified and data reproducibility depends on a live API
- Location: Data availability; data/DATASETS.md; .gitignore; AUTHOR_VERIFICATION_CHECKLIST items 4, 11, 21.
- Evidence:
  - CC BY 4.0 is attributed to ECDC's copyright page on the strength of an AI audit read on 3 December, with "authors to confirm" still in the statement. The repository DOI is a placeholder.
  - data/raw and data/interim (about 25 MB) are gitignored. Reproduction requires re-querying the Atlas, which the checklist itself says "may change". Only checksums are tracked.
- Fix: confirm the ECDC terms with a dated citation. Deposit the tidy archived tables (about 11 MB) with the code if licensing permits, and state the retrieval date and checksum. Insert the DOI or remove the "provided at" claim until then.
- New analysis needed: no.

### C3R12-08 — MODERATE — The novelty and absence claims rest on abstract-level checks
- Location: Introduction paragraph 2 ("have not, to our knowledge, examined…"; "we found no study"); claim_check.csv; Table S2.
- Evidence:
  - The claim check marks "SUPPORTS" for refs 27–31 by quoting abstracts that describe the study, which cannot support an absence claim. Refs 13, 14, 15 and 26 are "UNCHECKABLE". Screening counts were not recorded. Kim 2023 (ref 31) uses US farm data, not EARS-Net.
  - The vintage argument rests on a classic economics paper whose support was not checked (ref 26). The inline use of Jeffrey 2020 for "no model beat persistence" is abstract-only.
- Fix: soften to "we did not identify". Remove the "SUPPORTS" labels for the absence claim, or read full texts for 27–31. Record the screening counts.
- New analysis needed: no.

## Scores (1–10)
- Novelty: 6
- Rigour: 6
- Statistics: 5
- Reproducibility: 6
- Clarity: 7
- Journal fit: 7

## Recommendation
Major revision. I found no fabrication. Headline numbers reproduce from the stored revision tables, and disclosure is unusually frank. The remaining problems are the unsupported sampling-uncertainty conclusion, mislabelled pre-specification status, one-release validation behind a "published estimates" title, overstated verification and provenance claims, and unfinished authorship, AI and licence statements. I raise 8 issues: 3 MAJOR and 5 MODERATE.

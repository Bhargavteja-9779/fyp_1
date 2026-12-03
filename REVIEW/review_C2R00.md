# Review C2R00 - Editor desk check (Frontiers in Public Health, Original Research)

## Summary
The manuscript compares first-release EARS-Net country-level resistance percentages (data years 2014-2024) with the latest ECDC release (data to 2025). It reports that 5.3% of 9,392 cells were later withdrawn, that 1.6% of the 8,894 retained cells moved by more than 1 pp (the pre-specified 10% threshold was therefore not met), and that large changes cluster in P. aeruginosa and in releases up to 2021. Trend, map-class and ranking decisions rarely changed, and forecast evaluation was insensitive to data version. Scope (public-health surveillance data quality) fits the journal. The science is a transparent, mostly null study. The desk-check problem is that the submission package is not submittable as it stands: mandatory statements are placeholders, the AI statement does not meet Frontiers' own wording, and the RECORD checklist no longer matches the manuscript.

Desk-check findings verified: main text is about 5,000-5,500 words (6,757 words for the whole file including abstract, legends and references), well below the 12,000-word limit; 6 keywords (limit 5-8); 2 main figures + 4 tables, no stated limit for Original Research; section order Abstract/Introduction/Materials and Methods/Results/Discussion is correct; abstract is one structured paragraph without citations; data source is public and aggregated. The 4 tables are in markdown/csv form (the Word file should carry editable tables).

## Issues

### C2R00-01 | MAJOR | Mandatory statements are unfinished placeholders
Location: Data availability, Ethics, Author contributions, Funding, Conflict of interest sections.
Evidence: "[REPOSITORY DOI TO BE INSERTED...]", "[Authors to confirm with their institution.]", "[CRediT statement to be completed...]", "[Funding statement ...]", "[Conflict-of-interest statement ...]". No author names or affiliations anywhere.
Why: Frontiers states that incomplete or incorrect data availability statements block entry to review; COI and funding are required at submission. Code and data are claimed to be "available at" a location that does not exist, so the reproducibility claim cannot be checked by an editor.
Fix: Deposit the code, tidy archived data and protocol on Zenodo/Figshare with DOI (ECDC reuse terms permitting); complete CRediT, funding (state "no funding" if true), COI; add title page with authors, affiliations, corresponding author.
New analysis: no.

### C2R00-02 | MAJOR | Generative AI statement does not meet the journal's disclosure rule
Location: Generative AI statement; Acknowledgments.
Evidence: "Claude (Anthropic; model and version to be stated by the authors)"; the statement also says "[Authors to confirm after their own review:] The authors reviewed and take responsibility".
Why: Frontiers requires tool name, version, model and source, plus verification undertaken, and use affecting methods or analysis to be described in the Methods. AI wrote the code, ran the analyses, selected the journal, retrieved and checked references, simulated "peer review" and drafted all text. The Methods mention it in one sentence (2.1) but do not give model/version or what human verification of the code and numbers actually occurred. "Checked by a script" is self-verification by the same system. The accountability sentence is conditional, i.e. not yet true.
Fix: State exact model identifier and dates; describe human verification of code, data pulls and every ECDC-documentation reading; keep prompts/outputs as supplementary files (encouraged); remove brackets only once authors have genuinely done the review. Repeat the disclosure in the submission form.
New analysis: no.

### C2R00-03 | MAJOR | RECORD checklist is stale and mis-references the manuscript
Location: Supplementary File S1.
Evidence: Item 16 cites "Figures 2-3" (main text has only Figure 2); Item 17 cites "Sections 3.2-3.5" (Results end at 3.4); Item 17 says Table 2 holds SA1-SA7 (Table 2 shows SA1, SA2, SA5, SA6, SA7; SA3/SA4 are only described in text/columns); Items 1/RECORD 1.1 claim design is "in the title" (title names neither the design nor that it is retrospective); RECORD 22.1 and 22 point to empty placeholders; item 6/6.1 say "participants" = cells, but selection by threshold and withdrawal rules are only partly in Section 2.3.
Why: The checklist is a submission item, so an editor checking it will find references that do not exist. It also suggests earlier manuscript versions were checked rather than this one.
Fix: Regenerate the checklist against the final text with line numbers; add design term to title or abstract ("retrospective analysis of archived releases").
New analysis: no.

### C2R00-04 | MODERATE | Title does not state a result and is question-form
Location: Title.
Evidence: "How stable are published AMR surveillance estimates? An analysis of archived EARS-Net releases for data years 2014-2024".
Why: Frontiers guidance discourages question-only and unassertive titles and asks to state the main result where possible; "AMR" and "EARS-Net" abbreviations are in the title/abstract and keywords. The real finding (mostly stable, 5.3% withdrawn, concentrated in P. aeruginosa/pre-2021) is not in it.
Fix: e.g. "Revisions of published EARS-Net antimicrobial resistance estimates, 2014-2025: mostly stable, with changes concentrated in Pseudomonas aeruginosa and releases before 2021" (spell out abbreviations).
New analysis: no.

### C2R00-05 | MODERATE | Title page items and scope statement absent
Location: first page.
Evidence: no word count, figure/table count, scope/contribution statement (200 words); the author checklist item 19 admits this. Running title given although Frontiers lists none (harmless).
Fix: add; note the abstract has no stated word limit (NOT FOUND in guidelines), so keep it at or under 350 words (current is roughly 330).
New analysis: no.

### C2R00-06 | MODERATE | Abstract number inconsistent with its interval
Location: Abstract and Section 3.4.
Evidence: "changed one-year-ahead forecast error by at most 0.03 pp (95% intervals -0.06 to 0.03 pp...)". An "at most 0.03" point estimate with an interval reaching -0.06 reads as contradictory; the pooled-versus-per-model meaning is not stated. Also "11 of 30,977 estimate-release steps" appears in the abstract without defining a "step".
Fix: say "point estimates within 0.03 pp; 95% intervals within -0.06 to 0.03 pp"; define cell-step in the abstract or drop it.
New analysis: no.

### C2R00-07 | MODERATE | Ethics statement and secondary-data scrutiny
Location: 2.8, Ethics statement.
Evidence: bracketed request for the authors to confirm with their institution; no committee or exemption authority named. Frontiers asks that exemption reasons be stated in the generated statement and may request a letter. Frontiers also applies extra validation expectations to submissions consisting solely of computational analysis of public data.
Why: The study is plainly exempt in substance, but the statement must name who decided. Editors may query the "public data only" design, particularly with an AI-heavy workflow and a null primary result.
Fix: obtain a written institutional exemption/not-human-subjects determination and cite it; in the cover/scope text argue why the work is an original data-quality study with an internal sensitivity-analysis design and a second ECDC stream as consistency check rather than a bioinformatics exercise.
New analysis: no.

### C2R00-08 | MODERATE | Plagiarism and self-overlap not checked on full text
Location: Author checklist item 17; Section 2.1.
Evidence: the only similarity check covers abstracts of cited papers; full-text iThenticate not run. Large parts of Section 2.1/2.4 and the Discussion paraphrase ECDC report wording (footnotes about inclusion rules, thresholds). No statement whether a preprint exists; none is cited.
Why: Frontiers runs plagiarism software on every submission and rejects on high overlap; reuse of ECDC text without quotation can trigger it. Also the repository README and Supplementary Table S1 text will be public before/alongside the paper (self-overlap with a repository README or Zenodo record is normally acceptable but should be declared).
Fix: run full-text similarity on manuscript and supplement; quote or reword ECDC text; declare any preprint/repository text.
New analysis: no.

### C2R00-09 | MODERATE | Pre-registration claim is overstated for an editor reading it
Location: 2.1, Abstract ("self-registered protocol"), Table S1.
Evidence: protocol v1 commit on the same day (2026-12-01) as the data retrieval; the amendment was committed four minutes before its results; D6 timing "cannot be independently verified"; 19 deviations/additions (D1-D19) plus a block of analyses added after AI-simulated review. Most of the Results (Sections 3.2-3.3 and half of 3.1) are post hoc.
Why: "pre-specified" language in the Abstract and conclusions will be read as registered. Frontiers' honest-reporting standard requires clear labelling; the manuscript does label, but the Abstract mixes the two in one sentence ("Post hoc, P. aeruginosa accounted for most...") and the headline conclusion ("Users should check P. aeruginosa and pre-2021") is itself post hoc.
Fix: in the Abstract and Conclusions label the P. aeruginosa/pre-2021 recommendation as exploratory; add the commit hashes as a timestamped OSF/Zenodo deposit (checklist item 7).
New analysis: no.

### C2R00-10 | MODERATE | SA2 is not a first-release comparison and extends outside the stated data window
Location: Table 2 (SA2), Section 3.1.
Evidence: SA2 is "data years 2000-2013 (2014 release vs latest)": the "first release" is a 2014 release that contains data years 2000-2013, not the release in which each year first appeared. Yet it is used to state "Data years 2000-2013 were revised more often (3.3%)". Title and Abstract say data years 2014-2024.
Why: Mixes release lag definitions (up to 11 releases after) with the primary definition; the comparison with 1.6% is then not like with like, and conflicts with the "first-release" definition in 2.3.
Fix: label SA2 as "earliest available release" and exclude it from statements about first-release revisions, or restrict to like-for-like lag.
New analysis: no (relabel).

### C2R00-11 | MINOR | Figure and table presentation for production
Location: Figures 1-2; Tables.
Evidence: Figure 1 arrows leave the cells box and enter only one of the four analysis boxes; text at roughly 8 pt or smaller in Figure 2 panel B labels risks falling below the 8 pt rule at 180 mm; panels use colour only (single blue) so accessibility is fine; no alt text; TIFF files exist (good). Tables are markdown/CSV; the DOCX must carry them as editable tables.
Fix: redraw arrow fan-out in Fig. 1, check final-size legibility, add alt text.
New analysis: no.

### C2R00-12 | MINOR | Referencing style and abbreviation load
Location: references; throughout.
Evidence: Vancouver-numbered with full DOI; reference style for the journal "NOT FOUND" in the guideline summary; "pp", "SA1-SA7", "R1/R2", "%R", "H1/H2", "cell-step" used heavily; text says "Figure 2C" in legend but the Results text cites only 2A and 2B.
Fix: confirm style on Frontiers help center; reduce non-standard abbreviations (use only if used four or more times and defined); cite Figure 2C in text.
New analysis: no.

## Fewer-than-five note
Nine MAJOR+MODERATE issues are raised, all about submission readiness rather than the science. I did not raise new scientific objections because the primary numbers I spot-checked against results/manuscript_values.json (498 withdrawn, 8,894 retained, 1.6%, 5.5% P. aeruginosa, kappa 0.987, persistence MAE 3.04, 8 of 12 worse than persistence, withdrawal causes 210/166/113/9) match the manuscript. Minor note: S2 lists 221 S. pneumoniae penicillin cells but 210 are labelled "measure changed" (the other 11 fall under the threshold cause); the text is consistent with the cause classification but should say so.

## Scores (1-10)
Novelty 6; rigour 6; statistics 6; reproducibility 5 (no deposited code/DOI yet, AI-driven pipeline not human-verified); clarity 6; journal fit 7.

## Is it worth sending to review?
Content: yes, after the package is completed. As it stands (placeholders, incomplete AI disclosure, stale checklist) the desk check would fail at Frontiers' integrity/administrative screen.

## Recommendation
Major revision (return to authors before sending to external review; not a scientific reject).

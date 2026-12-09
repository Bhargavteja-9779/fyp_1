# Review C3R10 – Associate Editor, Frontiers in Public Health (decision: send out for review or not)

## Summary of the paper
The authors compare every first-release EARS-Net country-level %R estimate (data years 2014–2024, ECDC Surveillance Atlas archives) with the same estimate in the latest (2025) release. They find 89.6% unchanged and 1.6% changed by more than 1 pp (below their self-set 10% threshold). A further 5.3% of cells lost their published percentage. Large revisions cluster at the 2019 and 2021 releases in two *P. aeruginosa* indicators, which they attribute, with hedging, to definitional or breakpoint changes. Trend, map and ranking assessments rarely change. A second hypothesis, that using revised data alters forecast evaluation, is called inconclusive because the test periods were scarcely revised. The paper is a descriptive data-quality note with a large, post hoc and AI-generated analysis apparatus. The protocol, hypotheses, thresholds, internal reviews and drafting were all AI-produced and the work is self-registered.

## Editorial view
The question (do published AMR surveillance numbers move?) is legitimate and the analysis is carefully audited. The manuscript is nonetheless not in a state I would send out. The public-health meaning of the central metric is not established. The headline message is selectively framed. Half of the design (H2) yields no information. The text is close to unreadable in the Results. Mandatory submission elements are missing. Details follow. Items already handled well (disclosure of AI use, post hoc labelling, withdrawn-cell accounting, exposure confounding caveat) are not repeated.

## Issues

**C3R10-01 – MAJOR – The 1 pp / 10% yardstick has no public-health rationale and is below the paper's own noise floor.**
Location: Abstract, 2.1, 2.4, 3.1, Table 4.
Evidence: thresholds are "set by the authors without an external benchmark". Supplementary Text S1 / Table 4 give a median minimum detectable year-on-year change of 5.4 pp (IQR 2.6–10.8), and persistence MAE is about 3 pp. A 1 pp revision is therefore far smaller than the sampling error that every user already lives with.
Why it matters: H1 was "not supported" against a bar that is arbitrary, and the reader cannot tell whether 1.6% is reassuring or alarming. Conversely, the 1 pp rule is trivially unreachable for the 12.5% of cells with %R below 1%.
Fix: justify the margin by a decision consequence. Examples are ECDC map-class boundaries, EU-target distance, or a trend-class flip, and report the share of revisions that cross such a boundary as the primary outcome. Otherwise state that H1 is purely conventional and drop "threshold not reached" as a conclusion.
New analysis: partly. A boundary-crossing outcome is already partly available from the map-class analysis and should be promoted to primary.

**C3R10-02 – MAJOR – "Most changes lay within the sampling uncertainty" is a misleading comparison and appears in the Abstract and Conclusions.**
Location: Abstract Results and Conclusions, 3.1, Discussion para 1.
Evidence: a revision (latest minus first release) is compared with the half-width of the first-release binomial CI. Revisions are not resampling draws. They arise from re-uploads, recalculations and rule changes. The analysis itself shows systematic one-directional shifts (46 of 47 piperacillin–tazobactam revisions downward, mean -3.2 pp). "Most changes" is also computed over all 927 changed cells, including 780 sub-1-pp changes of trivial size, so it is nearly guaranteed. Among the 146 large revisions, 115 (79%) are "within" the interval, which says only that the intervals are wide.
Why it matters: it conveys false reassurance. A systematic bias in a whole indicator is not made harmless by a wide interval at cell level.
Fix: remove the claim from the Abstract and Conclusions, or restate it as "single-cell revisions were small relative to the sampling interval of the annual estimate". Add the systematic component, namely the indicator-level mean signed revision with indicator-clustered CI, as the relevant uncertainty comparison.
New analysis: no, reframing plus one summary.

**C3R10-03 – MAJOR – The headline ("mostly stable", Title and Conclusions) rests on a favourable denominator choice; the paper reports roughly ten competing summaries with no clear primary.**
Location: Title, Abstract, 3.1.
Evidence: 1.6% (primary); 2.0% (largest deviation at any release); 3.4%, 3.0% and 5.8% (partial withdrawal bounds); 6.9%, 7.2%, 7.5% and 11.6% (withdrawals as changes); 20.8% of series with a large revision or withdrawal; 39.6% of series with any change; 2.2% for cells with %R of 5% or more. The primary excludes the 498 withdrawn cells and 58 late-entry cells. The largest block of these is 210 *S. pneumoniae* penicillin cells, a series that users can no longer obtain as %R. The pooled figure also averages exposed old years with barely exposed recent years (11.6% in 2014–2017 vs 0.3% in 2021–2024).
Why it matters: the title and conclusion sentence select the most benign summary. Taking the paper's own composite for older data years, the pre-specified 10% bar is exceeded. Whether a user of a 2014–2017 series would find the data "mostly stable" depends entirely on this choice.
Fix: pre-state one user-centred primary (for example the share of cells whose published percentage differs by more than 1 pp or is no longer available, by lag since first release), report it in the Abstract, and show the others once in a table. Retitle to something like "Published EARS-Net estimates changed rarely, but with concentrated, large revisions" or add the lag qualifier. Present results as a function of releases elapsed, not pooled.
New analysis: no, restructuring (Table S9 already has the lag data).

**C3R10-04 – MAJOR – Public-health relevance and applicability are asserted but not shown; the EU-target link is inconsistent.**
Location: Introduction paragraph 1, 3.2 last sentence, Discussion.
Evidence: the Introduction says EU 2030 targets are expressed as incidence of resistant bloodstream infections. The Results then test "the three indicators used in EU targets" using %R baseline-year revisions (2 of 86). Incidence depends on population and on the pathogen-level count, not %R, so this test does not show that target baselines are stable. No analysis or example shows a national action plan, ranking or policy statement that would have been different. The population of users who actually use first-release numbers months after a newer release exists is not characterised. Most analysts download the current Atlas.
Why it matters: a journal of public health needs a consequence. At present the study concludes that the data seldom change, in a way that does not affect anyone's decision, while the one practical advice item (use a single current release) is generic.
Fix: either compute baseline-year (2019) revisions for the incidence indicator if ECDC publishes it, or remove the EU-target sentence. Add a concrete worked example, such as a published trend statement or country ranking from an older report re-evaluated against the current release. State plainly who is affected.
New analysis: yes for the worked example, otherwise a deletion.

**C3R10-05 – MAJOR – H2 (forecasting) is an uninformative half of the paper that inflates length and complexity and invites misreading.**
Location: 2.6, 3.4, Abstract, Discussion para 3, Supp Table S6 and Fig S1/S3.
Evidence: H2 is declared "inconclusive" because the locked test (2021–2023) and external (2024–2025) targets were scarcely revised. This was predictable at design time, since the authors' own release-step analysis shows near-zero revisions after 2021. The protocol had no decision rule for H2. Seven models, unequal tuning (1 to 12 configurations), 14 Holm contrasts, a simulation and a post hoc tuning-period analysis fill the Results. The side findings are "no model beat persistence" and "8 of 12 comparisons significantly worse". These are unrelated to revision, rest on an untuned baseline, and are one citation away from being over-generalised. The only suggestive signal (piperacillin–tazobactam, -0.20 pp, CI -0.41 to -0.004) comes from tuning targets, is unadjusted and not confirmed.
Why it matters: the reader is asked to absorb a large null result that cannot answer its own question. It dilutes the central message and the abstract's final sentence of the Results.
Fix: move H2 to a short Supplementary or one-paragraph Results note stating a power-limited null, delete the model-ranking commentary, and remove "H2 inconclusive" from the headline claims, or keep only the positive-control result as a design lesson. If kept, give the revision-exposed 2016–2020 analysis, not the locked periods, as the main H2 test, with a prespecified-looking rule.
New analysis: no.

**C3R10-06 – MAJOR – Results section is not readable; Abstract is over-dense.**
Location: 3.1 (a single paragraph of roughly 900 words with about 70 numbers), 3.2, 3.4, Abstract (348 words, at the Frontiers 350 limit, about 35 numerals).
Evidence: for example, 3.1 mixes first-release counts, withdrawal causes, series-level, pooled-count, country, period, margin, SA and bound analyses without sub-headings. Several statistics need three-level qualifiers ("95% CI resampling indicators and countries jointly").
Why it matters: an editor or reviewer cannot verify the primary result against the Abstract, and the paper does not meet Frontiers' clarity requirement. Real reviews (patterns file, checklist items 14 and L) flag overloaded sections and main results hidden in text.
Fix: split 3.1 into 3.1a primary result, 3.1b withdrawals, 3.1c sensitivity (point to Table 2), 3.1d alternative margins and periods (point to a supplementary table). Cut the Abstract to 4 or 5 numbers (primary share, lag-specific share, withdrawn share, concentration, trend change) and delete the fourth-level qualifiers. Put minor margins into a table rather than prose.
New analysis: no.

**C3R10-07 – MAJOR – Pre-registration claims are weaker than the text implies; hypothesis and threshold provenance are a material limitation.**
Location: 2.1, Table S1 (D1–D26, amendment v2), Abstract Methods.
Evidence: protocol, hypotheses and thresholds were AI-proposed and self-committed to a repository without external time-stamp; 26 numbered deviations, one amendment made after seeing primary results and an "AI benchmark scoring", and the primary pre-specified mixed model for correlates was abandoned (Table S3), so one of the stated research questions is unanswered. D6 and D7 timings are unverifiable ("13 seconds"). The Abstract says "Following a protocol committed to a version-controlled repository", which a reader will take as pre-registration.
Why it matters: the paper's credibility rests on a pre-specified design, but the deviations list and the unverifiable timings show considerable analytic flexibility, much of it applied to the same data after results were known. The negative H1 result is robust to this, but the many descriptive claims are not.
Fix: state in the Abstract that the protocol was self-registered, not independently time-stamped, and state the number of post hoc analyses. Either deposit the protocol in OSF or Zenodo now (an honest later deposit with a hash of the original commit) or remove the word "pre-specified" from the Abstract. Say explicitly that the unanswered correlates question is a deviation from the protocol.
New analysis: no.

**C3R10-08 – MAJOR – Validity of the "first release" and "archive" construct rests on a single printed-report check that itself found discrepancies.**
Location: 2.2, 3.1 first sentence, Limitations.
Evidence: archive integrity was checked against only the 2018 report; 11 of 2,196 values (Latvia 2017 and Iceland 2018) differed substantively, and 4 differed by four isolates. The Atlas gives no publication dates. Release identity comes from dataset codes, two with non-standard suffixes (2024, 2025). Where a year had two archived versions the later was used. Data years in each archived dataset are described as "all data years published at that time" without verification beyond one year.
Why it matters: if archived datasets were regenerated after publication, the "first release" is not what users saw and the revision rate is mismeasured, in either direction. A single report cannot establish this for 11 releases.
Fix: repeat the printed-report cross-check for at least one more report in the 2019–2021 window, where large revisions occur (ECDC reports on 2019/2020 data), and state the match rate there. Report the dataset-code to publication-date mapping from an independent source, such as the ECDC web page or Wayback captures, for all 11 releases.
New analysis: yes, extra checking at the aggregate level.

**C3R10-09 – MODERATE – Piperacillin–tazobactam and combined-resistance mechanism statements are speculative and partly contradictory in their framing.**
Location: 3.2, Discussion para 2, Table 3 caption.
Evidence: Table 3's caption says the combined-resistance indicator change is "a documented definitional change rather than a data correction", while the Results state that no ECDC text says earlier years were recalculated, and that this is the authors' inference. The piperacillin–tazobactam downward shift is linked to EUCAST rules though "tested counts also changed in most affected cells". The Discussion then calls the mechanism "unconfirmed".
Why it matters: the table caption states as fact what the text says is inference, and this is the paper's main explanatory finding.
Fix: align the caption with the text ("inferred from archived values"). State both alternatives in the Abstract or drop the mechanism language from it. Consider contacting ECDC and reporting their answer, which is cheap and decisive.
New analysis: no (query ECDC).

**C3R10-10 – MODERATE – Withdrawn S. pneumoniae penicillin cells: counts-based "same percentage" claim is unclear.**
Location: 3.1, Discussion para 1, Supplementary File S2.
Evidence: 210 withdrawn cells are labelled "measure changed to non-wild-type percentage", and S2 shows counts still exist for them. The text states that %R recomputed from these counts is within 1 pp of the first release for 358 of 369 cells with counts, and the Discussion says counts "implied the same percentage". If the counts are non-wild-type counts, they cannot normally reproduce a resistant-only percentage within 1 pp in nearly all cells; if they are resistant counts, the measure did not change.
Why it matters: this is a key supporting evidence for the "mostly administrative" characterisation of the 5.3% withdrawal and for the lower withdrawal bounds (3.4%, 5.8%).
Fix: state exactly what the latest-release numerator is for these cells and show the penicillin cells separately in that comparison.
New analysis: yes, a small split by cause.

**C3R10-11 – MODERATE – SA2 and the "older data years" comparison are not like-for-like and are presented as revision evidence.**
Location: 2.4, 3.1 (SA2 3.3%), Table 2.
Evidence: for 2000–2013 the baseline is the 2014 release, not the data year's own first release, so the exposure and the denominator differ from the primary. It is nevertheless displayed in the same table and used to say older data were "revised more often". SA1, SA5 and SA3 are identical or near identical to the primary by construction (SA5 changes the trend window, which cannot affect revision). They are listed as pre-specified sensitivity analyses that add no information.
Why it matters: the sensitivity analyses do not stress the primary result, so "robust to SA1–SA7" is hollow. Only SA6, SA7 and the post hoc indicator resampling actually test it.
Fix: label SA2 as a different estimand; drop or relegate SA1, SA3 and SA5 to a one-line note.
New analysis: no.

**C3R10-12 – MODERATE – Sub-cell results lean on small clusters and unadjusted/exploratory tests while being given prominence.**
Location: 3.1 (country shares), 3.2 (episodes, regions, "DE, ES, NL, IT 65% of changed cells"), Figure 2B/2C.
Evidence: country shares range 0 to 5.6% over 30 countries, with no uncertainty. Figure 2B uses Wilson intervals that treat cells as independent, which the caption admits understate uncertainty, and the figure still shows *P. aeruginosa* with narrow bars. Figure 2C shows a falling curve that is, by the authors' own account, mainly exposure and not time of publication. Panel A is a log-count histogram where the key "tails" are single cells.
Why it matters: figures give a stronger visual impression than the text's caveats. A reader will see "revisions are declining over data years" (a trend that cannot be separated from exposure).
Fix: replace Panel C with revisions by release step (Table S4 data, which is the actual causal axis), and use indicator-clustered intervals in B.
New analysis: no, re-plot.

**C3R10-13 – MODERATE – Trend and ranking stability are largely uninformative by construction, and the Abstract states 0.6% without that qualifier.**
Location: Abstract ("Trend classes changed in 0.6%"), 3.3, Table 2 column.
Evidence: 68% of assessments show no trend in either version, overlapping windows are counted as independent, the method is a generic Cochran–Armitage emulation that "does not reproduce ECDC's own", and the ranking Spearman rho median is 1.000. The informative figures (2.0% among trending, 5.1% among windows with changed counts) are only in the body.
Why it matters: the Abstract number looks like a decision-level reassurance but is a floor effect.
Fix: report the conditional figure (2.0%, or 41 of 2,101) in the Abstract and mark kappa and Spearman as non-informative, or remove them.
New analysis: no.

**C3R10-14 – MODERATE – Scope and novelty of the claim "no published quantification" and generalisation.**
Location: Abstract, Introduction last paragraph, Limitations.
Evidence: the search is one-day, screening counts "were not recorded", yet the Abstract says "We found no published quantification". Only one pathogen-surveillance network and one data portal are studied. The FWD-AMR check is weak (one or two steps). The Discussion generalises advice to "analysts" and to AMR surveillance and notes GLASS "may not transfer".
Why it matters: negative-novelty claims with unrecorded search effort are not verifiable, and the generalisation is thin.
Fix: soften to "to our knowledge" in the Abstract, report search yields, and confine advice to EARS-Net and the Atlas.
New analysis: no.

**C3R10-15 – MAJOR (journal requirements) – Submission package is incomplete and unsuitable for sending out.**
Location: title page, Data availability, Ethics, Author contributions, Funding, COI, Generative AI statement.
Evidence: there are no authors or affiliations. The repository DOI is "[TO BE INSERTED]". The CRediT, Funding and COI statements are placeholders. The AI model and version are "to be stated". The data licence ("CC BY 4.0 ... authors to confirm") and ethics wording ("authors to confirm") are unconfirmed. The statement "The authors reviewed and take responsibility" is bracketed and unconfirmed. Full AI session logs were not retained. Reference 4's access date and the searches are dated December 2026 while there is no human accountability statement. Frontiers requires named human authors who take responsibility, and a working data-availability link at submission.
Why it matters: these are not formatting niceties. Without accountable authors and a resolvable repository, the paper cannot enter peer review, and reproducibility claims cannot be checked.
Fix: complete all placeholders before submission. Deposit the code and derived data (Zenodo) and insert the DOI. State the AI model and version. Confirm the licence with ECDC.
New analysis: no.

**C3R10-16 – MINOR – Internal consistency and wording.**
Location: Abstract vs 3.1; Table 1 caption.
Evidence: the Abstract says "11 of 30,977 estimate–release steps changed" but the same paragraph's denominator is "cells compared" in S4, not estimates; "7.2%" in 3.1 versus 6.9% elsewhere for similar composites (different definitions, not signposted); Table 1 lists 31 groups while analyses use 29; "Word count 4598" disagrees with the roughly 4,700 words I count from Introduction to Discussion; Introduction states the 2019 EUCAST change redefines "I" while the Results link it to piperacillin–tazobactam without a source for that indicator.
Fix: harmonise terms (cell, estimate, step) and recheck the word count.
New analysis: no.

## Scores (1–10)
- Novelty: 5. A useful but narrow data-quality question on one network. Methodologically routine.
- Rigour: 5. The audit work is substantial, but the construct (first release) is only weakly validated and the threshold is arbitrary. The framing is selective and there is high analytic flexibility.
- Statistics: 5. Clustering is handled better than in earlier rounds, but the noise-floor comparison is misleading and the exploratory subgroups are heavily used.
- Reproducibility: 6. Code and fixed seeds are described, but the repository DOI is missing and AI session logs were not kept.
- Clarity: 3. The Results are overloaded, the Abstract is dense, and half the paper is a null H2 analysis.
- Journal fit: 4. Public-health consequence is not demonstrated, and the submission is incomplete (authors, statements, DOI).

## Recommendation
Major revision. In editorial terms: do not send out in the present form. Return to the authors for a restructured, shorter paper with a user-centred primary outcome, a demonstrated public-health consequence, H2 reduced to a supplement, and a complete submission package. The several MAJOR issues are all fixable with reframing and modest additional checking. I do not consider the work fatally flawed.

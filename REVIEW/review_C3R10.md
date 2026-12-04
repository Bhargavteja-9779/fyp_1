# Review C3R10 — Associate Editor, Frontiers in Public Health (send-out / decision check)

## Summary of the paper
The authors compare every first-release country-level EARS-Net %R estimate (data years 2014–2024) with its value in the latest ECDC-archived release (data to 2025). Among 8,894 retained estimates, 89.6% are unchanged and 1.6% changed by more than 1 pp, below their self-set 10% threshold. A further 5.3% of first-release estimates lost their published percentage. Large revisions cluster at the 2019 and 2021 releases in two *P. aeruginosa* indicators. Trend, map-class and ranking assessments rarely change, and a forecast-evaluation test (H2) is called inconclusive because the test periods were barely revised. The authors conclude that published estimates are "mostly stable". The protocol, hypotheses and thresholds were AI-proposed and self-registered. All internal reviews were AI-simulated.

## Overall editorial view
This is a transparent, carefully caveated descriptive data-quality study, but as submitted it is not ready for send-out. The submission is incomplete against journal requirements (authorship, funding, conflict of interest, repository DOI and AI model version are placeholders). The headline "mostly stable" is framed on the most favourable denominator. The central validity assumption, that archived releases are faithful snapshots, is verified for one release that is not where the revisions occur. The only public-health-relevant question (why revisions happened) is left as speculation. About a quarter of the paper (forecasting, H2) is an uninformative null by the authors' own positive control.

## Issues

**C3R10-01 — MAJOR — Archive fidelity not verified where it matters.**
- Location: 2.2, 3.1 (cross-check), Limitations.
- Evidence: the only integrity check compares the archived 2018 release with the printed 2018 report (2,196 values). The revision events that drive every conclusion are the 2019 and 2021 releases. Section 2.3 admits the 20-isolate threshold "in the archived data was applied to all years", i.e. older archived releases are already retro-processed. Eleven archived values differed substantively from print even in the one checked release. The Atlas gives no publication dates.
- Why it matters: if ECDC re-served old datasets after reprocessing, "first release" is not what users saw. The size and timing of revisions, and the pip-tazo and combined-resistance events, may partly be archive artefacts. The study's main outcome is then mismeasured, in both directions.
- Fix: cross-check the archived 2019 and 2021 releases against the printed or PDF country tables of the 2019 and 2020/2021 reports (at least for the *P. aeruginosa* indicators and a random sample of others), or against Wayback or ECDC-supplied snapshots. If this cannot be done, state in the Abstract that "first release" means "archived dataset labelled with that release", not "as published".
- New analysis: yes (data extraction from PDFs).

**C3R10-02 — MAJOR — Headline framing uses the most favourable denominator.**
- Location: title, Abstract, Discussion para 1, final sentence.
- Evidence: 89.6% unchanged is among 8,894 retained cells. Of all 9,392 first-release estimates, about 85% (7,969/9,392) are both still published and unchanged. For data years 2014–2017, withdrawal alone affects 11.6%. At the 2019 and 2021 releases 6.7% and 5.7% of all compared cells changed at all (Table S4). 12.5% of cells have %R < 1%, where a >1 pp change is near-impossible, and these dilute the denominator.
- Why it matters: "mostly stable" in the title and "stable for most indicators" in the conclusion go beyond a 1 pp absolute margin on a diluted base. Users who need older data years (the ones that matter for trends) face about one in ten estimates changing or disappearing.
- Fix: give the all-first-release unchanged-and-still-published share (about 85%) in the Abstract. Make the primary margin relative or restrict it to %R ≥ 5%. Soften the title to something like "Most published ... estimates were unchanged, but 2014–2017 data years and two indicators were not".
- New analysis: minor (recomputation from existing outputs).

**C3R10-03 — MAJOR — Mechanism of revision left unresolved, and the pre-specified mechanism analysis was dropped.**
- Location: 2.4, 3.2, Discussion para 2, Table S3.
- Evidence: RQ2 and A2 were pre-specified, but the mixed model was "unstable". The Bayesian OR for log(n) is 0.76 against 1.11 in the frequentist fit, and the country-clustered GLM for *P. aeruginosa* is 3.10 (0.98–9.84). Section 3.2 says re-uploaded or reprocessed data is "an equally plausible explanation". The paper says there is no ECDC statement for pip-tazo and that the recalculation of combined resistance is the authors' "inference". For 46 of 47 changes the direction is downward.
- Why it matters: whether users face breakpoint recalculation, data correction or definitional change determines the public-health advice. The paper cannot say.
- Fix: contact ECDC/EARS-Net (or the Atlas helpdesk) for the processing history of the 2019 and 2021 releases, and report the reply. Otherwise state in the Abstract and Conclusions that the cause is unknown, and remove the mechanism-implying phrases from the Discussion.
- New analysis: no (external information); optional descriptive analysis.

**C3R10-04 — MAJOR — Journal and ethical requirements not met.**
- Location: Author contributions, Funding, COI, Data availability, Ethics, Generative AI statement.
- Evidence: every one of these is a bracketed placeholder. There is no author list or affiliation. The repository DOI is missing. The AI model and version are "to be stated". The "authors reviewed and take responsibility" sentence is bracketed. The CC BY licence is "authors to confirm".
- Why it matters: I cannot judge accountability or send the paper out. Frontiers requires human authors who take responsibility. The disclosure is currently inadequate: the model version is missing, the session logs were not retained, and the human role in design and validation is unconfirmed.
- Fix: complete all fields with real authors. Deposit the code and data with a DOI. State the model and version, and what humans verified (data pull, numbers, references). Confirm the licence with ECDC.
- New analysis: no.

**C3R10-05 — MAJOR — The forecasting (H2) component is uninformative by design and dilutes the paper.**
- Location: 2.6, 3.4, Abstract, Fig. S1/S3, Table S6.
- Evidence: the authors knew from the 2021–2025 exposure that locked periods would be barely revised (1,628 of 1,669 external targets identical by construction). The positive control shows detection only if at least 2% of targets shift by 5 pp, 5% by 2 pp or 10% by 1 pp. "Inconclusive" is the only possible result. The section reports unequal tuning, 8 of 12 models significantly worse than persistence, and a Holm-significant +0.012 pp contrast that is clinically meaningless. The exposed-period test uses tuning targets.
- Why it matters: seven models, tuning and Holm contrasts occupy about a quarter of Methods and Results, add forking paths, and do not answer a public-health question. The Abstract spends a sentence on a non-result.
- Fix: move the forecasting analysis to a supplement (or a separate paper). In the main text keep two sentences, with the exposed-period persistence result and the pip-tazo caveat. Drop "no model beat persistence" from the main text, since the design cannot support it.
- New analysis: no.

**C3R10-06 — MODERATE — "Within sampling uncertainty" misframes revisions.**
- Location: Abstract, Conclusions, 3.1, Discussion.
- Evidence: only 36 of 927 changed cells, and 31 of 146 revisions above 1 pp, exceed the half-width of the first-release binomial interval. This is used to say "most changes lay within the sampling uncertainty of the published estimate".
- Why it matters: a revision is a change to the same published quantity, caused by reprocessing or by added or removed isolates, not by sampling. Being inside a CI does not make a published number less revised. Moreover, 146 revisions each above 1 pp comparing to a half-width that is wide for small n is nearly tautological for small cells. The sentence can lead readers to discount the *P. aeruginosa* events.
- Fix: delete this from the Conclusions, or present it only as "most revisions would not have been distinguishable from noise in a single year", with the narrow caveat, stratified by n.
- New analysis: no.

**C3R10-07 — MODERATE — Primary threshold and "pre-specification" carry little weight.**
- Location: 2.1, 2.3, Preregistration.
- Evidence: the 1 pp and 10% thresholds were chosen by the AI authors, "without an external benchmark". The protocol was committed on 1 Dec 2026 after a feasibility count that already showed 17,524 of 18,380 cells in at least two releases. The data were retrieved, and all analyses and nearly all reviews were run, within four days. The protocol's "(none yet)" deviation line is stale. D6 and D7 have timing that cannot be verified. There was no external time-stamp.
- Why it matters: "H1 not supported" is the result of rejecting a hypothesis that was built so that it could be rejected. The reader gets no anchor for what a tolerable revision is for users.
- Fix: justify the margin by user need (for example, the ECDC map-class width, or the smallest change that would shift an EU-target status). Report the share of revisions that alter a decision. Otherwise present the work as exploratory descriptive, and drop the hypothesis-testing frame.
- New analysis: minor.

**C3R10-08 — MODERATE — Public-health consequences are asserted, not shown.**
- Location: Intro, 3.2–3.3, Discussion.
- Evidence: the EU-target link is a single sentence (2 of 86 baseline estimates changed by more than 1 pp). The trend emulation is a generic Cochran–Armitage test that "does not reproduce ECDC's own trend analyses", with kappa 0.987 "high partly by construction". The practical advice (use one release) is trivial. No case is shown where a published conclusion, national plan or target status would differ between versions.
- Why it matters: for Frontiers in Public Health, relevance rests on consequences for those who use the data.
- Fix: reproduce ECDC's actual published trend classification and EU-target status for the 2019 baseline and 2025 progress with first versus latest data, and report whether any country flips. Or reduce the claims.
- New analysis: yes.

**C3R10-09 — MODERATE — Proliferation of alternative "change" definitions confuses the message.**
- Location: Abstract, 3.1, 2.4.
- Evidence: more than 10 variants (1.6, 6.9, 7.2, 3.4, 3.0, 2.0, 1.7, 11.6, 5.8 and others), three withdrawal bounds, three CI methods and many margins, in a single 900-word Results paragraph. The Abstract mixes four of them.
- Why it matters: it is hard to know which quantity answers which question, and it invites choosing the most flattering one.
- Fix: define three outcomes (value changed >1 pp; value withdrawn; either) with one CI method each in a single table. Move the other bounds to supplementary material, and break 3.1 into subsections.
- New analysis: no.

**C3R10-10 — MODERATE — Generalisability and the 'second system' check are overstated.**
- Location: Intro, Limitations, Table 4.
- Evidence: the FWD-AMR check covers 2019–2021 only (releases 2022–2024 return nothing), has 700 cells, and 10 of 10 large historical revisions fall in one *Salmonella* indicator. It is a "consistency check" with 35 of 735 cells withdrawn. Everything else is one ECDC archive. Frontiers readers may take "AMR surveillance estimates in Europe" as generic.
- Why it matters: the title and conclusion refer to published AMR surveillance in Europe, not to one system's archived datasets.
- Fix: put "EARS-Net" in the title. Say in the Abstract that data after 2021 are barely tested.
- New analysis: no.

**C3R10-11 — MINOR — Presentation.**
- Location: Figures, Tables, Section 3.1.
- Evidence: Fig. 1 is a decorative flow with a misplaced arrow and no numbers (no cell counts, no releases). Fig. 2B shows pathogen aggregates when the story is two indicators. Table 2 repeats SA5 rows whose revision columns are identical to the primary analysis. Table 3 has "PiperacillinTazobactam" typo and mixed CI availability. Section 3.1 is one paragraph of about 900 words. Methods 2.4 is a single sentence list.
- Fix: replace Fig. 1 with a numbered cell-flow diagram (9,392 → 498 withdrawn → 8,894). Plot indicators in Fig. 2B. Drop SA5 from Table 2. Fix the typo. Split Results.
- New analysis: no.

**C3R10-12 — MINOR — Word count and abstract.**
- Location: front matter, Abstract.
- Evidence: the stated word count (4,598) is not reproducible from the text. The Abstract is 348 words, close to the Frontiers 350 limit, and packed with CIs, so there is no room for the fix in 02 and 04. The introduction states "two pre-specified hypotheses", but the protocol gave no decision rule for H2.
- Fix: recount, and shorten the Abstract by cutting H2 and the secondary bounds.
- New analysis: no.

**C3R10-13 — MINOR — Search limitations.**
- Location: Intro, Table S2.
- Evidence: "no study" claims rest on searches whose hits were not screened (Crossref returns 8.9M hits for a relevance query). Screening counts were not recorded. No Surveillance Atlas change-log or ECDC methodology notes were searched.
- Fix: soften "found no published quantification" to "did not identify"; search the ECDC site for data-revision notes.
- New analysis: no.

## Scores (1–10)
- Novelty: 5
- Rigour: 5
- Statistics: 5
- Reproducibility: 7
- Clarity: 4
- Journal fit: 4

## Recommendation
Major revision (not suitable for external review in current form). If the authors cannot verify archive fidelity (01) or complete the journal requirements (04), the editor should reject.
Issues of MAJOR or MODERATE severity: 10 (01–05 major, 06–10 moderate).

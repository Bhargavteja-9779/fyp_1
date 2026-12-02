# Desk check, review round R0: handling editor report, Frontiers in Public Health (Original Research)

Manuscript: "Sampling noise, not data revision, limits the interpretation of annual country-level antimicrobial resistance surveillance in Europe: a vintage analysis of EARS-Net releases, 2014-2025"

Files read: manuscript/build/manuscript_filled.md, tables/*.md, figures/*.png (all five viewed), supplementary/*.md, journal_selection/author_guidelines.md, experiments/PREREGISTRATION.md. I did not open STATE/ or any other REVIEW/ file. A similarity report exists in REVIEW/ but was outside my remit and was not read, so self-overlap is not assessed here (see R0-19). The code repository was not skimmed.

## 1. Summary of the paper

The authors retrieved every archived annual EARS-Net release from the ECDC Surveillance Atlas (2014-2025) and compared first-release with latest-release resistance percentages for 8,894 country x pathogen-drug x year cells. 98.4% of cells changed by at most 1 pp. Real-time trend classes, map classes and country rankings almost never changed. Seven forecasting models scored the same on real-time and revised data, and none beat carrying the last value forward. A post hoc amendment added a short replication in the food- and waterborne AMR stream and a binomial sampling-variation analysis. That analysis finds only 16.3% of year-on-year changes distinguishable from sampling noise, with a median minimum detectable annual change of 4.6 pp. The authors conclude that first releases are reliable and that sampling variation, not revision, is the binding constraint on interpretation.

## 2. Compliance and journal-fit check

| Item | Finding |
|---|---|
| Scope fit | Public-health surveillance data quality: in scope. It is a methodological/data-quality paper rather than a public-health impact study, so reviewers may question significance. Frontiers does not reject on perceived impact. |
| Article type and length | Original Research (max 12,000 words, counted without abstract, headings, captions, acknowledgements and references). Main text is about 3,400 words, with 5 figures and 5 tables. Compliant. Word count and figure/table count are not stated on the first page, which Frontiers asks for. |
| Section order | Abstract, Introduction (no subheadings), Materials and Methods, Results, Discussion. Compliant. Ethics sits in Methods (2.10) and in the statement. |
| Abstract | Structured, no references or figures cited, about 329 words in four paragraphs. The guidelines say "a single paragraph". No numeric limit was found in the guidelines file, but 329 words is long. |
| Keywords | 8 keywords (limit 5-8). Compliant. |
| Title | About 30 words, contains the abbreviation EARS-Net and the jargon "vintage analysis", and is a causal assertion ("not data revision, limits"). Guidelines ask for concise titles and for avoiding abbreviations. See R0-05 and R0-16. |
| Data availability | Public source cited. The code/data deposit is a literal placeholder "[REPOSITORY DOI PLACEHOLDER]". An incomplete statement blocks entry to review. |
| Ethics | Secondary analysis of public aggregated data: no approval needed is plausible, but the statement still carries "[AUTHORS TO CONFIRM WITH THEIR INSTITUTION]". |
| Author contributions, funding, conflicts | All three are placeholders. There is no author list, affiliations or corresponding author in the file. |
| Generative-AI statement | Present but a draft with internal instructions and a repository file name left in the text. It does not give name, version, model and source, and is not in Methods or Acknowledgements as the guidelines require. AI use extends to analysis code, running analyses, reference retrieval and drafting. |
| Reporting checklist | RECORD checklist supplied (good). It cites "data/DATASETS.md", which is not part of the submission, and its funding row points to an empty statement. |
| References | Vancouver numbered style, in order. Several records are malformed (see R0-14). |
| Figures | TIFF versions exist. Panel-label and clipping defects (see R0-15). Resolution and RGB mode were not verified from the PNGs. |
| Tables | Supplied as Markdown/CSV, with no captions or footnotes in the manuscript. Frontiers wants editable tables with captions in the manuscript. |
| Plagiarism and self-overlap | Not assessable from the permitted files. No preprint or earlier publication is declared. |

## 3. Issues

### R0-01 | FATAL (submission-blocking, fixable) | Mandatory statements and front matter are placeholders
- Location: Data availability, Ethics, Author contributions, Funding, Conflict of interest statements; title page.
- Evidence: "[REPOSITORY DOI PLACEHOLDER ...]"; "[AUTHORS TO CONFIRM WITH THEIR INSTITUTION.]"; "[CRediT statement to be completed by the authors.]"; "[To be completed by the authors.]" (Funding and Conflict of interest). There is no author list, affiliations, corresponding author or word/figure count.
- Why it matters: author_guidelines.md sections 10, 13-15 state that incomplete or incorrect statements block entry to review, and failure to declare conflicts can lead to rejection. The paper cannot be sent to reviewers in this state.
- Exact fix: Deposit code and derived data on Zenodo or Figshare and insert the DOI. Have the humans who take responsibility for the work supply authorship, CRediT roles, funding (including a statement that none was received, if so), conflicts, and the institutional ethics determination. Add word count and figure/table count on the first page and draft the 200-word scope statement.
- New experiment/analysis: No.

### R0-02 | MAJOR | Generative-AI disclosure is incomplete and not in the required locations
- Location: "Generative AI statement"; Methods; Acknowledgements.
- Evidence: Text reads "[Tool, version, purpose and verification to be stated by the authors; see AUTHOR_VERIFICATION_CHECKLIST.md: an AI coding and writing assistant (Claude, Anthropic) was used to write analysis code, run analyses, retrieve and verify references and draft text; all outputs must be checked by the authors.]"
- Why it matters: Frontiers requires disclosure of tool, version, model, source, purpose and verification (policies section S4), listing in the acknowledgements, and a Methods description where AI use affected methods, analysis or interpretation (S1/S7). Here AI wrote and ran the analysis code and verified references, so it affected analysis directly. The "all outputs must be checked" line is an instruction to the authors, not a verification statement. Verification of AI-generated analyses and references needs to be concrete.
- Exact fix: Replace with a final statement naming the tool, version/model and source, and listing each use (code, execution, reference retrieval, drafting). State what human verification was done: independent re-run of the headline numbers, manual check of all 44 DOIs against sources. Mention the AI use in Methods (2.9) and in Acknowledgements. Remove the internal file reference.
- New experiment/analysis: Human verification of the code output and references, not a new analysis.

### R0-03 | MAJOR | Headline reliability conclusion excludes the largest form of revision (withdrawn cells) and an unreported sensitivity result contradicts "almost never revised"
- Location: Abstract Results; Section 3.1; Section 4 paragraph 1; Table 2 (rows S2, S6, S7).
- Evidence: Section 3.1 reports "498 of 9,941 cells (5.0%) present in a first release were absent from the latest release" and that "withdrawal of cells is more common than revision of their values". Those cells are excluded from the 8,894 denominator (Table 1 sums to 9,392; 9,392 - 498 = 8,894). The abstract still states that 98.4% changed by at most 1 pp. Table 2 row S2 (historical years 2000-2013) shows 3.3% (2.4 to 4.1) revised more than 1 pp, a 99th percentile of 4.21 pp and a mean of -0.080 pp, roughly twice the primary result. S2, S4, S6 and S7 are never discussed in the text.
- Why it matters: A first-release value later deleted is a revision of unbounded size. Conditioning on survival overstates reliability. The older-vintage result, the only one with a long maturation window, suggests the primary 1.6% understates the eventual revision rate for recent releases (the model itself shows a 1.33 odds ratio per year elapsed). "Almost never revised" in the Discussion is therefore stronger than the authors' own table supports.
- Exact fix: Report the 5% withdrawal alongside the 1.6% in the abstract (for example, "1.6% revised by more than 1 pp and a further 5.0% withdrawn"). Characterise withdrawn cells (country, pathogen, year, whether the country left the network, whether n fell below 10). Add a primary-or-key sensitivity that counts withdrawal as an event. Discuss S2 and S6-S7 in Results and temper the Discussion to the evidence (about 2-3% over long horizons).
- New experiment/analysis: Yes, a small descriptive analysis of withdrawn cells and an event-inclusive sensitivity. Other numbers already exist.

### R0-04 | MAJOR | The sampling-noise analysis equates "not significant" with "compatible with chance" and understates real signal
- Location: Section 3.6; Abstract; Discussion paragraphs 1 and 3; Table 5 (U4).
- Evidence: Observed mean |year-on-year change| is 3.09 pp versus 2.18 pp expected from sampling alone. Only 16.3% of changes are significant. The text concludes "Most annual movement in country-level percentages is thus compatible with chance".
- Why it matters: A non-significant two-proportion test in a cell with a few hundred isolates has low power, so non-significance is not evidence of no change. The authors' own numbers imply a substantial true-change component: for a half-normal absolute change, the expected means of 2.18 and 3.09 imply roughly 2.2 times more variance in observed changes than noise alone predicts, so about half the variance is real movement. "Persistence is hard to beat because it is noise" is also an incomplete account: the persistence MAE of 3.04 pp exceeds the 2.18 pp noise floor. The z-test also assumes independent binomial sampling with no overdispersion, and this is stated only as a limitation.
- Exact fix: Replace the "compatible with chance" wording with a variance decomposition: estimate the between-year true-change variance with a random-effects or overdispersed binomial model and report the share of change attributable to noise. Report the noise floor next to the persistence MAE and say how much of the 3.04 pp is irreducible. Re-state the 16.3% as a detectability finding, not a finding that change is absent. Add an overdispersion sensitivity.
- New experiment/analysis: Yes (variance decomposition and an overdispersion sensitivity on existing data).

### R0-05 | MAJOR | Title and conclusions state a causal contrast the study design does not test
- Location: Title; Abstract Conclusions; Discussion final paragraph.
- Evidence: Title: "Sampling noise, not data revision, limits the interpretation ...". The paper never compares the two sources of uncertainty on a common scale. Revision is measured against the latest release (a moving target that for 2022-2024 is only 1-3 releases old). The noise figure is a power calculation under idealised binomial sampling, and the authors acknowledge it is probably too optimistic.
- Why it matters: "Limits the interpretation" is a claim about decisions and was not studied (no decision-maker or target-monitoring analysis; the authors note that the 2030 targets use incidence, not %R). The "not data revision" half rests on archive semantics that are not documented (R0-12). The title also reads as a verdict where the underlying evidence is partly post hoc (R0-06).
- Exact fix: Retitle descriptively and within the evidence, for example "Revisions between releases and sampling variation in annual country-level EARS-Net resistance percentages, 2014-2025: a retrospective analysis of archived releases". Align the abstract conclusion and final paragraph ("first-release figures can be used as published") to "for trend class, map class, rank and one-year forecasting, differences were small".
- New experiment/analysis: No.

### R0-06 | MAJOR | Pre-registration is self-hosted, timed against data retrieval, and the amendment was motivated by a null headline; this is under-disclosed
- Location: Section 2.1; Abstract Methods ("Following a pre-registered protocol"); Table S1; experiments/PREREGISTRATION.md.
- Evidence: The preregistration is a file in the project's own repository, dated 2026-12-01, the same day the data were retrieved (manuscript Section 2.2). It states that only overlap counts were taken before registration. The protocol lists "Amendment v2 ... Motivation: independent benchmark scoring ... found the main weaknesses to be a largely null headline, a single surveillance system, and no decision-level consequences", and the amendment is the source of the replication, the decision-level analyses and the sampling-noise analysis that produce the new title claim. The manuscript says the amendment was "registered after the primary results were known" but not why. The manuscript also never states the pre-registered hypotheses. H1 (revision of at least 10% of cells and at least 10% trend reclassification) was clearly not supported, and H2 (that evaluation data version changes accuracy and ranking) was also not supported. Neither refutation is stated as such.
- Why it matters: Self-hosted registration with no external timestamp cannot be verified by reviewers. Reframing a null result around post hoc analyses is legitimate only if labelled exploratory and if the original hypotheses and outcomes are reported plainly. As written, a reader would take "pre-registered" to cover the sampling-noise headline.
- Exact fix: State H1 and H2 and their outcomes explicitly in Methods and the first paragraph of the Discussion (H1 not supported by the pre-specified criterion). Give the repository commit hash and timestamp of v1 and of the amendment, ideally with an external archive snapshot (for example Zenodo or the Internet Archive). Label U1, U2 and U4 as post hoc/exploratory in the abstract. Disclose in Methods that the amendment followed a null primary result.
- New experiment/analysis: No.

### R0-07 | MODERATE | Pre-registered analyses are unreported, and several implementation changes are missing from Table S1
- Location: Sections 2.4-2.6, 3.4; Table 4; Table S1; PREREGISTRATION.md.
- Evidence: (a) Regime R3 is defined in Section 2.6 (and D6 in Table S1 concerns it) but no R3 result appears anywhere. (b) The protocol specified RMSE as a secondary metric, a mixed-effects logistic model with a pathogen-drug-group fixed effect and OR with 95% CI, and an A2(iii) description of %I+R around 2019. The manuscript reports a Bayesian variational fit, a pathogen (not group) effect, and no I-category analysis, and none of these changes appear in Table S1. (c) Model M3 is "linear trend over last 5 years" and M7 uses "country encodings" in the protocol; the manuscript describes M7 with group but no country encoding and does not give the M3 window. M6 is a "country-group random intercept and slope" in the protocol and "shrinks each series' slope toward its group mean" in the manuscript. (d) S4 (2 pp threshold) is in the protocol but not in Table 2. M7 "mean +/- SD across seeds" is not reported.
- Why it matters: Selective reporting of pre-registered outcomes and silent changes to the specified model undermine the value of pre-registration, which the abstract advertises.
- Exact fix: Report R3 in Table 4 or state a reason for omission. Add all implementation changes to Table S1. Reconcile model descriptions with the protocol. Report RMSE, seed spread and S4, or list them as not run.
- New experiment/analysis: Reporting of analyses already run (R3, RMSE, S4, seeds). The I-category analysis is optional.

### R0-08 | MODERATE | The forecast component is partly uninformative by construction and its model comparisons are unpaired
- Location: Sections 2.6, 3.4; Table 4; Figures 3 and 5B; Abstract.
- Evidence: (a) For targets from data year 2025, first release equals latest release, so R2 - R1 is zero by construction. Targets of 2024 have one later release only. The external-period contrasts ("-0.001 (-0.005 to 0.002)") therefore say little about revision effects. (b) "No model was materially more accurate than persistence" is argued from overlapping unpaired MAE intervals (3.01 [2.41, 3.60] vs 3.04 [2.42, 3.68]); no paired model-minus-persistence contrasts are given, although paired contrasts were used for R2 - R1. (c) "Too small to matter" and "essentially unchanged" have no pre-specified margin for MAE. (d) Table 4's paired R2 - R1 differences do not match the differences of the printed means (for example persistence 3.04 vs 3.03 against a paired -0.003; gradient boosting 3.01 vs 2.99 against -0.000), which implies R1 and R2 are evaluated on different cell sets, yet the text reports one n per model and regime. (e) Given that A1 shows revisions to be tiny, the R2 - R1 result is nearly a corollary of A1, which makes seven models and several hours of tuning a very heavy test of a foregone conclusion.
- Why it matters: Claims about model ranking and "no benefit over persistence" need paired comparisons with uncertainty. The external period cannot support a statement on vintage effects.
- Exact fix: Add paired MAE (and WIS) differences against persistence with cluster-bootstrap CIs and a pre-stated equivalence margin. Restrict the vintage contrast to targets that have at least one later release (exclude 2025 targets) and say so. Explain the n and cell-set difference between R1 and R2 columns in a table note. Condense the forecasting section.
- New experiment/analysis: Yes, paired contrasts and restricted target sets from existing forecasts.

### R0-09 | MODERATE | Internal numerical inconsistencies in cell and group counts
- Location: Abstract; Sections 2.2, 3.1; Table 1.
- Evidence: Table 1 cells sum to 9,392 (900+900+902+906+852+852+841+826+810+788+815); the text gives 9,941 cells "present in a first release" and 498/9,941 = 5.0%, whereas 498/9,392 = 5.3%. The abstract and Section 3.1 give 29 pathogen-antimicrobial groups and 30 countries, but Table 1 shows 31 groups (2014-2017), 30 groups (2018-2021) and 29 (2022-2024), and 29 or 30 countries per year; the protocol says 31 groups. The text says 8,894 cells is the primary analysis set while Table 1 header counts appear to include the 498 withdrawn cells.
- Why it matters: Readers cannot reconcile the denominator of every headline proportion, and a transposition-like error in a headline denominator invites doubt about the rest.
- Exact fix: Add a cell-flow (RECORD 13.1) showing cells in first releases, cells excluded (n < 10, no latest value) and the analysis set, and make Table 1 count the analysed cells. Correct 9,941 or 9,392 and state the group and country count as a range (29-31 groups; 29-30 countries).
- New experiment/analysis: No (recount from existing outputs).

### R0-10 | MODERATE | Revision correlates: statements in the abstract contradict the descriptive data, and the model has an identifiability problem
- Location: Abstract Results ("data years from 2019 onwards"); Section 3.2; Table 3; Figure 2C; Discussion paragraph 2.
- Evidence: Figure 2C shows the raw proportion of cells revised by more than 1 pp is highest for 2014 (about 3.1%) and 2015-2020 (1.6-2.7%) and then falls to zero for 2022-2023. The abstract says revisions are "concentrated in ... data years from 2019 onwards". Years elapsed since first release equals 2025 minus data year, so the data year >= 2019 term and the elapsed-years term are near-collinear. The OR of 1.92 for data year >= 2019 is estimated only from nonlinearity. Priors and variational-fit diagnostics are not reported. The reference category (Acinetobacter) is not the most informative. The EUCAST explanation cites a 2019 redefinition in the Introduction and "from 2020" breakpoint tables in the Discussion.
- Why it matters: The only data-year pattern in the abstract is a model-conditional artefact that readers will take as raw. The mechanism claim for P. aeruginosa is speculation, labelled as such but placed in the abstract-adjacent narrative.
- Exact fix: Drop or rephrase the data-year claim in the abstract ("rising odds after accounting for time since release, with limited identifiability"). Report variance inflation or fit a model without one of the terms. State priors and convergence checks, or use a frequentist mixed logit as pre-registered. Harmonise the 2019/2020 dates with the EUCAST version history. Present P. aeruginosa as the single robust signal and test whether those cells are the ones with changed denominators.
- New experiment/analysis: Yes, a refit and sensitivity of the model.

### R0-11 | MODERATE | Replication claim is stronger than the shortened FWD-AMR archive supports
- Location: Sections 2.7, 3.5; Discussion paragraph 1 ("The same held in the food- and waterborne AMR stream"); abstract.
- Evidence: Only three archived FWD-AMR releases (2019-2021) exist, so "first versus latest" spans at most two years, the trend analysis uses windows of two releases, and 0.6% (95% CI 0.0 to 1.3%) comes from 700 cells. The protocol planned releases 2019-2024 and a 2022-2023 trend design; this changed (D7, disclosed). Counts of resistant isolates were back-derived from rounded %R.
- Why it matters: A short two-year maturation window cannot test whether revisions accumulate. The primary analysis shows OR 1.33 per year elapsed, so a two-year replication is expected to show less revision regardless of stream.
- Exact fix: Compare like with like: restrict the primary EARS-Net results to a two-year horizon (the one-year figure of 0.8% is already given) and present that next to FWD-AMR. Rephrase "the same held" as "was consistent, over a two-year horizon".
- New experiment/analysis: Yes (a two-year-horizon EARS-Net comparison from existing data).

### R0-12 | MODERATE | The meaning of an archived "release" is undocumented, and mechanistic statements are unsupported
- Location: Sections 2.2, 4 (paragraph 2 and limitations).
- Evidence: "EARS-Net aggregates a full year of isolates per cell, is published in the autumn of the following year, and is validated before publication, so most late reports arrive before the first release" carries no citation. For four data years, the "first release" used is actually the last version of that release (the protocol: 2015.V1, 2017.v1, 2018.V2, 2021.V2), so an early correction between versions is hidden; S1 is the only check and reports a negligible effect. The manuscript does not say whether ECDC regenerates all historical data years from submitted data in each release or carries earlier years forward unchanged. If the latter, "no revision" reflects archive policy, not data quality. Nothing in the manuscript documents TESSy resubmission rules or the ECDC revision policy.
- Why it matters: The entire inferential frame rests on what the archive is. Without it, "reliability" cannot be separated from "ECDC freezes older years".
- Exact fix: Cite the EARS-Net reporting protocol and ECDC data-validation documentation, confirm with ECDC the release/refresh semantics (or state that this is unknown), and report how many data-year x country blocks were actually rewritten per release. Describe the multi-version years explicitly in Methods, including which cells differ between versions.
- New experiment/analysis: Minor (describe version-to-version differences already in the archive).

### R0-13 | MODERATE | Forecast evaluation tests only one-year-ahead, annual, country-level forecasts, yet conclusions are phrased generally
- Location: Abstract; Section 3.4 last sentence; Discussion paragraph 3 ("Claims of improved AMR forecasting at country level should be compared against persistence").
- Evidence: The test period 2021-2023 spans the COVID-19 disruption to blood-culture practices, with no sensitivity excluding it. Horizon is one year only. Models see a short, noisy series (about 10-20 points). Only a lightweight tuning budget (20 configurations) was used, and the best model equals persistence.
- Why it matters: "No model improves materially on carrying the last value forward" is likely correct for this horizon, but the Discussion generalises to "claims of improved AMR forecasting" and the limitations do not mention COVID-era effects or horizon.
- Exact fix: Add a limitations sentence on COVID-19, horizon and series length; report results by period (2021-2022 vs 2023) or confirm no difference; narrow the generalisation.
- New experiment/analysis: Optional (period split of existing results).

### R0-14 | MINOR | Reference list defects and weak citation support
- Location: References 5, 10, 12, 24, 27, 28, 30, 41, 42.
- Evidence: Ref 12 and ref 42 have empty author fields (". Fighting Antimicrobial Resistance ..."; ", , . Antimicrobial consumption ..."); ref 10 ends "Leung VH, ." with no further authors; ref 30 contains raw HTML tags (<b>, <i>) and line breaks; ref 24 lacks volume/pages. Refs 27 and 28 (an S. aureus trend paper and a Greek laboratory practices survey) are cited for between-hospital clustering and EARS-Net representativeness; this is thin. The data source (ref 5) is not formatted as a [DATASET] reference, and the EARS-Net protocol/ECDC annual reports are not cited.
- Why it matters: Frontiers requires complete reference entries and conflicts with sloppy automated retrieval; it is an AI-assisted reference pipeline concern.
- Exact fix: Correct all malformed records from the source DOIs, add organisation authors (OECD, EFSA, ECDC) in full, add dataset and EARS-Net protocol references, and replace refs 27-28 with sources on clustering/representativeness of blood-culture sampling.
- New experiment/analysis: No.

### R0-15 | MINOR | Figure defects
- Location: Figures 1 and 5; legends of Figures 1 and 3.
- Evidence: Figure 5 right panel is labelled "D" in the image and overlaps the legend, whereas the caption says (B). Figure 1's left box is clipped at the image edge. The Figure 1 legend keeps bracketed draft text ("[Schematic: ...]") and refers to analysis codes A1-A4 and U1-U4 that are never defined in the text. Figure 4 (heat map) lacks a stated colour-scale note in the caption.
- Why it matters: Panel mismatch and clipping are production-blocking. Undefined codes confuse readers.
- Exact fix: Relabel panel D as B and move the legend off the label, widen the Figure 1 canvas, remove bracketed text, replace A/U codes with section references, confirm TIFF at 300 dpi RGB, and add alt text.
- New experiment/analysis: No.

### R0-16 | MINOR | Abstract and title format
- Location: Abstract, title.
- Evidence: The abstract has four separate paragraphs, 329 words, and cites the pre-registration and 8+ statistics. The title is about 30 words and uses an abbreviation and "vintage analysis".
- Why it matters: Frontiers asks for a single-paragraph structured abstract, minimal abbreviations and concise titles.
- Exact fix: Merge into one paragraph with run-in headings, trim to about 250 words (drop the second and third intervals), and shorten the title per R0-05.
- New experiment/analysis: No.

### R0-17 | MINOR | Tables and supplementary material not in submission form
- Location: Tables 1-5; Supplementary Files.
- Evidence: Table captions and notes are absent from the manuscript. Tables are Markdown/CSV. Table 2's header contains unescaped pipe characters ("Median |revision|"), which breaks the table. Table 2's sensitivity row labels (S1-S7) are not defined in the manuscript. "Supplementary File 2" is the RECORD checklist, but there is no File 1. The RECORD checklist cites "data/DATASETS.md" and shows funding as addressed while the statement is empty.
- Why it matters: Frontiers requires captions immediately before editable tables and tidy supplements.
- Exact fix: Add captions and footnotes defining abbreviations, sensitivity analyses and cell sets, convert to Word tables, renumber supplementary files, and make the checklist location references point to submitted items.
- New experiment/analysis: No.

### R0-18 | MINOR | Misstated threshold in Section 4
- Location: Discussion paragraph 1.
- Evidence: "for a quarter of country-group combinations only a change of more than 13.7 pp could be detected reliably". 13.7 pp is the median minimum detectable change within the lowest quartile of isolate counts (Figure 5A, Section 3.6), not the cut-off for the lowest quarter. The overall 75th percentile is 8.9 pp.
- Why it matters: It misstates a key number in the main message.
- Exact fix: Write "for the quarter of cells with the fewest isolates the median detectable change was 13.7 pp, and a quarter of cells could not detect changes below 8.9 pp".
- New experiment/analysis: No.

### R0-19 | MINOR | Plagiarism and self-overlap not assessable
- Location: whole manuscript.
- Evidence: Not assessed from the files I was permitted to read. The manuscript declares no preprint or prior version. Methods text closely mirrors PREREGISTRATION.md, which is in a public code repository.
- Why it matters: Frontiers runs plagiarism screening and expects a preprint to be declared and cited.
- Exact fix: The editorial office should run its standard screen. If the repository or preregistration is public, cite it as such, and declare any preprint.
- New experiment/analysis: No.

## 4. Scores (1-10)

| Criterion | Score | Comment |
|---|---|---|
| Novelty | 5 | First between-release census for EARS-Net is a useful gap-filler, but the finding is a stable-data null and the forecasting section follows almost mechanically from it. |
| Rigour | 6 | Careful design, cluster bootstrap and honest limitations, undermined by survivor-only denominators, the undocumented archive semantics and post hoc reframing. |
| Statistics | 6 | Appropriate descriptive estimation, but the noise analysis equates non-significance with no change, forecast comparisons are unpaired, and the mixed model is poorly identified. |
| Reproducibility | 7 | Scripted retrieval with checksums, locked test with access log and a public protocol. The DOI is missing and the pre-registration is self-hosted. |
| Clarity | 6 | Generally clear and well organised, with count inconsistencies, undefined codes, and an overly long title and abstract. |
| Journal fit | 7 | In scope for public-health surveillance. It reads as a data-quality methods note whose public-health consequence is argued rather than shown. |

## 5. Why fewer than five MAJOR+MODERATE issues is not an issue

Not applicable: I raised 5 MAJOR (R0-02 to R0-06) and 7 MODERATE (R0-07 to R0-13) issues, plus 1 FATAL and 6 MINOR.

## 6. Recommendation

**Desk reject as submitted (not reviewable), with invitation to resubmit.** The paper is competent, honest about its limitations and in scope. Frontiers would not reject it on impact. But it cannot enter peer review: the mandatory statements, author information, data DOI and AI disclosure are placeholders (R0-01, R0-02). The central claim in the title is also stronger than the evidence (R0-03 to R0-06). I would send it to review once R0-01 to R0-12 are resolved. Most fixes are re-analysis of existing outputs or rewording. No new data collection is needed.

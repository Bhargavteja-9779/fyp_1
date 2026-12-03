# Associate Editor assessment C1R10 (Frontiers in Public Health, Infectious Diseases: Epidemiology and Prevention)

## Summary
The paper compares the first-release country-level %R values for EARS-Net data years 2014-2024 with the latest (2025) ECDC release. About 90% of retained cells are unchanged, 1.6% changed by more than 1 pp, and 5.3% were withdrawn. Most large changes sit in two P. aeruginosa indicators at two releases (2019, 2021). The paper then shows that trend, map and ranking assessments barely change, that forecast evaluation on first-release versus revised data barely differs, and that the median minimum detectable year-on-year change is 5.4 pp. It is a careful, honest descriptive data-vintage study. It is also three papers in one, and the main conclusion is stronger than the design allows.

## Would it survive external review now?
Not without a further major revision. It would probably not be rejected outright: the topic is new, the disclosure is unusually candid and the numbers are internally consistent (498 = 113+210+166+9; 56+57 of 146 = 77%). The remaining problems are conceptual and editorial rather than computational.

## Three things real reviewers would most likely still demand
1. A decision on what the paper is about, plus a justified claim about "stability". This matches real-review patterns: undefined or unjustified thresholds, a missing gold standard, overstated claims, and results that should not be reported as findings.
2. Documentary explanation of the two P. aeruginosa events. The authors say the 2021 combined-resistance change "appears to be" a redefinition and that "ECDC release documentation was not consulted". A reviewer will see a freely available source left unread. The 2019 piperacillin-tazobactam drop coincides with EUCAST 2019 breakpoints, which the paper cites but does not test. This is a lazy limitation. Consult ECDC reports and methods notes and state what each release says.
3. Removal or reframing of the sub-analyses that follow mechanically from the primary result (the forecasting H2, ranking, map and trend), and of the sampling-variation block (MDC), which answers a different question. Reviewers will say these are padding and dilute the message.

## Issues

**C1R10-01 | MAJOR | Title, abstract, Sections 1, 3.4, 3.5 | One clear story?**
Evidence: the title promises stability of published estimates. The abstract then adds forecast error and a "median minimum detectable year-on-year change of 5.4 pp", which says nothing about stability between releases. Section 2.7 itself calls MDC "a design quantity ... not a test". Table 4 mixes map classes, FWD-AMR replication and sampling variance in one table.
Why it matters: readers cannot tell whether the message is "revisions are rare" or "single-year changes are noisy". The two have different audiences.
Fix: make the revision study the paper. Cut the MDC and variance-share sentence from the abstract Results, or move the sampling-variation block entirely to a supplement with a single discussion paragraph. Keep one forecasting paragraph as a secondary check. Rewrite the Introduction so that it ends on one question.
New analysis: no.

**C1R10-02 | MAJOR | Abstract Conclusions, Discussion first paragraph | "especially recent ones" is not supported**
Evidence: recent data years have had few releases. The equal-exposure comparison (1.7% vs 0.3% after two releases) is confounded with calendar time, because the 2019 and 2021 events fall in the second-release windows of the older data years only. The paper's own correlates model (Table S3) gives OR 1.92 (1.44 to 2.55) for data year ≥ 2019 and 1.33 per year since first release, in the opposite direction, and its country-clustered refit has intervals spanning 1. The log-isolates OR flips from 0.76 to 1.11 between models.
Why it matters: "recent ones are stable" invites users to trust the newest data, which the design cannot show. A reviewer who reads Table S3 will find the contradiction.
Fix: delete "especially recent ones" from the abstract and Discussion. Say that older data years had longer exposure and that the data cannot separate age of series from the two release events. Discuss the S3 results in the main text, or drop the mixed model as unstable and say so.
New analysis: no.

**C1R10-03 | MAJOR | Sections 2.4, 3.2, 4 | Mechanisms asserted without the available documentation**
Evidence: "apparent redefinition", "this pattern suggests a change in how the combined indicator was defined", "ECDC documentation of each release would settle them" (Section 4), and "ECDC release documentation was not consulted" (limitations).
Why it matters: the paper's practical advice hinges on these two events. Not reading public release notes is the easiest criticism for an editor to make.
Fix: read the ECDC annual epidemiological reports and Atlas notes for the 2019 and 2021 releases, and state what they say about piperacillin-tazobactam and the P. aeruginosa combined indicator, or say that they are silent. Remove "not consulted" from the limitations once done.
New analysis: no (documentary check).

**C1R10-04 | MAJOR | Section 2.6, 3.4, 4, Abstract | H2 is not a real test, and the abstract overstates**
Evidence: if 90% of cells are unchanged, R1 and R2 forecasts must be nearly the same; the Discussion concedes it is "expected when revisions are this rare". The abstract says "altered one-year-ahead forecast error by at most 0.03 pp", but Section 3.4 reports intervals of -0.06 to 0.03 pp for the 2016-2020 targets and -0.13 to 0.41 pp for P. aeruginosa series. The ±0.1 pp equivalence margin is described both as "added after review" and as "chosen after the results". The persistence-baseline result (8 of 12 models significantly worse) answers a different question from H2.
Fix: report the abstract figure as a point estimate with its interval and name the P. aeruginosa exception. Reframe H2 as "confirmed negligible effect given the revision rate", not as a hypothesis test. Remove the post hoc margin from the headline, or justify it a priori. Move the persistence-baseline finding to a supplement or to a single Discussion sentence, because it is not a finding about revisions.
New analysis: no.

**C1R10-05 | MODERATE | Sections 2.2, 2.3, 3.1 | What the benchmark is and what "unchanged" means**
Evidence: the "latest release" is treated as the reference, but nothing shows it is more correct. The paper measures change, not error. 89.6% of cells are unchanged yet only 1.6% moved by more than 1 pp, so about 8.8% moved by 1 pp or less (rounding, recounted isolates?). The 1 pp margin and the 10% H1 threshold have no clinical or decision-based justification ("set by the authors without an external benchmark").
Fix: add a sentence on what the 8.8% small changes consist of (share with changed tested-isolate counts; share that are rounding-level). Say plainly that stability is not accuracy. Justify 1 pp by reference to the lowest ECDC map class width or to the MDC (it is far below the 5.4 pp MDC, which argues that most revisions are invisible against sampling noise; say so, since it is a more important point than the "stable" headline).
New analysis: minor descriptive tabulation from existing data.

**C1R10-06 | MODERATE | Sections 2.5, 3.3, Table 4 | Trend, map and ranking results are tautological and trend method is non-standard**
Evidence: median Spearman rho 1.000, kappa 0.987 and 0.5% map-class change follow directly from 90% unchanged cells. The Cochran-Armitage test ignores the overdispersion that the same paper estimates at 2.1, so trend classes are over-called; the paper acknowledges that this does not reproduce ECDC's own trend analysis.
Fix: merge the three into one short results paragraph or one supplement table, state that they follow from the primary result, and restate kappa conditional on a trend in either version (already given: 2.0%) as the headline. Alternatively run the trend assessment with an overdispersion-adjusted test and report whether the 2.0% changes.
New analysis: optional.

**C1R10-07 | MODERATE | Section 2.1, S1, Generative AI statement | Pre-registration and amendment narrative is heavy and partly unverifiable**
Evidence: Table S1 lists 18 deviations, three post hoc analysis sets, timing "rests on the in-file timestamp only" (D7), timing "cannot be independently verified" (D6), and an amendment motivated by AI benchmark scoring. The protocol is not in an independent registry.
Why it matters: a reviewer will discount the "pre-specified" label and may be put off by the sheer number of post hoc layers.
Fix: state in the main text that only H1 and H2, the primary margin and the first six sensitivity analyses are pre-specified, and that everything else is exploratory. Move the long deviation narrative out of Methods. Do not describe the work as registered.
New analysis: no.

**C1R10-08 | MODERATE | Table 2, Section 2.4 | Padding in the sensitivity table**
Evidence: SA3 is "identical; none published", and SA5 gives identical revision columns by construction (only the trend column differs). SA7 (eight headline combinations) gives 0.4%, a more relevant figure than the pooled 1.6%, but it is only a table row.
Fix: drop SA3 from the table (state it in one sentence) and show SA5 only in the trend column. Report SA7 in the text because EU-target indicators are what policy users read.
New analysis: no.

**C1R10-09 | MODERATE | Section 3.2, 4 | Implications for users are generic and one recommendation is unsupported**
Evidence: "Reports could flag annual changes smaller than an estimate's minimum detectable change" is offered as a practical step, but the paper's own caveat is that the MDC is not a test of whether a change is real, and clustering is not modelled (so the MDC is optimistic). "Use the latest release" is the obvious default and needs no study.
Fix: keep the advice to two points: check the revision history for the two P. aeruginosa indicators and the S. pneumoniae penicillin measure; and treat first-release data for 2014-2020 with caution only for those indicators. Drop or soften the MDC flagging recommendation.
New analysis: no.

**C1R10-10 | MINOR | Back matter, Data availability, Ethics, Funding, COI, Contributions, AI statement | Placeholders**
Evidence: bracketed placeholders for the repository DOI, CRediT, funding, COI, model version and authors' confirmation; ethics statement flagged "authors to confirm".
Fix: complete all before submission. Frontiers will return the manuscript otherwise. State the Claude model and version.
New analysis: no.

**C1R10-11 | MINOR | Section 3.1 vs S9, Table 1 | Denominators**
Evidence: Table S9 lag-1 row has 9,306 cells, Table 1 has 9,392 first-release cells and 8,894 retained cells. The reason is that S9 compares against a different release. This is not explained in the caption.
Fix: add a note to S9 on the denominator and make the text say "compared with the release k steps later" rather than "latest".
New analysis: no.

**C1R10-12 | MINOR | Section 2.2 | Release label vs publication year and retrieval date**
Evidence: releases are labelled by data year and "published the following year"; the data were retrieved on 1 Dec 2026 and the "2025 release" is the 2026 publication. The abstract says "latest (2025) release", which readers will read as a publication year.
Fix: write "the release containing data to 2025 (published 2026)" at first mention in the abstract or Methods.
New analysis: no.

## Do conclusions match evidence?
Mostly. "Stable for most indicators" and "concentrated in two indicators and two releases" are supported by the data, and the limitations paragraph is honest. Not supported: "especially recent ones" (C1R10-02), mechanism language about the redefinition (C1R10-03), and "recent releases" in the final sentence of the Discussion. The abstract's forecast sentence understates its own interval (C1R10-04). The title ("stable") is acceptable if "stability" is defined as agreement with the latest release, not accuracy.

## Abstract and title
The title is honest. The abstract is long, and its methods (post hoc labels) are open about the exploratory work, which is to the authors' credit. It omits an explicit statement that H1 and H2 were not supported. It gives an MDC that does not belong in a stability paper. It should report the P. aeruginosa exception to the forecast result.

## Scores (1-10)
Novelty 6; rigour 6; statistics 6; reproducibility 8; clarity 6; journal fit 7.

## Decision
MAJOR revision. The changes are of scope, framing and documentation, not recomputation. Required before resubmission: C1R10-01 to 04. C1R10-05 to 09 are expected. C1R10-10 to 12 are administrative. After these changes I would expect to move it to minor revision at the next round.

Only 5 or more MAJOR+MODERATE issues are required; 9 are raised.

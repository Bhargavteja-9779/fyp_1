# Review C1R11 (final rejector)

## Summary
The paper compares first-release EARS-Net country-level %R estimates for data years 2014-2024 with the 2025 release (8,894 retained cells; 498 withdrawn). Few retained estimates changed by more than 1 pp (1.6%), and the 10% pre-specified threshold for H1 was not reached. Revisions cluster in two P. aeruginosa indicators and two releases (2019, 2021). The effect on trend/map/ranking classification is small, and the effect on forecast-accuracy evaluation is negligible. Sampling variation implies a median minimum detectable year-on-year change of 5.4 pp.

## Is there ONE genuinely fatal reason to reject?
No. I checked the headline numbers against tables and results (withdrawal arithmetic 166+113+210+9=498; 129/146=88% coincidence with isolate-count change; 56+57=113 of 146=77%; 8 of 12 forecast contrasts, counted from Table S6; 6.9% / 1.7% worst-case figures). They reconcile. The strongest candidate, that the study is a descriptive near-null result resting on a thin contribution, is a MAJOR sufficiency concern but not a fatal error, because the question is real, the data are a complete census of archived releases, and the null is honestly reported.

## Issues

**C1R11-01 MAJOR. Contribution for Original Research is thin, and the only non-null finding is post hoc.**
Location: Abstract, 3.2, Discussion, 2.1/Table S1.
Evidence: H1 and H2 were both unsupported. The paper's "finding" (P. aeruginosa, 2014-2020, 2019/2021 releases) comes from post-primary stratification; the 2014-2020 restriction, indicator selection and the "two releases" framing were all chosen after seeing the data. The mechanism is not identified. Three of the five numbered contribution claims (trend, map, ranking stability; forecast data-version insensitivity) are "no difference".
Why it matters: a null/descriptive data-quality note with an unexplained post hoc signal is closer to a Brief Report or Data Report than an Original Research article.
Fix: reframe explicitly as a descriptive data-quality audit, and label the P. aeruginosa result hypothesis-generating in the abstract. Better, obtain the ECDC re-extraction/methods documentation and explain the mechanism (see 02). No new data analysis is needed beyond documentation.

**C1R11-02 MAJOR. "Revision" may be an indicator-definition change, not a data revision; the paper does not check the ECDC documentation, which is available.**
Evidence: 3.2 / Table S7 show P. aeruginosa combined resistance revised up (23) and down (26) in near-equal numbers, with 49/49 changes accompanied by changed isolate numbers. That is the signature of a changed case definition or of different input groups, not correction. Discussion says ECDC documentation "would settle" the mechanism, yet ECDC's annual reports and the Atlas metadata are public. The paper treats S. pneumoniae measure change as "withdrawal" but treats the equivalent possibility for combined resistance as a "revision".
Why it matters: the headline ("revisions clustered in P. aeruginosa indicators") and the advice to users depend on this.
Fix: consult ECDC report methods notes/Atlas change log for 2019 and 2021 and state the finding. Alternatively reclassify combined-resistance changes as probable definition change and recompute the headline both ways. Text change plus a small re-tabulation.

**C1R11-03 MAJOR. The "treat a change as signal only if it exceeds the MDC" recommendation does not follow from the evidence.**
Location: Discussion paragraph "Three practical steps", final sentence, abstract.
Evidence: MDC is a power-based quantity (80% power, alpha 0.05) computed for a hypothetical two-sample comparison with equal isolates. The study never validated it against any outcome (e.g. whether changes above the MDC predict later persistence). The study is about revisions, so the MDC adds a separate, unevaluated analysis. "Smaller than the MDC should not be read as signals" conflates "not significant" with "no signal", ignores multi-year trends, which the study itself treats as the standard use, and ignores multiplicity across about 900 cells/year. The median is dominated by small-country cells (IQR 2.6-10.8; 18.4 in the lowest quartile), so a single median "5.4 pp" is a poor headline. The 8.3 pp overdispersed figure uses a dispersion estimated from deviations around linear trends, which absorbs genuine non-linear change and so may overstate noise.
Fix: drop the decision rule from the abstract/conclusion or demote it to a suggestion, report MDC by isolate quartile in the abstract, and note the overdispersion estimator's upward bias. Wording change.

**C1R11-04 MAJOR. Headline "stable" depends on a denominator dominated by cells with little time to be revised and on a 10% threshold the authors chose.**
Evidence: 2021-2024 cells revised 0.3% vs 2.4% for 2014-2020 (the authors concede less exposure). The 1.6% overall figure therefore mixes exposure periods; SA2 shows 3.3% for 2000-2013 (more time to revise). The abstract's "89.6% unchanged ... 1.6%" is the lead number. Most "stability" for recent years is untested, since the latest release is only 0-3 years later.
Fix: lead with exposure-matched figures (e.g. revision within 1, 2, 3 releases, by years since first release) or the 2014-2020 and 2000-2013 rates alongside the pooled one; state that stability of recent data is unproven. New small analysis (cumulative revision by lag), partly already in the model with "years since first release" (OR 1.33 per year).

**C1R11-05 MODERATE. Circular/inflated inference on the P. aeruginosa concentration.**
Evidence: the Wilcoxon p = 0.000004 compares the two indicators, selected for being high, with "all other groups" (26 of 29 countries). The permutation p = 0.0005 equals the floor of 2,000 permutations (1/2001 ~ 0.0005), so it is a bound not a value, and reassigns revised status across cells ignoring country and isolate-count structure (ignoring clustering is acknowledged). Table S3's mixed model gives P. aeruginosa OR 4.64 (3.77-5.71) but the country-clustered logistic gives 3.10 (0.98-9.84), which includes 1; the abstract and 3.2 quote only the strong tests, and the mixed model is called "unstable".
Fix: report p < 0.0005 (not 0.0005); drop or caveat the selected-contrast Wilcoxon; cite the clustered logistic interval alongside; use a restricted permutation within country-by-release strata. Small new analysis.

**C1R11-06 MODERATE. Inconsistent counts of when large revisions occurred.**
Evidence: 3.2 says 56 large revisions "occurred at the 2019 release" and 57 at 2021 (113 of 146); Table S4 gives 75 cells with >1 pp change at each of 2018-2019 and 2020-2021 (150 > 146 total). They are different definitions (release of largest change vs transition), but the abstract's "77% occurred at two releases" invites the wrong reading and the two aren't reconciled in the text.
Fix: state both definitions in one sentence, or use one.

**C1R11-07 MODERATE. Forecasting section is weakly tied to the paper's question and its headline is easy to misread.**
Evidence: the H2 result is a null (max 0.013 pp), expected given 1.6% revision. The abstract adds "no model was more accurate than carrying forward the last value, and 8 of 12 ... significantly less accurate", which is a separate finding about model choice (gradient boosting trained/tuned with a 20-configuration budget; "unequal tuning budgets" conceded), against the persistence baseline on a period including COVID. Attributing the cause to data version is not made, but it distracts from the stability question. The paired MAE comparison also takes a country-bootstrap CI with 30 clusters.
Fix: shorten in abstract; state that this result is not about data version. Wording change.

**C1R11-08 MODERATE. Pre-registration timing and independence.**
Evidence: PREREGISTRATION.md v1 is dated 2026-12-01, the same day as data retrieval and after counting overlapping cells; it was committed to a repository, not a registry. The paper already discloses self-registration and later additions (Table S1), but also the primary results contain 3 added groups of analyses; the H1 test threshold of 10% is arbitrary and unjustified by any user-need analysis, and pre-registration's "failure" definition (>= 90% within +/-1pp) was met.
Fix: state the arbitrariness of 10% plainly; justify by the use case, or present as descriptive. Text only.

**C1R11-09 MODERATE. Archive integrity and the meaning of "first release".**
Evidence: for 2015, 2017 and 2018, the "last archived version" is used as release of record; the 2018 V1-V2 differ by 382 cells of a discontinued group. The first real-time publication (ECDC annual report/PDF/Atlas before V2) may be V1; SA1 covers this only for the primary metric. Archive not verifiable against the actual dates of publication (acknowledged).
Fix: report forecasting/trend results under SA1 as well, or state that they are unchanged if already computed.

**C1R11-10 MODERATE. Data-year coverage and the S. pneumoniae penicillin withdrawals.**
Evidence: 210 of 498 withdrawals are a change of measure (%R to non-wild-type), 166 are threshold effects. "Withdrawn" is largely a definition artefact and is rightly separated, but the paper's own "6.9%" figure is then an upper bound that mixes artefacts. Fine as presented; ensure the abstract's "5.3% withdrawn" is not taken as unreliability.
Fix: none beyond already-present explanation; MINOR if already clear.

**C1R11-11 MINOR. Incomplete submission sections.**
Evidence: repository DOI, CRediT, funding, COI, AI model/version placeholders remain. Ethics statement carries an unconfirmed bracket.
Fix: complete before submission.

**C1R11-12 MINOR. Generative-AI disclosure.**
Disclosure is adequate. However it says simulated reviews "verify revisions", and reviewer-simulated statistics are cited in Table S1; clarify that no external review has occurred. No further issue.

**C1R11-13 MINOR. Trend emulation is generic (acknowledged); kappa/CI claims on 6,578 assessments with strong autocorrelation (overlapping 4-year windows reused across releases) imply the country-bootstrap CI is only roughly valid. Fix: note overlapping windows.**

## Post hoc analyses vs the paper
The pre-specified results are nulls. The only substantive "finding" and the practical recommendations (P. aeruginosa caution, MDC rule) rest on post hoc analyses (3.2) and a separate non-pre-specified sampling analysis (2.7). The paper discloses this, but the abstract does not mark it. The headline "stable for most indicators, but revisions clustered" is honest as a description; the advice is stronger than the evidence (see 03).

## Scores (1-10)
Novelty 5; rigour 6; statistics 5; reproducibility 8; clarity 7; journal fit 5.

## Recommendation
Major revision (leaning reject under a strict novelty standard). No fatal flaw; the main requirements are mechanism documentation (02), tempered recommendations (03), exposure-matched headline (04), and honest labelling of post hoc content (01, 05). I raised more than 5 MAJOR+MODERATE issues, so no explanation is needed.

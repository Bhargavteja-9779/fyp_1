# Independent verification of cycle-2 fixes (C2R00, C2R02, C2R03, C2R05, C2R07, C2R10, C2R11, C2R12)

Verifier: independent agent; the authors did not write this file. Evidence checked: manuscript/build/manuscript_filled.md (cited as "filled", line numbers of that file), results/cycle2.json, results/manuscript_values.json, supplementary/*, experiments/PREREGISTRATION.md, git log (HEAD cc68e75). No files other than this one and issues.csv were edited; nothing was committed.

## Numbers recomputed from results/cycle2.json against the filled manuscript

| Manuscript statement (filled line) | cycle2.json value | Match |
|---|---|---|
| Withdrawn 498 of 9,392; counts published for 369, recomputed within 1 pp for 358, none for 129 (l.67) | n_withdrawn 498, n_first 9392, with_counts 369, recomp_within_1pp 358, without_counts 129 | yes |
| Cause counts 113 + 210 + 166 + 9 = 498; 221 S. pneumoniae penicillin, 11 under threshold (l.67) | 221 in by_pathogen_group; sum is 498 | yes |
| Composite 6.9% (5.5 to 8.6) overall; 11.6% (9.2 to 14.7) for 2014-2017 (abstract, l.67) | composite_all 0.0686 [0.0553, 0.0856]; 2014-2017 0.1164 [0.0919, 0.1467] | yes |
| Counts-aware 3.0% (2.5 to 3.6) overall, 5.8% (5.1 to 6.6) for 2014-2017, worst case 3.4% | 0.0305 [0.0255, 0.0357]; 0.0585 [0.0508, 0.0662]; 0.0341 | yes |
| Indicator 0.5 to 3.3%; two-way 0.4 to 3.3%; without the two P. aeruginosa indicators 0.6% (0.2 to 1.3) | 0.0049-0.0325; 0.0037-0.0333; 0.0060 [0.0015, 0.0127] | yes |
| Margins 10.4% any, 6.4% >0.1, 4.4% >0.25, 2.8% >0.5 pp | 0.1042, 0.0641, 0.0444, 0.0281 | yes |
| Periods 2.6, 2.2, 0.3% revised >1 pp, with 0.0 to 0.8 as the interval for 2021-2024 | 0.0257, 0.0220, 0.0028 [0, 0.0076] | yes |
| 3 of 146 revisions exceed minimum detectable change | large_vs_mdc n 146, exceed 3 | yes |
| Trend: 800 windows with differing counts, 5.1%, all 41 changed inside; 20 disappeared, 20 appeared, 1 reversed | 800; 0.05125; 41 of 41; 11+9 = 20, 14+6 = 20, 1 | yes |
| Persistence on exposed targets: pip-taz -0.20 pp (-0.41 to -0.004), 141 forecasts; combined 0.09 (-0.39 to 0.55); all -0.02 (-0.04 to 0.00) | -0.1965 [-0.4059, -0.0040], n 141; 0.0907 [-0.3887, 0.5467]; -0.0190 [-0.0394, 0.0019] | yes |
| R3 minus R1 at most 0.003 pp, intervals -0.004 to 0.007 | r3_max_abs 0.0032; extremes -0.0042 and 0.0067 | yes |
| Withdrawal by country IS 28%, LV 13%, MT 13%; 58 late-appearing; O2 5.7%; 37 of 47 pip-taz with changed counts | 0.281, 0.129, 0.127; 58; 0.0571; 37 of 47 | yes |
| Tolerance: 1,201 cells at most 1e-8 pp; 76.1% unchanged at 1e-12 | 1201, max 1.0e-8; 0.7607 | yes |

All thirteen checks agree. No unfilled placeholders remain in the filled manuscript (grep for double braces returns 0).

## Verdicts by issue

Evidence column: "F" = filled manuscript line, "R" = response file. Severity is the reviewer's original severity.

| id | severity | verdict | evidence | remaining action |
|---|---|---|---|---|
| C2R00-01 | MAJOR | closed_justified | F data availability, author contributions, funding, COI sections still carry bracketed placeholders; listed as HUMAN BLOCKER in manuscript/AUTHOR_VERIFICATION_CHECKLIST.md; R batch 1 "Not changed" | Authors must supply repository DOI, CRediT, funding, COI before submission. The paper states the gaps openly. |
| C2R00-02 | MAJOR | closed_justified | F Generative AI statement names Claude but model/version left as "[to be stated by the authors]"; accountability sentence still bracketed. Role description extended (R batch 2) | Authors state model/version and confirm accountability. |
| C2R00-03 | MAJOR | closed | Supplementary_File_S1 no longer cites Figure 3 or Section 3.5 (grep: no match); title now declarative and states design, region, period (F l.1) | None. |
| C2R00-04 | MODERATE | closed | F l.1 declarative, abbreviation-free title | None (see new problem 1 on the title's claim). |
| C2R00-05 | MODERATE | closed_justified | F l.7 "Word count 4152; figures 2; tables 4"; 200-word scope statement and alt text moved to submission-system items (checklist item 22) | Authors fill the submission-system fields. |
| C2R00-06 | MODERATE | closed | Abstract now gives 0.4 to 3.3% and intervals; the "at most 0.03 pp" sentence replaced by "at most 0.013 pp" with the test-period contrasts (F abstract, l.101); cell-step is described in 3.2 | None. |
| C2R00-07 | MODERATE | closed_justified | F ethics statement carries "[Authors to confirm with their institution.]" | Authors name the approving body or exemption authority. |
| C2R00-08 | MODERATE | closed_justified | Similarity check needs a licensed service; preprint status in checklist; R batch 1 | Authors run the similarity check and decide preprint status. The reviewer's concern about close paraphrase of ECDC report text was not checked by the authors. |
| C2R00-09 | MODERATE | closed | F 2.1 states self-registration, "not deposited in an independent registry", thresholds "set by the authors without an external benchmark"; abstract Methods says breakdowns were post hoc; PREREGISTRATION.md pointer appended | See new problem 5 (pointer says commit identifiers exist for D8 onwards; they do not). |
| C2R00-10 | MODERATE | closed | F Table 2 row "SA2 data years 2000-2013 (2014 release vs latest)"; 3.1 "compared between the 2014 and latest releases rather than from their own first releases" | None. |
| C2R00-11 | MINOR | closed_justified | R batch 1: Figure 1 checked at final size, alt text collected in submission system, DOCX tables editable | Authors supply alt text. |
| C2R00-12 | MINOR | closed | F l.71 "Figure 2C" cited in Results 3.2; reference-style confirmation is a journal-formatting item | None. |
| C2R02-01 | MAJOR | closed | F l.21 cites GLOBOCAN release stability (24) and fiscal revisions (25); novelty narrowed to "EARS-Net or other AMR surveillance estimates"; Discussion compares size with GLOBOCAN | None. |
| C2R02-02 | MAJOR | closed | supplementary/tableS2_searches.md has 8 queries dated 2026-12-04 over Europe PMC, OpenAlex and Crossref, including the P. aeruginosa/piperacillin and WUENIC queries; scripts/search_cycle2.py; F l.21 names databases and dates; limitations state screening counts were not recorded | None; the missing screening counts are disclosed. |
| C2R02-03 | MODERATE | closed | F Discussion: pip-taz result "in line with the vintage argument (26), but this was an unadjusted subgroup of tuning targets" (hedged) | None. |
| C2R02-04 | MODERATE | closed | F Discussion: weekly backfill described as "continuous backfill of weekly infectious-disease reporting", not as an analogue of release revisions | None. |
| C2R02-05 | MODERATE | closed | F l.21 "have not, to our knowledge, examined"; no stronger audit claimed | None. |
| C2R02-06 | MODERATE | closed | F abstract "used for current assessments when they are published"; ECDC documentation of supersession cited (34); contribution framed as magnitude with mechanism "unconfirmed" | None. |
| C2R02-07 | MODERATE | closed_justified | F limitations: transfer to GLASS and national systems "may not" occur; title scoped to Europe | None; documentation check of other systems was not done, and the paper does not claim it. |
| C2R02-08 | MINOR | closed | R batch 2: hyndman2008 cited only for order selection (F 2.6 "(38)"); aupaix2024 cited for reporting consequence only | None. |
| C2R02-09 | MINOR | closed | F abstract: H2 now one sentence, "inconclusive"; Jeffrey comparison in Discussion | None. |
| C2R03-01 | MAJOR | closed | Indicator and two-way CIs in abstract and F l.67; share without P. aeruginosa 0.6% (0.2 to 1.3); Fig 2B legend says Wilson intervals treat cells as independent (F l.129); Discussion states country CIs understate | None. |
| C2R03-02 | MAJOR | partially_fixed | F 2.6 and 3.4 state that locked targets were scarcely exposed and call H2 inconclusive; Holm-significant EB contrast reported (+0.012 pp, p = 0.021); exposed analysis labelled exploratory. A positive-control simulation was proposed, not run | Run the injected-revision simulation, or state in the abstract that the locked test could not distinguish "no effect" from "no exposure". The post hoc exposed analysis uses tuning targets, which is declared. |
| C2R03-03 | MAJOR | closed | results/review_r1.json holds Holm-adjusted p for model vs persistence (key model_vs_persistence_holm); F 3.4 "8 of 12 ... significantly less accurate after Holm adjustment"; the reviewer's contradiction came from reading it as unadjusted. Unequal tuning disclosed (2.6, D13) and the claim limited to the seven models | None. |
| C2R03-04 | MAJOR | closed_justified | F 2.4: mixed model "proved unstable ... answered descriptively by the release-step and indicator breakdowns"; Table S3 keeps both specifications | None; RQ2 is now stated to be descriptive. |
| C2R03-05 | MODERATE | closed_justified | Variance rows removed from Table 4; Text S1 states non-identifiability and overdispersion (dispersion 2.1, MDC 8.3 with inflation) | Table 4 still lists the 16.3% z-test row without an overdispersion note; add a footnote. |
| C2R03-06 | MODERATE | closed | F limitations: "weak consistency check over one or two release steps, not a replication", EARS-Net one-release comparator 0.8% | None. |
| C2R03-07 | MODERATE | closed_justified | F 2.5 and 3.3 "Windows overlap and most show no trend ... kappa high partly by construction"; "ignores overdispersion"; share among exposed windows reported (5.1%) | Overdispersion sensitivity not run, disclosed. |
| C2R03-08 | MODERATE | partially_fixed | F 2.1 and Table S1 list deviations; abstract no longer asserts the recalculation mechanism, says "documented". Number of analyses run is still not reported | State the number of post hoc analyses or say it is not countable. Also see new problem 5. |
| C2R03-09 | MODERATE | closed_justified | R batch 1; F 2.3 explains the 1e-6 tolerance and gives the 1e-12 figure; the withdrawn share is shown in the abstract and 3.1 as composite | None. |
| C2R03-10 | MINOR | closed_justified | Minor; Table 4 map and rank metrics now read with the "mostly unchanged" caveat in Discussion | None. |
| C2R03-11 | MINOR | closed | Table 1 caption explains 31 vs 29 groups (F l.139); paired n 2482 and 1669 used consistently in cycle2.json | None. |
| C2R03-12 | MINOR | closed_justified | F 2.6 discloses unequal tuning and that persistence and the mean have no hyperparameters | None. |
| C2R05-01 | MAJOR | closed | withdrawn_counts in cycle2.json (369 with counts, 358 within 1 pp); "withdrawn" redefined in F 2.3; counts-aware bound 3.4% | None. |
| C2R05-02 | MAJOR | closed | By-period results in F 3.1 and abstract; "not supported under any definition" replaced by "only the post hoc composite ... exceeded 10%, for data years 2014-2017" | None. |
| C2R05-03 | MAJOR | closed | Indicator and two-way intervals (cycle2.json gt1_clustering) in abstract; Discussion: indicator intervals "more than twice as wide" (1.1 vs 2.8 pp width, true) | None. |
| C2R05-04 | MAJOR | partially_fixed | F 3.4 reports pip-taz -0.20 pp and combined-resistance 0.09 pp on exposed targets, labelled exploratory; the 2019 target subset (n = 28, -0.47 pp) in cycle2.json is not reported | No target set unexposed to tuning exists; state this in the abstract or run the simulation (see C2R03-02). |
| C2R05-05 | MODERATE | closed | F 2.6 and 3.4 call the periods locked and scarcely revised; R1/R2 near-identical truth acknowledged ("H2 inconclusive rather than refuted") | None. |
| C2R05-06 | MODERATE | closed | See C2R03-06 | None. |
| C2R05-07 | MODERATE | closed | F 3.1: IS 28%, LV 13%, MT 13%, 58 late-appearing cells (cycle2.json agrees) | None. |
| C2R05-08 | MODERATE | closed | F 2.2 names the excluded CURRENT dataset (= 2023 release); release labels in Table S8 | None. |
| C2R05-09 | MODERATE | closed | F 2.3 cause order (discontinued, threshold, measure, other) now matches 3.1 counts (113, 166, 210, 9) | None. |
| C2R05-10 | MINOR | closed_justified | Limitation by construction; breakpoint mechanisms discussed as unconfirmed | None. |
| C2R05-11 | MINOR | closed | F limitations: UK data years to 2019 (uk_last_data_year 2019) | None. |
| C2R05-12 | MINOR | closed | F 2.4 and Table S3 state instability | None. |
| C2R07-01 | MAJOR | closed_justified | Full margin range in F 3.1 (10.4, 6.4, 4.4, 2.8, 1.6%); margin described as author-set without benchmark (2.1); 3 of 146 above MDC. The margin cannot be anchored externally | None. See new problem 3 on how MDC is used. |
| C2R07-02 | MAJOR | closed | Composite in abstract and 3.1 (6.9% overall, 11.6% for 2014-2017); H1 verdict stated with the exception | None. |
| C2R07-03 | MAJOR | partially_fixed | "Stable for recent data years" removed from abstract and Discussion (F l.103 "data years after 2021 have not yet been exposed"), by-period shares given (0.3% for 2021-2024). The final sentence of the Discussion (F l.127) still says "stable for most indicators and recent data years" | Delete "and recent data years" from the closing sentence; lag-matched revision rates are in Table S9 but not discussed. |
| C2R07-04 | MAJOR | partially_fixed | F 2.6 and 3.4 disclose 1 to 12 configurations and limit the claim to the seven models. Equal-budget re-tuning and a stronger naive baseline were not run; R batch 2 gives only "secondary" as the reason | Either rerun with equal tuning budget (feasible) or keep the scope limitation and say the persistence comparison is not like-for-like. |
| C2R07-05 | MAJOR | partially_fixed | H2 relabelled inconclusive and exposed-subgroup analysis labelled exploratory (F 3.4); positive-control simulation "proposed" in Discussion but not run, response says not needed | Run the simulation or keep H2 out of the abstract's headline; the relabelling alone is a wording change. |
| C2R07-06 | MODERATE | closed | Two-way interval 0.4 to 3.3% in abstract | None. |
| C2R07-07 | MODERATE | closed | Table 3 caption flags the combined indicator as a definitional change; S. pneumoniae penicillin counted as withdrawn | None. |
| C2R07-08 | MODERATE | closed | F 2.3 tolerance explained; cycle2.json tiny_diff 1,201 cells; unchanged_1e12 76.1% | None. |
| C2R07-09 | MODERATE | closed_justified | Counts differ because of the reviewer's emulation; F 2.5 "does not reproduce ECDC's own trend analyses"; overdispersion disclosed as ignored | None. |
| C2R07-10 | MINOR | closed_justified | Thresholds declared self-set (F 2.1); D13 discloses tuning; SA3 stated as identical because none published (F 2.4) | None. |
| C2R07-11 | MINOR | closed_justified | Same as C2R00-01 | Authors. |
| C2R10-01 | MAJOR | closed | Abstract gives 0.4 to 3.3% beside the country interval | None. |
| C2R10-02 | MAJOR | closed | Composite in abstract; "not made co-primary" justified (protocol defined primary) | None. |
| C2R10-03 | MAJOR | closed | R3 defined (F 2.6) and reported (3.4); H2 "inconclusive"; pip-taz removed from abstract | See C2R03-02 for the unrun simulation. |
| C2R10-04 | MAJOR | closed | F 3.2 and Discussion: 37 of 47 with changed counts; mechanism "unconfirmed"; "equally plausible" reprocessed data | None. |
| C2R10-05 | MODERATE | closed | MDC benchmark 3 of 146; Discussion states agreement measures high "by construction" | See new problem 3. |
| C2R10-06 | MODERATE | closed | F 2.1 and abstract Methods label post hoc analyses; Table 3 selection described as indicator-level, full list in Table 3 | None. |
| C2R10-07 | MODERATE | closed | "11 of 30,977 cell-steps" now explained as cell-steps after the 2021 release with Table S4 reference (F 3.2); still appears unexplained in the final sentence | Optional: define "cell-step" at first use. |
| C2R10-08 | MODERATE | closed | Searches logged in Table S2 (8 new queries, 4 Dec 2026); screening counts for 1 Dec not recorded and said so | None. |
| C2R10-09 | MODERATE | closed_justified | Placeholders unchanged; checklist | Authors. |
| C2R10-10 | MINOR | closed | See C2R02-08 | None. |
| C2R10-11 | MINOR | closed | R3 defined in 2.6; Holm p reported (F 3.4); p-value policy in 2.7 aligned; word count on first page | None. |
| C2R11-01 | MAJOR | partially_fixed | Same as C2R03-02: H2 inconclusive, PA interval no longer judged against a margin; no decision rule, stated | Simulation or abstract statement of the untestability; see C2R03-02. |
| C2R11-02 | MAJOR | closed | F 3.4 reports the Holm-significant EB contrast (+0.012 pp, p = 0.021) | None. |
| C2R11-03 | MAJOR | closed | Headline reframed by definition: abstract gives primary, composite and counts-aware figures; definitional changes flagged in Table 3 and 3.2 | None. |
| C2R11-04 | MAJOR | closed | Period-specific shares with CIs; clustered intervals; "recent years ... not assessable" stated | None. |
| C2R11-05 | MAJOR | closed | D21 redefinition: 41 of 41 reclassifications inside the 800 windows (cycle2.json) | None. |
| C2R11-06 | MAJOR | partially_fixed | Post hoc status stated in abstract Methods and 2.1; "locked" wording kept for forecasts only; unlogged post hoc reads disclosed in Table S1; no independent time-stamp (stated). AI-only validation stated | Re-check that "locked" is used only for the forecast periods; the claim check (C2R12-02) must be finished. |
| C2R11-07 | MODERATE | closed | F 3.2 "no ECDC text states that earlier years were recalculated" matches abstract wording | None. |
| C2R11-08 | MODERATE | closed_justified | Limitation: "archive integrity could not be verified independently" (F l.123); PDF tables not parseable here | Authors may spot-check annex tables. |
| C2R11-09 | MODERATE | closed_justified | Scope judgement; forecasting kept as pre-specified H2 with weak-test statement | None. |
| C2R11-10 | MODERATE | closed | See C2R05-03 | None. |
| C2R11-11 | MODERATE | closed_justified | Novelty narrowed; limitation on missing screening counts | None. |
| C2R11-12 | MINOR | closed_justified | Same as C2R00-01 | Authors. |
| C2R11-13 | MINOR | closed | Fig 2B legend explains Wilson vs country-bootstrap; Table 3 CIs only where at least five cells | None. |
| C2R11-14 | MINOR | closed | Table 1 caption explains 31 vs 29 groups | None. |
| C2R11-15 | MINOR | closed | Abstract forecast statement is a single sentence: "at most 0.013 pp" for contrasts, with intervals reported in 3.4 | None. |
| C2R12-01 | MAJOR | partially_fixed | F 2.6 states no decision rule for H2 existed; verdict changed to "inconclusive"; Holm-significant contrast and external ranking change (persistence under R1, GBM under R2) reported | The pre-registered claim "H2 not supported" is gone, but without the simulation H2 stays untested; same action as C2R03-02. |
| C2R12-02 | MAJOR | reopened | manuscript/references/claim_check_summary.md still reports 13 PARTIAL and 8 UNCHECKABLE and dates from the wip commit 9d61cfc; no REVIEW/claim_check_cycle2.md exists. Citation sentences were edited after that check, and F Generative AI statement still says references were "checked against their DOI records or web pages" | Finish the re-check on the final text, commit its output, and limit the statement to what was verified (abstract-level checks only). |
| C2R12-03 | MODERATE | partially_fixed | F 2.1 "D8 onwards" corrected, but Table S1 D8-D22 have no commit identifiers (columns: ID, When, Change, Reason, Effect); header gives commits only for protocol v1, amendment and aaf3204. F 2.1 says Table S1 gives commit identifiers "for the protocol and analysis scripts" and PREREGISTRATION.md says D8 onwards are "listed with commit identifiers" | Add commit hashes to D8-D22 or correct both sentences. |
| C2R12-04 | MODERATE | closed_justified | Table S1 header: feasibility count 18,380 and 17,524 cells, "code of that count was not kept"; F 2.1 | None. |
| C2R12-05 | MODERATE | closed_justified | results/test_access_log.csv has two logged accesses; Table S1 discloses re-reads; hashing after the fact adds no evidence (sound) | None. |
| C2R12-06 | MODERATE | closed_justified | F AI statement now includes proposing question, hypotheses and thresholds, writing the protocol and amendment; model name and accountability sentence still bracketed | Authors. |
| C2R12-07 | MODERATE | closed | O2 5.7% (cycle2.json o2), reclassification direction 20/20/1, R3 and Kendall tau (1.00 and 0.81) all in F 3.1, 3.3, 3.4 | None. |
| C2R12-08 | MINOR | closed_justified | F data availability "as stated on ECDC's copyright page; authors to confirm" | Authors confirm licence. |
| C2R12-09 | MINOR | closed_justified | F 2.7 "Seeds for all resampling ... are fixed in the code"; SEED constant in scripts/cycle2_analyses.py | Values not printed in the paper; acceptable. |

## New problems introduced by the fixes

1. Closing sentence contradicts the body. F l.127 ("Overall, published EARS-Net estimates were stable for most indicators and recent data years") conflicts with the abstract and Discussion, which now say stability after 2021 "is not yet established". The title ("mostly stable") also leads with stability although the composite exceeds 10% for 2014-2017.
2. Reference check claim is stale. The AI statement still says references were checked; the claim-check file predates the final wording and shows 13 PARTIAL and 8 UNCHECKABLE rows. The response says a re-check is "running", but no output exists in the repository.
3. MDC benchmark is not like for like. "Small relative to sampling uncertainty" (abstract) and "almost all revisions were smaller than the change a single year's data can detect" compare a revision of the same data year with the year-on-year change in different isolates (equal-n binomial MDC, median 5.4 pp, 8.3 pp with overdispersion). A revision of the same underlying estimate carries no between-year sampling noise. The statement should be rephrased or removed from the abstract.
4. Abstract and Discussion wording on H2. The abstract says the comparison was "inconclusive" but the Discussion says forecast evaluations are "hardly affected by data version" and that revised data "made persistence look somewhat more accurate, in line with the vintage argument". The latter rests on an unadjusted subgroup of tuning targets with a CI of -0.41 to -0.004 pp, so the second statement is stronger than the evidence.
5. Commit-identifier claim is false for D8 onwards. PREREGISTRATION.md (appended note) says D8 onwards are listed "with commit identifiers" in Table S1; Table S1 has none for those rows. The note is dated 2026-12-03 but was committed on 2026-12-04 (commit 90de866).
6. Unreported subset. cycle2.json contains a 2019-target subgroup for pip-taz (n = 28, -0.47 pp) that is not reported, while the whole-subgroup figure (-0.20 pp, n = 141) is. This is selective only in the sense of unreported, but the paper should say which version is the primary exploratory estimate.
7. Several fixes depend on bracketed placeholders (DOI, CRediT, funding, COI, ethics authority, AI model/version, accountability sentence). The manuscript as it stands cannot be submitted; this is marked as human blockers, so it is not counted as an open scientific issue.

## Summary counts

closed 52; closed_justified 28; partially_fixed 10; reopened 1 (total 91 issues).

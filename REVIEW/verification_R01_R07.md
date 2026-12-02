# Independent verification of revision round R01-R07

Counts: CLOSED 58, CLOSED-JUSTIFIED 13, REOPEN 10 (total 81).

Numbers spot-checked against results/*.json (all matched): 9,392/498/8,894; 89.6%; 1.6% CI; 26%/24% with CIs and n; 68% P. aeruginosa share; 2.4% vs 0.3%; 56/57/146 giving 77%; 6.7%/5.7%/2.4% transitions; ES 5.6%; 4 zero countries; 2.0% (1.0-3.0) of 2,101; kappa CI; var z 2.79 and 36% (29-45); MDC 4.6/6.6/1.5/7.7; withdrawal causes 166/113/210/9; 369 / 1.7%; worst case 6.9%; margins; 8 of 12 Holm; GBM -0.03; weighted +0.04/+0.05; max R2-R1 0.013 and Holm p 0.021; floor 1.35; phi 2.1; P. aeruginosa step 0.0 (-1.3 to 1.1); 14/14 R2-R1 CIs inside +-0.1 (max bound 0.047). Pytest: 13 passed.

| id | verdict | evidence | remaining action |
|---|---|---|---|
| R01-01 | CLOSED | Table 3 + Sec 3.2: P. aeruginosa 2019->2020 step examined (mean 0.0 pp, review_r1.json pa_step_mean_by_transition 0.0017; range -1.30..1.09) | See NEW-R1-02: test is pooled over all P. aeruginosa groups, weak |
| R01-02 | CLOSED | Sec 3.1: 166/113/210/9 = 498 matches withdrawn_causes (other=219=210+9); worst-case 6.9% (0.0686) | See NEW-R1-03 (210 'truncation' is a residual label) |
| R01-03 | CLOSED | Sec 3.1 margins 4.4/2.8/1.7/1.2/0.7 = review_r1.json margins; relative and SE margin reported | Clinical anchoring of 1 pp not argued; acceptable |
| R01-04 | CLOSED | Table 3 by group x period; pip-taz 24.2% (47/194), all downward, mean -3.2; mechanism hedged in Discussion | None |
| R01-05 | CLOSED | %R defined in 2.2; 16.3% vs 5% null in 3.6 and Discussion | None |
| R01-06 | CLOSED-JUSTIFIED | Intro and Discussion state 2030 targets are incidence-based; Atlas has no incidence denominators | None |
| R01-07 | CLOSED | Methods 2.5 'not ECDC procedure'; 2.0% (1.0-3.0) among 2,101 trend windows; kappa CI 0.980-0.994 match JSON | None |
| R01-08 | CLOSED-JUSTIFIED | Forecasting kept, COVID years and 1.35 pp floor stated; weighted contrasts reported | None |
| R01-09 | CLOSED | By-country range (ES 5.6%, 4 countries zero), S6 coverage-change exclusion, MDC by n quartile | None |
| R01-10 | CLOSED | 2.1 self-registered stated; S1 lists deviations and review-stage analyses; advice made conditional | Add commit ids for review-stage block (NEW-R1-06) |
| R01-11 | CLOSED | Definitions in 2.2-2.3; I+R only 2014-2017 stated | None |
| R01-12 | CLOSED | Discussion advice now conditional on P. aeruginosa / pre-2021 / threshold series | None |
| R02-01 | CLOSED | Jeffrey 2020 = ref 24, cited in Discussion | None |
| R02-02 | CLOSED | Supplementary S2 has dates, databases, strings, hits; 'to our knowledge'; ECDC documentation gap stated | None |
| R02-03 | CLOSED | Retitled 'stability'; withdrawn cells quantified incl. worst case | None |
| R02-04 | CLOSED | Kalanxhi cited (27); MDC with phi 2.1 (6.6 pp) | None |
| R02-05 | CLOSED | Tang 2025, Niu 2026, Wolffram, Mellor added (18,19,34,35) | News-vs-noise test not done and not stated as limitation (optional) |
| R02-06 | CLOSED | Weak refs removed; forecasting claim now rests on 20-24 | None |
| R02-07 | REOPEN | Limitation says only 'may not transfer to GLASS'; no statement that no GLASS revision analysis exists; no data-quality citation | Add one sentence + citation |
| R03-01 | CLOSED | 'nearly all' absent (grep 0); extra-binomial variation named in Discussion | None |
| R03-02 | REOPEN | 1/var(z)=0.359 matches JSON, CI 0.291-0.447 present, but the estimand is share of variance of the standardised change; my recomputation on raw pp change gives 0.496 (and MAD-robust z gives ~0.49, winsorised ~0.42). Methods/abstract call it 'variance of year-on-year change' | Define estimand; report raw-scale and robust shares or soften to 'roughly a third to a half' |
| R03-03 | CLOSED | Alternative margins incl. SE units; Discussion compares with MDC | None |
| R03-04 | CLOSED | Combined instability 6.9% (0.0686) in 3.1 | See NEW-R1-04 (4.0% variant) |
| R03-05 | CLOSED | Model moved to Table S3 with frequentist refit; ORs match extra_r0.json a2_glm_cluster; Spn 'not estimable' | None |
| R03-06 | CLOSED-JUSTIFIED | Kappa CI added; ~30 clusters caveat in 2.9; leave-one-country-out not done | None |
| R03-07 | CLOSED | 16.3% (13.6-19.1) vs 5%; MDC by prevalence and S5 lookup | Clip at p=0.005 not described (minor) |
| R03-08 | CLOSED | 1.35 pp floor reported alongside persistence 3.04 and caveat on unexplained error | None |
| R03-09 | CLOSED | Equivalence margin 0.1 pp: all 14 R2-R1 CIs verified inside (max |bound| 0.047); H2 limited scope stated | None |
| R03-10 | CLOSED | Overdispersion of CA test and emulation limits stated | None |
| R03-11 | CLOSED | S1 timestamps stated, D8/D9 marked 'after primary results', review block listed | None |
| R03-12 | CLOSED | Causal wording hedged ('aggregated data cannot confirm') | None |
| R03-13 | CLOSED | Abstract no longer quotes unpaired MAE CIs; Table 2 has quantiles | None |
| R03-14 | REOPEN | Methods give 2000 replicates, fixed seed, but bootstrap p-value construction (two-sided percentile, 1/2000 resolution) is not described in the manuscript | One sentence in 2.9 |
| R04-01 | CLOSED | Equivalence margin added; Holm p 0.021 matches statistics.json | None |
| R04-02 | CLOSED-JUSTIFIED | Last version used (2.2); versions differ by <=39 cells; forecasting not rerun on S1 | State that forecasting used last version only |
| R04-03 | CLOSED | D15 and Methods | None |
| R04-04 | CLOSED | D11-D13 and Discussion limitation on tuning budgets | None |
| R04-05 | CLOSED-JUSTIFIED | 2.9 and limitations acknowledge ~30 clusters; release clustering not done | None |
| R04-06 | CLOSED | Emulation not ECDC's; among-trend agreement | None |
| R04-07 | CLOSED | VB model relegated to S3; Discussion no longer leans on it | None |
| R04-08 | CLOSED | Post hoc re-use of stored test predictions disclosed in 2.6 and S1 | None |
| R04-09 | CLOSED | z-based share, 16.3 vs 5%, overdispersed MDC | None |
| R04-10 | REOPEN | No mention that intervals are additive, homoscedastic, unbounded; WIS only for R1 in Table 4 | Add limitation sentence |
| R04-11 | REOPEN | Neither manuscript nor S1 addresses gap handling in series or AIC comparison across differencing orders | Add to S1/limitations |
| R04-12 | CLOSED | Withdrawal causes separated; ties minor | None |
| R04-13 | CLOSED | D10-D15 cover M6, M7, M3 window, budgets, seed aggregation | None |
| R04-14 | REOPEN | tests/: 13 pass; WIS/Holm/R3 identity tests exist, but the MDC test recomputes the formula and never calls repository code (tautological); no leakage perturbation test | Test real MDC function; add perturbation test |
| R05-01 | CLOSED | Table 3, Abstract, 3.2, Discussion; 26.1/24.2 match JSON | None |
| R05-02 | CLOSED | 56+57=113/146=77.4% matches big_revision_jump_release; S4 table | None |
| R05-03 | CLOSED | Threshold 10->20 from 2021 verified in min_n_with_pct_by_release; discontinued groups | See NEW-R1-03 |
| R05-04 | CLOSED-JUSTIFIED | Version comparison reported (2021 identical, 2017 2 cells, 2015 39, 2018 one group); spot-check vs PDFs not done, stated unverifiable | None |
| R05-05 | CLOSED | 2.7 and 3.5: one re-extraction, consistency not generalisation | None |
| R05-06 | CLOSED | Relative, SE, weighted margins; ES 5.6% | None |
| R05-07 | CLOSED | Stratified proportions in main text | None |
| R05-08 | CLOSED-JUSTIFIED | 'Stable' wording adopted; first-isolate/sampling bias unchecked but limited to 'stable not representative' framing | None |
| R05-09 | CLOSED | 2.0% among 2,101; kappa CI | None |
| R05-10 | CLOSED | 2.4% vs 0.3% reported; re-extraction framing; Fig 2C legend notes exposure | Limitations could state exposure confounding explicitly |
| R05-11 | CLOSED | CIs on rows with >=5 events (Table 3); multiplicity not applied but rows descriptive | None |
| R05-12 | CLOSED | Latest-release threshold 20 stated; withdrawn terms split | None |
| R06-01 | CLOSED-JUSTIFIED | Overdispersed MDC and S5; no binomial-CI baseline comparison, but 16.3% vs 5% shows binomial is too narrow | None |
| R06-02 | CLOSED | Release-transition table S4 identifies re-extraction events; 89.6% tolerance fix | None |
| R06-03 | REOPEN | Decline rationale ('incidence denominators not in Atlas') does not cover %R revisions for the 2019 baseline year of the target combinations (MRSA, 3GC-R E. coli, carbapenem-R K. pneumoniae), which are computable | Report revision of 2019 %R for those three combos |
| R06-04 | REOPEN | No withdrawn-cell list, flag or recipe supplied; withdrawn cells still absent from decision-agreement analyses and this is not stated | Provide CSV of withdrawn cells + one limitation sentence |
| R06-05 | CLOSED | Single estimate with CI replaces 50%-to-nearly-all; 16.3% vs 5% null | Scale issue tracked under R03-02/NEW-R1-01 |
| R06-06 | CLOSED | Relative margin and prevalence-stratified MDC | None |
| R06-07 | CLOSED-JUSTIFIED | n<10 (now <20) unavailable, stated; withdrawn share reported | None |
| R06-08 | CLOSED | Table S5 lookup by n and p, binomial and overdispersed | None |
| R06-09 | CLOSED | 'Stability' terminology; map-class changes reported | None |
| R06-10 | CLOSED | COVID caveat and floor stated | None |
| R06-11 | CLOSED-JUSTIFIED | DOI placeholder is an author task; no calculator shipped | Deposit repository before submission |
| R07-01 | CLOSED | Two P. aeruginosa groups in Abstract/3.2; 68% (0.685) of large revisions | None |
| R07-02 | CLOSED | H2 limited scope and equivalence margin | None |
| R07-03 | REOPEN | Abstract 'no model was more accurate than carrying forward the last value' is a significance statement (GBM -0.03 test; R07 reported blends/shrinkage better in test); blends and grid-edge issue not discussed | Reword to 'none significantly more accurate' and report point differences |
| R07-04 | CLOSED | Isolate-weighted contrasts +0.04/+0.05 match JSON (0.038/0.053) | None |
| R07-05 | CLOSED-JUSTIFIED | Limited scope for recent targets stated; 2024-only contrasts (max 0.006) exist in extra_r0.json | Put the 2024-only number in text |
| R07-06 | CLOSED | Margin curve, relative, SE; withdrawals incl. | None |
| R07-07 | CLOSED-JUSTIFIED | R07 proxy declined in response (different estimand); emulation caveat in manuscript | None |
| R07-08 | CLOSED-JUSTIFIED | One-year horizon stated as limitation | None |
| R07-09 | CLOSED | 89.6% with 1e-6 tolerance (0.8958); 76.3 absent from text | None |
| R07-10 | REOPEN | Raw vs logit trend comparison not reported anywhere in manuscript or S1 | One sentence with the number |
| R07-11 | CLOSED | Bracket replaced; MDC floor caveat | None |

## New problems introduced by the revision

- NEW-R1-01 (MODERATE): variance share 36% is on the standardised-z scale; on raw pp change it is about 50% (recomputed 0.496; this is the old noise_variance_share 0.497 in extra_r0.json) and robust z gives about 49%. Methods and Abstract describe it as share of variance of year-on-year change; the headline is estimand-dependent and z has heavy tails.
- NEW-R1-02 (MODERATE): EUCAST step check pools all P. aeruginosa groups, not piperacillin-tazobactam; mean 0.0 is uninformative and the comparison value for other pathogens (0.62 pp) is unreported. Discussion inference 'consistent with a consistent recalculation of all years' is circular.
- NEW-R1-03 (MODERATE): the 210 S. pneumoniae penicillin withdrawals are the residual 'other' category, labelled 'truncation' without verifying which years were removed; Abstract/Discussion then call withdrawals administrative.
- NEW-R1-04 (MODERATE): '4.0% excluding administrative withdrawals' counts the 210 truncations (and 9 others) as non-administrative (219 added: 365/9,113). If truncation is administrative as the Discussion says, the figure is about 1.7%. Narrative and number conflict.
- NEW-R1-05 (MINOR): results/manuscript_values.json still holds superseded values (zero 76.3, noise_var_share 50, o3_dis_pct 5.0, noise_obs/exp/ratio) and Table 5 still shows the old mean-absolute-change rows (3.09 vs 2.18) that the Methods say were replaced; scripts/check_numbers.py reads the docx, not this markdown, so these were not caught.
- NEW-R1-06 (MINOR): response claims commit identifiers for review-stage analyses; S1 gives none for that block, and D5 still gives the old reason (ECDC does not publish %R for n<10) rather than the threshold history.
- NEW-R1-07 (MINOR): MDC unit test is tautological; archive comparison counts (382 cells for 2018) differ from the 415 index entries I found for the same group (NaN handling), harmless but unexplained.
- NEW-R1-08 (MINOR): equivalence margin 0.1 pp is post hoc and not drawn in Figure 5B; Figure 2B still pooled by pathogen only (Table 3 carries the group detail).

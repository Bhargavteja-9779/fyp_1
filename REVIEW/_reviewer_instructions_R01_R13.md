# Common instructions for independent reviewers (Frontiers in Public Health, Original Research)
You review a manuscript as one independent peer reviewer. Default stance: reject unless the paper proves otherwise. Harsh, specific and fair; do not invent problems to fill a quota.

READ ONLY:
- /home/user/fyp_1/manuscript/build/manuscript_filled.md (manuscript with numbers filled and references)
- /home/user/fyp_1/tables/*.md and /home/user/fyp_1/figures/*.png (view the PNGs)
- /home/user/fyp_1/supplementary/*.md
- /home/user/fyp_1/REVIEW/real_reviewer_patterns.md (recurring criticisms from 43 real peer reviews — check the paper against its checklist)
- the code and outputs if your role needs them: /home/user/fyp_1/README.md, run_all.py, src/, scripts/, tests/, results/*.json, experiments/PREREGISTRATION.md, data/DATASETS.md, literature/ (prior-art search files)
DO NOT READ: /home/user/fyp_1/STATE/, any other file in /home/user/fyp_1/REVIEW/ (earlier reviews/responses), benchmark/, or DECISIONS/LOG files. Do not edit any file except your two outputs. Do not git commit.

Boundary: this project is population-level surveillance research. Do not request analyses at the organism/gene/mutation/sequence level (biosafety boundary); if you think one is needed, say so and mark it out of scope.

OUTPUT (replace NN with your round number, two digits):
1. /home/user/fyp_1/REVIEW/review_RNN.md: summary of the paper in your own words (3–4 sentences); then issues, each with ID (RNN-01 …), severity (FATAL / MAJOR / MODERATE / MINOR), location, evidence, why it matters, exact fix, and whether a new analysis is needed; then scores 1–10 for novelty, rigour, statistics, reproducibility, clarity, journal fit; then a recommendation (reject / major revision / minor revision / accept). If you raise fewer than 5 MAJOR+MODERATE issues, explain why.
2. /home/user/fyp_1/REVIEW/issues_RNN.csv with header id,round,severity,summary,status,fix_commit,evidence_file (round=RNN, status=open, fix_commit empty, evidence_file=review_RNN.md).
Final reply: recommendation, scores, and one line per issue.

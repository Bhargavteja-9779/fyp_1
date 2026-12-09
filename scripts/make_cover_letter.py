#!/usr/bin/env python3
"""Build manuscript/cover_letter.docx; numbers from results/manuscript_values.json."""
import json, re
from pathlib import Path
from docx import Document
from docx.shared import Pt
ROOT = Path(__file__).resolve().parents[1]
V = json.load(open(ROOT / "results/manuscript_values.json"))
title = re.search(r"^title: (.*)$", (ROOT / "manuscript/source/manuscript.md").read_text(), re.M).group(1).strip().strip('"')
P = [
"[Date]",
"Editorial Office, Frontiers in Public Health ([specialty section — authors to choose at submission])",
"Dear Editor,",
f"We submit the Original Research article \"{title}\" for consideration in Frontiers in Public Health.",
f"Public-health users take EARS-Net antimicrobial resistance percentages from ECDC's annual releases, but how much published estimates change in later releases has not, to our knowledge, been quantified for EARS-Net or other AMR surveillance systems. We compared every first-release country-level estimate for data years 2014–2024 with the latest archived release. Of {V['n_cells']} estimates still published as percentages, {V['unchanged_tol']}% were unchanged and {V['gt1']} changed by more than 1 percentage point; another {V['flow_withdrawn']} of {V['flow_first']} ({V['flow_withdrawn_pct']}%) lost their published percentage. Large revisions came as a few release-wide events concentrated in two Pseudomonas aeruginosa indicators, and trend classes changed in {V['a3_reclass']} of assessments. Archived values agreed with ECDC's printed 2018 report for {V['xc_agree_pct']}% of {V['xc_n']} checked values.",
"The study fits the journal's scope in surveillance methodology and data quality for public-health decision-making. It gives users of EARS-Net, including those monitoring EU AMR targets, a quantitative basis for how to treat revised figures and older releases.",
"The protocol was committed to a public version-controlled repository before outcomes were computed (not externally registered); all deviations are listed in Supplementary Table S1, and the study follows the RECORD extension of STROBE. The data are public aggregated surveillance data; no individual-level data were used. Code, derived data and results are available at [repository DOI — authors to insert].",
"Generative AI was used extensively in this work, as described in the Generative AI statement of the manuscript; the authors take full responsibility for the content.",
"This manuscript is original, has not been published and is not under consideration elsewhere. All authors approved the submission. [Authors to confirm.] The authors declare [no competing interests — authors to confirm].",
"Suggested reviewers (no conflicts of interest): [Name, affiliation, email — authors to insert, x3].",
"Sincerely,",
"[Corresponding author name, affiliation, address, email, ORCID — authors to insert]",
]
d = Document(); st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11)
for p in P: d.add_paragraph(p)
d.save(ROOT / "manuscript/cover_letter.docx"); print("cover letter written")

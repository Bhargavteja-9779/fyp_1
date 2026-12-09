#!/usr/bin/env python3
"""Fill {{placeholders}} from results/manuscript_values.json, number [@citations] by first appearance (Vancouver),
and write manuscript/build/manuscript_filled.md and manuscript/Final_Manuscript.docx (tables and figures embedded)."""
import json, re, sys
from pathlib import Path
import pandas as pd
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "manuscript/source/manuscript.md"; OUT = ROOT / "manuscript/build"; OUT.mkdir(parents=True, exist_ok=True)
V = json.load(open(ROOT / "results/manuscript_values.json"))
REFS = json.load(open(ROOT / "manuscript/references/formatted.json"))
TABLES = [("Table 1", "table1_data", "First-release cells by data year (at least 10 tested isolates). Withdrawn cells are counted here but excluded from revision estimates; the groups include two *Streptococcus pneumoniae* groups with no %R in the latest release, so revision analyses cover {{n_ind_prim}} groups."),
          ("Table 2", "table2_revisions", "Revisions of EARS-Net resistance percentages between first and latest release: primary and pre-specified sensitivity analyses (SA). CI, 95% confidence interval from resampling countries, which ignores clustering by indicator (intervals from resampling indicators and countries jointly are wider; Results 3.1); pp, percentage points; trend class change from Cochran–Armitage classification of four-year windows."),
          ("Table 3", "table3_revision_by_group", "Percentage of cells revised by more than 1 percentage point, by pathogen–antimicrobial group and period of data year (added after the primary results). The *P. aeruginosa* combined-resistance indicator changed its inclusion rule (a documented definitional change rather than a data correction). Confidence intervals (resampling countries) where at least five cells were revised."),
          ("Table 4", "table4_decisions_sampling", "Stability of map classes and country rankings, replication in the food- and waterborne stream, and sampling variation (amendment analyses).")]
FIGS = ["fig1_design", "fig2_revisions"]

def fill(text):
    missing = sorted({k for k in re.findall(r"\{\{(\w+)\}\}", text) if k not in V})
    if missing:
        sys.exit(f"missing values: {missing}")
    return re.sub(r"\{\{(\w+)\}\}", lambda m: V[m.group(1)], text)

def cite(text):
    order = []
    def rep(m):
        keys = [k.strip().lstrip("@") for k in m.group(1).split(";")]
        nums = []
        for k in keys:
            if k not in REFS:
                sys.exit(f"unknown/unverified reference: {k}")
            if k not in order:
                order.append(k)
            nums.append(order.index(k) + 1)
        nums = sorted(nums); parts, i = [], 0
        while i < len(nums):
            j = i
            while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
                j += 1
            parts.append(f"{nums[i]}–{nums[j]}" if j - i >= 2 else ", ".join(str(n) for n in nums[i:j + 1]))
            i = j + 1
        return "(" + ", ".join(parts) + ")"
    text = re.sub(r"\[(@[^\]]+)\]", rep, text)
    return text, order

def add_runs(par, text):
    for tok in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text):
        if tok.startswith("**"):
            par.add_run(tok[2:-2]).bold = True
        elif tok.startswith("*") and len(tok) > 1:
            par.add_run(tok[1:-1]).italic = True
        elif tok:
            par.add_run(tok)

def main():
    raw = SRC.read_text()
    meta, body = raw.split("---", 2)[1], raw.split("---", 2)[2]
    md = dict(re.findall(r"^(\w+): \"?(.*?)\"?$", meta, re.M))
    body, order = cite(fill(body))
    refs = "\n".join(f"{i+1}. {REFS[k]}" for i, k in enumerate(order))
    tabs = "\n\n# Tables\n\n" + "\n\n".join(f"**{lab}.** {fill(cap)}\n\n" + (ROOT / f"tables/{name}.md").read_text() for lab, name, cap in TABLES)
    main_words = len(re.sub(r"(?m)^#.*$", "", body[body.index("# 1 Introduction"):body.index("# Data availability")]).split())
    counts = f"Word count (Introduction to Discussion): {main_words}; figures: {len(FIGS)}; tables: {len(TABLES)}"
    filled = f"# {md['title']}\n\nBhargav Teja P N, [Second author name], Chinnuuu\n\nRunning title: {md['running_title']}\n\nKeywords: {md['keywords']}\n\n{counts}\n\n" + body + "\n\n# References\n\n" + refs + tabs + "\n"
    (OUT / "manuscript_filled.md").write_text(filled)
    (OUT / "citation_order.json").write_text(json.dumps(order))
    doc = Document()
    st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
    doc.add_heading(md["title"], level=0)
    for line in ["Bhargav Teja P N¹, [Second author name]², Chinnuuu³", "¹[Affiliation] ²[Affiliation] ³[Affiliation]", "Corresponding author: [Name, email — to be completed]",
                 f"Running title: {md['running_title']}", f"Keywords: {md['keywords']}", counts]:
        doc.add_paragraph(line)
    figs_section = False
    for block in re.split(r"\n\s*\n", body.strip()):
        b = block.strip()
        if b.startswith("# "):
            figs_section = b[2:].startswith("Figure legends")
            doc.add_heading(b[2:], level=1); continue
        if b.startswith("## "):
            doc.add_heading(b[3:], level=2); continue
        p = doc.add_paragraph(); add_runs(p, b.replace("\n", " "))
        p.paragraph_format.line_spacing = 2.0 if not figs_section else 1.15
    doc.add_heading("References", level=1)
    for i, k in enumerate(order):
        doc.add_paragraph(f"{i+1}. {REFS[k]}")
    doc.add_page_break(); doc.add_heading("Tables", level=1)
    for lab, name, cap in TABLES:
        df = pd.read_csv(ROOT / f"tables/{name}.csv").fillna("")
        doc.add_paragraph().add_run(f"{lab}. {fill(cap).replace('*', '')}").bold = True
        t = doc.add_table(rows=1, cols=len(df.columns)); t.style = "Table Grid"
        for j, c in enumerate(df.columns):
            t.rows[0].cells[j].text = str(c)
        for _, r in df.iterrows():
            cells = t.add_row().cells
            for j, c in enumerate(df.columns):
                cells[j].text = str(r[c])
        for row in t.rows:
            for c in row.cells:
                for pp in c.paragraphs:
                    for rn in pp.runs:
                        rn.font.size = Pt(8)
        doc.add_paragraph()
    doc.add_page_break(); doc.add_heading("Figures", level=1)
    for i, f in enumerate(FIGS, 1):
        doc.add_picture(str(ROOT / f"figures/{f}.png"), width=Inches(6.5))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_paragraph(f"Figure {i}")
    doc.save(ROOT / "manuscript/Final_Manuscript.docx")
    words = len(re.sub(r"#.*", "", body.split("# Data availability")[0]).split())
    st1 = (ROOT / "manuscript/source/supplementary_text_S1.md").read_text()
    (ROOT / "supplementary/Supplementary_Text_S1_sampling.md").write_text(fill(st1))
    print(f"built: {len(order)} references cited, ~{words} words main text (abstract to discussion)")

if __name__ == "__main__":
    main()

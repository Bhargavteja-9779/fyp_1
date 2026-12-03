#!/usr/bin/env python3
"""Part I.3: every number in Final_Manuscript.docx body must come from results/manuscript_values.json, a generated table,
a citation number, a year/date/section label, or the documented design-constant allowlist."""
import re, sys, json
from pathlib import Path
from docx import Document
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
doc = Document(ROOT / "manuscript/Final_Manuscript.docx")
paras = [p.text for p in doc.paragraphs]
end = next(i for i, t in enumerate(paras) if t.strip() == "References")
text = "\n".join(paras[:end])
text = re.sub(r"\bSections? \d+(\.\d+)?((, | and |–)\d+(\.\d+)?)*", " ", text)
text = re.sub(r"\((\d+(?:[–, ]+\d+)*)\)", " ", text)            # citation numbers
text = re.sub(r"^\s*\d+(\.\d+)?\s", " ", text, flags=re.M)          # section numbers
text = re.sub(r"\b(Table|Figure|Figures|Tables|Section|Sections|S|R|A|U|M|D)\s?\d+(\.\d+)?[A-C]?(\s?[–-]\s?\d+(\.\d+)?[A-C]?)?", " ", text)
text = re.sub(r"\b(19|20)\d{2}\b", " ", text)                      # years
text = re.sub(r"https?://\S+", " ", text)
text = re.sub(r"COVID-19", " ", text)
text = re.sub(r"\b\d+ (December|January)\b", " ", text)
text = re.sub(r"SHA-256|EU/EEA|R1|R2|R3|80% power|log unit", " ", text)
allowed = set()
V = json.load(open(ROOT / "results/manuscript_values.json"))
for v in V.values():
    allowed |= set(re.findall(r"-?\d[\d,]*\.?\d*", str(v)))
for f in list((ROOT / "tables").glob("*.csv")) + list((ROOT / "supplementary").glob("*.csv")):
    allowed |= set(re.findall(r"-?\d[\d,]*\.?\d*", f.read_text()))
for line in (ROOT / "manuscript/number_allowlist.txt").read_text().splitlines():
    if line.strip() and not line.startswith("#"):
        allowed.add(line.split()[0])
text = re.sub(r"(?m)^Word count \(Introduction to Discussion\):.*$", "", text)  # computed by the build from the text itself
nums = re.findall(r"(?<![\w.])-?\d[\d,]*\.?\d*", text)
bad = sorted({n.rstrip(".,") for n in nums if n.rstrip(".,") not in allowed and n.rstrip(".,").lstrip("-") not in allowed})
print(f"numbers checked: {len(nums)}; unmatched: {bad}")
print("check_numbers:", "OK" if not bad else "FAIL")
sys.exit(1 if bad else 0)

#!/usr/bin/env python3
"""External consistency check (post hoc, after review cycle 3): compare archived Atlas values with the country
tables printed in ECDC's report 'Surveillance of antimicrobial resistance in Europe 2018' (data years 2015-2018).

The report PDF is downloaded to data/raw/ (gitignored) and converted with pdftotext -layout. For every country
table (N and %R per year) we match the printed values to the archived 2018 release (the release published with
that report) and, for reference, to the latest release. -> results/report_crosscheck.json
"""
import json, re, subprocess, sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from amrrev.data.vintages import load_tidy, wide_cells
URL = "https://www.ecdc.europa.eu/sites/default/files/documents/surveillance-antimicrobial-resistance-Europe-2018.pdf"
# The PDF is not downloaded by this script: ECDC's site refuses non-browser clients. Save the report from URL by hand
# and pass its path (default data/raw/ecdc_SAR2018.pdf, gitignored).
PDF = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data/raw/ecdc_SAR2018.pdf"
if not PDF.exists() or not PDF.read_bytes()[:4] == b"%PDF":
    sys.exit(f"report PDF not found at {PDF}; download it from {URL}")
txt = subprocess.run(["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True, check=True).stdout
C = {"Austria": "AT", "Belgium": "BE", "Bulgaria": "BG", "Cyprus": "CY", "Czech Republic": "CZ", "Czechia": "CZ", "Germany": "DE", "Denmark": "DK",
     "Estonia": "EE", "Greece": "EL", "Spain": "ES", "Finland": "FI", "France": "FR", "Croatia": "HR", "Hungary": "HU", "Ireland": "IE", "Iceland": "IS",
     "Italy": "IT", "Liechtenstein": "LI", "Lithuania": "LT", "Luxembourg": "LU", "Latvia": "LV", "Malta": "MT", "Netherlands": "NL", "Norway": "NO",
     "Poland": "PL", "Portugal": "PT", "Romania": "RO", "Sweden": "SE", "Slovenia": "SI", "Slovakia": "SK", "United Kingdom": "UK"}
PATH = ["Escherichia coli", "Klebsiella pneumoniae", "Pseudomonas aeruginosa", "Acinetobacter", "Streptococcus pneumoniae",
        "Staphylococcus aureus", "Enterococcus faecalis", "Enterococcus faecium"]
DRUG = [("piperacillin", "PiperacillinTazobactam"), ("combined", "Combined"), ("aminopenicillins", "Aminopenicillins"),
        ("fluoroquinolones", "Fluoroquinolones"), ("third-generation cephalosporins", "Third-generation cephalosporins"),
        ("aminoglycosides", "Aminoglycosides"), ("carbapenems", "Carbapenems"), ("ceftazidime", "Ceftazidime"),
        ("high-level gentamicin", "High-level gentamicin"), ("vancomycin", "Vancomycin"), ("meticillin", "Meticillin (MRSA)"),
        ("macrolides", "Macrolides"), ("penicillin", "Penicillins")]
w = wide_cells(load_tidy())
groups = sorted(w.group.unique())
def to_group(title):
    t = title.lower()
    p = next((x for x in PATH if x.lower() in t), None)
    d = next((g for k, g in DRUG if k in t), None)
    if p is None or d is None:
        return None
    m = [g for g in groups if g.startswith(p) and g.split("|")[1].startswith(d)]
    return m[0] if len(m) == 1 else None
cell = re.compile(r"(\d{1,3}(?: \d{3})*)\s+(\d{1,3}\.\d)\s+\(\s*\d+\s*-\s*\d+\s*\)")
rows, tables = [], []
lines = txt.splitlines()
i = 0
while i < len(lines):
    L = lines[i]
    m = re.match(r"\s*Table (\d+\.\d+)\. (.*)", L)
    if m and "(%R)" in (L + lines[i + 1] + lines[i + 2]).replace("% R", "%R") and "2015 to 2018" in " ".join(lines[i:i + 3]):
        title = " ".join(x.strip() for x in lines[i:i + 3])
        g = to_group(title)
        tables.append(dict(table=m.group(1), group=g))
        j = i + 3
        while j < len(lines) and not re.match(r"\s*(Table \d|Source|\*|Note|Figure)", lines[j]):
            s = lines[j].strip()
            name = next((c for c in C if s.startswith(c)), None)
            if name and g:
                cs = cell.findall(s[len(name):])
                if len(cs) == 4:
                    for yr, (n, pr) in zip(range(2015, 2019), cs):
                        rows.append(dict(country=C[name], group=g, t=yr, n_report=int(n.replace(" ", "")), pct_report=float(pr)))
            j += 1
        i = j
        continue
    i += 1
R = pd.DataFrame(rows).drop_duplicates(["country", "group", "t"])
key = ["country", "group", "t"]
a18 = w[w.v == 2018].set_index(key)[["pct_r", "n_tested"]]
lat = w[w.v == int(w.v.max())].set_index(key)[["pct_r", "n_tested"]]
J = R.set_index(key).join(a18).join(lat, rsuffix="_latest").reset_index()
m = J.dropna(subset=["pct_r", "n_tested"])
m = m.assign(d_pct=(m.pct_r.round(1) - m.pct_report).abs(), d_n=(m.n_tested - m.n_report).abs())
out = dict(source=URL, n_tables=len(tables), tables_mapped=sum(1 for t in tables if t["group"]), n_report_cells=int(len(R)),
           n_matched=int(len(m)), unmatched=int(len(R) - len(m)),
           pct_agree_01=int((m.d_pct <= 0.1 + 1e-9).sum()), n_agree=int((m.d_n == 0).sum()),
           both_agree=int(((m.d_pct <= 0.1 + 1e-9) & (m.d_n == 0)).sum()),
           max_d_pct=float(m.d_pct.max()), groups=sorted(R.group.unique()))
lm = J.dropna(subset=["pct_r_latest"])
out["vs_latest"] = dict(n=int(len(lm)), gt1=int(((lm.pct_r_latest - lm.pct_report).abs() > 1).sum()))
dis = m[(m.d_pct > 0.1 + 1e-9) | (m.d_n > 0)]
same_pct = dis.d_pct <= 0.1 + 1e-9
artefact = same_pct & dis.apply(lambda r: str(int(r.n_tested)).endswith(str(int(r.n_report))) and r.n_tested > r.n_report, axis=1)
small = same_pct & ~artefact & (dis.d_n <= 0.01 * dis.n_report)
out["disagreement_classes"] = dict(text_extraction_artefact=int(artefact.sum()), small_n_same_pct=int(small.sum()),
                                   substantive=int((~artefact & ~small).sum()),
                                   substantive_countries=sorted(dis[~artefact & ~small].country.unique()))
out["disagreements"] = dis[key + ["n_report", "n_tested", "pct_report", "pct_r"]].head(30).to_dict("records")
(ROOT / "results/report_crosscheck.json").write_text(json.dumps(out, indent=1, default=str))
print(json.dumps({k: v for k, v in out.items() if k != "disagreements"}, indent=1)); print(len(dis), "disagreements")

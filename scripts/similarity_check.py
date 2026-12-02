#!/usr/bin/env python3
"""I.2c: 8-word n-gram overlap between the manuscript and abstracts of cited papers (PubMed) -> REVIEW/similarity_report.md."""
import json, re, time, xml.etree.ElementTree as ET
from pathlib import Path
import requests
ROOT = Path(__file__).resolve().parents[1]
EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
N = 8
def get(url, **params):
    for k in range(8):
        r = requests.get(url, params=params, timeout=60)
        if r.status_code == 200 and not r.text.lstrip().startswith('{"error'):
            return r
        time.sleep(2 * (k + 1))
    raise RuntimeError(url)

def grams(t):
    w = re.findall(r"[a-z0-9]+", t.lower()); return {" ".join(w[i:i + N]) for i in range(len(w) - N + 1)}
def main():
    ms = (ROOT / "manuscript/build/manuscript_filled.md").read_text().split("# References")[0]
    G = grams(ms)
    import csv
    ver = {r["key"]: r["doi"] for r in csv.DictReader(open(ROOT / "manuscript/references/verification.csv"))}
    order = json.load(open(ROOT / "manuscript/build/citation_order.json"))
    rows = []
    for k in order:
        doi = ver.get(k, "")
        if not doi:
            rows.append((k, "no DOI", 0, "")); continue
        js = get(EU + "esearch.fcgi", db="pubmed", term=f"{doi}[doi]", retmode="json").json()
        ids = js.get("esearchresult", {}).get("idlist", []); time.sleep(0.6)
        if not ids:
            rows.append((k, "abstract not in PubMed", 0, "")); continue
        x = ET.fromstring(get(EU + "efetch.fcgi", db="pubmed", id=ids[0], retmode="xml").content)
        ab = " ".join("".join(t.itertext()) for t in x.iter("AbstractText")); time.sleep(0.6)
        ov = G & grams(ab)
        rows.append((k, "checked" if ab else "empty abstract", len(ov), "; ".join(sorted(ov))[:200]))
    total = sum(r[2] for r in rows)
    lines = ["# Similarity report", f"Method: shared {N}-word sequences between the manuscript (abstract to discussion) and PubMed abstracts of each cited paper.", "",
             "| reference | status | shared 8-grams | examples |", "|---|---|---|---|"] + [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in rows]
    lines += ["", f"Total shared 8-grams: {total}. Any non-zero row must be rewritten unless it is a standard name or title (e.g. a dataset or network name)."]
    (ROOT / "REVIEW/similarity_report.md").write_text("\n".join(lines) + "\n")
    print("total shared 8-grams:", total); [print(r) for r in rows if r[2]]
if __name__ == "__main__":
    main()

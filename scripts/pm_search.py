#!/usr/bin/env python3
"""PubMed (E-utilities) search logger -> literature/search_log.csv. Usage: pm_search.py "query" [n]"""
import csv, sys, time, datetime as dt, requests, xml.etree.ElementTree as ET
from pathlib import Path
LOG = Path(__file__).resolve().parents[1] / "literature/search_log.csv"
EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def get(url, **params):
    for k in range(6):
        r = requests.get(url, params=params, timeout=60)
        if r.status_code == 200 and not r.text.startswith('{"error'):
            return r
        time.sleep(1.5 * (k + 1))
    r.raise_for_status(); return r

def main():
    q = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    js = get(EU + "esearch.fcgi", db="pubmed", term=q, retmax=n, retmode="json", sort="relevance").json()["esearchresult"]
    ids, total = js.get("idlist", []), int(js.get("count", 0))
    hits = []
    if ids:
        root = ET.fromstring(get(EU + "esummary.fcgi", db="pubmed", id=",".join(ids)).content)
        for ds in root.findall("DocSum"):
            g = {i.get("Name"): (i.text or "") for i in ds.findall("Item")}
            doi = next((i.text for i in ds.iter("Item") if i.get("Name") == "doi"), "") or ""
            hits.append(dict(pmid=ds.findtext("Id"), year=g.get("PubDate", "")[:4], journal=g.get("Source", ""), title=g.get("Title", ""), doi=doi))
    new = not LOG.exists()
    with open(LOG, "a", newline="") as f:
        w = csv.writer(f)
        if new: w.writerow(["date_utc", "source", "query", "hit_count", "rank", "year", "journal", "doi", "pmid", "title", "cited_by"])
        for i, h in enumerate(hits, 1):
            w.writerow([dt.datetime.now(dt.UTC).isoformat(timespec="seconds"), "PubMed (relevance)", q, total, i, h["year"], h["journal"], h["doi"], h["pmid"], h["title"], ""])
    print(f"## {q} -> {total}")
    for i, h in enumerate(hits, 1):
        print(f"{i}. {h['year']} | {h['journal'][:28]} | {h['title'][:130]} | {h['pmid']}")
if __name__ == "__main__":
    main()

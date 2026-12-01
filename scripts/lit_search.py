#!/usr/bin/env python3
"""Log literature searches (Europe PMC REST) with top hits to literature/search_log.csv.
Usage: python scripts/lit_search.py "query" [n_hits]"""
import csv, sys, datetime as dt, requests
from pathlib import Path
LOG = Path(__file__).resolve().parents[1] / "literature/search_log.csv"
def search(q, n=10):
    r = requests.get("https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                     params=dict(query=q, format="json", pageSize=n, resultType="lite"), timeout=60)
    js = r.json(); hits = js.get("resultList", {}).get("result", [])
    return int(js.get("hitCount", 0)), hits
def main():
    q = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    total, hits = search(q, n)
    new = not LOG.exists()
    with open(LOG, "a", newline="") as f:
        w = csv.writer(f)
        if new: w.writerow(["date_utc", "source", "query", "hit_count", "rank", "year", "journal", "doi", "pmid", "title", "cited_by"])
        for i, h in enumerate(hits, 1):
            w.writerow([dt.datetime.now(dt.UTC).isoformat(timespec="seconds"), "EuropePMC (relevance)", q, total, i,
                        h.get("pubYear"), h.get("journalTitle"), h.get("doi", ""), h.get("pmid", ""), h.get("title"), h.get("citedByCount")])
    print(f"## {q} -> {total} hits")
    for i, h in enumerate(hits, 1):
        print(f"{i}. {h.get('pubYear')} | {h.get('journalTitle','')[:30]} | {h.get('title','')[:120]} | cit {h.get('citedByCount')}")
if __name__ == "__main__":
    main()

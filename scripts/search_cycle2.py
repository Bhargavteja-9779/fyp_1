#!/usr/bin/env python3
"""Supplementary literature searches after review cycle 2 (Europe PMC, OpenAlex, Crossref); appends to literature/search_log.csv."""
import csv, datetime as dt, time
from pathlib import Path
import requests
ROOT = Path(__file__).resolve().parents[1]
S = requests.Session(); S.headers["User-Agent"] = "amr-research-literature-search (mailto:none)"
Q = [("EuropePMC (relevance)", '("EARS-Net" OR "antimicrobial resistance surveillance") AND (revision OR revised OR "data revision" OR vintage OR "previous release" OR "consecutive releases")'),
     ("EuropePMC (relevance)", '"Pseudomonas aeruginosa" AND piperacillin AND ("EARS-Net" OR "European Antimicrobial Resistance Surveillance") AND (revision OR recalculat* OR breakpoint*)'),
     ("EuropePMC (relevance)", '("surveillance" OR "estimates") AND ("consecutive releases" OR "across releases" OR "between releases" OR "successive editions") AND (stability OR revision*)'),
     ("EuropePMC (relevance)", '(WUENIC OR "immunization coverage estimates" OR "immunisation coverage estimates") AND (revision* OR revised)'),
     ("OpenAlex (relevance)", "revision of published surveillance estimates between releases"),
     ("OpenAlex (relevance)", "EARS-Net data revision antimicrobial resistance"),
     ("Crossref (relevance)", "stability of estimates across consecutive releases surveillance"),
     ("Crossref (relevance)", "antimicrobial resistance surveillance data revisions between annual reports")]
def run(src, q):
    if src.startswith("EuropePMC"):
        r = S.get("https://www.ebi.ac.uk/europepmc/webservices/rest/search", params=dict(query=q, format="json", pageSize=20), timeout=60).json()
        return int(r.get("hitCount", 0)), [dict(year=x.get("pubYear"), journal=x.get("journalTitle"), doi=x.get("doi"), pmid=x.get("pmid"), title=x.get("title")) for x in r["resultList"]["result"]]
    if src.startswith("OpenAlex"):
        r = S.get("https://api.openalex.org/works", params={"search": q, "per-page": 20}, timeout=60).json()
        return int(r["meta"]["count"]), [dict(year=x.get("publication_year"), journal=((x.get("primary_location") or {}).get("source") or {}).get("display_name"),
                                              doi=(x.get("doi") or "").replace("https://doi.org/", ""), pmid="", title=x.get("title")) for x in r["results"]]
    r = S.get("https://api.crossref.org/works", params={"query.bibliographic": q, "rows": 20}, timeout=60).json()["message"]
    return int(r["total-results"]), [dict(year=(x.get("issued", {}).get("date-parts") or [[None]])[0][0], journal=(x.get("container-title") or [""])[0],
                                          doi=x.get("DOI"), pmid="", title=(x.get("title") or [""])[0]) for x in r["items"]]
rows = []
for src, q in Q:
    n, res = run(src, q); now = dt.datetime.now(dt.UTC).strftime("%Y-%m-%dT%H:%M:%S")
    for i, x in enumerate(res, 1):
        rows.append(dict(date_utc=now, source=src, query=q, hit_count=n, rank=i, cited_by="", **x))
    print(src, n, q[:70]); time.sleep(1)
with open(ROOT / "literature/search_log.csv", "a", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["date_utc", "source", "query", "hit_count", "rank", "year", "journal", "doi", "pmid", "title", "cited_by"])
    w.writerows(rows)

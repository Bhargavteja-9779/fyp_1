#!/usr/bin/env python3
"""Sample received/revised/accepted dates from PubMed history (E-utilities) for candidate journals.
Writes journal_selection/timeline_samples/<slug>.csv and journal_selection/timeline_stats.csv.
Primary estimate restricted to records with abstract >= 150 words (original-research proxy); all-type median kept as sensitivity.
Sampling frame: PubMed 'Journal Article' records (excluding reviews, editorials, letters, comments)
with publication date in the 12 months before the run date. Up to N_SAMPLE most recent records are fetched."""
import csv, re, sys, time, datetime as dt, xml.etree.ElementTree as ET
from pathlib import Path
import requests
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "journal_selection/timeline_samples"
EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
N_SAMPLE = 200
MIN_ABSTRACT_WORDS = 150  # proxy for original research (excludes comments, correspondence, news)
TOOL = dict(tool="amr_research_timeline", )

def slug(s): return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")

def get(url, **params):
    for k in range(5):
        try:
            r = requests.get(url, params={**params, **TOOL}, timeout=60)
            if r.status_code == 200:
                return r
        except requests.RequestException:
            pass
        time.sleep(2 * (k + 1))
    raise RuntimeError(f"failed {url} {params}")

def d(node):
    if node is None: return None
    try:
        return dt.date(int(node.findtext("Year")), int(node.findtext("Month")), int(node.findtext("Day") or 1))
    except (TypeError, ValueError):
        return None

def run(journal, ta, today):
    start = (today - dt.timedelta(days=365)).strftime("%Y/%m/%d")
    end = today.strftime("%Y/%m/%d")
    term = (f'"{ta}"[ta] AND journal article[pt] NOT review[pt] NOT editorial[pt] NOT letter[pt] '
            f'NOT comment[pt] NOT published erratum[pt] AND ("{start}"[dp] : "{end}"[dp])')
    r = get(EU + "esearch.fcgi", db="pubmed", term=term, retmax=N_SAMPLE, retmode="json", sort="pub_date")
    js = r.json()["esearchresult"]
    ids, total = js.get("idlist", []), int(js.get("count", 0))
    rows = []
    for i in range(0, len(ids), 100):
        x = get(EU + "efetch.fcgi", db="pubmed", id=",".join(ids[i:i + 100]), retmode="xml")
        root = ET.fromstring(x.content)
        for art in root.findall("PubmedArticle"):
            pmid = art.findtext("MedlineCitation/PMID")
            doi = next((a.text for a in art.findall("PubmedData/ArticleIdList/ArticleId") if a.get("IdType") == "doi"), "")
            ptypes = ";".join(p.text for p in art.findall("MedlineCitation/Article/PublicationTypeList/PublicationType"))
            hist = {h.get("PubStatus"): d(h) for h in art.findall("PubmedData/History/PubMedPubDate")}
            rec, rev, acc = hist.get("received"), hist.get("revised"), hist.get("accepted")
            abst = " ".join("".join(t.itertext()) for t in art.findall("MedlineCitation/Article/Abstract/AbstractText"))
            nwords = len(abst.split())
            rows.append(dict(pmid=pmid, doi=doi, article_type=ptypes, received=rec or "", revised=rev or "",
                             accepted=acc or "", pubmed_entrez=hist.get("entrez") or "",
                             days_sub_to_acc=(acc - rec).days if rec and acc else "",
                             abstract_words=nwords, research_like=nwords >= MIN_ABSTRACT_WORDS))
        time.sleep(0.4)
    with open(OUT / f"{slug(journal)}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["pmid"])
        w.writeheader(); w.writerows(rows)
    days_all = np.array([r["days_sub_to_acc"] for r in rows if r["days_sub_to_acc"] != "" and r["days_sub_to_acc"] >= 0])
    days = np.array([r["days_sub_to_acc"] for r in rows if r["research_like"] and r["days_sub_to_acc"] != "" and r["days_sub_to_acc"] >= 0])
    acc_pub = np.array([(r["pubmed_entrez"] - r["accepted"]).days for r in rows if r["accepted"] and r["pubmed_entrez"]])
    st = dict(journal=journal, nlm_ta=ta, pubmed_count_12m=total, fetched=len(rows), n_with_dates=len(days),
              median_all_types=float(np.median(days_all)) if len(days_all) else None, n_all_types=len(days_all))
    if len(days):
        st.update(median=float(np.median(days)), q1=float(np.percentile(days, 25)), q3=float(np.percentile(days, 75)),
                  p10=float(np.percentile(days, 10)), p90=float(np.percentile(days, 90)),
                  share_le60=round(float((days <= 60).mean()), 3), share_le90=round(float((days <= 90).mean()), 3))
    if len(acc_pub):
        st["median_acc_to_pubmed"] = float(np.median(acc_pub))
    st["measurable"] = len(days) >= 40
    return st

def main():
    today = dt.date.today()
    OUT.mkdir(parents=True, exist_ok=True)
    cands = list(csv.DictReader(open(ROOT / "journal_selection/candidates.csv")))
    only = set(sys.argv[1:])
    stats = []
    for c in cands:
        if only and c["nlm_ta"] not in only: continue
        st = run(c["journal"], c["nlm_ta"], today)
        st["sampled_utc"] = today.isoformat()
        print(st, flush=True)
        stats.append(st)
    keys = ["journal", "nlm_ta", "pubmed_count_12m", "fetched", "n_with_dates", "n_all_types", "median_all_types", "median", "q1", "q3", "p10", "p90",
            "share_le60", "share_le90", "median_acc_to_pubmed", "measurable", "sampled_utc"]
    with open(ROOT / "journal_selection/timeline_stats.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore"); w.writeheader(); w.writerows(stats)

if __name__ == "__main__":
    main()

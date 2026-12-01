#!/usr/bin/env python3
"""Topic-restricted timeline sample: AMR/antibiotic articles (24 months) in shortlisted journals.
Writes journal_selection/timeline_samples/topic_<slug>.csv and journal_selection/timeline_stats_topic.csv."""
import csv, datetime as dt, time, xml.etree.ElementTree as ET
import numpy as np
from journal_timelines import get, d, slug, EU, OUT, ROOT, MIN_ABSTRACT_WORDS

TOPIC = ('("antimicrobial resistance"[tiab] OR "antibiotic resistance"[tiab] OR "antimicrobial resistant"[tiab] '
         'OR "antibiotic consumption"[tiab] OR "antibiotic use"[tiab] OR "antimicrobial stewardship"[tiab] '
         'OR "antibiotic prescribing"[tiab] OR "drug resistance, bacterial"[mh])')
JOURNALS = ["Front Microbiol", "Front Public Health", "Lancet Infect Dis", "Int J Med Inform",
            "J Hosp Infect", "Int J Infect Dis", "JAC Antimicrob Resist", "J Infect"]

def main():
    today = dt.date.today(); start = (today - dt.timedelta(days=730)).strftime("%Y/%m/%d")
    stats = []
    for ta in JOURNALS:
        term = (f'"{ta}"[ta] AND {TOPIC} AND journal article[pt] NOT review[pt] NOT editorial[pt] NOT letter[pt] '
                f'NOT comment[pt] AND ("{start}"[dp] : "{today:%Y/%m/%d}"[dp])')
        js = get(EU + "esearch.fcgi", db="pubmed", term=term, retmax=150, retmode="json", sort="pub_date").json()["esearchresult"]
        ids = js.get("idlist", []); rows = []
        for i in range(0, len(ids), 100):
            root = ET.fromstring(get(EU + "efetch.fcgi", db="pubmed", id=",".join(ids[i:i+100]), retmode="xml").content)
            for art in root.findall("PubmedArticle"):
                hist = {h.get("PubStatus"): d(h) for h in art.findall("PubmedData/History/PubMedPubDate")}
                rec, acc = hist.get("received"), hist.get("accepted")
                nw = len(" ".join("".join(t.itertext()) for t in art.findall("MedlineCitation/Article/Abstract/AbstractText")).split())
                doi = next((a.text for a in art.findall("PubmedData/ArticleIdList/ArticleId") if a.get("IdType") == "doi"), "")
                rows.append(dict(pmid=art.findtext("MedlineCitation/PMID"), doi=doi,
                                 title=art.findtext("MedlineCitation/Article/ArticleTitle"),
                                 received=rec or "", revised=hist.get("revised") or "", accepted=acc or "",
                                 days_sub_to_acc=(acc - rec).days if rec and acc else "", abstract_words=nw))
            time.sleep(0.4)
        with open(OUT / f"topic_{slug(ta)}.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ["pmid"]); w.writeheader(); w.writerows(rows)
        days = np.array([r["days_sub_to_acc"] for r in rows if r["days_sub_to_acc"] != "" and r["days_sub_to_acc"] >= 0 and r["abstract_words"] >= MIN_ABSTRACT_WORDS])
        st = dict(nlm_ta=ta, amr_articles_24m=int(js.get("count", 0)), n_with_dates=len(days))
        if len(days):
            st.update(median=float(np.median(days)), q1=float(np.percentile(days, 25)), q3=float(np.percentile(days, 75)),
                      share_le60=round(float((days <= 60).mean()), 3), share_le90=round(float((days <= 90).mean()), 3))
        print(st, flush=True); stats.append(st)
    with open(ROOT / "journal_selection/timeline_stats_topic.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["nlm_ta", "amr_articles_24m", "n_with_dates", "median", "q1", "q3", "share_le60", "share_le90"])
        w.writeheader(); w.writerows(stats)

if __name__ == "__main__":
    main()

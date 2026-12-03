#!/usr/bin/env python3
"""Verify every reference against Crossref (DOI) or by HTTP fetch (URL); write verification.csv and formatted list."""
import csv, datetime as dt, json, time
from pathlib import Path
import requests
R = Path(__file__).resolve().parents[1] / "manuscript/references"
S = requests.Session(); S.headers["User-Agent"] = "amr-research-reference-check (mailto:none)"
def vancouver(m):
    au = m.get("author", [])
    fam = lambda s: s.title() if s.isupper() and len(s) > 3 else s  # Crossref sometimes gives family names in capitals
    names = [(f"{fam(a.get('family',''))} {''.join(p[0] for p in a.get('given','').replace('-', ' ').split() if p)}".strip() or a.get("name", "")) for a in au]
    names = [n for n in names if n] or [m.get("publisher", "") or "Anonymous"]
    if not au and m.get("editor"):
        names = [f"{a.get('family','')} {''.join(p[0] for p in a.get('given','').split())}" for a in m["editor"]]
    auth = ", ".join(names[:6]) + (", et al" if len(names) > 6 else "")
    import re; title = re.sub(r"\s+([:;,])", r"\1", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", (m.get("title") or [""])[0]))).strip().rstrip(".")
    import html as _h; jour = _h.unescape((m.get("short-container-title") or m.get("container-title") or [""])[0])
    y = ((m.get("published-print") or m.get("issued", {})).get("date-parts") or [[None]])[0][0]  # print year matches volume
    vol, iss, pg = m.get("volume", ""), m.get("issue", ""), m.get("page", "") or m.get("article-number", "")
    s = f"{auth}. {title}." + (f" {jour.rstrip('.')}." if jour else "") + (f" {y}" if y else "")
    if vol: s += f";{vol}"
    if iss: s += f"({iss})"
    if pg: s += f":{pg}"
    s = s.replace("\u039a", "K")  # Greek capital kappa in some Crossref author names
    return s + f". doi:{m['DOI']}"
def main():
    rows, out = [], {}
    for r in csv.DictReader(open(R / "refs.csv")):
        rec = dict(key=r["key"], doi=r["doi"], url=r["url"], checked_utc=dt.datetime.now(dt.UTC).isoformat(timespec="seconds"))
        if r["doi"]:
            for k in range(6):
                x = S.get(f"https://api.crossref.org/works/{r['doi']}", timeout=60)
                if x.status_code != 429:
                    break
                time.sleep(5 * (k + 1))
            if x.status_code == 200:
                m = x.json()["message"]
                rec.update(status="verified_crossref", title=(m.get("title") or [""])[0], year=(m.get("issued", {}).get("date-parts") or [[None]])[0][0],
                           journal=(m.get("container-title") or [""])[0], first_author=(m.get("author") or [{}])[0].get("family", ""))
                out[r["key"]] = vancouver(m)
            else:
                rec.update(status=f"FAILED_crossref_{x.status_code}")
            time.sleep(1.0)
        else:
            for k in range(6):
                x = S.get(r["url"], timeout=60, allow_redirects=True)
                if x.status_code != 429:
                    break
                time.sleep(10 * (k + 1))
            rec.update(status="verified_url_200" if x.status_code == 200 else f"FAILED_url_{x.status_code}", title=r["note"])
            out[r["key"]] = f"{r['note']}. Available from: {r['url']}"
        rows.append(rec); print(rec["key"], rec["status"], str(rec.get("title", ""))[:70])
    with open(R / "verification.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["key", "doi", "url", "status", "title", "year", "journal", "first_author", "checked_utc"])
        w.writeheader(); w.writerows(rows)
    (R / "formatted.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Download EARS-Net country-year indicators for the current and every archived annual release
from the ECDC Surveillance Atlas REST API, and write a tidy long table.

Output (not committed; regenerate with this script):
  data/raw/atlas_<datasetId>_<code>.json.gz      raw API responses per release
  data/interim/earsnet_vintages.csv.gz           tidy: release, dataset_id, population, measure_code, country, year, value, n
Committed: data/checksums.sha256, data/releases.csv (release catalogue)
Source: ECDC Surveillance Atlas of Infectious Diseases (https://atlas.ecdc.europa.eu). ECDC data may be reused with
acknowledgement of the source (ECDC copyright/legal notice)."""
import csv, gzip, hashlib, json, re, sys, time
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parents[1]
B = "https://atlas.ecdc.europa.eu/public/AtlasService/rest/"
RAW, INT = ROOT / "data/raw", ROOT / "data/interim"
S = requests.Session(); S.headers["User-Agent"] = "amr-research-data-fetch"

def call(method, params=None, post=None):
    for k in range(6):
        try:
            r = (S.post(B + "post/" + method, json=post, timeout=120) if post is not None
                 else S.get(B + method, params=params, timeout=120))
            if r.status_code == 200:
                return r.json()
        except (requests.RequestException, ValueError):
            pass
        time.sleep(3 * (k + 1))
    raise RuntimeError(f"atlas call failed: {method} {params}")

def releases():
    ds = call("GetDatasets")["Datasets"]
    out = [d for d in ds if re.fullmatch(r"(CURRENT|\d{4})\.AMR\.YEARLY(\..+)?", d["Code"])]
    return sorted(out, key=lambda d: d["Code"])

def fetch_release(d):
    pops = call("GetPopulationsForHealthTopicAndDataset", dict(datasetId=d["Id"], healthtopicId=4))["Populations"]
    measures = []
    for p in pops:
        js = call("GetIndicatorMeasuresForHealthTopicDatasetAndPopulation",
                  dict(datasetId=d["Id"], healthtopicId=4, measurePopulation=p["Label"]))
        for m in js.get("Measures", []):
            measures.append(dict(id=m["Id"], code=m["Code"], label=m["Label"].strip(), unit=m["Unit"], population=p["Label"]))
    results = []
    for i in range(0, len(measures), 20):
        ids = ",".join(str(m["id"]) for m in measures[i:i + 20])
        js = call("GetMeasureResultsForTimePeriodAndGeoLevel",
                  post=dict(measureIds=ids, timeCodes="", startTimeCode="1998", endTimeCodeExcl="2030", geoLevel="2"))
        results += js["GetMeasureResultsForTimePeriodAndGeoLevelResult"]["MeasureResults"]
    return dict(dataset=d, measures=measures, results=results)

def main():
    RAW.mkdir(parents=True, exist_ok=True); INT.mkdir(parents=True, exist_ok=True)
    rels = releases()
    with open(ROOT / "data/releases.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["dataset_id", "code"]); [w.writerow([d["Id"], d["Code"]]) for d in rels]
    only = set(sys.argv[1:])
    for d in rels:
        fn = RAW / f"atlas_{d['Id']}_{d['Code']}.json.gz"
        if (only and d["Code"] not in only) or fn.exists():
            continue
        blob = fetch_release(d)
        with gzip.open(fn, "wt") as f:
            json.dump(blob, f)
        print(d["Code"], len(blob["measures"]), "measures", len(blob["results"]), "rows", flush=True)
    # tidy table
    with gzip.open(INT / "earsnet_vintages.csv.gz", "wt", newline="") as f:
        w = csv.writer(f)
        w.writerow(["release", "dataset_id", "population", "measure_code", "measure_label", "unit", "country", "year", "value", "n"])
        for fn in sorted(RAW.glob("atlas_*.json.gz")):
            blob = json.load(gzip.open(fn, "rt")); d = blob["dataset"]
            meta = {m["id"]: m for m in blob["measures"]}
            for r in blob["results"]:
                m = meta.get(r["MeasureId"])
                if m is None:
                    continue
                w.writerow([d["Code"], d["Id"], m["population"], m["code"], m["label"], m["unit"],
                            r["GeoCountry"], r["TimeCode"], r["YValue"], r["N"]])
    write_content_checksum()

def write_content_checksum(write=True):
    """Checksum of the data CONTENT (sorted tidy rows), stable across downloads; gzip byte checksums are not,
    because gzip stores a timestamp. Verify with: python scripts/get_data.py --verify"""
    import pandas as pd
    t = pd.read_csv(INT / "earsnet_vintages.csv.gz", dtype=str, keep_default_na=False)
    t = t.sort_values(list(t.columns)).reset_index(drop=True)
    h = hashlib.sha256(t.to_csv(index=False).encode()).hexdigest()
    if write:
        (ROOT / "data/checksums.sha256").write_text(f"{h}  data/interim/earsnet_vintages.csv.gz (content: sorted rows, all columns as text)\n")
    return h

if __name__ == "__main__":
    if "--verify" in sys.argv:
        old = (ROOT / "data/checksums.sha256").read_text().split()[0]
        new = write_content_checksum(write=False)  # verification never overwrites the committed checksum
        print("content checksum", "MATCHES" if old == new else f"DIFFERS (committed {old[:12]}, now {new[:12]})")
        sys.exit(0 if old == new else 1)
    main()

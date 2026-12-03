#!/usr/bin/env python3
"""Amendment v2 / U2: download ECDC FWD-AMR (human Salmonella, Campylobacter) archived annual releases from the
ECDC Surveillance Atlas. Populations restricted to '<organism>|All|<antimicrobial>'; measures %R and tested count.
Output: data/raw/fwd_<id>_<code>.json.gz (gitignored), data/interim/fwd_vintages.csv.gz, data/checksums_fwd.sha256"""
import csv, gzip, hashlib, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from get_data import call, RAW, INT, ROOT

TOPICS = {46: "SALM", 9: "CAMP"}
ORGS = ("Non-typhoidal Salmonella spp.|All|", "C. jejuni|All|", "C. coli|All|")

def main():
    RAW.mkdir(parents=True, exist_ok=True); INT.mkdir(parents=True, exist_ok=True)
    ds = [d for d in call("GetDatasets")["Datasets"] if re.fullmatch(r"(\d{4}|CURRENT)\.FWD\.AMR\.YEARLY(\..+)?", d["Code"])]
    for d in sorted(ds, key=lambda x: x["Code"]):
        fn = RAW / f"fwd_{d['Id']}_{d['Code']}.json.gz"
        if fn.exists():
            continue
        measures, results = [], []
        for tid in TOPICS:
            for p in call("GetPopulationsForHealthTopicAndDataset", dict(datasetId=d["Id"], healthtopicId=tid))["Populations"]:
                if not p["Label"].startswith(ORGS):
                    continue
                js = call("GetIndicatorMeasuresForHealthTopicDatasetAndPopulation",
                          dict(datasetId=d["Id"], healthtopicId=tid, measurePopulation=p["Label"]))
                for m in js.get("Measures", []):
                    if m["Code"].endswith((".RESIST.PROPORTION", ".TESTED.COUNT")):
                        measures.append(dict(id=m["Id"], code=m["Code"], label=m["Label"].strip(), population=p["Label"]))
        for i in range(0, len(measures), 20):
            ids = ",".join(str(m["id"]) for m in measures[i:i + 20])
            results += call("GetMeasureResultsForTimePeriodAndGeoLevel", post=dict(
                measureIds=ids, timeCodes="", startTimeCode="1998", endTimeCodeExcl="2030", geoLevel="2"))[
                "GetMeasureResultsForTimePeriodAndGeoLevelResult"]["MeasureResults"]
        with gzip.open(fn, "wt") as f:
            json.dump(dict(dataset=d, measures=measures, results=results), f)
        print(d["Code"], len(measures), len(results), flush=True)
    with gzip.open(INT / "fwd_vintages.csv.gz", "wt", newline="") as f:
        w = csv.writer(f); w.writerow(["release", "population", "kind", "country", "year", "value"])
        for fn in sorted(RAW.glob("fwd_*.json.gz")):
            b = json.load(gzip.open(fn, "rt")); meta = {m["id"]: m for m in b["measures"]}
            for r in b["results"]:
                m = meta.get(r["MeasureId"])
                if m and r["GeoCountry"]:
                    w.writerow([b["dataset"]["Code"], m["population"], "pct_r" if m["code"].endswith("PROPORTION") else "n_tested",
                                r["GeoCountry"], r["TimeCode"], r["YValue"]])
    import pandas as pd
    t = pd.read_csv(INT / "fwd_vintages.csv.gz", dtype=str, keep_default_na=False)
    t = t.sort_values(list(t.columns)).reset_index(drop=True)
    h = hashlib.sha256(t.to_csv(index=False).encode()).hexdigest()
    (ROOT / "data/checksums_fwd.sha256").write_text(f"{h}  data/interim/fwd_vintages.csv.gz (content: sorted rows, all columns as text)\n")

def content_hash():
    import pandas as pd
    t = pd.read_csv(INT / "fwd_vintages.csv.gz", dtype=str, keep_default_na=False)
    t = t.sort_values(list(t.columns)).reset_index(drop=True)
    return hashlib.sha256(t.to_csv(index=False).encode()).hexdigest()

if __name__ == "__main__":
    if "--verify" in sys.argv:
        old = (ROOT / "data/checksums_fwd.sha256").read_text().split()[0]; new = content_hash()
        print("content checksum", "MATCHES" if old == new else f"DIFFERS (committed {old[:12]}, now {new[:12]})")
        sys.exit(0 if old == new else 1)
    main()

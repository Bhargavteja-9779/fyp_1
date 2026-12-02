"""Build the analysis table of EARS-Net %R by release (vintage)."""
from __future__ import annotations
import re
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
TIDY = ROOT / "data/interim/earsnet_vintages.csv.gz"
# Pre-registered release of record per year: last version (PREREGISTRATION §3); S1 uses first version.
EXCLUDE = {"CURRENT.AMR.YEARLY"}

def release_year(code: str) -> int:
    return int(code.split(".")[0])

def choose_releases(codes, which: str = "last") -> dict[int, str]:
    by_year: dict[int, list[str]] = {}
    for c in sorted(set(codes) - EXCLUDE):
        by_year.setdefault(release_year(c), []).append(c)
    def order(c):  # base code < V1 < V2 ...; case-insensitive suffix
        m = re.search(r"\.(v|V)(\d+)$", c)
        return int(m.group(2)) if m else 0
    return {y: (max(cs, key=order) if which == "last" else min(cs, key=order)) for y, cs in by_year.items()}

REGION = {**{c: "North" for c in ["DK", "EE", "FI", "IS", "IE", "LV", "LT", "NO", "SE", "UK"]},
          **{c: "West" for c in ["AT", "BE", "FR", "DE", "LI", "LU", "NL"]},
          **{c: "South" for c in ["CY", "EL", "HR", "IT", "MT", "PT", "SI", "ES"]},
          **{c: "East" for c in ["BG", "CZ", "HU", "PL", "RO", "SK"]}}  # UN geoscheme (Northern/Western/Southern/Eastern Europe)
HEADLINE = ["Escherichia coli|Third-generation cephalosporins", "Escherichia coli|Fluoroquinolones",
            "Klebsiella pneumoniae|Third-generation cephalosporins", "Klebsiella pneumoniae|Carbapenems",
            "Pseudomonas aeruginosa|Carbapenems", "Acinetobacter spp.|Carbapenems",
            "Staphylococcus aureus|Meticillin (MRSA)", "Enterococcus faecium|Vancomycin"]

def load_tidy(path: Path = TIDY) -> pd.DataFrame:
    d = pd.read_csv(path, dtype={"country": str}, keep_default_na=False, na_values={"value": ["", "NaN", "nan"]})
    d = d[d["country"].str.len() == 2].copy()  # drop rows without a country code (7 rows)
    d["value"] = pd.to_numeric(d["value"], errors="coerce"); d["n"] = pd.to_numeric(d["n"], errors="coerce")
    return d

def wide_cells(tidy: pd.DataFrame, which: str = "last") -> pd.DataFrame:
    """One row per (release_year, country, group, data year) with R count, tested n, %R."""
    rel = choose_releases(tidy["release"].unique(), which)
    inv = {c: y for y, c in rel.items()}
    t = tidy[tidy["release"].isin(inv)].copy()
    t = t[~t["population"].str.endswith("|Data quality")]
    t["v"] = t["release"].map(inv)
    suffix = t["measure_code"].str.extract(r"\.((?:R|IR|I|S)\.(?:PROPORTION|COUNT)|COUNT)$")[0]
    # total tested isolates: code '<PATH>.<DRUG>.COUNT' (no S/I/R) ; resistant: '.R.COUNT'; %R: '.R.PROPORTION'
    t["kind"] = np.select([t["measure_code"].str.endswith(".R.PROPORTION"), t["measure_code"].str.endswith(".R.COUNT"),
                           t["measure_code"].str.endswith(".IR.PROPORTION"), t["measure_code"].str.endswith(".I.COUNT"),
                           t["measure_code"].str.endswith(".S.COUNT"), suffix.eq("COUNT")],
                          ["pct_r", "n_r", "pct_ir", "n_i", "n_s", "n_tested"], default="other")
    t = t[t["kind"] != "other"]
    w = t.pivot_table(index=["v", "country", "population", "year"], columns="kind", values="value", aggfunc="first").reset_index()
    w.columns.name = None
    for k in ["pct_r", "n_r", "n_tested", "pct_ir", "n_i", "n_s"]:
        if k not in w:
            w[k] = np.nan
    w = w.rename(columns={"population": "group", "year": "t"})
    w["pathogen"] = w["group"].str.split("|").str[0]
    return w

def revision_table(w: pd.DataFrame, latest: int | None = None, base_release: int | None = None) -> pd.DataFrame:
    """Join first-release (v == t), second-release (v == t+1) and latest-release values per cell.
    base_release: if given, the 'first' value is taken from that release for all data years < base_release (S2)."""
    latest = latest or int(w["v"].max())
    key = ["country", "group", "t"]
    if base_release is None:
        first = w[w["v"] == w["t"]].set_index(key)
        second = w[w["v"] == w["t"] + 1].set_index(key)
    else:
        first = w[(w["v"] == base_release) & (w["t"] < base_release)].set_index(key)
        second = w[(w["v"] == base_release + 1) & (w["t"] < base_release)].set_index(key)
    last = w[w["v"] == latest].set_index(key)
    cols = ["pct_r", "n_tested", "n_r"]
    out = first[cols + ["pathogen"]].add_suffix("_first").join(second[cols].add_suffix("_second"), how="left") \
        .join(last[cols].add_suffix("_latest"), how="left").reset_index()
    out = out.rename(columns={"pathogen_first": "pathogen"})
    out["latest_v"] = latest
    out["delta"] = out["pct_r_latest"] - out["pct_r_first"]
    out["delta_1y"] = out["pct_r_second"] - out["pct_r_first"]
    out["rel_n"] = (out["n_tested_latest"] - out["n_tested_first"]) / out["n_tested_first"]
    out["years_since_first"] = latest - out["t"]
    return out

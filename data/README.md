# Data
No raw data are committed. Regenerate with `python scripts/get_data.py` (≈10 min, ~10 MB compressed).
- `data/raw/atlas_<id>_<code>.json.gz` — raw ECDC Surveillance Atlas API responses per EARS-Net release (gitignored)
- `data/interim/earsnet_vintages.csv.gz` — tidy long table (gitignored)
- `data/releases.csv` — catalogue of releases (committed)
- `data/checksums.sha256` — SHA-256 of raw files at download time (committed). The API serves the live archive; if ECDC re-publishes a release, checksums will differ and must be logged.
See `DATASETS.md` for provenance, licence and known biases.

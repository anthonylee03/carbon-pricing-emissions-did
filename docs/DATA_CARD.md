# Data access and reconstruction

Raw and processed datasets are excluded from this repository. The download script retrieves the sources and the panel builder reconstructs the analysis data locally.

Rebuild order (00 → 01) — `src/00_download_data.py` → `src/01_build_panel.py`. If downloads fail, restore the files listed in [the manifest](../data/raw_manifest.json) to `data/raw/`, verify their SHA-256 hashes and resume at 01.

See the [full data card](../data/DATA_CARD.md) for source URLs, licenses, checksums and definitions.

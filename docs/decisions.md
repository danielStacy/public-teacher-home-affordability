# Decisions

Architectural decisions, newest first. Each records the decision, why it was made and its trade-offs.

## 2026-12-15: One folder per source in `data/raw/`

**Decision:** Raw files go in `data/raw/<publisher>-<dataset>/` under their original names. The one exception is the teacher pay rates table extracted from the schools agreements, which sits beside its source PDFs with a README describing the extraction. Code writes Parquet to `data/processed/`, which is not committed. There is no `interim/` folder. The layout is described in `data/README.md`.

**Why:** A flat `data/raw/` mixed four publishers, generic file names (`source.txt`) and committed and ignored files. Source folders make each file's origin obvious and let `.gitignore` work by folder. Processed files are rebuilt from raw data, so committing them risks copies that are out of date with the code.

**Trade-offs:** Paths are longer, and moving the files meant updating the notebook and docs once. Keeping the pay rates in `raw/` puts them next to their source, but it means `raw/` is not purely downloaded files. Anyone who wants the processed data has to run the code. Files for the site go in `outputs/` instead.

## 2026-12-15: Large and unlicensed raw files are not committed

**Decision:** Files over 5 MB (the ABS allocation files) and files without an open licence (the schools agreement PDFs) stay out of the repository. `docs/data-sources.md` gives each one's URL, and `data/SHA256SUMS` its checksum. Only the needed CSVs and metadata from the Census DataPack are committed, unchanged. Teacher pay rates are extracted into `data/raw/vic-schools-agreements/teacher-pay-rates.csv`, which cites the agreement and clause for each rate.

**Why:** Large files bloat the repository's history permanently. The agreements show Crown copyright with no reuse terms stated, but the pay rates in them are facts.

**Trade-offs:** Rerunning the full analysis means downloading some files first. The pay CSV was copied from the PDFs, so it was checked against each agreement's stated pay rises.

## 2026-12-14: Melbourne only

**Decision:** Use Victorian data for Melbourne only. Do not add Sydney, Perth or Brisbane.

**Why:** None of them has free, openly licensed suburb sale prices like Victoria's. See `docs/other-cities-data.md`.

**Trade-offs:** No comparison between cities.

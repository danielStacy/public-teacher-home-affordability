# Data

Where each file came from and its licence are in [`docs/data-sources.md`](../docs/data-sources.md). Checksums for every raw file are in [`SHA256SUMS`](SHA256SUMS).

| Folder | Contents | Committed |
| --- | --- | --- |
| `raw/<publisher>-<dataset>/` | Files exactly as downloaded, with their original names. Never edited. One exception: `teacher-pay-rates.csv`, extracted from the schools agreements (see that folder's README) | Yes, except reference PDFs and files over 5 MB |
| `processed/` | Parquet files written by the code in `src/` | No. Rebuilt from `raw/` |

## Raw data folders

| Folder | Source |
| --- | --- |
| `vgv-property-sales/` | Valuer-General Victoria, suburb median sale prices |
| `abs-census-2021/` | ABS Census 2021, suburb medians (table G02) and metadata |
| `abs-asgs-2021/` | ABS allocation files linking suburbs to Greater Melbourne (not committed) |
| `vic-schools-agreements/` | Victorian Government Schools Agreements 2017, 2022 and 2026 (not committed), and the teacher pay rates extracted from them (committed) |

To get a file that isn't committed, download it from the URL in `docs/data-sources.md` and save it in its folder.

## Checking the files

`SHA256SUMS` lists a SHA-256 checksum for every raw data file, committed or not. To confirm your copies match, run this from the repository root:

```
sha256sum -c --ignore-missing data/SHA256SUMS
```

`--ignore-missing` skips files you haven't downloaded. After adding or replacing a raw file, regenerate the list:

```
find data/raw -type f ! -name README.md -print0 | sort -z | xargs -0 sha256sum > data/SHA256SUMS
```

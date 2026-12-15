# Data

Where each file came from, its licence and its checksum are in [`docs/data-sources.md`](../docs/data-sources.md).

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

To get a file that isn't committed, download it from the URL in `docs/data-sources.md`, save it in its folder, and check it with `sha256sum`.

# Data

Where each file came from and its licence are in [`docs/data-sources.md`](../docs/data-sources.md). Checksums for every raw file are in [`SHA256SUMS`](SHA256SUMS).

| Folder | Contents | Committed |
| --- | --- | --- |
| `raw/<publisher>-<dataset>/` | Files exactly as downloaded, with their original names. Never edited. Exceptions: `teacher-pay-rates.csv` and the files in `ato-tax-rates/`, `education-student-contributions/` and `aph-higher-education-chronology/`, and two files in `sro-land-transfer-duty/`, extracted because no data file is published (see each folder's README) | Yes, except reference PDFs and files over 5 MB |
| `processed/` | Parquet files written by the code in `src/` (see below) | No. Rebuilt from `raw/` |

## Raw data folders

| Folder | Source |
| --- | --- |
| `abs-census-2021/` | ABS Census 2021, suburb medians (table G02), household income by household type (G33) and metadata |
| `abs-asgs-2021/` | ABS allocation files linking suburbs to Greater Melbourne (not committed) |
| `abs-consumer-price-index/` | ABS quarterly CPI, all groups, by capital city (Melbourne used) |
| `abs-wage-price-index/` | ABS Wage Price Index by state, all sectors and public sector (Victoria used) |
| `aph-higher-education-chronology/` | Parliamentary Library HELP chronology (not committed) and the HELP thresholds for 2010–11 to 2019–20 extracted from it |
| `ato-tax-rates/` | ATO income tax, HELP repayment, tax offset and Medicare levy rates, 2020–21 to 2026–27 (extracted from web pages) |
| `education-student-contributions/` | Maximum yearly student contribution for an education degree, 2010–2027 (extracted from department documents and the Parliamentary Library chronology) |
| `homes-vic-rental-report/` | Homes Victoria Rental Report, moving annual median rents by suburb group and number of bedrooms |
| `rba-interest-rates/` | RBA cash rate target changes (A2) and average housing loan rates (F6) |
| `sro-land-transfer-duty/` | State Revenue Office land transfer (stamp) duty rates, and the rate schedules and concessions extracted from them |
| `vgv-property-sales/` | Valuer-General Victoria, suburb median sale prices |
| `vic-legislation-duties-act/` | Duties Act 2000 (not committed), used to check the duty rates |
| `vic-schools-agreements/` | Victorian Government Schools Agreements 2013, 2017, 2022 and 2026 (not committed), and the teacher pay rates extracted from them (committed) |

To get a file that isn't committed, download it from the URL in `docs/data-sources.md` and save it in its folder.

## Processed tables

Build them from the repository root with `uv run python -m affordability.build` (about two minutes). Every row is kept, with flags; the analysis decides what to filter.

| File | One row per | Contents |
| --- | --- | --- |
| `sales.parquet` | locality, property type (house or unit) and year, 2015–2026 | Median price and flags: `low_sales` (fewer than 10 sales), `carried_forward` (no sales; an earlier median repeated), `preliminary` (2026) |
| `suburbs.parquet` | Valuer-General locality | Matching Census suburb code and name, how it was matched (or why not), and whether it is in Greater Melbourne. See `docs/suburb-matching.md` |
| `census_suburbs.parquet` | Victorian Census suburb | G02 medians (0 recorded as missing), household counts, share of area in Greater Melbourne |
| `census_household_income.parquet` | Census suburb, household type and weekly income range | Number of households (G33) |
| `suburb_lgas.parquet` | Victorian Census suburb | The local government area holding most of its area |
| `rental_groups.parquet` | suburb name in a Melbourne Rental Report group | The group, its region and the matching Census suburb. See `src/affordability/rents.py` |
| `rents_suburb_groups.parquet` | Rental Report suburb group or town, quarter and dwelling | Moving annual median rent and leases, for the three modelled dwellings |
| `rents_lgas.parquet` | LGA or region, quarter and dwelling | Quarterly median rent and leases, for the three modelled dwellings |

## Checking the files

`SHA256SUMS` lists a SHA-256 checksum for every raw data file, committed or not. To confirm your copies match, run this from the repository root:

```
sha256sum -c --ignore-missing data/SHA256SUMS
```

`--ignore-missing` skips files you haven't downloaded. After adding or replacing a raw file, regenerate the list:

```
find data/raw -type f ! -name README.md -print0 | sort -z | xargs -0 sha256sum > data/SHA256SUMS
```

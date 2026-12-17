# Public School Teacher Home Affordability

Temporary readme file for a data analysis project on home affordability for public school teachers in Melbourne, Australia.

## Running the analysis

Requires [uv](https://docs.astral.sh/uv/). From the repository root:

```
uv sync                                   # create the environment
uv run python -m affordability.build      # build data/processed/ (about a minute)
uv run pytest                             # run the tests
```

The build needs two ABS files that are too large to commit. `data/README.md` explains how to download them.

## Dataset

State of Victoria (Department of Transport and Planning) 2026, Victorian Property Sales Report: median house by suburb time series, 2015–2025 [dataset], Valuer-General Victoria, retrieved 3 December 2026, https://www.land.vic.gov.au/valuations/resources-and-reports/property-sales-statistics. Licensed under CC BY 4.0.

Australian Bureau of Statistics, 2021 Census General Community Profile DataPack: Suburbs and Localities, Victoria [dataset], retrieved 15 December 2026, https://www.abs.gov.au/census/find-census-data/datapacks. Licensed under CC BY 4.0. Based on ABS data; ABS data used with permission from the Australian Bureau of Statistics.

All sources and licences are listed in [`docs/data-sources.md`](docs/data-sources.md), and checksums in [`data/SHA256SUMS`](data/SHA256SUMS). The layout of the data folder is described in [`data/README.md`](data/README.md).

# Data sources

Every file in `data/raw/` is stored exactly as downloaded. The SHA-256 checksums below let anyone confirm that. To check them, run `sha256sum data/raw/*` from the repository root.

## Valuer-General Victoria, Property Sales Statistics

- **Publisher:** Valuer-General Victoria, Department of Transport and Planning
- **Source:** https://www.land.vic.gov.au/valuations/resources-and-reports/property-sales-statistics
- **Licence record:** https://discover.data.vic.gov.au/dataset/victorian-property-sales-report-median-house-by-suburb-time-series
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0), as shown on 2026-12-03
- **Retrieved:** 2026-12-03

**Attribution:** Contains data from Valuer-General Victoria, © State of Victoria (Department of Transport and Planning), licensed under CC BY 4.0. Data has been cleaned, combined and analysed by Daniel Stacy.

### Data files (committed)

| File | Contents | SHA-256 |
| --- | --- | --- |
| `houses-by-suburb-2015-2025.xlsx` | Median house price by suburb, 2015–2025 | `b6220620f5ac4a586625d0d2adfbab4e82925531b34abfbefb67f926986e6249` |
| `units-by-suburb-2015-2025.xlsx` | Median unit price by suburb, 2015–2025 | `94bfff96f5845d3a811d0ac03fe638dae4c170a347d4b365b3652cc287b576ee` |
| `land-by-suburb-2015-2025.xlsx` | Median vacant land price by suburb, 2015–2025 | `0dccc5e1543812d239971ccc4d270a2e9d4ab9f1ae0ca0316e16055987273136` |
| `year-summary-2025.xlsx` | Yearly summary, 2025 | `630b2e44cff589b076454d8d2068caf73fe5eda35b5076209c5f5551df92bb08` |
| `median-house-march-quarter-2026.xls` | Median house price by suburb, March quarter 2026 (preliminary) | `d7a1b9eb944dd1f484e9194792bba217a6467cb5e1113eeb7d90d4390d433d10` |
| `median-unit-march-quarter-2026.xls` | Median unit price by suburb, March quarter 2026 (preliminary) | `447918f1f830a18a8278aea4d65a002fedfc7f15397715c2808d2dc877855b72` |
| `median-land-march-quarter-2026.xls` | Median vacant land price by suburb, March quarter 2026 (preliminary) | `73808de65ea4d173cb6ffde6013f323dfd925e5b8d2b00ff0172984952b85098` |
| `yearly-summary-march-quarter-2026.xls` | Yearly summary to March quarter 2026 (preliminary) | `1cd022408430e02e8fdd2c3e82c52d91b0f52aa7fc0bce591c3fb4042a30eb56` |
| `source.txt` | Download notes: URL, retrieval date, licence | `14dc0a5d00fc282db225fe80afaffc3478bcc149aae9df6f3d38a64068b46655` |

### Reference documents (not committed)

These PDFs are guides rather than data, so they are kept out of the repository. Download them from the source page above.

| File | SHA-256 |
| --- | --- |
| `a-guide-to-property-values-2025.pdf` | `fa4b7d9ea4f2dc77946232e72bf4c2674c61f67fbf4413c7121bc4be94670070` |
| `vpsr-mar-quarter-2026-data-released-sept-2026.pdf` | `0888e3987140595a8cc86adb91ea278cd47606733ef6d998530f02544780e26e` |

## Still to source

Add each one here with its URL, retrieval date, licence and checksums once downloaded.

- ABS Census 2021: G02 medians by Suburbs and Localities (SAL)
- Victorian government school teacher pay scales (enterprise agreement)
- ABS Wage Price Index
- ABS Consumer Price Index
- RBA interest rates
- Income tax and HECS rates
- ABS Lending Indicators (plausibility check only)

# Data sources

Each source has its own folder in `data/raw/` (see [`data/README.md`](../data/README.md)). Every file there is stored exactly as downloaded, under its original name. The one exception is `vic-schools-agreements/teacher-pay-rates.csv`, which was extracted from the agreements (see below). Checksums for every raw file are in [`data/SHA256SUMS`](../data/SHA256SUMS) (see `data/README.md` for how to check them).

## Valuer-General Victoria, Property Sales Statistics

- **Publisher:** Valuer-General Victoria, Department of Transport and Planning
- **Source:** https://www.land.vic.gov.au/valuations/resources-and-reports/property-sales-statistics
- **Licence record:** https://discover.data.vic.gov.au/dataset/victorian-property-sales-report-median-house-by-suburb-time-series
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0), as shown on 2026-12-03
- **Retrieved:** 2026-12-03
- **Folder:** `data/raw/vgv-property-sales/`

**Attribution:** Contains data from Valuer-General Victoria, © State of Victoria (Department of Transport and Planning), licensed under CC BY 4.0. Data has been cleaned, combined and analysed by Daniel Stacy.

### Data files (committed)

| File | Contents |
| --- | --- |
| `houses-by-suburb-2015-2025.xlsx` | Median house price by suburb, 2015–2025 |
| `units-by-suburb-2015-2025.xlsx` | Median unit price by suburb, 2015–2025 |
| `land-by-suburb-2015-2025.xlsx` | Median vacant land price by suburb, 2015–2025 |
| `year-summary-2025.xlsx` | Yearly summary, 2025 |
| `median-house-march-quarter-2026.xls` | Median house price by suburb, March quarter 2026 (preliminary) |
| `median-unit-march-quarter-2026.xls` | Median unit price by suburb, March quarter 2026 (preliminary) |
| `median-land-march-quarter-2026.xls` | Median vacant land price by suburb, March quarter 2026 (preliminary) |
| `yearly-summary-march-quarter-2026.xls` | Yearly summary to March quarter 2026 (preliminary) |

### Reference documents (not committed)

These PDFs are guides rather than data, so they are kept out of the repository. Download them from the source page above into the same folder.

- `a-guide-to-property-values-2025.pdf`
- `vpsr-mar-quarter-2026-data-released-sept-2026.pdf`

## ABS Census 2021, General Community Profile

- **Publisher:** Australian Bureau of Statistics
- **Source:** [2021 General Community Profile DataPack, Suburbs and Localities, Victoria](https://www.abs.gov.au/census/find-census-data/datapacks/download/2021_GCP_SAL_for_VIC_short-header.zip) (zip, 23 MB)
- **Licence:** CC BY 4.0, as stated in the DataPack's licensing readme on 2026-12-15
- **Retrieved:** 2026-12-15
- **Folder:** `data/raw/abs-census-2021/`

**Attribution:** Based on Australian Bureau of Statistics data. ABS data used with permission from the Australian Bureau of Statistics. (The readme asks for both statements, plus the title, publication date and access date.)

The zip is not committed. Only the files below were extracted from it, unchanged.

| File | Contents |
| --- | --- |
| `2021Census_G02_VIC_SAL.csv` | Table G02, selected medians and averages by suburb |
| `2021Census_G33_VIC_SAL.csv` | Table G33, households by weekly household income range and household type (family, non-family) by suburb. Extracted from the same zip on 2026-12-15 |
| `2021Census_geog_desc_1st_2nd_3rd_release.xlsx` | Geography codes and names, including suburb names |
| `Metadata_2021_GCP_DataPack_R1_R2.xlsx` | Table and column definitions |
| `CreativeCommons_Licensing_readme.txt` | ABS licence and attribution terms |

In G02, a value of 0 means no data (for example, suburbs with too few people), not $0.

## ABS ASGS Edition 3 allocation files

- **Publisher:** Australian Bureau of Statistics
- **Source:** [Allocation files](https://www.abs.gov.au/statistics/standards/australian-statistical-geography-standard-asgs/edition-3-july-2021-june-2026/access-and-downloads/allocation-files)
- **Licence:** CC BY 4.0 ([ABS copyright](https://www.abs.gov.au/website-privacy-copyright-and-disclaimer)), as shown on 2026-12-15
- **Retrieved:** 2026-12-15
- **Folder:** `data/raw/abs-asgs-2021/`

### Data files (not committed, too large)

Download them from the source page into the folder above.

| File | Contents |
| --- | --- |
| `SAL_2021_AUST.xlsx` | Mesh Block to suburb (SAL), 20 MB |
| `MB_2021_AUST.xlsx` | Mesh Block to SA1–SA4 and Greater Capital City, 35 MB |

Suburb codes in `SAL_2021_AUST.xlsx` have no prefix (`20001`); in G02 they have one (`SAL20001`).

## Victorian Government Schools Agreements

- **Publisher:** Department of Education, Victoria
- **Licence:** © State of Victoria. No open licence is stated, so the PDFs are not committed. The pay rates are copied into a small CSV that cites the agreement and clause for each rate (see below).
- **Retrieved:** 2026-12-15
- **Folder:** `data/raw/vic-schools-agreements/`

### Data files (not committed)

| File | Agreement | Source |
| --- | --- | --- |
| `VGSA-2017.pdf` | 2017 agreement. Teacher pay rates are in Schedule 1, clause 1.2, from 1 April 2017 to 1 October 2020 | The department's copy, archived by the [Internet Archive on 2020-11-12](https://web.archive.org/web/20201112014845/https://www.education.vic.gov.au/hrweb/Documents/VGSA-2017.pdf). The [original URL](https://www.education.vic.gov.au/hrweb/Documents/VGSA-2017.pdf) no longer works |
| `vgsa-2022.pdf` | 2022 agreement. Teacher pay rates are in Schedule 1, clause 1.2, from 24 December 2021 to 1 July 2025 | [Department of Education](https://content.sdp.education.vic.gov.au/media/vgsa-2022-pdf-1661) |
| `vgsa-2026.pdf` | 2026 agreement. Teacher pay rates are in Schedule 1, clause 1.2, from 10 August 2026 to 1 November 2029 | [Department of Education](https://content.sdp.education.vic.gov.au/media/vgsa-2026-pdf-3646) |

The 2017 agreement has no rises after 1 October 2020. The 2022 agreement's first change is a "structural adjustment" from 24 December 2021 (clause 8(2)), so the October 2020 rates applied for practically all of 2021. The 2026 agreement took effect on 2026-10-23 ([industrial agreements](https://www2.education.vic.gov.au/pal/industrial-agreements/overview)), and its nominal expiry date is 10 August 2030. It also pays a one-off $2,000 on commencement (clause 8(2)), which is not part of salary.

### Extracted file (committed)

| File | Contents |
| --- | --- |
| `teacher-pay-rates.csv` | Annual salary for each teacher class step (1-1 to 3-2) and effective date in the 2017, 2022 and 2026 agreements, 273 rows. Extracted from Schedule 1, clause 1.2 of each PDF on 2026-12-15 |

This file was not downloaded, so its accuracy rests on the checks made during extraction. The folder's [README](../data/raw/vic-schools-agreements/README.md) describes the extraction, the checks and the columns.

## Sources found, not yet downloaded

Found on 2026-12-15. When a file is downloaded, move it into its own section above with its retrieval date and licence, and add it to `data/SHA256SUMS`.

### Teacher pay

| Need | Source | Licence | Notes |
| --- | --- | --- | --- |
| Progression along the scale | Department of Education, [performance and development policy](https://www2.education.vic.gov.au/pal/performance-and-development-teacher-class-employees/policy-and-guidelines/other-information) | © State of Victoria; licence not stated | Progression depends on a satisfactory annual review |

### Tax and HELP

| Need | Source | Licence | Notes |
| --- | --- | --- | --- |
| Income tax rates | ATO, [tax rates for Australian residents](https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents) | To check: the [ATO copyright page](https://www.ato.gov.au/copyright) refused automated access | Back to 1984. Excludes the 2% Medicare levy |
| HELP repayments | ATO, [study and training loan repayment thresholds](https://www.ato.gov.au/tax-rates-and-codes/study-and-training-support-loans-rates-and-repayment-thresholds) | As above | Repayments are marginal from 2025–26; earlier years apply the rate to all income |
| Tax offsets in 2020–21 | ATO (low and middle income tax offset) | As above | Not yet found. Affects after-tax pay in the 2021 snapshot |

### Buying costs

| Need | Source | Licence | Notes |
| --- | --- | --- | --- |
| Stamp duty | State Revenue Office, [principal place of residence rates](https://sro.vic.gov.au/about-us/rates-and-statistics/current-rates/land-transfer-duty-principal-place-residence-current-rates) | CC BY 4.0 ([SRO copyright](https://www.sro.vic.gov.au/copyright)) | |
| First home buyer duty relief | State Revenue Office, [exemption or concession](https://sro.vic.gov.au/first-home-owner/exemption-concession-reduction) and [historic rates](https://www.sro.vic.gov.au/rates-taxes-duties-and-levies/duty-rates-for-first-home-buyers) | CC BY 4.0 | No duty up to $600,000, reduced duty up to $750,000 |
| 5% deposit scheme | Housing Australia, [changes from 1 October 2025](https://www.housingaustralia.gov.au/media/unlimited-places-higher-property-price-caps-first-homebuyers-1-october-2025) | To check | No income caps or place limits; Melbourne price cap $950,000. The 2021 settings still need checking |
| Lenders mortgage insurance | None public | | Will be a named assumption |

### Living costs

| Need | Source | Licence | Notes |
| --- | --- | --- | --- |
| Rent | Homes Victoria, [Rental Report: moving annual rents by suburb](https://discover.data.vic.gov.au/dataset/rental-report-quarterly-moving-annual-rents-by-suburb-and-town) | CC BY 4.0 | New lettings only, from bond records. Check how its suburb groups match the sales suburbs |
| Living cost growth | ABS, [Selected Living Cost Indexes](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/selected-living-cost-indexes-australia/latest-release) | CC BY 4.0 | Employee households series; national only |
| Lenders' living expense floor | Melbourne Institute, [Household Expenditure Measure](https://melbourneinstitute.unimelb.edu.au/research/family-and-labour-economics/projects/2012/household-expenditure-measure-quarterly-updates) | Subscription only | Not usable. Needs a stand-in assumption |

### Prices, wages and interest rates

| Need | Source | Licence | Notes |
| --- | --- | --- | --- |
| Inflation | ABS, [Consumer Price Index](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/consumer-price-index-australia/latest-release) | CC BY 4.0 | Melbourne index in the time series spreadsheets. The monthly CPI is now the headline measure |
| Wage growth | ABS, [Wage Price Index](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/wage-price-index-australia/latest-release) | CC BY 4.0 | Victorian public sector series |
| Mortgage rates, long history | RBA, [statistical tables](https://www.rba.gov.au/statistics/tables/): F5 indicator lending rates | CC BY 4.0 ([RBA copyright](https://www.rba.gov.au/copyright/)) | Advertised standard variable rates; borrowers usually pay less |
| Mortgage rates actually paid | RBA, F6 housing lending rates | CC BY 4.0 | New and existing loans, from 2019 only |
| Serviceability buffer and DTI limit | APRA, [macroprudential settings, November 2026](https://apra.gov.au/news-and-publications/update-apras-macroprudential-settings-november-2026) and [DTI limit](https://www.apra.gov.au/news-and-publications/apra-limit-high-debt-income-home-loans-constrain-riskier-lending) | To check | Buffer 3 percentage points (2.5 before October 2021; confirm). From February 2026, at most 20% of new lending at a DTI of 6 or more |
| Average loan sizes (plausibility check) | ABS, [Lending Indicators](https://www.abs.gov.au/statistics/economy/finance/lending-indicators/latest-release) | CC BY 4.0 | |

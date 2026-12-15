# Data sources

Each source has its own folder in `data/raw/` (see [`data/README.md`](../data/README.md)). Every file there is stored exactly as downloaded, under its original name. The SHA-256 checksums below let anyone confirm that. To check them, run `sha256sum data/raw/*/*` from the repository root.

## Valuer-General Victoria, Property Sales Statistics

- **Publisher:** Valuer-General Victoria, Department of Transport and Planning
- **Source:** https://www.land.vic.gov.au/valuations/resources-and-reports/property-sales-statistics
- **Licence record:** https://discover.data.vic.gov.au/dataset/victorian-property-sales-report-median-house-by-suburb-time-series
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0), as shown on 2026-12-03
- **Retrieved:** 2026-12-03
- **Folder:** `data/raw/vgv-property-sales/`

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

These PDFs are guides rather than data, so they are kept out of the repository. Download them from the source page above into the same folder.

| File | SHA-256 |
| --- | --- |
| `a-guide-to-property-values-2025.pdf` | `fa4b7d9ea4f2dc77946232e72bf4c2674c61f67fbf4413c7121bc4be94670070` |
| `vpsr-mar-quarter-2026-data-released-sept-2026.pdf` | `0888e3987140595a8cc86adb91ea278cd47606733ef6d998530f02544780e26e` |

## ABS Census 2021, General Community Profile

- **Publisher:** Australian Bureau of Statistics
- **Source:** [2021 General Community Profile DataPack, Suburbs and Localities, Victoria](https://www.abs.gov.au/census/find-census-data/datapacks/download/2021_GCP_SAL_for_VIC_short-header.zip) (zip, 23 MB, SHA-256 `050855f7ab05f592b571e1a781bcb5a55d2c10c6d93a8a6b0ed63e65c6ab50cf`)
- **Licence:** CC BY 4.0, as stated in the DataPack's licensing readme on 2026-12-15
- **Retrieved:** 2026-12-15
- **Folder:** `data/raw/abs-census-2021/`

**Attribution:** Based on Australian Bureau of Statistics data. ABS data used with permission from the Australian Bureau of Statistics. (The readme asks for both statements, plus the title, publication date and access date.)

The zip is not committed. Only the files below were extracted from it, unchanged.

| File | Contents | SHA-256 |
| --- | --- | --- |
| `2021Census_G02_VIC_SAL.csv` | Table G02, selected medians and averages by suburb | `06da47fe1e98df7d112544b0ce40dce75d53eb5158510799be3e1b0e811579b2` |
| `2021Census_geog_desc_1st_2nd_3rd_release.xlsx` | Geography codes and names, including suburb names | `4c4bd9e44c046376376ff7d1d6289403b4d3191399e9188df03fd35e52db069b` |
| `Metadata_2021_GCP_DataPack_R1_R2.xlsx` | Table and column definitions | `eb64a3ceb4537b673edf67226e7f199364564fd486a1bd12c538f1a2274b9727` |
| `CreativeCommons_Licensing_readme.txt` | ABS licence and attribution terms | `93f4ff81fc5c9af1c192f6fa18469bbc326f2219b3f22830055f1e09bcc1b064` |

In G02, a value of 0 means no data (for example, suburbs with too few people), not $0.

## ABS ASGS Edition 3 allocation files

- **Publisher:** Australian Bureau of Statistics
- **Source:** [Allocation files](https://www.abs.gov.au/statistics/standards/australian-statistical-geography-standard-asgs/edition-3-july-2021-june-2026/access-and-downloads/allocation-files)
- **Licence:** CC BY 4.0 ([ABS copyright](https://www.abs.gov.au/website-privacy-copyright-and-disclaimer)), as shown on 2026-12-15
- **Retrieved:** 2026-12-15
- **Folder:** `data/raw/abs-asgs-2021/`

### Data files (not committed, too large)

Download them from the source page into the folder above, then check them against these checksums.

| File | Contents | SHA-256 |
| --- | --- | --- |
| `SAL_2021_AUST.xlsx` | Mesh Block to suburb (SAL), 20 MB | `e6be7af2fc4670375d49dfd9d83c98d48eea5049d038327d8eea94b598c7c9a3` |
| `MB_2021_AUST.xlsx` | Mesh Block to SA1–SA4 and Greater Capital City, 35 MB | `cbfe8b98ed17c3be994f5635bd5fd4cc721b6f798d14f583c41a32c6b6973884` |

Suburb codes in `SAL_2021_AUST.xlsx` have no prefix (`20001`); in G02 they have one (`SAL20001`).

## Victorian Government Schools Agreements

- **Publisher:** Department of Education, Victoria
- **Licence:** © State of Victoria. No open licence is stated, so the PDFs are not committed. The pay rates are copied into a small CSV that cites the agreement and clause for each rate (see below).
- **Retrieved:** 2026-12-15
- **Folder:** `data/raw/vic-schools-agreements/`

### Data files (not committed)

| File | Agreement | Source | SHA-256 |
| --- | --- | --- | --- |
| `VGSA-2017.pdf` | 2017 agreement. Teacher pay rates are in Schedule 1, clause 1.2, from 1 April 2017 to 1 October 2020 | The department's copy, archived by the [Internet Archive on 2020-11-12](https://web.archive.org/web/20201112014845/https://www.education.vic.gov.au/hrweb/Documents/VGSA-2017.pdf). The [original URL](https://www.education.vic.gov.au/hrweb/Documents/VGSA-2017.pdf) no longer works | `1a86c96dee7e182fc1acfd6a416f7117653813027258256cf513dcfc17771155` |
| `vgsa-2022.pdf` | 2022 agreement. Teacher pay rates are in Schedule 1, clause 1.2, from 24 December 2021 to 1 July 2025 | [Department of Education](https://content.sdp.education.vic.gov.au/media/vgsa-2022-pdf-1661) | `3f33f05de69914bfb74660dc33c4d55267cc9382b23bb495bfba91b619e16c60` |
| `vgsa-2026.pdf` | 2026 agreement. Teacher pay rates are in Schedule 1, clause 1.2, from 10 August 2026 to 1 November 2029 | [Department of Education](https://content.sdp.education.vic.gov.au/media/vgsa-2026-pdf-3646) | `744419df20cdbdfc3b6fff94fc4484bf5667de5a9e929d0f00938d29a9120b5d` |

The 2017 agreement has no rises after 1 October 2020. The 2022 agreement's first change is a "structural adjustment" from 24 December 2021 (clause 8(2)), so the October 2020 rates applied for practically all of 2021. The 2026 agreement took effect on 2026-10-23 ([industrial agreements](https://www2.education.vic.gov.au/pal/industrial-agreements/overview)), and its nominal expiry date is 10 August 2030. It also pays a one-off $2,000 on commencement (clause 8(2)), which is not part of salary.

### Derived file (committed)

| File | Contents | SHA-256 |
| --- | --- | --- |
| `data/manual/teacher-pay-rates.csv` | Annual salary for each teacher class step (1-1 to 3-2) and effective date in the 2017, 2022 and 2026 agreements, 273 rows | `c7b0ae6e50e4495bd89678f4fc8fea10590543424096e3d73223cbcb8261e043` |

How it was made: the PDFs were converted to text with `pdftotext -layout` (poppler), and the Schedule 1, clause 1.2 tables were extracted with a short script. The script checked that pay rises with each step and never falls over time. It also checked that every 2017 and 2022 rise matches the percentages stated in clause 8 of each agreement, within $2 for rounding.

- `effective_from` is the date in the table heading. Rates apply from the first pay period on or after that date.
- Range 3 is listed twice in each agreement, for leading teachers and for learning specialists, with identical rates. It appears once here, as "leading teacher or learning specialist".

## Sources found, not yet downloaded

Found on 2026-12-15. When a file is downloaded, move it into its own section above with its retrieval date, licence and checksum.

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

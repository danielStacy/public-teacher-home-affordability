# Data sources

Each source has its own folder in `data/raw/` (see [`data/README.md`](../data/README.md)). Every file there is stored exactly as downloaded, under its original name. The exceptions are `vic-schools-agreements/teacher-pay-rates.csv`, extracted from the agreements, the files in `ato-tax-rates/`, extracted from ATO web pages, `education-student-contributions/student-contribution-amounts.csv`, and `aph-higher-education-chronology/help-repayment-rates.csv`, extracted from published documents (see below). Checksums for every raw file are in [`data/SHA256SUMS`](../data/SHA256SUMS) (see `data/README.md` for how to check them).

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
| `LGA_2021_AUST.xlsx` | Mesh Block to local government area (LGA), 20 MB. Retrieved 2026-12-23, to give rents to suburbs outside the Rental Report's suburb groups |

Suburb codes in `SAL_2021_AUST.xlsx` have no prefix (`20001`); in G02 they have one (`SAL20001`).

## Victorian Government Schools Agreements

- **Publisher:** Department of Education, Victoria (the 2013 agreement: Fair Work Commission's published copy)
- **Licence:** © State of Victoria. No open licence is stated, so the PDFs are not committed. The pay rates are copied into a small CSV that cites the agreement and clause for each rate (see below).
- **Retrieved:** 2026-12-15 (2013 agreement: 2026-12-21)
- **Folder:** `data/raw/vic-schools-agreements/`

### Data files (not committed)

| File | Agreement | Source |
| --- | --- | --- |
| `vgsa-2013.pdf` | 2013 agreement (AE402151), with the approval decision [2013] FWCA 4336 as page 1. Teacher pay rates are in Schedule 1, clause 1.2, from 10 July 2013 to 1 August 2015. A scanned document (35 MB) | [Fair Work Commission](https://www.fwc.gov.au/document-view/agreements/victorian-government-schools-agreement-2013) |
| `VGSA-2017.pdf` | 2017 agreement. Teacher pay rates are in Schedule 1, clause 1.2, from 1 April 2017 to 1 October 2020 | The department's copy, archived by the [Internet Archive on 2020-11-12](https://web.archive.org/web/20201112014845/https://www.education.vic.gov.au/hrweb/Documents/VGSA-2017.pdf). The [original URL](https://www.education.vic.gov.au/hrweb/Documents/VGSA-2017.pdf) no longer works |
| `vgsa-2022.pdf` | 2022 agreement. Teacher pay rates are in Schedule 1, clause 1.2, from 24 December 2021 to 1 July 2025 | [Department of Education](https://content.sdp.education.vic.gov.au/media/vgsa-2022-pdf-1661) |
| `vgsa-2026.pdf` | 2026 agreement. Teacher pay rates are in Schedule 1, clause 1.2, from 10 August 2026 to 1 November 2029 | [Department of Education](https://content.sdp.education.vic.gov.au/media/vgsa-2026-pdf-3646) |

The 2013 agreement has no rises after 1 August 2015, and its rates applied until 1 April 2017 (the 2017 agreement's first rise, 3.25%, reproduces its opening rates from them). The 2017 agreement has no rises after 1 October 2020. The 2022 agreement's first change is a "structural adjustment" from 24 December 2021 (clause 8(2)), so the October 2020 rates applied for practically all of 2021. The 2026 agreement took effect on 2026-10-23 ([industrial agreements](https://www2.education.vic.gov.au/pal/industrial-agreements/overview)), and its nominal expiry date is 10 August 2030. It also pays a one-off $2,000 on commencement (clause 8(2)), which is not part of salary.

### Extracted file (committed)

| File | Contents |
| --- | --- |
| `teacher-pay-rates.csv` | Annual salary for each teacher class step (1-1 to 3-2) and effective date in the 2013, 2017, 2022 and 2026 agreements, 347 rows. Extracted from Schedule 1, clause 1.2 of each PDF (2026-12-15; the 2013 agreement on 2026-12-21) |

This file was not downloaded, so its accuracy rests on the checks made during extraction. The folder's [README](../data/raw/vic-schools-agreements/README.md) describes the extraction, the checks and the columns.

## Teacher pay progression (reference only)

Evidence for how teachers move up the classroom teacher scale. These sources are web pages and reports, used for reference only, so nothing is stored. Retrieved 2026-12-23.

| Source | Publisher, date | Used for |
| --- | --- | --- |
| [Annual progression](https://www2.education.vic.gov.au/pal/remuneration-teaching-service/policy-and-guidelines/annual-progression) and [accelerated progression](https://www2.education.vic.gov.au/pal/remuneration-teaching-service/policy-and-guidelines/accelerated-progression) | Department of Education, Policy and Advisory Library, updated 12 June 2024 | The 1 May cycle, the six-month eligible service rule, no progression in the first cycle for teachers starting after 1 November, and accelerated progression "would not ordinarily be considered" |
| [Performance and development: other information](https://www2.education.vic.gov.au/pal/performance-and-development-teacher-class-employees/policy-and-guidelines/other-information) | Department of Education, updated 30 December 2025 | Progression needs a review outcome of "meets requirements"; if principals do not enter outcomes, "all eligible employees will progress" |
| [Managing teacher performance in government schools](https://www.audit.vic.gov.au/report/managing-teacher-performance-government-schools) | Victorian Auditor-General's Office, tabled 26 May 2010 | In 2009, 58 teachers (less than 1%) were not recommended for progression; about 45% of classroom teachers were at the top step; a 2003 review found over 99% rated satisfactory |
| [Public Accounts and Estimates Committee, 2013–14 budget estimates hearing, teaching](https://www.parliament.vic.gov.au/495e1d/globalassets/sections-shared/get-involved/historical-inquiries/inquiry-into-the-2013-2014-budget-estimates/transcripts/paec_13-14_beh_21-05_teaching_ver.pdf) | Parliament of Victoria, transcript of 21 May 2013, pages 3–4 | The minister's figures: 23, 22, 39 and 32 teachers did not progress in 2009–2012, out of nearly 41,000, about 99.8% progressing each year |
| Victorian Government Schools Agreements 2013, 2017, 2022 and 2026 (see above) | Clause 13(3) (progression), clause 16 (range 2, commencing salary) | Progression is not automatic, there is no quota (from 2017), notice is needed before 1 March to withhold it, and moving from range 1 to range 2 needs "the requirements of salary range 2" |

No published progression rates after 2012 were found. The department's teacher workforce snapshots (2023–2025) may describe the workforce (part-time and fixed-term shares, attrition), but they refused automated downloads and have not been read.

## ATO tax rates

- **Publisher:** Australian Taxation Office
- **Source:** four ATO web pages, listed in the folder's [README](../data/raw/ato-tax-rates/README.md)
- **Licence:** © Australian Taxation Office for the Commonwealth of Australia. Free to copy, adapt and distribute, without suggesting ATO endorsement ([copyright notice](https://www.ato.gov.au/about-ato/using-our-website/copyright-notice), seen 2026-12-21)
- **Retrieved:** 2026-12-21
- **Folder:** `data/raw/ato-tax-rates/`

### Extracted files (committed)

| File | Contents |
| --- | --- |
| `income-tax-rates.csv` | Resident income tax brackets, 2020–21 to 2026–27 |
| `help-repayment-rates.csv` | HELP repayment thresholds and rates, 2020–21 to 2026–27. The method changes in 2025–26 |
| `low-middle-income-tax-offset.csv` | Low and middle income tax offset, 2020–21 and 2021–22 |
| `medicare-levy.csv` | Medicare levy rate (2%), 2020–21 to 2026–27 |
| `help-indexation-rates.csv` | HELP indexation rates, 2013–2026, from the [indexation rates page](https://www.ato.gov.au/tax-rates-and-codes/study-and-training-support-loans-indexation-rates) |

The ATO publishes these rates only as web pages, so they were extracted and checked against the pages and the ATO's worked examples. The folder's README describes the extraction, the checks and the columns.

## Student contribution amounts for education

- **Publisher:** Department of Education (2019–2027); Parliamentary Library compilation (2010–2018)
- **Source:** [Funding clusters and indexed rates](https://www.education.gov.au/higher-education-loan-program/approved-hep-information/funding-clusters-and-indexed-rates) and the Parliamentary Library chronology (below); the folder's [README](../data/raw/education-student-contributions/README.md) lists every document
- **Licence:** CC BY 4.0 (Department of Education); the 2010–2018 figures are facts cited to a CC BY-NC-ND paper
- **Retrieved:** 2026-12-21
- **Folder:** `data/raw/education-student-contributions/`

### Extracted file (committed)

| File | Contents |
| --- | --- |
| `student-contribution-amounts.csv` | Maximum yearly student contribution for education, 2010–2027, for students who started from 2010 |

## Parliamentary Library HELP chronology

- **Publisher:** Parliamentary Library, Parliament of Australia (C Ey, Research Paper Series 2020–21, updated 23 March 2021)
- **Source:** https://www.aph.gov.au/About_Parliament/Parliamentary_departments/Parliamentary_Library/Research/Chronologies/2020-21/HigherEducation
- **Licence:** CC BY-NC-ND 3.0 Australia, as stated in the paper. The PDF is not committed; only facts are extracted and cited
- **Retrieved:** 2026-12-21 (saved by hand; the site refuses automated downloads)
- **Folder:** `data/raw/aph-higher-education-chronology/`

| File | Committed | Contents |
| --- | --- | --- |
| `help-chronology.pdf` | No | The paper |
| `help-repayment-rates.csv` | Yes | HELP repayment thresholds, 2010–11 to 2019–20, extracted from Appendix B. Checked against the ATO's 2020–21 table, which revealed one typo in the paper |

## Homes Victoria Rental Report

- **Publisher:** Homes Victoria (Department of Families, Fairness and Housing)
- **Sources:**
  - [Rental Report – Quarterly: Moving Annual Rents by Suburb and Town](https://discover.data.vic.gov.au/dataset/rental-report-quarterly-moving-annual-rents-by-suburb-and-town), resource "Moving Annual Rents by Suburb - Jun 2026" ([file](https://www.dffh.vic.gov.au/moving-annual-median-rent-suburb-and-town-june-quarter-2026))
  - [Rental Report – Quarterly: Quarterly Median Rents by LGA](https://discover.data.vic.gov.au/dataset/rental-report-quarterly-quarterly-median-rents-by-lga), resource "Quarterly: Median Rents by LGA Jun 2026" ([file](https://www.dffh.vic.gov.au/quarterly-median-rents-local-government-area-june-quarter-2026))
  - Explanatory notes in the [Rental Report, June quarter 2025 (Word)](https://www.dffh.vic.gov.au/homes-victoria-rental-report-june-quarter-2025-word), note 5 "Rental Report geography" (reference only, not stored)
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0), as shown on Data.Vic on 2026-12-21 (suburbs) and 2026-12-23 (LGAs)
- **Retrieved:** 2026-12-21 (suburbs), 2026-12-23 (LGAs and explanatory notes)
- **Folder:** `data/raw/homes-vic-rental-report/`

**Attribution:** Contains data from the Homes Victoria Rental Report, © State of Victoria (Homes Victoria), licensed under CC BY 4.0. Data has been cleaned, combined and analysed by Daniel Stacy.

### Data files (committed)

| File | Contents |
| --- | --- |
| `moving-annual-median-rent-suburb-and-town-june-quarter-2026.xlsx` | Moving annual median rent and number of new leases, March quarter 2000 to June quarter 2026, for 150 suburb groups and towns (110 in Melbourne). One sheet per property type: 1, 2 and 3 bedroom flats, 2, 3 and 4 bedroom houses, and all properties |
| `quarterly-median-rents-local-government-area-june-quarter-2026.xlsx` | Quarterly (not moving annual) median rent and number of new leases, June quarter 1999 to June quarter 2026, for each local government area (LGA) and region, with the same sheets. Used where a suburb is in no suburb group |

The download had no file name, so it is saved under the last part of its URL. The data comes from bonds lodged with the Residential Tenancies Bond Authority, so it covers new leases only. Each figure is the median of leases that started in the 12 months to the quarter shown, not in that quarter. Areas are named groups of suburbs (for example "Carlton-Parkville"), and the file does not list which suburbs each group contains. The explanatory notes say the suburbs and towns "are derived from the Victorian Gazetted localities", and that suburbs with too few rentals "have been aggregated into synthetic suburbs" with adjacent suburbs of similar housing markets. The LGA file was also saved under the last part of its URL; the server calls it "Quarterly median rents by Local Government Area - June Quarter 2026.xlsx". Its LGA names are current ones, so Merri-bek is the ABS 2021 LGA Moreland.

## ABS Consumer Price Index

- **Publisher:** Australian Bureau of Statistics
- **Source:** [Consumer Price Index, Australia, October 2026](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/consumer-price-index-australia/latest-release), released 2026-11-25, Table 17 ([file](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/consumer-price-index-australia/oct-2026/6401017.xlsx))
- **Licence:** CC BY 4.0 ([ABS copyright](https://www.abs.gov.au/website-privacy-copyright-and-disclaimer))
- **Retrieved:** 2026-12-21
- **Folder:** `data/raw/abs-consumer-price-index/`

**Attribution:** Source: Australian Bureau of Statistics, *Consumer Price Index, Australia*, October 2026, licensed under CC BY 4.0.

### Data files (committed)

| File | Contents |
| --- | --- |
| `6401017.xlsx` | Quarterly all groups CPI, index numbers and percentage changes, for the eight capital cities and Australia. Melbourne (series A2325811C) runs from the September quarter 1948 to the September quarter 2026 |

The monthly CPI became the ABS's headline measure in late 2025, but its Melbourne series only starts in April 2024, so the quarterly table is used. The ABS re-referenced the quarterly series to line up with the monthly one. This changes the index level, not the ratios between quarters, which are what the model uses.

## ABS Wage Price Index

- **Publisher:** Australian Bureau of Statistics
- **Source:** [Wage Price Index, Australia, September 2026](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/wage-price-index-australia/latest-release), released 2026-11-18, Tables 2b and 4b ([2b](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/wage-price-index-australia/sep-2026/634502b.xlsx), [4b](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/wage-price-index-australia/sep-2026/634504b.xlsx))
- **Licence:** CC BY 4.0
- **Retrieved:** 2026-12-21
- **Folder:** `data/raw/abs-wage-price-index/`

**Attribution:** Source: Australian Bureau of Statistics, *Wage Price Index, Australia*, September 2026, licensed under CC BY 4.0.

### Data files (committed)

| File | Contents |
| --- | --- |
| `634502b.xlsx` | Total hourly rates of pay excluding bonuses, all sectors, by state, quarterly index (original). Victoria is series A2608929K, September quarter 1997 to September quarter 2026. Used to roll 2021 Census incomes forward |
| `634504b.xlsx` | The same for the public sector. Victoria is series A2609309R. Kept as a sensitivity check |

The Wage Price Index tracks the price of a fixed set of jobs. It leaves out changes in hours worked, promotions and the mix of jobs, so it understates how fast household incomes grow when those change. This is a limitation of the roll-forward.

## RBA interest rates

- **Publisher:** Reserve Bank of Australia; F6 compiled from APRA data
- **Source:** [Statistical tables](https://www.rba.gov.au/statistics/tables/): A2 ([CSV](https://www.rba.gov.au/statistics/tables/csv/a2-data.csv)) and F6 ([CSV](https://www.rba.gov.au/statistics/tables/csv/f6-data.csv)), published 2026-12-08 (A2) and 2026-12-07 (F6)
- **Licence:** A2 is the RBA's own (the cash rate terms in section 4 of the [RBA copyright notice](https://www.rba.gov.au/copyright/): use with attribution, without implying RBA endorsement). F6 is sourced "APRA, RBA", so it is third-party material under the RBA notice and is used under APRA's CC BY 4.0 licence ([APRA copyright](https://www.apra.gov.au/copyright))
- **Retrieved:** 2026-12-21
- **Folder:** `data/raw/rba-interest-rates/`

**Attribution:** Source: Reserve Bank of Australia, statistical tables A2 and F6; F6 includes data from the Australian Prudential Regulation Authority, licensed under CC BY 4.0. The RBA does not endorse this analysis.

### Data files (committed)

| File | Contents |
| --- | --- |
| `a2-data.csv` | Every change to the cash rate target, January 1990 to November 2026 |
| `f6-data.csv` | Average interest rates on housing loans, monthly, July 2019 to October 2026, by owner-occupier or investor, variable or fixed, and new or outstanding loans. The model uses new owner-occupier variable loans, all institutions (FLRHOFVA) |

Table F5 (indicator lending rates, from 1959) is not stored. Its housing rates are CANSTAR data, which the RBA notice says cannot be reproduced or adapted without CANSTAR's permission. Its discounted variable rate averaged 5.79% from July 2004 to November 2026 (checked on 2026-12-21), which is quoted only as a check on the historical average scenario.

## SRO land transfer duty

- **Publisher:** State Revenue Office Victoria
- **Source:** [current rates](https://www.sro.vic.gov.au/about-us/rates-and-statistics/current-rates) and [historical rates](https://www.sro.vic.gov.au/about-us/rates-and-statistics/historical-rates) pages; the CSVs are the "Download this data" files on each page. Also the pages on the [first home buyer exemption or concession](https://www.sro.vic.gov.au/buying-property/land-transfer-stamp-duty/concessions-exemptions-and-waivers/first-home-buyers/first-home-buyer-duty-exemption-or-concession), the [principal place of residence concession](https://www.sro.vic.gov.au/buying-property/land-transfer-stamp-duty/concessions-exemptions-and-waivers/principal-place-residence-duty-concession) and the [2020–21 waiver](https://www.sro.vic.gov.au/buying-property/land-transfer-stamp-duty/concessions-exemptions-and-waivers/residential-property-1-million/waiver-residential-property-transactions-1-million)
- **Licence:** CC BY 4.0 ([SRO copyright](https://www.sro.vic.gov.au/about-us/terms-rights-and-access/copyright))
- **Retrieved:** 2026-12-21
- **Folder:** `data/raw/sro-land-transfer-duty/`

**Attribution:** © State of Victoria (State Revenue Office), licensed under CC BY 4.0.

### Data files (committed)

| File | Page | Contents |
| --- | --- | --- |
| `duties-non-ppr-rates-2021.csv` | [General rates, current](https://www.sro.vic.gov.au/about-us/rates-and-statistics/current-rates/land-transfer-duty-non-principal-place-residence-current-rates) | General rates for contracts from 1 July 2021 |
| `historical-rates-of-non-ppr-2008-2021.csv` | [General rates, historical](https://www.sro.vic.gov.au/about-us/rates-and-statistics/historical-rates/land-transfer-duty-non-principal-place-residence-historical-rates) | General rates for contracts from 6 May 2008 to 30 June 2021 |
| `duties-ppr-rates-as-at-june-2019.csv` | [Principal place of residence rates](https://www.sro.vic.gov.au/about-us/rates-and-statistics/current-rates/land-transfer-duty-principal-place-residence-current-rates) | Concessional rates for a home up to $550,000, contracts from 6 May 2008 |
| `first-home-duty-rates.csv` | [First home buyer duty reduction](https://www.sro.vic.gov.au/about-us/rates-and-statistics/current-rates/duty-reduction-first-home-buyers-current-rates) | The 50% first home buyer reduction for settlements from 1 September 2014 to contracts before 1 July 2017 |

They are stored as downloaded, with Windows line endings. `first-home-duty-rates.csv` is in a Windows character set, so a few characters show as `�` in UTF-8 tools.

### Extracted files (committed)

| File | Contents |
| --- | --- |
| `land-transfer-duty-rates.csv` | General and principal place of residence rate schedules, 13 rows, from the SRO files above and checked against the Duties Act |
| `duty-concessions.csv` | The five concessions the model applies, with their dates and value limits |

The SRO files give each rate in words (for example "$350 plus 2.4% of the dutiable value in excess of $25,000"), and the rules for first home buyers since 1 July 2017 are only on web pages, so the rules are copied into these two files. The folder's [README](../data/raw/sro-land-transfer-duty/README.md) gives the extraction, the checks and the columns.

## Duties Act 2000 (Victoria)

- **Publisher:** Victorian Legislation (Office of the Chief Parliamentary Counsel)
- **Source:** [Duties Act 2000](https://www.legislation.vic.gov.au/in-force/acts/duties-act-2000), Authorised Version No. 141, incorporating amendments as at 24 June 2026 ([PDF](https://content.legislation.vic.gov.au/sites/default/files/2026-06/00-79aa141-authorised.pdf))
- **Licence:** © State of Victoria. Used for reference only, so the PDF is not committed
- **Retrieved:** 2026-12-21
- **Folder:** `data/raw/vic-legislation-duties-act/`

| File | Committed | Contents |
| --- | --- | --- |
| `duties-act-2000.pdf` | No | The Act (577 pages). Used: section 28(1), general rates (page 99); section 57J, principal place of residence rates (page 219); section 57JA, the first home buyer exemption and concession formula (pages 220–221) |

## Living costs (reference only)

Retrieved 2026-12-23. The figures used are typed into `src/affordability/living_costs.py` in their sources' own prices, with the table they come from. Nothing is stored.

| Source | Used for | Licence |
| --- | --- | --- |
| Naidoo, Y, Bradbury, B and Sawrikar, P (2024), [Budget Standards for Child Support Research](https://www.dss.gov.au/system/files/documents/2026-06/budget-standards-child-support-research.pdf), final report for the Department of Social Services, Social Policy Research Centre, UNSW, October 2024 | Table 14 (single adults working full time) and Table 16 (dual-earner couple, no children), $ a week at June quarter 2024 prices: "Total (excl. discretionary and housing)" and "Discretionary". Middle and low values | No licence stated; figures cited, report not stored |
| ABS, [Household Expenditure Survey, Australia: Summary of Results, 2015–16](https://www.abs.gov.au/statistics/economy/finance/household-expenditure-survey-australia-summary-results/2015-16), data cube 9 (household composition), Table 9.1 | Total goods and services expenditure less current housing costs, lone person and couple-only households with a reference person under 35. High value | CC BY 4.0 |

Not used: the Melbourne Institute's [Household Expenditure Measure](https://melbourneinstitute.unimelb.edu.au/research/family-and-labour-economics/projects/2012/household-expenditure-measure-quarterly-updates), the lenders' benchmark, is subscription only. The ABS [Selected Living Cost Indexes](https://www.abs.gov.au/statistics/economy/price-indexes-and-inflation/selected-living-cost-indexes-australia/latest-release) are national; the Melbourne CPI is used instead, as for prices.

## Sources found, not yet downloaded

Found on 2026-12-15. When a file is downloaded, move it into its own section above with its retrieval date and licence, and add it to `data/SHA256SUMS`.

### Buying costs

| Need | Source | Licence | Notes |
| --- | --- | --- | --- |
| 5% deposit scheme | Housing Australia, [changes from 1 October 2025](https://www.housingaustralia.gov.au/media/unlimited-places-higher-property-price-caps-first-homebuyers-1-october-2025) | To check | No income caps or place limits; Melbourne price cap $950,000. The 2021 settings still need checking |
| Lenders mortgage insurance | None public | | Will be a named assumption |

### Lending rules

| Need | Source | Licence | Notes |
| --- | --- | --- | --- |
| Serviceability buffer and DTI limit | APRA, [macroprudential settings, November 2026](https://apra.gov.au/news-and-publications/update-apras-macroprudential-settings-november-2026) and [DTI limit](https://www.apra.gov.au/news-and-publications/apra-limit-high-debt-income-home-loans-constrain-riskier-lending) | To check | Buffer 3 percentage points (2.5 before October 2021; confirm). From February 2026, at most 20% of new lending at a DTI of 6 or more |
| Average loan sizes (plausibility check) | ABS, [Lending Indicators](https://www.abs.gov.au/statistics/economy/finance/lending-indicators/latest-release) | CC BY 4.0 | |

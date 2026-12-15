# Reference documents: Valuer-General Victoria PDFs

Summary of the two PDF publications that accompany the sales spreadsheets in `data/raw/vgv-property-sales/`. The PDFs are not committed (see `docs/data-sources.md` for checksums and the source page). Both were retrieved on 2026-12-03 and summarised on 2026-12-14.

Page numbers below are the printed page numbers in each document.

## At a glance

| | Victorian Property Sales Report, March quarter 2026 | A Guide to Property Values, January–December 2025 |
| --- | --- | --- |
| File | `vpsr-mar-quarter-2026-data-released-sept-2026.pdf` | `a-guide-to-property-values-2025.pdf` |
| Length | 63 pages | 288 pages |
| Period | 5 quarters, March quarter 2025 to March quarter 2026 | Calendar year 2025, with time series from 1995 and preliminary 2026 |
| Geography | Suburbs and towns across Victoria | Suburbs, councils, metropolitan Melbourne, country Victoria |
| Matching spreadsheets | `median-{house,unit,land}-march-quarter-2026.xls`, `yearly-summary-march-quarter-2026.xls` | `{houses,units,land}-by-suburb-2015-2025.xlsx`, `year-summary-2025.xlsx` |
| Main use for this project | Definitions and flags for the quarterly files | Definitions, flags and inclusion rules for the annual files we will use |

## Points that matter for this project

1. **What the flags mean.** The annual guide defines its symbols (p. 10). The quarterly report repeats the quarterly version under every suburb table.
   - `^` means fewer than 10 sales in that year (annual) or quarter (quarterly). **The median is still published.**
   - `*` means there were no sales, and the figure was carried forward from an earlier period. It is not a real observation for that period.

   CLAUDE.md currently says medians with fewer than 10 sales are not shown. That is wrong for these files and should be corrected.
2. **Which suburbs are included.** The guide includes a suburb only if it had more than 10 sales in at least one of the past four years (p. 10). Suburbs can therefore enter or leave the 2015–2025 series, and a gap is not always a suppressed value.
3. **What "house" and "unit" mean** (p. 11).
   - **Houses:** detached homes, semi-detached, terrace and row houses, and flats or studios.
   - **Units:** strata units, villa units and townhouses, company-share units, investment flats, and **retirement village units**.

   Retirement village and company-share units are not normal purchases for a working-age buyer, and they may pull some suburb unit medians down. The suburb tables cannot separate them out. Council-level tables (below) show how common they are.
4. **Prices are nominal and are not adjusted for mix.** The guide states that CPI is not considered (p. 10). Both documents state that medians do not adjust for changes in the types of property sold over time (VPSR p. i). Sale prices include any declared value of chattels (p. 11).
5. **Recent data is incomplete.**
   - The latest quarter covers about 93% of expected settled sales, and the previous quarter about 98% (VPSR pp. i, 2).
   - About 5% of 2025 sales were still to be recorded when the guide was published, mainly off-the-plan units and land (pp. 2, 4).
   - The 2026 column in the guide is "preliminary only" and is based on very few sales. For example, there were 8,332 metropolitan house sales in 2026, against 70,522 in 2025 (p. 42).
6. **Coverage.** The figures come from Notices of Acquisition, which the State Revenue Office supplies to the Valuer-General. Transfers that are legacies or gifts are excluded (VPSR p. i; guide p. 11).
7. **Suburb boundaries.** Suburbs are gazetted localities, mapped with Land Use Victoria's LASSI system (p. 11). This is the base to match against ABS Suburbs and Localities (SAL).
8. **Metropolitan or country.** The guide's contents page marks each council as metropolitan (M) or country (C). The 31 metropolitan councils are Banyule, Bayside, Boroondara, Brimbank, Cardinia, Casey, Darebin, Frankston, Glen Eira, Greater Dandenong, Hobsons Bay, Hume, Kingston, Knox, Manningham, Maribyrnong, Maroondah, Melbourne, Melton, Merri-bek, Monash, Moonee Valley, Mornington Peninsula, Nillumbik, Port Phillip, Stonnington, Whitehorse, Whittlesea, Wyndham, Yarra and Yarra Ranges.

   The suburb tables have no council or region column, so a suburb-to-region lookup must come from elsewhere (for example ABS boundaries). The text cites 443 metropolitan suburbs (p. 4). That figure is useful as a check on our own filter.
9. **2020 and 2021 sales volumes were unusual.** Metropolitan house sales were 46,933 in 2020 and 72,239 in 2021 (p. 42). This matters for the 2020–2021 snapshot. Medians from those years rest on very different sample sizes.

## Victorian Property Sales Report, March quarter 2026

**Purpose:** a quarterly report of median sale prices for houses, units and vacant residential land for every suburb and town in Victoria, covering 15 months.

**Structure**

| Pages | Content |
| --- | --- |
| i | Explanatory notes: data source, the 93% preliminary figure, the median definition, exclusions |
| 1–8 | Commentary and short tables of selected suburbs grouped by distance from the CBD (inner, eastern, western, outer suburbs) and selected country towns |
| 9–10 | Maps of quarterly and yearly change in metropolitan house medians |
| 11–13 | Aggregate tables for Victoria, metropolitan Melbourne and country Victoria by quarter: sales counts, medians, change |
| 14–38 | Suburb house medians, 5 quarters plus sales count and change (772 localities) |
| 39–52 | Suburb unit medians |
| 53–63 | Suburb vacant residential land medians |

**Headline figures, March quarter 2026 (preliminary)**

| Area | Houses | Units |
| --- | --- | --- |
| Victoria | $770,000 (−2.5% on December quarter; +4.1% on a year earlier) | $607,000 (−2.6%; +1.3%) |
| Metropolitan Melbourne | $880,000 (−2.2%; +3.5%) | $630,000 (−2.0%; +2.4%) |
| Country Victoria | $635,000 (+2.4%; +9.5%) | $470,000 (+0.2%; +9.3%) |

The report repeatedly warns that suburb medians built on few sales are volatile, and that suburbs with more sales are the best guide to trends. It gives examples of large quarterly swings: Toorak −37.3% on 16 sales, Fitzroy +30.4% on 21 sales.

**Errors noticed in the text** (cite the tables, not the prose):

- "December 2026 quarter" appears where December 2025 is meant (pp. 1, 3).
- "Melvern" appears where Malvern is meant (p. 3; the table on p. 4 says Malvern).

## A Guide to Property Values, January–December 2025

**Purpose:** the Valuer-General's annual summary of property sales by suburb and by council, for all property types, with long time series.

**Structure**

| Pages | Content |
| --- | --- |
| 1–9 | Market overview and summary, tables 1–8: metro and country sales, commercial, industrial, primary production, regional city and town movements |
| 10–11 | Explanatory notes: flags, inclusion rule, definitions of house, unit and land, the median, price indices |
| 12–33 | Australian Valuation Property Classification Codes (AVPCC) |
| 34–40 | Council boundary maps and statewide totals |
| 41–70 | Metropolitan and country price series from 1995 (houses, units and land: sales count, median and mean), and other land uses |
| 71–100 | Suburb median house prices, 2015–2025 plus preliminary 2026, with change and annual growth; council maps of 10-year change |
| 101–112 | Suburb median unit prices, same layout |
| 113–124 | Suburb median vacant land prices, same layout |
| 125–288 | One section per council: price series from 1995, and 2025 sales by detailed land use (for example detached home, townhouse, retirement village unit) |

**Headline figures, 2025**

| Area | Median house | Median unit | Notes |
| --- | --- | --- | --- |
| Victoria | $760,000 (+1.3%) | not stated | Up 52% since 2015 ($500,000) |
| Metropolitan Melbourne | $865,000 (+0.9%) | $627,000 (+1.1%) | 70,522 house sales |
| Country Victoria | $600,000 (+4.3%) | $445,000 (+6.0%) | Houses up 94% since 2015 |

**Useful for later.** The council sections break residential sales down by detailed land use. For example, Darebin in 2025 had 1,140 existing detached homes, 546 townhouses, 778 owners-corporation strata flats and 5 retirement village units (p. 162). That could support a council-level check of how much the "unit" category mixes very different dwellings.

**Errors and inconsistencies noticed**

- Table 1 (p. 7) gives the 2024–25 change in the metropolitan house median as −0.9%, but the text and figures ($857,000 to $865,000) show +0.9%.
- Table 1 gives 74,084 metropolitan house sales for 2025, including a 5% allowance for late records. The time series on p. 42 gives 70,522 recorded sales. Use the time series and state which figure is used.
- The text promises 10 highest-priced suburbs but lists 9 (p. 5). Minor typos: "$1100,000" and "$360,00" (p. 6).
- The contents page has a broken text layer (garbled characters when copied), so the PDF is hard to search.

## What this means for cleaning

- Keep `^` medians and add a `low_sales` flag. Treat `*` and `-` as missing.
- Treat 2026 as preliminary and leave it out of the main results.
- Do not read a missing suburb year as a suppressed value, because the four-year inclusion rule may explain it.
- Report all figures as nominal unless deflated by us, and say that medians are not mix-adjusted.
- Note in the limitations that "units" include retirement village and company-share units.

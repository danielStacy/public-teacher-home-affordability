# Why this project covers Melbourne only

Sydney, Perth and Brisbane were considered, but none has an official, openly licensed source of suburb sale prices like Victoria's. Sources were checked on 2026-12-14. Licence wording can change, so confirm it with the agency before relying on this note.

## What the method needs

The method matches suburbs by Census household income, so a city's sales data must have:

1. suburb-level prices (council areas are too large)
2. houses and units separately
3. several years, including 2020–2021
4. a licence that allows publishing the results.

Victoria's Valuer-General files meet all four: annual suburb medians for houses and units from 2015, under CC BY 4.0.

## Summary

| | Melbourne | Sydney | Perth | Brisbane |
| --- | --- | --- | --- | --- |
| Suburb medians published | Yes | No | No (free) | No |
| Sale records | Not needed | Free, from 1990 | Paid | Paid, per property |
| Licence | CC BY 4.0 | CC BY-NC-ND 4.0 | Copyright | Copyright |
| Usable | Yes | No (licence) | No | No |

## Sydney

The NSW Valuer General publishes free sale records, so suburb medians could be calculated. The licence is CC BY-NC-ND 4.0, though, and "NoDerivatives" may rule out publishing calculated medians without permission. NSW pages also word the licence inconsistently, and the download portal could not be opened. The Department of Communities and Justice publishes medians by council area only, under Crown copyright.

## Perth

Landgate sells its sale records (a suburb report costs from $44.10). Its free CC BY data is limited to weekly top-10 lists, with no suburb medians. REIWA's suburb medians are a commercial product.

## Brisbane

Queensland property sales data "is not open data" and is sold per property. The Queensland Government Statistician's Office has a quarterly spreadsheet, but it covers council areas only, may not include medians, and needs written permission from Queensland Treasury to reuse.

## Sources

All checked on 2026-12-14.

- NSW Government: [How to find property sales information](https://www.nsw.gov.au/housing-and-construction/land-values-nsw/how-to-find-property-sales-information), [Property sales data guide](https://www.nsw.gov.au/housing-and-construction/land-values-nsw/resource-library/property-sales-data-guide), [bulk sales portal](https://valuation.property.nsw.gov.au/embed/propertySalesInformation) (could not be opened)
- J. Elks, [nsw-property-sales-data-cleaner](https://github.com/jameselks/nsw-property-sales-data-cleaner) (notes on licence wording)
- NSW Department of Communities and Justice: [Rent and Sales Report](https://dcj.nsw.gov.au/about-us/families-and-communities-statistics/housing-rent-and-sales.html)
- Western Australia: [Property statistics](https://www.wa.gov.au/service/natural-resources/land-valuation/property-statistics), Landgate [Property sales reports](https://www.landgate.wa.gov.au/land-and-property/property-ownership/property-sales-and-trends/property-sales-reports/), data.gov.au [Property Sales and Trends, WA](https://catalogue.data.infrastructure.gov.au/dataset/rdh-property-sales-and-trends-wa)
- Queensland: Open Data Portal [Property Sales data request](https://www.data.qld.gov.au/datarequest/comment/aa284a8d-946c-4251-85e1-0dc73306a7aa), QGSO [Residential development](https://www.qgso.qld.gov.au/statistics/theme/industry-development/residential-land-supply-development/residential-development) and [Copyright](https://www.qgso.qld.gov.au/copyright)

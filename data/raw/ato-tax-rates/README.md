# ATO tax rates

Individual income tax, HELP repayment, tax offset and Medicare levy rates for Australian residents, 2020–21 to 2026–27. These files were **extracted** from ATO web pages, not downloaded as files: the ATO publishes these rates only as web pages.

| File | What it is |
| --- | --- |
| `income-tax-rates.csv` | Resident income tax brackets |
| `help-repayment-rates.csv` | Compulsory HELP (study and training loan) repayment thresholds and rates |
| `low-middle-income-tax-offset.csv` | Low and middle income tax offset (LMITO), 2020–21 and 2021–22, its last year |
| `medicare-levy.csv` | Medicare levy rate |
| `help-indexation-rates.csv` | HELP indexation rate applied on 1 June each year, 2013–2026 |

## Sources

Retrieved on 2026-12-21. The `source` column in each file names the table on the page.

- [Tax rates – Australian residents](https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents)
- [Study and training support loans rates and repayment thresholds](https://www.ato.gov.au/tax-rates-and-codes/study-and-training-support-loans-rates-and-repayment-thresholds)
- [Low and middle income earner tax offsets](https://www.ato.gov.au/forms-and-instructions/low-and-middle-income-earner-tax-offsets)
- [Study and training loan indexation rates](https://www.ato.gov.au/tax-rates-and-codes/study-and-training-support-loans-indexation-rates) (retrieved 2026-12-21; the 2023 and 2024 rates are the revised ones)
- [What is the Medicare levy](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/what-is-the-medicare-levy)

**Licence:** © Australian Taxation Office for the Commonwealth of Australia. The [ATO copyright notice](https://www.ato.gov.au/about-ato/using-our-website/copyright-notice) allows the material to be copied, adapted and distributed, as long as nothing suggests the ATO endorses this project.

## How the files were extracted

1. Each page was saved as HTML and converted to text.
2. A short Python script wrote the values from each table to CSV. The script is not in the repository.
3. A second script checked that:
   - every threshold, rate and base amount in the CSVs appears in the matching table on the page;
   - each bracket's base amount equals the tax at the top of the bracket below, within $1;
   - the CSVs reproduce the ATO's worked examples: tax of $13,217 on $70,000 in 2021–22, LMITO of $1,275 on $45,000, and the HELP repayments for 2026–27. One ATO example (2024–25, $99,736 at 5.5%) shows $5,485.52, but the product is $5,485.48. The rate in the table is what this file uses.

The resident tax rates table for 2020–21 has no Medicare levy note. The levy has been 2% since 2014–15, and the ATO's Medicare levy page gives 2%.

## Columns

All amounts are whole Australian dollars, nominal. `income_year` is the financial year, written with a hyphen so it is easy to type as a key: `2021-22` means 1 July 2021 to 30 June 2022. The `source` column keeps the en dash, quoting the page. Each row applies from `income_from_aud` up to the next row's `income_from_aud`.

**`income-tax-rates.csv`:** tax = `base_aud` + `rate` × (taxable income − `over_aud`).

**`help-repayment-rates.csv`:** depends on `method`:

| `method` | Repayment |
| --- | --- |
| `nil` | None |
| `whole_income` | `rate` × repayment income (all years to 2024–25, and the top band from 2025–26) |
| `marginal` | `base_aud` + `rate` × (repayment income − `over_aud`) (from 2025–26) |

**`low-middle-income-tax-offset.csv`:** offset = `base_aud` + `rate` × (taxable income − `over_aud`), at most `max_aud`. The offset can only reduce tax to zero.

**`help-indexation-rates.csv`:** `indexation_year` is the calendar year whose 1 June the `rate` applies on. From 2023 the rate is the lower of CPI and WPI growth, and the 2023 and 2024 rates were cut retrospectively (from 7.1% and 4.7%).

**`medicare-levy.csv`:** `rate` × taxable income. Reductions for low incomes and the Medicare levy surcharge are not included: no reference teacher's income is low enough for a reduction, and the surcharge depends on private hospital cover, which is a modelling assumption.

## Not included

The low income tax offset ends at a taxable income of $66,667, below every reference teacher's pay, so it is left out.

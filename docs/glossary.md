# Glossary

Terms used in this project's data, method, code and documents. Terms are grouped by topic and listed alphabetically within each group. Where a term has a specific meaning in this project, that meaning is given.

## Property sales data

**Carried forward (`*`)**
: A flag in the Valuer-General's tables. There were no sales in the period, so an earlier median is repeated. It is not an observation for that period, and this project treats it as missing.

**Chattels**
: Movable items included in a sale, such as furniture. The Valuer-General's sale prices include any declared value of chattels.

**Composition (mix) of sales**
: The kinds of property sold in a period, such as large or small, new or old. A median can rise only because more expensive properties sold that year. The Valuer-General's medians do not adjust for this, so they are not "mix-adjusted".

**Fewer than 10 sales (`^`)**
: A flag in the Valuer-General's tables. The median is published but rests on fewer than 10 sales in that year or quarter, so it is unreliable.

**House**
: In the Valuer-General's data: a detached home, semi-detached, terrace or row house, or a flat or studio.

**Legacies and gifts**
: Transfers of property by inheritance or gift. They are excluded from the sales data, because they are not market sales.

**Locality**
: The Valuer-General's name for a suburb or town. Localities are gazetted, meaning officially named and bounded by the state.

**Median sale price**
: The middle price when all sales in a period are sorted from lowest to highest. Unlike the mean, it is not pulled up by a few very expensive sales.

**Metropolitan Melbourne**
: In the Valuer-General's data, the 31 metropolitan councils (listed in `docs/reference-documents.md`). The ABS area Greater Melbourne is similar but not identical.

**No value (`-`)**
: A mark in the Valuer-General's tables meaning no median is available. Empty cells mean the same.

**Notice of Acquisition (NOA)**
: A form every buyer of Victorian real estate must lodge within one month of buying. The State Revenue Office passes copies to the Valuer-General, and these are the source of the sales data.

**Off the plan**
: Buying a property before it is built. Settlement can take months or years, so these sales reach the data late.

**Preliminary**
: Figures for a recent period that are not yet complete, because some sales have not settled. The March quarter 2026 is about 93% complete, and the 2026 annual column is preliminary.

**Settlement**
: The day ownership passes to the buyer and the price is paid. It is often 30–120 days after the contract is signed.

**Unit**
: In the Valuer-General's data: strata units, villa units, townhouses, apartments, company-share units, investment flats and retirement village units.

**Valuer-General Victoria (VGV)**
: The Victorian statutory officer responsible for property valuation. Publishes the Victorian Property Sales Report (VPSR, quarterly) and A Guide to Property Values (annual).

**Vacant residential land**
: A block with no dwelling, sold for housing. Out of scope for this project.

## Census and geography

**ABS**
: Australian Bureau of Statistics.

**Census DataPack**
: ABS download files of Census tables for a chosen type of area, such as suburbs.

**Concordance**
: A lookup table that links one set of names or areas to another. Here, it links Valuer-General localities to ABS suburbs.

**G02**
: The Census 2021 table of medians and averages, including median weekly household income and median mortgage repayment.

**G38**
: The Census 2021 table of mortgage repayments by dwelling structure.

**Greater Melbourne (GCCSA)**
: The ABS boundary for the Melbourne labour market and housing area (Greater Capital City Statistical Area). Likely to be used to decide which suburbs count as Melbourne.

**Household income**
: The combined gross weekly income of everyone in a household, as reported in the Census. It covers all households, including renters and long-term owners, not only recent buyers.

**Local government area (LGA)**
: A council area, such as Darebin City.

**Perturbation**
: Small random changes the ABS makes to Census counts so that no one can be identified. It adds noise to figures for small areas.

**Suburbs and Localities (SAL)**
: The ABS area type closest to everyday suburb names. SAL names carry a qualifier when the same name appears elsewhere, such as "Hillside (Melton - Vic.)".

## Income, pay and money

**After-tax (net) income**
: Gross income minus income tax, the Medicare levy and HECS-HELP repayments. Used for saving and repayment calculations.

**Consumer Price Index (CPI)**
: The ABS measure of changes in the prices households pay. Used to turn nominal amounts into real amounts.

**Enterprise agreement**
: A registered agreement setting pay and conditions for a group of employees. Teacher pay in Victorian government schools comes from the Victorian Government Schools Agreement.

**Gross income**
: Income before tax. Census income is gross, so suburb matching uses gross teacher pay.

**HECS-HELP**
: The Australian Government loan for university fees. It is repaid through the tax system once income passes a threshold.

**Income band**
: In this project, ±10% of a reference teacher's gross weekly pay, used to choose suburbs whose median household income is comparable. See `docs/decisions.md` (2026-12-17).

**Nominal**
: Dollars as recorded at the time, with no adjustment for inflation.

**Pay scale**
: The steps of a salary range that a teacher moves along with experience.

**Real**
: Dollars adjusted for inflation to one base year, so different years can be compared.

**Wage Price Index (WPI)**
: The ABS measure of changes in pay rates for the same jobs over time. Used to roll 2021 incomes forward.

## Home buying and lending

**Borrowing capacity**
: The largest loan a lender would approve for a given income and expenses. In this project it is a secondary comparison with what people actually buy.

**Deposit**
: The part of the price paid from savings. Often 20%, but it can be as low as 5% with lenders mortgage insurance or a government scheme.

**Lenders mortgage insurance (LMI)**
: Insurance, paid for by the buyer, that protects the lender when the deposit is under 20%.

**Loan-to-value ratio (LVR)**
: The loan as a percentage of the property's value.

**Serviceability buffer**
: An extra margin lenders add to the interest rate when testing whether a borrower can repay. APRA has expected at least 3 percentage points since October 2021 (check the current setting before use).

**Stamp duty (land transfer duty)**
: The state tax paid when buying property. Victoria gives concessions to some first home buyers below set price thresholds.

## Method

**Association**
: Two things that move together. It does not show that one causes the other.

**Compound annual growth**
: The steady yearly rate that would turn a starting value into an ending value over a period. The Valuer-General's "Growth PA" column.

**Interest rate scenario**
: A chosen rate, such as low, historical average or recent peak, used to show a range of outcomes. A scenario is not a forecast.

**Parameter**
: A named assumption in code, such as the deposit share or the saving rate, that can be changed to test results.

**Roll-forward**
: Adjusting 2021 Census incomes to later years using the Wage Price Index, because there is no newer Census.

**Sensitivity analysis**
: Re-running results with different parameter values to show how much the answer depends on each assumption.

**Snapshot (2021)**
: Census 2021 incomes compared with 2020–2021 sale prices. The validated base for the project, because the incomes and prices come from the same period.

**Suburb matching**
: This project's core method: choosing suburbs whose Census household income falls in the teacher income band, then looking at what sells there.

**Usable median**
: A candidate rule in the exploratory notebook: a median that is a number and has neither the `^` nor the `*` flag. Not yet decided.

## Data and code

**Kernel**
: The running Python process that executes a notebook's cells. In VS Code, choose the project's `.venv` kernel.

**Lockfile (`uv.lock`)**
: A record of the exact version of every installed package, so the environment can be rebuilt identically.

**Long and wide formats**
: Wide format has one column per year, as in the Valuer-General's spreadsheets. Long format has one row per suburb, year and property type. Long format is easier to filter and join.

**nbstripout**
: A tool that removes outputs from notebooks when they are committed, so git keeps only code and text.

**Parquet**
: A compact file format for tables that keeps column types. Used for processed data.

**pre-commit**
: A tool that runs checks, such as nbstripout, automatically before each git commit.

**uv**
: The tool that manages Python versions, the project environment and packages for this project.

## Licences and conventions

**CC BY 4.0**
: Creative Commons Attribution 4.0 licence. The data can be reused and changed if the source is credited and changes are stated.

**Conventional Commits**
: A format for commit messages that starts with a type, such as `feat:`, `fix:` or `docs:`.

**SHA-256 checksum**
: A fingerprint of a file's exact contents. If one byte changes, the checksum changes. Used to show that raw files have not been edited. Listed in `data/SHA256SUMS`.

# Decisions

Architectural decisions, newest first. Each records the decision, why it was made and its trade-offs.

## 2026-12-23: Living costs come from a healthy-living budget standard, per household type

**Decision:** Living costs other than housing (`src/affordability/living_costs.py`) are set for each household type, not per adult. The main value is the healthy-living budget standard for low-paid working households, including its discretionary allowance (Social Policy Research Centre, UNSW, for the Department of Social Services, 2024): $577 a week for a single person and $1,023 for a couple, in 2025 dollars. The sensitivity range is the same standard without the discretionary allowance (low: $412 and $667) and what households with a reference person under 35 spent in the ABS Household Expenditure Survey 2015–16 (high: $743 and $1,566). A single person sharing a house uses the single amount. Each amount is kept in its source's prices and converted with the Melbourne CPI.

**Why:** The budget standard is recent (June quarter 2024 prices), built item by item and published for government, and its discretionary allowance covers the ordinary extras its focus groups found common, so it describes a modest life rather than the bare minimum. The lenders' benchmark (the Household Expenditure Measure) is subscription only. Both sources show a couple costs about 1.6–2.1 times a single person, not twice, because a couple shares household goods and, in the standard, one car. A per-adult amount would overstate a couple's costs against every source.

**Trade-offs:** The standard was built for low-paid households, and teachers earn more, so it may understate what teachers spend. The survey is from 2015–16, national, and describes all young households, not savers, so it probably overstates what a determined saver spends. Both are national, not Melbourne-specific. Living costs are assumed not to change with pay or age while saving. The sharing household's other costs (bills split between housemates) are not reduced.

## 2026-12-23: Rents come from the suburb group, then the LGA, then the region

**Decision:** Each Census suburb takes the new-lease median rent of the Rental Report suburb group that names it (`src/affordability/rents.py`). Group titles are split at hyphens into suburb names and matched to Census suburbs by name, with nine spellings fixed by hand (`GROUP_NAME_MATCHES`, for example "West St Kilda" is St Kilda West). "Yarra Ranges" names a council area, not a suburb, so it is not matched. A suburb in no group takes the median of its local government area (LGA), the one holding most of its area. Failing that, it takes its region's median. LGA and region medians are quarterly, so the four quarters to the chosen quarter are averaged, weighted by leases.

**Why:** The Rental Report builds its groups from gazetted localities, the same places the Census suburbs come from, but does not list which suburbs each group holds. Only suburbs actually named in a title can be placed with confidence. The 109 matched groups cover 166 of the 563 Greater Melbourne suburbs with households, holding about 61% of their households. The rest are mostly growth suburbs, such as Point Cook, Tarneit and Mernda, and suburbs inside ranges such as "Dromana-Portsea". The LGA is the closest geography with new-lease rents for them, and new-lease rents are what someone moving in pays. Every Greater Melbourne suburb with households gets a rent for each modelled dwelling.

**Trade-offs:** A group named after a range of suburbs probably includes the suburbs between them, which instead get their LGA's rent. LGA medians mix whole council areas, and outer LGAs such as Casey or Wyndham span very different suburbs. A lease-weighted mean of quarterly medians is not quite a moving annual median. For one-bedroom units, about 40–80 suburbs fall back to the region, because outer LGAs have too few leases. Against the 2021 Census median rent (all rented dwellings, any size), new-lease rents are 10–20% higher in the typical suburb and moderately correlated (0.45–0.61 for suburbs with at least 1,000 households). That is expected, because the Census counts long-running leases and public housing too.

## 2026-12-23: Suburbs that are rich in assets but low in income are tested by leaving them out

**Decision:** Income matching stays the main method. A sensitivity check drops matched suburbs with a high share of homes owned outright or of residents aged 65 and over (Census 2021 tables G37 and G04), and reports how prices and the time to save change. The thresholds will be named parameters, set when the check is built.

**Why:** Census income leaves out wealth. Suburbs where many residents own outright or are retired have low median incomes for their prices, so they can fall in a teacher's income band even though their prices are partly paid for with wealth. The model's teachers have none (see the entry on outside wealth). G37 and G04 describe the same Census suburbs, so the check needs no new concordance.

**Trade-offs:** Ownership and age are indirect signs of wealth. SEIFA's Index of Economic Resources and the ATO's postcode statistics (investment income, capital gains) are fuller measures, left as possible further checks. Matching couples against working couples (G57 and G58) would compare more like with like, but would rework the main method.

## 2026-12-23: Households have no wealth from outside their own pay

**Decision:** Every modelled household starts with no savings or assets and receives no family help, gifts or inheritance while saving or after buying (`STARTING_WEALTH = 0` in `src/affordability/household.py`). The deposit and buying costs come only from saving take-home pay. A non-zero amount is available for a sensitivity check only.

**Why:** The question is how long a teacher's own pay takes to buy a home. Family help is common but unevenly spread, and no open data describes how much teachers receive, so assuming any amount would mix an unknown into the result. Zero is the clear baseline that the results can be read against.

**Trade-offs:** Many first home buyers do get help, so the model overstates the time to save for those who do. The matched suburbs show what households at a teacher's income live in, and some of those households had wealth that teachers in the model do not (see the limitation on Census income).

## 2026-12-23: Take-home pay is taxed on each income year's actual pay, with later years on the latest rules

**Decision:** A teacher's monthly take-home pay (`src/affordability/incomes.py`) is gross pay up the scale less income tax, the Medicare levy and HELP repayments. Pay starts in the first whole month after the start date. Tax and HELP are worked out on the pay earned in each income year and spread over its months in proportion to pay. Income years after the latest in the ATO files (2026–27) use that year's rules. HELP indexation after the latest published rate (2026) is 2.5% (`FUTURE_HELP_INDEXATION`). A teacher with no graduation year has no HELP debt.

**Why:** Taxing the actual pay of each year matches what a tax return settles, so a graduate's first part-year (often five months, from February) is not taxed as if it were a full year's pay. Carrying the latest rules forward follows the HELP decision (2026-12-21) and avoids inventing future tax policy. The current HELP rule indexes debts by the lower of CPI and wage growth, and the model assumes inflation (2.5%) below wage growth (3%).

**Trade-offs:** Spreading tax by pay ignores the timing of pay-as-you-go withholding and refunds, which moves a few thousand dollars between months in the first year but not between years. Australian income tax thresholds are not indexed, so holding them fixed is realistic and future pay rises push teachers into higher brackets. HELP repayment thresholds are indexed each year, so holding them fixed slightly overstates future HELP repayments. Future tax cuts or HELP changes are not anticipated.

## 2026-12-23: Teachers progress one step each 1 May

**Decision:** A modelled teacher moves up one classroom teacher step each 1 May, from their starting step to 2-6 (`src/affordability/pay.py`), including the move from range 1 (1-5) to range 2 (2-1). The first step follows the agreement's six-month rule: a teacher who starts after 1 November first progresses on the second 1 May, so a graduate starting in late January reaches 1-2 about 15 months in and 2-6 about 10 years and 3 months in. `PROGRESSION_DELAY_YEARS` (0, tested at 1 and 2) holds back every step. After the last agreement rate (1 November 2029), pay rises by `WAGE_GROWTH` (3%) on each anniversary of it. Accelerated progression and the small lump sum paid on reaching 1-2 are left out.

**Why:** Progression is not automatic, but in practice almost every eligible teacher progresses. The minister told Parliament that 22–39 teachers a year did not progress in 2009–2012, out of nearly 41,000, and the Auditor-General found fewer than 1% were not recommended in 2009. The agreements set no quota, need written notice before 1 March to withhold a step, and progress everyone if the principal records no outcome. A 2013 attempt to make progression harder was followed by the no-quota clause in the 2017 agreement. The delay parameter stands in for the common ways a real career falls behind the scale: starting in casual relief teaching, which does not move a teacher up the scale, and unpaid leave that is not approved to count as service, such as a long parental leave. Details and sources are in `docs/data-sources.md`.

**Trade-offs:** No progression rates after 2012 were found, so current practice is assumed to match the earlier figures. How often the move to range 2 is held back is unknown. Part-time teachers are assumed to progress at the same pace, which is how the agreement reads but was not confirmed by the department's pages. Every teacher in the model works continuously from their start date. Results show a delayed career alongside the default.

## 2026-12-23: Save a 20% deposit month by month, then repay a standard 30-year loan

**Decision:** Each household is simulated month by month in nominal dollars (`src/affordability/household.py`), and results are reported in real 2025 dollars. While renting it saves take-home pay less rent and other living costs. It buys at the end of the first month its savings cover a 20% deposit (`DEPOSIT_SHARE`), stamp duty and other buying costs (`OTHER_BUYING_COSTS`, $3,000) at that month's price. It then repays the minimum on a 30-year principal and interest loan at each rate scenario (`src/affordability/mortgage.py`). The results are the time to save and the repayment as a share of take-home and gross pay. Teacher pay rises one step each 1 May to step 2-6, then with general wage growth (see the entry on progression above). Prices and rents grow at 3% a year (`PRICE_GROWTH`, `RENT_GROWTH`), and living costs and buying costs at 2.5% (`INFLATION`). Savings earn no interest by default (`SAVINGS_RATE_PCT`). The 5% Home Guarantee Scheme will be a second scenario once its rules and price caps are sourced.

**Why:** A variable-rate, principal and interest loan over 30 years with monthly repayments is the standard Australian home loan, so its minimum repayment is a comparable figure, and repayments above 30% of gross income are a common benchmark of mortgage stress. Mortgages are fixed in nominal dollars while pay rises, so a nominal simulation captures the falling real burden of repayments that a constant-price model would miss. A 20% deposit avoids lenders mortgage insurance, for which no public price data exists. Moving teachers up the scale follows the brief's salary growth along the pay scale. Growth of 3% keeps prices and rents in step with wages, the neutral case, and 2.5% is the middle of the RBA's inflation target.

**Trade-offs:** Every growth rate is an assumption, and price growth in particular changes the time to save a lot, so each is tested for sensitivity. Many borrowers repay faster than the minimum, which the model leaves out. The rate is held at one scenario for the whole loan, although variable rates move. Savings beyond the target are kept, not added to the deposit, and there is no limit on how far savings can fall below zero. Interest is charged at the annual rate / 12, as in ASIC's Moneysmart calculator, while lenders accrue it daily, a difference of cents. Without interest on savings, the time to save is slightly overstated.

## 2026-12-22: Real dollars are 2025 dollars; Census incomes roll forward from the September quarter 2021

**Decision:** A year's index value is the mean of its four quarters. A year without all four is refused, not estimated. Real values are stated in dollars of 2025 (`REAL_BASE_YEAR`). Census incomes are grown with the wage index from the September quarter 2021 (`CENSUS_QUARTER`, the quarter containing Census night, 10 August 2021) to the mean of the target year.

**Why:** The sales medians are calendar-year figures, so a calendar-year mean matches the period the sales span. 2025 is the latest complete year of both the indexes and the sales, and the base will not shift each time a new quarter is published. Starting the roll-forward from the Census quarter matches when incomes were reported.

**Trade-offs:** 2026 (one preliminary quarter of sales, three quarters of index) cannot be indexed until the December quarter is published. Mixing a quarterly start with an annual end means a Census income rolled forward to 2021 comes out slightly lower (0.4%) than reported. That year is not used: the 2021 snapshot uses Census incomes as reported. From September 2021 to 2025 the Victorian Wage Price Index grew 4.3% less than Melbourne prices, so rolled-forward incomes fall in real terms.

## 2026-12-21: Stamp duty follows the rules on the purchase date

**Decision:** Each modelled purchase pays the land transfer duty that applied on its date, for a first home buyer buying an established home to live in:

- general rates (contracts from 6 May 2008; the premium rate over $2 million from 1 July 2021);
- the principal place of residence concession, up to $550,000;
- for first home buyers before 1 July 2017, the 50% duty reduction (from 1 September 2014), up to $600,000. Smaller reductions applied from 2011, but the sales data starts in 2015;
- from 1 July 2017, no duty up to $600,000 and a reduced amount up to $750,000;
- the temporary waiver of 25% for established homes up to $1 million, for contracts from 25 November 2020 to 30 June 2021, applied after the other concessions.

Off-the-plan concessions, the 2021–22 City of Melbourne concession, foreign purchaser duty and pensioner concessions are not modelled. The sale price is taken as the dutiable value. The SRO publishes its rates as sentences, so the rules are extracted into two CSVs in `data/raw/sro-land-transfer-duty/` and checked against the Duties Act and the SRO's worked examples, as with the ATO rates.

**Why:** Teachers saving their first deposit are first home buyers, and duty is a large upfront cost that the concessions change sharply around the teacher-band price range. Using the rules of each date keeps the 2021 snapshot and the roll-forward accurate, as with tax and HELP.

**Trade-offs:** First home buyer status assumes neither partner has owned a home. The model treats every sale as an established home, which understates the relief on new units bought off the plan. The 2020–21 waiver was temporary, so the 2021 snapshot is shown with it, and its effect is stated.

## 2026-12-21: Interest rate scenarios come from RBA table F6 and the cash rate

**Decision:** The three interest rate scenarios use the average rate on new owner-occupier variable loans (RBA table F6, from July 2019):

- **low:** the lowest F6 rate;
- **recent peak:** the highest F6 rate;
- **historical average:** the mean cash rate target since July 2004 (table A2) plus the mean F6 margin over the cash rate.

The start of the average (`AVERAGE_FROM`) is a named parameter. Every scenario ends at F6's last month, using the cash rate at the end of each month. The values are calculated from the files (`src/affordability/rates.py`), not typed in.

**Why:** F6 shows the rates borrowers actually pay, and it is published under a licence that allows the data to be committed and shown. The RBA's longer history of bank rates (table F5) is CANSTAR data, which needs CANSTAR's permission to reproduce. F6 is too short for a historical average on its own, so the cash rate carries the history and F6 supplies the margin. With F6 to October 2026 this gives 5.47% (a mean cash rate of 3.29% plus a mean margin of 2.18 points), close to F5's discounted variable average since July 2004 (5.8%), which is used only as a check.

**Trade-offs:** The margin over the cash rate is assumed constant, but it ranged from 1.6 to 2.8 percentage points even within 2019–2026. The average depends on the start date: from January 1996 it is 6.03%, from January 2010 4.75% and from January 2015 4.32%. Month-end cash rates understate the margin in a month when the rate rose late, such as September 2026 (1.6 points). Rates are scenarios, not forecasts.

## 2026-12-21: Prices use Melbourne CPI; incomes roll forward with the Victorian Wage Price Index

**Decision:** Real values use the quarterly all groups CPI for Melbourne. The roll-forward of 2021 Census incomes uses the Wage Price Index for Victoria, all sectors (`WPI_SERIES`). The Victorian public sector index is kept as a sensitivity check.

**Why:** Melbourne CPI matches where the costs fall, and the quarterly series covers every year the model needs (the monthly one starts in 2024). Census income describes everyone living in a suburb, who work across all sectors, so the all-sector index fits better than the public sector one. Teachers' own pay comes from their agreements, not from an index.

**Trade-offs:** The Wage Price Index holds the mix of jobs fixed, so it leaves out promotions, changes in hours and changes in who lives in a suburb. Rolled-forward incomes are estimates, and are labelled as such.

## 2026-12-21: Older HELP thresholds and fees come from the Parliamentary Library chronology

**Decision:** HELP repayment thresholds for 2010–11 to 2019–20 and education fees for 2010–2018 are extracted from the Parliamentary Library's HELP chronology (2021) into `data/raw/aph-higher-education-chronology/help-repayment-rates.csv` and `student-contribution-amounts.csv`. The ATO file stays the source from 2020–21. `tax.load_rates` takes the older file as an optional second source and refuses any year that appears in both. The paper's 2017 and 2018 fees replace the university copies.

**Why:** The ATO and the department no longer publish these years on their current pages, and the archived pages could not be reached. The paper compiles them from those official sources in one place, with page numbers to cite. Its 2019–2020 fees and 2020–21 thresholds match the official figures, apart from one typo, which supports trusting the older years. Keeping the two threshold files separate keeps each one traceable to a single source.

**Trade-offs:** The paper is a secondary source with a no-derivatives licence, so the PDF is not committed and only the facts are extracted. Its one typo (in 2020–21) shows that transcription errors are possible in the years without an official check. HELP indexation before 2013 and the pre-2010 education rate are still missing, so the debt of a teacher who began study before 2010 cannot yet be built.

## 2026-12-21: HELP debt is built from course fees and tracked under each year's rules

**Decision:** A teacher's HELP debt is the maximum student contribution for four years of full-time education study (a Bachelor of Education), indexed each 1 June. The balance is then tracked year by year in `src/affordability/help_debt.py`: repayments under the rules of each income year (the whole-income method to 2024–25, marginal from 2025–26), the 20% cut on 1 June 2025 before indexation, and no repayment once the balance reaches zero. Each reference teacher is simulated from their graduation year. Future years will carry the latest rules forward.

**Why:** No public data gives HELP debts by occupation, but course fees are published each year, so a teacher's debt can be built from what their degree cost. This also captures the 2021 Job-ready Graduates change, which cut education fees by about 40%. Using the rules of each year keeps the 2021 snapshot accurate.

**Trade-offs:** The debt assumes full-time study at the maximum fee, with no voluntary repayments, no other HELP debt and no income above the threshold while studying. A three-year degree followed by a two-year Master of Teaching costs more and is left for a sensitivity check. The 2017 and 2018 fees come from university copies of the official amounts. Repayments are credited after the following 1 June indexation, as the ATO does, but in yearly steps. Simulating experienced teachers from graduation needs fees, HELP thresholds and teacher pay from before 2017–2020, which are not yet sourced.

## 2026-12-21: Tax rates are extracted to CSV, like the teacher pay rates

**Decision:** ATO income tax, HELP repayment, tax offset and Medicare levy rates for 2020–21 to 2026–27 are extracted from ATO web pages into CSVs in `data/raw/ato-tax-rates/`. A README there gives the source pages, the extraction steps, the checks and the columns. The CSVs are checksummed like the other raw files, and the tax module will read them.

**Why:** The ATO publishes these rates only as web pages, so there is no file to store as downloaded. CSVs keep the rates visible and citable, separate from the code, and match how the teacher pay rates are handled. Saving the pages themselves would mean storing and parsing 0.5–0.8 MB of website layout per page. Hard-coding the rates would hide data inside the code.

**Trade-offs:** This adds a second exception to "raw files are stored as downloaded". The extraction script is not kept, so accuracy rests on the recorded checks: every value was found on its page, and the files reproduce the ATO's worked examples.

## 2026-12-21: Rent and living costs while saving for a deposit

**Decision:** Savings are modelled as a budget: after-tax income − rent − other living costs. Rent is the new-lease median from the Homes Victoria Rental Report, in the suburbs matched to each reference teacher, with the 2021 Census median rent as a cross-check. Three renting households:

- single, living alone: a one-bedroom unit;
- single, sharing: an equal share of a three-bedroom house (`HOUSEMATES = 3`, the teacher included);
- couple: a two-bedroom unit.

Other living costs are a fixed weekly amount, indexed by CPI over time, tested at low, middle and high values. (Set per household type, not per adult, and sourced on 2026-12-23: see that entry.)

**Why:** Rent is a renter's largest cost while saving, so a fixed saving rate would hide its effect. Renting in the matched suburbs keeps the renting and buying stories in the same places. Sharing is common for early-career teachers and roughly halves a single person's rent, so leaving it out would overstate how long saving takes. New-lease rents are what someone moving now pays, and the quarterly series supports the roll-forward. A fixed amount is more transparent than a share of income, and living costs rise less than proportionally with pay. The usual benchmark, the Household Expenditure Measure, is not openly available.

**Trade-offs:** The Rental Report uses groups of suburbs, so it needs a concordance to Census suburbs. The living cost figure is an assumption, not an observation, so its sensitivity has to be shown. Sharing assumes equal shares and ignores bills split differently.

## 2026-12-17: Which teachers and households are modelled

**Decision:** Three reference teachers on the classroom teacher scale: graduate (step 1-1), mid-career (2-1) and top of scale (2-6). Each is modelled as a single income and as a couple of two teachers on the same step. All four combinations of household (single, couple) and property type (house, unit) are calculated. The write-up leads with single and unit, and couple and house. Single and house is shown as a contrast.

**Why:** Fixed career points build in salary growth along the pay scale and give a simple chart. Calculating every combination costs nothing extra, because the matched suburbs depend only on income. Calculating them all avoids assuming the finding (for example, that a single teacher cannot afford a house).

**Trade-offs:** Three steps leave out the leading teacher and learning specialist scales. A couple of two teachers is a simplification: many teachers' partners work in other jobs.

## 2026-12-17: Income band of ±10% of gross pay, with at least 20 suburbs

**Decision:** A reference teacher's band is ±10% of their gross weekly pay on Census night (`BAND_WIDTH = 0.10`), tested at 5% and 15%. Suburbs are matched on gross income. The deposit and repayment model uses after-tax income, including HECS where relevant. A group's suburb-matched results are reported only if its band holds at least 20 Greater Melbourne suburbs (`MIN_SUBURBS = 20`). Otherwise the group gets the borrowing capacity comparison only.

**Why:** The Census reports gross household income, so matching must use gross pay to compare like with like. A narrow band per career point gives tighter, more comparable suburb sets than one band across the whole scale ($1,381–$2,071 a week, about half of Melbourne's suburbs). Few suburbs have a median household income above about $3,000 a week, so the mid-career and top-of-scale couples match only 9 and 1 suburbs at ±10%, too few for a typical price. A fixed minimum makes the cut-off a rule, not a judgement.

**Trade-offs:** At ±10% only the graduate couple has suburb-matched results. At ±15% the mid-career couple reaches 20 and returns, so couple results depend on the band width, and the sensitivity check must say so. That two teachers out-earn the median household in almost every suburb is itself reported as a finding.

## 2026-12-16: Localities sharing a Census suburb stay separate

**Decision:** When several sales localities match one Census suburb (MOUNT MARTHA, BALCOMBE and OSBORNE all match Mount Martha), each locality stays its own row with its own prices and takes the household income of the Census suburb that contains it.

**Why:** Medians from separate series cannot be combined into a true median, and averaging them would need sale counts and an approximation. Keeping only the main series would discard sales from areas that can price quite differently (Osborne's house median was about $1.2 million against Mount Martha's $1.5 million). The data stays as published, with no imputation.

**Trade-offs:** The income describes the whole Census suburb, not the sub-locality. The 19 affected Melbourne suburbs count more than once in citywide summaries. Both are stated as limitations in `docs/suburb-matching.md`.

## 2026-12-15: Matching sales localities to Census suburbs

**Decision:** Match by council in brackets, then by unique name, plus a hand-checked `MANUAL_MATCHES` mapping in `src/affordability/geography.py`. Localities that still don't match are left out of the matching analysis and listed in `docs/suburb-matching.md`.

**Why:** 770 of 803 localities match by rule. Most of the rest are areas the Valuer-General reports separately but the ABS does not treat as suburbs (Kew North, Westgarth). Guessing their Census suburb from the name would be wrong for some. Keeping the manual matches in code means a test catches a mistyped code.

**Trade-offs:** Until they are matched by hand, the 33 unmatched localities (about 4%) are missing from the analysis. A sub-area matched to its parent suburb gives that suburb two price series to reconcile.

## 2026-12-15: Greater Melbourne is the ABS boundary, by majority of area

**Decision:** "Melbourne" means the ABS Greater Capital City Statistical Area for Greater Melbourne. A Census suburb straddling the boundary counts as Melbourne if more than half its area is inside.

**Why:** It is the standard definition and lines up with the Census. Only 7 Victorian suburbs straddle the boundary, and only 2 of them have sales data (Lang Lang is in, Longwarry is out).

**Trade-offs:** The ABS boundary is wider than the Valuer-General's 31 metropolitan councils, so it includes some peri-urban suburbs. Area is a rough rule for the 7 boundary suburbs, but they barely affect the results.

## 2026-12-15: Cleaning tidies and flags; the analysis filters

**Decision:** The cleaned tables in `data/processed/` keep every row and add flags (`low_sales`, `carried_forward`, `preliminary`; missing Census values as nulls). Choices such as leaving out medians from fewer than 10 sales, or suburbs with few households, are named parameters in the analysis.

**Why:** CLAUDE.md asks for every assumption to be a named parameter with its sensitivity shown. Filtering during cleaning would hide those choices and make sensitivity checks harder.

**Trade-offs:** The analysis code has to apply the filters every time, so the defaults need to be clear and shared.

## 2026-12-15: One folder per source in `data/raw/`

**Decision:** Raw files go in `data/raw/<publisher>-<dataset>/` under their original names. The one exception is the teacher pay rates table extracted from the schools agreements, which sits beside its source PDFs with a README describing the extraction. Code writes Parquet to `data/processed/`, which is not committed. There is no `interim/` folder. The layout is described in `data/README.md`.

**Why:** A flat `data/raw/` mixed four publishers, generic file names (`source.txt`) and committed and ignored files. Source folders make each file's origin obvious and let `.gitignore` work by folder. Processed files are rebuilt from raw data, so committing them risks copies that are out of date with the code.

**Trade-offs:** Paths are longer, and moving the files meant updating the notebook and docs once. Keeping the pay rates in `raw/` puts them next to their source, but it means `raw/` is not purely downloaded files. Anyone who wants the processed data has to run the code. Files for the site go in `outputs/` instead.

## 2026-12-15: Large and unlicensed raw files are not committed

**Decision:** Files over 5 MB (the ABS allocation files) and files without an open licence (the schools agreement PDFs) stay out of the repository. `docs/data-sources.md` gives each one's URL, and `data/SHA256SUMS` its checksum. Only the needed CSVs and metadata from the Census DataPack are committed, unchanged. Teacher pay rates are extracted into `data/raw/vic-schools-agreements/teacher-pay-rates.csv`, which cites the agreement and clause for each rate.

**Why:** Large files bloat the repository's history permanently. The agreements show Crown copyright with no reuse terms stated, but the pay rates in them are facts.

**Trade-offs:** Rerunning the full analysis means downloading some files first. The pay CSV was copied from the PDFs, so it was checked against each agreement's stated pay rises.

## 2026-12-14: Melbourne only

**Decision:** Use Victorian data for Melbourne only. Do not add Sydney, Perth or Brisbane.

**Why:** None of them has free, openly licensed suburb sale prices like Victoria's. See `docs/other-cities-data.md`.

**Trade-offs:** No comparison between cities.

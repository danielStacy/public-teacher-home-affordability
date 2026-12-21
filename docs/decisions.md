# Decisions

Architectural decisions, newest first. Each records the decision, why it was made and its trade-offs.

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

Other living costs are a fixed weekly amount per adult, indexed by CPI over time (`LIVING_COSTS_WEEKLY`), tested at low, middle and high values.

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

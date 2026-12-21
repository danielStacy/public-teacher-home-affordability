# Parliamentary Library HELP chronology

C Ey, *The Higher Education Loan Program (HELP) and related loans: a chronology*, Research Paper Series 2020–21, Parliamentary Library, Parliament of Australia, updated 23 March 2021.

| File | Committed | What it is |
| --- | --- | --- |
| `help-chronology.pdf` | No | The paper as downloaded (32 pages). Its licence does not allow adapted copies, so it is kept out of the repository |
| `help-repayment-rates.csv` | Yes | HELP repayment thresholds and rates, 2010–11 to 2019–20, **extracted** from Appendix B |

The paper also supplies the 2010–2018 education fees in `../education-student-contributions/student-contribution-amounts.csv` (Appendix A).

## Source

- **Page:** https://www.aph.gov.au/About_Parliament/Parliamentary_departments/Parliamentary_Library/Research/Chronologies/2020-21/HigherEducation
- **Retrieved:** 2026-12-21, saved by hand (the site refuses automated downloads)
- **Licence:** © Commonwealth of Australia, CC BY-NC-ND 3.0 Australia. The extracted figures are ATO and Department of Education facts that the paper compiles (its sources: the ATO's repayment threshold pages, archived ATO pages and StudyAssist). They are cited to the paper here.

## How `help-repayment-rates.csv` was extracted

1. Appendix B (pp. 26–28) was converted to text with `pdftotext -layout`.
2. A short Python script turned each year's row into bands. The appendix gives the **highest** income for each rate, except the top rate, which starts at the level shown. So each band in the CSV starts $1 above the previous band's highest income.
3. Checks:
   - every threshold in the CSV, or $1 less, appears in the appendix;
   - within each year, thresholds and rates rise together;
   - the appendix's 2020–21 column matches the ATO's own 2020–21 table, except one figure: the appendix shows the 8% band ending at $114,707, where the ATO shows $114,809. This looks like a typo in the paper. The ATO file is used for 2020–21 onwards, so the CSV stops at 2019–20.
   - The 2018–19 and 2019–20 minimum thresholds ($51,957 and $45,881) match figures quoted on ATO pages.

The columns are the same as `../ato-tax-rates/help-repayment-rates.csv` (see that folder's README). Every row uses the `whole_income` method: before 2025–26 the rate applied to the whole repayment income. In 2010–11 to 2017–18 the lowest rate was 4%; the 2% and 1% rates start in 2018–19 and 2019–20.

## Not included

- Teachers who started study before 2010 paid a lower education rate for life (the paper's "national priorities" column; education to 2009). No modelled teacher who needs it is covered by the other data yet, so it is left out.
- HELP indexation rates before 2013 are not in the paper.

# Student contribution amounts for education

The most a university could charge a Commonwealth supported student for one year of full-time study (1 EFTSL) in education, 2010–2027, for students who started from 2010. Used to build a teacher's HELP debt from the cost of their degree. The amounts were **extracted** from the documents listed below; those documents are not committed.

| File | What it is |
| --- | --- |
| `student-contribution-amounts.csv` | One row per calendar year |

## Sources

Retrieved on 2026-12-21.

- **2019–2027:** Department of Education, "Indexed rates" for each year, linked from [Funding clusters and indexed rates](https://www.education.gov.au/higher-education-loan-program/approved-hep-information/funding-clusters-and-indexed-rates). Each amount was checked against the text of that year's PDF.
- **2010–2018:** Parliamentary Library, *The Higher Education Loan Program (HELP) and related loans: a chronology* (2021), Appendix A, p. 23, Band 1 (see `../aph-higher-education-chronology/`). Its 2019 and 2020 figures match the department's documents exactly.

The 2017 and 2018 rows first came from university copies (QUT's 2017 fee tables and the University of Adelaide's history page). Both match the Parliamentary Library figures, which replace them.

**Licence:** Department of Education content is © Commonwealth of Australia, CC BY 4.0. The 2010–2018 figures are facts compiled in a CC BY-NC-ND paper and cited to it.

## Columns

| Column | Meaning |
| --- | --- |
| `year` | Calendar year of study |
| `max_student_contribution_aud` | Maximum student contribution for 1 EFTSL of education, nominal dollars |
| `funding_group` | The cluster or band education belonged to that year. Education moved under the Job-ready Graduates reforms in 2021, and its fee fell by about 40% |
| `source_document` | Where the amount came from |
| `official` | `true` for a government publication (the department or the Parliamentary Library) |

## Notes

- Students who started before 2010 paid a lower education rate for life (a "national priority" until 2009). A teacher at step 2-6 in 2021 graduated around 2010, so this would matter if that teacher were simulated. It is not included.
- Universities may charge less than the maximum, but in practice charge the maximum.

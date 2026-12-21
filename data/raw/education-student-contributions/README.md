# Student contribution amounts for education

The most a university could charge a Commonwealth supported student for one year of full-time study (1 EFTSL) in education, 2017–2027. Used to build a teacher's HELP debt from the cost of their degree. The amounts were **extracted** from the documents listed below; those documents are not committed.

| File | What it is |
| --- | --- |
| `student-contribution-amounts.csv` | One row per calendar year |

## Sources

Retrieved on 2026-12-21.

- **2019–2027 (official):** Department of Education, "Indexed rates" for each year, linked from [Funding clusters and indexed rates](https://www.education.gov.au/higher-education-loan-program/approved-hep-information/funding-clusters-and-indexed-rates). Each amount was checked against the text of that year's PDF.
- **2017 (university copy):** QUT, 2017 handbook fee tables (`quthb17-fees-tables.pdf`), Band 1: $6,349. Corroborated by the 2017 band range quoted by NATSEM ([The Conversation](https://theconversation.com/natsem-models-the-impact-of-help-changes-77095)).
- **2018 (university copy):** University of Adelaide, [Historical student contributions](https://adelaide.edu.au/students/student-services/finances/commonwealth-supported-students/historical-student-contributions/), Band 1: $6,444.

No official department document for 2017 or 2018 could be found online (the Internet Archive was also unavailable on the day). The `official` column marks these two rows `false`. The same University of Adelaide page gives 2019 as $6,556, where the official figure is $6,566, so its 2018 figure may carry a similar small error. Replace both rows if an official copy turns up.

**Licence:** Department of Education content is © Commonwealth of Australia, licensed under CC BY 4.0 unless otherwise noted. The two university figures are single facts quoted from public pages, cited above.

## Columns

| Column | Meaning |
| --- | --- |
| `year` | Calendar year of study |
| `max_student_contribution_aud` | Maximum student contribution for 1 EFTSL of education, nominal dollars |
| `funding_group` | The cluster or band education belonged to that year. Education moved under the Job-ready Graduates reforms in 2021, and its fee fell by about 40% |
| `source_document` | Where the amount came from |
| `official` | `true` for the department's own document, `false` for a university copy |

## Notes

- Students who started before 2010 paid a lower education rate for life. A teacher at step 2-6 in 2021 graduated around 2010, so this matters if that cohort is simulated. It is not included yet.
- Universities may charge less than the maximum, but in practice charge the maximum.

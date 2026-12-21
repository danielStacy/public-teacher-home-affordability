# Victorian Government Schools Agreements

| File | Committed | What it is |
| --- | --- | --- |
| `vgsa-2013.pdf`, `VGSA-2017.pdf`, `vgsa-2022.pdf`, `vgsa-2026.pdf` | No | The agreements as downloaded. No open licence is stated. URLs are in [`docs/data-sources.md`](../../../docs/data-sources.md) and checksums in [`data/SHA256SUMS`](../../SHA256SUMS) |
| `teacher-pay-rates.csv` | Yes | Teacher pay rates **extracted** from the four PDFs. Not downloaded as-is |

## How `teacher-pay-rates.csv` was extracted

Extracted from Schedule 1, clause 1.2 (teacher class) of each agreement: the 2017, 2022 and 2026 agreements on 2026-12-15, the 2013 agreement on 2026-12-21.

1. Each PDF was converted to text with `pdftotext -layout` (poppler 25.03.0).
2. A short Python script read the clause 1.2 tables and wrote one row per step per effective date: 347 rows (273 from 2017–2026, 74 from 2013). The script is not in the repository.
3. The script checked that:
   - every step from 1-1 to 3-2 was found in each agreement;
   - pay rises with each step, in every column;
   - no step's pay falls over time;
   - the 2017 rises match clause 8(2) of that agreement (1.5% each April, 1.75% each October) and the 2022 rises match clause 8(1) (1% every six months), within $2 for rounding. The 2026 agreement gives its rises only in the tables, so they could not be checked this way;
   - the range 3 tables for leading teachers and learning specialists are identical.
4. Individual values were also compared against the PDF text by hand.

### The 2013 agreement

The 2013 PDF is the Fair Work Commission's copy: a scan with a text layer added by text recognition, with the approval decision as page 1. Clause 1.2 is on printed page 42 (page 43 of the PDF).

- **Checked against the scan:** the text layer was compared by eye with the page image for every column of steps 1-1, 1-2, 2-6, 3-1 and 3-2. Elsewhere in Schedule 1 (the principal class tables) the text layer has errors, so each new extraction from this PDF should be checked against the image.
- **Checked against the 2017 agreement:** the 1 August 2015 rates × 1.0325 (the 3.25% rise in clause 8 of the 2017 agreement) give the 1 April 2017 rates for all 13 steps, within $1. This also confirms there was no rise between August 2015 and April 2017.
- **Commencement column:** dated 2013-07-10, the day the agreement began to operate (from the approval decision).
- **Leading teachers:** on 1 February 2014 range 3 changed from three steps (3-1 to 3-3) to two. Only the new steps 3-1 and 3-2 are kept, from 2014-02-01, because the old steps do not line up with the later agreements. There were no learning specialists in 2013.
- The 2013 agreement states its rises only in the tables, so they could not be checked against a clause.

## Columns

| Column | Meaning |
| --- | --- |
| `agreement` | `VGSA 2013`, `VGSA 2017`, `VGSA 2022` or `VGSA 2026` |
| `classification` | `classroom teacher` (steps 1-1 to 2-6), `leading teacher or learning specialist` (steps 3-1 and 3-2, which have the same rates), or `leading teacher` (steps 3-1 and 3-2 in 2013) |
| `step` | Salary subdivision, for example `1-1` (graduate) or `2-6` (top classroom step) |
| `effective_from` | Date in the table heading. Rates apply from the first pay period on or after this date |
| `annual_salary_aud` | Annual salary in whole dollars, as printed in the agreement (nominal, not adjusted for inflation) |
| `source` | Where the rate is in the agreement |

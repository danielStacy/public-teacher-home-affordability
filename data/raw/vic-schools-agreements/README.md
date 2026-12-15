# Victorian Government Schools Agreements

| File | Committed | What it is |
| --- | --- | --- |
| `VGSA-2017.pdf`, `vgsa-2022.pdf`, `vgsa-2026.pdf` | No | The agreements as downloaded. No open licence is stated. URLs are in [`docs/data-sources.md`](../../../docs/data-sources.md) and checksums in [`data/SHA256SUMS`](../../SHA256SUMS) |
| `teacher-pay-rates.csv` | Yes | Teacher pay rates **extracted** from the three PDFs. This is the only file in `data/raw/` that was not downloaded as-is |

## How `teacher-pay-rates.csv` was extracted

Extracted on 2026-12-15 from Schedule 1, clause 1.2 (teacher class) of each agreement.

1. Each PDF was converted to text with `pdftotext -layout` (poppler 25.03.0).
2. A short Python script read the clause 1.2 tables and wrote one row per step per effective date: 13 steps across 21 dates, 273 rows. The script is not in the repository.
3. The script checked that:
   - every step from 1-1 to 3-2 was found in each agreement;
   - pay rises with each step, in every column;
   - no step's pay falls over time;
   - the 2017 rises match clause 8(2) of that agreement (1.5% each April, 1.75% each October) and the 2022 rises match clause 8(1) (1% every six months), within $2 for rounding. The 2026 agreement gives its rises only in the tables, so they could not be checked this way;
   - the range 3 tables for leading teachers and learning specialists are identical.
4. Individual values were also compared against the PDF text by hand.

## Columns

| Column | Meaning |
| --- | --- |
| `agreement` | `VGSA 2017`, `VGSA 2022` or `VGSA 2026` |
| `classification` | `classroom teacher` (steps 1-1 to 2-6) or `leading teacher or learning specialist` (steps 3-1 and 3-2, which have the same rates) |
| `step` | Salary subdivision, for example `1-1` (graduate) or `2-6` (top classroom step) |
| `effective_from` | Date in the table heading. Rates apply from the first pay period on or after this date |
| `annual_salary_aud` | Annual salary in whole dollars, as printed in the agreement (nominal, not adjusted for inflation) |
| `source` | Where the rate is in the agreement |

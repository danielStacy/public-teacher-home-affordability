"""A teacher's step and gross pay over time, moving up the classroom teacher scale.

Progression follows the Victorian Government Schools Agreements (clause 13(3); see
docs/decisions.md, 2026-12-23):

- Steps change on 1 May, the start of the common progression cycle.
- A teacher needs six months' service at a step in the cycle to progress, so one who starts
  after 1 November first progresses on the second 1 May after starting. A graduate starting
  in late January moves to 1-2 about 15 months in.
- Every eligible teacher is assumed to progress each year, as about 99.8% did in 2009–2012,
  including the move from range 1 (1-5) to range 2 (2-1), until step 2-6.
- PROGRESSION_DELAY_YEARS holds back every step by whole years, standing in for a start in
  casual relief teaching or a career break, neither of which counts as service.

The lump sum paid on reaching 1-2 to teachers who started between November and April is left
out (at most about $1,000). After the last agreement rate, pay rises by WAGE_GROWTH on
each anniversary of it.
"""

from datetime import date

import pandas as pd

from affordability import bands

CLASSROOM_STEPS = ["1-1", "1-2", "1-3", "1-4", "1-5", "2-1", "2-2", "2-3", "2-4", "2-5", "2-6"]
PROGRESSION_MONTH = 5  # steps change on 1 May
LATEST_START_MONTH_DAY = (11, 1)  # starting after 1 November misses the coming 1 May
PROGRESSION_DELAY_YEARS = 0
WAGE_GROWTH = 0.03  # a year, after the last agreement rate; the same as household.PRICE_GROWTH


def first_progression(start: date) -> date:
    """The first 1 May on which a teacher who started on `start` can progress."""
    year = start.year if start.month < PROGRESSION_MONTH else start.year + 1
    if start > date(year - 1, *LATEST_START_MONTH_DAY):
        year += 1
    return date(year, PROGRESSION_MONTH, 1)


def step_on(start: date, start_step: str, on: date, delay_years: int = PROGRESSION_DELAY_YEARS) -> str:
    """The step held on `on` by a teacher who started at `start_step` on `start`."""
    if start_step not in CLASSROOM_STEPS:
        raise ValueError(f"{start_step} is not a classroom teacher step")
    if on < start:
        raise ValueError(f"{on} is before the teacher started ({start})")
    first = first_progression(start)
    first = first.replace(year=first.year + delay_years)
    progressions = 0 if on < first else on.year - first.year + (on >= date(on.year, PROGRESSION_MONTH, 1))
    index = min(CLASSROOM_STEPS.index(start_step) + progressions, len(CLASSROOM_STEPS) - 1)
    return CLASSROOM_STEPS[index]


def salary(pay_rates: pd.DataFrame, step: str, on: date, wage_growth: float = WAGE_GROWTH) -> float:
    """Annual salary for a step on a date. After the step's last agreement rate, pay rises
    by `wage_growth` on each anniversary of that rate, as agreement rises come in steps."""
    last = pay_rates.loc[pay_rates["step"] == step, "effective_from"].max()
    base = bands.salary_on(pay_rates, step, on)
    if pd.isna(last) or pd.Timestamp(on) <= last:
        return float(base)
    rises = on.year - last.year - ((on.month, on.day) < (last.month, last.day))
    return base * (1 + wage_growth) ** rises


def monthly_gross(
    pay_rates: pd.DataFrame,
    start: date,
    start_step: str,
    months: pd.PeriodIndex,
    delay_years: int = PROGRESSION_DELAY_YEARS,
    wage_growth: float = WAGE_GROWTH,
) -> pd.DataFrame:
    """One teacher's step and gross pay for each month, taken on the month's first day."""
    rows = []
    for month in months:
        first_day = month.start_time.date()
        step = step_on(start, start_step, max(first_day, start), delay_years)
        rows.append({"step": step, "gross": salary(pay_rates, step, first_day, wage_growth) / 12})
    return pd.DataFrame(rows, index=months)

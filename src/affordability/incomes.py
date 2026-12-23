"""A teacher's monthly take-home pay: gross pay up the scale, less income tax, the Medicare
levy and HELP repayments under each income year's rules.

Conventions (docs/decisions.md, 2026-12-23):

- Pay starts in the first whole month on or after the start date.
- Tax and HELP are worked out on the pay actually earned in each income year (1 July to
  30 June), then spread over that year's months in proportion to pay. A graduate's first
  part-year is taxed on its few months of pay, as their tax return would settle it.
- Years after the last year in the files use that year's rules (`extend_rules`). Future
  HELP indexation is FUTURE_HELP_INDEXATION: the rule indexes by the lower of CPI and wage
  growth, and household.INFLATION is below pay.WAGE_GROWTH.
- A teacher with no `graduation_year` has no HELP debt.
"""

from dataclasses import replace
from datetime import date

import pandas as pd

from affordability import help_debt, household, pay, tax

FUTURE_HELP_INDEXATION = min(household.INFLATION, pay.WAGE_GROWTH)


def _start_year(income_year: str) -> int:
    return int(income_year[:4])


def _income_year_key(start_year: int) -> str:
    return f"{start_year}-{str(start_year + 1)[-2:]}"


def _carry_forward(table: pd.DataFrame, until: int) -> pd.DataFrame:
    """Copy the latest income year's rows to each later income year up to `until`."""
    latest = max(table["income_year"], key=_start_year)
    rows = table[table["income_year"] == latest]
    copies = [rows.assign(income_year=_income_year_key(year)) for year in range(_start_year(latest) + 1, until + 1)]
    return pd.concat([table, *copies], ignore_index=True)


def extend_rules(
    tax_rates: tax.TaxRates,
    help_rates: help_debt.HelpRates,
    until: int,
    future_indexation: float = FUTURE_HELP_INDEXATION,
) -> tuple[tax.TaxRates, help_debt.HelpRates]:
    """Rules for every income year up to the one starting in `until`. The tax offset is not
    carried forward: it ended in 2021-22."""
    extended_tax = replace(
        tax_rates,
        income_tax=_carry_forward(tax_rates.income_tax, until),
        help_repayment=_carry_forward(tax_rates.help_repayment, until),
        medicare_levy=_carry_forward(tax_rates.medicare_levy, until),
    )
    last = int(help_rates.indexation.index.max())
    future = pd.Series(future_indexation, index=range(last + 1, until + 2))  # indexation on 1 June
    extended_help = replace(help_rates, indexation=pd.concat([help_rates.indexation, future]))
    return extended_tax, extended_help


def _first_pay_month(start: date) -> pd.Period:
    month = pd.Period(start, freq="M")
    return month if start.day == 1 else month + 1


def teacher_income(
    tax_rates: tax.TaxRates,
    help_rates: help_debt.HelpRates,
    pay_rates: pd.DataFrame,
    start: date,
    start_step: str,
    months: pd.PeriodIndex,
    graduation_year: int | None = None,
    delay_years: int = pay.PROGRESSION_DELAY_YEARS,
    wage_growth: float = pay.WAGE_GROWTH,
) -> pd.DataFrame:
    """One teacher's step, gross pay and take-home pay for each month in `months`.

    Pay is simulated from the start date to the end of the last income year in `months`,
    so each year is taxed on its whole income and HELP is tracked from graduation.
    """
    first = _first_pay_month(start)
    last_year = _start_year(tax.income_year(months[-1].start_time.date()))
    earning = pd.period_range(first, pd.Period(f"{last_year + 1}-06", freq="M"), freq="M")
    monthly = pay.monthly_gross(pay_rates, start, start_step, earning, delay_years, wage_growth)
    monthly["income_year"] = [tax.income_year(m.start_time.date()) for m in earning]
    annual = monthly.groupby("income_year")["gross"].sum()

    tax_rates, help_rates = extend_rules(tax_rates, help_rates, last_year)
    years = pd.DataFrame([tax.after_tax_income(tax_rates, y, g, has_help_debt=False) for y, g in annual.items()])
    years.index = annual.index
    years["help_repayment"] = 0.0
    if graduation_year is not None:
        balance = help_debt.track_balance(tax_rates, help_rates, graduation_year, annual.to_dict())
        years["help_repayment"] = balance.set_index("income_year")["repayment"].reindex(years.index).fillna(0.0)
    years["after_tax"] -= years["help_repayment"]

    parts = ["income_tax", "tax_offset", "medicare_levy", "help_repayment", "after_tax"]
    share = monthly["gross"] / monthly["income_year"].map(annual)
    result = monthly[["step", "gross"]].copy()
    for part in parts:
        result[part] = monthly["income_year"].map(years[part]) * share
    result = result.reindex(months)
    result["step"] = result["step"].fillna("not started")
    return result.fillna(0.0)

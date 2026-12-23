"""Weekly living costs other than housing, for a single person or a couple (docs/decisions.md,
2026-12-23).

The figures are kept in their sources' own prices and converted with the Melbourne CPI, so
the amounts for any year are calculated, not typed in:

- middle (the main value): the healthy-living budget standard for low-paid households with
  its discretionary allowance (Naidoo, Bradbury and Sawrikar 2024, Social Policy Research
  Centre for the Department of Social Services, Tables 14 and 16, June quarter 2024 prices);
- low: the same budget without the discretionary allowance;
- high: what households with a reference person under 35 spent on goods and services other
  than current housing costs (ABS Household Expenditure Survey 2015-16, Table 9.1).

A single person sharing a house uses the single amount: their share of rent already carries
the main saving from sharing.
"""

import pandas as pd

from affordability import indexes

LIVING_COSTS_SCENARIO = "middle"

# Budget standard, $ a week at June quarter 2024 prices, excluding housing. Singles: the
# average of the female and male full-time budgets. Couples: dual earner, no children.
BUDGET_STANDARD_QUARTER = pd.Period("2024Q2", freq="Q")
BUDGET_ESSENTIALS = {"single": 401, "couple": 649}  # "Total (excl. discretionary and housing)"
BUDGET_DISCRETIONARY = {"single": 161, "couple": 347}  # "Discretionary"

# Household Expenditure Survey, $ a week over 2015-16: total goods and services less current
# housing costs (selected dwelling), reference person aged under 35.
SURVEY_QUARTERS = pd.period_range("2015Q3", "2016Q2", freq="Q")
SURVEY_SPENDING = {"single": 849.06 - 283.66, "couple": 1572.06 - 380.55}  # lone person; couple only

SOURCE_AMOUNTS = {
    "low": (BUDGET_ESSENTIALS, [BUDGET_STANDARD_QUARTER]),
    "middle": ({h: BUDGET_ESSENTIALS[h] + BUDGET_DISCRETIONARY[h] for h in BUDGET_ESSENTIALS}, [BUDGET_STANDARD_QUARTER]),
    "high": (SURVEY_SPENDING, list(SURVEY_QUARTERS)),
}


def weekly(household: str, year: int, cpi: pd.Series, scenario: str = LIVING_COSTS_SCENARIO) -> float:
    """Living costs a week for `household` ("single" or "couple") in dollars of calendar `year`."""
    if scenario not in SOURCE_AMOUNTS:
        raise ValueError(f"unknown living costs scenario {scenario!r}; expected one of {sorted(SOURCE_AMOUNTS)}")
    amounts, source_quarters = SOURCE_AMOUNTS[scenario]
    if household not in amounts:
        raise ValueError(f"unknown household {household!r}; expected one of {sorted(amounts)}")
    annual = indexes.annual(cpi)
    if year not in annual.index:
        raise ValueError(f"series {cpi.name} has no complete calendar year for {year}")
    return amounts[household] * annual[year] / cpi[source_quarters].mean()

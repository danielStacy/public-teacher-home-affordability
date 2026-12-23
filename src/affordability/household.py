"""One household saving for a deposit while renting, then buying with a 30-year loan.

The simulation runs month by month in nominal dollars (docs/decisions.md, 2026-12-23):

- The household starts with no wealth of its own and receives none: no family help, gifts,
  inheritance or other assets (STARTING_WEALTH).
- Each month the household saves its take-home pay less rent and other living costs.
  Savings can fall, and below zero they act as debt; there is no borrowing limit.
- It buys at the end of the first month its savings cover the deposit, stamp duty and other
  buying costs at that month's price. Savings beyond that are kept, not added to the deposit.
- It then repays the 30-year minimum. The result is the time to save and the repayment as a
  share of pay, not a pay-off time.

Prices, rents and living costs start at the values given for the first month and grow
monthly at the annual rates below. Each is an assumption, tested for sensitivity.
"""

from collections.abc import Callable
from datetime import date

import pandas as pd

from affordability import mortgage

DEPOSIT_SHARE = 0.20  # no lenders mortgage insurance at 20%
OTHER_BUYING_COSTS = 3_000  # conveyancing and registration fees at the start; grows with INFLATION
PRICE_GROWTH = 0.03  # a year, nominal: prices keep pace with wages
RENT_GROWTH = 0.03  # a year, nominal
INFLATION = 0.025  # a year: the middle of the RBA's 2-3% target band; living costs grow at this rate
SAVINGS_RATE_PCT = 0.0  # interest on savings, after tax, per cent per annum
STARTING_WEALTH = 0.0  # no family help, gifts, inheritance or other assets, then or later
WEEKS_PER_MONTH = 365 / 7 / 12

DutyOn = Callable[[float, date], float]  # (price, contract date) -> duty


def _grown(start: float, annual_rate: float, months: pd.Index) -> pd.Series:
    return pd.Series(start * (1 + annual_rate) ** (months / 12), index=months)


def saving_path(
    income: pd.DataFrame,
    price: float,
    rent_weekly: float,
    living_weekly: float,
    duty_on: DutyOn,
    deposit_share: float = DEPOSIT_SHARE,
    other_buying_costs: float = OTHER_BUYING_COSTS,
    price_growth: float = PRICE_GROWTH,
    rent_growth: float = RENT_GROWTH,
    inflation: float = INFLATION,
    savings_rate_pct: float = SAVINGS_RATE_PCT,
    starting_wealth: float = STARTING_WEALTH,
) -> pd.DataFrame:
    """One row per month of `income`, with what was saved and what buying would cost.

    `income` is indexed by month (pandas Period) and holds the household's monthly `gross`
    and `after_tax` pay. `price`, `rent_weekly` and `living_weekly` apply to its first month;
    `living_weekly` is for the whole household.
    """
    if not isinstance(income.index, pd.PeriodIndex) or income.index.freqstr != "M":
        raise ValueError("income must be indexed by month")
    elapsed = pd.Index(range(len(income)))
    path = pd.DataFrame(index=income.index)
    path["after_tax"] = income["after_tax"].to_numpy()
    path["rent"] = _grown(rent_weekly * WEEKS_PER_MONTH, rent_growth, elapsed).to_numpy()
    path["living"] = _grown(living_weekly * WEEKS_PER_MONTH, inflation, elapsed).to_numpy()
    path["saved"] = path["after_tax"] - path["rent"] - path["living"]

    monthly_interest = savings_rate_pct / 100 / mortgage.MONTHS_PER_YEAR
    balance, balances = starting_wealth, []
    for saved in path["saved"]:
        balance = balance * (1 + monthly_interest) + saved
        balances.append(balance)
    path["savings"] = balances

    path["price"] = _grown(price, price_growth, elapsed).to_numpy()
    path["deposit"] = path["price"] * deposit_share
    path["duty"] = [duty_on(p, month.end_time.date()) for p, month in zip(path["price"], path.index)]
    path["other_costs"] = _grown(other_buying_costs, inflation, elapsed).to_numpy()
    path["needed"] = path["deposit"] + path["duty"] + path["other_costs"]
    return path


def buy(path: pd.DataFrame, income: pd.DataFrame, rate_pct: float) -> dict:
    """The purchase in the first month savings cover what is needed, with its loan.

    Returns `bought: False` if that never happens within the path.
    """
    ready = path.index[path["savings"] >= path["needed"]]
    if len(ready) == 0:
        return {"bought": False, "months_saving": None, "month": None}
    month = ready[0]
    row = path.loc[month].astype(float)
    loan = row["price"] - row["deposit"]
    repayment = mortgage.monthly_repayment(loan, rate_pct)
    return {
        "bought": True,
        "month": month,
        "months_saving": int(path.index.get_loc(month)) + 1,
        "price": row["price"],
        "deposit": row["deposit"],
        "duty": row["duty"],
        "other_costs": row["other_costs"],
        "savings": row["savings"],
        "loan": loan,
        "rate_pct": rate_pct,
        "repayment": repayment,
        "repayment_share_after_tax": repayment / float(income.loc[month, "after_tax"]),
        "repayment_share_gross": repayment / float(income.loc[month, "gross"]),
    }

"""After-tax income for an Australian resident, from the ATO rates in data/raw/ato-tax-rates/.

Assumptions (each a named parameter):
- Taxable income is the gross salary: no deductions or salary sacrifice. HELP
  repayment income is the same amount, as no reference teacher has the other
  items (fringe benefits, investment losses, reportable super) that would add to it.
- The Medicare levy surcharge is not modelled, which assumes private hospital
  cover where the income is above the surcharge threshold.
"""

from dataclasses import dataclass
from datetime import date
from pathlib import Path

import pandas as pd

HAS_HELP_DEBT = True  # whether HELP repayments are taken out of pay


@dataclass(frozen=True)
class TaxRates:
    income_tax: pd.DataFrame
    help_repayment: pd.DataFrame
    lmito: pd.DataFrame
    medicare_levy: pd.DataFrame


def load_rates(folder: Path, older_help_repayment: Path | None = None) -> TaxRates:
    """Rates from the ATO folder. `older_help_repayment` adds HELP thresholds for earlier
    years from another source; it must not repeat any year the ATO file has."""
    help_repayment = pd.read_csv(folder / "help-repayment-rates.csv")
    if older_help_repayment is not None:
        older = pd.read_csv(older_help_repayment)
        repeated = set(older["income_year"]) & set(help_repayment["income_year"])
        if repeated:
            raise ValueError(f"HELP repayment years in both files: {sorted(repeated)}")
        help_repayment = pd.concat([older, help_repayment], ignore_index=True)
    return TaxRates(
        income_tax=pd.read_csv(folder / "income-tax-rates.csv"),
        help_repayment=help_repayment,
        lmito=pd.read_csv(folder / "low-middle-income-tax-offset.csv"),
        medicare_levy=pd.read_csv(folder / "medicare-levy.csv"),
    )


def income_year(on: date) -> str:
    """Financial year containing a date, written as in the ATO files: 2021-22."""
    start = on.year if on.month >= 7 else on.year - 1
    return f"{start}-{str(start + 1)[-2:]}"


def _band(table: pd.DataFrame, year: str, income: float) -> pd.Series | None:
    """The row that applies to `income` in `year`, or None if the year has no rows."""
    rows = table[table["income_year"] == year]
    if rows.empty:
        return None
    return rows[rows["income_from_aud"] <= income].sort_values("income_from_aud").iloc[-1]


def _require(row: pd.Series | None, what: str, year: str) -> pd.Series:
    if row is None:
        raise ValueError(f"no {what} rates for {year}")
    return row


def income_tax(rates: TaxRates, year: str, taxable_income: float) -> float:
    """Tax on taxable income, before offsets and the Medicare levy."""
    row = _require(_band(rates.income_tax, year, taxable_income), "income tax", year)
    return row["base_aud"] + row["rate"] * (taxable_income - row["over_aud"])


def lmito(rates: TaxRates, year: str, taxable_income: float) -> float:
    """Low and middle income tax offset. Zero in years after 2021-22."""
    row = _band(rates.lmito, year, taxable_income)
    if row is None:
        return 0.0
    return min(row["base_aud"] + row["rate"] * (taxable_income - row["over_aud"]), row["max_aud"])


def medicare_levy(rates: TaxRates, year: str, taxable_income: float) -> float:
    levy = rates.medicare_levy[rates.medicare_levy["income_year"] == year]
    if levy.empty:
        raise ValueError(f"no Medicare levy rate for {year}")
    return levy["rate"].iloc[0] * taxable_income


def help_repayment(rates: TaxRates, year: str, repayment_income: float) -> float:
    """Compulsory HELP repayment. Before 2025-26 the rate applies to the whole income."""
    row = _require(_band(rates.help_repayment, year, repayment_income), "HELP repayment", year)
    if row["method"] == "whole_income":
        return row["rate"] * repayment_income
    if row["method"] == "marginal":
        return row["base_aud"] + row["rate"] * (repayment_income - row["over_aud"])
    return 0.0


def after_tax_income(
    rates: TaxRates,
    year: str,
    gross_income: float,
    has_help_debt: bool = HAS_HELP_DEBT,
) -> dict[str, float]:
    """Annual take-home pay and its parts for one person.

    The tax offset can only reduce income tax to zero; it does not reduce the
    Medicare levy or HELP repayments.
    """
    tax = income_tax(rates, year, gross_income)
    offset = min(lmito(rates, year, gross_income), tax)
    levy = medicare_levy(rates, year, gross_income)
    help_paid = help_repayment(rates, year, gross_income) if has_help_debt else 0.0
    return {
        "gross": gross_income,
        "income_tax": tax,
        "tax_offset": offset,
        "medicare_levy": levy,
        "help_repayment": help_paid,
        "after_tax": gross_income - tax + offset - levy - help_paid,
    }

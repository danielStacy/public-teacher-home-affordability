"""Monthly take-home pay checked against the annual tax and HELP functions it is built from."""

from datetime import date
from pathlib import Path

import pandas as pd
import pytest

from affordability import help_debt, incomes, pay, tax

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
TAX_RATES = tax.load_rates(RAW / "ato-tax-rates", RAW / "aph-higher-education-chronology" / "help-repayment-rates.csv")
HELP_RATES = help_debt.load_help_rates(
    RAW / "education-student-contributions" / "student-contribution-amounts.csv",
    RAW / "ato-tax-rates" / "help-indexation-rates.csv",
)
# Flat pay with no wage growth, so each year's income is easy to work out:
# $90,000 at 1-1, $96,000 at 1-2 and $100,000 at every later step.
FLAT_PAY = pd.DataFrame(
    {
        "step": pay.CLASSROOM_STEPS,
        "effective_from": pd.Timestamp("2015-01-01"),
        "annual_salary_aud": [90_000, 96_000] + [100_000] * (len(pay.CLASSROOM_STEPS) - 2),
    }
)


def months(first: str, last: str) -> pd.PeriodIndex:
    return pd.period_range(first, last, freq="M")


def income(start: date, step: str, first: str, last: str, graduation_year: int | None = None) -> pd.DataFrame:
    return incomes.teacher_income(
        TAX_RATES, HELP_RATES, FLAT_PAY, start, step, months(first, last), graduation_year, wage_growth=0.0
    )


def test_rules_carry_forward_from_the_latest_year():
    extended_tax, extended_help = incomes.extend_rules(TAX_RATES, HELP_RATES, until=2030)
    latest = TAX_RATES.income_tax[TAX_RATES.income_tax["income_year"] == "2026-27"].drop(columns="income_year")
    future = extended_tax.income_tax[extended_tax.income_tax["income_year"] == "2030-31"].drop(columns="income_year")
    assert future.reset_index(drop=True).equals(latest.reset_index(drop=True))
    assert extended_help.indexation[2027] == incomes.FUTURE_HELP_INDEXATION == 0.025
    assert extended_help.indexation[2031] == 0.025
    assert extended_help.indexation[2026] == HELP_RATES.indexation[2026]
    assert len(extended_tax.lmito) == len(TAX_RATES.lmito)


def test_a_whole_year_matches_the_annual_calculation():
    path = income(date(2022, 7, 1), "2-6", "2022-07", "2023-06")  # top of the scale, so pay stays flat
    annual = tax.after_tax_income(TAX_RATES, "2022-23", 100_000, has_help_debt=False)
    assert path["gross"].iloc[0] == pytest.approx(100_000 / 12)
    assert path["after_tax"].iloc[0] == pytest.approx(annual["after_tax"] / 12)
    assert path["income_tax"].iloc[0] == pytest.approx(annual["income_tax"] / 12)


def test_first_part_year_is_taxed_on_pay_actually_earned():
    # Starts 30 January 2023: paid from February, so 2022-23 income is 5 x 7,500 = 37,500.
    path = income(date(2023, 1, 30), "1-1", "2023-01", "2023-06")
    annual = tax.after_tax_income(TAX_RATES, "2022-23", 37_500, has_help_debt=False)
    assert path.loc[pd.Period("2023-01", freq="M"), "step"] == "not started"
    assert path.loc[pd.Period("2023-01", freq="M"), "after_tax"] == 0
    assert path["after_tax"].sum() == pytest.approx(annual["after_tax"])


def test_tax_is_spread_in_proportion_to_pay_after_a_step():
    # Starts 1 July 2022: 1-2 from 1 May 2023, so 2022-23 income is 10 x 7,500 + 2 x 8,000.
    path = income(date(2022, 7, 1), "1-1", "2022-07", "2023-06")
    annual = tax.after_tax_income(TAX_RATES, "2022-23", 91_000, has_help_debt=False)
    assert path["step"].iloc[-1] == "1-2"
    assert path["after_tax"].sum() == pytest.approx(annual["after_tax"])
    assert path["after_tax"].iloc[-1] / path["after_tax"].iloc[0] == pytest.approx(8_000 / 7_500)


def test_help_repayments_follow_the_tracked_balance():
    start, graduation = date(2022, 1, 31), 2021
    path = income(start, "1-1", "2022-02", "2026-06", graduation)
    by_year = path.groupby([tax.income_year(m.start_time.date()) for m in path.index])[["gross", "help_repayment"]].sum()
    balance = help_debt.track_balance(TAX_RATES, HELP_RATES, graduation, by_year["gross"].to_dict())
    balance = balance.set_index("income_year")
    by_year = by_year["help_repayment"]
    assert by_year["2023-24"] == pytest.approx(balance.loc["2023-24", "repayment"])
    assert by_year["2023-24"] > 0
    deductions = path["help_repayment"] + path["income_tax"] + path["medicare_levy"] - path["tax_offset"]
    assert (path["after_tax"] + deductions - path["gross"]).abs().max() == pytest.approx(0, abs=1e-6)


def test_no_graduation_year_means_no_help_debt():
    path = income(date(2022, 7, 1), "1-1", "2022-07", "2023-06")
    assert (path["help_repayment"] == 0).all()


def test_future_years_use_the_latest_rules():
    path = income(date(2030, 7, 1), "2-6", "2031-01", "2031-01")  # top of the scale, so pay stays flat
    annual = tax.after_tax_income(TAX_RATES, "2026-27", 100_000, has_help_debt=False)
    assert path["after_tax"].iloc[0] == pytest.approx(annual["after_tax"] / 12)

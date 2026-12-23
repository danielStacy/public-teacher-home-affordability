"""Small households with round numbers, so each expected value can be worked by hand."""

import pandas as pd
import pytest

from affordability import household, mortgage

NO_GROWTH = {"price_growth": 0.0, "rent_growth": 0.0, "inflation": 0.0}
RENT_1000_A_MONTH = 1_000 / household.WEEKS_PER_MONTH  # weekly rent that is $1,000 a month


def NO_DUTY(price, on):
    return 0.0


def income(after_tax: float = 5_000, gross: float = 7_000, months: int = 120) -> pd.DataFrame:
    index = pd.period_range("2025-01", periods=months, freq="M")
    return pd.DataFrame({"gross": gross, "after_tax": after_tax}, index=index)


def run(pay: pd.DataFrame, price=500_000, rent_weekly=0.0, living_weekly=0.0, duty_on=NO_DUTY, **kwargs):
    settings = NO_GROWTH | kwargs
    return household.saving_path(pay, price, rent_weekly, living_weekly, duty_on, **settings)


def test_savings_accumulate_after_rent_and_living_costs():
    path = run(income(), rent_weekly=RENT_1000_A_MONTH, living_weekly=RENT_1000_A_MONTH / 2)
    assert path["saved"].iloc[0] == pytest.approx(5_000 - 1_000 - 500)
    assert path["savings"].iloc[3] == pytest.approx(4 * 3_500)


def test_buys_in_the_first_month_savings_cover_what_is_needed():
    # Needed: 20% of 500,000 + 3,000 = 103,000. At 5,000 a month: 20 months is 100,000, 21 is 105,000.
    pay = income()
    result = household.buy(run(pay), pay, rate_pct=5.5)
    assert result["bought"]
    assert result["months_saving"] == 21
    assert result["month"] == pd.Period("2026-09", freq="M")
    assert result["savings"] == pytest.approx(105_000)


def test_loan_and_repayment_shares():
    pay = income()
    result = household.buy(run(pay), pay, rate_pct=5.5)
    assert result["loan"] == pytest.approx(400_000)
    assert result["repayment"] == pytest.approx(mortgage.monthly_repayment(400_000, 5.5))
    assert result["repayment_share_after_tax"] == pytest.approx(result["repayment"] / 5_000)
    assert result["repayment_share_gross"] == pytest.approx(result["repayment"] / 7_000)


def test_duty_is_charged_at_the_month_end_price():
    calls = []

    def duty_on(price, on):
        calls.append((price, on))
        return 20_000.0

    path = run(income(months=3), duty_on=duty_on, price_growth=0.12)
    assert calls[0] == (500_000, pd.Timestamp("2025-01-31").date())
    assert path["needed"].iloc[0] == pytest.approx(100_000 + 20_000 + 3_000)
    assert path["price"].iloc[2] == pytest.approx(500_000 * 1.12 ** (2 / 12))


def test_growth_compounds_monthly_from_the_first_month():
    path = run(income(months=13), rent_weekly=RENT_1000_A_MONTH, price_growth=0.06, rent_growth=0.04)
    assert path["price"].iloc[0] == pytest.approx(500_000)
    assert path["price"].iloc[12] == pytest.approx(530_000)
    assert path["rent"].iloc[12] == pytest.approx(1_040)


def test_savings_interest_compounds_monthly():
    path = run(income(months=2), savings_rate_pct=12.0)
    assert path["savings"].iloc[1] == pytest.approx(5_000 * 1.01 + 5_000)


def test_savings_can_fall():
    path = run(income(months=2), rent_weekly=RENT_1000_A_MONTH * 6)
    assert path["savings"].iloc[1] == pytest.approx(-2_000)


def test_not_bought_within_the_path():
    pay = income(months=12)
    result = household.buy(run(pay), pay, rate_pct=5.5)
    assert result == {"bought": False, "months_saving": None, "month": None}


def test_income_must_be_monthly():
    pay = income().reset_index(drop=True)
    with pytest.raises(ValueError, match="indexed by month"):
        run(pay)


def test_no_starting_wealth_by_default():
    path = run(income(months=1))
    assert household.STARTING_WEALTH == 0
    assert path["savings"].iloc[0] == pytest.approx(5_000)


def test_starting_wealth_as_a_sensitivity():
    path = run(income(months=1), starting_wealth=20_000)
    assert path["savings"].iloc[0] == pytest.approx(25_000)

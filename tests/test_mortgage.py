"""Expected values are worked by hand from the annuity formula, shown in each comment."""

import pytest

from affordability import mortgage


def test_repayment_matches_the_standard_example():
    # $500,000 at 6% over 30 years: 500,000 x 0.005 / (1 - 1.005^-360)
    assert mortgage.monthly_repayment(500_000, 6.0) == pytest.approx(2_997.75, abs=0.01)


def test_repayment_at_zero_interest_is_principal_over_months():
    assert mortgage.monthly_repayment(360_000, 0.0) == pytest.approx(1_000)


def test_shorter_term_costs_more_each_month():
    assert mortgage.monthly_repayment(500_000, 6.0, years=25) > mortgage.monthly_repayment(500_000, 6.0)


def test_minimum_repayment_clears_the_loan_in_the_term():
    repayment = mortgage.monthly_repayment(400_000, 5.5)
    assert mortgage.balance_after(400_000, 5.5, repayment, 360) == pytest.approx(0, abs=1e-6)
    assert mortgage.balance_after(400_000, 5.5, repayment, 0) == pytest.approx(400_000)


def test_balance_after_one_year():
    # Month by month: owe x 1.005 - 2,997.75, twelve times.
    owed = 500_000.0
    for _ in range(12):
        owed = owed * 1.005 - 2_997.75
    assert mortgage.balance_after(500_000, 6.0, 2_997.75, 12) == pytest.approx(owed)


def test_balance_after_at_zero_interest():
    assert mortgage.balance_after(360_000, 0.0, 1_000, 60) == pytest.approx(300_000)


def test_total_interest():
    # 2,997.75 x 360 - 500,000, from the unrounded repayment
    assert mortgage.total_interest(500_000, 6.0) == pytest.approx(579_190.95, abs=0.01)

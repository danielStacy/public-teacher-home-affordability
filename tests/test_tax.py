"""Expected values are the ATO's worked examples, except where noted."""

from datetime import date
from pathlib import Path

import pytest

from affordability import tax

RATES_FOLDER = Path(__file__).resolve().parents[1] / "data" / "raw" / "ato-tax-rates"
RATES = tax.load_rates(RATES_FOLDER)


@pytest.mark.parametrize(
    "on, expected",
    [(date(2021, 8, 10), "2021-22"), (date(2021, 6, 30), "2020-21"), (date(2021, 7, 1), "2021-22")],
)
def test_income_year(on, expected):
    assert tax.income_year(on) == expected


@pytest.mark.parametrize("income, expected", [(18_200, 0), (45_000, 5_092), (70_000, 13_217), (92_000, 20_367)])
def test_income_tax_2021_22(income, expected):
    assert tax.income_tax(RATES, "2021-22", income) == pytest.approx(expected)


def test_income_tax_2024_25_stage_three_rates():
    # $135,000 is the top of the 30% bracket from 2024–25: $4,288 + 30% of $90,000
    assert tax.income_tax(RATES, "2024-25", 135_000) == pytest.approx(31_288)


@pytest.mark.parametrize("income, expected", [(30_000, 675), (45_000, 1_275), (70_000, 1_500), (92_000, 1_440), (130_000, 0)])
def test_lmito_2021_22(income, expected):
    assert tax.lmito(RATES, "2021-22", income) == pytest.approx(expected)


def test_lmito_2020_21_maximum():
    assert tax.lmito(RATES, "2020-21", 72_058) == pytest.approx(1_080)


def test_lmito_is_zero_after_it_ended():
    assert tax.lmito(RATES, "2022-23", 70_000) == 0


@pytest.mark.parametrize(
    "year, income, expected",
    [
        ("2026-27", 86_380, 2_527.80),
        ("2026-27", 137_064, 10_276.99),
        ("2026-27", 254_780, 25_478),
        ("2026-27", 60_000, 0),
        # The ATO example shows $5,485.52; 5.5% of $99,736 is $5,485.48.
        ("2024-25", 99_736, 5_485.48),
    ],
)
def test_help_repayment(year, income, expected):
    assert tax.help_repayment(RATES, year, income) == pytest.approx(expected)


def test_after_tax_income_offset_cannot_go_below_zero_tax():
    parts = tax.after_tax_income(RATES, "2021-22", 20_000, has_help_debt=False)
    assert parts["income_tax"] == pytest.approx(342)  # 19% of $1,800
    assert parts["tax_offset"] == pytest.approx(342)  # capped at the tax, not the full $675


def test_after_tax_income_graduate_teacher_2021_22():
    # Not an ATO example: built from the parts above for a step 1-1 salary.
    parts = tax.after_tax_income(RATES, "2021-22", 72_058, has_help_debt=True)
    expected_tax = 5_092 + 0.325 * (72_058 - 45_000)
    assert parts["income_tax"] == pytest.approx(expected_tax)
    assert parts["tax_offset"] == pytest.approx(1_500)
    assert parts["medicare_levy"] == pytest.approx(0.02 * 72_058)
    assert parts["help_repayment"] == pytest.approx(0.04 * 72_058)  # $68,530–$72,641 band
    assert parts["after_tax"] == pytest.approx(72_058 - expected_tax + 1_500 - 0.02 * 72_058 - 0.04 * 72_058)


def test_after_tax_income_without_help_debt():
    with_debt = tax.after_tax_income(RATES, "2021-22", 72_058, has_help_debt=True)
    without = tax.after_tax_income(RATES, "2021-22", 72_058, has_help_debt=False)
    assert without["help_repayment"] == 0
    assert without["after_tax"] - with_debt["after_tax"] == pytest.approx(with_debt["help_repayment"])


def test_missing_year_raises():
    with pytest.raises(ValueError):
        tax.income_tax(RATES, "2019-20", 50_000)

"""Progression dates follow the agreement's 1 May cycle and six-month rule, worked by hand."""

from datetime import date

import pandas as pd
import pytest

from affordability import pay

PAY_RATES = pd.DataFrame(
    {
        "step": ["1-1", "1-2", "1-1", "1-2"],
        "effective_from": pd.to_datetime(["2025-01-01", "2025-01-01", "2026-01-01", "2026-01-01"]),
        "annual_salary_aud": [80_000, 84_000, 82_000, 86_100],
    }
)


@pytest.mark.parametrize(
    "start, first",
    [
        (date(2025, 1, 28), date(2026, 5, 1)),  # late January: three months in the first cycle
        (date(2024, 11, 1), date(2025, 5, 1)),  # exactly six months before 1 May
        (date(2024, 11, 2), date(2026, 5, 1)),  # one day short
        (date(2024, 7, 15), date(2025, 5, 1)),
        (date(2025, 5, 1), date(2026, 5, 1)),  # starting on 1 May
    ],
)
def test_first_progression(start, first):
    assert pay.first_progression(start) == first


def test_graduate_steps_each_1_may():
    start = date(2025, 1, 28)
    assert pay.step_on(start, "1-1", date(2026, 4, 30)) == "1-1"
    assert pay.step_on(start, "1-1", date(2026, 5, 1)) == "1-2"
    assert pay.step_on(start, "1-1", date(2027, 4, 30)) == "1-2"
    assert pay.step_on(start, "1-1", date(2027, 5, 1)) == "1-3"


def test_range_1_to_range_2_and_the_top_of_the_scale():
    start = date(2025, 1, 28)
    assert pay.step_on(start, "1-1", date(2030, 5, 1)) == "2-1"  # fifth progression
    assert pay.step_on(start, "1-1", date(2035, 5, 1)) == "2-6"  # tenth, about 10 years 3 months in
    assert pay.step_on(start, "1-1", date(2045, 5, 1)) == "2-6"


def test_top_of_scale_teacher_stays():
    assert pay.step_on(date(2021, 2, 1), "2-6", date(2030, 1, 1)) == "2-6"


def test_delay_holds_back_every_step():
    start = date(2025, 1, 28)
    assert pay.step_on(start, "1-1", date(2026, 5, 1), delay_years=1) == "1-1"
    assert pay.step_on(start, "1-1", date(2027, 5, 1), delay_years=1) == "1-2"
    assert pay.step_on(start, "1-1", date(2036, 5, 1), delay_years=1) == "2-6"


def test_step_on_refuses_bad_input():
    with pytest.raises(ValueError, match="not a classroom teacher step"):
        pay.step_on(date(2025, 1, 1), "3-1", date(2026, 1, 1))
    with pytest.raises(ValueError, match="before the teacher started"):
        pay.step_on(date(2025, 1, 1), "1-1", date(2024, 1, 1))


def test_salary_uses_agreement_rates_then_grows():
    assert pay.salary(PAY_RATES, "1-1", date(2025, 6, 1)) == 80_000
    assert pay.salary(PAY_RATES, "1-1", date(2026, 1, 1)) == 82_000
    # Last rate 1 January 2026: held for a year, then one rise on each anniversary.
    assert pay.salary(PAY_RATES, "1-1", date(2026, 12, 31), wage_growth=0.03) == 82_000
    assert pay.salary(PAY_RATES, "1-1", date(2027, 1, 1), wage_growth=0.03) == pytest.approx(82_000 * 1.03)
    assert pay.salary(PAY_RATES, "1-1", date(2028, 6, 1), wage_growth=0.03) == pytest.approx(82_000 * 1.03**2)


def test_monthly_gross_follows_step_and_rate():
    months = pd.period_range("2025-02", "2026-06", freq="M")
    path = pay.monthly_gross(PAY_RATES, date(2025, 1, 28), "1-1", months)
    assert path.loc[pd.Period("2025-02", freq="M")].tolist() == ["1-1", pytest.approx(80_000 / 12)]
    assert path.loc[pd.Period("2026-04", freq="M")].tolist() == ["1-1", pytest.approx(82_000 / 12)]
    assert path.loc[pd.Period("2026-05", freq="M")].tolist() == ["1-2", pytest.approx(86_100 / 12)]


def test_real_rates_cover_every_classroom_step():
    from pathlib import Path

    rates = pd.read_csv(
        Path(__file__).resolve().parents[1] / "data" / "raw" / "vic-schools-agreements" / "teacher-pay-rates.csv",
        parse_dates=["effective_from"],
    )
    for step in pay.CLASSROOM_STEPS:
        assert pay.salary(rates, step, date(2029, 11, 1)) > 0
    assert pay.salary(rates, "2-6", date(2029, 11, 1)) > pay.salary(rates, "1-1", date(2029, 11, 1))

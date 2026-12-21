from datetime import date
from pathlib import Path

import pandas as pd
import pytest

from affordability import bands

PAY = Path(__file__).resolve().parents[1] / "data" / "raw" / "vic-schools-agreements" / "teacher-pay-rates.csv"

PAY_RATES = pd.DataFrame(
    {
        "step": ["1-1", "1-1", "2-1"],
        "effective_from": pd.to_datetime(["2020-04-01", "2020-10-01", "2020-10-01"]),
        "annual_salary_aud": [70000, 72000, 86000],
    }
)


def test_salary_on_takes_latest_rate_in_effect():
    assert bands.salary_on(PAY_RATES, "1-1", date(2020, 9, 30)) == 70000
    assert bands.salary_on(PAY_RATES, "1-1", date(2020, 10, 1)) == 72000


def test_salary_on_before_first_rate_raises():
    with pytest.raises(ValueError):
        bands.salary_on(PAY_RATES, "1-1", date(2019, 1, 1))


def test_reference_teachers_bands():
    t = bands.reference_teachers(PAY_RATES, date(2021, 8, 10), steps={"1-1": "graduate"}, band_width=0.1)
    single = t.set_index("household").loc["single"]
    couple = t.set_index("household").loc["couple"]
    assert single["weekly_gross"] == pytest.approx(72000 / (365 / 7))
    assert couple["weekly_gross"] == pytest.approx(2 * single["weekly_gross"])
    assert single["band_low"] == pytest.approx(0.9 * single["weekly_gross"])
    assert single["band_high"] == pytest.approx(1.1 * single["weekly_gross"])


def test_match_suburbs_band_edges_melbourne_only_and_minimum():
    teachers = pd.DataFrame(
        {"household": ["single"], "step": ["1-1"], "band_low": [900.0], "band_high": [1100.0]}
    )
    census = pd.DataFrame(
        {
            "sal_code": ["A", "B", "C", "D", "E"],
            "sal_name": ["a", "b", "c", "d", "e"],
            "median_household_income_weekly": pd.array([900, 1100, 1101, 1000, None], dtype="Int64"),
            "in_greater_melbourne": [True, True, True, False, True],
        }
    )
    matched = bands.match_suburbs(teachers, census, min_suburbs=2)
    assert sorted(matched["sal_code"]) == ["A", "B"]  # edges kept; outside band, regional and missing dropped
    assert matched["reported"].all()
    assert not bands.match_suburbs(teachers, census, min_suburbs=3)["reported"].any()


def test_group_sizes_keeps_groups_with_no_suburbs():
    teachers = pd.DataFrame({"household": ["single", "couple"], "step": ["1-1", "1-1"]})
    matched = pd.DataFrame({"household": ["single"] * 2, "step": ["1-1"] * 2, "sal_code": ["A", "B"]})
    sizes = bands.group_sizes(teachers, matched, min_suburbs=2).set_index("household")
    assert sizes.loc["single", "suburbs"] == 2 and sizes.loc["single", "reported"]
    assert sizes.loc["couple", "suburbs"] == 0 and not sizes.loc["couple", "reported"]


@pytest.mark.skipif(not PAY.exists(), reason="pay rates file not present")
def test_census_night_salaries_from_agreement():
    rates = bands.load_pay_rates(PAY)
    assert bands.salary_on(rates, "1-1", bands.CENSUS_NIGHT) == 72058
    assert bands.salary_on(rates, "2-6", bands.CENSUS_NIGHT) == 108003


@pytest.mark.skipif(not PAY.exists(), reason="pay rates file not present")
def test_2013_agreement_rates_hold_until_april_2017():
    rates = bands.load_pay_rates(PAY)
    assert bands.salary_on(rates, "1-1", date(2015, 8, 1)) == 63356
    assert bands.salary_on(rates, "2-6", date(2017, 3, 31)) == 94961
    assert bands.salary_on(rates, "2-6", date(2017, 4, 1)) == 98047

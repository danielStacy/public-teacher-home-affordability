"""Living costs converted from their sources' prices with the Melbourne CPI."""

from pathlib import Path

import pytest

from affordability import indexes, living_costs

CPI = indexes.load_series(
    Path(__file__).resolve().parents[1] / "data" / "raw" / "abs-consumer-price-index" / "6401017.xlsx",
    indexes.CPI_SERIES,
)
CPI_2025 = (98.11 + 98.48 + 99.66 + 100.36) / 4
CPI_JUNE_2024 = 96.51
CPI_2015_16 = (75.06 + 75.5 + 75.44 + 75.77) / 4  # September 2015 to June 2016


@pytest.mark.parametrize(
    "scenario, household, source, source_cpi",
    [
        ("middle", "single", 401 + 161, CPI_JUNE_2024),
        ("middle", "couple", 649 + 347, CPI_JUNE_2024),
        ("low", "single", 401, CPI_JUNE_2024),
        ("high", "couple", 1572.06 - 380.55, CPI_2015_16),
    ],
)
def test_amounts_in_2025_dollars(scenario, household, source, source_cpi):
    assert living_costs.weekly(household, 2025, CPI, scenario) == pytest.approx(source * CPI_2025 / source_cpi)


def test_middle_is_the_default_and_amounts_are_in_order():
    single = [living_costs.weekly("single", 2025, CPI, s) for s in ["low", "middle", "high"]]
    assert living_costs.weekly("single", 2025, CPI) == single[1]
    assert single == sorted(single)
    assert round(single[1]) == 577


def test_a_couple_costs_less_than_two_singles():
    for scenario in ["low", "middle"]:
        ratio = living_costs.weekly("couple", 2025, CPI, scenario) / living_costs.weekly("single", 2025, CPI, scenario)
        assert 1.5 < ratio < 2


def test_earlier_years_are_cheaper():
    assert living_costs.weekly("single", 2021, CPI) < living_costs.weekly("single", 2025, CPI)


def test_refuses_unknown_inputs():
    with pytest.raises(ValueError, match="unknown living costs scenario"):
        living_costs.weekly("single", 2025, CPI, "lavish")
    with pytest.raises(ValueError, match="unknown household"):
        living_costs.weekly("family", 2025, CPI)
    with pytest.raises(ValueError, match="no complete calendar year for 2026"):
        living_costs.weekly("single", 2026, CPI)

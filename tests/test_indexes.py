"""Expected values are read by hand from the ABS spreadsheets (quarters shown in each comment)."""

from pathlib import Path

import pandas as pd
import pytest

from affordability import indexes

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
CPI_FILE = RAW / "abs-consumer-price-index" / "6401017.xlsx"
WPI_FILE = RAW / "abs-wage-price-index" / "634502b.xlsx"
WPI_PUBLIC_FILE = RAW / "abs-wage-price-index" / "634504b.xlsx"

CPI = indexes.load_series(CPI_FILE, indexes.CPI_SERIES)
WPI = indexes.load_series(WPI_FILE, indexes.WPI_SERIES)

CPI_2015 = (74.21 + 74.72 + 75.06 + 75.5) / 4
CPI_2025 = (98.11 + 98.48 + 99.66 + 100.36) / 4
WPI_2025 = (155.8 + 156.7 + 158.7 + 159.7) / 4
WPI_SEP_2021 = 139.2


def test_load_series_reads_quarters():
    assert CPI.index.freqstr.startswith("Q")
    assert CPI.index[0] == pd.Period("1948Q3", freq="Q")
    assert CPI.index[-1] == pd.Period("2026Q3", freq="Q")
    assert CPI[pd.Period("2021Q3", freq="Q")] == 83.75


def test_load_series_picks_the_named_column():
    # The CPI file holds eight capital cities plus averages; Sydney is the first column.
    sydney = indexes.load_series(CPI_FILE, "A2325806K")
    assert sydney[pd.Period("2026Q3", freq="Q")] == 103.71
    assert CPI[pd.Period("2026Q3", freq="Q")] == 103.24


def test_load_series_rejects_an_unknown_series():
    with pytest.raises(ValueError, match="expected one column"):
        indexes.load_series(CPI_FILE, "A0000000X")


def test_annual_is_the_mean_of_four_quarters():
    means = indexes.annual(CPI)
    assert means[2025] == pytest.approx(CPI_2025)
    assert means[2015] == pytest.approx(CPI_2015)


def test_annual_leaves_out_incomplete_years():
    means = indexes.annual(CPI)
    assert 1948 not in means.index  # starts in the September quarter
    assert 2026 not in means.index  # runs to the September quarter
    assert means.index[0] == 1949


def test_to_real_uses_the_base_year():
    assert indexes.to_real(100, 2015, CPI) == pytest.approx(100 * CPI_2025 / CPI_2015)
    assert indexes.to_real(500_000, 2025, CPI) == pytest.approx(500_000)


def test_to_real_round_trip():
    real = indexes.to_real(650_000, 2018, CPI, base_year=2021)
    assert indexes.to_real(real, 2021, CPI, base_year=2018) == pytest.approx(650_000)


def test_to_real_works_on_columns():
    table = pd.DataFrame({"year": [2015, 2025], "price": [100.0, 100.0]}, index=["a", "b"])
    real = indexes.to_real(table["price"], table["year"], CPI)
    assert list(real.index) == ["a", "b"]
    assert real["a"] == pytest.approx(100 * CPI_2025 / CPI_2015)
    assert real["b"] == pytest.approx(100)


def test_to_real_refuses_an_incomplete_year():
    with pytest.raises(ValueError, match=r"no complete calendar year for \[2026\]"):
        indexes.to_real(100, 2026, CPI)


def test_roll_forward_starts_at_census_quarter():
    assert indexes.roll_forward(1_000, 2025, WPI) == pytest.approx(1_000 * WPI_2025 / WPI_SEP_2021)


def test_roll_forward_public_sector_is_slower():
    # Sensitivity check: Victorian public sector wages grew less from September 2021 to 2025.
    public = indexes.load_series(WPI_PUBLIC_FILE, indexes.WPI_SENSITIVITY_SERIES)
    public_2025 = (157.9 + 159.2 + 160.9 + 161.5) / 4
    rolled = indexes.roll_forward(1_000, 2025, public)
    assert rolled == pytest.approx(1_000 * public_2025 / 143.7)
    assert rolled < indexes.roll_forward(1_000, 2025, WPI)


def test_roll_forward_refuses_a_missing_quarter():
    with pytest.raises(ValueError, match="no value for 1990Q1"):
        indexes.roll_forward(1_000, 2025, WPI, from_quarter=pd.Period("1990Q1", freq="Q"))

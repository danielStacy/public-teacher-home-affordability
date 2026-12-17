from pathlib import Path

import pandas as pd
import pytest

from affordability import sales

RAW_SALES = Path(__file__).resolve().parents[1] / "data" / "raw" / "vgv-property-sales"
N_COLUMNS = 28


def make_raw(rows: dict[str, dict[int, tuple[object, str]]]) -> pd.DataFrame:
    """A small table laid out like a Valuer-General annual file: {locality: {year: (value, flag)}}."""
    header = [[None] * N_COLUMNS for _ in range(sales.FIRST_DATA_ROW)]
    header[1][0] = "Locality"
    for year in sales.YEARS:
        col = sales.value_column(year)
        if year == sales.PRELIMINARY_YEAR:
            header[1][col], header[2][col] = "Prelim", year
        else:
            header[1][col] = year
    body = []
    for locality, cells in rows.items():
        row = [None] * N_COLUMNS
        row[0] = locality
        for year, (value, flag) in cells.items():
            row[sales.value_column(year)], row[sales.value_column(year) + 1] = value, flag
        body.append(row)
    return pd.DataFrame(header + body)


def test_one_row_per_locality_and_year():
    tidy = sales.tidy_annual(make_raw({"ALPHA": {}, "BETA": {}}), "house")
    assert len(tidy) == 2 * len(sales.YEARS)
    assert set(tidy["property_type"]) == {"house"}


def test_text_values_become_whole_dollars():
    tidy = sales.tidy_annual(make_raw({"ALPHA": {2021: ("925000", "")}}), "house")
    assert tidy.loc[tidy["year"] == 2021, "median_price"].item() == 925000
    assert str(tidy["median_price"].dtype) == "Int64"


def test_dash_means_no_value():
    tidy = sales.tidy_annual(make_raw({"ALPHA": {2021: ("-", "")}}), "house")
    assert tidy.loc[tidy["year"] == 2021, "median_price"].isna().item()


def test_flags():
    raw = make_raw({"ALPHA": {2020: ("500000", "^"), 2021: ("500000", "*"), 2026: ("600000", "")}})
    tidy = sales.tidy_annual(raw, "unit").set_index("year")
    assert tidy.loc[2020, "low_sales"] and not tidy.loc[2020, "carried_forward"]
    assert tidy.loc[2021, "carried_forward"] and not tidy.loc[2021, "low_sales"]
    assert tidy.loc[2026, "preliminary"] and not tidy.loc[2025, "preliminary"]


def test_unexpected_text_raises():
    with pytest.raises(ValueError):
        sales.tidy_annual(make_raw({"ALPHA": {2021: ("n/a", "")}}), "house")


def test_unknown_flag_raises():
    with pytest.raises(ValueError, match="Unknown flags"):
        sales.tidy_annual(make_raw({"ALPHA": {2021: ("500000", "#")}}), "house")


def test_changed_layout_raises():
    raw = make_raw({"ALPHA": {}})
    raw.iat[1, sales.value_column(2016)] = 2017
    with pytest.raises(ValueError, match="Unexpected header"):
        sales.tidy_annual(raw, "house")


def test_real_files():
    tidy = sales.load_sales(RAW_SALES)
    houses = tidy[tidy["property_type"] == "house"]
    assert houses["locality"].nunique() == 797
    assert tidy[tidy["property_type"] == "unit"]["locality"].nunique() == 463

    abbotsford = houses[houses["locality"] == "ABBOTSFORD"].set_index("year")
    assert abbotsford.loc[2015, "median_price"] == 925000
    assert abbotsford.loc[2026, "median_price"] == 1555000
    assert abbotsford.loc[2026, "low_sales"] and abbotsford.loc[2026, "preliminary"]

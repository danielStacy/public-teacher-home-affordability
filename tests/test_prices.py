import pandas as pd
import pytest

from affordability import prices

MATCHED = pd.DataFrame({"household": ["single", "single"], "step": ["1-1", "1-1"], "sal_code": ["A", "B"]})
SUBURBS = pd.DataFrame({"locality": ["ALPHA", "ALPHA EAST", "BETA"], "sal_code": ["A", "A", "B"]})
SALES = pd.DataFrame(
    {
        "locality": ["ALPHA", "ALPHA EAST", "BETA", "BETA", "ALPHA"],
        "property_type": ["house", "house", "house", "house", "house"],
        "year": [2021, 2021, 2021, 2020, 2020],
        "median_price": pd.array([500, 700, 900, 800, None], dtype="Int64"),
        "low_sales": [False, True, False, False, False],
        "carried_forward": [False, False, False, False, False],
    }
)


def test_attach_prices_leaves_out_low_sales_by_default():
    p = prices.attach_prices(MATCHED, SUBURBS, SALES, 2021)
    assert sorted(p["locality"]) == ["ALPHA", "BETA"]


def test_attach_prices_can_keep_low_sales():
    p = prices.attach_prices(MATCHED, SUBURBS, SALES, 2021, include_low_sales=True)
    assert sorted(p["locality"]) == ["ALPHA", "ALPHA EAST", "BETA"]


def test_attach_prices_drops_missing_medians():
    p = prices.attach_prices(MATCHED, SUBURBS, SALES, 2020)
    assert list(p["locality"]) == ["BETA"]


def test_summarise_counts_suburbs_and_localities():
    p = prices.attach_prices(MATCHED, SUBURBS, SALES, 2021, include_low_sales=True)
    s = prices.summarise(p, ["household", "step", "property_type"]).iloc[0]
    assert s["suburbs"] == 2
    assert s["localities"] == 3
    assert s["median"] == pytest.approx(700)

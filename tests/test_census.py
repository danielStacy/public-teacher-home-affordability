from pathlib import Path

import pandas as pd
import pytest

from affordability import census

CENSUS = Path(__file__).resolve().parents[1] / "data" / "raw" / "abs-census-2021"
G02 = CENSUS / "2021Census_G02_VIC_SAL.csv"
G33 = CENSUS / "2021Census_G33_VIC_SAL.csv"


@pytest.fixture(scope="module")
def g33_raw() -> pd.DataFrame:
    return pd.read_csv(G33)


def test_g02_zero_means_missing(tmp_path):
    row = {column: 0 for column in census.G02_COLUMNS} | {"SAL_CODE_2021": "SAL29999"}
    path = tmp_path / "g02.csv"
    pd.DataFrame([row]).to_csv(path, index=False)
    g02 = census.load_g02(path)
    assert g02.drop(columns="sal_code").isna().all(axis=None)


def test_g02_real_file():
    g02 = census.load_g02(G02).set_index("sal_code")
    assert len(g02) == 2946
    assert g02.loc["SAL20006"].isna().all()  # no data at all
    assert g02.loc["SAL20002", "median_household_income_weekly"] == 2197
    assert str(g02["median_household_income_weekly"].dtype) == "Int64"


@pytest.mark.parametrize(
    "name, expected",
    [
        ("HI_1_149_Family_households", ("1_149", "family")),
        ("HI_150_299_Non_fam_househlds", ("150_299", "non_family")),
        ("HI_4000_more_Tot", ("4000_more", "all")),
        ("All_inc_ns_Non_famly_househld", ("not_stated", "non_family")),
        ("Part_inc_stated_Fam_household", ("partial", "family")),
        ("Tot_Tot", ("total", "all")),
    ],
)
def test_parse_g33_column(name, expected):
    assert census.parse_g33_column(name) == expected


def test_parse_g33_column_rejects_unknown():
    with pytest.raises(ValueError):
        census.parse_g33_column("HI_1_150_Tot")


def test_tidy_g33_real_file(g33_raw):
    long = census.tidy_g33(g33_raw)
    n_ranges = len(census.INCOME_RANGES)
    assert len(long) == len(g33_raw) * n_ranges * len(census.HOUSEHOLD_TYPES)
    assert long["income_range"].cat.ordered
    assert not long.duplicated(["sal_code", "household_type", "income_range"]).any()


def test_household_totals_match_published_totals(g33_raw):
    totals = census.household_totals(g33_raw)
    assert (totals["households"] == g33_raw["Tot_Tot"]).all()

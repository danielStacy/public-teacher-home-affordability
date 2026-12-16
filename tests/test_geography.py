from pathlib import Path

import pandas as pd
import pytest

from affordability import geography

GEOG = Path(__file__).resolve().parents[1] / "data" / "raw" / "abs-census-2021" / "2021Census_geog_desc_1st_2nd_3rd_release.xlsx"

SAL_NAMES = pd.DataFrame(
    {
        "sal_code": ["SAL20001", "SAL20073", "SAL20074", "SAL20500"],
        "sal_name": ["Abbotsford (Vic.)", "Ascot (Ballarat - Vic.)", "Ascot (Greater Bendigo - Vic.)", "Zetland"],
    }
)


@pytest.mark.parametrize(
    "name, expected",
    [
        ("Ascot (Greater Bendigo - Vic.)", ("ASCOT", "GREATER BENDIGO")),
        ("ASCOT (GREATER BENDIGO)", ("ASCOT", "GREATER BENDIGO")),
        ("Abbotsford (Vic.)", ("ABBOTSFORD", None)),
        ("ZETLAND", ("ZETLAND", None)),
    ],
)
def test_split_name(name, expected):
    assert geography.split_name(name) == expected


def test_match_methods():
    localities = ["ABBOTSFORD", "ASCOT (GREATER BENDIGO)", "ASCOT", "NOWHERE", "HILLSIDE (GREATER MELBOURNE)"]
    m = geography.match_localities(localities, SAL_NAMES, manual={}).set_index("locality")
    assert m.loc["ABBOTSFORD", "sal_code"] == "SAL20001"
    assert m.loc["ABBOTSFORD", "match_method"] == "name"
    assert m.loc["ASCOT (GREATER BENDIGO)", "sal_code"] == "SAL20074"
    assert m.loc["ASCOT (GREATER BENDIGO)", "match_method"] == "council"
    assert m.loc["ASCOT", "unmatched_reason"] == "several Census suburbs have this name"
    assert m.loc["NOWHERE", "unmatched_reason"] == "no Census suburb has this name"
    assert pd.isna(m.loc["HILLSIDE (GREATER MELBOURNE)", "sal_code"])


def test_manual_match_wins():
    m = geography.match_localities(["NOWHERE"], SAL_NAMES, manual={"NOWHERE": "SAL20500"})
    assert m.loc[0, "sal_code"] == "SAL20500"
    assert m.loc[0, "match_method"] == "manual"
    assert m.loc[0, "sal_name"] == "Zetland"


def test_manual_match_with_unknown_code_raises():
    with pytest.raises(ValueError, match="unknown suburb codes"):
        geography.match_localities(["NOWHERE"], SAL_NAMES, manual={"NOWHERE": "SAL99999"})


def test_manual_matches_use_real_codes():
    # Catches typos in MANUAL_MATCHES as soon as an entry is added.
    sal_names = geography.load_sal_names(GEOG)
    assert set(geography.MANUAL_MATCHES.values()) <= set(sal_names["sal_code"])


def test_greater_melbourne_share():
    sal_alloc = pd.DataFrame({"MB_CODE_2021": ["1", "2", "3", "4"], "SAL_CODE_2021": ["20001", "20001", "20001", "20002"]})
    mb_alloc = pd.DataFrame(
        {
            "MB_CODE_2021": ["1", "2", "3", "4"],
            "GCCSA_CODE_2021": ["2GMEL", "2GMEL", "2RVIC", "2RVIC"],
            "AREA_ALBERS_SQKM": [1.0, 2.0, 1.0, 0.0],
        }
    )
    share = geography.greater_melbourne_share(sal_alloc, mb_alloc).set_index("sal_code")
    assert share.loc["SAL20001", "greater_melbourne_share"] == 0.75
    assert share.loc["SAL20001", "in_greater_melbourne"]
    assert pd.isna(share.loc["SAL20002", "greater_melbourne_share"])  # no area
    assert not share.loc["SAL20002", "in_greater_melbourne"]


def test_load_sal_names_real_file():
    sal_names = geography.load_sal_names(GEOG)
    assert len(sal_names) == 2944  # 2,946 Victorian codes less the two non-place categories
    assert sal_names["sal_code"].is_unique

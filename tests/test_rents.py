"""Rental Report parsing checked against cells read by hand; the concordance and fallbacks on
small made-up tables."""

from pathlib import Path

import pandas as pd
import pytest

from affordability import geography, rents

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
GROUP_FILE = RAW / "homes-vic-rental-report" / "moving-annual-median-rent-suburb-and-town-june-quarter-2026.xlsx"
LGA_FILE = RAW / "homes-vic-rental-report" / "quarterly-median-rents-local-government-area-june-quarter-2026.xlsx"
SAL_NAMES = geography.load_sal_names(RAW / "abs-census-2021" / "2021Census_geog_desc_1st_2nd_3rd_release.xlsx")
Q = pd.Period("2026Q2", freq="Q")


def quarter(text: str) -> pd.Period:
    return pd.Period(text, freq="Q")


def test_read_sheet_matches_the_spreadsheet():
    sheet = rents.read_sheet(GROUP_FILE, "1 bedroom flat").set_index(["area", "quarter"])
    first = sheet.loc[("Albert Park-Middle Park-West St Kilda", quarter("2000Q1"))]
    assert first["region"] == "Inner Melbourne"
    assert (first["leases"], first["median_rent_weekly"]) == (352, 165)
    assert sheet.loc[("Warrnambool", quarter("2000Q1")), ["leases", "median_rent_weekly"]].tolist() == [113, 75]


def test_read_sheet_keeps_only_real_areas_and_blanks_small_ones():
    sheet = rents.read_sheet(LGA_FILE, "1 bedroom flat")
    areas = sheet[~sheet["area"].isin(["Group Total", "Victoria"])]  # totals repeat by design
    assert areas.groupby("area")["region"].nunique().max() == 1
    corangamite = sheet.set_index(["area", "quarter"]).loc[("Corangamite", quarter("1999Q2"))]
    assert pd.isna(corangamite["median_rent_weekly"])  # "-" in the file


def test_concordance_of_the_real_groups():
    concordance = rents.group_concordance(rents.read_sheet(GROUP_FILE, "2 bedroom flat"), SAL_NAMES)
    assert concordance["area"].nunique() == 109  # 110 Melbourne groups less Yarra Ranges
    assert not concordance["sal_code"].duplicated().any()
    by_area = concordance.groupby("area")["sal_name"].apply(set)
    assert by_area["Albert Park-Middle Park-West St Kilda"] == {"Albert Park (Vic.)", "Middle Park (Vic.)", "St Kilda West"}
    assert by_area["CBD-St Kilda Rd"] == {"Melbourne"}
    assert "Yarra Ranges" not in by_area.index
    assert "Geelong-Newcombe" not in by_area.index  # regional


def groups(*areas: tuple[str, str]) -> pd.DataFrame:
    return pd.DataFrame(areas, columns=["region", "area"])


def test_concordance_skips_totals_and_council_areas():
    table = groups(("Inner Melbourne", "Fitzroy"), ("Inner Melbourne", "Group Total"), ("Outer Eastern Melbourne", "Yarra Ranges"))
    concordance = rents.group_concordance(table, SAL_NAMES)
    assert concordance["name"].tolist() == ["FITZROY"]


def test_concordance_refuses_unknown_names_and_repeats():
    with pytest.raises(ValueError, match="no Census suburb"):
        rents.group_concordance(groups(("Inner Melbourne", "Atlantis")), SAL_NAMES)
    with pytest.raises(ValueError, match="more than one group"):
        rents.group_concordance(groups(("Inner Melbourne", "Fitzroy"), ("Inner Melbourne", "Fitzroy-Carlton")), SAL_NAMES)


def test_suburb_lga_takes_the_largest_area():
    sal = pd.DataFrame({"MB_CODE_2021": ["1", "2", "3"], "SAL_CODE_2021": ["20001", "20001", "20002"]})
    lga = pd.DataFrame({"MB_CODE_2021": ["1", "2", "3"], "LGA_NAME_2021": ["Casey", "Cardinia", "Casey"]})
    mb = pd.DataFrame({"MB_CODE_2021": ["1", "2", "3"], "AREA_ALBERS_SQKM": [1.0, 3.0, 2.0]})
    result = rents.suburb_lga(sal, lga, mb).set_index("sal_code")["lga_name"]
    assert result.to_dict() == {"SAL20001": "Cardinia", "SAL20002": "Casey"}


def quarterly(area: str, region: str, values: list[tuple[str, float, float]], dwelling="two_bedroom_unit"):
    return pd.DataFrame(
        [(region, area, quarter(q), leases, median, dwelling) for q, leases, median in values],
        columns=["region", "area", "quarter", "leases", "median_rent_weekly", "dwelling"],
    )


def test_annual_from_quarterly_weights_by_leases():
    table = quarterly(
        "Casey", "Southern Metro",
        [("2025Q2", 1000, 900), ("2025Q3", 100, 400), ("2025Q4", 300, 500), ("2026Q1", float("nan"), float("nan")), ("2026Q2", 100, 600)],
    )
    annual = rents.annual_from_quarterly(table, Q)
    # 2025Q2 is outside the window; 2026Q1 has no median: (100 x 400 + 300 x 500 + 100 x 600) / 500
    assert annual["median_rent_weekly"].iloc[0] == pytest.approx(500)


def test_suburb_rents_prefers_group_then_lga_then_region():
    concordance = pd.DataFrame({"sal_code": ["SAL1"], "region": ["Inner Melbourne"], "area": ["Fitzroy"]})
    lgas = pd.DataFrame({"sal_code": ["SAL1", "SAL2", "SAL3"], "lga_name": ["Yarra", "Moreland", "Cardinia"]})
    group_rents = pd.concat(
        [quarterly("Fitzroy", "Inner Melbourne", [("2026Q2", 50, 700)], dwelling) for dwelling in rents.DWELLINGS]
    )
    lga_rents = pd.concat(
        [
            quarterly("Yarra", "North and West Metro", [("2026Q2", 10, 650)]),
            quarterly("Merri-bek", "North and West Metro", [("2026Q2", 10, 550)]),
            quarterly("Cardinia", "Southern Metro", [("2026Q2", float("nan"), float("nan"))]),
            quarterly("Group Total", "Southern Metro", [("2026Q2", 10, 450)]),
        ]
    )
    result = rents.suburb_rents(lgas["sal_code"], concordance, lgas, group_rents, lga_rents, Q)
    two_bed = result[result["dwelling"] == "two_bedroom_unit"].set_index("sal_code")
    assert two_bed.loc["SAL1", ["median_rent_weekly", "rent_source", "rent_area"]].tolist() == [700, "suburb group", "Fitzroy"]
    assert two_bed.loc["SAL2", ["median_rent_weekly", "rent_source", "rent_area"]].tolist() == [550, "LGA", "Moreland"]
    assert two_bed.loc["SAL3", ["median_rent_weekly", "rent_source", "rent_area"]].tolist() == [450, "region", "Southern Metro"]

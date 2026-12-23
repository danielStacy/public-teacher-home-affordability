"""New-lease rents for Census suburbs, from the Homes Victoria Rental Report.

The Rental Report names groups of gazetted localities ("Albert Park-Middle Park-West St Kilda")
but does not list their members. Each group's name is split into suburb names and matched to
Census suburbs. A suburb named in no group takes the rent of its local government area (LGA),
and failing that its region (docs/decisions.md, 2026-12-23).

Suburb-group rents are moving annual medians: leases started in the 12 months to the quarter.
LGA and region rents are quarterly medians, so the four quarters to the chosen quarter are
averaged, weighted by the number of leases, to cover the same 12 months.
"""

from pathlib import Path

import numpy as np
import pandas as pd

from affordability import geography

METRO_REGIONS = [  # in the suburb file; the Mornington Peninsula counts as metropolitan
    "Inner Melbourne",
    "Inner Eastern Melbourne",
    "Southern Melbourne",
    "Outer Western Melbourne",
    "North Western Melbourne",
    "North Eastern Melbourne",
    "Outer Eastern Melbourne",
    "South Eastern Melbourne",
    "Mornington Peninsula",
]

# Dwellings rented by each renting household (docs/decisions.md, 2026-12-21).
DWELLINGS = {
    "one_bedroom_unit": "1 bedroom flat",  # single, living alone
    "two_bedroom_unit": "2 bedroom flat",  # couple
    "three_bedroom_house": "3 bedroom house",  # single, sharing
}

# Names in group titles that the Census spells differently, each checked on a map.
GROUP_NAME_MATCHES: dict[str, str] = {
    "WEST ST KILDA": "SAL22345",  # St Kilda West
    "EAST ST KILDA": "SAL22344",  # St Kilda East
    "EAST HAWTHORN": "SAL21153",  # Hawthorn East
    "EAST BRUNSWICK": "SAL20362",  # Brunswick East
    "WEST BRUNSWICK": "SAL20363",  # Brunswick West
    "MT ELIZA": "SAL21793",  # Mount Eliza
    "MT MARTHA": "SAL21803",  # Mount Martha
    "CBD": "SAL21640",  # Melbourne
    "ST KILDA RD": "SAL21640",  # Melbourne (postcode 3004 lies in the locality of Melbourne)
}
# Group titles that are not suburb names: their suburbs take the LGA rent instead.
NOT_SUBURB_NAMES = {"Yarra Ranges"}  # the Shire of Yarra Ranges

# Rental Report LGA names that differ from the ABS 2021 names.
LGA_NAMES = {
    "Bayside": "Bayside (Vic.)",
    "Colac-Otway": "Colac Otway",
    "Kingston": "Kingston (Vic.)",
    "Latrobe": "Latrobe (Vic.)",
    "Merri-bek": "Moreland",  # renamed in 2022
    "Mornington Penin'a": "Mornington Peninsula",
}
TOTAL_ROW = "Group Total"
HEADER_ROWS = 3


def read_sheet(path: Path, sheet: str) -> pd.DataFrame:
    """One Rental Report sheet as one row per region, area and quarter. Areas too small to
    report ("-") have no median."""
    raw = pd.read_excel(path, sheet_name=sheet, header=None)
    quarters, measures = raw.iloc[1, 2:], raw.iloc[2, 2:]
    if not set(measures) <= {"Count", "Median"}:
        raise ValueError(f"{path.name}, {sheet}: unexpected column headings")
    body = raw.iloc[HEADER_ROWS:].copy()
    body[0] = body[0].ffill()
    body = body[body[1].notna()]
    rows = []
    for column, quarter, measure in zip(raw.columns[2:], quarters, measures):
        rows.append(
            pd.DataFrame(
                {
                    "region": body[0].to_numpy(),
                    "area": body[1].to_numpy(),
                    "quarter": pd.Period(pd.to_datetime(quarter, format="%b %Y"), freq="Q"),
                    "measure": measure,
                    "value": pd.to_numeric(body[column].replace("-", pd.NA), errors="coerce").to_numpy(),
                }
            )
        )
    long = pd.concat(rows, ignore_index=True)
    tidy = long.set_index(["region", "area", "quarter", "measure"])["value"].unstack("measure").reset_index()
    tidy = tidy.rename(columns={"Count": "leases", "Median": "median_rent_weekly"})
    tidy.columns.name = None
    return tidy


def load_rents(path: Path, dwellings: dict[str, str] = DWELLINGS) -> pd.DataFrame:
    """The sheets for the modelled dwellings, with a `dwelling` column."""
    return pd.concat(
        [read_sheet(path, sheet).assign(dwelling=dwelling) for dwelling, sheet in dwellings.items()],
        ignore_index=True,
    )


def group_concordance(groups: pd.DataFrame, sal_names: pd.DataFrame) -> pd.DataFrame:
    """One row per suburb name in a metropolitan group title, with its Census suburb.

    `groups` has `region` and `area` columns. A Census suburb named in two groups is an error.
    """
    metro = groups[groups["region"].isin(METRO_REGIONS) & (groups["area"] != TOTAL_ROW)]
    metro = metro[~metro["area"].isin(NOT_SUBURB_NAMES)][["region", "area"]].drop_duplicates()
    names = metro.assign(name=metro["area"].str.split("-")).explode("name")
    names["name"] = names["name"].str.strip().str.upper()
    matches = geography.match_localities(names["name"], sal_names, manual=GROUP_NAME_MATCHES)
    concordance = names.merge(matches, left_on="name", right_on="locality", how="left").drop(columns="locality")
    unmatched = concordance[concordance["sal_code"].isna()]
    if len(unmatched):
        raise ValueError(f"group names with no Census suburb: {sorted(unmatched['name'])}")
    concordance = concordance.drop_duplicates(["area", "sal_code"])  # "CBD-St Kilda Rd" names Melbourne twice
    repeated = concordance[concordance["sal_code"].duplicated(keep=False)]
    if len(repeated):
        raise ValueError(f"Census suburbs in more than one group: {sorted(set(repeated['sal_name']))}")
    return concordance.reset_index(drop=True)


def suburb_lga(sal_alloc: pd.DataFrame, lga_alloc: pd.DataFrame, mb_alloc: pd.DataFrame) -> pd.DataFrame:
    """Each Census suburb's LGA: the one holding most of its area."""
    merged = sal_alloc.merge(lga_alloc, on="MB_CODE_2021", validate="one_to_one").merge(
        mb_alloc[["MB_CODE_2021", "AREA_ALBERS_SQKM"]], on="MB_CODE_2021", validate="one_to_one"
    )
    area = merged.groupby(["SAL_CODE_2021", "LGA_NAME_2021"])["AREA_ALBERS_SQKM"].sum().reset_index()
    largest = area.sort_values("AREA_ALBERS_SQKM").drop_duplicates("SAL_CODE_2021", keep="last")
    return pd.DataFrame({"sal_code": "SAL" + largest["SAL_CODE_2021"], "lga_name": largest["LGA_NAME_2021"]})


def annual_from_quarterly(rents: pd.DataFrame, quarter: pd.Period) -> pd.DataFrame:
    """Lease-weighted mean of the quarterly medians in the four quarters to `quarter`."""
    window = rents[(rents["quarter"] > quarter - 4) & (rents["quarter"] <= quarter)].dropna(
        subset=["leases", "median_rent_weekly"]
    )
    window = window.assign(weighted=window["leases"] * window["median_rent_weekly"])
    totals = window.groupby(["dwelling", "region", "area"])[["weighted", "leases"]].sum()
    return (totals["weighted"] / totals["leases"]).rename("median_rent_weekly").reset_index()


def suburb_rents(
    sal_codes: pd.Series,
    concordance: pd.DataFrame,
    lgas: pd.DataFrame,
    group_rents: pd.DataFrame,
    lga_rents: pd.DataFrame,
    quarter: pd.Period,
) -> pd.DataFrame:
    """One row per suburb and dwelling: the weekly rent for the 12 months to `quarter`, and
    whether it came from the suburb's group, its LGA or its region."""
    groups = group_rents[group_rents["quarter"] == quarter].dropna(subset=["median_rent_weekly"])
    by_group = concordance[["sal_code", "region", "area"]].merge(
        groups[["region", "area", "dwelling", "median_rent_weekly"]], on=["region", "area"]
    )
    # All regions: Greater Melbourne takes in parts of LGAs the file lists as regional (Moorabool).
    annual = annual_from_quarterly(lga_rents, quarter)
    annual["lga_name"] = annual["area"].replace(LGA_NAMES)
    lga_level = annual[annual["area"] != TOTAL_ROW]
    region_level = annual[annual["area"] == TOTAL_ROW][["dwelling", "region", "median_rent_weekly"]]
    # From every row, so an LGA with no median in the window still finds its region.
    named = lga_rents[lga_rents["area"] != TOTAL_ROW]
    lga_region = pd.DataFrame({"lga_name": named["area"].replace(LGA_NAMES), "region": named["region"]}).drop_duplicates()

    wanted = pd.DataFrame({"sal_code": sal_codes.unique()}).merge(pd.Series(list(DWELLINGS), name="dwelling"), how="cross")
    wanted = wanted.merge(lgas, on="sal_code", how="left").merge(lga_region, on="lga_name", how="left")
    result = wanted.merge(
        by_group[["sal_code", "dwelling", "area", "median_rent_weekly"]].rename(
            columns={"area": "rent_area", "median_rent_weekly": "group_rent"}
        ),
        on=["sal_code", "dwelling"],
        how="left",
    )
    result = result.merge(
        lga_level[["lga_name", "dwelling", "median_rent_weekly"]].rename(columns={"median_rent_weekly": "lga_rent"}),
        on=["lga_name", "dwelling"],
        how="left",
    ).merge(region_level.rename(columns={"median_rent_weekly": "region_rent"}), on=["region", "dwelling"], how="left")
    sources = [result["group_rent"].notna(), result["lga_rent"].notna(), result["region_rent"].notna()]
    result["median_rent_weekly"] = result["group_rent"].fillna(result["lga_rent"]).fillna(result["region_rent"])
    result["rent_source"] = np.select(sources, ["suburb group", "LGA", "region"], default=None)
    result["rent_area"] = np.select(sources, [result["rent_area"], result["lga_name"], result["region"]], default=None)
    return result[["sal_code", "dwelling", "median_rent_weekly", "rent_source", "rent_area", "lga_name"]]

"""Census suburbs (SALs), Greater Melbourne, and matching Valuer-General localities to them."""

import re
from collections.abc import Iterable
from pathlib import Path

import pandas as pd

GREATER_MELBOURNE = "2GMEL"  # ABS Greater Capital City Statistical Area code
VICTORIA = "2"
# A suburb straddling the boundary counts as Greater Melbourne if most of its area is inside.
MAJORITY_SHARE = 0.5
NOT_PLACES = {"No usual address (Vic.)", "Migratory - Offshore - Shipping (Vic.)"}

# Valuer-General localities matched by hand to a Census suburb code. Check a map
# before adding an entry. docs/suburb-matching.md lists the unmatched localities.
MANUAL_MATCHES: dict[str, str] = {
    # name suggests the Census suburb-   each checked on a map
    "ALTONA EAST": "SAL20035",  # Altona (Vic.)
    "CHELTENHAM EAST": "SAL20539",  # Cheltenham (Vic.)
    "CHELTENHAM NORTH": "SAL20539",  # Cheltenham (Vic.)
    "CLAYTON NORTH": "SAL20569",  # Clayton
    "COBURG EAST": "SAL20596",  # Coburg
    "HASTINGS WEST": "SAL21145",  # Hastings (Vic.)
    "KANGAROO GROUND SOUTH": "SAL21294",  # Kangaroo Ground; no sales series of its own
    "KEW NORTH": "SAL21336",  # Kew (Vic.)
    "LAVERTON SOUTH": "SAL21476",  # Laverton (Vic.)
    "ROSEBUD SOUTH": "SAL22198",  # Rosebud
    "WALLAN EAST": "SAL22661",  # Wallan
    # regional: outside Greater Melbourne - no effect on the Melbourne results
    "COWES WEST": "SAL20657",  # Cowes
    "JEERALANG NORTH": "SAL21260",  # Jeeralang
    "LARA LAKE": "SAL21469",  # Lara
    "WENDOUREE WEST": "SAL22745",  # Wendouree
    "WOOLAMAI WATERS": "SAL22848",  # Woolamai
    # ---
    # no name suggestions (found through manual search then querying census_suburbs for sal_code) ###
    # ---
    "BALCOMBE": "SAL21803",  # Mount Martha; estate on the former army camp
    "COONANS HILL": "SAL22042",  # Pascoe Vale South
    # "FISHERMANS BEND": "SAL22107", # unmatched for now - unclear
    "FIVEWAYS": "SAL20748",  # Devon Meadows; touches Cranbourne South
    "GARDEN CITY": "SAL22107",  # Port Melbourne; 1920s housing estate
    # there appear to be two GREEN LAKEs both far apart - skip for now
    "JOLIMONT": "SAL20830",  # East Melbourne
    "MERINDA PARK": "SAL20664",  # Cranbourne North; station and estate
    "OSBORNE": "SAL21803",  # Mount Martha; historic Osborne township, Osborne PS and Osborne Dr
    "PATTERSON GARDENS": "SAL22047",  # Patterson Lakes; prices similar, estate not yet confirmed
    "SANCTUARY LAKES": "SAL22086",  # Point Cook; estate
    "STUDFIELD": "SAL22686",  # Wantirna South; touches Knoxfield
    "SUNNYCLIFFS": "SAL22147",  # Red Cliffs; regional (Mildura)
    # "SYNDAL": "SAL21816", # unmatched for now - unclear
    "WESTALL": "SAL20570",  # Clayton South; station and housing
    "WESTGARTH": "SAL21971",  # Northcote; name also used for part of Fitzroy North
}


def load_sal_names(path: Path) -> pd.DataFrame:
    """Victorian Census suburb codes and names, without the two non-place categories."""
    geo = pd.read_excel(path, sheet_name="2021_ASGS_Non_ABS_Structures")
    sal = geo[(geo["ASGS_Structure"] == "SAL") & geo["Census_Code_2021"].str.startswith("SAL" + VICTORIA)]
    sal = sal[~sal["Census_Name_2021"].isin(NOT_PLACES)]
    return sal.rename(columns={"Census_Code_2021": "sal_code", "Census_Name_2021": "sal_name"})[
        ["sal_code", "sal_name"]
    ].reset_index(drop=True)


def read_allocation_files(sal_path: Path, mb_path: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Mesh Block to suburb, and Mesh Block to Greater Capital City with area (about 45 seconds)."""
    sal = pd.read_excel(sal_path, usecols=["MB_CODE_2021", "SAL_CODE_2021", "STATE_CODE_2021"], dtype=str)
    mb = pd.read_excel(
        mb_path, usecols=["MB_CODE_2021", "GCCSA_CODE_2021", "AREA_ALBERS_SQKM"], dtype={"MB_CODE_2021": str}
    )
    return sal[sal["STATE_CODE_2021"] == VICTORIA], mb


def greater_melbourne_share(sal_alloc: pd.DataFrame, mb_alloc: pd.DataFrame) -> pd.DataFrame:
    """Share of each suburb's area inside Greater Melbourne, and whether that is a majority."""
    merged = sal_alloc.merge(mb_alloc, on="MB_CODE_2021", validate="one_to_one")
    merged["area_in"] = merged["AREA_ALBERS_SQKM"].where(merged["GCCSA_CODE_2021"] == GREATER_MELBOURNE, 0.0)
    by_sal = merged.groupby("SAL_CODE_2021")[["area_in", "AREA_ALBERS_SQKM"]].sum()
    # Suburbs with no area (the non-place categories) get no share.
    share = (by_sal["area_in"] / by_sal["AREA_ALBERS_SQKM"].where(by_sal["AREA_ALBERS_SQKM"] > 0)).astype("Float64")
    return pd.DataFrame(
        {
            "sal_code": "SAL" + share.index,
            "greater_melbourne_share": share.round(4).to_numpy(),
            "in_greater_melbourne": (share > MAJORITY_SHARE).fillna(False).astype(bool).to_numpy(),
        }
    )


def split_name(name: str) -> tuple[str, str | None]:
    """Split a suburb name into (base name, council qualifier), both upper case.

    "Ascot (Greater Bendigo - Vic.)" and "ASCOT (GREATER BENDIGO)" both give
    ("ASCOT", "GREATER BENDIGO"). "Abbotsford (Vic.)" gives ("ABBOTSFORD", None).
    """
    m = re.match(r"^(.*?)\s*\((.*)\)$", name.strip())
    if not m:
        return name.strip().upper(), None
    base, qualifier = m.group(1).upper(), m.group(2).upper()
    qualifier = re.sub(r"\s*-\s*VIC\.$", "", qualifier)
    return base, (None if qualifier == "VIC." else qualifier)


def match_localities(
    localities: Iterable[str], sal_names: pd.DataFrame, manual: dict[str, str] | None = None
) -> pd.DataFrame:
    """Match each Valuer-General locality to one Census suburb, or record why it is unmatched.

    In order: a manual match; the council named in brackets; otherwise the name
    alone, when exactly one Census suburb has it.
    """
    manual = MANUAL_MATCHES if manual is None else manual
    unknown = set(manual.values()) - set(sal_names["sal_code"])
    if unknown:
        raise ValueError(f"Manual matches use unknown suburb codes: {sorted(unknown)}")

    by_council: dict[tuple[str, str], str] = {}
    by_name: dict[str, list[str]] = {}
    for code, name in zip(sal_names["sal_code"], sal_names["sal_name"]):
        base, council = split_name(name)
        by_name.setdefault(base, []).append(code)
        if council:
            by_council[(base, council)] = code

    rows = []
    for locality in sorted(set(localities)):
        code, method, reason = None, None, None
        base, council = split_name(locality)
        if locality in manual:
            code, method = manual[locality], "manual"
        elif council:
            code = by_council.get((base, council))
            method = "council" if code else None
            reason = None if code else "the name in brackets is not a council with a suburb of this name"
        else:
            codes = by_name.get(base, [])
            if len(codes) == 1:
                code, method = codes[0], "name"
            elif codes:
                reason = "several Census suburbs have this name"
            else:
                reason = "no Census suburb has this name"
        rows.append((locality, code, method, reason))

    matches = pd.DataFrame(rows, columns=["locality", "sal_code", "match_method", "unmatched_reason"])
    return matches.merge(sal_names, on="sal_code", how="left")

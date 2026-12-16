"""Valuer-General Victoria annual suburb median sale prices, as one tidy table.

Cleaning keeps every row and adds flags. Choosing which medians to use (for
example, leaving out medians from fewer than 10 sales) happens in the analysis,
where each choice is a named parameter.
"""

from pathlib import Path

import pandas as pd

YEARS = range(2015, 2027)
PRELIMINARY_YEAR = 2026
FIRST_DATA_ROW = 5

LOW_SALES = "^"  # fewer than 10 sales; the median is still published
CARRIED_FORWARD = "*"  # no sales; an earlier median is repeated
NO_VALUE = "-"

FILES = {
    "house": "houses-by-suburb-2015-2025.xlsx",
    "unit": "units-by-suburb-2015-2025.xlsx",
}


def value_column(year: int) -> int:
    """Spreadsheet column holding a year's median; its flag is in the next column."""
    return 1 + 2 * (year - YEARS[0])


def check_layout(raw: pd.DataFrame) -> None:
    """Fail loudly if the header differs from the 2015–2025 release."""
    expected: dict[tuple[int, int], str | int] = {(1, 0): "Locality"}
    for year in YEARS:
        col = value_column(year)
        if year == PRELIMINARY_YEAR:
            expected[(1, col)] = "Prelim"
            expected[(2, col)] = year
        else:
            expected[(1, col)] = year
    for (row, col), want in expected.items():
        found = raw.iat[row, col]
        if isinstance(want, int):
            # Years can be read as floats (2025.0).
            ok = pd.notna(found) and float(found) == want
        else:
            ok = str(found).strip() == want
        if not ok:
            raise ValueError(f"Unexpected header at row {row}, column {col}: {found!r} (expected {want!r})")


def tidy_annual(raw: pd.DataFrame, property_type: str) -> pd.DataFrame:
    """Reshape one annual file, read with header=None, to one row per locality and year."""
    check_layout(raw)
    body = raw.iloc[FIRST_DATA_ROW:]
    body = body[body[0].notna()]
    locality = body[0].astype(str).str.strip().str.upper()

    frames = []
    for year in YEARS:
        col = value_column(year)
        # Medians are stored as text. "-" means no value; any other text is an error.
        values = body[col].replace(NO_VALUE, pd.NA)
        frames.append(
            pd.DataFrame(
                {
                    "locality": locality,
                    "property_type": property_type,
                    "year": year,
                    "median_price": pd.to_numeric(values).astype("Int64"),
                    "flag": body[col + 1].astype("string").str.strip().fillna(""),
                }
            )
        )
    tidy = pd.concat(frames, ignore_index=True)

    unknown = set(tidy["flag"]) - {"", LOW_SALES, CARRIED_FORWARD}
    if unknown:
        raise ValueError(f"Unknown flags: {sorted(unknown)}")
    if tidy.duplicated(["locality", "year"]).any():
        raise ValueError("A locality appears more than once")

    return tidy.assign(
        low_sales=tidy["flag"].eq(LOW_SALES),
        carried_forward=tidy["flag"].eq(CARRIED_FORWARD),
        preliminary=tidy["year"].eq(PRELIMINARY_YEAR),
    )


def load_sales(folder: Path) -> pd.DataFrame:
    """Annual house and unit medians for every locality, 2015–2026."""
    parts = [tidy_annual(pd.read_excel(folder / name, header=None), kind) for kind, name in FILES.items()]
    return pd.concat(parts, ignore_index=True)

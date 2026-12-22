"""Price and wage indexes: real dollars from the Melbourne CPI, and the roll-forward of
Census incomes with the Victorian Wage Price Index (docs/decisions.md, 2026-12-21 and 2026-12-22).

Both ABS files are time series spreadsheets: ten header rows on sheet Data1, then one row
per quarter, dated the first day of the quarter's last month, with one column per series.
"""

from pathlib import Path

import pandas as pd

CPI_SERIES = "A2325811C"  # All groups CPI, Melbourne (6401.0, table 17)
WPI_SERIES = "A2608929K"  # Wage Price Index, Victoria, private and public (6345.0, table 2b)
WPI_SENSITIVITY_SERIES = "A2609309R"  # Wage Price Index, Victoria, public sector (6345.0, table 4b)

REAL_BASE_YEAR = 2025  # real dollars are dollars of this calendar year
CENSUS_QUARTER = pd.Period("2021Q3", freq="Q")  # Census night was 10 August 2021

HEADER_ROWS = 10
SERIES_ID_ROW = 9


def load_series(path: Path, series_id: str) -> pd.Series:
    """One quarterly series from an ABS time series spreadsheet, indexed by quarter."""
    sheet = pd.read_excel(path, sheet_name="Data1", header=None)
    if sheet.iloc[SERIES_ID_ROW, 0] != "Series ID":
        raise ValueError(f"{path.name}: row {SERIES_ID_ROW + 1} is not the Series ID row")
    matches = sheet.columns[sheet.iloc[SERIES_ID_ROW] == series_id]
    if len(matches) != 1:
        raise ValueError(f"{path.name}: expected one column for series {series_id}, found {len(matches)}")
    rows = sheet.iloc[HEADER_ROWS:]
    quarters = pd.PeriodIndex(pd.to_datetime(rows[0]), freq="Q")
    series = pd.Series(rows[matches[0]].astype(float).to_numpy(), index=quarters, name=series_id)
    if series.isna().any() or not series.index.is_monotonic_increasing or series.index.has_duplicates:
        raise ValueError(f"{path.name}: series {series_id} has gaps or out-of-order quarters")
    return series


def annual(series: pd.Series) -> pd.Series:
    """Calendar-year means of a quarterly series. Years without all four quarters are left out."""
    by_year = series.groupby(series.index.year)
    means = by_year.mean()
    return means[by_year.size() == 4]


def _annual_level(series: pd.Series, years):
    """The annual mean for one year (a number) or for each of a Series of years."""
    means = annual(series)
    wanted = pd.Series(years) if not isinstance(years, pd.Series) else years
    missing = sorted(set(wanted) - set(means.index))
    if missing:
        raise ValueError(f"series {series.name} has no complete calendar year for {missing}")
    levels = wanted.map(means)
    return levels if isinstance(years, pd.Series) else float(levels.iloc[0])


def to_real(value, year, cpi: pd.Series, base_year: int = REAL_BASE_YEAR):
    """Dollars of `year` expressed in dollars of `base_year`. `value` and `year` may be
    numbers or aligned Series, for example two columns of one table."""
    return value * _annual_level(cpi, base_year) / _annual_level(cpi, year)


def roll_forward(income, to_year, wpi: pd.Series, from_quarter: pd.Period = CENSUS_QUARTER):
    """An income reported in `from_quarter`, grown with the wage index to the mean of `to_year`.

    The result is an estimate: the index holds the mix of jobs fixed, so it leaves out
    promotions, changes in hours and changes in who lives in a suburb.
    """
    if from_quarter not in wpi.index:
        raise ValueError(f"series {wpi.name} has no value for {from_quarter}")
    return income * _annual_level(wpi, to_year) / wpi[from_quarter]

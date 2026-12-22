"""Interest rate scenarios from RBA tables F6 and A2 (docs/decisions.md, 2026-12-21).

Rates are scenarios, never forecasts:
- low: the lowest rate on new owner-occupier variable loans in F6;
- recent peak: the highest F6 rate;
- historical average: the mean cash rate target since AVERAGE_FROM, plus the mean
  margin of the F6 rate over the cash rate.

Rates are in per cent per annum, as the RBA publishes them. Each scenario ends at the last
month of F6, so both tables cover the same period.
"""

import csv
from pathlib import Path

import pandas as pd

F6_SERIES = "FLRHOFVA"  # new owner-occupier variable loans, all institutions
CASH_RATE_SERIES = "ARBAMPCNCRT"  # cash rate target, as announced
AVERAGE_FROM = pd.Period("2004-07", freq="M")
SCENARIOS = ["low", "historical_average", "recent_peak"]

F6_DATE_FORMAT = "%d/%m/%Y"  # month-end dates, for example 31/10/2026
A2_DATE_FORMAT = "%d-%b-%Y"  # announcement dates, for example 04-Nov-2026


def _read_rba(path: Path, series_id: str, date_format: str) -> pd.Series:
    """One column of an RBA statistical table as text, indexed by date. The files open with
    a one-field title line and end with blank padding rows, so they are read with csv."""
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.reader(file))
    header = next((i for i, row in enumerate(rows) if row and row[0] == "Series ID"), None)
    if header is None or series_id not in rows[header]:
        raise ValueError(f"{path.name}: no column for series {series_id}")
    column = rows[header].index(series_id)
    body = [row for row in rows[header + 1 :] if row and row[0]]
    dates = pd.to_datetime([row[0] for row in body], format=date_format)
    return pd.Series([row[column] for row in body], index=dates, name=series_id)


def _parse_rate(text: str) -> float:
    """A rate, or the midpoint of a target range such as "17.00 to 17.50" (used only in 1990)."""
    bounds = [float(part) for part in text.split(" to ")]
    return sum(bounds) / len(bounds)


def load_mortgage_rates(path: Path, series_id: str = F6_SERIES) -> pd.Series:
    """Monthly F6 rates, indexed by month."""
    text = _read_rba(path, series_id, F6_DATE_FORMAT)
    rates = pd.Series(text.astype(float).to_numpy(), index=text.index.to_period("M"), name=series_id)
    expected = pd.period_range(rates.index[0], rates.index[-1], freq="M")
    if not rates.index.equals(expected):
        raise ValueError(f"{path.name}: series {series_id} has missing or repeated months")
    return rates


def load_cash_rate(path: Path, until: pd.Period, series_id: str = CASH_RATE_SERIES) -> pd.Series:
    """The cash rate target at the end of each month, from the first announcement to `until`.
    Months without a decision carry the last announced rate."""
    text = _read_rba(path, series_id, A2_DATE_FORMAT)
    changes = text.map(_parse_rate)
    month_end = changes.groupby(changes.index.to_period("M")).last()
    months = pd.period_range(month_end.index[0], until, freq="M")
    return month_end.reindex(months).ffill().rename(series_id)


def margin(mortgage: pd.Series, cash: pd.Series) -> pd.Series:
    """F6 rate less the cash rate target, in percentage points, for each F6 month."""
    missing = mortgage.index.difference(cash.index)
    if len(missing):
        raise ValueError(f"no cash rate for {missing[0]} to {missing[-1]}")
    return (mortgage - cash[mortgage.index]).rename("margin")


def scenarios(mortgage: pd.Series, cash: pd.Series, average_from: pd.Period = AVERAGE_FROM) -> pd.DataFrame:
    """The three rate scenarios, with the months each rests on."""
    end = mortgage.index[-1]
    if average_from < cash.index[0]:
        raise ValueError(f"the cash rate series starts in {cash.index[0]}, after {average_from}")
    history = cash[average_from:end]
    rows = {
        "low": (mortgage.min(), mortgage.idxmin(), mortgage.idxmin()),
        "historical_average": (history.mean() + margin(mortgage, cash).mean(), average_from, end),
        "recent_peak": (mortgage.max(), mortgage.idxmax(), mortgage.idxmax()),
    }
    table = pd.DataFrame.from_dict(rows, orient="index", columns=["rate", "from", "to"])
    return table.loc[SCENARIOS]

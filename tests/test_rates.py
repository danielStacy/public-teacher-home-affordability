"""Expected values are read by hand from the RBA files (months shown in each comment)."""

from pathlib import Path

import pandas as pd
import pytest

from affordability import rates

RBA = Path(__file__).resolve().parents[1] / "data" / "raw" / "rba-interest-rates"
F6 = rates.load_mortgage_rates(RBA / "f6-data.csv")
CASH = rates.load_cash_rate(RBA / "a2-data.csv", until=F6.index[-1])


def month(text: str) -> pd.Period:
    return pd.Period(text, freq="M")


def test_mortgage_rates_are_monthly():
    assert F6.index[0] == month("2019-07")
    assert F6.index[-1] == month("2026-10")
    assert F6[month("2019-07")] == 3.5
    assert F6[month("2022-04")] == 2.4


def test_cash_rate_carries_between_decisions():
    assert CASH[month("2026-05")] == 4.35  # announced 6 May 2026
    assert CASH[month("2026-08")] == 4.35  # no decision in June, July or August
    assert CASH[month("2026-09")] == 4.60  # announced 30 September 2026
    assert CASH.index[-1] == F6.index[-1]


def test_cash_rate_range_uses_the_midpoint():
    assert CASH[month("1990-01")] == 17.25  # "17.00 to 17.50"


def test_cash_rate_extends_to_until():
    longer = rates.load_cash_rate(RBA / "a2-data.csv", until=month("2027-03"))
    assert longer[month("2027-03")] == 4.85  # last announced 4 November 2026


def test_unknown_series_is_refused():
    with pytest.raises(ValueError, match="no column for series"):
        rates.load_mortgage_rates(RBA / "f6-data.csv", series_id="NOTASERIES")


def test_margin_is_f6_less_cash_rate():
    spread = rates.margin(F6, CASH)
    assert spread.index.equals(F6.index)
    assert spread[month("2026-10")] == pytest.approx(6.5 - 4.60)


def test_margin_needs_a_cash_rate_for_every_month():
    with pytest.raises(ValueError, match="no cash rate for 2026-01 to 2026-10"):
        rates.margin(F6, CASH[:"2025-12"])


def test_low_and_peak_come_from_f6():
    table = rates.scenarios(F6, CASH)
    assert list(table.index) == rates.SCENARIOS
    assert table.loc["low"].tolist() == [2.4, month("2022-04"), month("2022-04")]
    assert table.loc["recent_peak"].tolist() == [6.5, month("2026-10"), month("2026-10")]


def test_historical_average_by_hand():
    # Cash rate, January to October 2026: 3.60, 3.85, 4.10, 4.10, then 4.35 four times and 4.60 twice.
    cash_mean = (3.60 + 3.85 + 4.10 * 2 + 4.35 * 4 + 4.60 * 2) / 10
    table = rates.scenarios(F6, CASH, average_from=month("2026-01"))
    assert table.loc["historical_average", "rate"] == pytest.approx(cash_mean + rates.margin(F6, CASH).mean())
    assert table.loc["historical_average", "from"] == month("2026-01")
    assert table.loc["historical_average", "to"] == month("2026-10")


def test_historical_average_matches_the_decision():
    # docs/decisions.md (2026-12-21) reports about 5.5%; F5's average since July 2004 was 5.8%.
    assert rates.scenarios(F6, CASH).loc["historical_average", "rate"] == pytest.approx(5.47, abs=0.01)


def test_average_cannot_start_before_the_cash_rate():
    with pytest.raises(ValueError, match="starts in 1990-01"):
        rates.scenarios(F6, CASH, average_from=month("1985-01"))

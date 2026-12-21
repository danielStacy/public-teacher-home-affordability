from pathlib import Path

import pandas as pd
import pytest

from affordability import help_debt
from affordability import tax

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
TAX_RATES = tax.load_rates(RAW / "ato-tax-rates")
HELP_RATES = help_debt.load_help_rates(
    RAW / "education-student-contributions" / "student-contribution-amounts.csv",
    RAW / "ato-tax-rates" / "help-indexation-rates.csv",
)


def flat_rates(fee: float, rate: float, years: range) -> help_debt.HelpRates:
    return help_debt.HelpRates(fees=pd.Series(fee, index=years), indexation=pd.Series(rate, index=years))


def test_study_years():
    assert help_debt.study_years(2020) == [2017, 2018, 2019, 2020]


def test_fees_are_first_indexed_the_following_june():
    rates = flat_rates(1000, 0.10, range(2017, 2023))
    rows = help_debt.track_balance(TAX_RATES, rates, 2018, {"2020-21": 0}, years_of_study=2).set_index("income_year")
    assert rows.loc["2017-18", "closing_balance"] == pytest.approx(1000)
    assert rows.loc["2018-19", "indexation"] == pytest.approx(100)
    assert rows.loc["2018-19", "closing_balance"] == pytest.approx(2100)
    assert rows.loc["2019-20", "closing_balance"] == pytest.approx(2310)


def test_2025_reduction_comes_before_indexation():
    # ATO example: a $90,000 balance is cut by $18,000 and the $72,000 left is indexed at 3.2%.
    rates = flat_rates(90_000, 0.032, range(2024, 2026))
    rows = help_debt.track_balance(TAX_RATES, rates, 2024, {"2025-26": 0}, years_of_study=1).set_index("income_year")
    assert rows.loc["2025-26", "reduction"] == pytest.approx(18_000)
    assert rows.loc["2025-26", "closing_balance"] == pytest.approx(72_000 * 1.032)


def test_repayment_credited_after_the_next_indexation():
    rates = flat_rates(10_000, 0.10, range(2020, 2023))
    rows = help_debt.track_balance(TAX_RATES, rates, 2020, {"2020-21": 72_058, "2021-22": 0}, years_of_study=1)
    rows = rows.set_index("income_year")
    due = 0.045 * 72_058  # 2020-21 rules: 4.5% of the whole income
    assert rows.loc["2020-21", "repayment"] == pytest.approx(due)
    # Indexed on 1 June 2021 before the 2020-21 repayment is credited.
    assert rows.loc["2021-22", "indexation"] == pytest.approx(1_000)
    assert rows.loc["2021-22", "closing_balance"] == pytest.approx(11_000 - due)


def test_repayment_stops_at_zero():
    rates = flat_rates(1_000, 0.0, range(2020, 2023))
    rows = help_debt.track_balance(TAX_RATES, rates, 2020, {"2020-21": 72_058, "2021-22": 72_058}, years_of_study=1)
    rows = rows.set_index("income_year")
    assert rows.loc["2020-21", "repayment"] == pytest.approx(1_000)  # less than the $3,243 withheld
    assert rows.loc["2021-22", "repayment"] == 0
    assert rows.loc["2021-22", "closing_balance"] == 0


def test_2021_graduate_debt_from_course_fees():
    # Studied 2017-2020; balance on graduation before any repayment.
    rows = help_debt.track_balance(TAX_RATES, HELP_RATES, 2020, {"2020-21": 0}).set_index("income_year")
    fees = 6349 * 1.019 * 1.018 * 1.018 + 6444 * 1.018 * 1.018 + 6566 * 1.018 + 6684
    assert rows.loc["2020-21", "closing_balance"] == pytest.approx(fees)


def test_missing_fee_year_raises():
    with pytest.raises(ValueError):
        help_debt.track_balance(TAX_RATES, HELP_RATES, 2010, {"2020-21": 0})  # fees start in 2010


OLDER_THRESHOLDS = RAW / "aph-higher-education-chronology" / "help-repayment-rates.csv"


def test_older_thresholds_load_alongside_ato():
    rates = tax.load_rates(RAW / "ato-tax-rates", OLDER_THRESHOLDS)
    # 2015-16: 5% on the whole income up to $69,949, then 5.5% from $69,950
    assert tax.help_repayment(rates, "2015-16", 69_949) == pytest.approx(0.05 * 69_949)
    assert tax.help_repayment(rates, "2015-16", 69_950) == pytest.approx(0.055 * 69_950)


def test_older_thresholds_must_not_repeat_ato_years(tmp_path):
    repeat = tmp_path / "repeat.csv"
    repeat.write_text("income_year,income_from_aud,method,base_aud,rate,over_aud,source\n2020-21,0,nil,0,0,0,x\n")
    with pytest.raises(ValueError):
        tax.load_rates(RAW / "ato-tax-rates", repeat)


def test_2015_graduate_debt_from_course_fees():
    # Studied 2012-2015 (Appendix A Band 1 fees); balance at graduation before any repayment.
    rows = help_debt.track_balance(TAX_RATES, HELP_RATES, 2015, {"2015-16": 0}).set_index("income_year")
    fees = 5648 * 1.020 * 1.026 * 1.021 + 5868 * 1.026 * 1.021 + 6044 * 1.021 + 6152
    assert rows.loc["2015-16", "closing_balance"] == pytest.approx(fees)

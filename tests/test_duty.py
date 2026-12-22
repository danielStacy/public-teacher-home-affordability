"""Expected values are the SRO's worked examples where they exist, otherwise worked by hand
from the rates in the Duties Act (shown in each comment)."""

from datetime import date
from pathlib import Path

import pandas as pd
import pytest

from affordability import duty

RULES_FOLDER = Path(__file__).resolve().parents[1] / "data" / "raw" / "sro-land-transfer-duty"
RULES = duty.load_rules(RULES_FOLDER)
NOW = date(2026, 1, 1)


@pytest.mark.parametrize("amount, expected", [(10.4, 10), (10.5, 10), (10.51, 11), (24_713.33, 24_713)])
def test_round_duty_halves_round_down(amount, expected):
    assert duty.round_duty(amount) == expected


@pytest.mark.parametrize(
    "value, general, home",
    [(400_000, 19_070, 16_370), (550_000, 28_070, 24_970)],  # SRO principal place of residence page
)
def test_sro_worked_examples(value, general, home):
    result = duty.duty(RULES, value, NOW, first_home_buyer=False)
    assert result["general_duty"] == general
    assert result["duty"] == home
    assert result["concessions"] == ["principal_place_of_residence"]


def test_concession_stops_above_550000():
    result = duty.duty(RULES, 550_001, NOW, first_home_buyer=False)
    assert result["duty"] == result["general_duty"] and result["concessions"] == []


@pytest.mark.parametrize("value", [300_000, 600_000])
def test_first_home_buyer_pays_nothing_up_to_600000(value):
    assert duty.duty(RULES, value, NOW)["duty"] == 0


@pytest.mark.parametrize(
    "value, expected",
    [
        (700_000, 24_713),  # 100,000 / 150,000 × ($2,870 + 6% × $570,000 = $37,070)
        (750_000, 40_070),  # the taper reaches full duty: $2,870 + 6% × $620,000
        (750_001, 40_070),  # $40,070.06, no concession
    ],
)
def test_first_home_buyer_concession_tapers_to_750000(value, expected):
    assert duty.duty(RULES, value, NOW)["duty"] == expected


@pytest.mark.parametrize(
    "value, expected",
    [
        (500_000, 10_985),  # 50% of $18,370 + 6% × $60,000
        (580_000, 14_935),  # above $550,000 the reduction applies to the general rate: 50% of $29,870
        (700_000, 37_070),  # no reduction above $600,000
    ],
)
def test_first_home_buyer_reduction_2014_to_2017(value, expected):
    assert duty.duty(RULES, value, date(2016, 3, 1))["duty"] == expected


def test_waiver_applies_after_other_concessions():
    # 2021: the first home buyer concession, then 25% off: 0.75 × $24,713.33 = $18,535
    result = duty.duty(RULES, 700_000, date(2021, 3, 1))
    assert result["duty"] == 18_535
    assert result["concessions"] == ["first_home_buyer_concession", "residential_waiver_established"]


def test_waiver_rounds_half_down():
    # 0.75 × ($2,870 + 6% × $670,000 = $43,070) = $32,302.50
    assert duty.duty(RULES, 800_000, date(2021, 3, 1), first_home_buyer=False)["duty"] == 32_302


def test_waiver_ended_30_june_2021():
    assert duty.duty(RULES, 800_000, date(2021, 7, 1), first_home_buyer=False)["duty"] == 43_070


def test_whole_value_rate_above_960000():
    assert duty.duty(RULES, 1_000_000, NOW)["duty"] == 55_000  # 5.5% of the whole value


def test_premium_rate_from_july_2021():
    assert duty.duty(RULES, 2_500_000, date(2021, 6, 30))["duty"] == 137_500  # 5.5% of $2.5m
    assert duty.duty(RULES, 2_500_000, date(2021, 7, 1))["duty"] == 142_500  # $110,000 + 6.5% × $500,000


def test_dates_before_the_rates_raise():
    with pytest.raises(ValueError, match="no general duty rates"):
        duty.duty(RULES, 500_000, date(2008, 5, 5))


def test_unknown_concession_is_refused(tmp_path):
    for name in ["land-transfer-duty-rates.csv", "duty-concessions.csv"]:
        (tmp_path / name).write_bytes((RULES_FOLDER / name).read_bytes())
    extra = pd.read_csv(tmp_path / "duty-concessions.csv")
    extra.loc[len(extra)] = extra.iloc[-1].replace({extra.iloc[-1]["concession"]: "new_concession"})
    extra.to_csv(tmp_path / "duty-concessions.csv", index=False)
    with pytest.raises(ValueError, match="new_concession"):
        duty.load_rules(tmp_path)

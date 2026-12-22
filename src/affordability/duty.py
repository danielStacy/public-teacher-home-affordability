"""Victorian land transfer (stamp) duty on a home, from the rules in data/raw/sro-land-transfer-duty/.

Assumptions (each a named parameter, or stated here):
- FIRST_HOME_BUYER: the buyer qualifies for first home buyer relief.
- The home is bought to live in, so the principal place of residence concession applies.
- The home is established, not bought off the plan, and the sale price is the dutiable value.
- The sale date stands in for both the contract and the settlement date.
"""

import math
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import pandas as pd

FIRST_HOME_BUYER = True

# The order concessions are applied in. The SRO applies the 2020-21 waiver after all
# other concessions. A concession not listed here is an error, not silently skipped.
CONCESSION_ORDER = [
    "principal_place_of_residence",
    "first_home_buyer_reduction",
    "first_home_buyer_exemption",
    "first_home_buyer_concession",
    "residential_waiver_established",
]

# Section 57JA(3): the concession tapers from no duty at $600,000 to full duty at $750,000.
CONCESSION_FLOOR = 600_000
CONCESSION_WIDTH = 150_000


@dataclass(frozen=True)
class DutyRules:
    rates: pd.DataFrame
    concessions: pd.DataFrame


def load_rules(folder: Path) -> DutyRules:
    rates = pd.read_csv(folder / "land-transfer-duty-rates.csv", parse_dates=["contract_from", "contract_to"])
    concessions = pd.read_csv(folder / "duty-concessions.csv", parse_dates=["from", "to"])
    unknown = set(concessions["concession"]) - set(CONCESSION_ORDER)
    if unknown:
        raise ValueError(f"concessions with no place in CONCESSION_ORDER: {sorted(unknown)}")
    return DutyRules(rates, concessions)


def round_duty(amount: float) -> int:
    """To the nearest whole dollar, with 50 cents rounding down (Duties Act s. 28(1))."""
    return math.ceil(round(amount, 6) - 0.5)


def scheduled_duty(rules: DutyRules, schedule: str, value: float, on: date) -> float:
    """Duty from one rate schedule, before rounding."""
    when = pd.Timestamp(on)
    rows = rules.rates[
        (rules.rates["schedule"] == schedule)
        & (rules.rates["contract_from"] <= when)
        & (rules.rates["contract_to"].isna() | (rules.rates["contract_to"] >= when))
    ]
    if rows.empty:
        raise ValueError(f"no {schedule} duty rates for {on}")
    band = rows[rows["value_above_aud"] < value].sort_values("value_above_aud").iloc[-1]
    if band["method"] == "whole_value":
        return band["rate"] * value
    return band["base_aud"] + band["rate"] * (value - band["excess_over_aud"])


def _concessions_in_force(rules: DutyRules, value: float, on: date, first_home_buyer: bool) -> pd.DataFrame:
    when = pd.Timestamp(on)
    c = rules.concessions
    rows = c[
        (c["from"] <= when)
        & (c["to"].isna() | (c["to"] >= when))
        & (c["value_above_aud"] < value)
        & (value <= c["value_up_to_aud"])
    ]
    if not first_home_buyer:
        rows = rows[~rows["concession"].str.startswith("first_home_buyer")]
    return rows.sort_values("concession", key=lambda s: s.map(CONCESSION_ORDER.index))


def duty(
    rules: DutyRules,
    value: float,
    on: date,
    first_home_buyer: bool = FIRST_HOME_BUYER,
) -> dict:
    """Duty payable on a home bought to live in, with the general-rate duty for comparison."""
    general = scheduled_duty(rules, "general", value, on)
    amount = general
    applied = []
    for row in _concessions_in_force(rules, value, on, first_home_buyer).itertuples():
        if row.method == "schedule":
            amount = scheduled_duty(rules, row.concession, value, on)
        elif row.method == "share":
            amount *= 1 - row.reduction
        elif row.method == "sliding":
            amount *= (value - CONCESSION_FLOOR) / CONCESSION_WIDTH
        else:
            raise ValueError(f"unknown concession method: {row.method}")
        applied.append(row.concession)
    return {
        "value": value,
        "general_duty": round_duty(general),
        "concessions": applied,
        "duty": round_duty(amount),
    }

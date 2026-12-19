"""Teacher income bands and the Census suburbs that fall in them.

A reference teacher is one step on the classroom teacher scale, as a single
income or as a couple of two teachers on the same step. Their band is a range
around gross weekly pay, because the Census reports gross household income.
See docs/decisions.md (2026-12-17).
"""

from datetime import date
from pathlib import Path

import pandas as pd

CENSUS_NIGHT = date(2021, 8, 10)
REFERENCE_STEPS = {"1-1": "graduate", "2-1": "mid-career", "2-6": "top of scale"}
HOUSEHOLDS = {"single": 1, "couple": 2}  # number of teacher incomes
BAND_WIDTH = 0.10  # each side of gross weekly pay
MIN_SUBURBS = 20  # fewer matched suburbs than this is too few for a typical price
WEEKS_PER_YEAR = 365 / 7


def load_pay_rates(path: Path) -> pd.DataFrame:
    return pd.read_csv(path, parse_dates=["effective_from"])


def salary_on(pay_rates: pd.DataFrame, step: str, on: date) -> int:
    """Annual salary for a step on a date: the latest rate in effect by then."""
    rates = pay_rates[(pay_rates["step"] == step) & (pay_rates["effective_from"] <= pd.Timestamp(on))]
    if rates.empty:
        raise ValueError(f"no pay rate for step {step} on or before {on}")
    return int(rates.sort_values("effective_from")["annual_salary_aud"].iloc[-1])


def reference_teachers(
    pay_rates: pd.DataFrame,
    on: date = CENSUS_NIGHT,
    steps: dict[str, str] = REFERENCE_STEPS,
    band_width: float = BAND_WIDTH,
) -> pd.DataFrame:
    """One row per household type and step, with gross weekly income and its band."""
    rows = []
    for household, earners in HOUSEHOLDS.items():
        for step, stage in steps.items():
            weekly = earners * salary_on(pay_rates, step, on) / WEEKS_PER_YEAR
            rows.append(
                {
                    "household": household,
                    "step": step,
                    "stage": stage,
                    "annual_gross": earners * salary_on(pay_rates, step, on),
                    "weekly_gross": weekly,
                    "band_low": weekly * (1 - band_width),
                    "band_high": weekly * (1 + band_width),
                }
            )
    return pd.DataFrame(rows)


def match_suburbs(
    teachers: pd.DataFrame,
    census_suburbs: pd.DataFrame,
    min_suburbs: int = MIN_SUBURBS,
) -> pd.DataFrame:
    """Greater Melbourne Census suburbs whose median household income is in each band.

    Returns one row per reference teacher and matched suburb. `reported` is False
    for every row of a group with fewer than `min_suburbs` suburbs.
    """
    melbourne = census_suburbs[census_suburbs["in_greater_melbourne"].eq(True)]
    melbourne = melbourne.dropna(subset=["median_household_income_weekly"])
    pairs = teachers.merge(melbourne[["sal_code", "sal_name", "median_household_income_weekly"]], how="cross")
    income = pairs["median_household_income_weekly"]
    matched = pairs[(income >= pairs["band_low"]) & (income <= pairs["band_high"])].copy()
    counts = matched.groupby(["household", "step"])["sal_code"].transform("nunique")
    matched["reported"] = counts >= min_suburbs
    return matched.reset_index(drop=True)


def group_sizes(teachers: pd.DataFrame, matched: pd.DataFrame, min_suburbs: int = MIN_SUBURBS) -> pd.DataFrame:
    """Matched suburbs per reference teacher, including groups that matched none."""
    counts = matched.groupby(["household", "step"])["sal_code"].nunique().rename("suburbs")
    sizes = teachers.merge(counts, on=["household", "step"], how="left")
    sizes["suburbs"] = sizes["suburbs"].fillna(0).astype(int)
    sizes["reported"] = sizes["suburbs"] >= min_suburbs
    return sizes

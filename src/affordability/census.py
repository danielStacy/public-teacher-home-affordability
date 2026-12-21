"""ABS Census 2021 suburb tables for Victoria: G02 medians and G33 household income."""

import re
from pathlib import Path

import pandas as pd

G02_COLUMNS = {
    "SAL_CODE_2021": "sal_code",
    "Median_tot_hhd_inc_weekly": "median_household_income_weekly",
    "Median_tot_fam_inc_weekly": "median_family_income_weekly",
    "Median_tot_prsnl_inc_weekly": "median_personal_income_weekly",
    "Median_mortgage_repay_monthly": "median_mortgage_repayment_monthly",
    "Median_rent_weekly": "median_rent_weekly",
    "Median_age_persons": "median_age",
    "Average_household_size": "average_household_size",
    "Average_num_psns_per_bedroom": "average_persons_per_bedroom",
}
G02_AVERAGES = ["average_household_size", "average_persons_per_bedroom"]

# G33 weekly household income ranges, in order: (label, lowest dollar, highest dollar).
INCOME_RANGES = {
    "neg_nil": ("Negative or nil", None, 0),
    "1_149": ("$1-$149", 1, 149),
    "150_299": ("$150-$299", 150, 299),
    "300_399": ("$300-$399", 300, 399),
    "400_499": ("$400-$499", 400, 499),
    "500_649": ("$500-$649", 500, 649),
    "650_799": ("$650-$799", 650, 799),
    "800_999": ("$800-$999", 800, 999),
    "1000_1249": ("$1,000-$1,249", 1000, 1249),
    "1250_1499": ("$1,250-$1,499", 1250, 1499),
    "1500_1749": ("$1,500-$1,749", 1500, 1749),
    "1750_1999": ("$1,750-$1,999", 1750, 1999),
    "2000_2499": ("$2,000-$2,499", 2000, 2499),
    "2500_2999": ("$2,500-$2,999", 2500, 2999),
    "3000_3499": ("$3,000-$3,499", 3000, 3499),
    "3500_3999": ("$3,500-$3,999", 3500, 3999),
    "4000_more": ("$4,000 or more", 4000, None),
    "partial": ("Partial income stated", None, None),
    "not_stated": ("All incomes not stated", None, None),
}
HOUSEHOLD_TYPES = ["family", "non_family", "all"]


def load_g02(path: Path) -> pd.DataFrame:
    """Selected suburb medians and averages, with 0 treated as missing."""
    g02 = pd.read_csv(path)
    missing = set(G02_COLUMNS) - set(g02.columns)
    if missing:
        raise ValueError(f"G02 is missing columns: {sorted(missing)}")
    g02 = g02.rename(columns=G02_COLUMNS)[list(G02_COLUMNS.values())]

    # The ABS writes 0 when there is no data (for example, too few people), so 0 is missing, not $0.
    values = g02.columns.drop("sal_code")
    g02[values] = g02[values].mask(g02[values].eq(0))
    medians = values.drop(G02_AVERAGES)
    g02[medians] = g02[medians].round().astype("Int64")
    g02[G02_AVERAGES] = g02[G02_AVERAGES].astype("Float64")
    return g02


def parse_g33_column(name: str) -> tuple[str, str]:
    """Return (income range key or "total", household type) for a G33 column name.

    The ABS abbreviates inconsistently (Fam_households, Family_households,
    Famly_househld), so names are matched by pattern.
    """
    if name.endswith("_Tot"):
        household = "all"
    elif re.search(r"non_?f", name, re.IGNORECASE):
        household = "non_family"
    else:
        household = "family"

    if name.startswith("Tot_"):
        return "total", household
    if name.startswith("Neg"):
        return "neg_nil", household
    if name.startswith("Part"):
        return "partial", household
    if name.startswith("All_inc"):
        return "not_stated", household
    m = re.match(r"HI_(\d+_(?:\d+|more))_", name)
    if m and m.group(1) in INCOME_RANGES:
        return m.group(1), household
    raise ValueError(f"Unrecognised G33 column: {name}")


def g33_columns(columns: pd.Index) -> dict[str, tuple[str, str]]:
    """Map each G33 data column to (range, household type), checking each pair appears once."""
    parsed = {c: parse_g33_column(c) for c in columns if c != "SAL_CODE_2021"}
    expected = {(r, h) for r in [*INCOME_RANGES, "total"] for h in HOUSEHOLD_TYPES}
    found = list(parsed.values())
    if sorted(found) != sorted(expected):
        raise ValueError("G33 columns do not match the expected income ranges and household types")
    return parsed


def tidy_g33(g33: pd.DataFrame) -> pd.DataFrame:
    """Households by suburb, household type and weekly income range (one row each).

    The ABS adds small random changes to protect privacy, so ranges may not add
    up exactly to the published totals. Use household_totals() for counts.
    """
    parsed = g33_columns(g33.columns)
    long = g33.melt(id_vars="SAL_CODE_2021", var_name="column", value_name="households")
    long[["range_key", "household_type"]] = pd.DataFrame(
        long["column"].map(parsed).tolist(), index=long.index
    )
    long = long[long["range_key"] != "total"]

    labels = [label for label, _, _ in INCOME_RANGES.values()]
    info = pd.DataFrame(
        [(key, label, low, high) for key, (label, low, high) in INCOME_RANGES.items()],
        columns=["range_key", "income_range", "income_min_weekly", "income_max_weekly"],
    )
    long = long.merge(info, on="range_key")
    long["income_range"] = pd.Categorical(long["income_range"], categories=labels, ordered=True)
    long["income_stated"] = ~long["range_key"].isin(["partial", "not_stated"])
    for col in ["income_min_weekly", "income_max_weekly", "households"]:
        long[col] = long[col].astype("Int64")

    long = long.rename(columns={"SAL_CODE_2021": "sal_code"})
    columns = ["sal_code", "household_type", "income_range", "income_min_weekly",
               "income_max_weekly", "income_stated", "households"]
    return long[columns].sort_values(["sal_code", "household_type", "income_range"]).reset_index(drop=True)


def household_totals(g33: pd.DataFrame) -> pd.DataFrame:
    """Published household counts by suburb: all, family and non-family."""
    g33_columns(g33.columns)  # check the layout
    return pd.DataFrame(
        {
            "sal_code": g33["SAL_CODE_2021"],
            "households": g33["Tot_Tot"].astype("Int64"),
            "family_households": g33["Tot_Family_households"].astype("Int64"),
            "non_family_households": g33["Tot_Non_family_households"].astype("Int64"),
        }
    )

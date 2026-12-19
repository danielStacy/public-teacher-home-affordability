"""Sale prices in matched suburbs, summarised across suburbs.

Each Valuer-General locality keeps its own median and takes the income of the
Census suburb that contains it (docs/decisions.md, 2026-12-16). The summary is
the median of suburb medians: the typical suburb's median price, not the
typical price paid.
"""

import pandas as pd

INCLUDE_LOW_SALES = False  # medians from fewer than 10 sales are left out by default


def attach_prices(
    matched: pd.DataFrame,
    suburbs: pd.DataFrame,
    sales: pd.DataFrame,
    year: int,
    include_low_sales: bool = INCLUDE_LOW_SALES,
) -> pd.DataFrame:
    """One row per matched suburb, locality and property type with a usable median for `year`."""
    usable = sales[(sales["year"] == year) & sales["median_price"].notna() & ~sales["carried_forward"]]
    if not include_low_sales:
        usable = usable[~usable["low_sales"]]
    localities = matched.merge(suburbs[["locality", "sal_code"]], on="sal_code", validate="many_to_many")
    return localities.merge(usable[["locality", "property_type", "median_price", "low_sales"]], on="locality")


def summarise(prices: pd.DataFrame, by: list[str]) -> pd.DataFrame:
    """Count of suburbs and localities, and the median and quartiles of locality medians."""
    grouped = prices.groupby(by)
    summary = pd.DataFrame(
        {
            "suburbs": grouped["sal_code"].nunique(),
            "localities": grouped["locality"].nunique(),
            "median": grouped["median_price"].median(),
            "p25": grouped["median_price"].quantile(0.25),
            "p75": grouped["median_price"].quantile(0.75),
        }
    )
    return summary.reset_index()

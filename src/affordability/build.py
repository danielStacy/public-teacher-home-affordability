"""Build the processed tables in data/processed/ from the raw files.

Run from the repository root:

    uv run python -m affordability.build
"""

from pathlib import Path

import pandas as pd

from affordability import census, geography, sales

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"

CENSUS = RAW / "abs-census-2021"
ASGS = RAW / "abs-asgs-2021"


def main() -> None:
    PROCESSED.mkdir(parents=True, exist_ok=True)

    print("Reading sales files...")
    sales_table = sales.load_sales(RAW / "vgv-property-sales")

    print("Reading Census and geography files (about a minute)...")
    sal_names = geography.load_sal_names(CENSUS / "2021Census_geog_desc_1st_2nd_3rd_release.xlsx")
    sal_alloc, mb_alloc = geography.read_allocation_files(ASGS / "SAL_2021_AUST.xlsx", ASGS / "MB_2021_AUST.xlsx")
    melbourne = geography.greater_melbourne_share(sal_alloc, mb_alloc)
    g02 = census.load_g02(CENSUS / "2021Census_G02_VIC_SAL.csv")
    g33 = pd.read_csv(CENSUS / "2021Census_G33_VIC_SAL.csv")

    census_suburbs = (
        sal_names.merge(melbourne, on="sal_code", how="left", validate="one_to_one")
        .merge(g02, on="sal_code", how="left", validate="one_to_one")
        .merge(census.household_totals(g33), on="sal_code", how="left", validate="one_to_one")
    )
    suburbs = geography.match_localities(sales_table["locality"], sal_names).merge(
        melbourne, on="sal_code", how="left", validate="many_to_one"
    )
    tables = {
        "sales": sales_table,
        "census_suburbs": census_suburbs,
        "census_household_income": census.tidy_g33(g33).query("sal_code in @sal_names.sal_code"),
        "suburbs": suburbs,
    }
    for name, table in tables.items():
        table.to_parquet(PROCESSED / f"{name}.parquet", index=False)
        print(f"  {name}.parquet: {len(table):,} rows")

    matched = suburbs["sal_code"].notna()
    print(
        f"Matched {matched.sum()} of {len(suburbs)} localities; "
        f"{suburbs['in_greater_melbourne'].eq(True).sum()} are in Greater Melbourne."
    )


if __name__ == "__main__":
    main()

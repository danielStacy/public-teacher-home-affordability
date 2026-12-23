"""Build the processed tables in data/processed/ from the raw files.

Run from the repository root:

    uv run python -m affordability.build
"""

from pathlib import Path

import pandas as pd

from affordability import census, geography, rents, sales

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"

CENSUS = RAW / "abs-census-2021"
ASGS = RAW / "abs-asgs-2021"
RENTAL = RAW / "homes-vic-rental-report"
GROUP_RENTS = RENTAL / "moving-annual-median-rent-suburb-and-town-june-quarter-2026.xlsx"
LGA_RENTS = RENTAL / "quarterly-median-rents-local-government-area-june-quarter-2026.xlsx"


def main() -> None:
    PROCESSED.mkdir(parents=True, exist_ok=True)

    print("Reading sales files...")
    sales_table = sales.load_sales(RAW / "vgv-property-sales")

    print("Reading Census and geography files (about two minutes)...")
    sal_names = geography.load_sal_names(CENSUS / "2021Census_geog_desc_1st_2nd_3rd_release.xlsx")
    sal_alloc, mb_alloc = geography.read_allocation_files(ASGS / "SAL_2021_AUST.xlsx", ASGS / "MB_2021_AUST.xlsx")
    melbourne = geography.greater_melbourne_share(sal_alloc, mb_alloc)
    lga_alloc = pd.read_excel(ASGS / "LGA_2021_AUST.xlsx", usecols=["MB_CODE_2021", "LGA_NAME_2021"], dtype=str)
    suburb_lgas = rents.suburb_lga(sal_alloc, lga_alloc, mb_alloc).query("sal_code in @sal_names.sal_code")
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
    print("Reading Rental Report files...")
    group_rents = rents.load_rents(GROUP_RENTS)
    lga_rents = rents.load_rents(LGA_RENTS)
    rental_groups = rents.group_concordance(group_rents, sal_names)

    tables = {
        "sales": sales_table,
        "census_suburbs": census_suburbs,
        "census_household_income": census.tidy_g33(g33).query("sal_code in @sal_names.sal_code"),
        "suburbs": suburbs,
        "suburb_lgas": suburb_lgas,
        "rental_groups": rental_groups,
        "rents_suburb_groups": group_rents,
        "rents_lgas": lga_rents,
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

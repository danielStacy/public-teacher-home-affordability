"""HELP debt for a teacher: built from course fees, then tracked year by year.

Each past year uses the rules that applied then (docs/decisions.md). Conventions,
chosen to match the ATO's rules as closely as yearly steps allow:

- Fees for a calendar year are added after that year's 1 June, so they are first
  indexed on the following 1 June, when they are more than 11 months old.
- On 1 June each year the balance is indexed. On 1 June 2025 the balance is first
  cut by 20%, then indexed.
- A compulsory repayment is withheld from pay during the income year (1 July to
  30 June), but only credited to the balance when the tax return is assessed,
  after the next 1 June indexation. Anything withheld beyond the balance is
  refunded, so the cost to the teacher is the amount credited.
- While studying, income is assumed to be below the repayment threshold.

Each row covers 1 June of a year to 31 May of the next: indexation on 1 June, the
previous income year's repayment credited, and that year's fees. `repayment` is
what the income year starting 1 July costs the teacher.
"""

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from affordability import tax

STUDY_YEARS = 4  # Bachelor of Education, full time
STUDY_LOAD = 1.0  # equivalent full-time study load each year
DEBT_REDUCTION_YEAR = 2025
DEBT_REDUCTION = 0.20  # one-off cut on 1 June 2025, before indexation


@dataclass(frozen=True)
class HelpRates:
    fees: pd.Series  # maximum education student contribution, by calendar year
    indexation: pd.Series  # indexation rate applied on 1 June, by calendar year


def load_help_rates(fees_path: Path, indexation_path: Path) -> HelpRates:
    fees = pd.read_csv(fees_path).set_index("year")["max_student_contribution_aud"]
    indexation = pd.read_csv(indexation_path).set_index("indexation_year")["rate"]
    return HelpRates(fees=fees, indexation=indexation)


def study_years(graduation_year: int, years: int = STUDY_YEARS) -> list[int]:
    """Calendar years of full-time study for a course finishing at the end of `graduation_year`."""
    return list(range(graduation_year - years + 1, graduation_year + 1))


def _lookup(series: pd.Series, year: int, what: str) -> float:
    if year not in series.index:
        raise ValueError(f"no {what} for {year}")
    return float(series.loc[year])


def track_balance(
    tax_rates: tax.TaxRates,
    help_rates: HelpRates,
    graduation_year: int,
    gross_by_income_year: dict[str, float],
    study_load: float = STUDY_LOAD,
    years_of_study: int = STUDY_YEARS,
) -> pd.DataFrame:
    """One row per income year from the first year of study to the last year with income.

    `gross_by_income_year` gives gross pay for each income year after graduation,
    keyed like "2021-22". Years before the first key are study years with no repayment.
    """
    first_study = graduation_year - years_of_study + 1
    last_year = max(int(key[:4]) for key in gross_by_income_year)
    studying = set(study_years(graduation_year, years_of_study))
    balance = 0.0
    due_last_year = 0.0
    rows = []
    for year in range(first_study, last_year + 1):
        # 1 June: reduction, then indexation of fees more than 11 months old.
        reduction = balance * DEBT_REDUCTION if year == DEBT_REDUCTION_YEAR else 0.0
        balance -= reduction
        indexation = balance * _lookup(help_rates.indexation, year, "HELP indexation rate") if balance else 0.0
        balance += indexation
        # Last income year's repayment, credited on assessment.
        credited = min(due_last_year, balance)
        balance -= credited
        if rows:
            rows[-1]["repayment"] = credited
        fees = _lookup(help_rates.fees, year, "student contribution amount") * study_load if year in studying else 0.0
        balance += fees
        key = f"{year}-{str(year + 1)[-2:]}"
        gross = gross_by_income_year.get(key, 0.0)
        due_last_year = tax.help_repayment(tax_rates, key, gross) if gross else 0.0
        rows.append(
            {
                "income_year": key,
                "fees_added": fees,
                "reduction": reduction,
                "indexation": indexation,
                "repayment_credited": credited,
                "closing_balance": balance,
                "gross": gross,
                "repayment": 0.0,
            }
        )
    # The last income year's repayment, at most the balance left (next year's indexation not yet known).
    rows[-1]["repayment"] = min(due_last_year, balance)
    return pd.DataFrame(rows)

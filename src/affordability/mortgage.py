"""Home loan arithmetic: a principal and interest loan with equal monthly repayments.

This is the common Australian home loan: variable rate, principal and interest, a 30-year
term and monthly repayments. Interest is charged monthly at the annual rate / 12, the
convention of ASIC's Moneysmart mortgage calculator (lenders accrue daily, which differs
by cents). Rates are in per cent per annum, as in affordability.rates.
"""

LOAN_TERM_YEARS = 30
MONTHS_PER_YEAR = 12


def monthly_repayment(principal: float, rate_pct: float, years: int = LOAN_TERM_YEARS) -> float:
    """The equal monthly repayment that clears `principal` in `years` at `rate_pct`."""
    months = years * MONTHS_PER_YEAR
    monthly_rate = rate_pct / 100 / MONTHS_PER_YEAR
    if monthly_rate == 0:
        return principal / months
    return principal * monthly_rate / (1 - (1 + monthly_rate) ** -months)


def balance_after(principal: float, rate_pct: float, repayment: float, months: int) -> float:
    """What is still owed after `months` repayments of `repayment`."""
    monthly_rate = rate_pct / 100 / MONTHS_PER_YEAR
    growth = (1 + monthly_rate) ** months
    if monthly_rate == 0:
        return principal - repayment * months
    return principal * growth - repayment * (growth - 1) / monthly_rate


def total_interest(principal: float, rate_pct: float, years: int = LOAN_TERM_YEARS) -> float:
    """Interest paid over the whole loan at the minimum repayment."""
    return monthly_repayment(principal, rate_pct, years) * years * MONTHS_PER_YEAR - principal

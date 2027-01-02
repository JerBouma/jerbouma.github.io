"""Calculations only: numbers in, numbers out."""

import pandas as pd
from financetoolkit.ratios import get_debt_to_equity_ratio


def get_debt_to_equity(total_debt: pd.Series, closing_equity: pd.Series) -> pd.Series:
    """
    How much debt a company carries for each unit of equity, at the end of the year.

    Debt to Equity = Total Debt / Closing Equity

    The formula comes from the Finance Toolkit:
    https://www.jeroenbouma.com/projects/financetoolkit/docs/ratios/debt-to-equity-ratio
    """
    return pd.Series(get_debt_to_equity_ratio(total_debt, closing_equity))

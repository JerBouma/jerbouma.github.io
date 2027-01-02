"""Calculations only: numbers in, numbers out."""

import pandas as pd
from financetoolkit.ratios import get_return_on_equity as toolkit_return_on_equity


def get_return_on_equity(
    net_income: pd.Series, opening_equity: pd.Series, closing_equity: pd.Series
) -> pd.Series:
    """
    What a company earned on the money of its shareholders. The income is earned over the
    whole year, so it is divided by the average equity and not by the closing equity.

    Return on Equity = Net Income / ((Opening Equity + Closing Equity) / 2)

    The formula comes from the Finance Toolkit:
    https://www.jeroenbouma.com/projects/financetoolkit/docs/ratios/return-on-equity-roe
    """
    average_equity = (opening_equity + closing_equity) / 2
    return pd.Series(toolkit_return_on_equity(net_income, average_equity))

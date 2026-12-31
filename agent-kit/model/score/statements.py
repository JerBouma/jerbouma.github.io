"""Collects the figures the score needs. The only file that knows where they come from."""

import os
from datetime import date
from pathlib import Path

import pandas as pd
from financetoolkit import Toolkit

SAMPLE = Path(__file__).parents[2] / "data" / "sample_statements.csv"


def read_sample() -> pd.DataFrame:
    """Three made-up companies, so the model runs without a key or a connection."""
    return pd.read_csv(SAMPLE, index_col="company")


def collect(tickers: list[str]) -> pd.DataFrame:
    """The latest annual figures of real companies, collected with the Finance Toolkit."""
    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")
    if not key:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_API_KEY first, see the README.")

    start = f"{date.today().year - 3}-01-01"
    toolkit = Toolkit(tickers, api_key=key, start_date=start)
    income = toolkit.get_income_statement()
    balance = toolkit.get_balance_sheet_statement()

    # The latest two years that every company has reported
    equity = pd.DataFrame(
        {ticker: balance.loc[(ticker, "Total Shareholder Equity")] for ticker in tickers}
    ).dropna()
    opening, closing = equity.index[-2:]

    return pd.DataFrame(
        {
            "net_income": {t: income.loc[(t, "Net Income"), closing] for t in tickers},
            "opening_equity": equity.loc[opening],
            "closing_equity": equity.loc[closing],
            "total_debt": {t: balance.loc[(t, "Total Debt"), closing] for t in tickers},
        }
    )

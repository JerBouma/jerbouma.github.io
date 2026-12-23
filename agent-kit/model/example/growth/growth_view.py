"""Visualisation: takes results and shows them. Never calculates."""

import pandas as pd


def show_growth(growth: pd.Series) -> str:
    """The growth per period, leaving out the period without a result."""
    return "\n".join(
        f"{period}  {value:+.1%}" for period, value in growth.dropna().items()
    )

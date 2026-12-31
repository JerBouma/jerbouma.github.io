"""Visualisation: takes results and shows them. Never calculates."""

import pandas as pd


def show_ratio(ratio: pd.Series) -> str:
    """The ratio per period as a small text table."""
    return "\n".join(f"{period}  {value:.1%}" for period, value in ratio.items())

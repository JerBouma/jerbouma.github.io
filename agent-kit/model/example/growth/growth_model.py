"""Calculations only: numbers in, numbers out."""

import pandas as pd


def get_growth(values: pd.Series) -> pd.Series:
    """
    The change against the period before. The first period has nothing to compare with.

    Growth = Value(t) / Value(t - 1) - 1
    """
    return values / values.shift(1) - 1

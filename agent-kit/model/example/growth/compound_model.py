"""Calculations only: numbers in, numbers out."""

import pandas as pd


def get_compound_growth(values: pd.Series) -> float:
    """
    The steady growth per period that leads from the first value to the last.

    Compound Growth = (Last / First) ** (1 / (Periods - 1)) - 1
    """
    return (values.iloc[-1] / values.iloc[0]) ** (1 / (len(values) - 1)) - 1

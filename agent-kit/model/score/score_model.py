"""The rule of the fund. This is the only file that knows how the two ratios are combined."""

import pandas as pd

DEBT_WEIGHT = 0.2


def get_score(
    return_on_equity: pd.Series,
    debt_to_equity: pd.Series,
    debt_weight: float = DEBT_WEIGHT,
) -> pd.Series:
    """
    Profitability counts for a company and debt counts against it.

    Score = Return on Equity - Debt Weight * Debt to Equity
    """
    return return_on_equity - debt_weight * debt_to_equity

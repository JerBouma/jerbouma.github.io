import pandas as pd
import pytest

from model.score import solvency_model


def test_get_debt_to_equity_by_hand():
    # 150 / 100
    result = solvency_model.get_debt_to_equity(pd.Series([150]), pd.Series([100]))

    assert result[0] == pytest.approx(1.5)

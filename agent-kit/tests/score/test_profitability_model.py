import pandas as pd
import pytest

from model.score import profitability_model


def test_get_return_on_equity_uses_the_average_equity():
    # 12 / ((80 + 120) / 2), and not 12 / 120
    result = profitability_model.get_return_on_equity(
        net_income=pd.Series([12]),
        opening_equity=pd.Series([80]),
        closing_equity=pd.Series([120]),
    )

    assert result[0] == pytest.approx(0.12)

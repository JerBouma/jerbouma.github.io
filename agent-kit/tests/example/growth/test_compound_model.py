import pandas as pd
import pytest

from model.example.growth import compound_model


def test_get_compound_growth_by_hand():
    # 100 -> 110 -> 121 is 10% a period
    result = compound_model.get_compound_growth(pd.Series([100, 110, 121]))

    assert result == pytest.approx(0.1)

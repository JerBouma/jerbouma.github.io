import pandas as pd
import pytest

from model.example.growth import growth_model


def test_get_growth(recorder):
    recorder(growth_model.get_growth(pd.Series({2023: 10, 2024: 12, 2025: 15})))


def test_get_growth_by_hand():
    # 12 / 10 - 1
    result = growth_model.get_growth(pd.Series([10, 12]))

    assert result[1] == pytest.approx(0.2)

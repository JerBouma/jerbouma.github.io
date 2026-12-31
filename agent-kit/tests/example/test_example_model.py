import pandas as pd
import pytest

from model.example import example_model


def test_get_ratio(recorder):
    # Has any number changed since it was recorded?
    recorder(
        example_model.get_ratio(
            numerator=pd.Series({"A": 12, "B": 30}),
            denominator=pd.Series({"A": 100, "B": 100}),
        )
    )


def test_get_ratio_by_hand():
    # Is it right? 12 / 100
    result = example_model.get_ratio(pd.Series([12]), pd.Series([100]))

    assert result[0] == pytest.approx(0.12)

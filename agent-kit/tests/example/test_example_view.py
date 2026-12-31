import pandas as pd

from model.example import example_view


def test_show_ratio():
    result = example_view.show_ratio(pd.Series({2025: 0.125}))

    assert result == "2025  12.5%"

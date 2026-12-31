import pandas as pd

from model.example.growth import growth_view


def test_show_growth_leaves_out_the_first_period():
    result = growth_view.show_growth(pd.Series({2023: None, 2024: 0.2}, dtype=float))

    assert result == "2024  +20.0%"

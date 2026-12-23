"""Orchestration: fetches the input, calls the model and returns the result."""

import pandas as pd

from model.example import example_model


class Example:
    def __init__(self, data: pd.DataFrame):
        self._data = data

    def get_ratio(self) -> pd.Series:
        return example_model.get_ratio(
            self._data["numerator"], self._data["denominator"]
        )

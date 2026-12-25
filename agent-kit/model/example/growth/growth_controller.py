"""Orchestration for the growth sub-folder: one controller over its models."""

import pandas as pd

from model.example.growth import compound_model, growth_model, growth_view


class Growth:
    def __init__(self, data: pd.DataFrame):
        self._data = data

    def get_numerator_growth(self) -> pd.Series:
        return growth_model.get_growth(self._data["numerator"])

    def get_numerator_compound_growth(self) -> float:
        return compound_model.get_compound_growth(self._data["numerator"])

    def show_numerator_growth(self) -> str:
        return growth_view.show_growth(self.get_numerator_growth())

"""Orchestration: picks the data, calls the model and hands the result to the view."""

import pandas as pd

from model.example import example_model, example_view
from model.example.growth.growth_controller import Growth


class Example(Growth):
    """The topic. Inherits the growth sub-folder, so there is one object to use."""

    def get_ratio(self) -> pd.Series:
        return example_model.get_ratio(
            self._data["numerator"], self._data["denominator"]
        )

    def show_ratio(self) -> str:
        return example_view.show_ratio(self.get_ratio())

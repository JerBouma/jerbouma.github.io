"""The entry point: holds the data and hands out the topics."""

import pandas as pd

from model.example.example_controller import Example


class Model:
    def __init__(self, data: pd.DataFrame):
        self._data = data

    @property
    def example(self) -> Example:
        return Example(self._data)

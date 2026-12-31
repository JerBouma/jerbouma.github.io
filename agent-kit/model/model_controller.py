"""The entry point: holds the data and hands out the topics."""

import pandas as pd

from model.score.score_controller import Score


class Model:
    def __init__(self, statements: pd.DataFrame):
        self._statements = statements

    @property
    def score(self) -> Score:
        return Score(self._statements)

"""Orchestration: picks the data, calls the models and hands the result to the view."""

import pandas as pd

from model.score import profitability_model, score_model, score_view, solvency_model


class Score:
    """Which companies to hold more of: the example of the guide, ready to replace."""

    def __init__(self, statements: pd.DataFrame):
        missing = statements.index[statements.isna().any(axis=1)].tolist()
        if missing:
            raise ValueError(f"Figures are missing for: {', '.join(map(str, missing))}")
        self._statements = statements

    def get_ranking(self, debt_weight: float = score_model.DEBT_WEIGHT) -> pd.DataFrame:
        data = self._statements
        return_on_equity = profitability_model.get_return_on_equity(
            data["net_income"], data["opening_equity"], data["closing_equity"]
        )
        debt_to_equity = solvency_model.get_debt_to_equity(
            data["total_debt"], data["closing_equity"]
        )
        score = score_model.get_score(return_on_equity, debt_to_equity, debt_weight)

        ranking = pd.DataFrame(
            {
                "return_on_equity": return_on_equity,
                "debt_to_equity": debt_to_equity,
                "score": score,
            }
        )
        return ranking.sort_values("score", ascending=False)

    def show_ranking(self) -> str:
        return score_view.show_ranking(self.get_ranking())

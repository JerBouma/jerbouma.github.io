import pandas as pd

from model.score import score_view


def test_show_ranking():
    ranking = pd.DataFrame(
        {"return_on_equity": [0.12], "debt_to_equity": [0.4], "score": [0.04]}, index=["A"]
    )

    last_line = score_view.show_ranking(ranking).splitlines()[-1]

    assert last_line.split() == ["1", "A", "12%", "0.4", "4.0"]

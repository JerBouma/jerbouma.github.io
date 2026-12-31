import pytest

from model.score.score_controller import Score


def test_get_ranking(sample, recorder):
    # Has any number changed since it was recorded?
    recorder(Score(sample).get_ranking())


def test_a_missing_figure_stops_the_score(sample):
    sample = sample.astype(float)
    sample.loc["B", "closing_equity"] = None

    with pytest.raises(ValueError, match="missing for: B"):
        Score(sample)

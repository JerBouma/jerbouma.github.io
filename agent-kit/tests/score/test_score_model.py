import pandas as pd
import pytest

from model.score import score_model


def test_get_score_by_hand():
    # 0.12 - 0.2 * 0.4
    result = score_model.get_score(pd.Series([0.12]), pd.Series([0.4]))

    assert result[0] == pytest.approx(0.04)


def test_a_higher_weight_takes_more_away():
    # 0.12 - 0.3 * 0.4
    result = score_model.get_score(pd.Series([0.12]), pd.Series([0.4]), debt_weight=0.3)

    assert result[0] == pytest.approx(0)

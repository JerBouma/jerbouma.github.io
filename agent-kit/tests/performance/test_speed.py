from time import perf_counter

import numpy as np
import pandas as pd
import pytest

from model.model_controller import Model

COMPANIES = 200_000  # 2,000 companies with 100 quarters each
LIMIT = 2.0  # seconds, far above the usual time because a busy computer is slower


@pytest.mark.performance
def test_the_model_is_quick_on_a_lot_of_data():
    figures = np.arange(1.0, COMPANIES + 1)
    columns = ["net_income", "opening_equity", "closing_equity", "total_debt"]
    model = Model(pd.DataFrame({column: figures for column in columns}))

    start = perf_counter()
    result = model.score.get_ranking()
    seconds = perf_counter() - start

    assert len(result) == COMPANIES
    assert seconds < LIMIT, f"Took {seconds:.1f} seconds, the limit is {LIMIT}"

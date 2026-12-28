from time import perf_counter

import numpy as np
import pandas as pd
import pytest

from model.model_controller import Model

ROWS = 200_000  # 2,000 companies with 100 quarters each
LIMIT = 2.0  # seconds, far above the usual time because a busy computer is slower


@pytest.mark.performance
def test_the_model_is_quick_on_a_lot_of_data():
    figures = np.arange(1.0, ROWS + 1)
    model = Model(pd.DataFrame({"numerator": figures, "denominator": figures * 2}))

    start = perf_counter()
    result = model.example.get_ratio()
    seconds = perf_counter() - start

    assert len(result) == ROWS
    assert seconds < LIMIT, f"Took {seconds:.1f} seconds, the limit is {LIMIT}"

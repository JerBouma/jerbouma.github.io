import pandas as pd
import pytest

import run


def test_a_run_ends_with_a_complete_file(tmp_path, monkeypatch):
    # The whole model, the way the scheduled job runs it
    monkeypatch.chdir(tmp_path)

    run.main()

    files = list((tmp_path / "results").glob("*.csv"))
    assert len(files) == 1

    result = pd.read_csv(files[0], index_col=0).squeeze("columns")
    assert result.index.tolist() == [2024, 2025]
    assert result[2025] == pytest.approx(0.12)  # 12 / 100

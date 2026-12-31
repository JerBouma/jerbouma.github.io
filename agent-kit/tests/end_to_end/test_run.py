import pandas as pd
import pytest

import run


def test_a_run_ends_with_a_complete_file(tmp_path, monkeypatch):
    # The whole model, the way the scheduled job runs it
    monkeypatch.chdir(tmp_path)

    run.main()

    files = list((tmp_path / "results").glob("*.csv"))
    assert len(files) == 1

    result = pd.read_csv(files[0], index_col="company")
    assert result.index.tolist() == ["A", "C", "B"]
    assert result.loc["A", "score"] == pytest.approx(0.04)  # 0.12 - 0.2 * 0.4

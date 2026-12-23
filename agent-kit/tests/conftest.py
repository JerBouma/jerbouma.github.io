import socket

import pandas as pd
import pytest


def pytest_addoption(parser):
    parser.addoption("--rewrite-expected", action="store_true")


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    def refuse(*args, **kwargs):
        raise RuntimeError("Tests run offline, on saved data")

    monkeypatch.setattr(socket.socket, "connect", refuse)


@pytest.fixture
def recorder(request):
    folder = request.path.parent / "csv" / request.path.stem
    path = folder / f"{request.node.name}.csv"

    def check(result):
        if request.config.getoption("--rewrite-expected"):
            folder.mkdir(parents=True, exist_ok=True)
            result.to_csv(path)

        recorded = pd.read_csv(path, index_col=0).squeeze("columns")
        pd.testing.assert_series_equal(result, recorded, check_names=False)

    return check

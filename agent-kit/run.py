"""Runs the model once, shows the ranking and keeps it under its own run id."""

import sys
from datetime import UTC, datetime
from pathlib import Path

from model.model_controller import Model
from model.score import statements


def main(tickers: list[str] | None = None) -> None:
    """Three made-up companies without tickers, real ones with: run.py AAPL MSFT NVDA."""
    now = datetime.now(UTC)
    figures = statements.collect(tickers) if tickers else statements.read_sample()
    model = Model(figures)
    print(model.score.show_ranking())

    Path("results").mkdir(exist_ok=True)
    path = Path("results") / f"{now:%Y-%m-%dT%H%M%SZ}.csv"
    model.score.get_ranking().to_csv(path, index_label="company")
    print(f"\nSaved to {path}. Ratios calculated with the Finance Toolkit.")


if __name__ == "__main__":
    main(sys.argv[1:])

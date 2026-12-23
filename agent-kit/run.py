"""Runs the model once and keeps the result under its own run id."""

from datetime import UTC, datetime
from pathlib import Path

import pandas as pd

from model.example.example_controller import Example


def main() -> None:
    # Replace these two figures with the data your model reads.
    data = pd.DataFrame({"numerator": [12.0], "denominator": [48.0]}, index=["A"])
    run_id = datetime.now(UTC).strftime("%Y-%m-%dT%H%M%SZ")
    Path("results").mkdir(exist_ok=True)
    Example(data).get_ratio().to_csv(f"results/{run_id}.csv")


if __name__ == "__main__":
    main()

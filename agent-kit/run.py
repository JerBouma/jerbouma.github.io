"""Runs the model once and keeps the result under its own run id."""

from datetime import UTC, datetime
from pathlib import Path

import pandas as pd

from model.model_controller import Model


def main() -> None:
    # Replace these figures with the data your model reads.
    data = pd.DataFrame(
        {"numerator": [10.0, 12.0], "denominator": [80.0, 100.0]}, index=[2024, 2025]
    )
    run_id = datetime.now(UTC).strftime("%Y-%m-%dT%H%M%SZ")
    Path("results").mkdir(exist_ok=True)
    Model(data).example.get_ratio().to_csv(f"results/{run_id}.csv")


if __name__ == "__main__":
    main()

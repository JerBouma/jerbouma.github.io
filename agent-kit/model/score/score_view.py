"""Visualisation: takes results and shows them. Never calculates."""

import pandas as pd

from model.helpers import as_percentage


def show_ranking(ranking: pd.DataFrame) -> str:
    """The companies from the highest score to the lowest, as a small text table."""
    lines = [f"{'':3}{'Company':<10}{'Return on equity':>18}{'Debt to equity':>16}{'Score':>8}"]
    for place, (company, row) in enumerate(ranking.iterrows(), start=1):
        lines.append(
            f"{place:<3}{company!s:<10}{as_percentage(row['return_on_equity']):>18}"
            f"{row['debt_to_equity']:>16.1f}{row['score'] * 100:>z8.1f}"
        )
    return "\n".join(lines)

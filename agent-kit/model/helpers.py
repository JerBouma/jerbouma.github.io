"""Shared utilities, used by every topic."""


def as_percentage(value: float) -> str:
    """0.12 becomes 12%."""
    return f"{value:.0%}"

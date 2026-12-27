"""The charts of /articles/farm-crisis-1980s.

Writes assets/data/article-charts/farm-crisis-1980s.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the World Bank's monthly
commodity prices (Pink Sheet), deflated with US consumer prices, the BIS daily policy rate and the
US inflation rate, and the Global Macro Database's real effective exchange rate. None of them
needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/farm-crisis-1980s.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "farm-crisis-1980s"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PINK = "World Bank, Commodity Price Data (The Pink Sheet); US consumer prices from the Bureau of Labor Statistics"
CROPS = {"Maize": "Maize (corn)", "Wheat US HRW": "Wheat", "Soybeans": "Soybeans"}


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def as_text(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def charts() -> dict:
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    out = {}

    # 1. Real crop prices, yearly averages in dollars of December 2025, 1970 to 1990 and to 2025
    prices = as_text(economics.get_commodity_prices(commodity=list(CROPS), deflate_with="United States"))
    yearly = prices.groupby(prices.index.str[:4]).mean()
    out["fmc-crops"] = {
        "type": "tabs",
        "title": "Prices of maize, wheat and soybeans after inflation",
        "subtitle": "Yearly average, US dollars per tonne in prices of December 2025",
        "note": [
            "Monthly export prices of the World Bank (maize and hard red winter wheat at US Gulf ports, US soybeans delivered to Rotterdam), deflated with the US consumer price index to dollars of December 2025 and averaged per year. The 2025 average leaves out October, for which the US consumer price index has no value.",
            "These are export prices, not the prices farmers received at the farm gate, which are lower by the cost of transport and handling but move with them.",
        ],
        "source": PINK,
        "tabs": [
            tab("1970 to 1990", line("Crop prices after inflation", yearly.loc["1970":"1990"], CROPS, "price", 0)),
            tab("1970 to 2025", line("Crop prices after inflation", yearly.loc["1970":"2025"], CROPS, "price", 0)),
        ],
    }

    # 2. The Federal Reserve's policy rate (monthly average of the daily rate) and US inflation, 1970 to 1990
    daily = as_text(economics.get_central_bank_policy_rate(countries=["United States"], period="daily"))
    rate = daily.groupby(daily.index.str[:7]).mean()
    inflation = as_text(economics.get_inflation_rate(countries=["United States"], period="monthly"))
    rates = pd.concat([rate["United States"].rename("Rate"), inflation["United States"].rename("Inflation")], axis=1)
    names = {"Rate": "Policy rate", "Inflation": "Inflation"}
    out["fmc-rates"] = {
        **line(
            "Policy rate of the Federal Reserve and US inflation",
            rates.loc["1970-01":"1990-12"],
            names,
            "percent",
            markers=markers(("1979-10", "Volcker's shift")),
        ),
        "subtitle": "Monthly, January 1970 to December 1990; inflation is the rise in consumer prices over 12 months",
        "note": [
            "The policy rate is the federal funds rate as the Bank for International Settlements publishes it for the United States, the rate banks charge each other overnight, averaged over the days of each month. Inflation is the change in the consumer price index over the previous 12 months.",
            "When the rate is above inflation, borrowed money costs more than prices rise. In the middle of the 1970s the rate was below inflation; from 1981 to 1985 it was well above it.",
        ],
        "source": "Bank for International Settlements, central bank policy rates; US Bureau of Labor Statistics, consumer price index",
    }

    # 3. The real effective exchange rate of the dollar, yearly, 1970 to 1990
    dollar = as_text(economics.get_real_effective_exchange_rate(countries=["United States"]))
    out["fmc-dollar"] = {
        **line(
            "Real effective exchange rate of the US dollar",
            dollar.loc["1970":"1990"],
            {"United States": "US dollar"},
            "number",
            1,
            markers=markers(("1985", "Plaza Accord")),
        ),
        "subtitle": "Yearly index, 1970 to 1990, against the currencies of US trading partners and corrected for inflation",
        "note": [
            "The real effective exchange rate is the dollar's value against a basket of the currencies of the main US trading partners, weighted by trade and corrected for the difference in inflation. A higher value means American goods are dearer abroad.",
            "Yearly averages smooth the peak: the dollar was at its strongest in the first months of 1985, before the Plaza Accord of September 1985.",
        ],
        "source": "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)",
    }

    # 4. Then and Now: crop prices after inflation and the policy rate, monthly, 2019 to 2025
    recent = rates.loc["2019-01":"2025-12"]
    out["fmc-recent"] = {
        "type": "tabs",
        "title": "US crop prices and the policy rate of the Federal Reserve",
        "subtitle": "Monthly, January 2019 to December 2025",
        "note": [
            "Crop prices are the World Bank's monthly export prices in US dollars per tonne, deflated with the US consumer price index to dollars of December 2025. The policy rate is the monthly average of the daily federal funds rate.",
            "The US consumer price index has no value for October 2025, when the shutdown of the federal government stopped its collection, so the real crop prices and inflation have a gap in that month.",
        ],
        "source": PINK + "; Bank for International Settlements, central bank policy rates",
        "tabs": [
            tab("Crop prices after inflation", line("Crop prices after inflation", prices.loc["2019-01":"2025-12"], CROPS, "price", 0, markers=markers(("2022-03", "First rate rise")))),
            tab("Policy rate and inflation", line("Policy rate and inflation", recent, names, "percent", markers=markers(("2022-03", "First rate rise")))),
        ],
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT.relative_to(OUTPUT.parent.parent.parent.parent)}: {', '.join(data['charts'])}")


if __name__ == "__main__":
    main()

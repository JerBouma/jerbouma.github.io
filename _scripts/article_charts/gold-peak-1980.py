"""The charts of /articles/gold-peak-1980.

Writes assets/data/article-charts/gold-peak-1980.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/gold-peak-1980.py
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

SLUG = "gold-peak-1980"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

WB_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet)"
CPI_SOURCE = "Bank for International Settlements, consumer prices"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"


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


def charts() -> dict:
    economics = Economics(start_date="1960-01-01", end_date="2015-12-31")
    out = {}

    metals = economics.get_commodity_prices(commodity=["Gold", "Silver"], rounding=2)
    metals.index = metals.index.astype(str)
    gold = metals["Gold"]
    real = economics.get_commodity_prices(commodity="Gold", deflate_with="United States", rounding=2)["Gold"]
    real.index = real.index.astype(str)

    out["g80-price"] = line(
        "Gold price", gold.loc["1968-01":"1980-12"].to_frame("gold"), {"gold": "Gold"}, "price", 2,
        subtitle="US dollars per troy ounce, monthly average, January 1968 to December 1980, logarithmic scale",
        note=[
            "The price is the monthly average of the London afternoon fixing, rounded to whole dollars by the source.",
            "On a logarithmic scale equal distances are equal percentage changes, so the rise from $35 to $70 is as tall as the one from $337 to $675.",
            "The highest daily fixing, $850 on 21 January 1980, lies above the monthly average of $675.",
        ],
        log=True,
        source=WB_SOURCE)

    inflation = economics.get_inflation_rate(countries="United States", period="monthly")["United States"]
    inflation.index = inflation.index.astype(str)
    policy = economics.get_central_bank_policy_rate(period="daily")["United States"].dropna()
    policy = policy.groupby(policy.index.astype(str).str[:7]).mean()
    rates = pd.DataFrame({"policy": policy, "inflation": inflation}).loc["1970-01":"1985-12"]
    rates["real"] = rates["policy"] - rates["inflation"]
    out["g80-rates"] = {
        "type": "tabs",
        "title": "Federal funds rate and inflation in the United States",
        "subtitle": "Federal funds rate, monthly average, and consumer price inflation over 12 months, January 1970 to December 1985; the real rate is the difference",
        "note": [
            "The policy rate is the federal funds rate as the Bank for International Settlements records it, averaged over the days of each month. Inflation is the change in consumer prices on the same month a year earlier.",
            "The real rate here looks back: it subtracts the inflation of the past 12 months, not the inflation investors expected at the time.",
            "From January 1974 to October 1980 the rate was below inflation in 54 of 82 months. From November 1980 to December 1985 it averaged 5.7 percentage points above it.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {CPI_SOURCE}",
        "tabs": [
            tab("Rate and inflation", line("Federal funds rate and inflation", rates, {"policy": "Federal funds rate", "inflation": "Inflation"}, "percent")),
            tab("Real rate", line("Federal funds rate minus inflation", rates, {"real": "Federal funds rate minus inflation"}, "percent")),
        ],
    }

    spike = metals.loc["1979-01":"1980-12"]
    spike = spike / spike.loc["1979-01"] * 100
    out["g80-spike"] = line(
        "Gold and silver prices", spike, {"Silver": "Silver", "Gold": "Gold"}, "number", 1,
        subtitle="Monthly average price in US dollars, January 1979 = 100, January 1979 to December 1980",
        note=[
            "In January 1979 gold averaged $227 an ounce and silver $6.20. The source rounds gold to whole dollars and silver to ten cents.",
        ],
        source=WB_SOURCE)

    both = pd.DataFrame({"real": real, "nominal": gold}).loc["1970-01":"2015-12"]
    below = both / both.cummax() - 1

    # the same two prices to the end of 2025, in dollars of December 2025. The US consumer prices of October 2025 were
    # never published, so the real price of that month stays empty
    recent = Economics(start_date="1960-01-01", end_date="2025-12-31")
    long_prices = pd.DataFrame({
        "real": recent.get_commodity_prices(commodity="Gold", deflate_with="United States", rounding=2)["Gold"],
        "nominal": recent.get_commodity_prices(commodity="Gold", rounding=2)["Gold"],
    })
    long_prices.index = long_prices.index.astype(str)
    long_prices = long_prices.loc["1970-01":"2025-12"]
    out["g80-real"] = {
        "type": "tabs",
        "title": "Gold price in real terms",
        "subtitle": "US dollars per troy ounce, monthly average, January 1970 to December 2015 and, in the third tab, to December 2025, deflated with US consumer prices, logarithmic scale; and the distance below the highest price up to each month",
        "note": [
            "The real price is each month's price multiplied by the US consumer price index of December 2015 and divided by the index of that month. The third tab does the same with the index of December 2025. The two price lines therefore meet in the last month of each tab.",
            "The second tab shows how far each month was below the highest monthly average up to that month. Zero means a new high.",
            "In dollars of December 2015 the price went from $2,052 in January 1980 to $348 in April 2001, a loss of 83%. In dollars of the day the low was $256, in July 1999.",
            "US consumer prices were not published for October 2025, so the real price has a gap in that month.",
        ],
        "source": f"{WB_SOURCE}; {CPI_SOURCE}",
        "tabs": [
            tab("1970 to 2015", line("Gold price in dollars of the day and of December 2015", both, {"real": "In dollars of December 2015", "nominal": "In dollars of the day"}, "price", 2, log=True, directLabels=False)),
            tab("Below the peak", line("Gold price below its earlier peak", below, {"real": "In dollars of December 2015", "nominal": "In dollars of the day"}, "percent", directLabels=False)),
            tab("1970 to 2025", line("Gold price in dollars of the day and of December 2025", long_prices, {"real": "In dollars of December 2025", "nominal": "In dollars of the day"}, "price", 2, log=True, directLabels=False)),
        ],
    }

    def path(peak, before=120, after=51):
        position = list(real.index).index(peak)
        window = real.iloc[position - before : position + after + 1]
        return pd.Series((window / real.loc[peak] * 100).values, index=range(-before, after + 1))

    paths = pd.DataFrame({"1980": path("1980-01"), "2011": path("2011-09")})
    out["g80-then-now"] = line(
        "Real gold price around the peaks of 1980 and 2011", paths, {"1980": "Around January 1980", "2011": "Around September 2011"}, "number", 1,
        subtitle="Monthly average price in dollars of December 2015, peak month = 100, from 120 months before each peak to 51 months after it",
        note=[
            "The 51 months after September 2011 end in December 2015. The same number of months after January 1980 ends in April 1984.",
        ],
        xname="Months from the peak",
        source=f"{WB_SOURCE}; {CPI_SOURCE}")
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

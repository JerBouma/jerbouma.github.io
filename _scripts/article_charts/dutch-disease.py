"""The charts of /articles/dutch-disease.

Writes assets/data/article-charts/dutch-disease.json and nothing else.
The gas price comes from the World Bank's Pink Sheet, the real effective exchange rate, the
exchange rate and the unemployment rate from the Global Macro Database, all through the
Finance Toolkit's Economics module (no key needed).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/dutch-disease.py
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

SLUG = "dutch-disease"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen)"
PINK = "World Bank, Commodity Price Data (The Pink Sheet)"
GUILDERS_PER_EURO = 2.20371


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, fmt, digits=4, **extra) -> dict:
    """A line chart of every column of frame."""
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": str(column), "data": values(frame[column], digits)} for column in frame.columns],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def years(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str).str[:4]
    return frame.astype(float)


def charts() -> dict:
    economics = Economics(start_date="1955-01-01", end_date="2025-12-31")
    out = {}

    # 1. Price of natural gas in Europe, yearly average of the monthly prices, 1960 to 1985
    gas = economics.get_commodity_prices(commodity="Natural gas Europe")
    gas.index = gas.index.astype(str).str[:4]
    gas = gas.groupby(level=0).mean()["Natural gas Europe"]
    prices = pd.DataFrame({"Natural gas, Europe": gas.loc["1960":"1985"]})
    out["dds-gas"] = {
        **line(
            "Price of natural gas in Europe",
            prices,
            "price",
            2,
            area=True,
            markers=[
                {"x": "1963", "label": "Gasunie"},
                {"x": "1973", "label": "Oil embargo"},
                {"x": "1979", "label": "Iran"},
            ],
        ),
        "subtitle": "US dollars per million British thermal units, yearly average, 1960 to 1985",
        "note": [
            f"The price averaged ${gas.loc['1970']:.2f} in 1970, ${gas.loc['1975']:.2f} in 1975 and ${gas.loc['1981']:.2f} in 1981, "
            f"{gas.loc['1981'] / gas.loc['1970']:.0f} times its level of 1970, in dollars of each year.",
            "Gas sold in Europe was priced against oil in those years, so the series follows the oil price with a lag.",
        ],
        "source": PINK,
    }

    # 2. The guilder: real effective exchange rate (1963 = 100) and guilders per dollar
    reer = years(economics.get_real_effective_exchange_rate(countries=["Netherlands", "Germany"]))
    reer_rebased = (reer / reer.loc["1963"] * 100).loc["1960":"1978"]
    fx = years(economics.get_exchange_rates(countries="Netherlands", period="yearly"))["Netherlands"]
    guilders = pd.DataFrame({"Guilders per dollar": (fx * GUILDERS_PER_EURO).loc["1955":"1985"]})
    out["dds-guilder"] = {
        "type": "tabs",
        "title": "The guilder against other currencies",
        "subtitle": "Real effective exchange rate, 1963 = 100, 1960 to 1978, and guilders per US dollar, 1955 to 1985, yearly",
        "note": [
            f"The real effective exchange rate weighs a currency against those of a country's trading partners and corrects for the difference in inflation. "
            f"From 1963 to 1977 it rose {reer.loc['1977', 'Netherlands'] / reer.loc['1963', 'Netherlands'] - 1:.0%} for the Netherlands "
            f"and {reer.loc['1977', 'Germany'] / reer.loc['1963', 'Germany'] - 1:.0%} for West Germany.",
            "The real exchange rate is shown to 1978: in 1979 the series of both countries jumps in opposite directions, which looks like a change of source in the database rather than a real move.",
            f"A dollar cost {guilders.loc['1960', 'Guilders per dollar']:.2f} guilders in 1960, {guilders.loc['1970', 'Guilders per dollar']:.2f} in 1970 and "
            f"{guilders.loc['1980', 'Guilders per dollar']:.2f} in 1980. The database gives the rate in euros; it is converted at the fixed rate of 2.20371 guilders per euro.",
        ],
        "source": GMD,
        "tabs": [
            tab(
                "Real exchange rate",
                line(
                    "Real effective exchange rate",
                    reer_rebased.rename(columns={"Germany": "West Germany"}),
                    "number",
                    1,
                    markers=[{"x": "1963", "label": "Gas flows"}, {"x": "1973", "label": "Oil embargo"}],
                ),
            ),
            tab(
                "Guilders per dollar",
                line(
                    "Guilders per US dollar",
                    guilders,
                    "ratio",
                    4,
                    markers=[{"x": "1961", "label": "Revaluation"}, {"x": "1971", "label": "Dollar floats"}],
                ),
            ),
        ],
    }

    # 3. Unemployment, Netherlands and West Germany, 1960 to 1985 and 1960 to 2025
    unemployment = years(economics.get_unemployment_rate(countries=["Netherlands", "Germany"], gmdb_source=True))
    unemployment = unemployment.rename(columns={"Germany": "Germany (West to 1990)"})
    jobs_events = [{"x": "1973", "label": "Oil embargo"}, {"x": "1977", "label": "'Dutch disease'"}, {"x": "1982", "label": "Wassenaar"}]
    nl = unemployment["Netherlands"]
    out["dds-jobs"] = {
        "type": "tabs",
        "title": "Unemployment in the Netherlands and Germany",
        "subtitle": "Share of the labour force, yearly, 1960 to 1985 and 1960 to 2025",
        "note": [
            f"Dutch unemployment was {nl.loc['1970']:.1%} in 1970, {nl.loc['1977']:.1%} in 1977 and {nl.loc['1983']:.1%} in 1983. "
            f"In 2025 it was {nl.loc['2025']:.1%}.",
            "The drop in 1980 looks like a break between the sources the database joins rather than a real fall in unemployment.",
            "Germany is West Germany up to 1990.",
        ],
        "source": GMD,
        "tabs": [
            tab("1960 to 1985", line("Unemployment rate", unemployment.loc["1960":"1985"], "percent", 4, markers=jobs_events)),
            tab(
                "1960 to 2025",
                line("Unemployment rate", unemployment.loc["1960":"2025"], "percent", 4, markers=jobs_events + [{"x": "2008", "label": "Financial crisis"}]),
            ),
        ],
    }

    # 4. Then and Now: the Netherlands from 1963 and Australia from 2003, 15 years each
    then = years(economics.get_real_effective_exchange_rate(countries=["Netherlands", "Australia"]))
    jobs = years(economics.get_unemployment_rate(countries=["Netherlands", "Australia"], gmdb_source=True))

    def path(frame, country, start, length=15, rebase=True):
        part = frame[country].loc[str(start) : str(start + length)]
        return (part / part.iloc[0] * 100).to_numpy() if rebase else part.to_numpy()

    index = [str(i) for i in range(16)]
    real = pd.DataFrame(
        {"Netherlands from 1963": path(then, "Netherlands", 1963), "Australia from 2003": path(then, "Australia", 2003)}, index=index
    )
    rates = pd.DataFrame(
        {
            "Netherlands from 1963": path(jobs, "Netherlands", 1963, rebase=False),
            "Australia from 2003": path(jobs, "Australia", 2003, rebase=False),
        },
        index=index,
    )
    out["dds-then"] = {
        "type": "tabs",
        "title": "Two resource booms: the Netherlands and Australia",
        "subtitle": "Real effective exchange rate (first year = 100) and unemployment rate, yearly, 15 years from 1963 and from 2003",
        "note": [
            f"In the first ten years the real exchange rate rose {real['Netherlands from 1963'].iloc[10] / 100 - 1:.0%} for the Netherlands (1963 to 1973) "
            f"and {real['Australia from 2003'].iloc[10] / 100 - 1:.0%} for Australia (2003 to 2013). Australia's peak was {real['Australia from 2003'].max() / 100 - 1:.0%} above 2003, in 2012.",
            f"Unemployment went from {rates['Netherlands from 1963'].iloc[0]:.1%} to {rates['Netherlands from 1963'].iloc[15]:.1%} in the Netherlands (1963 to 1978) "
            f"and from {rates['Australia from 2003'].iloc[0]:.1%} to {rates['Australia from 2003'].iloc[15]:.1%} in Australia (2003 to 2018).",
        ],
        "source": GMD,
        "tabs": [
            tab("Real exchange rate", line("Real effective exchange rate", real, "number", 1, xname="Years after 1963 and 2003")),
            tab("Unemployment", line("Unemployment rate", rates, "percent", 4, xname="Years after 1963 and 2003")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

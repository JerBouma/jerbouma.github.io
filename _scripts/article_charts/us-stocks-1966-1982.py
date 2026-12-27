"""The charts of /articles/us-stocks-1966-1982.

Writes assets/data/article-charts/us-stocks-1966-1982.json and nothing else.
Every series comes from Robert Shiller's US stock market data through the Finance Toolkit's
Economics module (monthly from 1871; no key needed).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/us-stocks-1966-1982.py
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

SLUG = "us-stocks-1966-1982"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Robert Shiller, US stock market data (S&P Composite, monthly)"
HIGH, LOW = "1966-01", "1982-07"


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


def charts() -> dict:
    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller.index = shiller.index.astype(str)
    out = {}

    turn = markers((HIGH, "Share price high, 1966"), (LOW, "Share price low, 1982"))

    # 1. The S&P Composite in dollars and after inflation, January 1966 = 100
    levels = shiller[["Price", "Real Price"]] / shiller.loc[HIGH, ["Price", "Real Price"]] * 100
    names = {"Price": "In dollars", "Real Price": "After inflation"}
    out["snw-price"] = {
        "type": "tabs",
        "title": "The S&P Composite in dollars and after inflation",
        "subtitle": "Monthly, January 1966 = 100",
        "note": [
            "The S&P Composite is the index of large American companies that Robert Shiller extends back to 1871 with the Cowles Commission's index; from 1957 it is the S&P 500. The values are monthly averages of daily closes and leave out dividends.",
            "After inflation means divided by the US consumer price index. Over the sixteen and a half years from January 1966 to July 1982 consumer prices roughly tripled.",
            "The long view uses a log scale, so that equal distances stand for equal percentage changes.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("1960 to 1985", line("S&P Composite", levels.loc["1960-01":"1985-12"], names, "number", 1, markers=turn)),
            tab("1960 to 2025", line("S&P Composite", levels.loc["1960-01":"2025-12"], names, "number", 1, log=True, markers=turn)),
        ],
    }

    # 2. With dividends reinvested: real total return against the real price, January 1966 = 100
    real = shiller[["Real Price", "Real Total Return Price"]] / shiller.loc[HIGH, ["Real Price", "Real Total Return Price"]] * 100
    out["snw-total"] = {
        **line(
            "The S&P Composite after inflation, with and without dividends",
            real.loc["1966-01":"1993-12"],
            {"Real Total Return Price": "With dividends reinvested", "Real Price": "Price alone"},
            "number",
            1,
            markers=markers((LOW, "Share price low, 1982")),
        ),
        "subtitle": "Monthly, after inflation, January 1966 = 100, 1966 to 1993",
        "note": [
            "With dividends reinvested, each month's dividend buys more of the index. Both lines are divided by the US consumer price index.",
            "The real total return was back above its level of January 1966 for good from February 1983, the price alone from November 1992. These are index returns before costs and taxes, which were higher in the 1970s than later.",
        ],
        "source": SOURCE,
    }

    # 3. Earnings per share in dollars and after inflation, January 1966 = 100
    earn = pd.DataFrame({
        "Earnings": shiller["Earnings"],
        "Real Earnings": shiller["Real Earnings"],
        "Average": shiller["Real Earnings"].rolling(120).mean(),
    })
    earn = earn / earn.loc[HIGH] * 100
    out["snw-earnings"] = {
        **line(
            "Earnings per share of the S&P Composite",
            earn.loc["1960-01":"1985-12"],
            {"Earnings": "In dollars", "Real Earnings": "After inflation", "Average": "Ten-year average"},
            "number",
            1,
            markers=turn,
        ),
        "subtitle": "Monthly, twelve months of earnings, January 1966 = 100, 1960 to 1985; the ten-year average is after inflation",
        "note": [
            "Earnings are the reported earnings per share of the index over the previous twelve months. After inflation means divided by the US consumer price index.",
            "The ten-year average of real earnings is the figure the CAPE ratio divides the price by. It rose by about two fifths from January 1966 to July 1982, while the price after inflation fell by about three fifths.",
        ],
        "source": SOURCE,
    }

    # 4. CAPE and the long bond yield, 1960 to 1985, and CAPE to 2025
    rates = pd.DataFrame({
        "Yield": shiller["Long Interest Rate"],
        "Inflation": shiller["Consumer Price Index"].pct_change(12),
    })
    cape = shiller[["CAPE"]]
    out["snw-cape"] = {
        "type": "tabs",
        "title": "CAPE, ten-year bond yield and inflation",
        "subtitle": "United States, monthly; CAPE in times average earnings, yield and inflation in percent",
        "note": [
            "CAPE, the cyclically adjusted price-to-earnings ratio, is the price of the index divided by the average of its earnings over the previous ten years, both after inflation. Its average from 1881 to 2025 was about 18.",
            "The bond yield is the yield of ten-year US Treasury bonds (Shiller's long interest rate). Inflation is the rise of consumer prices over twelve months.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("CAPE, 1960 to 1985", line("CAPE", cape.loc["1960-01":"1985-12"], {"CAPE": "CAPE"}, "multiple", 2, markers=turn)),
            tab("Bond yield and inflation, 1960 to 1985", line("Bond yield and inflation", rates.loc["1960-01":"1985-12"], {"Yield": "Ten-year bond yield", "Inflation": "Inflation"}, "percent", markers=turn)),
            tab("CAPE, 1960 to 2025", line("CAPE", cape.loc["1960-01":"2025-12"], {"CAPE": "CAPE"}, "multiple", 2, markers=turn)),
        ],
    }

    # 5. Then and Now: 2019 to 2025, real price (November 2021 = 100), CAPE and inflation
    peak = "2021-11"
    recent = pd.DataFrame({
        "Real Price": shiller["Real Price"] / shiller.loc[peak, "Real Price"] * 100,
        "CAPE": shiller["CAPE"],
        "Yield": shiller["Long Interest Rate"],
        "Inflation": rates["Inflation"],
    }).loc["2019-01":"2025-12"]
    mark = markers((peak, "High of 2021"), ("2022-10", "Low of 2022"))
    out["snw-recent"] = {
        "type": "tabs",
        "title": "S&P 500 after inflation, CAPE, bond yield and inflation",
        "subtitle": "Monthly, January 2019 to December 2025",
        "note": [
            "The real price is the monthly average of the S&P 500 divided by the US consumer price index, with November 2021 = 100. CAPE and the ten-year bond yield are from the same dataset.",
            "The US consumer price index has no value for October 2025, when the shutdown of the federal government stopped its collection; Shiller's data fills that month.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Price after inflation", line("S&P 500 after inflation", recent, {"Real Price": "After inflation"}, "number", 1, markers=mark)),
            tab("CAPE", line("CAPE", recent, {"CAPE": "CAPE"}, "multiple", 2, markers=mark)),
            tab("Bond yield and inflation", line("Bond yield and inflation", recent, {"Yield": "Ten-year bond yield", "Inflation": "Inflation"}, "percent", markers=mark)),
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

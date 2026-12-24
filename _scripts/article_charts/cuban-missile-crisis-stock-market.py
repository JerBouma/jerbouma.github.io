"""The charts of /articles/cuban-missile-crisis-stock-market.

Writes assets/data/article-charts/cuban-missile-crisis-stock-market.json and nothing else.
The daily index prices need a FinancialModelingPrep key; the monthly series come from
Robert Shiller's US stock market data through the Finance Toolkit's Economics module.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/cuban-missile-crisis-stock-market.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "cuban-missile-crisis-stock-market"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY") or os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")

DAILY = "S&P Dow Jones Indices and New York Stock Exchange, via FinancialModelingPrep"
SHILLER = "Robert Shiller, US stock market data (Yale University)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    out = []
    for v in series:
        if v is None or pd.isna(v) or np.isinf(v):
            out.append(None)
        else:
            out.append(round(float(v), digits))
    return out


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


def daily(start: str, end: str) -> pd.DataFrame:
    toolkit = Toolkit(["^GSPC"], api_key=API_KEY, start_date=start, end_date=end, benchmark_ticker=None)
    data = toolkit.get_historical_data()[["Close", "Volume"]].astype(float)
    data.index = data.index.astype(str)
    return data.sort_index()


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}

    # 1. The S&P 500 from its peak of December 1961 to the end of 1962
    year = daily("1961-12-01", "1963-12-31")
    close = year["Close"]
    peak_day, peak = close.loc[:"1962-06-30"].idxmax(), close.loc[:"1962-06-30"].max()
    low_day, low = close.loc["1962-01-01":"1962-12-31"].idxmin(), close.loc["1962-01-01":"1962-12-31"].min()
    facts["peak"] = (peak_day, peak)
    facts["spring low"] = (low_day, low, round(low / peak - 1, 4))
    facts["28 May fall"] = round(close.loc["1962-05-28"] / close.loc["1962-05-25"] - 1, 4)
    facts["29 May rise"] = round(close.loc["1962-05-29"] / close.loc["1962-05-28"] - 1, 4)
    facts["volume 28 and 29 May"] = year.loc[["1962-05-28", "1962-05-29"], "Volume"].to_dict()
    later = close.loc["1962-07-01":]
    facts["back above December 1961 peak"] = later.index[later > peak][0]
    facts["end 1962"] = close.loc["1962-12-31"]
    year_1962 = close.loc["1961-12-01":"1962-12-31"].to_frame()
    out["cmc-1962"] = line(
        "S&P 500",
        year_1962,
        {"Close": "S&P 500"},
        "number",
        2,
        subtitle="Daily close, index points, 1 December 1961 to 31 December 1962",
        source=DAILY,
        markers=[
            {"x": "1962-05-28", "label": "Flash crash"},
            {"x": "1962-10-22", "label": "Missile crisis"},
        ],
        note=[
            f"The index peaked at {peak:.2f} on 12 December 1961 and closed at its low for the year, {low:.2f}, on 26 June 1962, {abs(low / peak - 1):.0%} lower. It was back above the peak of December 1961 on 3 September 1963.",
            "The S&P 500 then held 500 large companies listed in New York, weighted by market value. The figures are its price index, without dividends.",
        ],
    )

    # 2. The thirteen days, day by day: the index and the shares traded on the New York Stock Exchange
    crisis = year.loc["1962-09-04":"1962-11-30"]
    base = close.loc["1962-10-15"]
    facts["15 Oct close"] = base
    facts["23 Oct close and fall from 15 Oct"] = (close.loc["1962-10-23"], round(close.loc["1962-10-23"] / base - 1, 4))
    facts["23 Oct one-day fall"] = round(close.loc["1962-10-23"] / close.loc["1962-10-22"] - 1, 4)
    facts["24 Oct one-day rise"] = round(close.loc["1962-10-24"] / close.loc["1962-10-23"] - 1, 4)
    facts["29 Oct one-day rise"] = round(close.loc["1962-10-29"] / close.loc["1962-10-26"] - 1, 4)
    after = close.loc["1962-10-24":]
    facts["back above 15 Oct close"] = after.index[after > base][0]
    facts["end 1962 against 23 Oct"] = round(close.loc["1962-12-31"] / close.loc["1962-10-23"] - 1, 4)
    normal_volume = year.loc["1962-09-04":"1962-10-12", "Volume"].mean()
    facts["average volume 4 Sep to 12 Oct"] = round(normal_volume)
    facts["volume 22 to 24 Oct"] = year.loc["1962-10-22":"1962-10-24", "Volume"].to_dict()
    facts["24 Oct volume against normal"] = round(year.loc["1962-10-24", "Volume"] / normal_volume, 2)
    volume = (crisis["Volume"] / 1e6).to_frame("Volume")
    crisis_markers = [
        {"x": "1962-10-22", "label": "Kennedy's address"},
        {"x": "1962-10-29", "label": "Removal announced"},
    ]
    out["cmc-crisis"] = {
        "type": "tabs",
        "title": "S&P 500 and New York Stock Exchange volume in the crisis",
        "subtitle": "Daily, 4 September to 30 November 1962",
        "source": DAILY,
        "note": [
            "Kennedy was shown the photographs of the missile sites on 16 October and spoke on television on the evening of Monday 22 October, after the market had closed. Khrushchev's answer that the missiles would be taken away came on the radio on the morning of Sunday 28 October, so the marker sits on the next trading day.",
            f"Volume is the number of shares traded on the New York Stock Exchange that day, in millions. From 4 September to 12 October it averaged {normal_volume / 1e6:.1f} million a day. On 29 May 1962, the day after the flash crash, it was {year.loc['1962-05-29', 'Volume'] / 1e6:.2f} million.",
        ],
        "tabs": [
            {
                **line("S&P 500", crisis[["Close"]], {"Close": "S&P 500"}, "number", 2, markers=crisis_markers),
                "label": "S&P 500, index points",
            },
            {
                **line("Shares traded", volume, {"Volume": "Shares traded"}, "number", 2, markers=crisis_markers),
                "type": "bar",
                "label": "Shares traded, millions",
            },
        ],
    }

    # 3. Monthly S&P 500, nominal and after inflation, 1960 to 1965 and 1960 to 2025
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data()[["Price", "Real Price", "Real Total Return Price", "Consumer Price Index", "CAPE"]].astype(float)
    shiller.index = shiller.index.astype(str)
    # in dollars of December 2025: the price times the rise in consumer prices since that month
    shiller["After inflation"] = shiller["Price"] * shiller.loc["2025-12", "Consumer Price Index"] / shiller["Consumer Price Index"]
    facts["October 1962, October 1963 average price"] = shiller.loc[["1962-10", "1963-10"], "Price"].to_dict()
    facts["October 1963 against October 1962"] = round(shiller.loc["1963-10", "Price"] / shiller.loc["1962-10", "Price"] - 1, 4)
    facts["CAPE October 1962, December 1961"] = shiller.loc[["1961-12", "1962-10"], "CAPE"].round(1).to_dict()
    facts["December 2025 average price"] = round(shiller.loc["2025-12", "Price"], 1)
    facts["December 2025 against October 1962, price"] = round(shiller.loc["2025-12", "Price"] / shiller.loc["1962-10", "Price"], 1)
    facts["December 2025 against October 1962, after inflation"] = round(shiller.loc["2025-12", "After inflation"] / shiller.loc["1962-10", "After inflation"], 1)
    facts["December 2025 against October 1962, after inflation with dividends"] = round(shiller.loc["2025-12", "Real Total Return Price"] / shiller.loc["1962-10", "Real Total Return Price"], 1)
    facts["consumer prices December 2025 against October 1962"] = round(shiller.loc["2025-12", "Consumer Price Index"] / shiller.loc["1962-10", "Consumer Price Index"], 1)
    facts["CAPE December 2025"] = round(shiller.loc["2025-12", "CAPE"], 1)
    short = shiller.loc["1960-01":"1965-12"]
    long = shiller.loc["1960-01":"2025-12"]
    monthly_markers = [{"x": "1962-10", "label": "Missile crisis"}]
    out["cmc-monthly"] = {
        "type": "tabs",
        "title": "S&P 500 by month",
        "subtitle": "Monthly average of daily closes, index points, and after inflation in dollars of December 2025, 1960 to 1965 and 1960 to 2025",
        "source": SHILLER,
        "note": [
            "Shiller's monthly price is the average of the daily closes in each month, so the lows of single days, such as 26 June and 23 October 1962, do not show.",
            "The line after inflation is the same index in dollars of December 2025, deflated with US consumer prices. The long view has a log scale, on which an equal distance stands for the same percentage change.",
        ],
        "tabs": [
            {
                **line("S&P 500", short, {"Price": "S&P 500"}, "number", 2, markers=monthly_markers),
                "label": "1960 to 1965",
            },
            {
                **line("S&P 500", long, {"Price": "S&P 500", "After inflation": "After inflation"}, "number", 1, markers=monthly_markers, log=True),
                "label": "1960 to 2025",
            },
        ],
    }

    # 4. Then and Now: the S&P 500 by trading days after the last close before the crisis = 100
    june = daily("2025-05-01", "2025-08-29")["Close"]
    before = daily("2025-01-02", "2025-06-12")["Close"]
    facts["2025 record before 13 June"] = (before.idxmax(), before.max())
    first_record = june.loc["2025-06-13":]
    facts["first close above the February 2025 record"] = first_record.index[first_record > before.max()][0]
    facts["13 June 2025 fall"] = round(june.loc["2025-06-13"] / june.loc["2025-06-12"] - 1, 4)
    facts["lowest close 13 to 24 June 2025 against 12 June"] = (june.loc["2025-06-13":"2025-06-24"].idxmin(), round(june.loc["2025-06-13":"2025-06-24"].min() / june.loc["2025-06-12"] - 1, 4))
    last_2025 = daily("2025-12-01", "2025-12-31")["Close"]
    facts["31 December 2025 close"] = last_2025.iloc[-1]
    path_1962 = close.loc["1962-10-22":].iloc[:31]
    path_2025 = june.loc["2025-06-12":].iloc[:31]
    paths = pd.DataFrame({
        "1962": (path_1962 / path_1962.iloc[0] * 100).reset_index(drop=True),
        "2025": (path_2025 / path_2025.iloc[0] * 100).reset_index(drop=True),
    })
    facts["low after 1962, 2025 (index)"] = (round(paths["1962"].min(), 1), round(paths["2025"].min(), 1))
    facts["day 30 1962, 2025"] = (round(paths["1962"].iloc[30], 1), round(paths["2025"].iloc[30], 1))
    paths.index = range(len(paths))
    out["cmc-then-now"] = line(
        "S&P 500 after the Cuban missile crisis and the Israel-Iran war",
        paths,
        {"1962": "Cuban missile crisis, 1962", "2025": "Israel-Iran war, 2025"},
        "number",
        1,
        subtitle="Daily close by trading days, last close before the crisis became public = 100 (22 October 1962 and 12 June 2025), 30 trading days",
        source=DAILY,
        xname="Trading days",
        markers=[{"x": "5", "label": "Removal announced, 1962"}, {"x": "7", "label": "Ceasefire, 2025"}],
        note=[
            "Day 0 is the last close before each crisis became public: 22 October 1962, hours before Kennedy's television address, and 12 June 2025, the evening before Israel's first strikes on Iran. In 1962 Khrushchev's answer came on Sunday 28 October, before day 5. In 2025 the United States struck three Iranian nuclear sites over the weekend between day 5 and day 6, and the ceasefire began on day 7.",
            "In the week before Kennedy's address, while the crisis was still secret, the index had already fallen from 57.27 on 15 October to 54.96, about 4%.",

        ],
    )
    return out, facts


def main() -> None:
    out, facts = charts()
    for key, value in facts.items():
        print(f"{key}: {value}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

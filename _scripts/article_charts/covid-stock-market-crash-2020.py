"""The charts of /articles/covid-stock-market-crash-2020.

Writes assets/data/article-charts/covid-stock-market-crash-2020.json and nothing else.
The S&P 500 closes need a FinancialModelingPrep key in the environment; the other series
(OECD, Shiller, BIS, US Treasury) come through the Finance Toolkit without one.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/covid-stock-market-crash-2020.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Econometrics, Economics, FixedIncome, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "covid-stock-market-crash-2020"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

INDEX_SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via FinancialModelingPrep"
OECD_SOURCE = "OECD, monthly unemployment rates"
SHILLER_SOURCE = "Robert Shiller, US stock market data"
BIS_SOURCE = "Bank for International Settlements, central bank policy rates"
TREASURY_SOURCE = "US Department of the Treasury, daily par yield curve rates"


def values(series, digits: int = 5) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, area=None, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in spec["series"]:
            series["area"] = area
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def bear_markets(close: pd.Series) -> pd.DataFrame:
    """Every fall of 20% or more from a record close: its record, low and next record."""
    record = close.cummax()
    days = list(close.index)
    rows = []
    start = 0
    below = False
    for position, level in enumerate(close.to_numpy()):
        if level >= record.iloc[position]:
            if below:
                low = int(close.iloc[start : position + 1].to_numpy().argmin()) + start
                fall = close.iloc[low] / close.iloc[start] - 1
                if fall <= -0.20:
                    rows.append({"record": days[start], "low": days[low], "next record": days[position], "fall": fall,
                                 "days down": low - start, "days up": position - low, "days in all": position - start})
            start = position
            below = False
        else:
            below = True
    return pd.DataFrame(rows)


def charts() -> dict:
    if not API_KEY:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first.")
    out = {}

    toolkit = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
    close = toolkit.get_historical_data()["Close"].dropna().astype(float)
    close.index = close.index.astype(str)
    # the closes up to the end of 2025 are only for the longer tab of the first chart
    since_2020 = close.loc["2020-01-02":"2025-12-31"].to_frame("close")
    close = close.loc[:"2024-12-31"]
    days = list(close.index)

    # 1. the index in 2020 and its distance to the record
    index = pd.DataFrame({"close": close, "from record": close / close.cummax() - 1}).loc["2020-01-02":"2020-08-31"]
    out["cv-index"] = {
        "type": "tabs",
        "title": "S&P 500",
        "subtitle": "Daily close of the S&P 500 and its distance to the highest earlier close, 2 January to 31 August 2020, and the daily close from 2 January 2020 to 31 December 2025",
        "note": [
            "The index is the price index, without dividends. It closed at a record 3,386.15 on 19 February 2020, at 2,237.40 on 23 March and at 3,389.78 on 18 August, its first close above the February record.",
            "The second tab shows each close as a percentage below the highest close up to that day, which is zero on the day of a record.",
        ],
        "source": INDEX_SOURCE,
        "tabs": [
            tab("Index", chart("line", "S&P 500, daily close", index, {"close": "S&P 500"}, "number", 2)),
            tab("From its record", chart("line", "S&P 500, distance to its record close", index, {"from record": "Below the record"}, "percent", 4, area="down")),
            tab("2020 to 2025", chart("line", "S&P 500, daily close, 2020 to 2025", since_2020, {"close": "S&P 500"}, "number", 2)),
        ],
    }

    # 2. the first 60 trading days after the record of 1929, 1987 and 2020
    paths = {}
    for label, record in (("2020", "2020-02-19"), ("1987", "1987-08-25"), ("1929", "1929-09-16")):
        position = days.index(record)
        paths[label] = pd.Series((close.iloc[position : position + 61] / close.iloc[position] - 1).to_numpy())
    paths = pd.DataFrame(paths)
    out["cv-speed"] = chart(
        "line", "The S&P 500 after three record closes", paths,
        {"2020": "From 19 February 2020", "1987": "From 25 August 1987", "1929": "From 16 September 1929"}, "percent",
        subtitle="Change in the S&P 500 since its record close, daily, over the 60 trading days that followed 16 September 1929, 25 August 1987 and 19 February 2020",
        xname="Trading days since the record close",
        note=[
            "Day 0 is the last record close before the fall. The index was 30% below it after 22 trading days in 2020, 31 in 1929 and 38 in 1987. The four other falls of 30% between 1928 and 2024 needed 250 trading days or more.",
            "Before 1957 the series is the S&P Composite of 90 shares, which the index's history is linked to. In 1929 the fall went on after the 60 days shown: the low came on 1 June 1932, 86.2% below the record.",
        ],
        source=INDEX_SOURCE)

    # 3. daily moves in 2020, as a percentage and in units of trailing volatility
    econometrics = Econometrics(data=close.to_frame("S&P 500"))
    moves = econometrics.get_move_significance(rounding=6)
    moves = pd.DataFrame({"change": moves["Return"]["S&P 500"], "multiple": moves["Volatility Multiple"]["S&P 500"]}).astype(float)
    moves.index = moves.index.astype(str)
    moves = moves.loc["2020-01-02":"2020-06-30"]
    out["cv-moves"] = {
        "type": "tabs",
        "title": "Daily moves of the S&P 500",
        "subtitle": "Change in the S&P 500 on the previous close, and the same change divided by the volatility of the 252 daily changes before it, 2 January to 30 June 2020",
        "note": [
            "The volatility is the standard deviation of the 252 daily changes before each day, so a day is measured against the year that preceded it.",
            "The fall of 12.0% on 16 March 2020 was 8.3 times that volatility. The 20.5% of 19 October 1987 was 19.4 times it and the 12.9% of 28 October 1929 was 9.2 times it.",
        ],
        "source": INDEX_SOURCE,
        "tabs": [
            tab("Daily change", chart("bar", "Daily change in the S&P 500", moves, {"change": "Daily change"}, "percent")),
            tab("In units of volatility", chart("bar", "Daily change divided by its trailing volatility", moves, {"multiple": "Volatility multiple"}, "number", 2)),
        ],
    }

    # 4. the unemployment rate
    economics = Economics(start_date="1983-01-01", end_date="2024-12-31")
    unemployment = economics.get_unemployment_rate(period="monthly")["United States"].dropna()
    unemployment.index = unemployment.index.astype(str)
    unemployment = unemployment.loc["1983-01":"2021-12"].to_frame("rate")
    out["cv-jobs"] = chart(
        "line", "US unemployment rate", unemployment, {"rate": "Unemployment rate"}, "percent", 4, area=True,
        subtitle="Unemployed as a share of the labour force, United States, seasonally adjusted, monthly, January 1983 to December 2021",
        note=[
            "The OECD's monthly series for the United States starts in January 1983, at 10.4%, which was the highest reading in it until April 2020.",
            "In the spring of 2020 the Bureau of Labor Statistics reported that many people who were absent from work because of the pandemic had been recorded as employed. Counted as unemployed, they would have made the April rate almost 5 percentage points higher.",
        ],
        source=OECD_SOURCE)

    # 5. price, earnings and the ratio of the two
    shiller = economics.get_shiller_stock_market_data()
    shiller.index = shiller.index.astype(str)
    shiller = shiller.loc["2019-12":"2021-12", ["Price", "Earnings", "P/E"]].astype(float)
    indexed = shiller / shiller.loc["2019-12"] * 100
    out["cv-earnings"] = {
        "type": "tabs",
        "title": "S&P 500 price, earnings and price-to-earnings ratio",
        "subtitle": "Monthly average price of the S&P 500, earnings per share over the previous twelve months and the ratio of the two, December 2019 to December 2021",
        "note": [
            "The price is the average of the daily closes in the month, so it shows less of the fall than the daily series: the average of March 2020 was 2,652. Earnings are reported per quarter, and the months between two quarters are interpolated in a straight line.",
            "The ratio is the price divided by the earnings of the twelve months before it. It rises when earnings fall and the price does not follow.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("December 2019 = 100", chart("line", "Price, earnings and their ratio, December 2019 = 100", indexed, {"Price": "Price", "Earnings": "Earnings", "P/E": "Price-to-earnings ratio"}, "number", 1)),
            tab("Price-to-earnings ratio", chart("line", "Price divided by twelve-month earnings", shiller, {"P/E": "Price-to-earnings ratio"}, "number", 1)),
        ],
    }

    # 6. the falls of 2020 and 2022, each to its next record close
    policy = economics.get_central_bank_policy_rate(period="daily", rounding=5)["United States"].dropna()
    policy.index = policy.index.astype(str)
    policy = policy.reindex(close.index).ffill()
    fixedincome = FixedIncome(start_date="2019-01-01", end_date="2024-12-31")
    ten_year = fixedincome.get_treasury_rates()["10 Year"]
    ten_year.index = ten_year.index.astype(str)
    ten_year = ten_year.reindex(close.index).ffill()

    length = days.index("2024-01-19") - days.index("2022-01-03") + 1
    both = {}
    for label, record, recovered in (("2020", "2020-02-19", "2020-08-18"), ("2022", "2022-01-03", "2024-01-19")):
        span = days[days.index(record) : days.index(recovered) + 1]
        pad = [np.nan] * (length - len(span))
        both[f"index {label}"] = list(close.loc[span] / close.loc[record] - 1) + pad
        both[f"policy {label}"] = list(policy.loc[span] - policy.loc[record]) + pad
        both[f"yield {label}"] = list(ten_year.loc[span] - ten_year.loc[record]) + pad
    both = pd.DataFrame(both)
    names = {"2020": "From 19 February 2020", "2022": "From 3 January 2022"}
    xname = "Trading days since the record close"
    out["cv-then-now"] = {
        "type": "tabs",
        "title": "Two falls of the S&P 500 and the interest rates around them",
        "subtitle": "Change since the record closes of 19 February 2020 and 3 January 2022, each until the next record close: the S&P 500 in %, and the federal funds target and the 10-year Treasury yield in percentage points",
        "note": [
            "Day 0 is the record close before each fall. The line of 2020 ends on day 126, 18 August 2020, and the line of 2022 on day 513, 19 January 2024, the days of the next record close.",
            "The federal funds target is a range of a quarter point, and the Bank for International Settlements records its midpoint and the day a change took effect: the cuts announced on 3 and 15 March 2020 are in the series on 4 and 16 March.",
        ],
        "source": f"{INDEX_SOURCE}; {BIS_SOURCE}; {TREASURY_SOURCE}",
        "tabs": [
            tab("S&P 500", chart("line", "Change in the S&P 500", both, {f"index {k}": v for k, v in names.items()}, "percent", xname=xname)),
            tab("Policy rate", chart("line", "Change in the federal funds target", both, {f"policy {k}": v for k, v in names.items()}, "percent", 5, xname=xname)),
            tab("10-year yield", chart("line", "Change in the 10-year Treasury yield", both, {f"yield {k}": v for k, v in names.items()}, "percent", xname=xname)),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

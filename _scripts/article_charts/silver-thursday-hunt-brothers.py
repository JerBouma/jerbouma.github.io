"""The charts of /articles/silver-thursday-hunt-brothers.

Writes assets/data/article-charts/silver-thursday-hunt-brothers.json and nothing else.
The S&P 500 closes need a FinancialModelingPrep key in the environment; the other series
come from the Finance Toolkit's Economics module without a key.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/silver-thursday-hunt-brothers.py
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

SLUG = "silver-thursday-hunt-brothers"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

WB_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet)"
GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
INDEX_SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via FinancialModelingPrep"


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
    if not API_KEY:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first.")

    economics = Economics(start_date="1960-01-01", end_date="2015-12-31")
    out = {}

    metals = economics.get_commodity_prices(commodity=["Silver", "Gold"], rounding=2)
    metals.index = metals.index.astype(str)
    silver = metals["Silver"]
    real = economics.get_commodity_prices(commodity="Silver", deflate_with="United States", rounding=2)["Silver"]
    real.index = real.index.astype(str)

    # 1. the price in the years around the peak
    out["sth-price"] = line(
        "Silver price", silver.loc["1978-01":"1982-12"].to_frame("silver"), {"silver": "Silver"}, "price", 2,
        subtitle="US dollars per troy ounce, monthly average, January 1978 to December 1982",
        note=[
            "The source rounds the monthly average to ten cents.",
            "A monthly average hides the daily extremes. Silver traded above $50 an ounce in mid-January 1980, against an average of $38.90 for that month.",
            "The monthly average rose from $6.20 in January 1979 to $38.90 in January 1980, and from $9.30 in August 1979, and it fell 67% from January to May 1980.",
            "According to the staff report of the Securities and Exchange Commission (1982), the Hunts and their company owned or controlled about 123 million ounces at the end of July 1979, as bullion and futures, and about 195 million on 31 December 1979.",
        ],
        source=WB_SOURCE)

    # 2. ounces of silver for one ounce of gold
    ratio = (metals["Gold"] / metals["Silver"]).loc["1970-01":"1985-12"].to_frame("ratio")
    out["sth-ratio"] = line(
        "Gold-silver ratio", ratio, {"ratio": "Ounces of silver for one ounce of gold"}, "number", 1,
        subtitle="Monthly average gold price divided by the monthly average silver price, January 1970 to December 1985",
        note=[
            "The source rounds gold to whole dollars and silver to ten cents, so with silver below $5 the ratio moves in steps of about one.",
            "The ratio averaged 32 from 1970 to 1978, was 37 in January 1979 and 17 in January 1980, the lowest month in the chart. Gold went from $227 to $675 an ounce over the same year.",
        ],
        source=WB_SOURCE)

    # 3. the stock market and the federal funds rate in the first half of 1980
    toolkit = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1979-12-31", end_date="1980-07-31", benchmark_ticker=None, progress_bar=False)
    sp500 = toolkit.get_historical_data()["Close"].astype(float)
    sp500 = sp500.iloc[:, 0] if isinstance(sp500, pd.DataFrame) else sp500
    sp500.index = sp500.index.astype(str)
    sp500 = sp500.sort_index().loc["1980-01-02":"1980-06-30"]
    policy = economics.get_central_bank_policy_rate(period="daily")["United States"].dropna()
    policy.index = policy.index.astype(str)
    policy = policy.loc["1980-01-02":"1980-06-30"]
    out["sth-stocks"] = {
        "type": "tabs",
        "title": "S&P 500 and the federal funds rate",
        "subtitle": "Daily close of the S&P 500 and the daily federal funds rate, 2 January to 30 June 1980",
        "note": [
            "The federal funds rate is the daily effective rate as the Bank for International Settlements records it. The Federal Reserve steered bank reserves in these months and let the rate move, which is why it swings from day to day.",
            "On Silver Thursday, 27 March 1980, the S&P 500 closed at 98.22, 17.1% below its high of 118.44 on 13 February, its lowest close of the first half of 1980. It closed 0.5% lower that day and rose 2.5% the day after. By 30 June it was back at 114.24.",
            "The federal funds rate went from 13.7% on average in January to 19.04% on 27 March, peaked at 19.96% on 3 April and averaged 9.4% in June. US consumer prices were 14.8% higher than a year earlier in March 1980.",
            "On Comex the spot price of silver closed at $10.80 on 27 March 1980, after $15.80 the day before. Bache had asked the Hunts for $135 million. A group of 13 banks later lent $1.1 billion to Placid Oil, the Hunt family company (SEC staff report, 1982; Volcker, 1 May 1980).",
        ],
        "source": f"{INDEX_SOURCE}; {BIS_RATE_SOURCE}",
        "tabs": [
            tab("S&P 500", line("S&P 500, daily close", sp500.to_frame("close"), {"close": "S&P 500"}, "number", 2)),
            tab("Federal funds rate", line("Federal funds rate", policy.to_frame("rate"), {"rate": "Federal funds rate"}, "percent")),
        ],
    }

    # 4. the price in dollars of December 2015 and the distance below the earlier peak,
    # and both prices up to December 2025 (real in dollars of December 2025)
    later = Economics(start_date="1960-01-01", end_date="2025-12-31")
    silver_2025 = later.get_commodity_prices(commodity="Silver", rounding=2)["Silver"]
    real_2025 = later.get_commodity_prices(commodity="Silver", deflate_with="United States", rounding=2)["Silver"]
    since_1970 = pd.DataFrame({"real": real_2025, "nominal": silver_2025})
    since_1970.index = since_1970.index.astype(str)
    since_1970 = since_1970.loc["1970-01":"2025-12"]
    both = pd.DataFrame({"real": real, "nominal": silver}).loc["1970-01":"2015-12"]
    below = both / both.cummax() - 1
    out["sth-real"] = {
        "type": "tabs",
        "title": "Silver price in real terms",
        "subtitle": "US dollars per troy ounce, monthly average, January 1970 to December 2015, deflated with US consumer prices, logarithmic scale; and the distance below the highest price up to each month",
        "note": [
            "The real price is each month's price multiplied by the US consumer price index of December 2015 and divided by the index of that month. Both lines therefore meet in December 2015.",
            "The second tab shows how far each month was below the highest monthly average up to that month. Zero means a new high.",
            "In dollars of December 2015 silver went from $118 in January 1980 to $5.47 in November 2001, a loss of 95%; in January 1979 it was $21. In dollars of the day the lowest month after 1980 was March 1993 at $3.60, and the January 1980 average was first passed again in April 2011.",
            "The third tab runs both series to December 2025, with the real price in dollars of December 2025. October 2025 has no US consumer price figure, so the real line has a gap there.",
        ],
        "source": f"{WB_SOURCE}; US consumer prices via the {GMDB_SOURCE}",
        "tabs": [
            tab("Price", line("Silver price in dollars of the day and of December 2015", both, {"real": "In dollars of December 2015", "nominal": "In dollars of the day"}, "price", 2, log=True, directLabels=False)),
            tab("Below the peak", line("Silver price below its earlier peak", below, {"real": "In dollars of December 2015", "nominal": "In dollars of the day"}, "percent", directLabels=False)),
            tab("1970 to 2025", line("Silver price in dollars of the day and of December 2025", since_1970, {"real": "In dollars of December 2025", "nominal": "In dollars of the day"}, "price", 2, log=True, directLabels=False)),
        ],
    }

    # 5. the real price around the peaks of January 1980 and April 2011
    def path(peak, before=120, after=56):
        position = list(real.index).index(peak)
        window = real.iloc[position - before : position + after + 1]
        return pd.Series((window / real.loc[peak] * 100).values, index=range(-before, after + 1))

    paths = pd.DataFrame({"1980": path("1980-01"), "2011": path("2011-04")})
    out["sth-then-now"] = line(
        "Real silver price around the peaks of 1980 and 2011", paths, {"1980": "Around January 1980", "2011": "Around April 2011"}, "number", 1,
        subtitle="Monthly average price in dollars of December 2015, peak month = 100, from 120 months before each peak to 56 months after it",
        note=[
            "The 56 months after April 2011 end in December 2015. The same number of months after January 1980 ends in September 1984.",
            "In dollars of December 2015 the April 2011 average was $44.91, 62% below the $118.26 of January 1980. In the twelve months before each peak the real price rose 5.5 times in 1980 and 2.3 times in 2011. 56 months after the peak it was 86% lower in 1984 and 69% lower in December 2015.",
            "From 25 April 2011 the exchange raised the margin on silver futures by 84% in less than two weeks, and in the week to 6 May the futures price fell 27.4% (InvestmentNews).",
        ],
        xname="Months from the peak",
        source=f"{WB_SOURCE}; US consumer prices via the {GMDB_SOURCE}")
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

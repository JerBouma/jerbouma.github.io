"""The charts of /articles/volmageddon-2018.

Writes assets/data/article-charts/volmageddon-2018.json and nothing else.
The VIX comes from the Finance Toolkit's Economics module (Cboe volatility indices, no key
needed); the S&P 500 and the short-volatility funds from FinancialModelingPrep through
Toolkit.get_historical_data, which needs FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/volmageddon-2018.py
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

SLUG = "volmageddon-2018"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

CBOE = "Cboe volatility indices (VIX, VIX3M)"
FMP = "Daily prices via FinancialModelingPrep"


def values(series, digits: int = 2) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=2, **extra) -> dict:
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


def markers(axis, *pairs) -> list:
    """Markers at the first axis value on or after each date."""
    axis = [str(x) for x in axis]
    return [{"x": next(value for value in axis if value >= date), "label": label} for date, label in pairs]


def days(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    frame.index = pd.to_datetime(frame.index.astype(str)).strftime("%Y-%m-%d")
    return frame


def charts() -> dict:
    key = os.environ["FINANCIAL_MODELING_PREP_API_KEY"]
    out = {}

    economics = Economics(start_date="1990-01-01", end_date="2025-12-31")
    implied = economics.get_implied_volatility(markets="US Equity", period="daily")["US Equity"] * 100
    implied = days(implied)
    vix = implied["1M"]
    stamp = pd.to_datetime(vix.index)

    # 1. The VIX, daily 2016 to March 2018 and monthly average 1990 to 2025
    yearly = vix.groupby(stamp.year).mean()
    monthly = vix.groupby(stamp.strftime("%Y-%m")).mean().to_frame("VIX")
    below_10_2017 = int((vix.loc["2017-01-01":"2017-12-31"] < 10).sum())
    below_10_before = int((vix.loc[:"2016-12-31"] < 10).sum())
    print("Yearly averages, lowest:", yearly.sort_values().head(3).round(1).to_dict())
    print("Closes below 10: 2017", below_10_2017, "1990 to 2016", below_10_before)
    print("Lowest close 2017:", vix.loc["2017-01-01":"2017-12-31"].min(), vix.loc["2017-01-01":"2017-12-31"].idxmin())
    print("Average 1990 to 2025:", round(vix.mean(), 1), "December 2025:", round(monthly.loc["2025-12", "VIX"], 1))
    short = vix.loc["2016-01-04":"2018-03-29"].to_frame("VIX")
    out["vlm-calm"] = {
        "type": "tabs",
        "title": "The VIX",
        "subtitle": "Expected volatility of the S&P 500 over the next 30 days, in percent a year, daily closes from January 2016 to March 2018 and monthly averages from 1990 to 2025",
        "note": [
            "The VIX is calculated by Cboe from the prices of S&P 500 options. A VIX of 11 means the options were priced for a yearly volatility of about 11%, or daily moves of about 0.7%.",
            f"In 2017 the VIX averaged {yearly.loc[2017]:.1f}, the lowest yearly average since the series starts in 1990, and it closed below 10 on {below_10_2017} days, against {below_10_before} days in all of 1990 to 2016. Its lowest close was {vix.loc['2017-01-01':'2017-12-31'].min():.2f}, on 3 November 2017.",
            f"From 1990 to 2025 the VIX averaged {vix.mean():.1f}. In December 2025 it averaged {monthly.loc['2025-12', 'VIX']:.1f}.",
        ],
        "source": CBOE,
        "tabs": [
            tab("2016 to March 2018", line("The VIX", short, {"VIX": "VIX"}, "number", markers=markers(short.index, ("2018-02-05", "5 February 2018")))),
            tab("1990 to 2025", line("The VIX", monthly, {"VIX": "VIX, monthly average"}, "number", 1, markers=markers(monthly.index, ("2018-02", "February 2018")), area=True)),
        ],
    }

    # 2. SVXY against the S&P 500, 30 December 2016 = 100, and the VIX against the three-month VIX
    toolkit = Toolkit(["^GSPC", "SVXY"], api_key=key, start_date="2016-12-30", end_date="2018-03-29", benchmark_ticker=None)
    close = days(toolkit.get_historical_data()["Close"])
    rebased = close / close.loc["2016-12-30"] * 100
    bet = rebased.loc[:"2018-02-27"]
    print("2017 return: SVXY", round(close.loc["2017-12-29", "SVXY"] / close.loc["2016-12-30", "SVXY"] - 1, 3),
          "S&P 500", round(close.loc["2017-12-29", "^GSPC"] / close.loc["2016-12-30", "^GSPC"] - 1, 3))
    print("SVXY on 6 February 2018 (30 December 2016 = 100):", round(rebased.loc["2018-02-06", "SVXY"], 1))
    curve = implied.loc["2017-01-03":"2018-03-29", ["1M", "3M"]]
    share_below = float((curve.loc[:"2017-12-29", "1M"] < curve.loc[:"2017-12-29", "3M"]).mean())
    print("Share of 2017 days with the VIX below the three-month VIX:", round(share_below, 3))
    out["vlm-bet"] = {
        "type": "tabs",
        "title": "A fund that bet on calm",
        "subtitle": "ProShares Short VIX Short-Term Futures ETF (SVXY) and the S&P 500, 30 December 2016 = 100, and the VIX against the three-month VIX, daily, 2017 to 2018",
        "note": [
            f"SVXY aimed for the inverse of the daily return of an index of the two nearest VIX futures until 27 February 2018, when ProShares cut that to half. The chart stops on that day. In 2017 the fund rose {close.loc['2017-12-29', 'SVXY'] / close.loc['2016-12-30', 'SVXY'] - 1:.0%} and the S&P 500 {close.loc['2017-12-29', '^GSPC'] / close.loc['2016-12-30', '^GSPC'] - 1:.0%}, both without dividends.",
            f"The three-month VIX (VIX3M) is priced from S&P 500 options that run for three months. On {share_below:.0%} of the trading days of 2017 it was above the VIX, a sign that VIX futures for later months cost more than the VIX itself. A fund that sells those futures earns that gap when nothing happens.",
        ],
        "source": f"{FMP}; {CBOE}",
        "tabs": [
            tab("SVXY and the S&P 500", line("A fund that bet on calm", bet, {"SVXY": "SVXY", "^GSPC": "S&P 500"}, "number", 1, markers=markers(bet.index, ("2018-02-05", "5 February")))),
            tab("VIX and three-month VIX", line("A fund that bet on calm", curve, {"1M": "VIX", "3M": "Three-month VIX"}, "number", markers=markers(curve.index, ("2018-02-05", "5 February")))),
        ],
    }

    # 3. The S&P 500 and the VIX, daily, January to March 2018
    toolkit = Toolkit(["^GSPC", "SVXY"], api_key=key, start_date="2018-01-02", end_date="2018-12-31", benchmark_ticker=None)
    year = days(toolkit.get_historical_data()["Close"])
    sp500 = year["^GSPC"]
    record = sp500.loc["2018-01-01":"2018-01-31"].max()
    low = sp500.loc["2018-02-01":"2018-02-28"].min()
    back = sp500.loc["2018-02-01":][sp500.loc["2018-02-01":] > record].index[0]
    print("S&P 500 record 26 January", round(record, 2), "low", sp500.loc["2018-02-01":"2018-02-28"].idxmin(), round(low / record - 1, 3), "back above on", back)
    print("5 February: S&P 500", round(sp500.pct_change().loc["2018-02-05"], 4), "VIX", round(vix.loc["2018-02-05"] / vix.loc["2018-02-02"] - 1, 3),
          vix.loc["2018-02-02"], vix.loc["2018-02-05"], "nine-day VIX", round(implied.loc["2018-02-05", "9D"], 2))
    print("Largest daily rises of the VIX:", vix.pct_change().sort_values().tail(3).round(3).to_dict())
    print("SVXY 2 to 5 and 2 to 6 February:", round(year.loc["2018-02-05", "SVXY"] / year.loc["2018-02-02", "SVXY"] - 1, 3),
          round(year.loc["2018-02-06", "SVXY"] / year.loc["2018-02-02", "SVXY"] - 1, 3))
    window = pd.DataFrame({"S&P 500": sp500.loc[:"2018-03-29"], "VIX": vix.loc["2018-01-02":"2018-03-29"]})
    out["vlm-day"] = {
        "type": "tabs",
        "title": "The S&P 500 and the VIX",
        "subtitle": "Daily closes, 2 January to 29 March 2018",
        "note": [
            f"The S&P 500 closed at a record of {record:,.0f} on 26 January 2018. By 8 February it was {abs(low / record - 1):.1%} lower, just past the 10% that marks a correction, and it closed above the January record again on 24 August 2018.",
            f"The VIX closed at {vix.loc['2018-02-02']:.2f} on Friday 2 February and at {vix.loc['2018-02-05']:.2f} on Monday 5 February, a rise of {vix.loc['2018-02-05'] / vix.loc['2018-02-02'] - 1:.0%}, the largest one-day rise in its closes since 1990.",
        ],
        "source": f"{FMP}; {CBOE}",
        "tabs": [
            tab("S&P 500", line("The S&P 500 and the VIX", window, {"S&P 500": "S&P 500"}, "number", markers=markers(window.index, ("2018-02-05", "5 February")))),
            tab("VIX", line("The S&P 500 and the VIX", window, {"VIX": "VIX"}, "number", markers=markers(window.index, ("2018-02-05", "5 February")))),
        ],
    }

    # 4. Then and now: the short-volatility funds and the VIX by trading days, February 2018 and August 2024
    def path(tickers, start, end, base, n=20):
        toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=end, benchmark_ticker=None)
        prices = toolkit.get_historical_data()["Close"]
        if isinstance(prices, pd.Series):
            prices = prices.to_frame(tickers[0])
        prices = days(prices).loc[base:].iloc[: n + 1]
        return (prices / prices.iloc[0] * 100).reset_index(drop=True)

    early = path(["SVXY"], "2018-01-22", "2018-03-29", "2018-02-02")
    late = path(["SVXY", "SVIX"], "2024-07-22", "2024-09-30", "2024-08-02")
    funds = pd.DataFrame({"SVXY 2018": early["SVXY"], "SVXY 2024": late["SVXY"], "SVIX 2024": late["SVIX"]})
    vix_paths = pd.DataFrame({
        "VIX 2018": vix.loc["2018-02-02":].iloc[:21].reset_index(drop=True),
        "VIX 2024": vix.loc["2024-08-02":].iloc[:21].reset_index(drop=True),
    })
    funds.index = vix_paths.index = range(0, 21)
    print("Funds, worst close and after 20 days:\n", funds.min().round(1).to_dict(), funds.iloc[20].round(1).to_dict())
    print("Funds, day 1 (5 February 2018 and 5 August 2024):", funds.iloc[1].round(1).to_dict())
    print("VIX 2 and 5 August 2024:", vix.loc["2024-08-02"], vix.loc["2024-08-05"], round(vix.loc["2024-08-05"] / vix.loc["2024-08-02"] - 1, 3))
    out["vlm-then-now"] = {
        "type": "tabs",
        "title": "Short-volatility funds in 2018 and 2024",
        "subtitle": "Close by trading days from the last close before the VIX jumped (2 February 2018 and 2 August 2024 = 100), 20 trading days",
        "note": [
            "SVXY aimed for the inverse of the daily return of the short-term VIX futures index in February 2018 and for half of it in August 2024. SVIX, the Volatility Shares -1x Short VIX Futures ETF, aimed for the full inverse in 2024.",
            f"On 5 August 2024 SVXY lost {abs(funds.loc[1, 'SVXY 2024'] / 100 - 1):.0%} and SVIX {abs(funds.loc[1, 'SVIX 2024'] / 100 - 1):.0%}. In February 2018 SVXY's fall came over two days: the VIX futures it held rose after the stock market had closed on 5 February, so most of the loss showed in the price of 6 February.",
        ],
        "source": f"{FMP}; {CBOE}",
        "tabs": [
            tab("Short-volatility funds", {**line("Short-volatility funds in 2018 and 2024", funds, {c: c for c in funds.columns}, "number", 1), "xname": "Trading days"}),
            tab("VIX", {**line("Short-volatility funds in 2018 and 2024", vix_paths, {c: c for c in vix_paths.columns}, "number"), "xname": "Trading days"}),
        ],
    }
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print("Wrote", OUTPUT)


if __name__ == "__main__":
    main()

"""The charts of /articles/stock-market-closed-1914.

Writes assets/data/article-charts/stock-market-closed-1914.json and nothing else.
Shiller's data, the Bank of England's millennium dataset and the Global Macro Database come
through the Finance Toolkit without a key. The S&P 500 of 2001 needs FINANCIAL_MODELING_PREP_KEY.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/stock-market-closed-1914.py
"""

import json
import logging
import os
import warnings
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "stock-market-closed-1914"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SHILLER_SOURCE = "Robert Shiller, US stock market data (Irrational Exuberance)"
BOE_SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
GMD_SOURCE = "Global Macro Database"
FMP_SOURCE = "Daily closing prices via FinancialModelingPrep"

BASE = "Monetary base"
NOTES = "Notes and coin in circulation"
SHEET = "Bank of England Balance sheet (% of nominal GDP)"
SHARES = "Share prices"
CONSOLS = "Consols / long-term government bond yields"
DEBT = "UK Public sector debt (as a % of nominal GDP: measure 1)"
POUND = "$/£ exchange rate"
PRICES = "Consumer price index"

# the months without trading in New York
CLOSED = ["1914-08", "1914-09", "1914-10", "1914-11"]
# the days without trading in September 2001
CLOSED_2001 = ["2001-09-11", "2001-09-12", "2001-09-13", "2001-09-14"]


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def text_index(frame):
    frame.index = frame.index.astype(str)
    return frame


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1900-01-01", end_date="2025-12-31")

    # 1. share prices in New York around the closure
    shiller = text_index(economics.get_shiller_stock_market_data()).astype(float)
    price = shiller["Price"].copy()
    traded = price.copy()
    traded.loc[CLOSED] = np.nan
    first = pd.DataFrame({"price": traded}).loc["1913-01":"1916-12"]
    longer = pd.DataFrame({"price": traded}).loc["1913-01":"2025-12"]
    real_multiple = (price["2025-12"] / shiller.loc["2025-12", "Consumer Price Index"]) / (price["1914-07"] / shiller.loc["1914-07", "Consumer Price Index"])
    out["x14-new-york"] = {
        "type": "tabs",
        "title": "Share prices in New York",
        "subtitle": "S&P Composite index, monthly average of daily closing prices, January 1913 to December 1916 and, in the second tab, to December 2025 on a logarithmic axis, without the four months in which the exchange was closed",
        "note": [
            "The New York Stock Exchange did not trade from 31 July to 11 December 1914. Shiller's file repeats the July value of 7.68 for August to November. I left those four months empty.",
            "Each point is the average of the daily closing prices of a month, so July 1914 mixes the calm first weeks with the falls of the last days, and December 1914 holds only the sessions from 12 December. Dividends are not included.",
            f"The index averaged 7.35 in December 1914, when trading resumed, and 9.48 a year later. In December 2025 it averaged {price['2025-12']:,.0f}, about {price['2025-12'] / price['1914-07']:,.0f} times its July 1914 level, or about {real_multiple:.0f} times after American consumer prices.",
            "The second tab has a logarithmic axis, on which equal distances are equal percentage changes.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("1913 to 1916", chart("line", "Share prices in New York, 1913 to 1916", first, {"price": "S&P Composite"}, "number", 2)),
            tab("1913 to 2025", chart("line", "Share prices in New York, 1913 to 2025", longer, {"price": "S&P Composite"}, "number", 2, log=True)),
        ],
    }

    # 2. the money that ended the run in London
    millennium = text_index(economics.get_millennium_of_macroeconomic_data()).astype(float)
    money = millennium.loc["1908":"1920", [BASE, NOTES, SHEET]]
    out["x14-london-money"] = {
        "type": "tabs",
        "title": "Money in the United Kingdom",
        "subtitle": "Monetary base and notes and coin in circulation, in millions of pounds, yearly, 1908 to 1920; and the balance sheet of the Bank of England as a share of GDP",
        "note": [
            "The monetary base is the notes and coin in circulation plus the balances banks hold at the Bank of England. From August 1914 it includes the £1 and 10-shilling notes of the Treasury.",
            "The monetary base was £245 million in 1913 and £347 million in 1914. Notes and coin went from £197 million to £250 million.",
        ],
        "source": BOE_SOURCE,
        "tabs": [
            tab("Money", chart("line", "Monetary base and notes and coin", money, {BASE: "Monetary base", NOTES: "Notes and coin"}, "number", 1)),
            tab("Bank of England", chart("bar", "Balance sheet of the Bank of England as a share of GDP", money, {SHEET: "Balance sheet to GDP"}, "percent", 4)),
        ],
    }

    # 3. the American trade surplus, exports and company earnings
    balance = text_index(economics.get_trade_balance(countries=["United States"]))["United States"].astype(float)
    exports = text_index(economics.get_exports(countries=["United States"]))["United States"].astype(float)
    imports = text_index(economics.get_imports(countries=["United States"]))["United States"].astype(float)
    exports_to_gdp = text_index(economics.get_exports_to_gdp_ratio(countries=["United States"]))["United States"].astype(float)
    current_account = text_index(economics.get_current_account_balance_to_gdp_ratio(countries=["United States"]))["United States"].astype(float)
    trade = pd.DataFrame({"balance": balance, "exports": exports, "imports": imports, "exports to gdp": exports_to_gdp, "current account": current_account}).loc["1908":"1919"]
    earnings = pd.DataFrame({"earnings": shiller["Earnings"]}).loc["1913-01":"1916-12"]
    out["x14-trade"] = {
        "type": "tabs",
        "title": "Trade and company earnings of the United States",
        "subtitle": "Exports minus imports of goods and services, in millions of dollars, yearly, 1908 to 1919; exports and imports; and the earnings per share of the S&P Composite over the past twelve months, January 1913 to December 1916",
        "note": [
            "The trade figures are those of the Global Macro Database, which joins historical reconstructions to the modern national accounts. Exports were $2,700 million in 1914 and $6,196 million in 1916.",
            "Earnings are per share of the index over the previous twelve months. Shiller's file has them per year and fills the months in between on a straight line. They were 0.52 in December 1914 and 1.53 in December 1916.",
            "The pound cost $4.93 on average in 1914, when Americans needed sterling to pay London, and $4.76 in 1915 (Bank of England, A millennium of macroeconomic data).",
        ],
        "source": f"{GMD_SOURCE}; {SHILLER_SOURCE}",
        "tabs": [
            tab("Trade surplus", chart("bar", "Exports minus imports", trade, {"balance": "Trade surplus"}, "number", 0)),
            tab("Exports and imports", chart("line", "Exports and imports of goods and services", trade, {"exports": "Exports", "imports": "Imports"}, "number", 0)),
            tab("Earnings", chart("line", "Earnings per share of the S&P Composite", earnings, {"earnings": "Earnings per share"}, "number", 2, area=True)),
        ],
    }

    # 4. London and New York after reopening
    december = price[price.index.str.endswith("-12")]
    december.index = december.index.str[:4]
    year_end = pd.DataFrame({"London": millennium[SHARES], "New York": december}).loc["1908":"1920"]
    indexed = year_end / year_end.loc["1913"] * 100
    britain = millennium.loc["1908":"1920", [CONSOLS, DEBT]]
    out["x14-reopening"] = {
        "type": "tabs",
        "title": "Share prices in London and New York, and British public finances",
        "subtitle": "Share price indices at the end of the year, 1908 to 1920, end of 1913 = 100; the yield on British Consols, average of the year; and UK public sector debt as a share of GDP",
        "note": [
            "London is the dataset's index of British share prices at the end of each year, and New York is the December average of the S&P Composite. Neither includes dividends. The London value for the end of 1914 dates from the closure, so it rests on the last prices before 31 July.",
            "At the end of 1915 London's index was 24% below its level of the end of 1913 and New York's 18% above it.",
            "Both are in the money of the day. British consumer prices rose 15% between 1913 and 1915 and American prices 3%, and British prices had more than doubled by 1918.",
        ],
        "source": f"{BOE_SOURCE}; {SHILLER_SOURCE}",
        "tabs": [
            tab("Share prices", chart("line", "Share prices at the end of the year", indexed, {"London": "London", "New York": "New York"}, "number", 1)),
            tab("Consols yield", chart("line", "Yield on British Consols", britain, {CONSOLS: "Consols yield"}, "percent", 4, area=True)),
            tab("Public debt", chart("line", "UK public sector debt as a share of GDP", britain, {DEBT: "Debt to GDP"}, "percent", 4, area=True)),
        ],
    }

    # 5. then and now: the four days of September 2001
    toolkit = Toolkit(["^GSPC"], api_key=os.environ.get("FINANCIAL_MODELING_PREP_KEY", ""), start_date="2001-08-01", end_date="2001-12-31", benchmark_ticker=None, progress_bar=False)
    close = toolkit.get_historical_data()["Close"]
    close = text_index(close.squeeze() if isinstance(close, pd.DataFrame) else close).astype(float)
    days = close.loc["2001-08-01":"2001-10-31"]
    with_gap = pd.concat([days, pd.Series(np.nan, index=CLOSED_2001)]).sort_index()
    out["x14-2001"] = {
        "type": "line",
        "title": "S&P 500 around the closure of September 2001",
        "subtitle": "Daily closing level of the S&P 500, 1 August to 31 October 2001, without the four trading days on which the exchanges were closed",
        "note": [
            "The New York Stock Exchange and Nasdaq did not open from Tuesday 11 to Friday 14 September 2001. Those four days are left empty.",
            "The index closed at 1,092.54 on 10 September, at 965.80 on 21 September and at 1,097.43 on 11 October: 4.9% lower on the first day of trading, 11.6% lower after five sessions and back above the level of 10 September after 19. Dividends are not included.",
        ],
        "source": FMP_SOURCE,
        **{k: v for k, v in chart("line", "", pd.DataFrame({"close": with_gap}), {"close": "S&P 500"}, "number", 2).items() if k in ("x", "series", "format")},
    }

    # the numbers the text uses
    reopened = close.loc["2001-09-17":]
    back = reopened[reopened >= close.loc["2001-09-10"]].index[0]
    cpi_us = shiller["Consumer Price Index"]
    facts = {
        "days closed New York (31 Jul to 12 Dec 1914)": (date(1914, 12, 12) - date(1914, 7, 31)).days,
        "days closed London (31 Jul 1914 to 4 Jan 1915)": (date(1915, 1, 4) - date(1914, 7, 31)).days,
        "weekdays": (date(1914, 7, 31).strftime("%A"), date(1914, 12, 12).strftime("%A"), date(1915, 1, 4).strftime("%A"), date(1914, 11, 28).strftime("%A"), date(1915, 4, 1).strftime("%A")),
        "price": {m: price[m] for m in ("1912-09", "1913-12", "1914-01", "1914-06", "1914-07", "1914-12", "1915-01", "1915-02", "1915-03", "1915-04", "1915-07", "1915-12", "1916-11", "1916-12")},
        "price high 1909-1914": (price.loc["1909-01":"1914-07"].idxmax(), price.loc["1909-01":"1914-07"].max()),
        "price low 1914-1916": (price.loc["1914-07":"1916-12"].idxmin(), price.loc["1914-07":"1916-12"].min()),
        "Jul 1914 on Jun": price["1914-07"] / price["1914-06"] - 1,
        "Dec 1914 on Jul": price["1914-12"] / price["1914-07"] - 1,
        "Feb 1915 on Jul 1914": price["1915-02"] / price["1914-07"] - 1,
        "first month above Jul 1914": price.loc["1914-12":][price.loc["1914-12":] > price["1914-07"]].index[0],
        "Jul 1915 on Jul 1914": price["1915-07"] / price["1914-07"] - 1,
        "Dec 1915 on Jul 1914": price["1915-12"] / price["1914-07"] - 1,
        "Dec 1915 on Dec 1913": price["1915-12"] / price["1913-12"] - 1,
        "Nov 1916 on Jul 1914": price["1916-11"] / price["1914-07"] - 1,
        "earnings": {m: shiller.loc[m, "Earnings"] for m in ("1913-12", "1914-07", "1914-12", "1915-12", "1916-12")},
        "earnings Dec 1916 on Dec 1914": shiller.loc["1916-12", "Earnings"] / shiller.loc["1914-12", "Earnings"],
        "dividend": {m: shiller.loc[m, "Dividend"] for m in ("1913-12", "1914-12", "1916-12")},
        "P/E": {m: round(price[m] / shiller.loc[m, "Earnings"], 1) for m in ("1914-07", "1914-12", "1915-12", "1916-12")},
        "US cpi 1915 on 1913": cpi_us.loc["1915-01":"1915-12"].mean() / cpi_us.loc["1913-01":"1913-12"].mean() - 1,
        "UK money": money.round(4).to_dict(),
        "base 1914 on 1913": money.loc["1914", BASE] / money.loc["1913", BASE] - 1,
        "base average yearly growth 1908-1913": (money.loc["1913", BASE] / money.loc["1908", BASE]) ** (1 / 5) - 1,
        "notes 1914 on 1913": money.loc["1914", NOTES] / money.loc["1913", NOTES] - 1,
        "bank rate": millennium.loc["1912":"1917", ["Bank Rate", "Bank Rate (%, calendar year average)"]].to_dict(),
        "pound": millennium.loc["1912":"1916", POUND].to_dict(),
        "trade": trade.round(4).to_dict(),
        "surplus 1916 on 1914": trade.loc["1916", "balance"] / trade.loc["1914", "balance"],
        "exports 1916 on 1914": trade.loc["1916", "exports"] / trade.loc["1914", "exports"],
        "year end": year_end.round(2).to_dict(),
        "indexed": indexed.round(1).to_dict(),
        "London 1915 on 1913": year_end.loc["1915", "London"] / year_end.loc["1913", "London"] - 1,
        "New York 1915 on 1913": year_end.loc["1915", "New York"] / year_end.loc["1913", "New York"] - 1,
        "London 1918 on 1913": year_end.loc["1918", "London"] / year_end.loc["1913", "London"] - 1,
        "London first year above 1913": [y for y in year_end.loc["1914":].index if year_end.loc[y, "London"] > year_end.loc["1913", "London"]],
        "UK cpi 1915 on 1913": millennium.loc["1915", PRICES] / millennium.loc["1913", PRICES] - 1,
        "UK cpi 1918 on 1913": millennium.loc["1918", PRICES] / millennium.loc["1913", PRICES] - 1,
        "consols": britain[CONSOLS].round(4).to_dict(),
        "consols price change 1913-1915 and 1913-1917": (britain.loc["1913", CONSOLS] / britain.loc["1915", CONSOLS] - 1, britain.loc["1913", CONSOLS] / britain.loc["1917", CONSOLS] - 1),
        "debt": britain[DEBT].round(4).to_dict(),
        "2001 closes": {d: close[d] for d in ("2001-09-10", "2001-09-17", "2001-09-21", "2001-10-11", "2001-10-31", "2001-12-31")},
        "2001 first day": close["2001-09-17"] / close["2001-09-10"] - 1,
        "2001 five days": close["2001-09-21"] / close["2001-09-10"] - 1,
        "2001 low after reopening": (reopened.loc[:"2001-12-31"].idxmin(), reopened.loc[:"2001-12-31"].min()),
        "2001 back above 10 Sep": (back, close[back], len(close.loc["2001-09-17":back])),
        "2001 fall before: 31 Aug and high of the year to 10 Sep": (close["2001-08-31"], close["2001-09-10"] / close["2001-08-31"] - 1),
        "2001 end of year on 10 Sep": close["2001-12-31"] / close["2001-09-10"] - 1,
        "Dec 2025": (price["2025-12"], price["2025-12"] / price["1914-07"], real_multiple),
        "counts": (len(first), len(money), len(trade), len(earnings), len(indexed), len(with_gap)),
    }
    for name, value in facts.items():
        print(name, value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

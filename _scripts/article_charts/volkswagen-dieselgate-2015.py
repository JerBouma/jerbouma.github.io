"""The charts of /articles/volkswagen-dieselgate-2015.

Writes assets/data/article-charts/volkswagen-dieselgate-2015.json and nothing else. The daily
prices of Volkswagen's preference shares, BMW, the DAX, Mitsubishi Motors and the Nikkei 225, the
dividends of Volkswagen and the annual statements of Volkswagen and Mitsubishi Motors come
through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/volkswagen-dieselgate-2015.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "volkswagen-dieselgate-2015"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

XETRA = "Daily closing prices on Xetra (Deutsche Börse) via FinancialModelingPrep"
FILINGS = "Volkswagen annual reports via FinancialModelingPrep"
DIVIDENDS = "Volkswagen dividend payments via FinancialModelingPrep"
TOKYO = "Daily closing prices on the Tokyo Stock Exchange and Mitsubishi Motors annual reports via FinancialModelingPrep"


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


def statement(frame, start, end) -> pd.DataFrame:
    frame = frame.T.astype(float)
    frame.index = frame.index.astype(str)
    return frame.loc[start:end]


def daily(frame):
    frame = frame.copy()
    frame.index = frame.index.strftime("%Y-%m-%d")
    return frame


def charts() -> tuple[dict, dict]:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]

    # Volkswagen preference shares and BMW against the DAX, all in euros on Xetra
    toolkit = Toolkit(["VOW3.DE", "BMW.DE"], api_key=key, start_date="2010-01-01", end_date="2019-12-31", benchmark_ticker="^GDAXI", convert_currency=False, enforce_source="FinancialModelingPrep")
    history = toolkit.get_historical_data()
    prices = history["Close"].astype(float).rename(columns={"VOW3.DE": "vw", "BMW.DE": "bmw", "Benchmark": "index"})
    prices.index = pd.to_datetime(prices.index.astype(str))
    prices = prices.dropna()

    # all set to 100 on Friday 18 September 2015: the EPA published its notice after the close in Frankfurt
    base = pd.Timestamp("2015-09-18")
    rebased = prices / prices.loc[base] * 100
    rebased["relative"] = rebased["vw"] / rebased["index"] * 100

    # 1. the weeks after the notice, September to December 2015
    weeks = daily(rebased.loc["2015-09-01":"2015-12-31"])
    out["vw-days"] = {
        "type": "tabs",
        "title": "Share price of Volkswagen, BMW and the DAX after the EPA notice",
        "subtitle": "Daily closing prices in euros without dividends, 18 September 2015 = 100, 1 September to 30 December 2015, and the share price of Volkswagen divided by the index",
        "note": [
            "The lines are set to 100 on Friday 18 September 2015. The US Environmental Protection Agency published its notice of violation that day, in the US afternoon, after trading in Frankfurt had closed, so Monday 21 September was the first full trading day with the news.",
            "Volkswagen is its preference share (VOW3), the more traded of its two listed share classes and the one in the DAX. BMW is its ordinary share.",
            "The second tab divides the Volkswagen line by the DAX line. A falling line means Volkswagen did worse than the index, whatever the direction of the market.",
        ],
        "source": XETRA,
        "tabs": [
            tab("Share price", chart("line", "Volkswagen, BMW and the DAX", weeks, {"vw": "Volkswagen", "bmw": "BMW", "index": "DAX"}, "number", 1)),
            tab("Against the index", chart("line", "Volkswagen divided by the DAX", weeks, {"relative": "Volkswagen relative to the DAX"}, "number", 1)),
        ],
    }

    # 2. revenue, operating income and net income, 2010 to 2019
    income = statement(toolkit.get_income_statement().loc["VOW3.DE"], "2010", "2019")
    accounts = pd.DataFrame(
        {
            "revenue": income["Revenue"] / 1e9,
            "operating": income["Operating Income"] / 1e9,
            "net": income["Net Income"] / 1e9,
            "margin": income["Operating Income"] / income["Revenue"],
        }
    )
    out["vw-income"] = {
        "type": "tabs",
        "title": "Volkswagen's operating income, net income and revenue",
        "subtitle": "Per year, 2010 to 2019, in billions of euros",
        "note": [
            "Volkswagen's financial year is the calendar year. Operating income is the operating result in Volkswagen's own accounts, before its share of the profits of its Chinese joint ventures, interest and tax. Net income is the part attributable to shareholders.",
            "Volkswagen booked charges for the diesel issue of €16.2 billion in 2015, €6.4 billion in 2016 and €3.2 billion in both 2017 and 2018 in its operating result, its own figures in the annual reports of those years. Before all its special items, the operating result for 2015 was €12.8 billion.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Operating and net income", chart("bar", "Operating income and net income", accounts, {"operating": "Operating income", "net": "Net income"}, "number", 2)),
            tab("Revenue", chart("bar", "Revenue", accounts, {"revenue": "Revenue"}, "number", 2)),
        ],
    }

    # 3. dividend per preference share, by the year in which it was paid
    dividends = history["Dividends"]["VOW3.DE"].astype(float)
    dividends.index = pd.to_datetime(dividends.index.astype(str))
    paid = dividends[dividends > 0]
    per_year = paid.groupby(paid.index.year).sum().loc[2010:2019]
    per_year.index = per_year.index.astype(str)
    out["vw-dividend"] = {
        "type": "bar",
        "title": "Volkswagen's dividend per preference share",
        "subtitle": "In euros, by the year in which it was paid, 2010 to 2019",
        "note": [
            "Volkswagen pays one dividend a year, after its annual general meeting, for the financial year before. The €0.17 paid in June 2016 is the dividend for 2015, the year of the diesel charges, and the €4.86 paid in May 2015 the dividend for 2014.",
            "The ordinary shares were paid €0.06 less per share in each year.",
        ],
        "source": DIVIDENDS,
        "x": list(per_year.index),
        "series": [{"name": "Dividend per preference share", "data": values(per_year, 2)}],
        "format": "number",
    }

    # 4. the shares from 2014, weekly: to the end of 2019, and in the second tab to the end of 2025
    long_toolkit = Toolkit(["VOW3.DE", "BMW.DE"], api_key=key, start_date="2014-01-01", end_date="2025-12-31", benchmark_ticker="^GDAXI", convert_currency=False, enforce_source="FinancialModelingPrep")
    long_history = long_toolkit.get_historical_data()
    long_prices = long_history["Close"].astype(float).rename(columns={"VOW3.DE": "vw", "BMW.DE": "bmw", "Benchmark": "index"})
    long_prices.index = pd.to_datetime(long_prices.index.astype(str))
    long_prices = long_prices.dropna()
    long_rebased = long_prices / long_prices.loc[base] * 100

    def weekly_chart(frame, period):
        weekly = frame.groupby(frame.index.to_period("W-FRI")).tail(1)
        weekly.index = [str(d.date()) for d in weekly.index]
        names = {"vw": "Volkswagen", "bmw": "BMW", "index": "DAX"}
        return tab(period, chart("line", f"Volkswagen, BMW and the DAX, {period}", weekly, names, "number", 1))

    out["vw-years"] = {
        "type": "tabs",
        "title": "Share price of Volkswagen, BMW and the DAX",
        "subtitle": "Weekly closing prices in euros without dividends, 18 September 2015 = 100, January 2014 to 30 December 2019 and, in the second tab, to 30 December 2025",
        "note": [
            "Each point is the last close of a week. All three lines are set to 100 on 18 September 2015, the last close before the news of the EPA notice reached the market.",
            "The DAX is a total return index: it adds the dividends of its members back in, while the two company lines leave them out.",
            "The dividends left out of the Volkswagen line include €19.06 per preference share paid in December 2022, on top of the €7.56 paid in May of that year.",
        ],
        "source": XETRA,
        "tabs": [
            weekly_chart(rebased.loc["2014-01-02":"2019-12-31"], "2014 to 2019"),
            weekly_chart(long_rebased.loc["2014-01-02":"2025-12-31"], "2014 to 2025"),
        ],
    }

    # 5. then and now: Mitsubishi Motors after its fuel economy admission of 20 April 2016
    mitsubishi = Toolkit(["7211.T"], api_key=key, start_date="2012-01-01", end_date="2017-12-31", benchmark_ticker="^N225", convert_currency=False, enforce_source="FinancialModelingPrep")
    m_prices = mitsubishi.get_historical_data()["Close"].astype(float).rename(columns={"7211.T": "mmc", "Benchmark": "index"}).dropna()
    m_prices.index = pd.to_datetime(m_prices.index.astype(str))
    m_base = pd.Timestamp("2016-04-19")
    m_rebased = m_prices / m_prices.loc[m_base] * 100
    m_income = statement(mitsubishi.get_income_statement(), "2012", "2017")
    m_accounts = pd.DataFrame({"operating": m_income["Operating Income"] / 1e9, "net": m_income["Net Income"] / 1e9}).loc["2013":"2017"]
    # FinancialModelingPrep labels a year to 31 March by the year in which it starts
    m_accounts.index = [f"Year to March {int(year) + 1}" for year in m_accounts.index]
    out["vw-then-now"] = {
        "type": "tabs",
        "title": "Mitsubishi Motors after its fuel economy admission",
        "subtitle": "Daily closing prices in yen without dividends, 19 April 2016 = 100, 1 April 2016 to 31 March 2017; operating income and net income per financial year to 31 March, 2014 to 2017, in billions of yen",
        "note": [
            "Both lines are set to 100 on 19 April 2016, the last close before Mitsubishi Motors said on 20 April that it had manipulated the fuel economy tests of four minicar models.",
            "Mitsubishi Motors' financial year ends on 31 March, so the year to March 2017 covers the admission, the compensation of customers and Nissan's purchase of 34% of the shares in October 2016.",
        ],
        "source": TOKYO,
        "tabs": [
            tab("Share price", chart("line", "Mitsubishi Motors and the Nikkei 225", daily(m_rebased.loc["2016-04-01":"2017-03-31"]), {"mmc": "Mitsubishi Motors", "index": "Nikkei 225"}, "number", 1)),
            tab("Profit", chart("bar", "Operating income and net income", m_accounts, {"operating": "Operating income", "net": "Net income"}, "number", 2)),
        ],
    }

    # the numbers the text uses
    s = prices["vw"]
    r = rebased
    low = r["vw"].loc[base:"2016-12-31"].idxmin()
    back = r["vw"].loc[low:]
    above_index = (r["vw"] / r["index"]).loc[low:]
    m_low = m_rebased["mmc"].loc[m_base:"2017-03-31"].idxmin()
    summary = {
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "close": {d: round(s.loc[d], 2) for d in ["2015-09-18", "2015-09-21", "2015-09-22", "2015-12-30", "2019-12-30"]},
        "day1": round(s.loc["2015-09-21"] / s.loc[base] - 1, 4),
        "day2": round(s.loc["2015-09-22"] / s.loc["2015-09-21"] - 1, 4),
        "two_days": round(s.loc["2015-09-22"] / s.loc[base] - 1, 4),
        "two_days_all": (r.loc["2015-09-22"] - 100).round(1).to_dict(),
        "low": [str(low.date()), round(r.loc[low, "vw"], 1), round(r.loc[low, "bmw"], 1), round(r.loc[low, "index"], 1)],
        "end_2015": r.loc["2015-12-30"].round(1).to_dict(),
        "end_2016": r.loc["2016-12-30"].round(1).to_dict(),
        "end_2017": r.loc["2017-12-29"].round(1).to_dict(),
        "end_2019": r.loc["2019-12-30"].round(1).to_dict(),
        "back_100": str(back[back >= 100].index[0].date()) if (back >= 100).any() else None,
        "high_2018": [str(r["vw"].loc["2016":"2019"].idxmax().date()), round(r["vw"].loc["2016":"2019"].max(), 1)],
        "accounts": accounts.round(3).to_dict(),
        "dividends": per_year.to_dict(),
        "m_day1": round(m_prices["mmc"].loc["2016-04-20"] / m_prices["mmc"].loc[m_base] - 1, 4),
        "m_day2": round(m_prices["mmc"].loc["2016-04-21"] / m_prices["mmc"].loc["2016-04-20"] - 1, 4),
        "m_low": [str(m_low.date()), round(m_rebased.loc[m_low, "mmc"], 1), round(m_rebased.loc[m_low, "index"], 1)],
        "m_nissan_day": round(m_prices["mmc"].loc["2016-05-12"] / m_prices["mmc"].loc["2016-05-11"] - 1, 4),
        "m_end_mar_2017": m_rebased.loc["2017-03-31"].round(1).to_dict(),
        "m_accounts": m_accounts.round(1).to_dict(),
        "end_2025": long_rebased.loc["2025-12-30"].round(1).to_dict(),
        "last_above_100": str(long_rebased.index[long_rebased["vw"] >= 100][-1].date()),
        "income_2025": (long_toolkit.get_income_statement().loc["VOW3.DE"].loc[["Revenue", "Operating Income"], "2025"].astype(float) / 1e9).round(3).to_dict(),
    }
    return out, summary


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, indent=1, default=str))

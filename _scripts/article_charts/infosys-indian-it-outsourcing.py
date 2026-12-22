"""The charts of /articles/infosys-indian-it-outsourcing.

Writes assets/data/article-charts/infosys-indian-it-outsourcing.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/infosys-indian-it-outsourcing.py

Infosys (INFY) from its Nasdaq listing on 11 March 1999: revenue for the years to March 1999 to
2015 (and to 2025), its operating margin against Accenture's, and its share price in Mumbai
(INFY.NS) against the Sensex (^BSESN). EPAM Systems against the S&P 500 from its listing in
February 2012 to the end of 2022 is the Then and Now.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "infosys-indian-it-outsourcing"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via Yahoo Finance"
PRICES_FMP = "Daily prices via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def with_first(frame: pd.DataFrame, full: pd.DataFrame, day: str) -> pd.DataFrame:
    if day not in frame.index:
        frame = pd.concat([full.loc[[day]], frame]).sort_index()
    return frame


def snap(index, day):
    return next(d for d in index if d >= day)


def by_year_end(frame: pd.DataFrame) -> pd.DataFrame:
    """Infosys' years end on 31 March; the data labels them by the year they start in, so add one."""
    frame = frame.copy()
    frame.index = [str(int(str(i)) + 1) for i in frame.index]
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # yearly accounts of Infosys (years to 31 March) and Accenture (years to 31 August)
    s = Toolkit(["INFY", "ACN"], api_key=key, start_date="1997-01-01", end_date="2025-12-31", convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep")
    income = s.get_income_statement()
    inf = by_year_end(income.loc["INFY"].T.astype(float))
    acn = income.loc["ACN"].T.astype(float)
    acn.index = [str(i) for i in acn.index]
    facts["infy years"] = list(inf.index)

    # 1. Infosys revenue, years to March 1999 to 2015 and to 2025, in billions of dollars
    short = [str(y) for y in range(1999, 2016)]
    long = [str(y) for y in range(1999, 2026)]
    revenue = inf["Revenue"] / 1e9
    growth = inf["Revenue"].pct_change()
    marks = [{"x": "1999", "label": "Nasdaq listing"}, {"x": "2010", "label": "Financial crisis"}]
    out["inf-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Infosys",
        "subtitle": "Years to 31 March, billions of US dollars, log scale",
        "note": [
            "Infosys' financial year ends on 31 March, and each year is shown under the year it ends in: 2015 is the year to 31 March 2015. The figures are the US dollar accounts Infosys filed with the SEC.",
            "The scale is logarithmic, so equal distances are equal percentage changes. Revenue grew from 0.12 billion dollars in the year to March 1999 to 8.7 billion in the year to March 2015.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "1999 to 2015", "x": short, "series": [
                {"name": "Revenue", "data": values(revenue.loc[short], 3)},
            ], "format": "number", "log": True, "area": True, "markers": marks},
            {"type": "bar", "label": "Growth, 2000 to 2015", "x": short[1:], "series": [
                {"name": "Revenue growth", "data": values(growth.loc[short[1:]])},
            ], "format": "percent", "markers": [{"x": "2010", "label": "Financial crisis"}]},
            {"type": "line", "label": "1999 to 2025", "x": long, "series": [
                {"name": "Revenue", "data": values(revenue.loc[long], 3)},
            ], "format": "number", "log": True, "area": True, "markers": marks},
        ],
    }
    facts["revenue bn"] = revenue.loc[long].round(3).to_dict()
    facts["growth %"] = (growth.loc[long] * 100).round(1).to_dict()
    facts["revenue 2015/1999 x"] = round(float(revenue.loc["2015"] / revenue.loc["1999"]), 1)
    facts["revenue 2025/1999 x"] = round(float(revenue.loc["2025"] / revenue.loc["1999"]), 1)
    facts["cagr 1999-2015 %"] = round(float((revenue.loc["2015"] / revenue.loc["1999"]) ** (1 / 16) - 1) * 100, 1)
    facts["cagr 2004-2008 %"] = round(float((revenue.loc["2008"] / revenue.loc["2004"]) ** (1 / 4) - 1) * 100, 1)
    facts["cagr 2011-2015 %"] = round(float((revenue.loc["2015"] / revenue.loc["2011"]) ** (1 / 4) - 1) * 100, 1)
    facts["cagr 2015-2025 %"] = round(float((revenue.loc["2025"] / revenue.loc["2015"]) ** (1 / 10) - 1) * 100, 1)
    facts["net income bn"] = (inf["Net Income"].loc[long] / 1e9).round(2).to_dict()

    # 2. operating margin of Infosys and Accenture, 2000 to 2015 and 2000 to 2025
    m_short = [str(y) for y in range(2000, 2016)]
    m_long = [str(y) for y in range(2000, 2026)]
    op = pd.DataFrame({
        "Infosys": (inf["Operating Income"] / inf["Revenue"]).reindex(m_long),
        "Accenture": (acn["Operating Income"] / acn["Revenue"]).reindex(m_long),
    })
    op.loc[[y for y in m_long if y < "2002"], "Accenture"] = None
    m_marks = [{"x": "2010", "label": "Financial crisis"}]
    out["inf-margins"] = {
        "type": "tabs",
        "title": "Operating margins of Infosys and Accenture",
        "subtitle": "Operating profit as a share of revenue, yearly",
        "note": [
            "The operating margin is operating profit, before interest and tax, divided by revenue. Infosys' years end on 31 March and Accenture's on 31 August, and each is shown under the year it ends in.",
            "Accenture starts in its year to August 2002, its first full year as a listed company. Before its listing in July 2001 it was a partnership that paid its partners out of profit, so the earlier years are not comparable.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "2000 to 2015", "x": m_short, "series": [
                {"name": "Infosys", "data": values(op["Infosys"].loc[m_short])},
                {"name": "Accenture", "data": values(op["Accenture"].loc[m_short])},
            ], "format": "percent", "min": 0, "markers": m_marks},
            {"type": "line", "label": "2000 to 2025", "x": m_long, "series": [
                {"name": "Infosys", "data": values(op["Infosys"])},
                {"name": "Accenture", "data": values(op["Accenture"])},
            ], "format": "percent", "min": 0, "markers": m_marks},
        ],
    }
    facts["op margin %"] = (op * 100).round(1).to_dict()
    facts["acn revenue bn"] = (acn["Revenue"].reindex(m_long) / 1e9).round(1).to_dict()
    facts["infy gross margin %"] = (inf["Gross Profit"] / inf["Revenue"] * 100).loc[long].round(1).to_dict()

    # 3. Infosys in Mumbai against the Sensex, 11 March 1999 = 100
    p = Toolkit(["INFY.NS"], api_key=key, start_date="1999-01-01", end_date="2025-12-31", benchmark_ticker="^BSESN", progress_bar=False, enforce_source="YahooFinance")
    h = p.get_historical_data()
    close = h["Close"][["INFY.NS", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    close = close.loc["1999-03-11":].dropna()
    rebased = close / close.iloc[0] * 100
    rebased.columns = ["Infosys", "Sensex"]
    daily = close["INFY.NS"].pct_change()
    facts["largest daily moves INFY.NS %"] = (daily.abs().nlargest(5) * 100).round(1).to_dict()
    short_p = with_first(weekly(rebased.loc[:"2015-12-31"]), rebased, "1999-03-11")
    long_p = with_first(weekly(rebased), rebased, "1999-03-11")
    p_marks = [
        {"x": snap(short_p.index, "2000-03-06"), "label": "Dot-com peak"},
        {"x": snap(short_p.index, "2008-09-15"), "label": "Lehman"},
    ]
    out["inf-price"] = {
        "type": "tabs",
        "title": "Share price of Infosys against the Sensex",
        "subtitle": "Weekly closes in Mumbai, 11 March 1999 = 100, log scale",
        "note": [
            "Both lines are set to 100 at their closes on 11 March 1999, the day Infosys listed on Nasdaq, and are in Indian rupees. The share is the one traded in Mumbai (INFY.NS); the Sensex is the main index of the Bombay Stock Exchange. Prices are adjusted for splits and bonus shares, and leave out cash dividends.",
            "The scale is logarithmic, so equal distances are equal percentage changes. The chart shows the last close of each week.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "1999 to 2015", "x": list(short_p.index), "series": [
                {"name": "Infosys", "data": values(short_p["Infosys"], 1)},
                {"name": "Sensex", "data": values(short_p["Sensex"], 1)},
            ], "format": "number", "log": True, "markers": p_marks},
            {"type": "line", "label": "1999 to 2025", "x": list(long_p.index), "series": [
                {"name": "Infosys", "data": values(long_p["Infosys"], 1)},
                {"name": "Sensex", "data": values(long_p["Sensex"], 1)},
            ], "format": "number", "log": True, "markers": p_marks},
        ],
    }
    for d in ["1999-03-11", "1999-12-31", "2000-03-07", "2001-10-03", "2003-04-30", "2007-12-31", "2008-12-31", "2011-12-30", "2014-12-31", "2015-12-31", "2025-12-31"]:
        i = rebased.loc[:d].index[-1]
        facts[f"price {d}"] = [i, rebased.loc[i].round(1).to_dict(), close.loc[i].round(2).to_dict()]
    pre = rebased.loc[:"2003-12-31"]
    facts["infy peak to 2003"] = [pre["Infosys"].idxmax(), round(float(pre["Infosys"].max()), 1)]
    after = pre.loc[pre["Infosys"].idxmax():]
    facts["infy low after peak"] = [after["Infosys"].idxmin(), round(float(after["Infosys"].min()), 1), round(float(after["Infosys"].min() / pre["Infosys"].max() - 1) * 100, 1)]
    facts["sensex peak to 2003"] = [pre["Sensex"].idxmax(), round(float(pre["Sensex"].max()), 1)]
    back = rebased.loc[after["Infosys"].idxmin():]
    regained = back[back["Infosys"] >= pre["Infosys"].max()]
    facts["infy back above 2000 peak"] = regained.index[0] if len(regained) else None
    adj = h["Adj Close"]["INFY.NS"].astype(float)
    adj.index = adj.index.astype(str)
    adj = adj.loc["1999-03-11":].dropna()
    facts["infy total return x to 2015"] = round(float(adj.loc[:"2015-12-31"].iloc[-1] / adj.iloc[0]), 1)

    # 4. Then and Now: EPAM Systems against the S&P 500, 8 February 2012 = 100, to 30 December 2022
    e = Toolkit(["EPAM"], api_key=key, start_date="2012-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", progress_bar=False, enforce_source="FinancialModelingPrep")
    eh = e.get_historical_data()
    ec = eh["Close"][["EPAM", "Benchmark"]].astype(float)
    ec.index = ec.index.astype(str)
    ec = ec.loc["2012-02-08":].dropna()
    er = ec / ec.iloc[0] * 100
    er.columns = ["EPAM", "S&P 500"]
    tn = with_first(weekly(er.loc[:"2022-12-30"]), er, "2012-02-08")
    out["inf-then-now"] = {
        "type": "line",
        "title": "Share price of EPAM Systems against the S&P 500",
        "subtitle": "Weekly closes, 8 February 2012 = 100, log scale, 2012 to 2022",
        "note": [
            "Both lines are set to 100 at their closes on 8 February 2012, EPAM's first day of trading on the New York Stock Exchange, and are in US dollars. Prices are adjusted for splits and leave out dividends.",
            "The scale is logarithmic, so equal distances are equal percentage changes. The chart shows the last close of each week.",
        ],
        "source": PRICES_FMP,
        "x": list(tn.index),
        "series": [
            {"name": "EPAM", "data": values(tn["EPAM"], 1)},
            {"name": "S&P 500", "data": values(tn["S&P 500"], 1)},
        ],
        "format": "number",
        "log": True,
        "markers": [{"x": snap(tn.index, "2022-02-24"), "label": "Invasion of Ukraine"}],
    }
    for d in ["2012-02-08", "2021-11-08", "2021-12-31", "2022-02-23", "2022-03-07", "2022-12-30", "2025-12-31"]:
        i = er.loc[:d].index[-1]
        facts[f"epam {d}"] = [i, er.loc[i].round(1).to_dict(), ec.loc[i].round(2).to_dict()]
    ei = e.get_income_statement().T.astype(float)
    ei.index = [str(i) for i in ei.index]
    facts["epam revenue bn"] = (ei["Revenue"].loc["2012":"2025"] / 1e9).round(2).to_dict()
    facts["epam op margin %"] = (ei["Operating Income"] / ei["Revenue"] * 100).loc["2012":"2025"].round(1).to_dict()
    facts["epam cagr 2012-2021 %"] = round(float((ei.loc["2021", "Revenue"] / ei.loc["2012", "Revenue"]) ** (1 / 9) - 1) * 100, 1)
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

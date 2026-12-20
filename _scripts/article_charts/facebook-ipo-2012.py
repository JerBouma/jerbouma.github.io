"""The charts of /articles/facebook-ipo-2012.

Writes assets/data/article-charts/facebook-ipo-2012.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/facebook-ipo-2012.py

Daily prices come from Yahoo Finance through the Toolkit, yearly and quarterly statements from
FinancialModelingPrep. Facebook's (Meta's) fiscal year is the calendar year, and so is Uber's.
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

SLUG = "facebook-ipo-2012"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
SOURCE = "Company filings via FinancialModelingPrep"
IPO_PRICE = 38.0
UBER_IPO_PRICE = 45.0


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def prices(ticker, key, start, end, benchmark="^GSPC") -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance")
    history = toolkit.get_historical_data()
    frame = pd.concat({"close": history["Close"][ticker], "bench": history["Close"]["Benchmark"]}, axis=1).astype(float)
    frame.index = frame.index.astype(str)
    return frame.loc[start:end]


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. yearly revenue growth, 2010 to 2015
    toolkit = Toolkit(["META"], api_key=key, start_date="2009-01-01", end_date=END, convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    yearly = pd.DataFrame({"revenue": income["Revenue"], "operating": income["Operating Income"], "net": income["Net Income"]})
    yearly["growth"] = yearly["revenue"].pct_change()
    growth = yearly.loc["2010":"2015"]
    out["fip-growth"] = {
        "title": "Revenue growth of Facebook",
        "subtitle": "Change in revenue from the year before, 2010 to 2015",
        "note": [
            "Facebook's year is the calendar year. Revenue was $3.7 billion in 2011, $5.1 billion in 2012 and $7.9 billion in 2013.",
        ],
        "source": SOURCE,
        **chart("bar", "Revenue growth of Facebook", growth, {"growth": "Revenue growth"}, "percent", 4, markers=[{"x": "2012", "label": "Listing"}]),
    }
    facts["yearly bn"] = (yearly[["revenue", "operating", "net"]].loc["2009":"2025"] / 1e9).round(3).to_dict()
    facts["growth %"] = (yearly["growth"].loc["2010":"2016"] * 100).round(1).to_dict()

    # 2. share price against the S&P 500 from the listing, IPO price = 100
    daily = prices("META", key, "2012-05-17", END)
    bench_base = daily.loc["2012-05-17", "bench"]
    daily = daily.dropna()
    rebased = pd.DataFrame({"close": daily["close"] / IPO_PRICE * 100, "bench": daily["bench"] / bench_base * 100})
    low = daily.loc[:"2013-12-31", "close"].idxmin()
    after_low = daily.loc[low:]
    back = after_low.index[after_low["close"] > IPO_PRICE][0]
    marks = [
        {"x": "2012-05-18", "label": "Listing"},
        {"x": "2012-08-16", "label": "Lock-up ends"},
        {"x": low, "label": "Low"},
        {"x": "2013-07-25", "label": "Mobile results"},
    ]
    names = {"close": "Facebook", "bench": "S&P 500"}
    out["fip-price"] = {
        "type": "line",
        "title": "Share price of Facebook and the S&P 500",
        "subtitle": "Daily closing price, 18 May 2012 to 31 December 2013; IPO price of $38 = 100, S&P 500 on 17 May 2012 = 100",
        "note": [
            "Facebook started trading on 18 May 2012 at an offer price of $38; the S&P 500 is set to 100 on the day before. Both lines are prices without dividends.",
            "The first lock-up, which kept early shareholders from selling, ended on 16 August 2012. The low close was $17.73 on 4 September 2012.",
        ],
        "source": "Daily prices via Yahoo Finance",
        **chart("line", "Share price of Facebook and the S&P 500", rebased.loc[:"2013-12-31"], names, "number", 1, markers=marks),
    }
    returns = daily["close"].pct_change()

    def at(day):
        return daily.loc[:day].iloc[-1]

    facts["price"] = {
        "first days": daily.loc[:"2012-05-25"].round(2).to_dict(),
        "low": {"day": low, "close": daily.loc[low, "close"], "vs IPO %": round((daily.loc[low, "close"] / IPO_PRICE - 1) * 100, 1)},
        "bench at low vs 17 May": round(daily.loc[low, "bench"] / bench_base * 100, 1),
        "first close above IPO after low": back,
        "day moves %": {d: round(returns.loc[d] * 100, 1) for d in ["2012-05-21", "2012-05-22", "2012-07-27", "2012-08-16", "2012-10-24", "2012-11-14", "2013-07-25"]},
        "end 2012": at("2012-12-31").round(2).to_dict(),
        "end 2013": at("2013-12-31").round(2).to_dict(),
        "end 2014": at("2014-12-31").round(2).to_dict(),
        "end 2025": daily.iloc[-1].round(2).to_dict(),
        "x end vs IPO": round(daily.iloc[-1]["close"] / IPO_PRICE, 1),
        "bench x end vs 17 May 2012": round(daily.iloc[-1]["bench"] / bench_base, 2),
        "record": {"day": daily["close"].idxmax(), "close": daily["close"].max()},
    }

    # 3. quarterly revenue and operating income, 2011 to 2014
    quarterly = Toolkit(["META"], api_key=key, start_date="2010-01-01", end_date="2015-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")
    q_income = quarterly.get_income_statement().T.astype(float)
    q_income.index = q_income.index.astype(str)
    quarters = (pd.DataFrame({"revenue": q_income["Revenue"], "operating": q_income["Operating Income"], "net": q_income["Net Income"]}) / 1e9).loc["2011Q1":"2014Q4"]
    out["fip-quarters"] = {
        "title": "Revenue and operating income of Facebook",
        "subtitle": "Billions of dollars per quarter, 2011 to 2014",
        "note": [
            "The operating loss in the second quarter of 2012 comes from the listing: Facebook booked the cost of the restricted shares it had promised its staff, which vested with the listing, in that quarter. Without that charge the quarter was profitable.",
            "Facebook stopped giving the mobile share of its advertising revenue in its results from 2015; the shares named in the text are from its results releases.",
        ],
        "source": SOURCE,
        **chart("bar", "Revenue and operating income of Facebook", quarters, {"revenue": "Revenue", "operating": "Operating income"}, "number", 3, markers=[{"x": "2012Q2", "label": "Listing"}, {"x": "2013Q2", "label": "Mobile results"}]),
    }
    facts["quarters bn"] = quarters.round(3).to_dict()
    q_all = (pd.DataFrame({"revenue": q_income["Revenue"]}) / 1e9)
    facts["quarter yoy %"] = (q_all["revenue"].pct_change(4) * 100).round(1).loc["2011Q1":"2014Q4"].to_dict()

    # 4. the long view: share price against the S&P 500 from the listing to 2025, log axis
    long_marks = [{"x": "2012-05-18", "label": "Listing"}, {"x": back, "label": "Back above $38"}]
    out["fip-long"] = {
        "type": "line",
        "title": "Share price of Facebook (Meta) and the S&P 500",
        "subtitle": "Daily closing price, 18 May 2012 to 31 December 2025; IPO price of $38 = 100, S&P 500 on 17 May 2012 = 100, log scale",
        "note": [
            "A log scale shows the same percentage move as the same distance, so the early years stay readable next to the later ones. Both lines are prices without dividends; Meta paid its first dividend in March 2024.",
            "Facebook was renamed Meta Platforms in October 2021 and kept the same shares.",
        ],
        "source": "Daily prices via Yahoo Finance",
        **chart("line", "Share price of Facebook (Meta) and the S&P 500", rebased, names, "number", 1, markers=long_marks, log=True),
    }

    # 5. Then and Now: Uber, share price against the S&P 500 from its listing, and operating income
    u_daily = prices("UBER", key, "2019-05-09", END)
    u_bench = u_daily.loc["2019-05-09", "bench"]
    u_daily = u_daily.dropna()
    u_rebased = pd.DataFrame({"close": u_daily["close"] / UBER_IPO_PRICE * 100, "bench": u_daily["bench"] / u_bench * 100})
    u_toolkit = Toolkit(["UBER"], api_key=key, start_date="2017-01-01", end_date=END, convert_currency=False, enforce_source="FinancialModelingPrep")
    u_income = u_toolkit.get_income_statement().T.astype(float)
    u_income.index = u_income.index.astype(str)
    u_years = (pd.DataFrame({"revenue": u_income["Revenue"], "operating": u_income["Operating Income"], "net": u_income["Net Income"]}) / 1e9).loc["2018":"2025"]
    below = u_daily.loc[:"2023-12-31", "close"] < UBER_IPO_PRICE
    last_below = below[below].index[-1]
    out["fip-uber"] = {
        "type": "tabs",
        "title": "Share price and operating income of Uber",
        "subtitle": "Daily closing price against the S&P 500, IPO price of $45 = 100 and S&P 500 on 9 May 2019 = 100; operating income in billions of dollars per year",
        "note": [
            "Uber started trading on 10 May 2019 at an offer price of $45; the S&P 500 is set to 100 on the day before. Prices are without dividends.",
            "Operating income is revenue minus the costs of running the business, before interest, tax and gains or losses on Uber's stakes in other companies, which move its net income a lot.",
        ],
        "source": "Daily prices via Yahoo Finance; company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "10 May 2019 to 31 December 2025", u_rebased, {"close": "Uber", "bench": "S&P 500"}, "number", 1, markers=[{"x": "2019-05-10", "label": "Listing"}, {"x": "2024-02-07", "label": "First yearly profit"}]), "label": "Share price"},
            {**chart("bar", "Operating income, 2018 to 2025", u_years, {"operating": "Operating income"}, "number", 3), "label": "Operating income"},
        ],
    }
    facts["uber"] = {
        "first days": u_daily.loc[:"2019-05-15"].round(2).to_dict(),
        "low": {"day": u_daily["close"].idxmin(), "close": u_daily["close"].min()},
        "share of days below IPO to 2023 %": round(below.mean() * 100, 1),
        "last close below IPO up to 2023": last_below,
        "end 2023": u_daily.loc[:"2023-12-31"].iloc[-1].round(2).to_dict(),
        "end 2025": u_daily.iloc[-1].round(2).to_dict(),
        "x end vs IPO": round(u_daily.iloc[-1]["close"] / UBER_IPO_PRICE, 2),
        "bench x end": round(u_daily.iloc[-1]["bench"] / u_bench, 2),
        "years bn": u_years.round(3).to_dict(),
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

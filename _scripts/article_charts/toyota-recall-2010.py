"""The charts of /articles/toyota-recall-2010.

Writes assets/data/article-charts/toyota-recall-2010.json and nothing else. Prices and statements come
through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY). What Toyota set aside and paid for recalls is from the notes in its annual
reports on Form 20-F, as the statements of data providers don't show it.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/toyota-recall-2010.py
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

SLUG = "toyota-recall-2010"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
START, END = "2010-01-21", "2025-12-31"  # the last close in Tokyo before the pedal recall was announced
GM_START = "2014-02-12"  # the last close before GM's first ignition switch recall

# Recalls and other safety measures, billions of yen, years to 31 March, annual reports for fiscal 2011 and 2014
YEARS = ["2009", "2010", "2011", "2012", "2013", "2014"]
SET_ASIDE = [159.899, 256.981, 356.749, 237.907, 270.883, 315.574]
PAID = [69.812, 89.796, 263.096, 159.344, 180.925, 207.652]
# the bill of the four recalls: repairs (fiscal 2010 and 2011), settlement with owners (2013), payment to the US (2014)
BILL = {"Repairs": 89.0 + 13.1, "Owners": 90.0, "US penalty": 125.0}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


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


def statement(frame) -> pd.DataFrame:
    frame = frame.T.astype(float)
    frame.index = frame.index.astype(str)
    return frame


def last_of(frame, period) -> pd.DataFrame:
    """The first row and the last close of each week or month after it."""
    rest = frame.iloc[1:]
    return pd.concat([frame.iloc[:1], rest.groupby(pd.to_datetime(rest.index).to_period(period)).tail(1)])


def closes(tickers, benchmark, blocks, common) -> pd.DataFrame:
    """Daily closes of the tickers and the index, fetched in blocks of years."""
    parts = []
    for first, last in blocks:
        toolkit = Toolkit(tickers, start_date=first, end_date=last, benchmark_ticker=benchmark, **common)
        parts.append(toolkit.get_historical_data()["Close"].astype(float).rename(columns={"Benchmark": "INDEX"}))
    frame = pd.concat(parts)
    frame.index = frame.index.astype(str)
    return frame[[*tickers, "INDEX"]].dropna()


def charts() -> tuple[dict, dict]:
    out = {}
    common = {"api_key": os.environ["FINANCIAL_MODELING_PREP_KEY"], "convert_currency": False, "enforce_source": "FinancialModelingPrep"}

    # 1. the share price in the months of the recall
    tokyo = closes(["7203.T", "7267.T"], "^N225", [("2009-06-01", "2014-12-31"), ("2015-01-01", END)], common)
    rebased = tokyo / tokyo.loc[START] * 100
    names = {"7203.T": "Toyota", "7267.T": "Honda", "INDEX": "Nikkei 225"}
    out["toy-days"] = {
        **chart("line", "Share prices of Toyota and Honda", rebased.loc["2009-12-01":"2010-12-30"], names, "number", 1),
        "subtitle": "Daily closing prices in Tokyo, 21 January 2010 = 100, December 2009 to December 2010",
        "note": [
            "The pedal recall was announced in the United States on 21 January 2010, after trading in Tokyo had closed.",
            "Prices are in yen and leave out dividends. Honda earns much of its money in the United States as well and is just as sensitive to the yen, so the gap between the two says more about the recall than Toyota's own line does.",
            "From 21 January to 4 February 2010 the fall took about ¥2.9 trillion off the value of Toyota, at the average number of shares of that year.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
    }

    # 2. net income per quarter
    quarterly = Toolkit(["7203.T"], start_date="2008-01-01", end_date="2012-12-31", quarterly=True, **common)
    quarters = statement(quarterly.get_income_statement())[["Net Income", "Revenue"]].loc["2008Q1":"2011Q4"] / 1e9
    quarters.index = [f"{q[4:]} {q[:4]}" for q in quarters.index]
    yearly = Toolkit(["7203.T"], start_date="2005-01-01", end_date="2026-03-31", **common)
    income = statement(yearly.get_income_statement())
    years = income[["Net Income", "Revenue"]] / 1e9
    years.index = [str(int(y) + 1) for y in years.index]  # the year in which the fiscal year ends
    out["toy-profit"] = {
        "type": "tabs",
        "title": "Toyota's net income",
        "subtitle": "Billions of yen, per calendar quarter from 2008 to 2011 and per year to 31 March from 2006 to 2026",
        "note": [
            "Toyota's fiscal year ends on 31 March. The recall and the stop in sales fall in Q1 2010, the last quarter of the year to March 2010.",
            "That year also has ¥105.7 billion of costs from a new way of booking recalls: Toyota began to set money aside for future recalls when it sells a car, and no longer when a recall is decided.",
            "Figures up to the year to March 2020 follow US accounting rules, later ones international rules (IFRS).",
        ],
        "source": "Company filings via FinancialModelingPrep, data to the year to March 2026",
        "tabs": [
            tab("Per quarter", chart("bar", "Net income", quarters, {"Net Income": "Net income"}, "number", 1)),
            tab("Per year", chart("bar", "Net income", years.loc["2006":"2026"], {"Net Income": "Net income"}, "number", 1)),
        ],
    }

    # 3. what Toyota set aside and paid for recalls
    recalls = pd.DataFrame({"aside": SET_ASIDE, "paid": PAID}, index=YEARS)
    bill = pd.DataFrame({"cost": BILL})
    out["toy-bill"] = {
        "type": "tabs",
        "title": "Toyota's costs of the recalls",
        "subtitle": "Billions of yen; the bill of the recalls of 2009 and 2010, and all recalls per year to 31 March, 2009 to 2014",
        "note": [
            "Repairs are the estimated costs of the four recalls that Toyota booked, ¥89.0 billion in the year to March 2010 and ¥13.1 billion in the year after it, for parts, labour and replacement cars. The other two are its charge for the settlement with owners of $1.1 billion (year to March 2013) and the payment of $1.2 billion to the US government (year to March 2014), both as given in its annual reports.",
            "The bill leaves out lost sales, discounts, civil fines of $48.8 million and lawsuits over injuries, for which Toyota gives no total.",
            "The second tab has all recalls and other safety measures worldwide. ¥105.7 billion of the amount set aside in the year to March 2010 comes from the new way of booking them.",
        ],
        "source": "Toyota Motor Corporation, annual reports on Form 20-F for the years to March 2011, 2013 and 2014",
        "tabs": [
            tab("The bill", chart("bar", "Costs of the recalls", bill, {"cost": "Cost"}, "number", 1)),
            tab("All recalls", chart("bar", "All recalls", recalls, {"aside": "Set aside", "paid": "Paid"}, "number", 1)),
        ],
    }

    # 4. the yen
    rates = Toolkit(["USDJPY=X"], start_date="2005-01-01", end_date=END, api_key=common["api_key"]).get_historical_data(period="monthly")["Close"]
    yen = pd.DataFrame({"yen": rates["USDJPY=X"].astype(float)})
    yen.index = yen.index.astype(str).str[:7]
    out["toy-yen"] = {
        "type": "tabs",
        "title": "Yen per US dollar",
        "subtitle": "Last rate of each month, January 2007 to December 2013 and to December 2025",
        "note": ["A lower line is a stronger yen: a car sold for the same number of dollars then brings in fewer yen."],
        "source": "Currency rates via Yahoo Finance, data to December 2025",
        "tabs": [
            tab("2007 to 2013", chart("line", "Yen per dollar", yen.loc["2007-01":"2013-12"], {"yen": "Yen per dollar"}, "number", 1)),
            tab("2007 to 2025", chart("line", "Yen per dollar", yen.loc["2007-01":"2025-12"], {"yen": "Yen per dollar"}, "number", 1)),
        ],
    }

    # 5. the share price in the years after it
    after = rebased.loc[START:]
    out["toy-price"] = {
        "type": "tabs",
        "title": "Share prices of Toyota and Honda over the longer run",
        "subtitle": "Closing prices in Tokyo, 21 January 2010 = 100, to December 2013 and to December 2025",
        "note": ["Each point is the last close of a week, or of a month in the second tab. Prices leave out dividends, so shareholders earned more than the lines show."],
        "source": "Daily prices via FinancialModelingPrep, data to 30 December 2025",
        "tabs": [
            tab("2010 to 2013", chart("line", "Share prices", last_of(after.loc[:"2013-12-30"], "W-FRI"), names, "number", 1)),
            tab("2010 to 2025", chart("line", "Share prices", last_of(after, "M"), names, "number", 1)),
        ],
    }

    # 6. then and now: General Motors
    motors = closes(["GM"], "^GSPC", [("2014-01-01", "2019-12-31"), ("2020-01-01", END)], common).loc[GM_START:]
    cars = motors / motors.loc[GM_START] * 100
    lines = {"GM": "General Motors", "INDEX": "S&P 500"}
    detroit = statement(Toolkit(["GM"], start_date="2012-01-01", end_date=END, **common).get_income_statement())
    earnings = detroit[["EPS Diluted"]].loc["2012":"2016"]
    out["toy-then-now"] = {
        "type": "tabs",
        "title": "General Motors' share price and earnings per share",
        "subtitle": "Closing prices, 12 February 2014 = 100, to December 2015 and to December 2025; diluted earnings per share in dollars, 2012 to 2016",
        "note": [
            "GM announced the first ignition switch recall on 13 February 2014. Each point is the last close of a week, or of a month in the long tab, without dividends.",
            "Earnings per share of 2015 include a large tax benefit, because GM expected to be able to use old tax losses in Europe.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep, data to 31 December 2025",
        "tabs": [
            tab("Price to 2015", chart("line", "Share price and index", last_of(cars.loc[:"2015-12-31"], "W-FRI"), lines, "number", 1)),
            tab("Earnings per share", chart("bar", "Earnings per share", earnings, {"EPS Diluted": "Earnings per share"}, "ratio", 2)),
            tab("Price to 2025", chart("line", "Share price and index", last_of(cars, "M"), lines, "number", 1)),
        ],
    }

    toyota = tokyo["7203.T"]
    later = toyota.loc["2010-01-22":]
    shares = income.loc["2009", "Weighted Average Shares"]
    summary = {
        "rebased": rebased.loc[["2010-02-04", "2010-03-31", "2010-12-30", "2011-03-10", "2011-12-30", "2012-12-28", "2013-12-30", "2025-12-30"]].round(1).to_dict("index"),
        "prices": toyota.loc[[START, "2010-02-04", "2010-12-30", "2025-12-30"]].to_dict(),
        "back above": {"first": later[later >= toyota[START]].index[0], "low": (later.loc[:"2012-12-31"].idxmin(), later.loc[:"2012-12-31"].min())},
        "market value lost, trillions of yen": {"21 January to 4 February": (toyota[START] - toyota["2010-02-04"]) * shares / 1e12, "shares, billions": shares / 1e9},
        "quarters": quarters.round(1).to_dict("index"),
        "years": years.round(1).to_dict("index"),
        "bill": {"legal": BILL["Owners"] + BILL["US penalty"], "all": sum(BILL.values())},
        "yen": yen["yen"].loc[["2007-06", "2008-08", "2009-03", "2010-01", "2011-10", "2012-01", "2012-12", "2013-12", "2025-12"]].round(1).to_dict() | {"low": (yen["yen"].idxmin(), yen["yen"].min())},
        "gm": cars.loc[["2014-10-15", "2014-12-31", "2015-09-17", "2015-12-31", "2025-12-31"]].round(1).to_dict("index"),
        "gm low": {"date": motors["GM"].loc[:"2014-12-31"].idxmin()},
        "gm eps": earnings["EPS Diluted"].to_dict(),
        "points": {k: [len(t["x"]) for t in v.get("tabs", [v])] for k, v in out.items()},
    }
    return out, summary


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":"), ensure_ascii=False) + "\n")
    for key, value in numbers.items():
        print(key)
        for row in value.items():
            print("  ", row)

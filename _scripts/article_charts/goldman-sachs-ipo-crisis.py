"""The charts of /articles/goldman-sachs-ipo-crisis.

Writes assets/data/article-charts/goldman-sachs-ipo-crisis.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/goldman-sachs-ipo-crisis.py

Goldman's fiscal year ended on the last Friday of November up to 2008 (the "2008" year runs to
28 November 2008); from 2009 it is the calendar year, and the one-month transition period of
December 2008 is in none of the yearly figures. Net income is the FinancialModelingPrep field
"Net Income", which for Goldman is net earnings applicable to common shareholders (after the
preferred dividends). Return on equity is the Toolkit's net income over average total equity,
preferred shares included. Daily prices come from Yahoo Finance and are not adjusted for
dividends.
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

SLUG = "goldman-sachs-ipo-crisis"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via Yahoo Finance"
IPO_PRICE = 53.0  # offering price of 3 May 1999, Goldman's 1999 annual report


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, **kwargs)


def prices(tickers, key, start, end, benchmark) -> pd.DataFrame:
    tk = toolkit(tickers, key, start, end, benchmark_ticker=benchmark, enforce_source="YahooFinance")
    close = tk.get_historical_data()["Close"][tickers + ["Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    return close.loc[start:end]


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def snap(index, day):
    """The first date of an axis on or after an event, so a marker sits on a value of the axis."""
    return next(d for d in index if d >= day)


def own(frame, ticker):
    frame = frame.loc[ticker] if ticker in frame.index.get_level_values(0) else frame
    frame = frame.T.astype(float)
    frame.index = frame.index.astype(str)
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # statements, fiscal years 1999 to 2025
    tk = toolkit(["GS"], key, "1998-01-01", "2025-12-31", enforce_source="FinancialModelingPrep")
    inc = own(tk.get_income_statement(), "GS")
    bal = own(tk.get_balance_sheet_statement(), "GS")
    roe = tk.ratios.get_return_on_equity()
    roe = (roe.loc["GS"] if isinstance(roe, pd.DataFrame) and "GS" in roe.index else roe.squeeze()).astype(float)
    roe.index = roe.index.astype(str)
    years = [str(y) for y in range(1999, 2026)]

    # 1. total assets, 1999 to 2007
    boom = [str(y) for y in range(1999, 2008)]
    assets = bal.loc[boom, "Total Assets"] / 1e9
    out["gsi-assets"] = {
        "type": "bar",
        "title": "Total assets of Goldman Sachs",
        "subtitle": "Billions of dollars, fiscal years 1999 to 2007",
        "note": [
            "Goldman's fiscal year ended on the last Friday of November, so 2007 is the year to 30 November 2007. Total assets are everything on the balance sheet: securities held for trading, loans to clients against collateral and cash.",
        ],
        "source": SOURCE,
        "x": boom,
        "series": [{"name": "Total assets", "data": values(assets, 1)}],
        "format": "number",
        "markers": [{"x": "1999", "label": "Listing"}],
    }
    facts["total assets bn"] = (bal.loc[years, "Total Assets"] / 1e9).round(1).to_dict()
    facts["total equity bn"] = (bal.loc[years, "Total Equity"] / 1e9).round(1).to_dict()

    # 2. Goldman against the S&P 500, offering price of $53 and the S&P 500 close of 3 May 1999 = 100
    close = prices(["GS"], key, "1999-05-03", "2025-12-31", "^GSPC")
    spx_base = close.loc["1999-05-03", "Benchmark"]
    close = close.dropna()
    rebased = pd.DataFrame({"GS": close["GS"] / IPO_PRICE * 100, "Benchmark": close["Benchmark"] / spx_base * 100})
    short = rebased.loc[:"2009-12-31"]
    long = weekly(rebased)

    def lines(frame):
        return [
            {"name": "Goldman Sachs", "data": values(frame["GS"], 1)},
            {"name": "S&P 500", "data": values(frame["Benchmark"], 1)},
        ]

    lehman = {"x": "2008-09-15", "label": "Lehman"}
    low = close.loc["2008-01-01":"2009-12-31", "GS"]
    out["gsi-price"] = {
        "type": "tabs",
        "title": "Share price of Goldman Sachs against the S&P 500",
        "subtitle": "Offering price of May 1999 = 100",
        "note": [
            "Goldman is set to 100 at its offering price of $53 a share on 3 May 1999, so a value under 100 means the shares were worth less than the price at which the partners sold them. The S&P 500 is set to 100 at its close of the same day. The first tab shows daily closes, the second the last close of each week. Neither line includes dividends.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "1999 to 2009", "x": list(short.index), "series": lines(short), "format": "number",
             "markers": [{"x": "2007-10-31", "label": "Record"}, lehman, {"x": low.idxmin(), "label": "$52"}]},
            {"type": "line", "label": "1999 to 2025", "x": list(long.index), "series": lines(long), "format": "number",
             "markers": [{"x": snap(list(long.index), "2008-09-15"), "label": "Lehman"}]},
        ],
    }
    gs = close["GS"]
    facts["gs close"] = {d: round(float(gs.loc[d]), 2) for d in
                         ["1999-05-04", "2007-10-31", "2008-09-12", "2008-09-15", "2008-09-17", "2008-09-19", "2008-09-23", "2008-09-24", "2009-12-31", "2025-12-31"]}
    facts["record before 2009"] = [gs.loc[:"2008-12-31"].idxmax(), round(float(gs.loc[:"2008-12-31"].max()), 2)]
    facts["2008 low"] = [low.idxmin(), round(float(low.min()), 2), round(float(low.min() / gs.loc["2007-10-31"] - 1) * 100, 1)]
    facts["rebased"] = {d: rebased.loc[d].round(1).to_dict() for d in ["1999-05-04", "2007-10-31", low.idxmin(), "2009-12-31", "2025-12-31"]}
    under = gs.loc["2008-01-01":"2009-12-31"]
    facts["closes under 53 in 2008-09"] = list(under[under < IPO_PRICE].index)

    # 3. yearly net income, 1999 to 2025
    ni = inc.loc[years, "Net Income"] / 1e9
    to_2009 = [y for y in years if y <= "2009"]

    def profit_tab(label, xs):
        return {"type": "bar", "label": label, "x": xs, "series": [{"name": "Net income", "data": values(ni.loc[xs], 2)}],
                "format": "number", "markers": [{"x": "2008", "label": "Crisis"}]}

    out["gsi-profit"] = {
        "type": "tabs",
        "title": "Yearly net income of Goldman Sachs",
        "subtitle": "Applicable to common shareholders, billions of dollars",
        "note": [
            "Net income applicable to common shareholders, after the dividends on preferred shares. The years to 2008 end in late November; from 2009 the year is the calendar year. December 2008, a one-month transition period in which Goldman lost money, is in neither.",
            "In 2009 the figure is lowered by the cost of repaying the government's preferred shares, and in 2011 by the premium paid to buy back Berkshire Hathaway's preferred shares.",
        ],
        "source": SOURCE,
        "tabs": [profit_tab("1999 to 2009", to_2009), profit_tab("1999 to 2025", years)],
    }
    facts["net income bn"] = ni.round(2).to_dict()

    # 4. return on equity and assets per dollar of equity, 2000 to 2025
    roe_years = [y for y in years if y >= "2000"]
    lev = bal.loc[years, "Total Assets"] / bal.loc[years, "Total Equity"]
    out["gsi-roe"] = {
        "type": "tabs",
        "title": "Return on equity of Goldman Sachs",
        "subtitle": "Fiscal years 1999 to 2025",
        "note": [
            "Return on equity is net income applicable to common shareholders divided by the average of total equity at the start and end of the year. Total equity includes preferred shares, such as the $15 billion sold to the government and Berkshire Hathaway in 2008, so this figure is a little lower than the return on common equity Goldman reports.",
            "Assets per dollar of equity is total assets divided by total equity at the end of the year.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "Return on equity", "x": roe_years, "series": [{"name": "Return on equity", "data": values(roe.loc[roe_years], 4)}],
             "format": "percent", "markers": [{"x": "2008", "label": "Bank holding company"}]},
            {"type": "line", "label": "Assets per dollar of equity", "x": years, "series": [{"name": "Assets per dollar of equity", "data": values(lev, 1)}],
             "format": "number", "markers": [{"x": "2008", "label": "Bank holding company"}]},
        ],
    }
    facts["roe"] = roe.loc[roe_years].round(3).to_dict()
    facts["roe avg 2000-2007"] = round(float(roe.loc["2000":"2007"].mean()), 3)
    facts["roe avg 2010-2019"] = round(float(roe.loc["2010":"2019"].mean()), 3)
    facts["roe avg 2010-2025"] = round(float(roe.loc["2010":"2025"].mean()), 3)
    facts["leverage"] = lev.round(1).to_dict()

    # 5. Then and Now: Bank of America against the S&P 500, 24 August 2011 = 100, to 29 December 2017
    bac = prices(["BAC"], key, "2011-01-03", "2017-12-29", "^GSPC").dropna()
    br = bac / bac.loc["2011-08-24"] * 100
    out["gsi-then-now"] = {
        "type": "line",
        "title": "Share price of Bank of America against the S&P 500",
        "subtitle": "24 August 2011 = 100, 2011 to 2017",
        "note": [
            "Both lines are set to 100 on 24 August 2011, the last close before Bank of America announced Berkshire Hathaway's investment. Berkshire's warrants let it buy 700 million shares at about $7.14 each. The prices are daily closes and leave out dividends.",
        ],
        "source": PRICES,
        "x": list(br.index),
        "series": [
            {"name": "Bank of America", "data": values(br["BAC"], 1)},
            {"name": "S&P 500", "data": values(br["Benchmark"], 1)},
        ],
        "format": "number",
        "markers": [{"x": "2011-08-25", "label": "Buffett"}, {"x": "2017-06-30", "label": "Warrants used"}],
    }
    b = bac["BAC"]
    facts["bac"] = {d: round(float(b.loc[d]), 2) for d in ["2011-08-24", "2011-08-25", "2017-06-30", "2017-12-29"]}
    facts["bac aug 25 %"] = [round(float(bac.loc["2011-08-25", c] / bac.loc["2011-08-24", c] - 1) * 100, 1) for c in ["BAC", "Benchmark"]]
    facts["bac low after"] = [b.loc["2011-08-24":].idxmin(), round(float(b.loc["2011-08-24":].min()), 2)]
    facts["bac first close above 7.14"] = b.loc["2011-08-25":][b.loc["2011-08-25":] > 7.142857].index[0]
    facts["bac rebased end"] = br.iloc[-1].round(1).to_dict()
    facts["bac 2017-06-30 rebased"] = br.loc["2017-06-30"].round(1).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

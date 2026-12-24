"""The charts of /articles/lockheed-martin-merger-1995.

Writes assets/data/article-charts/lockheed-martin-merger-1995.json and nothing else.
Prices and statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/lockheed-martin-merger-1995.py

Lockheed Martin (LMT): Lockheed and Martin Marietta agreed to merge on 30 August 1994, the merger
was completed on 15 March 1995 ($690 million of merger charges in 1995), Loral's defence business
was bought on 23 April 1996, the Northrop Grumman deal was given up on 16 July 1998, the profit
warning came on 9 June 1999, the dividend was halved on 28 January 2000 and the Joint Strike Fighter
was won on 26 October 2001. Charts: revenue, total debt and free cash flow, operating margin and
the share price against General Dynamics and the S&P 500. L3Harris (LHX), formed by the merger of
Harris and L3 (announced 14 October 2018, completed 29 June 2019), which bought Aerojet Rocketdyne
on 28 July 2023, is the Then and Now.

FinancialModelingPrep's statements for Lockheed Martin start in 1992 and hold the two companies
together for 1993 and 1994. Yahoo Finance's LMT prices before 15 March 1995 belong to one of the two
predecessors, so the price chart starts on the day the merger was completed. FMP's net income lines
for 1997 do not agree with its earnings per share, so net income is not charted.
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

SLUG = "lockheed-martin-merger-1995"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def prices(tickers, key, start, end, benchmark, column="Close"):
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    data = toolkit.get_historical_data()[column].astype(float)
    data.index = pd.to_datetime(data.index.astype(str))
    return data.sort_index()


def month_end(frame):
    out = frame.groupby(frame.index.to_period("M")).last()
    out.index = out.index.strftime("%Y-%m")
    return out


def week_end(frame):
    out = frame.groupby(frame.index.to_period("W-FRI")).last()
    out.index = [d.strftime("%Y-%m-%d") for d in frame.groupby(frame.index.to_period("W-FRI")).apply(lambda g: g.index[-1])]
    return out


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    toolkit = Toolkit(["LMT"], api_key=key, start_date="1992-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    income = toolkit.get_income_statement().astype(float)
    balance = toolkit.get_balance_sheet_statement().astype(float)
    cash = toolkit.get_cash_flow_statement().astype(float)
    for frame in (income, balance, cash):
        frame.columns = [str(c) for c in frame.columns]

    # 1. Revenue, 1993 to 2001 and 1993 to 2025
    years = [str(y) for y in range(1993, 2026)]
    short = [y for y in years if y <= "2001"]
    revenue = income.loc["Revenue", years] / 1e9
    facts["revenue bn"] = revenue.round(2).to_dict()
    facts["revenue 1994-2000"] = round(float(revenue["2000"] / revenue["1994"] - 1), 4)
    facts["revenue 1995-1996"] = round(float(revenue["1996"] / revenue["1995"] - 1), 4)
    facts["revenue 1997-2001"] = round(float(revenue["2001"] / revenue["1997"] - 1), 4)
    facts["revenue 1994-2025"] = round(float(revenue["2025"] / revenue["1994"]), 2)
    out["lmc-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Lockheed Martin",
        "subtitle": "Billions of US dollars, calendar years",
        "note": [
            "The figures for 1993 and 1994, before the merger, are those of Lockheed and Martin Marietta together.",
            "Loral's defence business is in the figures from April 1996. From 1997 Lockheed Martin sold or spun off several businesses, among them the units that became L-3 Communications in 1997.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "1993 to 2001", "x": short, "series": [
                {"name": "Revenue", "data": values(revenue[short], 2)},
            ], "format": "number", "markers": [{"x": "1995", "label": "Merger"}, {"x": "1996", "label": "Loral"}]},
            {"type": "bar", "label": "1993 to 2025", "x": years, "series": [
                {"name": "Revenue", "data": values(revenue, 2)},
            ], "format": "number", "markers": [{"x": "1995", "label": "Merger"}, {"x": "2001", "label": "F-35 contract"}]},
        ],
    }

    # 2. Total debt and free cash flow, 1993 to 2001
    debt = balance.loc["Total Debt", short] / 1e9
    fcf = cash.loc["Free Cash Flow", short] / 1e9
    facts["total debt bn"] = debt.round(2).to_dict()
    facts["free cash flow bn"] = fcf.round(2).to_dict()
    facts["debt 1995-1996 multiple"] = round(float(debt["1996"] / debt["1995"]), 2)
    facts["debt over fcf 1996"] = round(float(debt["1996"] / fcf["1996"]), 1)
    facts["fcf 1996-2001 sum bn"] = round(float(fcf[[str(y) for y in range(1996, 2002)]].sum()), 2)
    out["lmc-debt"] = {
        "type": "bar",
        "title": "Total debt and free cash flow of Lockheed Martin",
        "subtitle": "Billions of US dollars, 1993 to 2001",
        "note": [
            "Total debt is short-term borrowings plus long-term debt at the end of each year. Free cash flow is cash from operations minus capital spending.",
            "Lockheed Martin paid $38 a share for Loral in April 1996, mostly with borrowed money.",
        ],
        "source": SOURCE,
        "x": short,
        "series": [
            {"name": "Total debt", "data": values(debt, 2)},
            {"name": "Free cash flow", "data": values(fcf, 2)},
        ],
        "format": "number",
        "markers": [{"x": "1996", "label": "Loral"}, {"x": "1998", "label": "Northrop deal dropped"}],
    }

    # 3. Operating margin, 1993 to 2002 and 1993 to 2025
    margin = income.loc["Operating Income", years] / income.loc["Revenue", years]
    facts["operating margin"] = margin.round(3).to_dict()
    mid = [y for y in years if y <= "2002"]
    out["lmc-margin"] = {
        "type": "tabs",
        "title": "Operating margin of Lockheed Martin",
        "subtitle": "Operating income as a percentage of revenue, calendar years",
        "note": [
            "Operating income as FinancialModelingPrep reports it, before interest and taxes. The 1995 figure includes $690 million of charges for the merger and the closing of plants.",
            "1999 carries the cost overruns on the C-130J transport plane and the Titan IV launch failures that the company named in its profit warning of June 1999.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "1993 to 2002", "x": mid, "series": [
                {"name": "Operating margin", "data": values(margin[mid], 4)},
            ], "format": "percent", "markers": [{"x": "1995", "label": "Merger"}, {"x": "1999", "label": "Profit warning"}]},
            {"type": "bar", "label": "1993 to 2025", "x": years, "series": [
                {"name": "Operating margin", "data": values(margin, 4)},
            ], "format": "percent", "markers": [{"x": "1999", "label": "Profit warning"}, {"x": "2001", "label": "F-35 contract"}]},
        ],
    }

    # 4. Share price against General Dynamics and the S&P 500, 15 March 1995 = 100
    close = prices(["LMT", "GD"], key, "1995-03-01", "2025-12-31", "^GSPC")
    close = close.rename(columns={"LMT": "Lockheed Martin", "GD": "General Dynamics", "Benchmark": "S&P 500"})
    names = ["Lockheed Martin", "General Dynamics", "S&P 500"]
    base = close.loc["1995-03-15":, names]
    rebased = base / base.iloc[0] * 100
    daily = close.copy()
    daily.index = daily.index.strftime("%Y-%m-%d")
    facts["close"] = {d: daily.loc[d, names].round(2).to_dict() for d in ["1995-03-15", "1996-01-08", "1998-03-20", "1998-07-15", "1998-07-16", "1999-06-08", "1999-06-09", "2000-01-27", "2000-01-28", "2000-03-14", "2001-10-25", "2001-10-26", "2001-12-31", "2002-12-31", "2025-12-31"]}
    r = rebased.copy()
    r.index = r.index.strftime("%Y-%m-%d")
    facts["rebased"] = {d: r.loc[d].round(1).to_dict() for d in ["1998-03-20", "2000-03-14", "2001-12-31", "2002-12-31", "2025-12-31"]}
    lmt = close["Lockheed Martin"]
    facts["LMT peak to 2000 low"] = round(float(lmt["2000-03-14"] / lmt["1998-03-20"] - 1), 4)
    facts["LMT 9 June 1999 move"] = round(float(daily.loc["1999-06-09", "Lockheed Martin"] / daily.loc["1999-06-08", "Lockheed Martin"] - 1), 4)
    facts["LMT 2000 low to end 2002"] = round(float(lmt["2002-12-31"] / lmt["2000-03-14"] - 1), 4)
    first = rebased.loc[:"2002-12-31"]
    wk = week_end(first)
    out["lmc-price"] = {
        "type": "tabs",
        "title": "Share price of Lockheed Martin against General Dynamics and the S&P 500",
        "subtitle": "Closing prices, 15 March 1995 = 100",
        "note": [
            "Every line is set to 100 on 15 March 1995, the day the merger was completed. Prices are adjusted for share splits; dividends are left out. The first tab uses weekly closes, the second month-end closes on a log scale.",
            "General Dynamics, another defence contractor that sold most of its businesses in the early 1990s and then bought new ones, is shown as a comparison.",
        ],
        "source": "Daily prices via Yahoo Finance, data to 31 December 2025",
        "tabs": [
            {"type": "line", "label": "1995 to 2002", "x": list(wk.index), "series": [
                {"name": n, "data": values(wk[n], 1)} for n in names
            ], "format": "number", "markers": [
                {"x": "1998-07-17", "label": "Northrop deal dropped"},
                {"x": "1999-06-11", "label": "Profit warning"},
                {"x": "2000-01-28", "label": "Dividend halved"},
                {"x": "2001-10-26", "label": "F-35 contract"},
            ]},
            {"type": "line", "label": "1995 to 2025", "x": list(month_end(rebased).index), "series": [
                {"name": n, "data": values(month_end(rebased)[n], 1)} for n in names
            ], "format": "number", "log": True, "markers": [
                {"x": "2000-03", "label": "Low"},
                {"x": "2001-10", "label": "F-35 contract"},
            ]},
        ],
    }

    # 5. Then and Now: L3Harris against the S&P 500 from 12 October 2018, and its total debt
    lhx = prices(["LHX"], key, "2018-10-01", "2025-12-31", "^GSPC")
    lhx = lhx.rename(columns={"LHX": "L3Harris", "Benchmark": "S&P 500"}).loc["2018-10-12":, ["L3Harris", "S&P 500"]]
    lhx_rebased = lhx / lhx.iloc[0] * 100
    lr = lhx_rebased.copy()
    lr.index = lr.index.strftime("%Y-%m-%d")
    facts["LHX rebased"] = {d: lr.loc[d].round(1).to_dict() for d in ["2019-06-28", "2022-12-30", "2023-07-28", "2024-12-31", "2025-12-31"]}
    facts["LHX close"] = {d: round(float(v), 2) for d, v in lhx["L3Harris"].iloc[[0, -1]].rename(lambda x: x.strftime("%Y-%m-%d")).items()}
    l_toolkit = Toolkit(["LHX"], api_key=key, start_date="2016-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    l_bal = l_toolkit.get_balance_sheet_statement().astype(float)
    l_bal.columns = [str(c) for c in l_bal.columns]
    l_years = [str(y) for y in range(2018, 2025)]
    l_debt = l_bal.loc["Total Debt", l_years] / 1e9
    facts["LHX total debt bn"] = l_debt.round(2).to_dict()
    lm = month_end(lhx_rebased)
    out["lmc-lhx"] = {
        "type": "tabs",
        "title": "Share price and total debt of L3Harris",
        "subtitle": "Share price against the S&P 500, 12 October 2018 = 100, to December 2025; total debt in billions of US dollars",
        "note": [
            "The share price is that of Harris until the merger with L3 on 29 June 2019, and of L3Harris after it. It is set to 100 on 12 October 2018, the last trading day before the merger was announced, and uses month-end closes without dividends.",
            "Total debt is at the end of each fiscal year. Harris's fiscal year ended in June until 2019; L3Harris uses calendar years from 2020. Aerojet Rocketdyne, bought on 28 July 2023, is in the figures from then.",
        ],
        "source": "Daily prices via Yahoo Finance, data to 31 December 2025; company filings via FinancialModelingPrep",
        "tabs": [
            {"type": "line", "label": "Share price, 2018 to 2025", "x": list(lm.index), "series": [
                {"name": n, "data": values(lm[n], 1)} for n in ["L3Harris", "S&P 500"]
            ], "format": "number", "markers": [{"x": "2019-06", "label": "Merger completed"}, {"x": "2023-07", "label": "Aerojet Rocketdyne"}]},
            {"type": "bar", "label": "Total debt, 2018 to 2024", "x": l_years, "series": [
                {"name": "Total debt", "data": values(l_debt, 2)},
            ], "format": "number", "markers": [{"x": "2023", "label": "Aerojet Rocketdyne"}]},
        ],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":"), ensure_ascii=False))
    print(json.dumps(facts, indent=1, default=str))

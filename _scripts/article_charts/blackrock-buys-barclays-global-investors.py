"""The charts of /articles/blackrock-buys-barclays-global-investors.

Writes assets/data/article-charts/blackrock-buys-barclays-global-investors.json and nothing else.
Prices and statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/blackrock-buys-barclays-global-investors.py

BlackRock (BLK) and Barclays Global Investors: Barclays agreed on 9 April 2009 to sell iShares to
CVC, BlackRock agreed on 11 June 2009 to buy all of BGI ($6.6 billion in cash and 37.8 million
shares), the deal closed on 1 December 2009 and Barclays sold its stake in May 2012. Charts: the
share price in 2009 against Franklin Resources and the S&P 500, revenue against Franklin, diluted
shares and earnings per share, and the return with dividends from June 2009 to 2025. Franklin
Resources (BEN) and its purchase of Legg Mason (announced 18 February 2020, closed 31 July 2020)
is the Then and Now.

FinancialModelingPrep's BlackRock lines for 2007 and its operating income before 2010 differ from
the 10-K, so the statement charts start in 2008 and use revenue, diluted shares and diluted EPS,
which match it.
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

SLUG = "blackrock-buys-barclays-global-investors"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def prices(tickers, key, start, end, benchmark, column="Close"):
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    data = toolkit.get_historical_data()[column].astype(float)
    data.index = pd.to_datetime(data.index.astype(str))
    return data.sort_index()


def statements(tickers, key, start, end):
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    income = toolkit.get_income_statement().astype(float)
    income.columns = [str(c) for c in income.columns]
    return income


def month_end(frame):
    out = frame.groupby(frame.index.to_period("M")).last()
    out.index = out.index.strftime("%Y-%m")
    return out


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. 2009: BlackRock against Franklin Resources and the S&P 500, 31 December 2008 = 100
    close = prices(["BLK", "BEN"], key, "2008-12-01", "2009-12-31", "^GSPC")
    close = close.rename(columns={"BLK": "BlackRock", "BEN": "Franklin Resources", "Benchmark": "S&P 500"})
    names = ["BlackRock", "Franklin Resources", "S&P 500"]
    year = close.loc["2008-12-31":, names]
    rebased = year / year.iloc[0] * 100
    rebased.index = rebased.index.strftime("%Y-%m-%d")
    daily = close.copy()
    daily.index = daily.index.strftime("%Y-%m-%d")
    facts["close"] = {d: daily.loc[d, names].round(2).to_dict() for d in ["2008-12-31", "2009-03-09", "2009-04-08", "2009-04-09", "2009-06-05", "2009-06-08", "2009-06-09", "2009-06-11", "2009-06-12", "2009-12-01", "2009-12-31"]}
    facts["rebased"] = {d: rebased.loc[d].round(1).to_dict() for d in ["2009-03-09", "2009-06-05", "2009-06-11", "2009-12-01", "2009-12-31"]}
    facts["8-9 June move"] = round(float(daily.loc["2009-06-09", "BlackRock"] / daily.loc["2009-06-05", "BlackRock"] - 1), 4)
    out["bgi-price"] = {
        "type": "line",
        "title": "Share price of BlackRock against Franklin Resources and the S&P 500",
        "subtitle": "Daily closing prices, 31 December 2008 = 100, 2009",
        "note": [
            "Every line is set to 100 on 31 December 2008. Dividends are left out.",
            "BlackRock's shares rose about 11% on 8 and 9 June 2009, when the first reports of its talks with Barclays came out, two days before the deal was agreed.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "x": list(rebased.index),
        "series": [{"name": n, "data": values(rebased[n], 1)} for n in names],
        "format": "number",
        "markers": [
            {"x": "2009-04-09", "label": "iShares sold to CVC"},
            {"x": "2009-06-11", "label": "BlackRock deal"},
            {"x": "2009-12-01", "label": "Completed"},
        ],
    }

    # 2. Revenue of BlackRock against Franklin Resources, 2008 to 2015 and to 2025
    inc = statements(["BLK", "BEN"], key, "2007-01-01", "2025-12-31")
    years = [str(y) for y in range(2008, 2026)]
    revenue = pd.DataFrame({"BlackRock": inc.loc[("BLK", "Revenue"), years], "Franklin Resources": inc.loc[("BEN", "Revenue"), years]}) / 1e9
    facts["revenue bn"] = revenue.round(3).to_dict()
    facts["BLK revenue 2008-2010"] = round(float(revenue.loc["2010", "BlackRock"] / revenue.loc["2008", "BlackRock"] - 1), 4)
    facts["BEN revenue FY2008-FY2010"] = round(float(revenue.loc["2010", "Franklin Resources"] / revenue.loc["2008", "Franklin Resources"] - 1), 4)
    # revenue per $100 of year-end assets under management (AUM from BlackRock's 10-K filings)
    aum = {"2008": 1307.151, "2010": 3560.968, "2025": 14042.0}
    facts["revenue per 100 dollars of AUM, cents"] = {y: round(float(revenue.loc[y, "BlackRock"] / aum[y] * 100 * 100), 1) for y in aum}
    short = [y for y in years if y <= "2015"]
    out["bgi-revenue"] = {
        "type": "tabs",
        "title": "Revenue of BlackRock against Franklin Resources",
        "subtitle": "Billions of US dollars, fiscal years",
        "note": [
            "BlackRock's fiscal year is the calendar year; Franklin's ends on 30 September. Barclays Global Investors is in BlackRock's figures from 1 December 2009, so 2010 is the first full year with it.",
            "BlackRock managed $1.3 trillion at the end of 2008, $3.3 trillion at the end of 2009 and $3.6 trillion at the end of 2010, according to its annual reports.",
            "BlackRock bought Global Infrastructure Partners in October 2024 and HPS Investment Partners in July 2025, which are in the figures for those years.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "2008 to 2015", "x": short, "series": [
                {"name": n, "data": values(revenue.loc[short, n], 2)} for n in ["BlackRock", "Franklin Resources"]
            ], "format": "number", "markers": [{"x": "2010", "label": "First full year with BGI"}]},
            {"type": "bar", "label": "2008 to 2025", "x": years, "series": [
                {"name": n, "data": values(revenue[n], 2)} for n in ["BlackRock", "Franklin Resources"]
            ], "format": "number", "markers": [{"x": "2010", "label": "First full year with BGI"}, {"x": "2021", "label": "Franklin with Legg Mason"}]},
        ],
    }

    # 3. Diluted shares and diluted earnings per share of BlackRock, 2008 to 2015
    blk = inc.loc["BLK"]
    shares = blk.loc["Weighted Average Shares Diluted", short] / 1e6
    eps = blk.loc["EPS Diluted", short]
    facts["diluted shares m"] = shares.round(1).to_dict()
    facts["eps diluted"] = eps.round(2).to_dict()
    facts["shares 2008-2010"] = round(float(shares["2010"] / shares["2008"] - 1), 4)
    facts["eps 2008-2010"] = round(float(eps["2010"] / eps["2008"] - 1), 4)
    facts["net income attributable bn"] = (blk.loc["Net Income before Deductions", years] / 1e9).round(3).to_dict()
    out["bgi-shares"] = {
        "type": "tabs",
        "title": "Shares and earnings per share of BlackRock",
        "subtitle": "Diluted shares in millions and diluted earnings per share in US dollars, 2008 to 2015",
        "note": [
            "Diluted shares are the average for the year, so the 37.8 million shares for Barclays and the 19.9 million sold to other investors in December 2009 count fully only from 2010. In May 2012 BlackRock bought back 6.4 million of the shares Barclays sold.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Diluted shares", "x": short, "series": [
                {"name": "Diluted shares (millions)", "data": values(shares, 1)},
            ], "format": "number", "markers": [{"x": "2010", "label": "First full year with BGI"}]},
            {"type": "bar", "label": "Earnings per share", "x": short, "series": [
                {"name": "Diluted earnings per share", "data": values(eps, 2)},
            ], "format": "price", "markers": [{"x": "2010", "label": "First full year with BGI"}]},
        ],
    }

    # 4. Return with dividends, BlackRock against SPY, 5 June 2009 = 100, to 31 December 2025
    adj = prices(["BLK"], key, "2009-05-01", "2025-12-31", "SPY", column="Adj Close")
    raw = prices(["BLK"], key, "2009-05-01", "2025-12-31", "SPY", column="Close")
    adj = adj.rename(columns={"BLK": "BlackRock", "Benchmark": "S&P 500 (SPY)"}).loc["2009-06-05":]
    r_names = ["BlackRock", "S&P 500 (SPY)"]
    total = adj[r_names] / adj[r_names].iloc[0] * 100
    monthly = month_end(total)
    facts["total return end 2015"] = total.loc[:"2015-12-31"].iloc[-1].round(1).to_dict()
    facts["total return end 2025"] = total.iloc[-1].round(1).to_dict()
    raw_d = raw.copy()
    raw_d.index = raw_d.index.strftime("%Y-%m-%d")
    facts["BLK close"] = {d: round(float(raw_d.loc[d, "BLK"]), 2) for d in ["2009-06-05", "2009-12-01", "2012-05-21", "2012-05-22", "2015-12-31", "2025-12-31"]}
    after = raw.loc["2012-05-22":, "BLK"]
    facts["first close at or above 1 Dec 2009 close after the Barclays sale"] = str(after[after >= raw_d.loc["2009-12-01", "BLK"]].index[0].date())
    facts["price only end 2025, 5 Jun 2009 = 100"] = round(float(raw_d.loc["2025-12-31", "BLK"] / raw_d.loc["2009-06-05", "BLK"] * 100), 1)
    out["bgi-return"] = {
        "type": "line",
        "title": "Return of BlackRock shares against the S&P 500",
        "subtitle": "Month-end values with dividends reinvested, 5 June 2009 = 100, to December 2025",
        "note": [
            "Both lines include dividends, reinvested on the day they were paid; they start at 100 on 5 June 2009, the last trading day before the first reports of the deal. The S&P 500 is the SPDR S&P 500 ETF (SPY), which also takes off its small fee.",
            "Barclays sold its 19.6% stake in May 2012 at $160 a share, against a closing price of $226.74 on the day the deal was completed. BlackRock's shares first closed above that level again in January 2013.",
        ],
        "source": "Daily prices adjusted for dividends via Yahoo Finance, data to 31 December 2025",
        "x": list(monthly.index),
        "series": [{"name": n, "data": values(monthly[n], 1)} for n in r_names],
        "format": "number",
        "markers": [
            {"x": "2009-12", "label": "BGI joins"},
            {"x": "2012-05", "label": "Barclays sells its stake"},
        ],
    }

    # 5. Then and Now: Franklin Resources and Legg Mason, fiscal years 2015 to 2025, and the share price
    ben = inc.loc["BEN"]
    b_years = [str(y) for y in range(2015, 2026)]
    b_rev = ben.loc["Revenue", b_years] / 1e9
    b_op = ben.loc["Operating Income", b_years] / 1e9
    facts["BEN revenue bn"] = b_rev.round(3).to_dict()
    facts["BEN operating income bn"] = b_op.round(3).to_dict()
    facts["BEN operating margin"] = (b_op / b_rev).round(3).to_dict()
    bp = prices(["BEN"], key, "2020-01-01", "2025-12-31", "^GSPC")
    bp = bp.rename(columns={"BEN": "Franklin Resources", "Benchmark": "S&P 500"}).loc["2020-02-14":]
    bp_names = ["Franklin Resources", "S&P 500"]
    bp_rebased = month_end(bp[bp_names] / bp[bp_names].iloc[0] * 100)
    facts["BEN price 14 Feb 2020 = 100, end 2025"] = (bp[bp_names].iloc[-1] / bp[bp_names].iloc[0] * 100).round(1).to_dict()
    facts["BEN close"] = {str(d.date()): round(float(v), 2) for d, v in bp["Franklin Resources"].iloc[[0, -1]].items()}
    out["bgi-ben"] = {
        "type": "tabs",
        "title": "Revenue, operating income and share price of Franklin Resources",
        "subtitle": "Billions of US dollars, fiscal years to 30 September 2015 to 2025; share price with 14 February 2020 = 100",
        "note": [
            "Franklin's fiscal year ends on 30 September. Legg Mason is in its figures from 31 July 2020, so fiscal 2021 is the first full year with it. Operating income is as reported, after the amortisation of the intangible assets bought with Legg Mason and other deals.",
            "The share price is set to 100 on 14 February 2020, the last trading day before the deal was announced, and uses month-end closes without dividends.",
        ],
        "source": "Company filings via FinancialModelingPrep; daily prices via Yahoo Finance, data to 31 December 2025",
        "tabs": [
            {"type": "bar", "label": "Revenue and operating income", "x": b_years, "series": [
                {"name": "Revenue", "data": values(b_rev, 2)},
                {"name": "Operating income", "data": values(b_op, 2)},
            ], "format": "number", "markers": [{"x": "2021", "label": "First full year with Legg Mason"}]},
            {"type": "line", "label": "Share price, 2020 to 2025", "x": list(bp_rebased.index), "series": [
                {"name": n, "data": values(bp_rebased[n], 1)} for n in bp_names
            ], "format": "number", "markers": [{"x": "2020-07", "label": "Legg Mason joins"}]},
        ],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":"), ensure_ascii=False))
    print(json.dumps(facts, indent=1, default=str))

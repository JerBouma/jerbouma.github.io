"""The charts of /articles/ibm-turnaround-1993.

Writes assets/data/article-charts/ibm-turnaround-1993.json and nothing else. The annual
statements and daily prices of IBM, the S&P 500 and Hitachi come through the Finance Toolkit
and need a FinancialModelingPrep key in the environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/ibm-turnaround-1993.py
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

SLUG = "ibm-turnaround-1993"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

FILINGS = "IBM annual reports (Form 10-K) via FinancialModelingPrep"
PRICES = "Daily closing prices via FinancialModelingPrep"
HITACHI = "Hitachi annual reports via FinancialModelingPrep"

# the data has $62,668 million for 1994 and $73,424 million for 1996; these are the annual reports
REPORTED_REVENUE = {"1994": 64_052e6, "1996": 75_947e6}
REVENUE_NOTE = (
    "For 1994 and 1996 the revenue in the data is 2.2% and 3.3% below the figure in IBM's annual reports. "
    "The chart uses the annual reports for those two years: $64,052 million and $75,947 million."
)


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, area=None, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in spec["series"]:
            series["area"] = area
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def charts() -> dict:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]

    ibm = Toolkit(["IBM"], api_key=key, start_date="1985-01-01", end_date="2002-12-31", benchmark_ticker="^GSPC")
    income = ibm.get_income_statement().T.astype(float)
    balance = ibm.get_balance_sheet_statement().T.astype(float)
    cash_flow = ibm.get_cash_flow_statement().T.astype(float)
    for frame in (income, balance, cash_flow):
        frame.index = frame.index.astype(str)
    income = income.loc["1985":"2002"]
    balance = balance.loc["1985":"2002"]
    cash_flow = cash_flow.loc["1989":"2002"]

    revenue = income["Revenue"].copy()
    for year, reported in REPORTED_REVENUE.items():
        revenue[year] = reported

    # the same revenue up to the latest complete year, for the paragraph on where it stands;
    # from 2019 the data leaves out Kyndryl, which IBM split off in November 2021
    recent = Toolkit(["IBM"], api_key=key, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    recent = recent.get_income_statement().T.astype(float)
    recent.index = recent.index.astype(str)
    recent = recent.loc["1985":"2025", ["Revenue", "Income Before Tax"]]
    for year, reported in REPORTED_REVENUE.items():
        recent.loc[year, "Revenue"] = reported
    to_date = pd.DataFrame(
        {
            "with": recent["Revenue"].where(recent.index < "2019"),
            "without": recent["Revenue"].where(recent.index >= "2019"),
        }
    )

    # 1. revenue, income before tax and net income
    profit = pd.DataFrame({"revenue": revenue, "pretax": income["Income Before Tax"], "net": income["Net Income"]})
    out["ibm-profit"] = {
        "type": "tabs",
        "title": "Revenue and profit of IBM",
        "subtitle": "International Business Machines, 1985 to 2002 and, in the fourth tab, revenue to 2025, in US dollars",
        "note": [
            "Income before tax includes the restructuring charges of 1991, 1992 and 1993.",
            "The net income of 1991 in the data leaves out a charge for a change in the accounting for retiree health benefits. With it IBM reported a loss of $2,861 million for that year. The reported losses of 1992 and 1993 were $4,965 million and $8,101 million; the data for 1993 is after $47 million of preferred dividends.",
            REVENUE_NOTE,
            "In the fourth tab the revenue from 2019 leaves out Kyndryl, the services business IBM split off in November 2021, so the step between 2018 and 2019 is not a fall in sales. With Kyndryl IBM reported $77,147 million for 2019.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Revenue", chart("bar", "Revenue", profit, {"revenue": "Revenue"}, "usd", 0)),
            tab("Income before tax", chart("bar", "Income before tax", profit, {"pretax": "Income before tax"}, "usd", 0)),
            tab("Net income", chart("bar", "Net income", profit, {"net": "Net income"}, "usd", 0)),
            tab("Revenue, 1985 to 2025", chart("line", "Revenue, 1985 to 2025", to_date, {"with": "Revenue", "without": "Revenue without Kyndryl"}, "usd", 0, area=True, legend=True)),
        ],
    }

    # 2. equity, debt and dividends
    funding = pd.DataFrame(
        {
            "equity": balance["Total Shareholder Equity"],
            "debt": balance["Short Term Debt"] + balance["Long Term Debt"],
        }
    ).loc["1988":"2002"]
    dividends = pd.DataFrame({"dividends": -cash_flow["Dividends Paid"]})
    out["ibm-equity"] = {
        "type": "tabs",
        "title": "Equity, debt and dividends of IBM",
        "subtitle": "International Business Machines: shareholders' equity and debt at the end of 1988 to 2002, and dividends paid per year from 1989 to 2002, in US dollars",
        "note": [
            "Debt is short-term and long-term borrowing together. A large part of it funds the loans and leases IBM gives to its customers.",
            "Dividends are the cash paid in the year, from 1993 including those on the preferred shares issued in that year.",
            "The restructuring charges were $3,735 million in 1991, $11,645 million in 1992 and $8,945 million in 1993, together $24,325 million or 56.8% of the equity at the end of 1990. The quarterly dividend went to $0.25 from $1.21 a share in two steps in 1993.",
            "IBM and its wholly owned subsidiaries had 344,396 employees at the end of 1991, 219,839 at the end of 1994 and 315,889 at the end of 2002.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Equity and debt", chart("line", "Shareholders' equity and debt", funding, {"equity": "Shareholders' equity", "debt": "Debt"}, "usd", 0)),
            tab("Dividends", chart("bar", "Dividends paid", dividends, {"dividends": "Dividends paid"}, "usd", 0)),
        ],
    }

    # 3. the pre-tax margin and the costs below gross profit
    margins = pd.DataFrame({"pretax": income["Income Before Tax"] / revenue})
    costs = pd.DataFrame(
        {
            "selling": income["Selling, General and Administrative Expenses"],
            "research": income["Research and Development Expenses"],
        }
    ).loc["1992":"2002"]
    costs["total"] = costs["selling"] + costs["research"]
    costs["share"] = costs["total"] / revenue.loc["1992":"2002"]
    out["ibm-margin"] = {
        "type": "tabs",
        "title": "Pre-tax margin and running costs of IBM",
        "subtitle": "International Business Machines: income before tax as a share of revenue, 1985 to 2002; selling, administrative and research costs in US dollars, 1992 to 2002",
        "note": [
            "The pre-tax margin is income before tax divided by revenue, and includes the restructuring charges of 1991 to 1993.",
            "The costs are selling, general and administrative expenses plus research, development and engineering, without restructuring charges. The data splits them in this way from 1992.",
            REVENUE_NOTE,
            "According to the annual reports, the gross margin on hardware fell from 49.9% in 1991 to 32.3% in 1993. Services including maintenance were 27.1% of revenue in 1993, and the Global Services segment was 44.8% in 2002.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Pre-tax margin", chart("line", "Pre-tax margin", margins, {"pretax": "Pre-tax margin"}, "percent", 4)),
            tab("Costs", chart("bar", "Selling, administrative and research costs", costs, {"selling": "Selling and administration", "research": "Research and development"}, "usd", 0, stack=True)),
        ],
    }

    # 4. the share price against the S&P 500
    history = ibm.get_historical_data()["Close"].astype(float)
    history.index = history.index.astype(str)
    prices = history.rename(columns={"IBM": "ibm", "Benchmark": "index"}).loc["1986-12-31":"2002-12-31"].dropna()
    before = prices.loc["1987-08-20":"1993-03-31"] / prices.loc["1987-08-20"] * 100
    after = prices.loc["1993-03-31":] / prices.loc["1993-03-31"] * 100
    weekly = after.iloc[::5]
    if weekly.index[-1] != after.index[-1]:
        weekly = pd.concat([weekly, after.iloc[[-1]]])
    out["ibm-shares"] = {
        "type": "tabs",
        "title": "Share price of IBM and the S&P 500",
        "subtitle": "Closing prices without dividends: daily from 20 August 1987 to 31 March 1993 with 20 August 1987 = 100, and every fifth trading day from 31 March 1993 to 31 December 2002 with 31 March 1993 = 100, on a logarithmic axis",
        "note": [
            "On 20 August 1987 IBM's shares closed at their highest level before the losses. 31 March 1993 is the last close before Louis Gerstner started as chief executive.",
            "Both lines leave out dividends. IBM paid a higher dividend than the index until 1993, so the first tab overstates the gap in total return.",
            "The second tab has a logarithmic axis, on which equal distances are equal percentage changes.",
        ],
        "source": PRICES,
        "tabs": [
            tab("1987 to 1993", chart("line", "IBM and the S&P 500", before, {"ibm": "IBM", "index": "S&P 500"}, "number", 1)),
            tab("1993 to 2002", chart("line", "IBM and the S&P 500", weekly, {"ibm": "IBM", "index": "S&P 500"}, "number", 1, log=True)),
        ],
    }

    # 5. what went back to shareholders
    payout = pd.DataFrame(
        {
            "net": income["Net Income"].loc["1989":"2002"],
            "buybacks": -cash_flow["Net Common Stock Issued"],
            "dividends": -cash_flow["Dividends Paid"],
        }
    )
    shares = pd.DataFrame({"shares": income["Weighted Average Shares"]})
    out["ibm-payout"] = {
        "type": "tabs",
        "title": "Net income, share buybacks and dividends of IBM",
        "subtitle": "International Business Machines, 1989 to 2002, in US dollars; average number of shares per year, 1985 to 2002",
        "note": [
            "Buybacks are the shares bought back less the shares issued, mostly to employees. A negative bar is a year in which IBM issued more than it bought.",
            "The number of shares is the weighted average of the year, adjusted for the two-for-one splits of 1997 and 1999.",
        ],
        "source": FILINGS,
        "tabs": [
            tab("Profit and payouts", chart("bar", "Net income, buybacks and dividends", payout, {"net": "Net income", "buybacks": "Share buybacks", "dividends": "Dividends"}, "usd", 0)),
            tab("Shares", chart("line", "Average number of shares", shares, {"shares": "Shares"}, "count", 0)),
        ],
    }

    # 6. then and now: Hitachi after its record loss
    hitachi = Toolkit(["6501.T"], api_key=key, start_date="2004-01-01", end_date="2019-12-31", benchmark_ticker=None, convert_currency=False)
    h_income = hitachi.get_income_statement().T.astype(float)
    h_balance = hitachi.get_balance_sheet_statement().T.astype(float)
    # the statements are labelled with the calendar year in which the fiscal year starts: 2008 is the year to 31 March 2009
    h_income.index = [str(int(str(year)) + 1) for year in h_income.index]
    h_balance.index = [str(int(str(year)) + 1) for year in h_balance.index]
    japan = pd.DataFrame(
        {
            "revenue": h_income["Revenue"] / 1e9,
            "operating": h_income["Operating Income"] / 1e9,
            "net": h_income["Net Income"] / 1e9,
            "equity": h_balance["Total Shareholder Equity"] / 1e9,
        }
    ).loc["2006":"2019"]
    japan["margin"] = japan["operating"] / japan["revenue"]
    out["ibm-then-now"] = {
        "type": "tabs",
        "title": "Revenue, operating income and net income of Hitachi",
        "subtitle": "Hitachi, fiscal years to 31 March of 2006 to 2019, in billions of Japanese yen",
        "note": [
            "Hitachi's fiscal year ends on 31 March, so 2009 is the year to 31 March 2009.",
            "Hitachi reported under US accounting rules until the year to March 2014 and under IFRS after that, so the operating income of the two periods is not defined in exactly the same way.",
        ],
        "source": HITACHI,
        "tabs": [
            tab("Revenue", chart("bar", "Revenue", japan, {"revenue": "Revenue"}, "count", 1)),
            tab("Operating income", chart("bar", "Operating income", japan, {"operating": "Operating income"}, "count", 1)),
            tab("Net income", chart("bar", "Net income", japan, {"net": "Net income"}, "count", 1)),
        ],
    }

    # the numbers the text uses
    close = prices["ibm"]
    index = prices["index"]
    change = close.pct_change()
    n = income["Net Income"]
    per_share = ibm.get_historical_data()["Dividends"]["IBM"].astype(float)
    per_share.index = per_share.index.astype(str)
    per_share = per_share[per_share > 0].loc["1992":"1994"]

    def move(series, start, end):
        return round(series.loc[end] / series.loc[start] - 1, 4)

    summary = {
        "revenue and pretax 2025 (m), margin": (recent.loc["2025", "Revenue"] / 1e6, recent.loc["2025", "Income Before Tax"] / 1e6, round(recent.loc["2025", "Income Before Tax"] / recent.loc["2025", "Revenue"], 4)),
        "highest revenue (m), year": (recent["Revenue"].max() / 1e6, recent["Revenue"].idxmax()),
        "years with lower revenue after 2011": [y for y in recent.index if y > "2011" and recent.loc[y, "Revenue"] < recent.loc[str(int(y) - 1), "Revenue"]],
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "revenue (m)": (revenue / 1e6).round(0).to_dict(),
        "pretax (m)": (profit["pretax"] / 1e6).round(0).to_dict(),
        "net (m)": (n / 1e6).round(0).to_dict(),
        "revenue 1990 to 1993, 1993 to 2000, 1993 to 2002, first above 1990": (move(revenue, "1990", "1993"), move(revenue, "1993", "2000"), move(revenue, "1993", "2002"), [y for y in revenue.index if y > "1990" and revenue[y] > revenue["1990"]][:1]),
        "pretax 1990 to 1993 swing (m)": (profit.loc["1993", "pretax"] - profit.loc["1990", "pretax"]) / 1e6,
        "pretax loss 1992+1993 (m)": profit.loc["1992":"1993", "pretax"].sum() / 1e6,
        "reported net losses 1991-1993 (m)": 2861 + 4965 + 8101,
        "restructuring 1991-1993 (m), share of 1990 equity": (3735 + 11645 + 8945, round((3735 + 11645 + 8945) * 1e6 / balance.loc["1990", "Total Shareholder Equity"], 4)),
        "pretax before restructuring 1991, 1992, 1993 (m)": (121 + 3735, -9026 + 11645, -8797 + 8945),
        "pretax margin": margins["pretax"].round(4).to_dict(),
        "equity (m)": (balance["Total Shareholder Equity"] / 1e6).round(0).to_dict(),
        "equity 1990 to 1993": move(balance["Total Shareholder Equity"], "1990", "1993"),
        "debt (m)": (funding["debt"] / 1e6).round(0).to_dict(),
        "cash (m)": (balance["Cash and Short Term Investments"] / 1e6).round(0).to_dict(),
        "dividends paid (m)": (dividends["dividends"] / 1e6).round(0).to_dict(),
        "dividend per share payments": per_share.round(4).to_dict(),
        "costs (m)": (costs[["selling", "research", "total"]] / 1e6).round(0).to_dict(),
        "costs share of revenue": costs["share"].round(4).to_dict(),
        "costs 1992 to 1994": (move(costs["total"], "1992", "1994"), (costs.loc["1994", "total"] - costs.loc["1992", "total"]) / 1e6),
        "costs 1994 to 2002": move(costs["total"], "1994", "2002"),
        "revenue 1994 to 2002": move(revenue, "1994", "2002"),
        "employees 1991 to 1994, 1986 peak about 406,000": (round(219839 / 344396 - 1, 4),),
        "services incl maintenance share 1993, 2002; hardware share 1993, 2002": (round(17006 / 62716, 4), round(36360 / 81186, 4), round(30591 / 62716, 4), round(27456 / 81186, 4)),
        "gross margin services, hardware, software 2002": (round(1 - 26812 / 36360, 4), round(1 - 20020 / 27456, 4), round(1 - 2043 / 13074, 4)),
        "gross margin 1992, 1993, 2002 (data)": [round(income.loc[y, "Gross Profit"] / revenue[y], 4) for y in ("1992", "1993", "2002")],
        "operating cash flow (m)": (cash_flow["Cash Flow from Operations"] / 1e6).round(0).to_dict(),
        "free cash flow (m)": (cash_flow["Free Cash Flow"] / 1e6).round(0).to_dict(),
        "buybacks (m)": (payout["buybacks"] / 1e6).round(0).to_dict(),
        "1995-2000: net income, buybacks, dividends, payout share": (
            payout.loc["1995":"2000", "net"].sum() / 1e6,
            payout.loc["1995":"2000", "buybacks"].sum() / 1e6,
            payout.loc["1995":"2000", "dividends"].sum() / 1e6,
            round((payout.loc["1995":"2000", "buybacks"].sum() + payout.loc["1995":"2000", "dividends"].sum()) / payout.loc["1995":"2000", "net"].sum(), 4),
        ),
        "1995-2002: net income, buybacks, dividends, payout share": (
            payout.loc["1995":"2002", "net"].sum() / 1e6,
            payout.loc["1995":"2002", "buybacks"].sum() / 1e6,
            payout.loc["1995":"2002", "dividends"].sum() / 1e6,
            round((payout.loc["1995":"2002", "buybacks"].sum() + payout.loc["1995":"2002", "dividends"].sum()) / payout.loc["1995":"2002", "net"].sum(), 4),
        ),
        "shares (m)": (shares["shares"] / 1e6).round(0).to_dict(),
        "shares 1994 to 2002, 1994 to 2000": (move(shares["shares"], "1994", "2002"), move(shares["shares"], "1994", "2000")),
        "net income 1994 to 2000, per share": (move(n, "1994", "2000"), round((n["2000"] / shares.loc["2000", "shares"]) / (n["1994"] / shares.loc["1994", "shares"]) - 1, 4)),
        "1995 to 2000: net income, shares, net income per share": (move(n, "1995", "2000"), move(shares["shares"], "1995", "2000"), round((n["2000"] / shares.loc["2000", "shares"]) / (n["1995"] / shares.loc["1995", "shares"]) - 1, 4)),
        "equity and debt 1994, 2000 (m)": (funding.loc["1994"].round(0).to_dict(), funding.loc["2000"].round(0).to_dict()),
        "close: high 1987-1993, low": (close.loc[:"1993-12-31"].max(), close.loc[:"1993-12-31"].idxmax(), close.loc[:"1993-12-31"].min(), close.loc[:"1993-12-31"].idxmin()),
        "20 Aug 1987 to 16 Aug 1993": (move(close, "1987-08-20", "1993-08-16"), move(index, "1987-08-20", "1993-08-16")),
        "20 Aug 1987 to 31 Mar 1993": (move(close, "1987-08-20", "1993-03-31"), move(index, "1987-08-20", "1993-03-31")),
        "end 1990 to 31 Mar 1993": (move(close, "1990-12-31", "1993-03-31"), move(index, "1990-12-31", "1993-03-31")),
        "31 Mar 1993 to 16 Aug 1993": (move(close, "1993-03-31", "1993-08-16"), move(index, "1993-03-31", "1993-08-16")),
        "days: 26 Jan 1993, 26 Mar 1993, 27 and 28 Jul 1993": {d: round(change.loc[d], 4) for d in ["1993-01-26", "1993-03-26", "1993-07-27", "1993-07-28"]},
        "rebased after: low, high, 1996, 1999-07-13, 2000-12-29, 2002-02-28, 2002-10-09, 2002-12-31": {d: (round(after.loc[d, "ibm"], 1), round(after.loc[d, "index"], 1)) for d in ["1993-08-16", "1994-12-30", "1996-12-31", "1999-07-13", "2000-12-29", "2002-02-28", "2002-10-09", "2002-12-31"]},
        "after: high and date": (round(after["ibm"].max(), 1), after["ibm"].idxmax()),
        "13 Jul 1999 to 31 Dec 2002; low after high": (move(close, "1999-07-13", "2002-12-31"), move(index, "1999-07-13", "2002-12-31"), round(close.loc["1999-07-13":].min() / close.loc["1999-07-13"] - 1, 4), close.loc["1999-07-13":].idxmin()),
        "first close above 20 Aug 1987": close.loc["1993-08-16":][close.loc["1993-08-16":] > close.loc["1987-08-20"]].index[0],
        "hitachi revenue (bn yen)": japan["revenue"].round(1).to_dict(),
        "hitachi operating (bn yen)": japan["operating"].round(1).to_dict(),
        "hitachi net (bn yen)": japan["net"].round(1).to_dict(),
        "hitachi equity (bn yen)": japan["equity"].round(1).to_dict(),
        "hitachi operating margin": japan["margin"].round(4).to_dict(),
        "hitachi losses 2007-2010, revenue 2009 to 2019, 2008 to 2019, equity 2008 to 2009": (japan.loc["2007":"2010", "net"].sum(), move(japan["revenue"], "2009", "2019"), move(japan["revenue"], "2008", "2019"), move(japan["equity"], "2008", "2009")),
    }
    for name, value in summary.items():
        print(name, ":", value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

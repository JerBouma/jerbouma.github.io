"""The charts of /articles/schwab-zero-commissions.

Writes assets/data/article-charts/schwab-zero-commissions.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/schwab-zero-commissions.py

Charles Schwab (SCHW) and the end of online commissions: zero commissions announced on 1 October
2019 (from $4.95, effective 7 October), the TD Ameritrade deal of 25 November 2019 (completed
6 October 2020), the rate cuts of March 2020 and clients moving cash in 2022 and 2023. Charts:
the share price against E*TRADE and the S&P 500, net revenues split into net interest revenue and
the rest per year and per quarter, interest income against interest expense. Robinhood (HOOD),
whose revenue came to lean on interest when rates rose, is the Then and Now.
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

SLUG = "schwab-zero-commissions"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def closes(tickers, key, start, end, source):
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=end, benchmark_ticker="^GSPC", convert_currency=False, enforce_source=source, progress_bar=False)
    close = toolkit.get_historical_data()["Close"].astype(float)
    close.index = pd.to_datetime(close.index.astype(str))
    return close.sort_index()


def statements(ticker, key, start, end, quarterly=False):
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, quarterly=quarterly, convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    income = toolkit.get_income_statement().astype(float)
    income.columns = [str(c) for c in income.columns]
    return income


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Share price against E*TRADE and the S&P 500, 30 September 2019 = 100
    autumn = closes(["SCHW", "ETFC"], key, "2019-09-03", "2019-12-31", "FinancialModelingPrep")
    autumn = autumn.rename(columns={"SCHW": "Charles Schwab", "ETFC": "E*TRADE", "Benchmark": "S&P 500"})
    autumn.index = autumn.index.strftime("%Y-%m-%d")
    a_names = ["Charles Schwab", "E*TRADE", "S&P 500"]
    a_rebased = autumn[a_names] / autumn.loc["2019-09-30", a_names] * 100
    facts["autumn close"] = {d: autumn.loc[d, a_names].round(2).to_dict() for d in ["2019-09-30", "2019-10-01", "2019-11-22", "2019-11-25", "2019-12-31"]}
    facts["autumn rebased"] = {d: a_rebased.loc[d].round(1).to_dict() for d in ["2019-10-01", "2019-10-08", "2019-11-25", "2019-12-31"]}
    facts["1 Oct move"] = (autumn.loc["2019-10-01", a_names] / autumn.loc["2019-09-30", a_names] - 1).round(4).to_dict()

    long = closes(["SCHW"], key, "2019-09-03", "2025-12-31", "YahooFinance")
    long = long.rename(columns={"SCHW": "Charles Schwab", "Benchmark": "S&P 500"})
    l_names = ["Charles Schwab", "S&P 500"]
    base = long.loc["2019-09-30", l_names]
    monthly = long.loc["2019-09-30":, l_names].groupby(long.loc["2019-09-30":].index.to_period("M")).last()
    monthly.index = monthly.index.strftime("%Y-%m")
    m_rebased = monthly / base * 100
    daily = long.copy()
    daily.index = daily.index.strftime("%Y-%m-%d")
    facts["long close"] = {d: daily.loc[d, l_names].round(2).to_dict() for d in ["2019-09-30", "2020-03-12", "2020-10-06", "2022-02-09", "2023-03-08", "2023-03-13", "2025-12-31"]}
    facts["SVB move 8-13 Mar 2023"] = round(float(daily.loc["2023-03-13", "Charles Schwab"] / daily.loc["2023-03-08", "Charles Schwab"] - 1), 4)
    facts["max close"] = [daily["Charles Schwab"].idxmax(), round(float(daily["Charles Schwab"].max()), 2)]
    facts["end 2025 rebased"] = (daily.loc["2025-12-31", l_names] / base * 100).round(1).to_dict()
    out["szc-price"] = {
        "type": "tabs",
        "title": "Share price of Charles Schwab against E*TRADE and the S&P 500",
        "subtitle": "Closing prices, 30 September 2019 = 100",
        "note": [
            "Every line is set to 100 on 30 September 2019, the last trading day before Schwab said it would stop charging commissions, when it closed at $41.83. The first tab shows daily closes from September to December 2019, the second month-end closes to 31 December 2025. Dividends are left out.",
            "E*TRADE was bought by Morgan Stanley in October 2020 and TD Ameritrade by Schwab, so neither has prices after 2020. TD Ameritrade is left out: the price data under its old ticker belongs to another company.",
        ],
        "source": "Daily prices via FinancialModelingPrep (2019) and Yahoo Finance (2019 to 2025)",
        "tabs": [
            {"type": "line", "label": "Autumn 2019", "x": list(a_rebased.index), "series": [
                {"name": n, "data": values(a_rebased[n], 1)} for n in a_names
            ], "format": "number", "markers": [
                {"x": "2019-10-01", "label": "Zero commissions"},
                {"x": "2019-11-25", "label": "TD Ameritrade deal"},
            ]},
            {"type": "line", "label": "2019 to 2025", "x": list(m_rebased.index), "series": [
                {"name": n, "data": values(m_rebased[n], 1)} for n in l_names
            ], "format": "number", "markers": [
                {"x": "2020-10", "label": "TD Ameritrade joins"},
                {"x": "2023-03", "label": "Silicon Valley Bank"},
            ]},
        ],
    }

    # 2. Net revenues split into net interest revenue and the rest, 2014 to 2025
    inc = statements("SCHW", key, "2013-01-01", "2025-12-31")
    years = [str(y) for y in range(2014, 2026)]
    net_revenue = inc.loc["Gross Profit", years] / 1e9
    nii = inc.loc["Net Interest Income", years] / 1e9
    other = net_revenue - nii
    share = nii / net_revenue
    facts["net revenue bn"] = net_revenue.round(2).to_dict()
    facts["nii bn"] = nii.round(2).to_dict()
    facts["other bn"] = other.round(2).to_dict()
    facts["nii share"] = share.round(3).to_dict()
    facts["net income bn"] = (inc.loc["Net Income", years] / 1e9).round(2).to_dict()
    facts["eps diluted"] = inc.loc["EPS Diluted", years].round(2).to_dict()
    facts["diluted shares m"] = (inc.loc["Weighted Average Shares Diluted", years] / 1e6).round(0).to_dict()
    out["szc-mix"] = {
        "type": "tabs",
        "title": "Net revenues of Charles Schwab",
        "subtitle": "Billions of US dollars and share of net interest revenue, 2014 to 2025",
        "note": [
            "Net revenues are total revenue minus interest expense, as Schwab reports them. Net interest revenue is what Schwab earns on clients' cash and the bonds and loans it holds with it, minus the interest it pays. Everything else is fees on funds and advice, trading revenue and the fees TD Bank paid on clients' cash after 2020.",
            "TD Ameritrade is in the figures from 6 October 2020.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Billions of US dollars", "x": years, "series": [
                {"name": "Net interest revenue", "data": values(nii, 2)},
                {"name": "Fees, trading and other", "data": values(other, 2)},
            ], "format": "number", "stack": True, "markers": [{"x": "2020", "label": "TD Ameritrade"}]},
            {"type": "line", "label": "Share of net interest revenue", "x": years, "series": [
                {"name": "Net interest revenue", "data": values(share, 4)},
            ], "format": "percent", "area": True, "markers": [{"x": "2020", "label": "TD Ameritrade"}]},
        ],
    }

    # trading revenue in 2018, the last full year with commissions, from the product segments
    seg_tk = Toolkit(["SCHW"], api_key=key, start_date="2017-01-01", end_date="2019-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    seg = seg_tk.get_revenue_product_segmentation().astype(float)
    seg.columns = [str(c) for c in seg.columns]
    trading = seg.loc[["Commissions", "Principal Transactions"], ["2018", "2019"]].sum() / 1e9
    facts["trading revenue bn"] = trading.round(3).to_dict()
    facts["trading share of net revenue"] = (trading / net_revenue[["2018", "2019"]]).round(3).to_dict()

    # 3. Per quarter, 2018 to the third quarter of 2020 (before TD Ameritrade)
    q = statements("SCHW", key, "2018-01-01", "2020-09-30", quarterly=True)
    quarters = [c for c in q.columns if "2018Q1" <= c <= "2020Q3"]
    q_rev = q.loc["Gross Profit", quarters] / 1e9
    q_nii = q.loc["Net Interest Income", quarters] / 1e9
    q_other = q_rev - q_nii
    facts["q nii bn"] = q_nii.round(3).to_dict()
    facts["q other bn"] = q_other.round(3).to_dict()
    facts["q net income bn"] = (q.loc["Net Income", quarters] / 1e9).round(3).to_dict()
    facts["nii change 2019Q3 to 2020Q3"] = round(float(q_nii["2020Q3"] - q_nii["2019Q3"]), 3)
    facts["other change 2019Q3 to 2020Q3"] = round(float(q_other["2020Q3"] - q_other["2019Q3"]), 3)
    labels = [c[:4] + " " + c[4:] for c in quarters]
    out["szc-quarters"] = {
        "type": "bar",
        "title": "Quarterly net revenues of Charles Schwab",
        "subtitle": "Billions of US dollars, first quarter of 2018 to third quarter of 2020",
        "note": [
            "Net interest revenue and all other net revenues, per calendar quarter. The figures stop before TD Ameritrade joined on 6 October 2020. The USAA brokerage accounts Schwab took over on 26 May 2020 are in the second and third quarters of 2020.",
            "Commissions went to zero on 7 October 2019, in the fourth quarter. The Federal Reserve cut its policy rate to near zero on 15 March 2020, in the first.",
        ],
        "source": SOURCE,
        "x": labels,
        "series": [
            {"name": "Net interest revenue", "data": values(q_nii, 3)},
            {"name": "Fees, trading and other", "data": values(q_other, 3)},
        ],
        "format": "number",
        "markers": [
            {"x": "2019 Q4", "label": "Zero commissions"},
            {"x": "2020 Q1", "label": "Rates near zero"},
        ],
    }

    # 4. Interest income against interest expense, 2014 to 2025
    ii = inc.loc["Interest Income", years] / 1e9
    ie = inc.loc["Interest Expense", years] / 1e9
    facts["interest income bn"] = ii.round(2).to_dict()
    facts["interest expense bn"] = ie.round(2).to_dict()
    out["szc-interest"] = {
        "type": "tabs",
        "title": "Interest income, interest expense and net income of Charles Schwab",
        "subtitle": "Billions of US dollars, 2014 to 2025",
        "note": [
            "Interest income is what Schwab earns on the bonds, loans and cash it holds with its clients' money. Interest expense is what it pays on clients' cash and on the bank loans and certificates of deposit it took out when clients moved their cash away in 2022 and 2023.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Interest", "x": years, "series": [
                {"name": "Interest income", "data": values(ii, 2)},
                {"name": "Interest expense", "data": values(ie, 2)},
            ], "format": "number", "markers": [{"x": "2023", "label": "Cash moves out"}]},
            {"type": "bar", "label": "Net income", "x": years, "series": [
                {"name": "Net income", "data": values(inc.loc["Net Income", years] / 1e9, 2)},
            ], "format": "number", "markers": [{"x": "2023", "label": "Cash moves out"}]},
        ],
    }

    # 5. Then and Now: Robinhood, 2019 to 2024
    hood = statements("HOOD", key, "2018-01-01", "2024-12-31")
    h_years = [str(y) for y in range(2019, 2025)]
    h_rev = hood.loc["Revenue", h_years] / 1e9
    h_nii = hood.loc["Net Interest Income", h_years] / 1e9
    h_other = h_rev - h_nii
    h_ni = hood.loc["Net Income", h_years] / 1e9
    seg_h = Toolkit(["HOOD"], api_key=key, start_date="2020-01-01", end_date="2024-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    hseg = seg_h.get_revenue_product_segmentation().astype(float)
    hseg.columns = [str(c) for c in hseg.columns]
    facts["hood revenue bn"] = h_rev.round(3).to_dict()
    facts["hood nii bn"] = h_nii.round(3).to_dict()
    facts["hood nii share"] = (h_nii / h_rev).round(3).to_dict()
    facts["hood transaction bn"] = (hseg.loc["Transaction-Based Revenues"] / 1e9).round(3).to_dict()
    facts["hood net income bn"] = h_ni.round(3).to_dict()
    out["szc-then-now"] = {
        "type": "tabs",
        "title": "Revenue and net income of Robinhood",
        "subtitle": "Billions of US dollars, 2019 to 2024",
        "note": [
            "Revenue is Robinhood's total net revenues. Net interest revenue is mostly interest on clients' cash and on margin loans and securities lending, minus the little interest Robinhood pays; the rest is mostly transaction-based revenue, chiefly payment for order flow, and Gold subscriptions.",
            "Robinhood listed on Nasdaq on 29 July 2021.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Revenue", "x": h_years, "series": [
                {"name": "Net interest revenue", "data": values(h_nii, 3)},
                {"name": "Transactions and other", "data": values(h_other, 3)},
            ], "format": "number", "stack": True},
            {"type": "bar", "label": "Net income", "x": h_years, "series": [
                {"name": "Net income", "data": values(h_ni, 3)},
            ], "format": "number"},
        ],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

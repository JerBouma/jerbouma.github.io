"""The charts of /articles/peloton-boom-and-bust.

Writes assets/data/article-charts/peloton-boom-and-bust.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/peloton-boom-and-bust.py

Peloton Interactive's (PTON) financial year ends on 30 June: FinancialModelingPrep labels the
year to 30 June 2021 as 2021. Its quarters are labelled by the calendar quarter they end in
(2020Q4 is October to December 2020). The share price is set against the S&P 500 (^GSPC).
Target (TGT) against the S&P 500 is the Then and Now; its quarters are labelled by the calendar
quarter they end in as well (2022Q1 is February to April 2022).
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

SLUG = "peloton-boom-and-bust"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


def row(frame, name) -> pd.Series:
    s = frame.loc[name].astype(float)
    s.index = s.index.astype(str)
    return s


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    out = frame.groupby(dates.to_period("W-FRI")).tail(1)
    if frame.index[0] not in out.index:
        out = pd.concat([frame.iloc[[0]], out]).sort_index()
    return out


def snap(index, day):
    return next(d for d in index if d >= day)


def rebase(close: pd.DataFrame, day: str) -> pd.DataFrame:
    close = close.loc[day:].dropna()
    return close / close.iloc[0] * 100


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # quarterly and yearly accounts
    q = toolkit(["PTON"], key, "2019-01-01", "2025-12-31", quarterly=True)
    q_inc = q.get_income_statement()
    q_bs = q.get_balance_sheet_statement()
    q_revenue = row(q_inc, "Revenue") / 1e9
    q_gross = row(q_inc, "Gross Profit") / 1e9
    q_inventory = row(q_bs, "Inventory") / 1e9
    q_net = row(q_inc, "Net Income") / 1e9

    y = toolkit(["PTON"], key, "2017-01-01", "2025-12-31")
    inc = y.get_income_statement()
    bs = y.get_balance_sheet_statement()
    cf = y.get_cash_flow_statement()
    revenue = row(inc, "Revenue") / 1e9
    gross = row(inc, "Gross Profit") / 1e9
    operating = row(inc, "Operating Income") / 1e9
    net = row(inc, "Net Income") / 1e9
    fcf = row(cf, "Free Cash Flow") / 1e9
    capex = row(cf, "Capital Expenditure") / 1e9
    inventory = row(bs, "Inventory") / 1e9
    cash = row(bs, "Cash and Short Term Investments") / 1e9
    debt = row(bs, "Total Debt") / 1e9
    equity = row(bs, "Total Equity") / 1e9
    shares = row(inc, "Weighted Average Shares") / 1e6
    years = [str(i) for i in range(2017, 2026)]

    # 1. revenue, by quarter 2019 to 2023 and by financial year 2017 to 2025
    quarters = [c for c in q_revenue.index if "2019Q1" <= c <= "2023Q4"]
    out["pel-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Peloton",
        "subtitle": "Billions of US dollars, by calendar quarter 2019 to 2023 and by financial year to 30 June, 2017 to 2025",
        "note": [
            "Peloton's financial year ends on 30 June, so 2021 in the second tab is July 2020 to June 2021. The quarters in the first tab are calendar quarters: 2020Q4 is October to December 2020.",
            "Revenue includes the bikes and treadmills, the monthly subscriptions and, from April 2021, Precor's gym equipment.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "By quarter, 2019 to 2023", "x": quarters, "series": [
                {"name": "Peloton", "data": values(q_revenue[quarters], 3)},
            ], "format": "number", "markers": [
                {"x": "2020Q1", "label": "Lockdowns"},
                {"x": "2021Q1", "label": "Record quarter"},
            ]},
            {"type": "bar", "label": "By financial year, 2017 to 2025", "x": years, "series": [
                {"name": "Peloton", "data": values(revenue[years], 2)},
            ], "format": "number"},
        ],
    }
    facts["quarterly revenue bn"] = q_revenue.round(3).to_dict()
    facts["quarterly gross profit bn"] = q_gross.round(3).to_dict()
    facts["quarterly net income bn"] = q_net.round(3).to_dict()
    facts["revenue bn"] = revenue.round(3).to_dict()
    facts["gross margin %"] = (gross / revenue * 100).round(1).to_dict()
    facts["operating income bn"] = operating.round(3).to_dict()
    facts["shares m"] = shares.round(0).to_dict()

    # 2. inventory by quarter, 2019 to 2025
    inv_q = [c for c in q_inventory.index if "2019Q1" <= c <= "2025Q4"]
    out["pel-inventory"] = {
        "type": "bar",
        "title": "Inventory of Peloton",
        "subtitle": "Billions of US dollars at the end of each calendar quarter, 2019 to 2025",
        "note": [
            "Inventory as reported on the balance sheet, after the write-downs Peloton made for stock it did not expect to sell above cost. It includes Precor's stock from April 2021.",
            "It was $0.11 billion at the end of March 2019 and $1.54 billion at the end of December 2021.",
        ],
        "source": SOURCE,
        "x": inv_q,
        "series": [{"name": "Peloton", "data": values(q_inventory[inv_q], 3)}],
        "format": "number",
        "markers": [
            {"x": "2021Q2", "label": "Tread+ recall"},
            {"x": "2021Q4", "label": "Forecast cut"},
        ],
    }
    facts["quarterly inventory bn"] = q_inventory.round(3).to_dict()
    facts["inventory bn"] = inventory.round(3).to_dict()

    # 3. net income and free cash flow by financial year
    out["pel-losses"] = {
        "type": "bar",
        "title": "Net income and free cash flow of Peloton",
        "subtitle": "Billions of US dollars, financial years to 30 June, 2017 to 2025",
        "note": [
            "Free cash flow is the cash from operations minus capital spending. The year to June 2022 includes $182 million for writing off the goodwill of the bikes and treadmills business, inventory reserves and the costs of the restructuring announced in February 2022.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": "Net income", "data": values(net[years], 3)},
            {"name": "Free cash flow", "data": values(fcf[years], 3)},
        ],
        "format": "number",
        "markers": [{"x": "2022", "label": "Restructuring"}],
    }
    facts["net income bn"] = net.round(3).to_dict()
    facts["fcf bn"] = fcf.round(3).to_dict()
    facts["capex bn"] = capex.round(3).to_dict()
    facts["cash bn"] = cash.round(3).to_dict()
    facts["debt bn"] = debt.round(3).to_dict()
    facts["equity bn"] = equity.round(3).to_dict()
    facts["net loss 2022-2025 bn"] = round(float(net[["2022", "2023", "2024", "2025"]].sum()), 2)

    # 4. share price against the S&P 500, first close (26 September 2019) = 100
    p = toolkit(["PTON"], key, "2019-09-01", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"][["PTON", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    rebased = rebase(close, "2019-09-26")
    short = rebased.loc[:"2022-12-30"]
    w = weekly(rebased)
    names = {"PTON": "Peloton", "Benchmark": "S&P 500"}
    out["pel-price"] = {
        "type": "tabs",
        "title": "Share price of Peloton against the S&P 500",
        "subtitle": "Daily close, 26 September 2019 = 100, log scale, 2019 to 2022 and 2019 to 2025",
        "note": [
            "Peloton listed on 26 September 2019 at $29 a share and closed its first day at $25.76, which is set to 100. Prices are without dividends; Peloton paid none.",
            "The scale is logarithmic, so a halving looks the same size at every level. The long tab shows the last close of each week.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2019 to 2022", "log": True, "x": list(short.index), "series": [
                {"name": names[c], "data": values(short[c], 1)} for c in ["PTON", "Benchmark"]
            ], "format": "number", "markers": [
                {"x": snap(short.index, "2021-01-13"), "label": "Record close"},
                {"x": snap(short.index, "2021-11-05"), "label": "Forecast cut"},
                {"x": snap(short.index, "2022-02-08"), "label": "New chief executive"},
            ]},
            {"type": "line", "label": "2019 to 2025", "log": True, "x": list(w.index), "series": [
                {"name": names[c], "data": values(w[c], 1)} for c in ["PTON", "Benchmark"]
            ], "format": "number"},
        ],
    }
    facts["close first day"] = close.loc["2019-09-26"].round(2).to_dict()
    facts["pton max"] = [close["PTON"].idxmax(), round(float(close["PTON"].max()), 2)]
    facts["pton min"] = [close["PTON"].idxmin(), round(float(close["PTON"].min()), 2)]
    daily = close["PTON"].pct_change() * 100
    facts["pton worst days %"] = daily.nsmallest(5).round(1).to_dict()
    for day in ["2019-12-31", "2020-03-16", "2020-12-31", "2021-01-13", "2021-05-05", "2021-11-04", "2021-11-05", "2021-12-31", "2022-02-08", "2022-12-30", "2023-12-29", "2024-12-31", "2025-12-31"]:
        d = snap(close.index, day)
        facts[f"close {d}"] = close.loc[d].round(2).to_dict()
        facts[f"rebased {d}"] = rebased.loc[d].round(1).to_dict()

    # 5. Then and Now: Target against the S&P 500, 31 December 2021 = 100
    t = toolkit(["TGT"], key, "2021-12-01", "2025-12-31", benchmark_ticker="^GSPC")
    tc = t.get_historical_data()["Close"][["TGT", "Benchmark"]].astype(float)
    tc.index = tc.index.astype(str)
    tr = rebase(tc, "2021-12-31").loc[:"2023-12-29"]
    tq = toolkit(["TGT"], key, "2019-01-01", "2023-12-31", quarterly=True)
    t_inc = tq.get_income_statement()
    t_bs = tq.get_balance_sheet_statement()
    t_rev = row(t_inc, "Revenue") / 1e9
    t_op = row(t_inc, "Operating Income") / 1e9
    t_inv = row(t_bs, "Inventory") / 1e9
    out["pel-then-now"] = {
        "type": "line",
        "title": "Share price of Target against the S&P 500",
        "subtitle": "Daily close, 31 December 2021 = 100, 2022 to 2023",
        "note": [
            "Closing prices without dividends.",
            "Target's inventory was $15.1 billion at the end of April 2022, against $10.5 billion a year earlier. Its operating margin, the part of revenue left after the costs of running the business, was 1.2% in the quarter to July 2022, against 9.8% a year earlier.",
        ],
        "source": PRICES,
        "x": list(tr.index),
        "series": [
            {"name": "Target", "data": values(tr["TGT"], 1)},
            {"name": "S&P 500", "data": values(tr["Benchmark"], 1)},
        ],
        "format": "number",
        "markers": [{"x": snap(tr.index, "2022-05-18"), "label": "First-quarter results"}],
    }
    facts["tgt close 31 Dec 2021"] = tc.loc["2021-12-31"].round(2).to_dict()
    facts["tgt worst days %"] = (tc["TGT"].pct_change() * 100).loc[:"2023-12-29"].nsmallest(3).round(1).to_dict()
    for day in ["2022-05-17", "2022-05-18", "2022-12-30", "2023-10-06", "2023-12-29"]:
        d = snap(tr.index, day)
        facts[f"tgt rebased {d}"] = tr.loc[d].round(1).to_dict()
    facts["tgt quarterly revenue bn"] = t_rev.round(2).to_dict()
    facts["tgt quarterly operating margin %"] = (t_op / t_rev * 100).round(1).to_dict()
    facts["tgt quarterly inventory bn"] = t_inv.round(2).to_dict()
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

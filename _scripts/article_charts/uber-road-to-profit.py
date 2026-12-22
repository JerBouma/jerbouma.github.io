"""The charts of /articles/uber-road-to-profit.

Writes assets/data/article-charts/uber-road-to-profit.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/uber-road-to-profit.py

Uber Technologies (UBER) reports by calendar year. Its revenue by business comes from the
Toolkit's product segmentation: 2019 uses the old names Rides and Eats, which Uber renamed
Mobility and Delivery in 2020. Net income is the income attributable to Uber
("Net Income before Deductions" in FinancialModelingPrep's layout, which matches the releases).
The share price is set to 100 at the $45 listing price and the S&P 500 (^GSPC) at its close of
9 May 2019, as in /articles/facebook-ipo-2012. DoorDash (DASH) is the Then and Now.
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

SLUG = "uber-road-to-profit"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"


def values(series, digits: int = 3) -> list:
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


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # yearly accounts
    y = toolkit(["UBER"], key, "2016-01-01", "2025-12-31")
    inc = y.get_income_statement()
    cf = y.get_cash_flow_statement()
    bs = y.get_balance_sheet_statement()
    revenue = row(inc, "Revenue") / 1e9
    operating = row(inc, "Operating Income") / 1e9
    net = row(inc, "Net Income before Deductions") / 1e9
    tax = row(inc, "Income Tax Expense") / 1e9
    fcf = row(cf, "Free Cash Flow") / 1e9
    sbc = row(cf, "Stock Based Compensation") / 1e9
    buybacks = -row(cf, "Common Stock Purchased") / 1e9
    debt = row(bs, "Total Debt") / 1e9
    cash = row(bs, "Cash and Short Term Investments") / 1e9
    years = [str(i) for i in range(2016, 2026)]
    short = [str(i) for i in range(2016, 2024)]

    # 1. operating income by year, 2016 to 2023 and 2016 to 2025
    out["ubp-operating"] = {
        "type": "tabs",
        "title": "Operating income of Uber",
        "subtitle": "Billions of US dollars, by year",
        "note": [
            "Operating income is revenue minus the costs of running the business (drivers' and couriers' pay where Uber books it as a cost, marketing, technology, offices and share-based pay), before interest, tax and gains or losses on Uber's stakes in other companies.",
            "The loss of 2019 includes about $4.6 billion of share-based pay, most of it for share awards that vested when Uber listed in May 2019.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "2016 to 2023", "x": short, "series": [
                {"name": "Operating income", "data": values(operating[short])},
            ], "format": "number", "markers": [
                {"x": "2017", "label": "New chief executive"},
                {"x": "2019", "label": "Listing"},
                {"x": "2023", "label": "First operating profit"},
            ]},
            {"type": "bar", "label": "2016 to 2025", "x": years, "series": [
                {"name": "Operating income", "data": values(operating[years])},
            ], "format": "number", "markers": [
                {"x": "2019", "label": "Listing"},
                {"x": "2023", "label": "First operating profit"},
            ]},
        ],
    }
    facts["revenue bn"] = revenue.round(3).to_dict()
    facts["operating income bn"] = operating.round(3).to_dict()
    facts["operating margin %"] = (operating / revenue * 100).round(1).to_dict()
    facts["operating loss 2016-2022 bn"] = round(float(operating[[str(i) for i in range(2016, 2023)]].sum()), 2)
    facts["sbc bn"] = sbc.round(3).to_dict()

    # 2. revenue by business, 2019 to 2023
    seg = y.get_revenue_product_segmentation().astype(float) / 1e9
    seg.columns = seg.columns.astype(str)
    if isinstance(seg.index, pd.MultiIndex):
        seg = seg.loc["UBER"]
    seg_years = [str(i) for i in range(2019, 2024)]
    mobility = seg.loc["Mobility"].fillna(0) + seg.loc["Rides"].fillna(0)
    delivery = seg.loc["Delivery"].fillna(0) + seg.loc["Eats"].fillna(0)
    freight = seg.loc["Freight"].fillna(0)
    other = seg.drop(["Mobility", "Rides", "Delivery", "Eats", "Freight"]).fillna(0).sum()
    out["ubp-segments"] = {
        "type": "bar",
        "stack": True,
        "title": "Revenue of Uber by business",
        "subtitle": "Billions of US dollars, by year, 2019 to 2023",
        "note": [
            "Uber renamed Rides as Mobility and Eats as Delivery in 2020. Other is the self-driving unit and smaller projects, which Uber sold or closed in 2020.",
            "From the spring of 2022 Uber's rides in the United Kingdom are booked at the full fare paid by the rider, with the driver's pay as a cost, after a change in how the business there is run. That adds to Mobility revenue from 2022 without more rides. Freight grew in 2022 after the purchase of Transplace in November 2021.",
        ],
        "source": SOURCE,
        "x": seg_years,
        "series": [
            {"name": "Mobility", "data": values(mobility[seg_years], 2)},
            {"name": "Delivery", "data": values(delivery[seg_years], 2)},
            {"name": "Freight", "data": values(freight[seg_years], 2)},
            {"name": "Other", "data": values(other[seg_years], 2)},
        ],
        "format": "number",
        "markers": [{"x": "2020", "label": "Pandemic"}],
    }
    facts["mobility bn"] = mobility.round(2).to_dict()
    facts["delivery bn"] = delivery.round(2).to_dict()
    facts["freight bn"] = freight.round(2).to_dict()

    # 3. operating income by quarter, 2019 to 2023
    q = toolkit(["UBER"], key, "2019-01-01", "2023-12-31", quarterly=True)
    q_inc = q.get_income_statement()
    q_op = row(q_inc, "Operating Income") / 1e9
    q_rev = row(q_inc, "Revenue") / 1e9
    quarters = [c for c in q_op.index if "2019Q1" <= c <= "2023Q4"]
    out["ubp-quarters"] = {
        "type": "bar",
        "title": "Operating income of Uber by quarter",
        "subtitle": "Billions of US dollars, 2019 to 2023",
        "note": [
            "The loss of the second quarter of 2019, about $5.5 billion, is mostly share-based pay for awards that vested at the listing in May 2019.",
        ],
        "source": SOURCE,
        "x": quarters,
        "series": [{"name": "Operating income", "data": values(q_op[quarters])}],
        "format": "number",
        "markers": [
            {"x": "2020Q2", "label": "Lockdowns"},
            {"x": "2022Q2", "label": "Cost memo"},
            {"x": "2023Q2", "label": "First operating profit"},
        ],
    }
    facts["quarterly operating income bn"] = q_op.round(3).to_dict()
    facts["quarterly revenue bn"] = q_rev.round(3).to_dict()

    # 4. net income and free cash flow by year
    out["ubp-cash"] = {
        "type": "bar",
        "title": "Net income and free cash flow of Uber",
        "subtitle": "Billions of US dollars, by year",
        "note": [
            "Net income is the income attributable to Uber. It includes gains and losses on its stakes in other companies (Didi, Grab, Aurora and others), which swung it by billions in 2018, 2021 and 2022, and in 2024 and 2025 a tax benefit, when Uber began to count on using its past losses against future tax.",
            "Free cash flow is the cash from operations minus capital spending. It is higher than operating income from 2022 because share-based pay, about $1.8 billion a year, is a cost in the accounts but is not paid in cash.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": "Net income", "data": values(net[years])},
            {"name": "Free cash flow", "data": values(fcf[years])},
        ],
        "format": "number",
        "markers": [
            {"x": "2022", "label": "Losses on stakes"},
            {"x": "2024", "label": "Tax benefit"},
        ],
    }
    facts["net income bn"] = net.round(3).to_dict()
    facts["tax bn"] = tax.round(3).to_dict()
    facts["fcf bn"] = fcf.round(3).to_dict()
    facts["buybacks bn"] = buybacks.round(3).to_dict()
    facts["debt bn"] = debt.round(3).to_dict()
    facts["cash bn"] = cash.round(3).to_dict()

    # 5. share price against the S&P 500, listing price $45 = 100, S&P 500 on 9 May 2019 = 100
    p = toolkit(["UBER"], key, "2019-05-01", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"][["UBER", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    uber = close["UBER"].loc["2019-05-10":].dropna() / 45 * 100
    spx = close["Benchmark"].loc["2019-05-09":] / close.loc["2019-05-09", "Benchmark"] * 100
    rebased = pd.DataFrame({"UBER": uber, "Benchmark": spx}).loc["2019-05-09":]
    to_2023 = rebased.loc[:"2023-12-29"]
    w = weekly(rebased)
    names = {"UBER": "Uber", "Benchmark": "S&P 500"}
    out["ubp-price"] = {
        "type": "tabs",
        "title": "Share price of Uber against the S&P 500",
        "subtitle": "Daily close, listing price of $45 = 100",
        "note": [
            "Uber is set to 100 at its listing price of $45 and the S&P 500 at its close of 9 May 2019, the day before Uber's first day of trading. Prices are without dividends; Uber paid none.",
            "The long tab shows the last close of each week.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2019 to 2023", "x": list(to_2023.index), "series": [
                {"name": names[c], "data": values(to_2023[c], 1)} for c in ["UBER", "Benchmark"]
            ], "format": "number", "markers": [
                {"x": snap(to_2023.index, "2020-03-18"), "label": "Pandemic low"},
                {"x": snap(to_2023.index, "2023-08-01"), "label": "First operating profit"},
            ]},
            {"type": "line", "label": "2019 to 2025", "x": list(w.index), "series": [
                {"name": names[c], "data": values(w[c], 1)} for c in ["UBER", "Benchmark"]
            ], "format": "number"},
        ],
    }
    u = close["UBER"].dropna()
    facts["uber first close"] = round(float(u.iloc[0]), 2)
    facts["uber min"] = [u.idxmin(), round(float(u.min()), 2)]
    facts["uber max"] = [u.idxmax(), round(float(u.max()), 2)]
    facts["share of days below 45 to 2023"] = round(float((u.loc[:"2023-12-31"] < 45).mean()), 3)
    facts["last close below 45"] = u[u < 45].index[-1]
    daily = u.pct_change() * 100
    facts["uber best days %"] = daily.nlargest(5).round(1).to_dict()
    for day in ["2019-12-31", "2020-03-18", "2021-02-10", "2022-06-30", "2022-12-30", "2023-08-01", "2023-12-29", "2024-12-31", "2025-12-31"]:
        d = snap(close.index, day)
        facts[f"close {d}"] = close.loc[d].round(2).to_dict()
        facts[f"rebased {d}"] = rebased.loc[d].round(1).to_dict()

    # 6. Then and Now: DoorDash operating income and free cash flow, 2019 to 2025
    d = toolkit(["DASH"], key, "2018-01-01", "2025-12-31")
    d_inc = d.get_income_statement()
    d_cf = d.get_cash_flow_statement()
    d_rev = row(d_inc, "Revenue") / 1e9
    d_op = row(d_inc, "Operating Income") / 1e9
    d_net = row(d_inc, "Net Income before Deductions") / 1e9
    d_fcf = row(d_cf, "Free Cash Flow") / 1e9
    d_sbc = row(d_cf, "Stock Based Compensation") / 1e9
    d_years = [str(i) for i in range(2019, 2026)]
    out["ubp-then-now"] = {
        "type": "bar",
        "title": "Operating income and free cash flow of DoorDash",
        "subtitle": "Billions of US dollars, by year, 2019 to 2025",
        "note": [
            "DoorDash listed on the New York Stock Exchange in December 2020. Free cash flow is the cash from operations minus capital spending; share-based pay, about $1.1 billion a year from 2023, is a cost in operating income but not a cash payment.",
        ],
        "source": SOURCE,
        "x": d_years,
        "series": [
            {"name": "Operating income", "data": values(d_op[d_years])},
            {"name": "Free cash flow", "data": values(d_fcf[d_years])},
        ],
        "format": "number",
        "markers": [{"x": "2020", "label": "Listing"}, {"x": "2025", "label": "First operating profit"}],
    }
    facts["dash revenue bn"] = d_rev.round(3).to_dict()
    facts["dash operating bn"] = d_op.round(3).to_dict()
    facts["dash operating margin %"] = (d_op / d_rev * 100).round(1).to_dict()
    facts["dash net bn"] = d_net.round(3).to_dict()
    facts["dash fcf bn"] = d_fcf.round(3).to_dict()
    facts["dash sbc bn"] = d_sbc.round(3).to_dict()
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

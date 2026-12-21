"""The charts of /articles/moderna-covid-vaccine.

Writes assets/data/article-charts/moderna-covid-vaccine.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/moderna-covid-vaccine.py

Moderna's (MRNA) financial year is the calendar year. The share price is set against the S&P 500
(^GSPC) from Moderna's first close on 7 December 2018. ZIM Integrated Shipping Services (ZIM),
its net income and the dividends it paid, is the Then and Now.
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

SLUG = "moderna-covid-vaccine"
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
    q = toolkit(["MRNA"], key, "2019-01-01", "2025-12-31", quarterly=True)
    q_inc = q.get_income_statement()
    q_revenue = row(q_inc, "Revenue") / 1e9
    q_net = row(q_inc, "Net Income") / 1e9

    y = toolkit(["MRNA"], key, "2016-01-01", "2025-12-31")
    inc = y.get_income_statement()
    bs = y.get_balance_sheet_statement()
    cf = y.get_cash_flow_statement()
    revenue = row(inc, "Revenue") / 1e9
    cogs = row(inc, "Cost of Goods Sold") / 1e9
    gross = row(inc, "Gross Profit") / 1e9
    rnd = row(inc, "Research and Development Expenses") / 1e9
    operating = row(inc, "Operating Income") / 1e9
    net = row(inc, "Net Income") / 1e9
    shares = row(inc, "Weighted Average Shares") / 1e6
    buybacks = -row(cf, "Common Stock Purchased") / 1e9
    buybacks = buybacks.clip(lower=0)  # a few small net receipts before 2021 count as no buyback
    fcf = row(cf, "Free Cash Flow") / 1e9
    ocf = row(cf, "Cash Flow from Operations") / 1e9
    capex = -row(cf, "Capital Expenditure") / 1e9
    cash = (row(bs, "Cash and Short Term Investments") + row(bs, "Long Term Investments")) / 1e9
    inventory = row(bs, "Inventory") / 1e9
    years = [str(i) for i in range(2016, 2026)]

    # 1. revenue, by quarter 2019 to 2025 and by year 2016 to 2025
    quarters = [c for c in q_revenue.index if "2019Q1" <= c <= "2025Q4"]
    out["mrn-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Moderna",
        "subtitle": "Billions of US dollars, by quarter 2019 to 2025 and by year 2016 to 2025",
        "note": [
            "Until 2020 Moderna had no product on sale: its revenue came from research grants and from partners who paid for joint work on its medicines. From 2021 almost all of it is sales of its COVID-19 vaccine, and from 2024 also of its RSV vaccine.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "By quarter, 2019 to 2025", "x": quarters, "series": [
                {"name": "Moderna", "data": values(q_revenue[quarters], 3)},
            ], "format": "number", "markers": [
                {"x": "2020Q4", "label": "Vaccine cleared"},
                {"x": "2021Q4", "label": "Record quarter"},
            ]},
            {"type": "bar", "label": "By year, 2016 to 2025", "x": years, "series": [
                {"name": "Moderna", "data": values(revenue[years], 2)},
            ], "format": "number"},
        ],
    }
    facts["quarterly revenue bn"] = q_revenue.round(3).to_dict()
    facts["quarterly net income bn"] = q_net.round(3).to_dict()
    facts["revenue bn"] = revenue.round(3).to_dict()

    # 2. net income by year, and the gross margin from 2021
    margin = (gross / revenue * 100)
    m_years = [str(i) for i in range(2021, 2026)]
    out["mrn-profit"] = {
        "type": "tabs",
        "title": "Net income and gross margin of Moderna",
        "subtitle": "Net income in billions of US dollars, 2016 to 2025; gross margin in % of revenue, 2021 to 2025",
        "note": [
            "Gross margin is revenue minus the cost of making what was sold, as a share of revenue. It is shown from 2021, when Moderna started to sell its vaccine; before that its revenue was grants and payments from partners.",
            "The cost of goods sold includes write-downs of doses that could not be sold and the cost of manufacturing capacity that was not used.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Net income, 2016 to 2025", "x": years, "series": [
                {"name": "Net income", "data": values(net[years], 3)},
            ], "format": "number"},
            {"type": "bar", "label": "Gross margin, 2021 to 2025", "x": m_years, "series": [
                {"name": "Gross margin", "data": values(margin[m_years], 1)},
            ], "format": "percent"},
        ],
    }
    facts["net income bn"] = net.round(3).to_dict()
    facts["gross margin %"] = margin.round(1).to_dict()
    facts["cogs bn"] = cogs.round(3).to_dict()
    facts["operating income bn"] = operating.round(3).to_dict()
    facts["net income 2021+2022 bn"] = round(float(net[["2021", "2022"]].sum()), 2)
    facts["net income 2023-2025 bn"] = round(float(net[["2023", "2024", "2025"]].sum()), 2)
    facts["net income before 2021 bn"] = round(float(net[[c for c in net.index if c < "2021"]].sum()), 2)
    facts["inventory bn"] = inventory.round(3).to_dict()

    # 3. where the money went: research, buybacks, and cash and investments
    s_years = [str(i) for i in range(2019, 2026)]
    out["mrn-spending"] = {
        "type": "tabs",
        "title": "Research spending, buybacks and cash of Moderna",
        "subtitle": "Billions of US dollars, 2019 to 2025",
        "note": [
            "Buybacks are the cash Moderna paid for its own shares in each year. Cash and investments is cash, short-term investments and long-term investments at the end of each year.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Research and buybacks", "x": s_years, "series": [
                {"name": "Research and development", "data": values(rnd[s_years], 3)},
                {"name": "Buybacks", "data": values(buybacks[s_years], 3)},
            ], "format": "number"},
            {"type": "bar", "label": "Cash and investments", "x": s_years, "series": [
                {"name": "Cash and investments", "data": values(cash[s_years], 2)},
            ], "format": "number"},
        ],
    }
    facts["rnd bn"] = rnd.round(3).to_dict()
    facts["buybacks bn"] = buybacks.round(3).to_dict()
    facts["buybacks 2021-2023 bn"] = round(float(buybacks[["2021", "2022", "2023"]].sum()), 2)
    facts["rnd 2021-2025 bn"] = round(float(rnd[["2021", "2022", "2023", "2024", "2025"]].sum()), 2)
    facts["cash and investments bn"] = cash.round(2).to_dict()
    facts["fcf bn"] = fcf.round(3).to_dict()
    facts["ocf bn"] = ocf.round(3).to_dict()
    facts["capex bn"] = capex.round(3).to_dict()
    facts["shares m"] = shares.round(0).to_dict()

    # 4. share price against the S&P 500, first close (7 December 2018) = 100
    p = toolkit(["MRNA"], key, "2018-12-01", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"][["MRNA", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    rebased = rebase(close, "2018-12-07")
    short = rebased.loc[:"2021-12-31"]
    w = weekly(rebased)
    names = {"MRNA": "Moderna", "Benchmark": "S&P 500"}
    out["mrn-price"] = {
        "type": "tabs",
        "title": "Share price of Moderna against the S&P 500",
        "subtitle": "Daily close, 7 December 2018 = 100, log scale, 2018 to 2021 and 2018 to 2025",
        "note": [
            "Moderna listed on 7 December 2018 at $23 a share and closed its first day at $18.60, which is set to 100. Prices are without dividends; Moderna paid none.",
            "The scale is logarithmic, so a doubling looks the same size at every level. The long tab shows the last close of each week.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2018 to 2021", "log": True, "x": list(short.index), "series": [
                {"name": names[c], "data": values(short[c], 1)} for c in ["MRNA", "Benchmark"]
            ], "format": "number", "markers": [
                {"x": snap(short.index, "2020-12-18"), "label": "Vaccine cleared"},
                {"x": snap(short.index, "2021-08-09"), "label": "Record close"},
            ]},
            {"type": "line", "label": "2018 to 2025", "log": True, "x": list(w.index), "series": [
                {"name": names[c], "data": values(w[c], 1)} for c in ["MRNA", "Benchmark"]
            ], "format": "number", "markers": [
                {"x": snap(w.index, "2021-08-09"), "label": "Record close"},
            ]},
        ],
    }
    facts["close first day"] = close.loc["2018-12-07"].round(2).to_dict()
    facts["mrna max"] = [close["MRNA"].idxmax(), round(float(close["MRNA"].max()), 2)]
    pre = close["MRNA"].loc[:"2020-01-31"]
    facts["mrna min before 2020-02"] = [pre.idxmin(), round(float(pre.min()), 2)]
    yr = close["MRNA"].groupby(close.index.str[:4])
    facts["mrna yearly low/high"] = {k: [round(float(v.min()), 2), round(float(v.max()), 2)] for k, v in yr}
    daily = close["MRNA"].pct_change() * 100
    facts["mrna worst days %"] = daily.nsmallest(5).round(1).to_dict()
    for day in ["2019-12-31", "2020-12-17", "2020-12-18", "2020-12-31", "2021-08-09", "2021-12-31", "2022-12-30", "2023-12-29", "2024-12-31", "2025-12-31"]:
        d = snap(close.index, day)
        facts[f"close {d}"] = close.loc[d].round(2).to_dict()
        facts[f"rebased {d}"] = rebased.loc[d].round(1).to_dict()
    facts["fall from record to 2025-12-31 %"] = round(float(close["MRNA"].loc["2025-12-31"] / close["MRNA"].max() * 100 - 100), 1)
    # market value at the record, shares of 2021
    facts["market value at record bn"] = round(float(close["MRNA"].max() * shares["2021"] / 1e3), 0)
    facts["market value end 2025 bn"] = round(float(close["MRNA"].loc["2025-12-31"] * shares["2025"] / 1e3), 1)

    # 5. Then and Now: ZIM's net income and the dividends it paid, 2020 to 2023
    z = toolkit(["ZIM"], key, "2018-01-01", "2025-12-31")
    z_inc = z.get_income_statement()
    z_cf = z.get_cash_flow_statement()
    z_bs = z.get_balance_sheet_statement()
    z_rev = row(z_inc, "Revenue") / 1e9
    z_net = row(z_inc, "Net Income") / 1e9
    z_div = -row(z_cf, "Dividends Paid") / 1e9
    z_years = [str(i) for i in range(2019, 2024)]
    out["mrn-then-now"] = {
        "type": "bar",
        "title": "Net income and dividends paid of ZIM",
        "subtitle": "Billions of US dollars, 2019 to 2023",
        "note": [
            "Dividends paid is the cash ZIM paid to its shareholders in each year. Most of the 2022 payment was a special dividend of $17 a share, paid in April 2022.",
            "The loss of 2023 includes a non-cash impairment of about $2 billion on the value of its assets.",
        ],
        "source": SOURCE,
        "x": z_years,
        "series": [
            {"name": "Net income", "data": values(z_net[z_years], 3)},
            {"name": "Dividends paid", "data": values(z_div[z_years], 3)},
        ],
        "format": "number",
    }
    facts["zim revenue bn"] = z_rev.round(2).to_dict()
    facts["zim net income bn"] = z_net.round(3).to_dict()
    facts["zim dividends paid bn"] = z_div.round(3).to_dict()
    facts["zim dividends 2021-2023 bn"] = round(float(z_div[["2021", "2022", "2023"]].sum()), 2)
    facts["zim net income 2021-2022 bn"] = round(float(z_net[["2021", "2022"]].sum()), 2)
    facts["zim debt bn"] = (row(z_bs, "Total Debt") / 1e9).round(2).to_dict()
    zp = toolkit(["ZIM"], key, "2021-01-01", "2023-12-31").get_historical_data()
    zc = zp["Close"]["ZIM"].astype(float).dropna()
    zc.index = zc.index.astype(str)
    zd = zp["Dividends"]["ZIM"].astype(float)
    zd.index = zd.index.astype(str)
    facts["zim first close"] = [zc.index[0], round(float(zc.iloc[0]), 2)]
    facts["zim max close"] = [zc.idxmax(), round(float(zc.max()), 2)]
    facts["zim close 2023-12-29"] = round(float(zc.loc["2023-12-29"]), 2)
    facts["zim dividends per share to 2023"] = round(float(zd.loc[:"2023-12-31"].sum()), 2)
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

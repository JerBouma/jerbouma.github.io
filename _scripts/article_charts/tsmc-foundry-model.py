"""The charts of /articles/tsmc-foundry-model.

Writes assets/data/article-charts/tsmc-foundry-model.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/tsmc-foundry-model.py

Taiwan Semiconductor Manufacturing (TSMC, 2330.TW) in Taiwan dollars: revenue, gross and
operating margins and capital spending as a share of revenue from 1997, its revenue and capital
spending in US dollars against Intel (INTC) from 2006, and its share price against the TAIEX
(^TWII). GlobalFoundries (GFS) against TSMC after GlobalFoundries stopped its 7 nanometer work in
August 2018 is the Then and Now.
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

SLUG = "tsmc-foundry-model"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    kwargs.setdefault("convert_currency", False)
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def snap(index, day):
    return next(d for d in index if d >= day)


def yearly(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.T.astype(float)
    frame.index = [str(i) for i in frame.index]
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # yearly accounts of TSMC in Taiwan dollars, years to 31 December
    s = toolkit(["2330.TW"], key, "1996-01-01", "2025-12-31")
    inc = yearly(s.get_income_statement())
    cf = yearly(s.get_cash_flow_statement())
    years = [str(y) for y in range(1997, 2025)]
    long_years = [str(y) for y in range(1997, 2026)]

    # 1. revenue, billions of Taiwan dollars, 1997 to 2024 and 1997 to 2025
    revenue = inc["Revenue"].loc[long_years] / 1e9
    rev_marks = [{"x": "2001", "label": "Dot-com bust"}, {"x": "2009", "label": "Chang returns"}]
    out["tsm-revenue"] = {
        "type": "tabs",
        "title": "Revenue of TSMC",
        "subtitle": "Yearly, billions of Taiwan dollars, log scale",
        "note": [
            "TSMC's year ends on 31 December. Revenue is in Taiwan dollars, the currency TSMC reports in, and is not adjusted for inflation.",
            "The scale is logarithmic, so equal distances are equal percentage changes. Revenue more than doubled in 2000, the year TSMC took over two Taiwanese chipmakers, WSMC and TSMC-Acer.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "1997 to 2024", "x": years, "series": [{"name": "Revenue", "data": values(revenue.loc[years], 1)}], "format": "number", "log": True, "markers": rev_marks},
            {"type": "line", "label": "1997 to 2025", "x": long_years, "series": [{"name": "Revenue", "data": values(revenue, 1)}], "format": "number", "log": True, "markers": rev_marks},
        ],
    }
    facts["revenue bn TWD"] = revenue.round(1).to_dict()
    facts["revenue 2024/1997 x"] = round(float(revenue["2024"] / revenue["1997"]), 1)
    facts["revenue 2025/1997 x"] = round(float(revenue["2025"] / revenue["1997"]), 1)

    # 2. gross and operating margin, 1997 to 2024 and 1997 to 2025
    gross = inc["Gross Profit"] / inc["Revenue"]
    op = inc["Operating Income"] / inc["Revenue"]
    m_marks = [{"x": "2001", "label": "Dot-com bust"}]
    out["tsm-margin"] = {
        "type": "tabs",
        "title": "Gross and operating margin of TSMC",
        "subtitle": "Profit as a share of revenue, yearly",
        "note": [
            "The gross margin is revenue minus the cost of making the chips, divided by revenue. The operating margin also takes off research, selling and administration, before interest and tax.",
            "Taiwanese companies have booked employee bonuses as a cost since 2008, so the margins before 2008 are a little higher than they would be under the later rules.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "1997 to 2024", "x": years, "series": [
                {"name": "Gross margin", "data": values(gross.loc[years])},
                {"name": "Operating margin", "data": values(op.loc[years])},
            ], "format": "percent", "min": 0, "markers": m_marks},
            {"type": "line", "label": "1997 to 2025", "x": long_years, "series": [
                {"name": "Gross margin", "data": values(gross.loc[long_years])},
                {"name": "Operating margin", "data": values(op.loc[long_years])},
            ], "format": "percent", "min": 0, "markers": m_marks},
        ],
    }
    facts["gross margin %"] = (gross.loc[long_years] * 100).round(1).to_dict()
    facts["op margin %"] = (op.loc[long_years] * 100).round(1).to_dict()

    # 3. capital spending as a share of revenue; 2003 is missing in the data
    capex = -cf["Capital Expenditure"].loc[long_years] / 1e9
    capex.loc["2003"] = float("nan")
    ocf = cf["Operating Cash Flow"].loc[long_years] / 1e9
    share = capex / revenue
    out["tsm-capex"] = {
        "type": "bar",
        "title": "Capital spending of TSMC as a share of revenue",
        "subtitle": "Yearly, 1997 to 2025",
        "note": [
            "Capital spending is the cash paid for factories and machines in the year, from the cash flow statement, divided by the year's revenue. The data has no figure for 2003, which is left blank.",
            "In 2010 TSMC spent 189 billion Taiwan dollars on factories and machines, more than twice the 88 billion of 2009. Cash from its operations was larger than the spending in every year from 2001 for which the data has a figure.",
        ],
        "source": SOURCE,
        "x": long_years,
        "series": [{"name": "Capital spending / revenue", "data": values(share)}],
        "format": "percent",
        "markers": [{"x": "2001", "label": "Dot-com bust"}, {"x": "2009", "label": "Chang returns"}],
    }
    facts["capex bn TWD"] = capex.round(1).to_dict()
    facts["capex/revenue %"] = (share * 100).round(1).to_dict()
    facts["ocf bn TWD"] = ocf.round(1).to_dict()
    facts["ocf - capex"] = (ocf - capex).round(1).to_dict()

    # 4. revenue and capital spending in US dollars against Intel, 2006 to 2025
    u = toolkit(["TSM", "INTC"], key, "2005-01-01", "2025-12-31", convert_currency=True)
    ui = u.get_income_statement()
    uc = u.get_cash_flow_statement()
    us_years = [str(y) for y in range(2006, 2026)]
    rev_us = pd.DataFrame({
        "TSMC": yearly(ui.loc["TSM"])["Revenue"],
        "Intel": yearly(ui.loc["INTC"])["Revenue"],
    }).reindex(us_years) / 1e9
    capex_us = -pd.DataFrame({
        "TSMC": yearly(uc.loc["TSM"])["Capital Expenditure"],
        "Intel": yearly(uc.loc["INTC"])["Capital Expenditure"],
    }).reindex(us_years) / 1e9
    out["tsm-intel"] = {
        "type": "tabs",
        "title": "Revenue and capital spending of TSMC and Intel",
        "subtitle": "Yearly, billions of US dollars, 2006 to 2025",
        "note": [
            "TSMC reports in Taiwan dollars; its figures are converted to US dollars at the exchange rate of each year. Intel's year ends on the last Saturday of December, TSMC's on 31 December.",
            "Capital spending is the cash paid for factories and machines in the year, from the cash flow statement.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "Revenue", "x": us_years, "series": [
                {"name": "Intel", "data": values(rev_us["Intel"], 1)},
                {"name": "TSMC", "data": values(rev_us["TSMC"], 1)},
            ], "format": "number", "min": 0},
            {"type": "line", "label": "Capital spending", "x": us_years, "series": [
                {"name": "Intel", "data": values(capex_us["Intel"], 1)},
                {"name": "TSMC", "data": values(capex_us["TSMC"], 1)},
            ], "format": "number", "min": 0},
        ],
    }
    facts["revenue USD bn"] = rev_us.round(1).to_dict()
    facts["capex USD bn"] = capex_us.round(1).to_dict()

    # 5. share price against the TAIEX
    p = toolkit(["2330.TW"], key, "1994-01-01", "2025-12-31", benchmark_ticker="^TWII")
    close = p.get_historical_data()["Close"][["2330.TW", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    close = close.dropna()
    start = close.index[0]
    rebased = close / close.iloc[0] * 100
    rebased.columns = ["TSMC", "TAIEX"]
    short = weekly(rebased.loc[:"2024-12-31"])
    long = weekly(rebased)
    for frame in (short, long):
        if start not in frame.index:
            frame.loc[start] = rebased.loc[start]
    short, long = short.sort_index(), long.sort_index()
    pm = [{"x": snap(short.index, "2001-01-01"), "label": "Dot-com bust"}, {"x": snap(short.index, "2009-06-12"), "label": "Chang returns"}]
    out["tsm-price"] = {
        "type": "tabs",
        "title": "Share price of TSMC against the TAIEX",
        "subtitle": f"Weekly closes, {pd.Timestamp(start).day} {pd.Timestamp(start):%B %Y} = 100, log scale",
        "note": [
            "Both lines are set to 100 at the first close in the data. TSMC is priced in Taiwan dollars on the Taiwan stock exchange; the TAIEX is the exchange's main index, and TSMC itself is a large part of it. Prices are adjusted for splits and dividends paid in shares, and leave out cash dividends.",
            "The scale is logarithmic, so equal distances are equal percentage changes. The chart shows the last close of each week.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "To 2024", "x": list(short.index), "series": [
                {"name": "TSMC", "data": values(short["TSMC"], 1)},
                {"name": "TAIEX", "data": values(short["TAIEX"], 1)},
            ], "format": "number", "log": True, "markers": pm},
            {"type": "line", "label": "To 2025", "x": list(long.index), "series": [
                {"name": "TSMC", "data": values(long["TSMC"], 1)},
                {"name": "TAIEX", "data": values(long["TAIEX"], 1)},
            ], "format": "number", "log": True, "markers": pm},
        ],
    }
    facts["price start"] = [start, close.iloc[0].round(2).to_dict()]
    for d in ["2000-12-29", "2001-12-31", "2008-12-31", "2009-06-12", "2019-12-31", "2024-12-31", "2025-12-31"]:
        i = snap(rebased.index, d)
        facts[f"price {d}"] = [i, rebased.loc[i].round(1).to_dict(), close.loc[i].round(2).to_dict()]
    facts["2000 peak to 2001/2 trough"] = [close["2330.TW"].loc["2000-01-01":"2000-12-31"].idxmax(), float(close["2330.TW"].loc["2000-01-01":"2000-12-31"].max()), close["2330.TW"].loc["2000-06-01":"2002-12-31"].idxmin(), float(close["2330.TW"].loc["2000-06-01":"2002-12-31"].min())]

    # 6. Then and Now: GlobalFoundries against TSMC, 2018 to 2025
    g = toolkit(["GFS", "TSM"], key, "2018-01-01", "2025-12-31", convert_currency=True)
    gi = g.get_income_statement()
    gc = g.get_cash_flow_statement()
    tn_years = [str(y) for y in range(2018, 2026)]
    gfi = yearly(gi.loc["GFS"]).reindex(tn_years)
    tsi = yearly(gi.loc["TSM"]).reindex(tn_years)
    gm = pd.DataFrame({"TSMC": tsi["Gross Profit"] / tsi["Revenue"], "GlobalFoundries": gfi["Gross Profit"] / gfi["Revenue"]})
    cx = -pd.DataFrame({"TSMC": yearly(gc.loc["TSM"])["Capital Expenditure"], "GlobalFoundries": yearly(gc.loc["GFS"])["Capital Expenditure"]}).reindex(tn_years) / 1e9
    out["tsm-then-now"] = {
        "type": "tabs",
        "title": "GlobalFoundries and TSMC",
        "subtitle": "Yearly, 2018 to 2025",
        "note": [
            "GlobalFoundries stopped its work on 7 nanometer chips in August 2018 and listed its shares in New York in October 2021; its accounts for 2018 to 2020 come from its listing documents. Both companies' years end on 31 December.",
            "The gross margin is revenue minus the cost of making the chips, divided by revenue. Capital spending is the cash paid for factories and machines in the year; TSMC's is converted from Taiwan dollars at the exchange rate of each year.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "Gross margin", "x": tn_years, "series": [
                {"name": "TSMC", "data": values(gm["TSMC"])},
                {"name": "GlobalFoundries", "data": values(gm["GlobalFoundries"])},
            ], "format": "percent"},
            {"type": "bar", "label": "Capital spending, billions of US dollars", "x": tn_years, "series": [
                {"name": "TSMC", "data": values(cx["TSMC"], 1)},
                {"name": "GlobalFoundries", "data": values(cx["GlobalFoundries"], 1)},
            ], "format": "number"},
        ],
    }
    facts["tn gross margin %"] = (gm * 100).round(1).to_dict()
    facts["tn capex USD bn"] = cx.round(2).to_dict()
    facts["gfs revenue USD bn"] = (gfi["Revenue"] / 1e9).round(2).to_dict()
    facts["gfs op margin %"] = (gfi["Operating Income"] / gfi["Revenue"] * 100).round(1).to_dict()
    gp = toolkit(["GFS"], key, "2021-10-28", "2025-12-31", benchmark_ticker="^GSPC").get_historical_data()["Close"].astype(float)
    gp.index = gp.index.astype(str)
    gp = gp.dropna()
    facts["gfs price"] = {d: [snap(gp.index, d), gp.loc[snap(gp.index, d)].round(2).to_dict()] for d in ["2021-10-28", "2024-12-31", "2025-12-31"]}
    facts["gfs max"] = [gp["GFS"].idxmax(), float(gp["GFS"].max())]
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

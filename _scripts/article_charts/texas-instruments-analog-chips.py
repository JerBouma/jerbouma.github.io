"""The charts of /articles/texas-instruments-analog-chips.

Writes assets/data/article-charts/texas-instruments-analog-chips.json and nothing else. Prices
and statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/texas-instruments-analog-chips.py

Texas Instruments (TXN) from calculators and home computers to analog chips: the share price
around its home computer exit of 1983, revenue for 1985 to 2015 with the mix from 2011, gross
and operating margin, capital spending and free cash flow, and the share price against the
S&P 500 (^GSPC) from 1985 to 2015 and to 2025. Infineon (IFX.DE) after Qimonda is the Then and
Now.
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

SLUG = "texas-instruments-analog-chips"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, progress_bar=False, **kwargs)


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def keep(frame: pd.DataFrame, full: pd.DataFrame, days: list) -> pd.DataFrame:
    for day in days:
        if day not in frame.index and day in full.index:
            frame = pd.concat([frame, full.loc[[day]]]).sort_index()
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. The home computer price war: Texas Instruments against the S&P 500, 1982 to 1984
    p = toolkit(["TXN"], key, "1980-01-02", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"][["TXN", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    names = {"TXN": "Texas Instruments", "Benchmark": "S&P 500"}
    early = close.loc["1981-12-31":"1984-12-31"]
    early = (early / early.loc["1981-12-31"] * 100).rename(columns=names)
    marks83 = [{"x": "1983-06-13", "label": "Loss warning"}, {"x": "1983-10-31", "label": "Exit"}]
    out["txn-1983"] = {
        "type": "line",
        "title": "Share price of Texas Instruments against the S&P 500",
        "subtitle": "Daily closing prices, 31 December 1981 = 100, 1982 to 1984",
        "note": [
            "Both lines are set to 100 at the close of 31 December 1981. Prices are adjusted for later share splits and leave out dividends; the S&P 500 is a price index.",
            "Texas Instruments warned in June 1983 of a second-quarter loss of about $100 million and announced its exit from home computers in the last week of October 1983. The markers sit on the trading day that each piece of news moved the shares: 13 June, when they fell 25%, and 31 October, when they rose 22%.",
        ],
        "source": PRICES,
        "x": list(early.index),
        "series": [{"name": n, "data": values(early[n], 1)} for n in ["Texas Instruments", "S&P 500"]],
        "format": "number",
        "markers": marks83,
    }
    ret = close.pct_change() * 100
    for d in ["1983-06-13", "1983-06-14", "1983-10-31"]:
        facts[f"return {d} %"] = ret.loc[d].round(1).to_dict()
    for d in ["1983-05-31", "1983-06-06", "1983-10-28", "1983-12-30", "1984-12-31"]:
        facts[f"early rebased {d}"] = early.loc[:d].iloc[-1].round(1).to_dict()
    facts["early TXN max"] = [early["Texas Instruments"].idxmax(), round(float(early["Texas Instruments"].max()), 1)]
    facts["1983 TXN low after June"] = [early["Texas Instruments"].loc["1983-06-13":"1983-12-31"].idxmin(), round(float(early["Texas Instruments"].loc["1983-06-13":"1983-12-31"].min()), 1)]

    # 2. Revenue 1985 to 2015 and the mix from 2011 to 2025
    s = toolkit(["TXN"], key, "1985-01-01", "2025-12-31")
    inc = s.get_income_statement().astype(float)
    inc.columns = [str(c) for c in inc.columns]
    cf = s.get_cash_flow_statement().astype(float)
    cf.columns = [str(c) for c in cf.columns]
    fy = [str(y) for y in range(1985, 2026)]
    revenue = inc.loc["Revenue", fy]
    seg = s.get_revenue_product_segmentation()
    seg = seg.loc["TXN"] if isinstance(seg.index, pd.MultiIndex) else seg
    seg = seg.astype(float)
    seg.columns = [str(c) for c in seg.columns]
    sy = [str(y) for y in range(2011, 2026)]
    mix = pd.DataFrame({
        "Analog": seg.loc["Analog", sy],
        "Embedded processing": seg.loc["Embedded Processing", sy],
        "Wireless": seg.loc["Reporting Segment Wireless", sy],
        "Other": seg.loc[[i for i in seg.index if i in ("All Other Segments", "Other")], sy].sum(min_count=1),
    })
    to2015 = [y for y in fy if y <= "2015"]
    ry = [y for y in to2015 if y >= "1994"]
    marks_rev = [
        {"x": "1998", "label": "Memory sold"},
        {"x": "2006", "label": "Sensors sold"},
        {"x": "2011", "label": "National Semiconductor"},
    ]
    out["txn-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Texas Instruments",
        "note": [
            "Calendar years. The chart starts with 1994 because the defence business, sold to Raytheon in 1997, is left out of the figures from 1994 on, which Texas Instruments restated after the sale. The memory chip business, sold to Micron in 1998, and Sensors & Controls, sold to Bain Capital in 2006, are in the figures until they were sold.",
            "The split by product line starts with 2011, when Texas Instruments reported analog, embedded processing and wireless as segments. Other covers calculators, custom chips, DLP projector chips and royalties.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "1994 to 2015", "subtitle": "Revenue, billions of US dollars, 1994 to 2015", "x": ry, "series": [
                {"name": "Revenue", "data": values(revenue.loc[ry] / 1e9, 2)},
            ], "format": "number", "markers": marks_rev},
            {"type": "bar", "label": "By product line, 2011 to 2025", "subtitle": "Revenue by segment, billions of US dollars, 2011 to 2025", "x": sy, "series": [
                {"name": n, "data": values(mix[n] / 1e9, 2)} for n in ["Analog", "Embedded processing", "Wireless", "Other"]
            ], "format": "number", "stack": True},
        ],
    }
    facts["revenue bn"] = (revenue / 1e9).round(2).to_dict()
    facts["analog share %"] = (mix["Analog"] / mix.sum(axis=1) * 100).round(1).to_dict()
    facts["mix bn"] = (mix / 1e9).round(2).to_dict()

    # 3. Gross and operating margin, 1985 to 2015 and to 2025
    gross = inc.loc["Gross Profit", fy] / revenue
    operating = inc.loc["Operating Income", fy] / revenue
    marks_m = [{"x": "1998", "label": "Memory sold"}, {"x": "2011", "label": "National Semiconductor"}]
    out["txn-margins"] = {
        "type": "tabs",
        "title": "Gross and operating margin of Texas Instruments",
        "note": [
            "Gross margin is revenue minus the cost of making the products, as a share of revenue; operating margin is what is left after research, selling and administrative costs as well. Both as reported, so acquisition and restructuring charges fall in the years they were booked.",
            "Statements in this data start with 1985. The figures up to 1993 include the defence business; from 1994 they leave it out, as Texas Instruments restated them after selling it to Raytheon in 1997.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "1985 to 2015", "subtitle": "Share of revenue, 1985 to 2015", "x": to2015, "series": [
                {"name": "Gross margin", "data": values(gross.loc[to2015])},
                {"name": "Operating margin", "data": values(operating.loc[to2015])},
            ], "format": "percent", "markers": marks_m},
            {"type": "line", "label": "1985 to 2025", "subtitle": "Share of revenue, 1985 to 2025", "x": fy, "series": [
                {"name": "Gross margin", "data": values(gross)},
                {"name": "Operating margin", "data": values(operating)},
            ], "format": "percent", "markers": marks_m},
        ],
    }
    facts["gross %"] = (gross * 100).round(1).to_dict()
    facts["operating %"] = (operating * 100).round(1).to_dict()
    facts["net income bn"] = (inc.loc["Net Income", fy] / 1e9).round(2).to_dict()
    for a, b in [("1985", "1995"), ("1985", "1996"), ("1999", "2008"), ("2013", "2015"), ("2016", "2025")]:
        facts[f"avg gross {a}-{b}"] = round(float(gross.loc[a:b].mean() * 100), 1)
        facts[f"avg operating {a}-{b}"] = round(float(operating.loc[a:b].mean() * 100), 1)

    # 4. Capital spending and free cash flow, 1989 to 2015 and to 2025
    cy = [str(y) for y in range(1989, 2026)]
    capex = -cf.loc["Capital Expenditure", cy]
    capex_share = capex / revenue.loc[cy]
    fcf = cf.loc["Free Cash Flow", cy]
    returned = -(cf.loc["Dividends Paid", cy] + cf.loc["Common Stock Purchased", cy])
    c2015 = [y for y in cy if y <= "2015"]
    out["txn-cash"] = {
        "type": "tabs",
        "title": "Capital spending and free cash flow of Texas Instruments",
        "note": [
            "Capital spending is the cash spent on factories and equipment, as a share of revenue. Free cash flow is the cash from operations minus that spending. Cash flow statements in this data start with 1989.",
            "Spending rose again from 2021, when Texas Instruments bought a 300-millimetre wafer factory in Lehi, Utah, and built a second one in Richardson, Texas; construction of two more in Sherman, Texas, started in 2022.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "Capital spending, 1989 to 2015", "subtitle": "Capital spending as a share of revenue, 1989 to 2015", "x": c2015, "series": [
                {"name": "Capital spending", "data": values(capex_share.loc[c2015])},
            ], "format": "percent", "min": 0, "area": True},
            {"type": "line", "label": "Capital spending, 1989 to 2025", "subtitle": "Capital spending as a share of revenue, 1989 to 2025", "x": cy, "series": [
                {"name": "Capital spending", "data": values(capex_share)},
            ], "format": "percent", "min": 0, "area": True},
            {"type": "bar", "label": "Free cash flow, 1989 to 2025", "subtitle": "Free cash flow and cash paid out as dividends and buybacks, billions of US dollars, 1989 to 2025", "x": cy, "series": [
                {"name": "Free cash flow", "data": values(fcf / 1e9, 2)},
                {"name": "Dividends and buybacks", "data": values(returned / 1e9, 2)},
            ], "format": "number"},
        ],
    }
    facts["capex share %"] = (capex_share * 100).round(1).to_dict()
    facts["capex bn"] = (capex / 1e9).round(2).to_dict()
    facts["fcf bn"] = (fcf / 1e9).round(2).to_dict()
    facts["returned bn"] = (returned / 1e9).round(2).to_dict()
    facts["fcf / revenue %"] = (fcf / revenue.loc[cy] * 100).round(1).to_dict()
    for a, b in [("1989", "2001"), ("2002", "2011"), ("2012", "2020"), ("2023", "2025")]:
        facts[f"avg capex {a}-{b}"] = round(float(capex_share.loc[a:b].mean() * 100), 1)

    # 5. The share price against the S&P 500, 31 December 1984 = 100
    long = close.loc["1984-12-31":"2025-12-31"]
    long = (long / long.loc["1984-12-31"] * 100).rename(columns=names)
    w = weekly(long)
    w = keep(w, long, ["1984-12-31", "1998-06-18", "2011-04-04", "2015-12-31"])
    to15 = w.loc[:"2015-12-31"]
    marks_p = [{"x": "1998-06-18", "label": "Memory sold"}, {"x": "2011-04-04", "label": "National Semiconductor"}]
    out["txn-price"] = {
        "type": "tabs",
        "title": "Share price of Texas Instruments against the S&P 500",
        "subtitle": "Closing prices, 31 December 1984 = 100, log scale",
        "note": [
            "Both lines are set to 100 at the close of 31 December 1984. The charts show the last close of each week on a log scale, where equal distances are equal percentage changes.",
            "Prices are adjusted for share splits and leave out dividends. The S&P 500 is a price index.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "1985 to 2015", "x": list(to15.index), "series": [
                {"name": n, "data": values(to15[n], 1)} for n in ["Texas Instruments", "S&P 500"]
            ], "format": "number", "log": True, "markers": marks_p},
            {"type": "line", "label": "1985 to 2025", "x": list(w.index), "series": [
                {"name": n, "data": values(w[n], 1)} for n in ["Texas Instruments", "S&P 500"]
            ], "format": "number", "log": True, "markers": marks_p},
        ],
    }
    for d in ["1995-12-29", "1997-12-31", "1998-06-17", "2000-12-29", "2002-10-08", "2007-12-31", "2008-11-20", "2012-12-31", "2015-12-31", "2020-12-31", "2025-12-31"]:
        facts[f"rebased {d}"] = long.loc[:d].iloc[-1].round(1).to_dict()
    facts["TXN peak 2000"] = [long["Texas Instruments"].loc[:"2001"].idxmax(), round(float(long["Texas Instruments"].loc[:"2001"].max()), 1)]
    facts["TXN low 2002"] = [long["Texas Instruments"].loc["2000":"2003"].idxmin(), round(float(long["Texas Instruments"].loc["2000":"2003"].min()), 1)]
    facts["TXN max to 2025"] = [long["Texas Instruments"].idxmax(), round(float(long["Texas Instruments"].max()), 1)]
    facts["x 2000 peak to 2015"] = round(float(long["Texas Instruments"].loc["2015-12-31"] / long["Texas Instruments"].loc[:"2001"].max()), 2)
    for a, b in [("2002-10-08", "2015-12-31"), ("2008-11-20", "2015-12-31"), ("2012-12-31", "2025-12-31"), ("2015-12-31", "2025-12-31"), ("1984-12-31", "2015-12-31"), ("1984-12-31", "2025-12-31")]:
        facts[f"x {a} to {b}"] = (close.loc[b] / close.loc[a]).round(2).rename(names).to_dict()
    facts["TXN close 2025-12-31"] = round(float(close.loc["2025-12-31", "TXN"]), 2)

    # 6. Then and Now: Infineon after Qimonda, fiscal years to 30 September 2007 to 2019
    i = toolkit(["IFX.DE"], key, "2005-01-01", "2020-12-31")
    ii = i.get_income_statement().astype(float)
    ii.columns = [str(c) for c in ii.columns]
    iy = [str(y) for y in range(2007, 2020)]
    irev = ii.loc["Revenue", iy]
    iop = ii.loc["Operating Income", iy] / irev
    igm = ii.loc["Gross Profit", iy] / irev
    ip = toolkit(["IFX.DE"], key, "2006-08-09", "2019-12-30", benchmark_ticker="^GDAXI")
    ic = ip.get_historical_data()["Close"][["IFX.DE", "Benchmark"]].astype(float)
    ic.index = ic.index.astype(str)
    ic = ic.loc["2006-08-09":"2019-12-30"]
    ir = (ic / ic.iloc[0] * 100).rename(columns={"IFX.DE": "Infineon", "Benchmark": "DAX"})
    iw = keep(weekly(ir), ir, [ir.index[0], ir["Infineon"].idxmin()])
    out["txn-then-now"] = {
        "type": "tabs",
        "title": "Infineon after Qimonda: margins and share price",
        "note": [
            "Infineon's fiscal year ends on 30 September. Qimonda's memory chips are left out of all years shown. The figures for 2007 to 2009 still include Infineon's own phone chip business, which it sold to Intel in January 2011; from 2010 the figures leave it out.",
            "The share prices are set to 100 at the close of 9 August 2006, the day Qimonda listed in New York, and leave out dividends. The chart shows the last close of each week. The DAX is a total return index, so its line includes dividends.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep",
        "tabs": [
            {"type": "line", "label": "Margins", "subtitle": "Gross and operating margin, fiscal years 2007 to 2019", "x": iy, "series": [
                {"name": "Gross margin", "data": values(igm)},
                {"name": "Operating margin", "data": values(iop)},
            ], "format": "percent", "markers": [{"x": "2009", "label": "Qimonda insolvent"}]},
            {"type": "line", "label": "Share price", "subtitle": "Closing prices, 9 August 2006 = 100, log scale, 2006 to 2019", "x": list(iw.index), "series": [
                {"name": n, "data": values(iw[n], 1)} for n in ["Infineon", "DAX"]
            ], "format": "number", "log": True, "markers": [{"x": "2009-01-23", "label": "Qimonda insolvent"}]},
        ],
    }
    facts["IFX revenue bn"] = (irev / 1e9).round(2).to_dict()
    facts["IFX gross %"] = (igm * 100).round(1).to_dict()
    facts["IFX operating %"] = (iop * 100).round(1).to_dict()
    facts["IFX first close"] = [ic.index[0], round(float(ic.iloc[0]["IFX.DE"]), 2)]
    facts["IFX low"] = [ir["Infineon"].idxmin(), round(float(ir["Infineon"].min()), 1), round(float(ic["IFX.DE"].min()), 3)]
    for d in ["2007-12-28", "2009-01-23", "2010-12-30", "2015-12-30", "2019-12-30"]:
        facts[f"IFX rebased {d}"] = ir.loc[:d].iloc[-1].round(1).to_dict()
    facts["IFX x low to 2019"] = round(float(ic["IFX.DE"].iloc[-1] / ic["IFX.DE"].min()), 1)
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

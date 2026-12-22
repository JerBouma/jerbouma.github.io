"""The charts of /articles/deere-farm-cycle.

Writes assets/data/article-charts/deere-farm-cycle.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY); the crop prices are the World Bank's Pink Sheet,
deflated with US consumer prices.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/deere-farm-cycle.py

Deere & Company (DE) through two farm busts: real prices of corn and soybeans, revenue with
the agriculture and turf segment for 2012 to 2016, net income and net margin, and the share
price against the S&P 500 (^GSPC). CNH Industrial (CNH) in the farm downturn after 2023 is the
Then and Now.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "deere-farm-cycle"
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

    # 1. Real prices of corn and soybeans, monthly, in dollars of December 2025
    economics = Economics(start_date="1975-01-01", end_date="2025-12-31")
    crops = economics.get_commodity_prices(commodity=["Maize", "Soybeans"], deflate_with="United States")
    crops = crops[["Maize", "Soybeans"]].astype(float).rename(columns={"Maize": "Corn"})
    crops.index = crops.index.astype(str)
    c16 = crops.loc[:"2016-12"]
    marks_c = [{"x": "1979-10", "label": "Fed raises rates"}, {"x": "2012-07", "label": "Drought"}]
    out["jdf-crops"] = {
        "type": "tabs",
        "title": "Real prices of corn and soybeans",
        "note": [
            "Monthly average export prices in US dollars a metric ton: corn is US No. 2 yellow at the Gulf of Mexico, soybeans the US price delivered to Rotterdam. Both are deflated with the US consumer price index into dollars of December 2025.",
        ],
        "source": "World Bank, Commodity Price Data (The Pink Sheet); US consumer prices",
        "tabs": [
            {"type": "line", "label": "1975 to 2016", "subtitle": "US dollars a metric ton, in dollars of December 2025, monthly, 1975 to 2016", "x": list(c16.index), "series": [
                {"name": n, "data": values(c16[n], 1)} for n in ["Corn", "Soybeans"]
            ], "format": "number", "markers": marks_c},
            {"type": "line", "label": "1975 to 2025", "subtitle": "US dollars a metric ton, in dollars of December 2025, monthly, 1975 to 2025", "x": list(crops.index), "series": [
                {"name": n, "data": values(crops[n], 1)} for n in ["Corn", "Soybeans"]
            ], "format": "number", "markers": marks_c},
        ],
    }
    yearly = crops.groupby(crops.index.str[:4]).mean()
    facts["crops yearly real"] = yearly.round(0).to_dict()
    for n in ["Corn", "Soybeans"]:
        facts[f"{n} 1980 to 1987 %"] = round(float((yearly.loc["1987", n] / yearly.loc["1980", n] - 1) * 100), 1)
        facts[f"{n} 1981 to 1987 %"] = round(float((yearly.loc["1987", n] / yearly.loc["1981", n] - 1) * 100), 1)
        facts[f"{n} 2012 to 2016 %"] = round(float((yearly.loc["2016", n] / yearly.loc["2012", n] - 1) * 100), 1)
        facts[f"{n} 2005 to 2012 x"] = round(float(yearly.loc["2012", n] / yearly.loc["2005", n]), 2)
        facts[f"{n} 2022 to 2025 %"] = round(float((yearly.loc["2025", n] / yearly.loc["2022", n] - 1) * 100), 1)
        facts[f"{n} monthly peak 2006-2016"] = [crops[n].loc["2006-01":"2016-12"].idxmax(), round(float(crops[n].loc["2006-01":"2016-12"].max()), 0)]

    # 2. Revenue, fiscal 1985 to 2016 and to 2025, and the agriculture and turf segment 2012 to 2016
    s = toolkit(["DE"], key, "1985-01-01", "2025-12-31")
    inc = s.get_income_statement().astype(float)
    inc.columns = [str(c) for c in inc.columns]
    fy = [str(y) for y in range(1985, 2026)]
    to16 = [y for y in fy if y <= "2016"]
    revenue = inc.loc["Revenue", fy]
    seg = s.get_revenue_product_segmentation()
    seg = seg.loc["DE"] if isinstance(seg.index, pd.MultiIndex) else seg
    seg = seg.astype(float)
    seg.columns = [str(c) for c in seg.columns]
    sy = [str(y) for y in range(2012, 2017)]
    # the data provider files Deere's agriculture and turf segment of 2012 to 2016 under this label
    farm = seg.loc["Small Ag & Turf (SAT)", sy]
    other = seg.loc["Construction & Forestry (CF)", sy]
    marks_r = [{"x": "1986", "label": "Farm crisis"}, {"x": "2014", "label": "Production cut"}]
    out["jdf-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Deere & Company",
        "note": [
            "Fiscal years, which end around 31 October. Revenue includes the financing arm. Before fiscal 1990 the data provider's figures are built differently (the gross margin jumps from about 22% to 33% in 1990), so the step from 1989 to 1990 is partly a change in the series. Not adjusted for inflation.",
            "Agriculture and turf is the segment for tractors, combines, sprayers and lawn equipment; construction and forestry the other equipment segment. Equipment sales only, without the financing arm.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "1985 to 2016", "subtitle": "Revenue, billions of US dollars, fiscal 1985 to 2016", "x": to16, "series": [
                {"name": "Revenue", "data": values(revenue.loc[to16] / 1e9, 2)},
            ], "format": "number", "markers": marks_r},
            {"type": "bar", "label": "By segment, 2012 to 2016", "subtitle": "Sales by equipment segment, billions of US dollars, fiscal 2012 to 2016", "x": sy, "series": [
                {"name": "Agriculture and turf", "data": values(farm / 1e9, 2)},
                {"name": "Construction and forestry", "data": values(other / 1e9, 2)},
            ], "format": "number"},
            {"type": "bar", "label": "1985 to 2025", "subtitle": "Revenue, billions of US dollars, fiscal 1985 to 2025", "x": fy, "series": [
                {"name": "Revenue", "data": values(revenue / 1e9, 2)},
            ], "format": "number", "markers": marks_r},
        ],
    }
    facts["revenue bn"] = (revenue / 1e9).round(2).to_dict()
    facts["farm seg bn"] = (farm / 1e9).round(2).to_dict()
    facts["cf seg bn"] = (other / 1e9).round(2).to_dict()
    facts["farm 2013 to 2016 %"] = round(float((farm["2016"] / farm["2013"] - 1) * 100), 1)
    facts["cf 2013 to 2016 %"] = round(float((other["2016"] / other["2013"] - 1) * 100), 1)
    facts["revenue 2013 to 2016 %"] = round(float((revenue["2016"] / revenue["2013"] - 1) * 100), 1)
    facts["revenue 2003 to 2013 x"] = round(float(revenue["2013"] / revenue["2003"]), 2)
    facts["revenue 2005 to 2013 x"] = round(float(revenue["2013"] / revenue["2005"]), 2)
    facts["revenue 1985 to 1986 %"] = round(float((revenue["1986"] / revenue["1985"] - 1) * 100), 1)
    facts["revenue 2023 to 2025 %"] = round(float((revenue["2025"] / revenue["2023"] - 1) * 100), 1)

    # 3. Net income and net margin
    net = inc.loc["Net Income", fy]
    margin = net / revenue
    marks_n = [{"x": "1986", "label": "Farm crisis"}, {"x": "2014", "label": "Production cut"}]
    out["jdf-net"] = {
        "type": "tabs",
        "title": "Net income of Deere & Company",
        "note": [
            "Net income for shareholders as reported, in fiscal years that end around 31 October. The loss of fiscal 1993 is an accounting change: that year Deere booked about $1.1 billion at once for the health care it had promised its retirees, when US accounting rules began to require it. Before that change it made a profit.",
            "Net margin is net income as a share of revenue. Not adjusted for inflation.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "Net margin, 1985 to 2016", "subtitle": "Net income as a share of revenue, fiscal 1985 to 2016", "x": to16, "series": [
                {"name": "Net margin", "data": values(margin.loc[to16])},
            ], "format": "percent", "markers": marks_n},
            {"type": "bar", "label": "Net income, 1985 to 2016", "subtitle": "Net income, billions of US dollars, fiscal 1985 to 2016", "x": to16, "series": [
                {"name": "Net income", "data": values(net.loc[to16] / 1e9, 2)},
            ], "format": "number"},
            {"type": "line", "label": "Net margin, 1985 to 2025", "subtitle": "Net income as a share of revenue, fiscal 1985 to 2025", "x": fy, "series": [
                {"name": "Net margin", "data": values(margin)},
            ], "format": "percent", "markers": marks_n},
        ],
    }
    facts["net bn"] = (net / 1e9).round(3).to_dict()
    facts["net margin %"] = (margin * 100).round(1).to_dict()
    facts["other adj 1993 bn"] = round(float(inc.loc["Other Adjustments to Net Income", "1993"] / 1e9), 3)
    facts["net 2013 to 2016 %"] = round(float((net["2016"] / net["2013"] - 1) * 100), 1)
    facts["net 2023 to 2025 %"] = round(float((net["2025"] / net["2023"] - 1) * 100), 1)

    # 4. The share price against the S&P 500, 2 January 1980 = 100
    p = toolkit(["DE"], key, "1980-01-01", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"][["DE", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    names = {"DE": "Deere", "Benchmark": "S&P 500"}
    first = close.index[0]
    long = (close / close.loc[first] * 100).rename(columns=names)
    w = keep(weekly(long), long, ["2014-08-13"])
    w16 = w.loc[:"2016-12-30"]
    marks_p = [{"x": "2014-08-13", "label": "Production cut"}]
    out["jdf-price"] = {
        "type": "tabs",
        "title": "Share price of Deere against the S&P 500",
        "subtitle": f"Closing prices, {pd.Timestamp(first).day} January 1980 = 100, log scale",
        "note": [
            "Both lines are set to 100 at the close of 2 January 1980. The charts show the last close of each week on a log scale, where equal distances are equal percentage changes.",
            "Prices are adjusted for share splits and leave out dividends. The S&P 500 is a price index.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "1980 to 2016", "x": list(w16.index), "series": [
                {"name": n, "data": values(w16[n], 1)} for n in ["Deere", "S&P 500"]
            ], "format": "number", "log": True, "markers": marks_p},
            {"type": "line", "label": "1980 to 2025", "x": list(w.index), "series": [
                {"name": n, "data": values(w[n], 1)} for n in ["Deere", "S&P 500"]
            ], "format": "number", "log": True, "markers": marks_p},
        ],
    }
    de = long["Deere"]
    facts["first date"] = first
    for a, b in [("1980", "1981"), ("1981", "1987"), ("1985", "1987"), ("2007", "2008"), ("2011", "2013"), ("2013", "2016")]:
        seg_ = de.loc[f"{a}-01-01":f"{b}-12-31"]
        facts[f"DE max {a}-{b}"] = [seg_.idxmax(), round(float(seg_.max()), 1)]
        facts[f"DE min {a}-{b}"] = [seg_.idxmin(), round(float(seg_.min()), 1)]
    for d in ["1980-12-31", "1984-12-31", "1985-12-31", "1986-12-31", "1987-12-31", "1989-12-29", "2005-12-30", "2008-05-30", "2012-12-31", "2013-12-31", "2016-12-30", "2025-12-31"]:
        facts[f"rebased {d}"] = long.loc[:d].iloc[-1].round(1).to_dict()
    for a, b in [("1980-01-02", "1986-12-31"), ("2005-12-30", "2013-12-31"), ("2013-12-31", "2016-12-30"), ("2016-12-30", "2025-12-31"), ("1980-01-02", "2025-12-31")]:
        aa, bb = close.loc[:a].iloc[-1], close.loc[:b].iloc[-1]
        facts[f"x {a} to {b}"] = (bb / aa).round(2).rename(names).to_dict()
    facts["DE close 2025-12-31"] = round(float(close["DE"].iloc[-1]), 2)
    facts["DE close last date"] = close.index[-1]
    peak = close["DE"].loc["2011-01-01":"2016-12-31"]
    facts["DE close peak 2011-2016"] = [peak.idxmax(), round(float(peak.max()), 2)]
    low = close["DE"].loc[peak.idxmax():"2016-12-31"]
    facts["DE close low after"] = [low.idxmin(), round(float(low.min()), 2), round(float((low.min() / peak.max() - 1) * 100), 1)]
    e80 = close["DE"].loc["1980-01-01":"1981-12-31"]
    e86 = close["DE"].loc[e80.idxmax():"1987-12-31"]
    facts["DE close 1980s peak and low"] = [e80.idxmax(), round(float(e80.max()), 3), e86.idxmin(), round(float(e86.min()), 3), round(float((e86.min() / e80.max() - 1) * 100), 1)]

    # 5. Then and Now: CNH Industrial, 2022 to 2025
    y = toolkit(["CNH"], key, "2021-01-01", "2025-12-31")
    yi = y.get_income_statement().astype(float)
    yi.columns = [str(c) for c in yi.columns]
    yy = [str(v) for v in range(2022, 2026)]
    yrev = yi.loc["Revenue", yy]
    ynet = yi.loc["Net Income", yy]
    yc = y.get_historical_data()["Close"]["CNH"].astype(float)
    yc.index = yc.index.astype(str)
    yc = yc.loc["2022-01-03":"2025-12-31"].dropna()
    ycw = keep(weekly(yc.to_frame("CNH Industrial")), yc.to_frame("CNH Industrial"), [yc.idxmax()])
    out["jdf-then-now"] = {
        "type": "tabs",
        "title": "CNH Industrial: revenue, net income and share price",
        "note": [
            "Calendar years as reported in US dollars, after CNH Industrial spun off its truck and bus business, Iveco Group, at the start of 2022. Revenue includes the financing arm.",
            "The share price is the close in US dollars on the New York Stock Exchange, without dividends; the chart shows the last close of each week and starts after the spin-off.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep",
        "tabs": [
            {"type": "bar", "label": "Revenue and net income", "subtitle": "Billions of US dollars, 2022 to 2025", "x": yy, "series": [
                {"name": "Revenue", "data": values(yrev / 1e9, 2)},
                {"name": "Net income", "data": values(ynet / 1e9, 2)},
            ], "format": "number"},
            {"type": "line", "label": "Share price", "subtitle": "Closing price in US dollars, January 2022 to December 2025", "x": list(ycw.index), "series": [
                {"name": "CNH Industrial", "data": values(ycw["CNH Industrial"], 2)},
            ], "format": "number"},
        ],
    }
    facts["CNH revenue bn"] = (yrev / 1e9).round(2).to_dict()
    facts["CNH net bn"] = (ynet / 1e9).round(3).to_dict()
    facts["CNH rev 2023 to 2025 %"] = round(float((yrev["2025"] / yrev["2023"] - 1) * 100), 1)
    facts["CNH net 2023 to 2025 %"] = round(float((ynet["2025"] / ynet["2023"] - 1) * 100), 1)
    facts["CNH peak"] = [yc.idxmax(), round(float(yc.max()), 2)]
    facts["CNH low after peak"] = [yc.loc[yc.idxmax():].idxmin(), round(float(yc.loc[yc.idxmax():].min()), 2)]
    facts["CNH close last"] = [yc.index[-1], round(float(yc.iloc[-1]), 2)]
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

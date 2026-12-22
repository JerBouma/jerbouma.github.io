"""The charts of /articles/caterpillar-china-boom.

Writes assets/data/article-charts/caterpillar-china-boom.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY); the metal prices are the World Bank's Pink Sheet.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/caterpillar-china-boom.py

Caterpillar (CAT) through China's building boom and the commodity supercycle: iron ore and
copper prices, revenue with the mining segment (Resource Industries) for 2011 to 2016, gross
and operating margin and net income, and the share price against the S&P 500 (^GSPC). Sany
Heavy Industry (600031.SS) after China's property slump is the Then and Now.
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

SLUG = "caterpillar-china-boom"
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

    # 1. Iron ore and copper, monthly averages, 2003 average = 100
    economics = Economics(start_date="2000-01-01", end_date="2025-12-31")
    metals = economics.get_commodity_prices(commodity=["Iron ore cfr spot", "Copper"])[["Iron ore cfr spot", "Copper"]].astype(float)
    metals.index = metals.index.astype(str)
    base = metals.loc["2003-01":"2003-12"].mean()
    m = (metals / base * 100).rename(columns={"Iron ore cfr spot": "Iron ore", "Copper": "Copper"})
    m16 = m.loc[:"2016-12"]
    marks_m = [{"x": "2008-11", "label": "China's stimulus"}]
    out["cch-metals"] = {
        "type": "tabs",
        "title": "Prices of iron ore and copper",
        "note": [
            "Monthly average prices in US dollars, each set to 100 at its average of 2003. Iron ore is the spot price delivered to China (cost and freight), copper the London Metal Exchange price of grade A cathodes. Not adjusted for inflation.",
            "Until 2009 most iron ore was sold under yearly contracts at a benchmark price; the World Bank's series follows that benchmark until it moved to the spot price, so the early years change in steps once a year.",
        ],
        "source": "World Bank, Commodity Price Data (The Pink Sheet)",
        "tabs": [
            {"type": "line", "label": "2000 to 2016", "subtitle": "Monthly average prices in US dollars, 2003 average = 100, 2000 to 2016", "x": list(m16.index), "series": [
                {"name": n, "data": values(m16[n], 1)} for n in ["Iron ore", "Copper"]
            ], "format": "number", "markers": marks_m},
            {"type": "line", "label": "2000 to 2025", "subtitle": "Monthly average prices in US dollars, 2003 average = 100, 2000 to 2025", "x": list(m.index), "series": [
                {"name": n, "data": values(m[n], 1)} for n in ["Iron ore", "Copper"]
            ], "format": "number", "markers": marks_m},
        ],
    }
    facts["metals 2003 avg"] = base.round(1).to_dict()
    for n in ["Iron ore", "Copper"]:
        s = m[n]
        facts[f"{n} peak to 2016"] = [s.loc[:"2016-12"].idxmax(), round(float(s.loc[:"2016-12"].max()), 1)]
        facts[f"{n} peak 2010-2012"] = [s.loc["2010-01":"2012-12"].idxmax(), round(float(s.loc["2010-01":"2012-12"].max()), 1)]
        facts[f"{n} low 2014-2016"] = [s.loc["2014-01":"2016-12"].idxmin(), round(float(s.loc["2014-01":"2016-12"].min()), 1)]
        facts[f"{n} 2008-12/2009 low"] = [s.loc["2008-07":"2009-12"].idxmin(), round(float(s.loc["2008-07":"2009-12"].min()), 1)]
        facts[f"{n} 2016-12"] = round(float(s.loc["2016-12"]), 1)
        facts[f"{n} 2025-12"] = round(float(s.loc["2025-12"]), 1)
    facts["metal prices raw 2011-02, 2015-12, 2025-12"] = metals.loc[["2011-02", "2015-12", "2025-12"]].round(1).to_dict()

    # 2. Revenue 2000 to 2016 and to 2025, and the mining segment 2011 to 2016
    s = toolkit(["CAT"], key, "2000-01-01", "2025-12-31")
    inc = s.get_income_statement().astype(float)
    inc.columns = [str(c) for c in inc.columns]
    fy = [str(y) for y in range(2000, 2026)]
    to16 = [y for y in fy if y <= "2016"]
    revenue = inc.loc["Revenue", fy]
    seg = s.get_revenue_product_segmentation()
    seg = seg.loc["CAT"] if isinstance(seg.index, pd.MultiIndex) else seg
    seg = seg.astype(float)
    seg.columns = [str(c) for c in seg.columns]
    sy = [str(y) for y in range(2011, 2017)]
    mining = seg.loc["Resource Industries", sy]
    marks_r = [{"x": "2009", "label": "Financial crisis"}, {"x": "2011", "label": "Bucyrus bought"}]
    out["cch-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Caterpillar",
        "note": [
            "Sales and revenues as reported, including the financing arm, in calendar years. Bucyrus, the mining equipment maker Caterpillar bought for about $8.8 billion including its net debt, is in the figures from July 2011.",
            "Resource Industries is the segment for mining and quarrying machines. Caterpillar moved its forestry, paving and some other products out of it from 2014 and recast 2013 to match, which lowered that year by about $1.5 billion; 2011 and 2012 are as first reported. Sales to customers outside the company.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "2000 to 2016", "subtitle": "Revenue, billions of US dollars, 2000 to 2016", "x": to16, "series": [
                {"name": "Revenue", "data": values(revenue.loc[to16] / 1e9, 2)},
            ], "format": "number", "markers": marks_r},
            {"type": "bar", "label": "Mining machines, 2011 to 2016", "subtitle": "Sales of the Resource Industries segment, billions of US dollars, 2011 to 2016", "x": sy, "series": [
                {"name": "Resource Industries", "data": values(mining / 1e9, 2)},
            ], "format": "number"},
            {"type": "bar", "label": "2000 to 2025", "subtitle": "Revenue, billions of US dollars, 2000 to 2025", "x": fy, "series": [
                {"name": "Revenue", "data": values(revenue / 1e9, 2)},
            ], "format": "number", "markers": marks_r},
        ],
    }
    facts["revenue bn"] = (revenue / 1e9).round(2).to_dict()
    facts["mining bn"] = (mining / 1e9).round(2).to_dict()
    facts["mining share %"] = (mining / revenue.loc[sy] * 100).round(1).to_dict()
    facts["x revenue 2003 to 2008"] = round(float(revenue["2008"] / revenue["2003"]), 2)
    facts["x revenue 2003 to 2012"] = round(float(revenue["2012"] / revenue["2003"]), 2)
    facts["revenue 2016 vs 2012 %"] = round(float((revenue["2016"] / revenue["2012"] - 1) * 100), 1)
    facts["revenue 2009 vs 2008 %"] = round(float((revenue["2009"] / revenue["2008"] - 1) * 100), 1)

    # 3. Gross and operating margin and net income
    gross = inc.loc["Gross Profit", fy] / revenue
    operating = inc.loc["Operating Income", fy] / revenue
    net = inc.loc["Net Income", fy]
    marks_g = [{"x": "2011", "label": "Bucyrus bought"}, {"x": "2015", "label": "Job cuts"}]
    out["cch-margins"] = {
        "type": "tabs",
        "title": "Margins and net income of Caterpillar",
        "note": [
            "Gross margin is revenue minus the cost of the goods sold, as a share of revenue; operating margin is what is left after research, selling and administrative costs as well. In 2016 Caterpillar started to book pension gains and losses in the year they arise and restated 2012 to 2015 to match; the years before 2012 follow the old method.",
            "Operating income follows the data provider's standard layout. For 2016 that gives $1.2 billion, where Caterpillar reported an operating profit of $498 million, so the 2016 operating margin is about 3% here and about 1% as reported. Net income is the profit for shareholders as reported, with the $580 million write-down of Siwei in 2012 and restructuring costs from 2015.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "Margins, 2000 to 2016", "subtitle": "Share of revenue, 2000 to 2016", "x": to16, "series": [
                {"name": "Gross margin", "data": values(gross.loc[to16])},
                {"name": "Operating margin", "data": values(operating.loc[to16])},
            ], "format": "percent", "markers": marks_g},
            {"type": "bar", "label": "Net income, 2000 to 2016", "subtitle": "Net income, billions of US dollars, 2000 to 2016", "x": to16, "series": [
                {"name": "Net income", "data": values(net.loc[to16] / 1e9, 2)},
            ], "format": "number"},
            {"type": "line", "label": "Margins, 2000 to 2025", "subtitle": "Share of revenue, 2000 to 2025", "x": fy, "series": [
                {"name": "Gross margin", "data": values(gross)},
                {"name": "Operating margin", "data": values(operating)},
            ], "format": "percent", "markers": marks_g},
        ],
    }
    facts["gross %"] = (gross * 100).round(1).to_dict()
    facts["operating %"] = (operating * 100).round(1).to_dict()
    facts["net bn"] = (net / 1e9).round(2).to_dict()
    facts["avg operating 2004-2008"] = round(float(operating.loc["2004":"2008"].mean() * 100), 1)
    facts["avg operating 2000-2003"] = round(float(operating.loc["2000":"2003"].mean() * 100), 1)

    # 4. The share price against the S&P 500, 31 December 2002 = 100
    p = toolkit(["CAT"], key, "2002-12-31", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"][["CAT", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    names = {"CAT": "Caterpillar", "Benchmark": "S&P 500"}
    long = (close / close.loc["2002-12-31"] * 100).rename(columns=names)
    w = weekly(long)
    w = keep(w, long, ["2002-12-31", "2010-11-15", "2013-01-18", "2015-09-24", "2016-12-30"])
    w16 = w.loc[:"2016-12-30"]
    marks_p = [
        {"x": "2010-11-15", "label": "Bucyrus deal"},
        {"x": "2013-01-18", "label": "Siwei write-down"},
        {"x": "2015-09-24", "label": "Job cuts"},
    ]
    out["cch-price"] = {
        "type": "tabs",
        "title": "Share price of Caterpillar against the S&P 500",
        "subtitle": "Closing prices, 31 December 2002 = 100, log scale",
        "note": [
            "Both lines are set to 100 at the close of 31 December 2002. The charts show the last close of each week on a log scale, where equal distances are equal percentage changes.",
            "Prices are adjusted for share splits and leave out dividends. The S&P 500 is a price index.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2003 to 2016", "x": list(w16.index), "series": [
                {"name": n, "data": values(w16[n], 1)} for n in ["Caterpillar", "S&P 500"]
            ], "format": "number", "log": True, "markers": marks_p},
            {"type": "line", "label": "2003 to 2025", "x": list(w.index), "series": [
                {"name": n, "data": values(w[n], 1)} for n in ["Caterpillar", "S&P 500"]
            ], "format": "number", "log": True, "markers": marks_p},
        ],
    }
    cat = long["Caterpillar"]
    facts["CAT peak 2008"] = [cat.loc["2007-01-01":"2008-12-31"].idxmax(), round(float(cat.loc["2007-01-01":"2008-12-31"].max()), 1)]
    facts["CAT low 2009"] = [cat.loc["2008-01-01":"2009-12-31"].idxmin(), round(float(cat.loc["2008-01-01":"2009-12-31"].min()), 1)]
    facts["CAT peak 2011-2012"] = [cat.loc["2011-01-01":"2012-12-31"].idxmax(), round(float(cat.loc["2011-01-01":"2012-12-31"].max()), 1)]
    facts["CAT low 2015-2016"] = [cat.loc["2015-01-01":"2016-12-31"].idxmin(), round(float(cat.loc["2015-01-01":"2016-12-31"].min()), 1)]
    facts["CAT fall peak 2012 to low 2016 %"] = round(float((cat.loc["2015-01-01":"2016-12-31"].min() / cat.loc["2011-01-01":"2012-12-31"].max() - 1) * 100), 1)
    for d in ["2008-12-31", "2010-11-12", "2010-11-15", "2011-07-08", "2012-12-31", "2013-01-17", "2013-01-18", "2015-09-23", "2015-09-24", "2015-12-31", "2016-12-30", "2025-12-31"]:
        facts[f"rebased {d}"] = long.loc[:d].iloc[-1].round(1).to_dict()
    for a, b in [("2002-12-31", "2008-12-31"), ("2002-12-31", "2012-12-31"), ("2012-12-31", "2016-12-30"), ("2016-01-20", "2016-12-30"), ("2016-12-30", "2025-12-31"), ("2002-12-31", "2025-12-31")]:
        facts[f"x {a} to {b}"] = (close.loc[b] / close.loc[a]).round(2).rename(names).to_dict()
    facts["CAT close 2025-12-31"] = round(float(close.loc["2025-12-31", "CAT"]), 2)
    facts["CAT close peak 2012"] = round(float(close["CAT"].loc["2011-01-01":"2012-12-31"].max()), 2)
    facts["CAT close low 2016"] = round(float(close["CAT"].loc["2015-01-01":"2016-12-31"].min()), 2)
    ret = close["CAT"].pct_change() * 100
    for d in ["2010-11-15", "2013-01-18", "2015-09-24"]:
        facts[f"CAT return {d} %"] = round(float(ret.loc[d]), 1)

    # 5. Then and Now: Sany Heavy Industry, 2015 to 2025
    y = toolkit(["600031.SS"], key, "2014-01-01", "2025-12-31", convert_currency=False)
    yi = y.get_income_statement().astype(float)
    yi.columns = [str(c) for c in yi.columns]
    yy = [str(v) for v in range(2015, 2026)]
    yrev = yi.loc["Revenue", yy]
    ynet = yi.loc["Net Income", yy]
    yc = y.get_historical_data()["Close"]["600031.SS"].astype(float)
    yc.index = yc.index.astype(str)
    yc = yc.loc["2016-01-04":"2025-12-31"].dropna()
    ycw = keep(weekly(yc.to_frame("Sany")), yc.to_frame("Sany"), [yc.idxmax()])
    out["cch-then-now"] = {
        "type": "tabs",
        "title": "Sany Heavy Industry: revenue, net income and share price",
        "note": [
            "Sany Heavy Industry is listed in Shanghai and reports in renminbi (yuan). Revenue and net income are for calendar years as reported.",
            "The share price is the close in yuan on the Shanghai Stock Exchange, adjusted for share splits and bonus shares and without dividends; the chart shows the last close of each week.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep",
        "tabs": [
            {"type": "bar", "label": "Revenue and net income", "subtitle": "Billions of yuan, 2015 to 2025", "x": yy, "series": [
                {"name": "Revenue", "data": values(yrev / 1e9, 2)},
                {"name": "Net income", "data": values(ynet / 1e9, 2)},
            ], "format": "number", "markers": [{"x": "2021", "label": "Evergrande default"}]},
            {"type": "line", "label": "Share price", "subtitle": "Closing price in yuan, 2016 to 2025", "x": list(ycw.index), "series": [
                {"name": "Sany", "data": values(ycw["Sany"], 2)},
            ], "format": "number", "markers": [{"x": "2021-12-09", "label": "Evergrande default"}]},
        ],
    }
    facts["Sany revenue bn"] = (yrev / 1e9).round(2).to_dict()
    facts["Sany net bn"] = (ynet / 1e9).round(2).to_dict()
    facts["Sany peak"] = [yc.idxmax(), round(float(yc.max()), 2)]
    facts["Sany low after peak"] = [yc.loc[yc.idxmax():].idxmin(), round(float(yc.loc[yc.idxmax():].min()), 2)]
    facts["Sany close 2025-12-31"] = round(float(yc.iloc[-1]), 2)
    facts["Sany x 2016 to 2020"] = round(float(yrev["2020"] / yrev["2016"]), 2)
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

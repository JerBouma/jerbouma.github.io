"""The charts of /articles/ibm-buys-red-hat.

Writes assets/data/article-charts/ibm-buys-red-hat.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/ibm-buys-red-hat.py

IBM agreeing to buy Red Hat on 28 October 2018 (closed 9 July 2019) and spinning off Kyndryl in
November 2021: revenue and gross margin for 2008 to 2025, goodwill and total debt for 2014 to
2025, and the share price against the S&P 500 (^GSPC) from 26 October 2018 to 2021 and to 2025.
Broadcom (AVGO) buying VMware (closed 22 November 2023) is the Then and Now.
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

SLUG = "ibm-buys-red-hat"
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


def statements(key, ticker, start, end):
    t = toolkit([ticker], key, start, end)
    inc = t.get_income_statement().astype(float)
    bs = t.get_balance_sheet_statement().astype(float)
    inc.columns = [str(c) for c in inc.columns]
    bs.columns = [str(c) for c in bs.columns]
    return t, inc, bs


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. IBM's revenue and gross margin; from 2019 the accounts are restated without Kyndryl
    t, inc, bs = statements(key, "IBM", "2007-01-01", "2026-06-30")
    years = [str(y) for y in range(2008, 2026)]
    revenue = inc.loc["Revenue", years] / 1e9
    gross = inc.loc["Gross Profit", years] / inc.loc["Revenue", years]
    before = lambda s: [None if y > "2018" else s[y] for y in years]
    after = lambda s: [None if y <= "2018" else s[y] for y in years]
    names = ["With the business later spun off as Kyndryl", "Without Kyndryl"]
    restated = "IBM restated its accounts after spinning off its managed infrastructure services business as Kyndryl on 3 November 2021: the years from 2019 are shown without that business, the years up to 2018 as first reported, with it. The step between 2018 and 2019 is that change and not a fall in sales."
    ymarks = [{"x": "2019", "label": "Red Hat"}, {"x": "2021", "label": "Kyndryl"}]
    out["rht-revenue"] = {
        "type": "bar",
        "title": "IBM's revenue",
        "subtitle": "Revenue per year, billions of US dollars, 2008 to 2025",
        "note": [restated],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": names[0], "data": values(before(revenue), 2)},
            {"name": names[1], "data": values(after(revenue), 2)},
        ],
        "format": "number", "stack": True, "markers": ymarks,
    }
    out["rht-margin"] = {
        "type": "line",
        "title": "IBM's gross margin",
        "subtitle": "Gross profit as a share of revenue, 2008 to 2025",
        "note": [
            "Gross margin is revenue minus the cost of the goods and services sold, as a share of revenue. Software earns a much higher gross margin than IT services or hardware, so a rising gross margin is a sign that software has become a larger part of the sales.",
            restated,
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": names[0], "data": values(before(gross))},
            {"name": names[1], "data": values(after(gross))},
        ],
        "format": "percent", "markers": ymarks,
    }
    facts["IBM revenue bn"] = revenue.round(2).to_dict()
    facts["IBM gross margin %"] = (gross * 100).round(1).to_dict()
    facts["IBM operating margin %"] = (inc.loc["Operating Income", years] / inc.loc["Revenue", years] * 100).round(1).to_dict()
    facts["IBM net income bn"] = (inc.loc["Net Income", years] / 1e9).round(2).to_dict()
    seg = t.get_revenue_product_segmentation().astype(float)
    seg.columns = [str(c) for c in seg.columns]
    if "Software" in seg.index:
        sw = seg.loc["Software"].dropna()
        facts["IBM software bn"] = (sw / 1e9).round(2).to_dict()
        facts["IBM software share %"] = {y: round(float(sw[y] / inc.loc["Revenue", y] * 100), 1) for y in sw.index}

    # 2. Goodwill and total debt
    byears = [str(y) for y in range(2014, 2026)]
    goodwill = bs.loc["Goodwill", byears] / 1e9
    debt = bs.loc["Total Debt", byears] / 1e9
    out["rht-debt"] = {
        "type": "bar",
        "title": "IBM's goodwill and total debt",
        "subtitle": "Billions of US dollars at the end of each year, 2014 to 2025",
        "note": [
            "Goodwill is the part of a purchase price above the value of the assets bought, as booked on the balance sheet. Total debt is short and long-term borrowing, including the debt of IBM's financing arm and lease obligations as reported.",
            "IBM closed the Red Hat deal on 9 July 2019 and the Kyndryl spin-off on 3 November 2021, when Kyndryl took some of the debt with it. In 2025 IBM bought HashiCorp.",
        ],
        "source": SOURCE,
        "x": byears,
        "series": [
            {"name": "Goodwill", "data": values(goodwill, 2)},
            {"name": "Total debt", "data": values(debt, 2)},
        ],
        "format": "number", "markers": [{"x": "2019", "label": "Red Hat"}],
    }
    ebitda = inc.loc["EBITDA", years] / 1e9
    netdebt = bs.loc["Net Debt", years] / 1e9
    facts["IBM goodwill bn"] = goodwill.round(2).to_dict()
    facts["IBM total debt bn"] = debt.round(2).to_dict()
    facts["IBM net debt bn"] = netdebt.round(2).to_dict()
    facts["IBM equity bn"] = (bs.loc["Total Equity", byears] / 1e9).round(2).to_dict()
    facts["IBM net debt / EBITDA"] = (netdebt / ebitda).round(2).to_dict()
    facts["IBM dividends bn"] = (t.get_cash_flow_statement().astype(float).rename(columns=str).loc["Dividends Paid", years] / -1e9).round(2).to_dict()

    # 3. Share price, 26 October 2018 = 100 (the last close before the deal)
    p = toolkit(["IBM"], key, "2018-01-01", "2025-12-31", benchmark_ticker="^GSPC")
    hist = p.get_historical_data()
    close = hist["Close"].astype(float)
    close.index = close.index.astype(str)
    close = close.loc["2018-10-26":"2025-12-31"]
    pnames = {"IBM": "IBM", "Benchmark": "S&P 500"}
    rebased = (close / close.loc["2018-10-26"] * 100).rename(columns=pnames)
    short = rebased.loc[:"2021-12-31"]
    marks = [
        {"x": "2018-10-29", "label": "Deal announced"},
        {"x": "2019-07-09", "label": "Deal closed"},
        {"x": "2021-11-04", "label": "Kyndryl spun off"},
    ]
    long = keep(weekly(rebased), rebased, [m["x"] for m in marks])
    out["rht-price"] = {
        "type": "tabs",
        "title": "Share price of IBM against the S&P 500",
        "subtitle": "Closing prices, 26 October 2018 = 100",
        "note": [
            "Both lines are set to 100 at the close of Friday 26 October 2018, the last close before IBM announced the deal on Sunday 28 October. The deal closed on 9 July 2019; IBM's shareholders received the Kyndryl shares on 3 November 2021, and the prices are adjusted for that distribution, so the line does not drop on the day.",
            "Prices leave out dividends, which mattered for IBM: it paid out close to $6 billion a year over this period. The S&P 500 is a price index. The long tab shows the last close of each week.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2018 to 2021", "x": list(short.index), "series": [
                {"name": n, "data": values(short[n], 1)} for n in ["IBM", "S&P 500"]
            ], "format": "number", "markers": marks},
            {"type": "line", "label": "2018 to 2025", "x": list(long.index), "series": [
                {"name": n, "data": values(long[n], 1)} for n in ["IBM", "S&P 500"]
            ], "format": "number", "markers": [marks[0], marks[2]]},
        ],
    }
    ret = close.pct_change().rename(columns=pnames) * 100
    for d in ["2018-10-29", "2018-10-30", "2019-07-09", "2021-11-04"]:
        facts[f"{d} %"] = ret.loc[d].round(2).to_dict()
    for d in ["2018-10-30", "2019-07-09", "2019-12-31", "2020-12-31", "2021-11-03", "2021-12-31", "2022-12-30", "2023-12-29", "2024-12-31", "2025-12-31"]:
        facts[f"rebased {d}"] = rebased.loc[:d].iloc[-1].round(1).to_dict()
    facts["IBM low"] = [rebased["IBM"].idxmin(), round(float(rebased["IBM"].min()), 1)]
    below = rebased["IBM"] < 100
    facts["IBM last close below 100"] = below[below].index[-1]
    facts["IBM close"] = {d: round(float(close.loc[d, "IBM"]), 2) for d in ["2018-10-26", "2025-12-31"]}
    adj = hist["Adj Close"].astype(float)
    adj.index = adj.index.astype(str)
    facts["IBM with dividends 2025-12-31"] = round(float(adj.loc["2025-12-31", "IBM"] / adj.loc["2018-10-26", "IBM"] * 100), 1)

    # 4. Then and Now: Broadcom and VMware (closed 22 November 2023), fiscal years to around 1 November
    _, ainc, abs_ = statements(key, "AVGO", "2017-01-01", "2026-06-30")
    ayears = [str(y) for y in range(2019, 2026)]
    agood = abs_.loc["Goodwill", ayears] / 1e9
    adebt = abs_.loc["Total Debt", ayears] / 1e9
    arev = ainc.loc["Revenue", ayears] / 1e9
    aop = ainc.loc["Operating Income", ayears] / 1e9
    amark = [{"x": "2024", "label": "VMware"}]
    out["rht-then-now"] = {
        "type": "tabs",
        "title": "Broadcom's goodwill, debt and revenue",
        "note": [
            "Broadcom's fiscal year ends on the Sunday nearest to 31 October, so 2024 is roughly November 2023 to October 2024, the first year with VMware, which Broadcom bought on 22 November 2023. Goodwill and total debt are at the end of each fiscal year.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Goodwill and debt", "subtitle": "Billions of US dollars at the end of each fiscal year, 2019 to 2025", "x": ayears, "series": [
                {"name": "Goodwill", "data": values(agood, 2)},
                {"name": "Total debt", "data": values(adebt, 2)},
            ], "format": "number", "markers": amark},
            {"type": "bar", "label": "Revenue and operating profit", "subtitle": "Billions of US dollars per fiscal year, 2019 to 2025", "x": ayears, "series": [
                {"name": "Revenue", "data": values(arev, 2)},
                {"name": "Operating profit", "data": values(aop, 2)},
            ], "format": "number", "markers": amark},
        ],
    }
    aebitda = ainc.loc["EBITDA", ayears] / 1e9
    anet = abs_.loc["Net Debt", ayears] / 1e9
    facts["AVGO goodwill bn"] = agood.round(2).to_dict()
    facts["AVGO total debt bn"] = adebt.round(2).to_dict()
    facts["AVGO net debt bn"] = anet.round(2).to_dict()
    facts["AVGO revenue bn"] = arev.round(2).to_dict()
    facts["AVGO operating income bn"] = aop.round(2).to_dict()
    facts["AVGO net income bn"] = (ainc.loc["Net Income", ayears] / 1e9).round(2).to_dict()
    facts["AVGO net debt / EBITDA"] = (anet / aebitda).round(2).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

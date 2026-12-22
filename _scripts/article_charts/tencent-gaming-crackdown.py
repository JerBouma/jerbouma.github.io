"""The charts of /articles/tencent-gaming-crackdown.

Writes assets/data/article-charts/tencent-gaming-crackdown.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/tencent-gaming-crackdown.py

Tencent's yearly accounts come from FinancialModelingPrep (0700.HK) in Chinese yuan, calendar
years. Prices are the daily closes of the shares in Hong Kong against the Hang Seng Index (^HSI),
both set to 100 at their closes on 29 December 2017. NetEase (NTES) against the S&P 500 around
the draft gaming rules of December 2023 is the Then and Now.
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

SLUG = "tencent-gaming-crackdown"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def snap(index, day):
    return next(d for d in index if d >= day)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. share price against the Hang Seng, 29 December 2017 = 100
    p = toolkit(["0700.HK"], key, "2017-12-01", "2025-12-31", benchmark_ticker="^HSI")
    close = p.get_historical_data()["Close"][["0700.HK", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    close = close.loc["2017-12-29":].dropna()
    rebased = close / close.iloc[0] * 100
    rebased.columns = ["Tencent", "Hang Seng"]
    t = rebased["Tencent"]
    peak18, low18 = t.loc[:"2018-06-30"].idxmax(), t.loc["2018-01-01":"2018-12-31"].idxmin()
    peak21, low22 = t.loc["2020-01-01":"2021-12-31"].idxmax(), t.loc["2021-01-01":"2022-12-31"].idxmin()
    w = weekly(rebased)
    for day in [rebased.index[0], peak18, low18, peak21, low22]:
        if day not in w.index:
            w = pd.concat([w, rebased.loc[[day]]]).sort_index()
    w = w[~w.index.duplicated()]
    w_short = w.loc[:"2022-12-31"]
    markers = [
        {"x": snap(w.index, "2018-08-15"), "label": "Profit falls"},
        {"x": snap(w.index, "2021-08-03"), "label": "Spiritual opium"},
        {"x": snap(w.index, "2022-04-11"), "label": "Approvals resume"},
    ]
    out["tcr-price"] = {
        "type": "tabs",
        "title": "Share price of Tencent against the Hang Seng Index",
        "subtitle": "Closes in Hong Kong, 29 December 2017 = 100",
        "note": [
            "Tencent's shares in Hong Kong and the Hang Seng Index are set to 100 at their closes on 29 December 2017. The lines show the last close of each week, plus Tencent's highs and lows of 2018 and of 2021 to 2022, without cash dividends.",
            "The earlier prices are as FinancialModelingPrep reports them, adjusted for the shares of JD.com and Meituan that Tencent handed to its own shareholders, so they sit somewhat below the prices quoted at the time; the falls in percent are about the same.",
            "Tencent is one of the largest companies in the Hang Seng Index, so part of the index's fall is Tencent's own.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2018 to 2022", "x": list(w_short.index), "series": [
                {"name": "Tencent", "data": values(w_short["Tencent"], 1)},
                {"name": "Hang Seng", "data": values(w_short["Hang Seng"], 1)},
            ], "format": "number", "markers": markers},
            {"type": "line", "label": "2018 to 2025", "x": list(w.index), "series": [
                {"name": "Tencent", "data": values(w["Tencent"], 1)},
                {"name": "Hang Seng", "data": values(w["Hang Seng"], 1)},
            ], "format": "number", "markers": markers},
        ],
    }
    h = rebased["Hang Seng"]
    raw = close["0700.HK"]
    facts["2018 fall %"] = [peak18, low18, round(float((t[low18] / t[peak18] - 1) * 100), 1), "hsi", round(float((h[low18] / h[peak18] - 1) * 100), 1)]
    facts["2021-22 fall %"] = [peak21, low22, round(float((t[low22] / t[peak21] - 1) * 100), 1), "hsi", round(float((h[low22] / h[peak21] - 1) * 100), 1)]
    for d in ["2018-08-15", "2018-12-31", "2020-12-31", "2021-08-03", "2021-08-31", "2021-12-31", "2022-04-11", "2022-12-30", "2023-12-22", "2024-12-31", "2025-12-31"]:
        i = rebased.loc[:d].index[-1]
        prev = rebased.loc[:d].index[-2]
        facts[f"close {d}"] = [i, rebased.loc[i].round(1).to_dict(), "day %", round(float((raw[i] / raw[prev] - 1) * 100), 1)]
    facts["end 2025 vs 2021 peak %"] = round(float((t.iloc[-1] / t[peak21] - 1) * 100), 1)
    facts["first close above 2018 peak"] = t.loc["2018-11-01":][t.loc["2018-11-01":] > t[peak18]].index[0]
    facts["first close above 2021 peak after"] = (t.loc["2022-01-01":][t.loc["2022-01-01":] > t[peak21]].index[:1]).tolist()

    # yearly accounts, 2014 to 2025, billions of yuan
    y = toolkit(["0700.HK"], key, "2014-01-01", "2025-12-31")
    inc = y.get_income_statement().T.astype(float)
    cf = y.get_cash_flow_statement().T.astype(float)
    for frame in (inc, cf):
        frame.index = [str(p) for p in frame.index]
    years = [str(i) for i in range(2014, 2026)]
    revenue = inc["Revenue"].loc[years] / 1e9
    growth = revenue.pct_change().loc[years[1:]]
    gross = (inc["Gross Profit"] / inc["Revenue"]).loc[years]
    short = [yr for yr in years if yr <= "2022"]

    # 2. revenue and its growth
    rev_markers = [{"x": "2018", "label": "Game freeze"}, {"x": "2021", "label": "Three hours"}]
    out["tcr-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Tencent",
        "subtitle": "Billions of yuan and growth on the year before, 2014 to 2022 and 2014 to 2025",
        "note": [
            "Tencent reports in Chinese yuan and its year ends on 31 December. Revenue covers games, social networks such as WeChat, advertising, payments and cloud computing.",
            "Its revenue grew every year from 2004, the first year in the data, to 2021; 2022 is the first year it fell.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Revenue to 2022", "x": short, "series": [
                {"name": "Revenue", "data": values(revenue.loc[short], 1)},
            ], "format": "number", "markers": rev_markers},
            {"type": "bar", "label": "Growth to 2022", "x": short[1:], "series": [
                {"name": "Revenue growth", "data": values(growth.loc[short[1:]], 3)},
            ], "format": "percent", "markers": rev_markers},
            {"type": "bar", "label": "Revenue to 2025", "x": years, "series": [
                {"name": "Revenue", "data": values(revenue, 1)},
            ], "format": "number", "markers": rev_markers},
        ],
    }
    facts["revenue bn yuan"] = revenue.round(1).to_dict()
    facts["growth %"] = (growth * 100).round(1).to_dict()

    # 3. gross margin, buybacks
    out["tcr-margin"] = {
        "type": "line",
        "title": "Gross margin of Tencent",
        "subtitle": "Gross profit as a share of revenue, 2014 to 2025",
        "note": [
            "Gross profit is revenue minus the direct cost of what Tencent sells, such as the share of game sales paid to app stores and partners, content, servers and payment fees.",
            "Operating income and net income are left out on purpose: they include large gains and losses on Tencent's stakes in other companies, which move them far more than the business does.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [{"name": "Gross margin", "data": values(gross, 3)}],
        "format": "percent",
        "area": False,
        "markers": [{"x": "2018", "label": "Game freeze"}, {"x": "2021", "label": "Three hours"}],
    }
    fcf = cf["Free Cash Flow"].loc[years] / 1e9
    buybacks = -cf["Common Stock Purchased"].loc[years] / 1e9
    dividends = -cf["Common Dividends Paid"].loc[years] / 1e9
    facts["gross margin %"] = (gross * 100).round(1).to_dict()
    facts["fcf bn"] = fcf.round(1).to_dict()
    facts["buybacks bn"] = buybacks.round(1).to_dict()
    facts["dividends bn"] = dividends.round(1).to_dict()
    facts["payout 2022-2025 % of fcf"] = round(float((buybacks.loc["2022":].sum() + dividends.loc["2022":].sum()) / fcf.loc["2022":].sum() * 100), 1)
    facts["buybacks 2022-2025 bn"] = round(float(buybacks.loc["2022":].sum()), 1)
    shares = inc["Weighted Average Shares"].loc[years] / 1e9
    facts["shares bn"] = shares.round(3).to_dict()
    facts["share count change 2021-2025 %"] = round(float((shares["2025"] / shares["2021"] - 1) * 100), 1)

    # 4. Then and Now: NetEase against the S&P 500, 21 December 2023 = 100
    n = toolkit(["NTES"], key, "2023-11-01", "2024-02-29", benchmark_ticker="^GSPC")
    nc = n.get_historical_data()["Close"][["NTES", "Benchmark"]].astype(float)
    nc.index = nc.index.astype(str)
    nc = nc.loc["2023-12-01":"2024-02-29"].dropna()
    base = nc.loc["2023-12-21"]
    nr = nc / base * 100
    nr.columns = ["NetEase", "S&P 500"]
    out["tcr-then-now"] = {
        "type": "line",
        "title": "Share price of NetEase against the S&P 500",
        "subtitle": "Daily closes, 21 December 2023 = 100, 1 December 2023 to 29 February 2024",
        "note": [
            "NetEase's American depositary shares in New York and the S&P 500 are set to 100 at their closes on 21 December 2023, the day before the draft rules were published, without dividends.",
            "NetEase's shares in Hong Kong fell further on the day itself, as they traded while the rules came out; the New York shares had the rest of the day to recover part of the loss.",
        ],
        "source": PRICES,
        "x": list(nr.index),
        "series": [
            {"name": "NetEase", "data": values(nr["NetEase"], 1)},
            {"name": "S&P 500", "data": values(nr["S&P 500"], 1)},
        ],
        "format": "number",
        "markers": [{"x": "2023-12-22", "label": "Draft rules"}, {"x": snap(nr.index, "2024-01-22"), "label": "Draft pulled"}],
    }
    ne = nr["NetEase"]
    facts["ntes 22 dec %"] = round(float(ne.loc["2023-12-22"] - 100), 1)
    facts["ntes low"] = [ne.idxmin(), round(float(ne.min()), 1)]
    facts["ntes first close >= 100 after"] = ne.loc["2023-12-23":][ne.loc["2023-12-23":] >= 100].index[:1].tolist()
    facts["ntes 2024-01-22..23"] = ne.loc["2024-01-19":"2024-01-24"].round(1).to_dict()
    facts["ntes end feb"] = [ne.index[-1], round(float(ne.iloc[-1]), 1), round(float(nr["S&P 500"].iloc[-1]), 1)]
    facts["tencent 22 dec 2023 day %"] = facts["close 2023-12-22"][3]
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

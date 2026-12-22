"""The charts of /articles/unilever-unification-2020.

Writes assets/data/article-charts/unilever-unification-2020.json and nothing else. Prices come
through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/unilever-unification-2020.py

The two parents are compared through their New York listings, both in dollars and at the same
closing time: UN carries Unilever NV until its last day of trading, 27 November 2020, and UL
Unilever PLC. One NV share and one PLC share had the same claim on the group from 2006, when the
two were made equal, so their ratio is 1 at parity. The data provider has since lowered UL's
earlier prices for Unilever's consolidation of eight new shares for every nine in December 2025,
which UN, delisted in 2020, never had: the script multiplies UL by 8/9 to undo that. The trading
chart sets the euro value of Unilever shares traded in Amsterdam (UNA.AS, the NV share until
November 2020 and the PLC share after it) against the value traded in London (ULVR.L). The share
price chart is ULVR.L against the FTSE 100 (^FTSE). CRH in New York (CRH) and London (CRH.L),
with the S&P 500 (^GSPC), is the Then and Now.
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

SLUG = "unilever-unification-2020"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
PRICES = "Daily prices via FinancialModelingPrep"
TRADING = "Daily prices and volumes via FinancialModelingPrep"
CONSOLIDATION = 8 / 9


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


def history(key, tickers, start_year, end, step=3, **kwargs) -> pd.DataFrame:
    """Daily data fetched a few years at a time, joined into one frame."""
    parts = []
    last = int(end[:4])
    for year in range(start_year, last + 1, step):
        stop = min(f"{year + step - 1}-12-31", end)
        parts.append(toolkit(tickers, key, f"{year}-01-01", stop, **kwargs).get_historical_data())
    frame = pd.concat(parts)
    frame = frame[~frame.index.duplicated()]
    frame.index = frame.index.astype(str)
    return frame


def weekly(frame):
    """The last value of each week, dated on the day it was traded."""
    dates = pd.to_datetime(frame.index)
    return frame.groupby(dates.to_period("W-FRI")).tail(1)


def monthly_sum(frame):
    dates = pd.to_datetime(frame.index)
    out = frame.groupby(dates.to_period("M")).sum()
    out.index = out.index.astype(str)
    return out


def snap(index, day):
    return next(d for d in index if d >= day)


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Unilever NV against Unilever PLC in New York, 2007 to the last day of NV
    ny = history(key, ["UN", "UL"], 2007, "2020-11-27")["Close"][["UN", "UL"]].astype(float).dropna()
    gap = (ny["UN"] / (ny["UL"] * CONSOLIDATION) - 1).loc["2007-01-01":"2020-11-27"]
    gw = weekly(gap)
    g20 = gap.loc["2020-01-02":]
    note_gap = [
        "Both parents compared through their listed shares in New York, in dollars and at the same closing time. From 2006 one NV share and one PLC share had the same claim on the group, and in November 2020 each NV share was swapped for one PLC share, so a gap of zero means the two were priced alike.",
        "The data provider later raised PLC's earlier prices by 9/8 for the consolidation of eight new shares for every nine in December 2025, which NV, delisted in 2020, never had. The chart undoes that by multiplying PLC's prices by 8/9. Prices are without dividends.",
    ]
    out["uln-gap"] = {
        "type": "line",
        "title": "Price of Unilever NV against Unilever PLC",
        "subtitle": "Premium (+) or discount (-) of the NV share to the PLC share in New York, weekly, 2007 to November 2020",
        "note": note_gap,
        "source": PRICES,
        "x": list(gw.index),
        "series": [{"name": "NV premium", "data": values(gw)}],
        "format": "percent",
        "markers": [{"x": snap(gw.index, "2008-09-15"), "label": "Lehman Brothers"}, {"x": snap(gw.index, "2018-03-15"), "label": "Rotterdam plan"}],
    }
    out["uln-gap-2020"] = {
        "type": "line",
        "title": "Price of Unilever NV against Unilever PLC",
        "subtitle": "Premium (+) or discount (-) of the NV share to the PLC share in New York, daily, January to November 2020",
        "note": note_gap[:1] + ["Unilever proposed to fold NV into PLC on 11 June 2020; NV's shareholders voted for it on 21 September and the last day of trading in NV was 27 November 2020. Prices are without dividends, and PLC's are corrected by 8/9 for the consolidation of December 2025."],
        "source": PRICES,
        "x": list(g20.index),
        "series": [{"name": "NV premium", "data": values(g20)}],
        "format": "percent",
        "markers": [{"x": snap(g20.index, "2020-06-11"), "label": "London plan"}, {"x": snap(g20.index, "2020-09-21"), "label": "NV holders vote"}],
    }
    facts["gap yearly mean %"] = (gap.groupby(gap.index.str[:4]).mean() * 100).round(1).to_dict()
    facts["gap mean 2007-2020 %"] = round(float(gap.mean()) * 100, 1)
    facts["gap mean abs %"] = round(float(gap.abs().mean()) * 100, 1)
    facts["gap min/max"] = [gap.idxmin(), round(float(gap.min()) * 100, 1), gap.idxmax(), round(float(gap.max()) * 100, 1)]
    facts["gap mean 2007-2017 %"] = round(float(gap.loc[:"2017-12-31"].mean()) * 100, 1)
    facts["gap mean 2019-01..2020-06-10 %"] = round(float(gap.loc["2019-01-01":"2020-06-10"].mean()) * 100, 1)
    for day in ["2018-03-14", "2018-03-15", "2018-10-04", "2018-10-05", "2020-06-10", "2020-06-11", "2020-09-21", "2020-10-30", "2020-11-27"]:
        d = snap(gap.index, day)
        facts[f"gap {d}"] = round(float(gap.loc[d]) * 100, 2)
    move = ny.loc["2020-06-10":"2020-06-11"]
    facts["UN, UL move 11 June 2020 %"] = ((move.iloc[1] / move.iloc[0] - 1) * 100).round(1).to_dict()

    # 2. Where Unilever shares were traded: Amsterdam against London, by euro value traded
    tr = history(key, ["UNA.AS", "ULVR.L", "EURGBP=X"], 2015, "2025-12-31")
    close, volume = tr["Close"].astype(float), tr["Volume"].astype(float)
    ams = (close["UNA.AS"] * volume["UNA.AS"]).dropna()
    ldn = (close["ULVR.L"] / 100 * volume["ULVR.L"] / close["EURGBP=X"]).dropna()
    both = pd.concat([ams.rename("ams"), ldn.rename("ldn")], axis=1).fillna(0)
    both = both[(both["ams"] > 0) | (both["ldn"] > 0)]
    m = monthly_sum(both)
    share = m["ams"] / (m["ams"] + m["ldn"])
    out["uln-trade"] = {
        "type": "line",
        "title": "Share of Unilever's trading in Amsterdam",
        "subtitle": "Value traded in Amsterdam as a share of Amsterdam and London together, monthly, 2015 to 2025",
        "note": [
            "Euro value of the shares traded on the main market in Amsterdam (Unilever NV until 27 November 2020, Unilever PLC after it) against the value traded on the London Stock Exchange (Unilever PLC), with London's values converted at the day's euro-sterling rate. Trades on other venues and the listing in New York are left out.",
            "The data provider adjusts London's earlier prices and volumes for the share consolidation and the ice cream demerger of December 2025, and Amsterdam's prices switch to the new basis only in December 2025, so London's value traded can be off by up to about a tenth against Amsterdam's; that moves Amsterdam's share by at most about two percentage points.",
        ],
        "source": TRADING,
        "x": list(share.index),
        "series": [{"name": "Amsterdam", "data": values(share)}],
        "format": "percent",
        "area": True,
        "markers": [{"x": "2020-11", "label": "One company"}],
    }
    ys = monthly_sum(both)
    yy = ys.groupby(ys.index.str[:4]).sum()
    facts["ams share yearly %"] = (yy["ams"] / (yy["ams"] + yy["ldn"]) * 100).round(1).to_dict()

    # 3. Unilever in London against the FTSE 100, 10 June 2020 = 100
    px = history(key, ["ULVR.L"], 2020, "2025-12-31", benchmark_ticker="^FTSE")["Close"][["ULVR.L", "Benchmark"]].astype(float).dropna()
    px = px.loc["2020-06-10":]
    px = px / px.iloc[0] * 100
    pe = [("2020-11-30", "One company"), ("2025-12-08", "Ice cream demerged")]

    def tab(frame, label):
        w = weekly(frame)
        marks = [{"x": snap(w.index, d), "label": l} for d, l in pe if d <= w.index[-1]]
        return {"type": "line", "label": label, "x": list(w.index), "series": [
            {"name": "Unilever", "data": values(w["ULVR.L"], 1)},
            {"name": "FTSE 100", "data": values(w["Benchmark"], 1)},
        ], "format": "number", "markers": marks}

    out["uln-price"] = {
        "type": "tabs",
        "title": "Share price of Unilever against the FTSE 100",
        "subtitle": "Weekly close in London, 10 June 2020 = 100, 2020 to 2021 and 2020 to 2025",
        "note": [
            "10 June 2020 is the last close before the plan to make Unilever PLC the single parent. Prices are without dividends and as adjusted by the data provider for the consolidation and the ice cream demerger of December 2025, so the line carries on through the demerger as if the shares of the ice cream business had stayed in.",
        ],
        "source": PRICES,
        "tabs": [tab(px.loc[:"2021-12-31"], "2020 to 2021"), tab(px, "2020 to 2025")],
    }
    for day in ["2020-06-11", "2020-11-27", "2020-11-30", "2020-12-31", "2021-12-31", "2023-12-29", "2025-12-31"]:
        d = snap(px.index, day)
        facts[f"price rebased {d}"] = px.loc[d].round(1).to_dict()
    inc = toolkit(["ULVR.L"], key, "2017-01-01", "2025-12-31").get_income_statement()
    rev = inc.loc["Revenue"].astype(float) / 1e9
    om = inc.loc["Operating Income"].astype(float) / inc.loc["Revenue"].astype(float)
    rev.index, om.index = rev.index.astype(str), om.index.astype(str)
    facts["revenue bn"] = rev.loc["2017":"2025"].round(1).to_dict()
    facts["operating margin %"] = (om.loc["2017":"2025"] * 100).round(1).to_dict()

    # 4. Then and Now: CRH, trading in New York against London, and its share price against the S&P 500
    crh = history(key, ["CRH", "CRH.L", "GBPUSD=X"], 2022, "2025-12-31")
    cc, cv = crh["Close"].astype(float), crh["Volume"].astype(float)
    nyv = (cc["CRH"] * cv["CRH"]).dropna()
    lnv = (cc["CRH.L"] / 100 * cv["CRH.L"] * cc["GBPUSD=X"]).dropna()
    cb = pd.concat([nyv.rename("ny"), lnv.rename("ldn")], axis=1).fillna(0)
    cb = cb[(cb["ny"] > 0) | (cb["ldn"] > 0)]
    cm = monthly_sum(cb)
    cshare = cm["ny"] / (cm["ny"] + cm["ldn"])
    cy = cm.groupby(cm.index.str[:4]).sum()
    facts["crh ny share yearly %"] = (cy["ny"] / (cy["ny"] + cy["ldn"]) * 100).round(1).to_dict()
    facts["crh ny share monthly 2023 %"] = (cshare.loc["2023-01":"2023-12"] * 100).round(1).to_dict()

    cp = history(key, ["CRH"], 2023, "2025-12-31", benchmark_ticker="^GSPC")["Close"][["CRH", "Benchmark"]].astype(float).dropna()
    cp = cp.loc["2023-03-01":]
    cp = cp / cp.iloc[0] * 100
    cpw = weekly(cp)
    crh_events = [("2023-09-25", "New York primary listing"), ("2025-12-22", "Joins S&P 500")]
    out["uln-then-now"] = {
        "type": "tabs",
        "title": "CRH: where its shares were traded, and its share price",
        "subtitle": "Share of value traded in New York, monthly, 2022 to 2025; share price against the S&P 500, 1 March 2023 = 100, to 31 December 2025",
        "note": [
            "Value traded in New York against New York and London together, in dollars, with London's values converted at the day's sterling-dollar rate. Before September 2023 CRH also had a listing in Dublin, which is not in the data and is left out, so New York's share in those months is overstated.",
            "1 March 2023 is the last close before CRH said, with its results of 2 March, it would move its primary listing to New York. Prices are without dividends.",
        ],
        "source": TRADING,
        "tabs": [
            {"type": "line", "label": "Trading in New York", "x": list(cshare.index), "series": [{"name": "New York", "data": values(cshare)}], "format": "percent", "area": True,
             "markers": [{"x": "2023-09", "label": "New York primary listing"}]},
            {"type": "line", "label": "Share price", "x": list(cpw.index), "series": [
                {"name": "CRH", "data": values(cpw["CRH"], 1)},
                {"name": "S&P 500", "data": values(cpw["Benchmark"], 1)},
            ], "format": "number", "markers": [{"x": snap(cpw.index, d), "label": l} for d, l in crh_events]},
        ],
    }
    for day in ["2023-03-02", "2023-09-22", "2023-09-25", "2023-12-29", "2024-12-31", "2025-12-31"]:
        d = snap(cp.index, day)
        facts[f"crh rebased {d}"] = cp.loc[d].round(1).to_dict()
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

"""The charts of /articles/nestle-compounding-1990-2020.

Writes assets/data/article-charts/nestle-compounding-1990-2020.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/nestle-compounding-1990-2020.py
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

SLUG = "nestle-compounding-1990-2020"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
COMMON = {"convert_currency": False, "enforce_source": "FinancialModelingPrep"}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def history(tickers, benchmark, first, last, key, field="Close") -> pd.DataFrame:
    """Daily prices of the tickers with the index, in blocks of two years."""
    parts = []
    start = pd.Timestamp(first)
    while start <= pd.Timestamp(last):
        stop = min(start + pd.DateOffset(years=2) - pd.Timedelta(days=1), pd.Timestamp(last))
        toolkit = Toolkit(tickers, api_key=key, start_date=str(start.date()), end_date=str(stop.date()), benchmark_ticker=benchmark, **COMMON)
        data = toolkit.get_historical_data()
        parts.append(pd.concat({"Close": data["Close"][tickers + ["Benchmark"]], "Adj Close": data["Adj Close"][tickers], "Dividends": data["Dividends"][tickers]}, axis=1))
        start = stop + pd.Timedelta(days=1)
    frame = pd.concat(parts).astype(float)
    frame.index = frame.index.astype(str)
    frame = frame[~frame.index.duplicated()]
    frame = frame[frame["Close"].notna().all(axis=1)]
    counts = frame.groupby(frame.index.str[:4]).size()
    assert (counts.iloc[1:-1] > 240).all(), f"{tickers}: missing days {counts.to_dict()}"
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Nestle against the SMI, last close of 1990 = 100
    zurich = history(["NESN.SW"], "^SSMI", "1990-11-01", END, key)
    close = zurich["Close"]
    base = close.loc[:"1990-12-31"].index[-1]
    rebased = close / close.loc[base] * 100
    names = {"NESN.SW": "Nestlé", "Benchmark": "SMI"}
    short = rebased.loc[base:"2020-12-31"]
    events = [
        {"x": "1997-06-02", "label": "Brabeck takes over"},
        {"x": "2008-04-10", "label": "Bulcke takes over"},
        {"x": "2017-01-03", "label": "Schneider takes over"},
    ]
    out["nes-price"] = {
        "type": "tabs",
        "title": "Share price of Nestlé",
        "subtitle": f"Daily closing price in Zurich, {pd.Timestamp(base):%-d %B %Y} = 100, log scale",
        "note": [
            "Prices are adjusted for share splits and leave out dividends. The SMI is the price index of the largest Swiss companies, also without dividends, and Nestlé is one of its largest members.",
            "The axis is logarithmic, so the same distance on it is the same percentage change at any level.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "1991 to 2020", short, names, "number", 1, log=True, min=50, markers=events), "label": "1991 to 2020"},
            {**chart("line", "1991 to 2025", rebased.loc[base:], names, "number", 1, log=True, min=50, markers=events + [{"x": "2024-08-23", "label": "Schneider goes"}]), "label": "1991 to 2025"},
        ],
    }
    for day in ["1995-12-29", "1997-05-30", "1999-12-30", "2000-12-29", "2002-12-30", "2007-12-28", "2008-04-09", "2009-03-09", "2016-12-30", "2017-06-23", "2017-06-26", "2017-06-27", "2019-12-30", "2020-12-30", "2021-12-30", "2024-08-22", "2024-08-23", "2025-12-30"]:
        facts[f"price {day}"] = rebased.loc[:day].iloc[-1].round(1).to_dict()
    facts["base"] = [base, close.loc[base].round(2).to_dict()]
    facts["max nestle"] = [rebased["NESN.SW"].idxmax(), round(float(rebased["NESN.SW"].max()), 1), round(float(close["NESN.SW"].max()), 2)]
    facts["close chf 2020/2025"] = close.loc[["2020-12-30", "2025-12-30"], "NESN.SW"].to_dict()
    years = (pd.Timestamp("2020-12-31") - pd.Timestamp(base)).days / 365.25
    facts["cagr price 1991-2020"] = (rebased.loc["2020-12-30"] / 100) ** (1 / years) - 1
    facts["2008 drawdown"] = [round(float(rebased.loc["2007":"2009", "NESN.SW"].max()), 1), round(float(rebased.loc["2008":"2009", "NESN.SW"].min()), 1)]
    peak_smi = rebased.loc["2007":"2009", "Benchmark"]
    facts["2008 drawdown smi"] = [round(float(peak_smi.max()), 1), round(float(rebased.loc["2008":"2009", "Benchmark"].min()), 1)]

    # 2. dividends per share and cash returned to shareholders
    dividends = zurich["Dividends"]["NESN.SW"].fillna(0)
    per_year = dividends[dividends > 0].groupby(lambda day: day[:4]).sum()
    per_year = per_year.loc["2002":"2025"]
    toolkit = Toolkit(["NESN.SW"], api_key=key, start_date="1997-01-01", end_date=END, **COMMON)
    income = toolkit.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    cash = toolkit.get_cash_flow_statement().T.astype(float)
    cash.index = cash.index.astype(str)
    balance = toolkit.get_balance_sheet_statement().T.astype(float)
    balance.index = balance.index.astype(str)
    returned = pd.DataFrame({
        "dividends": -cash["Common Dividends Paid"] / 1e9,
        "buybacks": -cash["Common Stock Purchased"] / 1e9,
        "fcf": cash["Free Cash Flow"] / 1e9,
        "debt": balance["Total Debt"] / 1e9,
    }).loc["1998":"2025"]
    out["nes-cash"] = {
        "type": "tabs",
        "title": "Dividends and share buybacks of Nestlé",
        "subtitle": "Swiss francs, dividend per share from 2002 and cash paid out per year from 1998, to 2025",
        "note": [
            "The dividend per share is the amount paid out in each calendar year, for the year before, adjusted for the ten-for-one share split of 2008 and in Swiss francs. The data has no dividends before 2002.",
            "Dividends and buybacks are the cash Nestlé paid out in each financial year, from its cash flow statement. Free cash flow is cash from operations minus capital spending. Total debt is at the end of each year.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "Dividend per share in Swiss francs, paid 2002 to 2025", per_year.to_frame("d"), {"d": "Dividend per share"}, "number", 2), "label": "Dividend per share"},
            {**chart("bar", "Billions of Swiss francs per year, 1998 to 2025", returned, {"dividends": "Dividends", "buybacks": "Buybacks"}, "number", 2, stack=True), "label": "Cash paid out"},
            {**chart("line", "Billions of Swiss francs per year, 1998 to 2025", returned, {"fcf": "Free cash flow", "debt": "Total debt"}, "number", 2), "label": "Free cash flow and debt"},
        ],
    }
    facts["dps"] = per_year.round(2).to_dict()
    facts["returned"] = returned.round(1).to_dict(orient="index")
    facts["paid out 2017-2025 vs fcf"] = [round(float((returned.loc["2017":"2025", "dividends"] + returned.loc["2017":"2025", "buybacks"]).sum()), 1), round(float(returned.loc["2017":"2025", "fcf"].sum()), 1)]
    facts["paid out 1998-2016 vs fcf"] = [round(float((returned.loc["1998":"2016", "dividends"] + returned.loc["1998":"2016", "buybacks"]).sum()), 1), round(float(returned.loc["1998":"2016", "fcf"].sum()), 1)]
    facts["shares diluted"] = (income["Weighted Average Shares Diluted"] / 1e9).round(3).loc["2005":].to_dict()
    adj = zurich["Adj Close"]["NESN.SW"]
    start_tr = adj.loc[:"2001-12-31"].index[-1]
    facts["total return 2001-2020"] = [round(float(adj.loc["2020-12-30"] / adj.loc[start_tr]), 2), round(float(close.loc["2020-12-30", "NESN.SW"] / close.loc[start_tr, "NESN.SW"]), 2), round(float(close.loc["2020-12-30", "Benchmark"] / close.loc[start_tr, "Benchmark"]), 2)]
    facts["total return 2001-2025"] = [round(float(adj.loc["2025-12-30"] / adj.loc[start_tr]), 2), round(float(close.loc["2025-12-30", "NESN.SW"] / close.loc[start_tr, "NESN.SW"]), 2)]
    yearend = close["NESN.SW"].groupby(lambda day: day[:4]).last()
    facts["yield"] = (per_year / yearend.shift(1).reindex(per_year.index)).round(4).to_dict()

    # 3. revenue and margins
    money = pd.DataFrame({
        "revenue": income["Revenue"] / 1e9,
        "gross": income["Gross Profit"] / income["Revenue"],
        "operating": income["Operating Income"] / income["Revenue"],
    }).loc["1998":"2025"]
    alcon = [{"x": "2010", "label": "Alcon sold"}]
    out["nes-margins"] = {
        "type": "tabs",
        "title": "Revenue and operating margin of Nestlé",
        "subtitle": "Swiss francs and share of revenue per financial year, 1998 to 2025",
        "note": [
            "Financial years end on 31 December. Revenue is in Swiss francs, the currency Nestlé reports in, while most of its sales are made abroad, so a stronger franc lowers the figures.",
            "Nestlé sold its stake in the eye-care company Alcon to Novartis in 2010. The revenue figures for 2008 to 2010 are the ones restated later and differ from what Nestlé reported at the time; the step down from 2007 to 2011 comes from the sale of Alcon and a stronger franc, not from falling sales. The operating margin is operating income over revenue as reported, so it includes restructuring costs and write-downs in the years they were booked.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "Billions of Swiss francs per year, 1998 to 2025", money, {"revenue": "Revenue"}, "number", 2, markers=alcon), "label": "Revenue"},
            {**chart("line", "Operating income as a share of revenue, 1998 to 2025", money, {"operating": "Operating margin"}, "percent", 4, area=True, markers=alcon), "label": "Operating margin"},
        ],
    }
    facts["money"] = money.round(3).to_dict(orient="index")

    # 4. Then and Now: Diageo against the FTSE 100
    london = history(["DGE.L"], "^FTSE", "2020-01-01", END, key)
    dclose = london["Close"]
    dbase = dclose.loc[:"2021-12-31"].index[-1]
    then = dclose.loc["2020-01-01":] / dclose.loc[dbase] * 100
    out["nes-then-now"] = {
        **chart("line", "Share price of Diageo", then, {"DGE.L": "Diageo", "Benchmark": "FTSE 100"}, "number", 1),
        "subtitle": f"Daily closing price in London, {pd.Timestamp(dbase):%-d %B %Y} = 100, January 2020 to December 2025",
        "markers": [{"x": "2023-11-10", "label": "Latin America warning"}, {"x": "2025-07-16", "label": "Chief executive goes"}],
        "note": [
            "Prices leave out dividends. The FTSE 100 is the price index, also without dividends.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
    }
    for day in ["2021-12-31", "2023-11-09", "2023-11-10", "2024-12-31", "2025-07-16", "2025-12-31"]:
        facts[f"dge {day}"] = then.loc[:day].iloc[-1].round(1).to_dict()
    facts["dge max"] = [then["DGE.L"].idxmax(), round(float(then["DGE.L"].max()), 1)]
    facts["dge day 2023-11-10"] = (dclose.loc["2023-11-10"] / dclose.loc[:"2023-11-09"].iloc[-1] - 1).round(4).to_dict()
    dt = Toolkit(["DGE.L"], api_key=key, start_date="2015-01-01", end_date=END, **COMMON)
    dinc = dt.get_income_statement().T.astype(float)
    dinc.index = dinc.index.astype(str)
    facts["dge income"] = pd.DataFrame({"rev": dinc["Revenue"] / 1e9, "op": dinc["Operating Income"] / dinc["Revenue"]}).round(3).loc["2018":].to_dict(orient="index")
    return out, facts


def check_markers(spec) -> None:
    for tab in spec.get("tabs", [spec]):
        for marker in tab.get("markers", []):
            assert marker["x"] in tab["x"], f"marker {marker} not on the axis of {tab['title']}"


if __name__ == "__main__":
    data, facts = charts()
    for spec in data.values():
        check_markers(spec)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))

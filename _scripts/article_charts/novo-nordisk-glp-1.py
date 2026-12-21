"""The charts of /articles/novo-nordisk-glp-1.

Writes assets/data/article-charts/novo-nordisk-glp-1.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/novo-nordisk-glp-1.py

Novo Nordisk (NOVO-B.CO) reports in Danish kroner and its financial year is the calendar year.
Market values are the Finance Toolkit's daily market cap (close times the weighted average
diluted shares of that year), turned into US dollars with the daily exchange rates; LVMH
(MC.PA) is the company it passed in 2023. Eli Lilly (LLY) against the S&P 500 (^GSPC) is the
Then and Now.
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

SLUG = "novo-nordisk-glp-1"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices and exchange rates via FinancialModelingPrep and Yahoo Finance"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, **kwargs)


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last row of each week, dated on the day it was traded, to keep the long chart light."""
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
    years = [str(y) for y in range(2010, 2026)]

    # 1. revenue, 2010 to 2025, billions of Danish kroner
    novo = toolkit(["NOVO-B.CO"], key, "2010-01-01", "2025-12-31", enforce_source="FinancialModelingPrep")
    inc = novo.get_income_statement().astype(float)
    inc.columns = inc.columns.astype(str)
    cf = novo.get_cash_flow_statement().astype(float)
    cf.columns = cf.columns.astype(str)
    bs = novo.get_balance_sheet_statement().astype(float)
    bs.columns = bs.columns.astype(str)
    revenue = inc.loc["Revenue", years] / 1e9
    out["nvo-revenue"] = {
        "type": "bar",
        "title": "Revenue of Novo Nordisk",
        "subtitle": "Billions of Danish kroner, 2010 to 2025",
        "note": [
            "Novo Nordisk reports in Danish kroner and its financial year is the calendar year. Ozempic was approved in the United States in December 2017 and sold from 2018; Wegovy was approved in June 2021.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [{"name": "Revenue", "data": values(revenue, 1)}],
        "format": "number",
        "markers": [{"x": "2018", "label": "Ozempic"}, {"x": "2021", "label": "Wegovy"}],
    }
    facts["revenue bn DKK"] = revenue.round(1).to_dict()

    # 2. gross and operating margin, 2010 to 2025, percent of revenue
    gross = inc.loc["Gross Profit", years] / inc.loc["Revenue", years] * 100
    operating = inc.loc["Operating Income", years] / inc.loc["Revenue", years] * 100
    net = inc.loc["Net Income", years] / inc.loc["Revenue", years] * 100
    out["nvo-margins"] = {
        "type": "line",
        "title": "Gross and operating margin of Novo Nordisk",
        "subtitle": "Percent of revenue, 2010 to 2025",
        "note": [
            "The gross margin is revenue minus the cost of making the drugs, as a share of revenue. The operating margin is what is left after research, sales and administration as well.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": "Gross margin", "data": values(gross / 100, 4)},
            {"name": "Operating margin", "data": values(operating / 100, 4)},
        ],
        "format": "percent",
        "markers": [{"x": "2018", "label": "Ozempic"}, {"x": "2021", "label": "Wegovy"}],
    }
    facts["gross margin %"] = gross.round(1).to_dict()
    facts["operating margin %"] = operating.round(1).to_dict()
    facts["net margin %"] = net.round(1).to_dict()
    facts["net income bn DKK"] = (inc.loc["Net Income", years] / 1e9).round(1).to_dict()

    # 3. cash: operating cash flow against capital spending and acquisitions, 2015 to 2025; net debt
    c_years = [str(y) for y in range(2015, 2026)]
    ocf = cf.loc["Cash Flow from Operations", c_years] / 1e9
    capex = -cf.loc["Capital Expenditure", c_years] / 1e9
    acquisitions = -cf.loc["Acquisitions", c_years] / 1e9
    net_debt = bs.loc["Net Debt", c_years] / 1e9
    buybacks = -cf.loc["Common Stock Purchased", c_years] / 1e9
    dividends = -cf.loc["Dividends Paid", c_years] / 1e9
    building = capex + acquisitions.clip(lower=0)
    payouts = dividends + buybacks
    out["nvo-cash"] = {
        "type": "tabs",
        "title": "Cash flow, investment and net debt of Novo Nordisk",
        "subtitle": "Billions of Danish kroner, 2015 to 2025",
        "note": [
            "Factories and acquisitions is capital spending (the money spent on factories and equipment) plus the cash paid for companies and sites bought, of which the largest is the three Catalent factories in December 2024. Dividends and buybacks is the cash paid to shareholders, including the shares Novo Nordisk bought back.",
            "Net debt is borrowings minus cash and cash equivalents; below zero, the company held more cash than debt.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "Cash in and out", "x": c_years, "series": [
                {"name": "Operating cash flow", "data": values(ocf, 1)},
                {"name": "Factories and acquisitions", "data": values(building, 1)},
                {"name": "Dividends and buybacks", "data": values(payouts, 1)},
            ], "format": "number"},
            {"type": "bar", "label": "Net debt", "x": c_years, "series": [
                {"name": "Net debt", "data": values(net_debt, 1)},
            ], "format": "number", "markers": [{"x": "2024", "label": "Catalent sites"}]},
        ],
    }
    facts["operating cash flow bn"] = ocf.round(1).to_dict()
    facts["capex bn"] = capex.round(1).to_dict()
    facts["acquisitions bn"] = acquisitions.round(1).to_dict()
    facts["buybacks bn"] = buybacks.round(1).to_dict()
    facts["factories and acquisitions bn"] = building.round(1).to_dict()
    facts["dividends and buybacks bn"] = payouts.round(1).to_dict()
    facts["net debt issued bn"] = (cf.loc["Net Debt Issued", c_years] / 1e9).round(1).to_dict()
    facts["gap ocf minus uses bn"] = (ocf - building - payouts).round(1).to_dict()
    facts["net debt bn"] = net_debt.round(1).to_dict()
    facts["total debt bn"] = (bs.loc["Total Debt", c_years] / 1e9).round(1).to_dict()
    facts["dividends paid bn"] = (-cf.loc["Dividends Paid", c_years] / 1e9).round(1).to_dict()
    facts["capex % revenue"] = (capex / (inc.loc["Revenue", c_years] / 1e9) * 100).round(1).to_dict()

    # 4. market value of Novo Nordisk and LVMH in billions of US dollars, 2017 to 2025
    mv = toolkit(["NOVO-B.CO", "MC.PA"], key, "2017-01-01", "2025-12-31", enforce_source="FinancialModelingPrep").ratios.get_market_cap(show_daily=True)
    mv.index = mv.index.astype(str)
    fx = toolkit(["DKK=X", "EURUSD=X"], key, "2017-01-01", "2025-12-31", enforce_source="YahooFinance").get_historical_data()["Close"][["DKK=X", "EURUSD=X"]]
    fx.index = fx.index.astype(str)
    fx = fx.reindex(mv.index).ffill()
    usd = pd.DataFrame({
        "Novo Nordisk": mv["NOVO-B.CO"] / fx["DKK=X"] / 1e9,
        "LVMH": mv["MC.PA"] * fx["EURUSD=X"] / 1e9,
    }).ffill().loc["2017-01-03":]
    usd_w = weekly(usd)
    peak = usd["Novo Nordisk"].idxmax()
    first_above = usd.index[(usd["Novo Nordisk"] > usd["LVMH"]) & (usd.index >= "2023-01-01")][0]
    marks = [
        {"x": snap(usd_w.index, "2021-06-04"), "label": "Wegovy"},
        {"x": snap(usd_w.index, "2023-09-01"), "label": "Passes LVMH"},
        {"x": snap(usd_w.index, peak), "label": "Record"},
    ]
    # Novo's share price against the OMX Copenhagen 25, 29 December 2017 = 100
    p = toolkit(["NOVO-B.CO"], key, "2017-01-01", "2025-12-31", enforce_source="YahooFinance", benchmark_ticker="^OMXC25").get_historical_data()["Close"][["NOVO-B.CO", "Benchmark"]].astype(float).dropna()
    p.index = p.index.astype(str)
    p_r = p.loc["2017-12-29":] / p.loc["2017-12-29"] * 100
    p_w = weekly(p_r)
    p_marks = [
        {"x": snap(p_w.index, "2021-06-04"), "label": "Wegovy"},
        {"x": snap(p_w.index, "2023-09-01"), "label": "Passes LVMH"},
        {"x": snap(p_w.index, "2024-06-25"), "label": "Record"},
    ]
    out["nvo-value"] = {
        "type": "tabs",
        "title": "Market value and share price of Novo Nordisk",
        "note": [
            "Market value is the daily close times the weighted average number of shares of that year, Novo Nordisk's unlisted A shares included, turned into US dollars at that day's exchange rate. It differs a little from the figures quoted at the time, which use the shares outstanding on the day: on these figures Novo Nordisk first passed LVMH, the French luxury goods group, late in August 2023, a few days before the 1 September that reports at the time named.",
            "The share price is the B share in Copenhagen in Danish kroner, without dividends, against the OMX Copenhagen 25 index of the 25 most traded Danish shares. The Copenhagen exchange was closed on 31 December 2025, so the series end on 30 December.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "Market value", "subtitle": "Billions of US dollars, weekly, 2017 to 2025", "x": list(usd_w.index), "series": [
                {"name": c, "data": values(usd_w[c], 1)} for c in ["Novo Nordisk", "LVMH"]
            ], "format": "number", "markers": marks},
            {"type": "line", "label": "Share price", "subtitle": "Weekly close, 29 December 2017 = 100, 2018 to 2025", "x": list(p_w.index), "series": [
                {"name": n, "data": values(p_w[c], 1)} for c, n in [("NOVO-B.CO", "Novo Nordisk"), ("Benchmark", "OMX Copenhagen 25")]
            ], "format": "number", "markers": p_marks},
        ],
    }
    facts["first day Novo above LVMH in 2023"] = first_above
    facts["Novo record market value"] = [peak, round(float(usd.loc[peak, "Novo Nordisk"]), 1)]
    for day in ["2017-01-03", "2017-12-29", "2021-06-04", "2023-08-31", "2023-09-01", "2023-12-29", "2024-06-25", "2024-12-31", "2025-12-30"]:
        d = snap(usd.index, day)
        facts[f"value usd bn {d}"] = usd.loc[d].round(1).to_dict()
    below = usd.index[(usd["Novo Nordisk"] < usd["LVMH"]) & (usd.index > peak)]
    facts["first day Novo below LVMH after record"] = below[0] if len(below) else None

    for a, b in [("2017-12-29", "2024-06-25"), ("2024-06-25", "2025-12-30"), ("2017-12-29", "2025-12-30")]:
        facts[f"novo price change {a} to {b} %"] = ((p.loc[snap(p.index, b)] / p.loc[snap(p.index, a)] - 1) * 100).round(1).to_dict()
    r = p.pct_change() * 100
    facts["novo days aug 2023"] = r["NOVO-B.CO"].loc["2023-08-07":"2023-08-10"].round(1).to_dict()

    # 5. Then and Now: Eli Lilly against the S&P 500, 31 December 2021 = 100, to 31 December 2025
    lly = toolkit(["LLY"], key, "2021-12-01", "2025-12-31", enforce_source="FinancialModelingPrep", benchmark_ticker="^GSPC").get_historical_data()["Close"][["LLY", "Benchmark"]].astype(float).dropna()
    lly.index = lly.index.astype(str)
    lly = lly.loc["2021-12-31":]
    lly_r = lly / lly.iloc[0] * 100
    lly_w = weekly(lly_r)
    out["nvo-then-now"] = {
        "type": "line",
        "title": "Share price of Eli Lilly against the S&P 500",
        "subtitle": "Weekly close, 31 December 2021 = 100, 2022 to 2025",
        "note": [
            "Prices are without dividends. Mounjaro was approved for type 2 diabetes in the United States in May 2022 and, as Zepbound, for weight loss in November 2023.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "x": list(lly_w.index),
        "series": [{"name": n, "data": values(lly_w[c], 1)} for c, n in [("LLY", "Eli Lilly"), ("Benchmark", "S&P 500")]],
        "format": "number",
        "markers": [
            {"x": snap(lly_w.index, "2022-05-13"), "label": "Mounjaro"},
            {"x": snap(lly_w.index, "2023-11-08"), "label": "Zepbound"},
            {"x": snap(lly_w.index, "2025-11-21"), "label": "$1 trillion"},
        ],
    }
    for day in ["2021-12-31", "2022-05-13", "2023-11-08", "2025-11-21", "2025-12-31"]:
        d = snap(lly.index, day)
        facts[f"lly {d}"] = lly.loc[d].round(2).to_dict()
        facts[f"lly rebased {d}"] = lly_r.loc[d].round(1).to_dict()
    li = toolkit(["LLY"], key, "2019-01-01", "2025-12-31", enforce_source="FinancialModelingPrep").get_income_statement().astype(float)
    li.columns = li.columns.astype(str)
    facts["lly revenue bn"] = (li.loc["Revenue"] / 1e9).round(1).to_dict()
    facts["lly net income bn"] = (li.loc["Net Income"] / 1e9).round(1).to_dict()
    facts["lly operating margin %"] = (li.loc["Operating Income"] / li.loc["Revenue"] * 100).round(1).to_dict()
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

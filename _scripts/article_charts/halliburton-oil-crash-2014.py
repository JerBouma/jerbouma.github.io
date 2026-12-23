"""The charts of /articles/halliburton-oil-crash-2014.

Writes assets/data/article-charts/halliburton-oil-crash-2014.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/halliburton-oil-crash-2014.py

Halliburton (HAL), the oil services company, through the oil price fall of 2014 to 2016, with its
failed purchase of Baker Hughes (agreed 17 November 2014, dropped 1 May 2016). Charts: Halliburton's
revenue against the capital spending of five US oil producers, its gross and operating margins, and
its share price against WTI crude and the S&P 500 from June 2014. Schlumberger (SLB) in the oil
price fall of 2020 is the Then and Now, with the same five producers.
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

SLUG = "halliburton-oil-crash-2014"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRODUCERS = ["COP", "EOG", "DVN", "APA", "OXY"]


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def statements(tickers, key, start="2009-01-01"):
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    frames = []
    for frame in (toolkit.get_income_statement(), toolkit.get_balance_sheet_statement(), toolkit.get_cash_flow_statement()):
        frame = frame.astype(float)
        frame.columns = [str(c) for c in frame.columns]
        frames.append(frame)
    return frames


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    income, balance, cash = statements(["HAL"], key)
    years = [str(y) for y in range(2010, 2026)]
    short_years = [str(y) for y in range(2010, 2018)]

    # 1. Halliburton's revenue against the capital spending of five US oil producers
    revenue = income.loc["Revenue", years] / 1e9
    _, _, pcash = statements(PRODUCERS, key)
    capex = -pcash.xs("Capital Expenditure", level=1)[years].sum() / 1e9
    facts["producer capex bn"] = (-pcash.xs("Capital Expenditure", level=1)[years] / 1e9).round(2).to_dict()

    def revenue_tab(label, ys, markers):
        return {"type": "bar", "label": label, "x": ys, "series": [
            {"name": "Halliburton revenue", "data": values(revenue[ys], 2)},
            {"name": "Investment of five US oil producers", "data": values(capex[ys], 2)},
        ], "format": "number", "markers": markers}

    out["hal-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Halliburton and the capital spending of five US oil producers",
        "subtitle": "Billions of US dollars, years to 31 December",
        "note": [
            "The five producers are ConocoPhillips, EOG Resources, Devon Energy, APA (Apache) and Occidental Petroleum, whose accounts run through the whole period. Their capital spending is the cash they put into wells, fields and equipment each year, as reported in their cash flow statements, including what they spent outside the United States. Devon's figure for 2014 includes about $6 billion for the Eagle Ford fields it bought that year; without Devon the cut from 2014 to 2016 is about the same, 73% against 72%.",
            "They are a small sample of Halliburton's customers, which also include the national oil companies of the Middle East and Latin America, so the bars show the direction of spending rather than Halliburton's market.",
        ],
        "source": SOURCE,
        "tabs": [
            revenue_tab("2010 to 2017", short_years, [{"x": "2014", "label": "Oil price falls"}]),
            revenue_tab("2010 to 2025", years, [{"x": "2014", "label": "Oil price falls"}, {"x": "2020", "label": "Pandemic"}]),
        ],
    }
    facts["revenue bn"] = revenue.round(2).to_dict()
    facts["producer capex total bn"] = capex.round(2).to_dict()

    # 2. Gross and operating margin
    gross = income.loc["Gross Profit", years] / income.loc["Revenue", years]
    operating = income.loc["Operating Income", years] / income.loc["Revenue", years]
    out["hal-margin"] = {
        "type": "line",
        "title": "Gross and operating margin of Halliburton",
        "subtitle": "Share of revenue, years to 31 December, 2010 to 2025",
        "note": [
            "Gross margin is revenue less the cost of providing the services, as a share of revenue. Operating margin also takes off overheads and the impairments and other charges Halliburton booked, which it reports as part of its operating income.",
            "The operating loss of 2016 includes the $3.5 billion Halliburton paid Baker Hughes when the merger was dropped and the write-downs of equipment and other assets after the oil price fell.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": "Gross margin", "data": values(gross, 4)},
            {"name": "Operating margin", "data": values(operating, 4)},
        ],
        "format": "percent",
        "markers": [{"x": "2014", "label": "Deal agreed"}, {"x": "2016", "label": "Deal dropped"}],
    }
    facts["gross margin %"] = (gross * 100).round(1).to_dict()
    facts["operating margin %"] = (operating * 100).round(1).to_dict()
    facts["operating income bn"] = (income.loc["Operating Income", years] / 1e9).round(2).to_dict()
    facts["net income bn"] = (income.loc["Net Income", years] / 1e9).round(2).to_dict()
    facts["total debt bn"] = (balance.loc["Total Debt", years] / 1e9).round(2).to_dict()
    facts["cash bn"] = (balance.loc["Cash and Cash Equivalents", years] / 1e9).round(2).to_dict()
    facts["net debt bn"] = (balance.loc["Net Debt", years] / 1e9).round(2).to_dict()
    facts["operating cash flow bn"] = (cash.loc["Operating Cash Flow", years] / 1e9).round(2).to_dict()
    facts["capex bn"] = (cash.loc["Capital Expenditure", years] / 1e9).round(2).to_dict()
    facts["dividends bn"] = (cash.loc["Dividends Paid", years] / 1e9).round(2).to_dict()

    # 3. Share price against WTI and the S&P 500, monthly averages, June 2014 = 100
    prices = Toolkit(["HAL", "SLB"], api_key=key, start_date="2014-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    close = prices.get_historical_data()["Close"][["HAL", "SLB", "Benchmark"]].astype(float)
    close.index = pd.to_datetime(close.index.astype(str))
    daily = close.copy()
    daily.index = daily.index.strftime("%Y-%m-%d")
    facts["day moves %"] = {d: (daily.pct_change() * 100).loc[d].round(1).to_dict() for d in ["2014-11-13", "2014-11-14", "2014-11-17", "2014-11-18", "2016-04-06", "2016-05-02"]}
    facts["close"] = {d: daily.loc[d].round(2).to_dict() for d in ["2014-06-30", "2014-07-23", "2014-11-14", "2014-11-17", "2016-12-30", "2025-12-31"]}
    window = daily.loc["2014-01-01":"2016-12-31"]
    facts["high and low 2014 to 2016"] = {n: [window[n].idxmax(), round(float(window[n].max()), 2), window[n].idxmin(), round(float(window[n].min()), 2)] for n in ["HAL", "SLB", "Benchmark"]}

    monthly = close.resample("MS").mean()
    monthly.index = monthly.index.strftime("%Y-%m")
    economics = Economics(start_date="2014-01-01", end_date="2025-12-31")
    oil = economics.get_commodity_prices(commodity=["Crude oil WTI"])
    oil.index = [str(i)[:7] for i in oil.index]
    monthly["WTI"] = oil["Crude oil WTI"].astype(float)
    monthly = monthly.loc["2014-06":"2025-12"].rename(columns={"HAL": "Halliburton", "Benchmark": "S&P 500", "WTI": "WTI crude oil"})
    rebased = monthly / monthly.loc["2014-06"] * 100
    names = ["Halliburton", "WTI crude oil", "S&P 500"]
    short = rebased.loc[:"2017-12"]
    markers = [{"x": "2014-11", "label": "Baker Hughes deal"}, {"x": "2016-05", "label": "Deal dropped"}]
    out["hal-price"] = {
        "type": "tabs",
        "title": "Share price of Halliburton against WTI crude oil and the S&P 500",
        "subtitle": "Monthly averages, June 2014 = 100",
        "note": [
            "The share prices are the average of the daily closes in each month and the oil price is the World Bank's monthly average for West Texas Intermediate, the American crude. All lines are set to 100 in June 2014, the month the oil price peaked. Dividends are left out.",
        ],
        "source": "Daily prices via Yahoo Finance; World Bank commodity price data (Pink Sheet)",
        "tabs": [
            {"type": "line", "label": "2014 to 2017", "x": list(short.index), "series": [
                {"name": n, "data": values(short[n], 1)} for n in names
            ], "format": "number", "markers": markers},
            {"type": "line", "label": "2014 to 2025", "x": list(rebased.index), "series": [
                {"name": n, "data": values(rebased[n], 1)} for n in names
            ], "format": "number", "markers": markers + [{"x": "2020-04", "label": "Pandemic"}]},
        ],
    }
    facts["rebased monthly"] = {m: rebased.loc[m].round(1).to_dict() for m in ["2014-11", "2015-12", "2016-01", "2016-02", "2016-05", "2016-12", "2017-12", "2020-03", "2020-04", "2022-12", "2025-12"]}
    facts["monthly levels"] = {m: monthly.loc[m].round(2).to_dict() for m in ["2014-06", "2016-01", "2016-12", "2025-12"]}
    facts["slb rebased monthly"] = {m: round(float(rebased.loc[m, "SLB"]), 1) for m in ["2016-01", "2016-12", "2025-12"]}

    # 4. Then and Now: Schlumberger in the oil price fall of 2020
    sincome, sbalance, scash = statements(["SLB"], key, start="2016-01-01")
    sy = [str(y) for y in range(2017, 2022)]
    out["hal-then-now"] = {
        "type": "bar",
        "title": "Revenue of Schlumberger and the capital spending of five US oil producers",
        "subtitle": "Billions of US dollars, years to 31 December, 2017 to 2021",
        "note": [
            "The five producers are the same as in the chart of Halliburton's revenue: ConocoPhillips, EOG Resources, Devon Energy, APA (Apache) and Occidental Petroleum. Their capital spending is the cash they put into wells, fields and equipment, as reported in their cash flow statements. Occidental's figures include Anadarko from August 2019.",
            "Schlumberger works for oil companies around the world, far more outside North America than Halliburton, so these five producers are only a small part of its customers.",
        ],
        "source": SOURCE,
        "x": sy,
        "series": [
            {"name": "Schlumberger revenue", "data": values(sincome.loc["Revenue", sy] / 1e9, 2)},
            {"name": "Investment of five US oil producers", "data": values(capex[sy], 2)},
        ],
        "format": "number",
        "markers": [{"x": "2020", "label": "Pandemic"}],
    }
    sy2 = [str(y) for y in range(2017, 2026)]
    facts["slb revenue bn"] = (sincome.loc["Revenue", sy2] / 1e9).round(2).to_dict()
    facts["slb net income bn"] = (sincome.loc["Net Income", sy2] / 1e9).round(2).to_dict()
    facts["slb operating cash flow bn"] = (scash.loc["Operating Cash Flow", sy2] / 1e9).round(2).to_dict()
    facts["slb dividends bn"] = (scash.loc["Dividends Paid", sy2] / 1e9).round(2).to_dict()
    facts["slb total debt bn"] = (sbalance.loc["Total Debt", sy2] / 1e9).round(2).to_dict()
    facts["producer capex 2019-2021"] = {y: round(float(capex[y]), 2) for y in ["2019", "2020", "2021"]}
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

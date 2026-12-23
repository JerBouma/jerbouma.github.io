"""The charts of /articles/occidental-anadarko-bid-2019.

Writes assets/data/article-charts/occidental-anadarko-bid-2019.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/occidental-anadarko-bid-2019.py

Occidental Petroleum (OXY) outbid Chevron (CVX) for Anadarko in the spring of 2019 and completed the
purchase on 8 August 2019. Charts: Occidental's total debt from 2014, the share prices of Occidental
and Chevron against the S&P 500 from the last close before Chevron's agreement (11 April 2019), and
Occidental's net income against its operating cash flow. Baxter (BAX) and its purchase of Hillrom
(announced 2 September 2021) is the Then and Now.

FinancialModelingPrep restates Occidental's revenue for 2024 and 2025 without OxyChem, sold in 2025,
so no chart uses revenue. Net income is the profit attributable to common shareholders, after the
preferred dividends paid to Berkshire Hathaway.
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

SLUG = "occidental-anadarko-bid-2019"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    w = frame.copy()
    w.index = pd.to_datetime(w.index)
    w = w.resample("W-FRI").last().dropna()
    w.index = w.index.strftime("%Y-%m-%d")
    return w


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # Occidental's statements, 2014 to 2025
    toolkit = Toolkit(["OXY"], api_key=key, start_date="2013-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    balance = toolkit.get_balance_sheet_statement().astype(float)
    income = toolkit.get_income_statement().astype(float)
    cash = toolkit.get_cash_flow_statement().astype(float)
    for frame in (balance, income, cash):
        frame.columns = [str(c) for c in frame.columns]
    years = [str(y) for y in range(2014, 2026)]

    # 1. Total debt
    debt = balance.loc["Total Debt", years] / 1e9
    pref = balance.loc["Preferred Stock", years] / 1e9
    out["oxa-debt"] = {
        "type": "bar",
        "title": "Total debt and preferred shares of Occidental Petroleum",
        "subtitle": "Billions of US dollars at 31 December, 2014 to 2025",
        "note": [
            "Total debt is borrowing at the end of each year, short and long term together. The preferred shares are the ones Berkshire Hathaway bought for $10 billion in August 2019, shown at their value on the balance sheet; Occidental began to buy them back in 2023.",
            "The rise in 2024 comes from the purchase of CrownRock, another producer in the Permian Basin, which Occidental completed in August 2024.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": "Total debt", "data": values(debt, 2)},
            {"name": "Preferred shares", "data": values(pref, 2)},
        ],
        "stack": True,
        "format": "number",
        "markers": [{"x": "2019", "label": "Anadarko"}],
    }
    facts["total debt bn"] = debt.round(2).to_dict()
    facts["preferred bn"] = pref.round(2).to_dict()
    facts["net debt bn"] = (balance.loc["Net Debt", years] / 1e9).round(2).to_dict()
    facts["total assets bn"] = (balance.loc["Total Assets", years] / 1e9).round(2).to_dict()
    facts["interest expense bn"] = (income.loc["Interest Expense", years] / 1e9).round(2).to_dict()

    # 2. Share prices against Chevron and the S&P 500, 11 April 2019 = 100
    prices = Toolkit(["OXY", "CVX"], api_key=key, start_date="2019-01-02", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    close = prices.get_historical_data()["Close"][["OXY", "CVX", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    facts["day moves %"] = {d: (close.pct_change() * 100).loc[d].round(1).to_dict() for d in ["2019-04-12", "2019-04-24", "2019-05-09", "2020-03-09", "2020-03-10", "2020-04-20"]}
    close = close.loc["2019-04-11":].dropna()
    close = close.rename(columns={"OXY": "Occidental", "CVX": "Chevron", "Benchmark": "S&P 500"})
    rebased = close / close.iloc[0] * 100
    short = rebased.loc[:"2020-12-31"]
    full = weekly(rebased)
    names = ["Occidental", "Chevron", "S&P 500"]
    out["oxa-price"] = {
        "type": "tabs",
        "title": "Share prices of Occidental Petroleum and Chevron against the S&P 500",
        "subtitle": "Closing prices, 11 April 2019 = 100",
        "note": [
            "All lines are set to 100 at the close of 11 April 2019, the last trading day before Chevron agreed to buy Anadarko. Prices leave out dividends, which both oil companies paid and Occidental cut to a cent a quarter in 2020.",
            "The warrants Occidental handed its shareholders in August 2020 are not counted in its line. The longer tab shows the close of each week.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {"type": "line", "label": "2019 to 2020", "x": list(short.index), "series": [
                {"name": n, "data": values(short[n], 1)} for n in names
            ], "format": "number", "markers": [
                {"x": "2019-05-09", "label": "Chevron withdraws"},
                {"x": "2020-03-09", "label": "Price war"},
                {"x": "2020-04-20", "label": "Oil below zero"},
            ]},
            {"type": "line", "label": "2019 to 2025", "x": list(full.index), "series": [
                {"name": n, "data": values(full[n], 1)} for n in names
            ], "format": "number"},
        ],
    }
    facts["rebased"] = {d: rebased.loc[d].round(1).to_dict() for d in ["2019-05-08", "2019-05-09", "2019-08-08", "2019-12-31", "2020-03-06", "2020-03-09", "2020-04-20", "2020-12-31", "2021-12-31", "2022-12-30", "2023-12-29", "2024-12-31", "2025-12-31"]}
    facts["close"] = {d: close.loc[d].round(2).to_dict() for d in ["2019-04-11", "2019-05-08", "2020-03-06", "2020-03-09", "2020-12-31", "2022-12-30", "2025-12-31"]}
    s = rebased.loc[:"2020-12-31"]
    facts["low to 2020"] = {n: [s[n].idxmin(), round(float(s[n].min()), 1)] for n in names}
    facts["high 2021-2025"] = {n: [rebased.loc["2021":, n].idxmax(), round(float(rebased.loc["2021":, n].max()), 1)] for n in names}

    # 3. Net income against operating cash flow
    ny = [str(y) for y in range(2014, 2026)]
    net = income.loc["Net Income", ny] / 1e9
    ocf = cash.loc["Operating Cash Flow", ny] / 1e9
    out["oxa-income"] = {
        "type": "bar",
        "title": "Net income and operating cash flow of Occidental Petroleum",
        "subtitle": "Billions of US dollars, years to 31 December, 2014 to 2025",
        "note": [
            "Net income is the profit attributable to common shareholders, after the dividends on the preferred shares. 2019 includes Anadarko from 8 August only. The loss of 2020 includes the write-downs of the oil and gas fields and of Occidental's stake in Western Midstream after the oil price fell.",
            "Operating cash flow is the cash the business brought in before investment, so it leaves out write-downs, which cost no cash in the year they are booked.",
        ],
        "source": SOURCE,
        "x": ny,
        "series": [
            {"name": "Net income", "data": values(net, 2)},
            {"name": "Operating cash flow", "data": values(ocf, 2)},
        ],
        "format": "number",
        "markers": [{"x": "2020", "label": "Oil crash"}],
    }
    facts["net income bn"] = net.round(2).to_dict()
    facts["net income cont ops bn"] = (income.loc["Net Income from Continuing Operations", ny] / 1e9).round(2).to_dict()
    facts["operating cash flow bn"] = ocf.round(2).to_dict()
    facts["capex bn"] = (cash.loc["Capital Expenditure", ny] / 1e9).round(2).to_dict()
    facts["dividends paid bn"] = (cash.loc["Dividends Paid", ny] / 1e9).round(2).to_dict()
    facts["revenue bn"] = (income.loc["Revenue", ny] / 1e9).round(2).to_dict()
    facts["shares diluted m"] = (income.loc["Weighted Average Shares Diluted", ny] / 1e6).round(0).to_dict()

    economics = Economics(start_date="2018-01-01", end_date="2025-12-31")
    oil = economics.get_commodity_prices(commodity=["Crude oil WTI", "Crude oil Brent"])
    oil.index = oil.index.astype(str)
    facts["oil monthly"] = oil.loc[[m for m in oil.index if m[:7] in ("2019-04", "2019-05", "2019-08", "2020-02", "2020-03", "2020-04", "2022-06", "2025-12")]].round(1).to_dict()
    facts["oil yearly avg"] = {str(y): oil.loc[[m for m in oil.index if m.startswith(str(y))]].mean().round(1).to_dict() for y in range(2018, 2026)}

    # 4. Then and Now: Baxter after buying Hillrom, 1 September 2021 = 100
    bax = Toolkit(["BAX"], api_key=key, start_date="2021-06-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    bc = bax.get_historical_data()["Close"][["BAX", "Benchmark"]].astype(float)
    bc.index = bc.index.astype(str)
    bc = bc.loc["2021-09-01":].dropna().rename(columns={"BAX": "Baxter", "Benchmark": "S&P 500"})
    brb = bc / bc.iloc[0] * 100
    bweek = weekly(brb)
    out["oxa-then-now"] = {
        "type": "line",
        "title": "Share price of Baxter International against the S&P 500",
        "subtitle": "Closing prices of each week, 1 September 2021 = 100, to 31 December 2025",
        "note": [
            "Both lines are set to 100 at the close of 1 September 2021, the last trading day before Baxter agreed to buy Hillrom. Dividends are left out.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "x": list(bweek.index),
        "series": [{"name": n, "data": values(bweek[n], 1)} for n in ["Baxter", "S&P 500"]],
        "format": "number",
        "markers": [
            {"x": "2021-12-17", "label": "Hillrom bought"},
            {"x": "2022-10-28", "label": "Write-down"},
            {"x": "2025-01-31", "label": "Kidney care sold"},
        ],
    }
    facts["baxter rebased"] = {d: brb.loc[d].round(1).to_dict() for d in ["2021-09-02", "2021-12-13", "2021-12-31", "2022-12-30", "2023-12-29", "2024-12-31", "2025-12-31"]}
    facts["baxter close"] = bc.loc[["2021-09-01", "2025-12-31"]].round(2).to_dict()
    facts["baxter low"] = [brb["Baxter"].idxmin(), round(float(brb["Baxter"].min()), 1)]
    b = Toolkit(["BAX"], api_key=key, start_date="2018-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    bb = b.get_balance_sheet_statement().astype(float)
    bi = b.get_income_statement().astype(float)
    for frame in (bb, bi):
        frame.columns = [str(c) for c in frame.columns]
    by = [str(y) for y in range(2019, 2026)]
    facts["baxter debt bn"] = (bb.loc["Total Debt", by] / 1e9).round(2).to_dict()
    facts["baxter goodwill bn"] = (bb.loc["Goodwill", by] / 1e9).round(2).to_dict()
    facts["baxter net income bn"] = (bi.loc["Net Income", by] / 1e9).round(2).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

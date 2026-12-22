"""The charts of /articles/altria-juul-investment.

Writes assets/data/article-charts/altria-juul-investment.json and nothing else. Prices and statements
come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/altria-juul-investment.py

Altria (MO) and its $12.8 billion stake in Juul: total debt before and after the deal, operating
profit against net income, and the share price with dividends against Philip Morris International
(PM) and an S&P 500 fund (SPY). Amazon (AMZN) and its Rivian stake in 2021 and 2022 is the Then
and Now.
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

SLUG = "altria-juul-investment"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, progress_bar=False, **kwargs)


def statement(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.astype(float)
    frame.columns = [str(c) for c in frame.columns]
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Total debt, 2015 to 2025
    s = toolkit(["MO"], key, "2015-01-01", "2025-12-31")
    inc = statement(s.get_income_statement())
    bs = statement(s.get_balance_sheet_statement())
    yrs = [str(y) for y in range(2015, 2026)]
    debt = bs.loc["Total Debt", yrs]
    out["jul-debt"] = {
        "type": "bar",
        "title": "Total debt of Altria",
        "subtitle": "Billions of US dollars at the end of each year, 2015 to 2025",
        "note": [
            "Total debt is short-term and long-term borrowing together. At the end of 2018 most of the new money was still a short-term loan, which Altria turned into bonds in February 2019.",
            "The loan of December 2018 was $14.6 billion and paid for the Juul stake of $12.8 billion. Interest expense rose from about $0.7 billion in 2018 to about $1.3 billion in 2019.",
        ],
        "source": SOURCE,
        "x": yrs,
        "series": [{"name": "Total debt", "data": values(debt / 1e9, 2)}],
        "format": "number",
        "markers": [{"x": "2018", "label": "Juul stake"}, {"x": "2023", "label": "Stake handed back"}],
    }
    facts["total debt bn"] = (debt / 1e9).round(2).to_dict()
    facts["interest expense bn"] = (inc.loc["Interest Expense", yrs] / 1e9).round(2).to_dict()

    # 2. Operating profit against net income, 2018 to 2025
    pyrs = [str(y) for y in range(2018, 2026)]
    op = inc.loc["Operating Income", pyrs]
    ni = inc.loc["Net Income", pyrs]
    out["jul-profit"] = {
        "type": "bar",
        "title": "Operating profit and net income of Altria",
        "subtitle": "Billions of US dollars, 2018 to 2025",
        "note": [
            "Operating profit is what the tobacco business earned before interest, tax and the results of the stakes in other companies. The write-downs of the Juul stake sit below it: $8.6 billion in 2019, $2.6 billion in 2020 and $1.5 billion in 2022, all before tax.",
            "Net income also carries other items: write-downs of the stake in the brewer AB InBev ($6.2 billion in 2021 and $2.5 billion in 2022), losses on the stake in the cannabis company Cronos from 2019, a gain on selling part of the AB InBev stake in 2024, and a $2.1 billion write-down of the e-vapor business NJOY in 2025, which also lowered operating profit that year.",
        ],
        "source": SOURCE,
        "x": pyrs,
        "series": [
            {"name": "Operating profit", "data": values(op / 1e9, 2)},
            {"name": "Net income", "data": values(ni / 1e9, 2)},
        ],
        "format": "number",
        "markers": [{"x": "2019", "label": "$8.6 billion write-down"}],
    }
    facts["operating income bn"] = (op / 1e9).round(2).to_dict()
    facts["net income bn"] = (ni / 1e9).round(2).to_dict()
    facts["revenue bn"] = (inc.loc["Revenue", yrs] / 1e9).round(2).to_dict()
    lh = toolkit(["MO"], key, "1980-01-01", "2025-12-31")
    li = statement(lh.get_income_statement())
    lni = li.loc["Net Income"]
    facts["net income from"] = lni.index[0]
    facts["loss years since"] = [y for y, v in lni.items() if v < 0]

    # 3. The share price with dividends against Philip Morris International and an S&P 500 fund
    p = toolkit(["MO", "PM"], key, "2018-12-01", "2025-12-31", benchmark_ticker="SPY")
    hist = p.get_historical_data()
    adj = hist["Adj Close"][["MO", "PM", "Benchmark"]].astype(float)
    close = hist["Close"][["MO", "PM", "Benchmark"]].astype(float)
    adj.index = adj.index.astype(str)
    close.index = close.index.astype(str)
    base = "2018-12-19"
    adj = adj.loc[base:]
    close = close.loc[base:]
    names = {"MO": "Altria", "PM": "Philip Morris International", "Benchmark": "S&P 500 fund"}
    rebased = (adj / adj.loc[base] * 100).rename(columns=names)
    to23 = rebased.loc[:"2023-03-03"]
    order = ["Altria", "Philip Morris International", "S&P 500 fund"]
    marks = [
        {"x": "2018-12-20", "label": "Juul stake"},
        {"x": "2019-09-25", "label": "Juul chief replaced"},
        {"x": "2022-06-22", "label": "FDA ban report"},
        {"x": "2023-03-03", "label": "Stake handed back"},
    ]
    out["jul-price"] = {
        "type": "tabs",
        "title": "Share price of Altria with dividends against Philip Morris International and the S&P 500",
        "subtitle": "Prices with dividends reinvested, 19 December 2018 = 100",
        "note": [
            "All three lines are set to 100 at the close of 19 December 2018, the day before the Juul deal was announced, and include dividends, which matter a great deal for Altria. On price alone, Altria was about 10% lower on 3 March 2023 than on 19 December 2018.",
            "The S&P 500 is the SPDR S&P 500 ETF (SPY), so that it includes dividends too. Philip Morris International sells Marlboro outside the United States and was split off from Altria in 2008.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2018 to 2023", "x": list(to23.index), "series": [
                {"name": n, "data": values(to23[n], 1)} for n in order
            ], "format": "number", "markers": marks},
            {"type": "line", "label": "2018 to 2025", "x": list(rebased.index), "series": [
                {"name": n, "data": values(rebased[n], 1)} for n in order
            ], "format": "number", "markers": marks},
        ],
    }
    ret = close["MO"].pct_change()
    facts["rebased 2023-03-03"] = rebased.loc["2023-03-03"].round(1).to_dict()
    facts["rebased last"] = rebased.iloc[-1].round(1).to_dict()
    facts["price only 2023-03-03 %"] = ((close.loc["2023-03-03"] / close.loc[base] - 1) * 100).round(1).to_dict()
    facts["price only last %"] = ((close.iloc[-1] / close.loc[base] - 1) * 100).round(1).to_dict()
    facts["MO close"] = {d: round(float(close["MO"].loc[d]), 2) for d in [base, "2018-12-20", "2019-09-25", "2022-06-21", "2022-06-22", "2023-03-03", "2025-12-31"]}
    facts["MO day %"] = {d: round(float(ret.loc[d]) * 100, 2) for d in ["2018-12-20", "2019-10-31", "2020-01-30", "2022-06-21", "2022-06-22"]}
    facts["MO low"] = [close["MO"].idxmin(), round(float(close["MO"].min()), 2)]
    facts["MO 2025 change %"] = round(float((close["MO"].iloc[-1] / close["MO"].loc["2024-12-31"] - 1) * 100), 1)

    # 4. Then and Now: Amazon and its Rivian stake
    a = toolkit(["AMZN"], key, "2018-01-01", "2023-12-31")
    ai = statement(a.get_income_statement())
    ayrs = [str(y) for y in range(2018, 2024)]
    aop = ai.loc["Operating Income", ayrs]
    ani = ai.loc["Net Income", ayrs]
    out["jul-then-now"] = {
        "type": "bar",
        "title": "Operating profit and net income of Amazon",
        "subtitle": "Billions of US dollars, 2018 to 2023",
        "note": [
            "Amazon's stake in Rivian was counted at its market value from Rivian's listing in November 2021. The change in value sits below operating profit: a gain of $11.8 billion in 2021 and a loss of $12.7 billion in 2022, both before tax.",
        ],
        "source": SOURCE,
        "x": ayrs,
        "series": [
            {"name": "Operating profit", "data": values(aop / 1e9, 2)},
            {"name": "Net income", "data": values(ani / 1e9, 2)},
        ],
        "format": "number",
        "markers": [{"x": "2021", "label": "Rivian listed"}],
    }
    facts["AMZN operating income bn"] = (aop / 1e9).round(2).to_dict()
    facts["AMZN net income bn"] = (ani / 1e9).round(2).to_dict()
    facts["AMZN pretax bn"] = (ai.loc["Income Before Tax", ayrs] / 1e9).round(2).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

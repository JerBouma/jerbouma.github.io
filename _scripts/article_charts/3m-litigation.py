"""The charts of /articles/3m-litigation.

Writes assets/data/article-charts/3m-litigation.json and nothing else. Prices and statements
come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/3m-litigation.py

3M (MMM) and its earplug and PFAS lawsuits: the share price against the S&P 500 (^GSPC) from
2018, net income against cash from operations, and the other liabilities that hold the
settlement accruals against shareholders' equity. Hawaiian Electric (HE) after the Maui fires
of August 2023 is the Then and Now.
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

SLUG = "3m-litigation"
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

    # 1. The share price against the S&P 500, 2 January 2018 = 100
    p = toolkit(["MMM"], key, "2018-01-01", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"][["MMM", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    names = {"MMM": "3M", "Benchmark": "S&P 500"}
    first = close.index[0]
    rebased = (close / close.loc[first] * 100).rename(columns=names)
    to23 = rebased.loc[:"2023-12-29"]
    marks = [
        {"x": "2018-02-20", "label": "Minnesota deal"},
        {"x": "2022-07-26", "label": "Aearo bankruptcy"},
        {"x": "2023-06-22", "label": "Water deal"},
        {"x": "2023-08-29", "label": "Earplug deal"},
    ]
    out["mmm-price"] = {
        "type": "tabs",
        "title": "Share price of 3M against the S&P 500",
        "subtitle": "Closing prices, 2 January 2018 = 100",
        "note": [
            "Both lines are set to 100 at the close of 2 January 2018. Prices leave out dividends; the S&P 500 is a price index.",
            "3M's prices before 1 April 2024 are lowered by the data provider for the spin-off of Solventum, its health care business, so the line runs on without a jump on that day. The fall and the recovery are measured on these adjusted prices.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2018 to 2023", "x": list(to23.index), "series": [
                {"name": n, "data": values(to23[n], 1)} for n in ["3M", "S&P 500"]
            ], "format": "number", "markers": marks},
            {"type": "line", "label": "2018 to 2025", "x": list(rebased.index), "series": [
                {"name": n, "data": values(rebased[n], 1)} for n in ["3M", "S&P 500"]
            ], "format": "number", "markers": marks},
        ],
    }
    mmm = close["MMM"]
    peak = mmm.loc["2018-01-01":"2019-12-31"]
    low = mmm.loc["2020-01-01":"2025-12-31"]
    facts["first date"] = first
    facts["MMM peak 2018-19"] = [peak.idxmax(), round(float(peak.max()), 2)]
    facts["MMM low 2020-25"] = [low.idxmin(), round(float(low.min()), 2)]
    facts["MMM peak to low %"] = round(float((low.min() / peak.max() - 1) * 100), 1)
    spx = close["Benchmark"]
    facts["SPX same window %"] = round(float((spx.loc[low.idxmin()] / spx.loc[peak.idxmax()] - 1) * 100), 1)
    facts["MMM low to 2025 x"] = round(float(mmm.iloc[-1] / low.min()), 2)
    facts["MMM 2025 vs peak %"] = round(float((mmm.iloc[-1] / peak.max() - 1) * 100), 1)
    facts["MMM last"] = [mmm.index[-1], round(float(mmm.iloc[-1]), 2)]
    facts["rebased last"] = rebased.iloc[-1].round(1).to_dict()
    facts["rebased 2023-12-29"] = rebased.loc["2023-12-29"].round(1).to_dict()
    for d in ["2018-02-16", "2018-02-20", "2022-07-25", "2022-07-26", "2023-06-21", "2023-06-22", "2023-08-28", "2023-08-29", "2024-03-28", "2024-04-01"]:
        facts[f"MMM close {d}"] = round(float(mmm.loc[d]), 2)

    # 2. Net income and cash from operations
    s = toolkit(["MMM"], key, "1985-01-01", "2025-12-31")
    inc = statement(s.get_income_statement())
    cf = statement(s.get_cash_flow_statement())
    bs = statement(s.get_balance_sheet_statement())
    yrs = [str(y) for y in range(2015, 2026)]
    long = [str(y) for y in range(1985, 2026)]
    net = inc.loc["Net Income"]
    cfo = cf.loc["Cash Flow from Operations"]
    out["mmm-cash"] = {
        "type": "tabs",
        "title": "Net income and cash from operations of 3M",
        "note": [
            "Net income for shareholders as reported, including the businesses 3M later sold or spun off (food safety in 2022, Solventum in 2024). Cash from operations is the cash the business brought in before investment, also as reported.",
            "The 2023 loss holds pre-tax charges of $10.5 billion for the settlement with US public water systems and $4.3 billion for the earplug settlement, both including the interest on payments spread over many years. Most of that money was paid out from 2024. The 2022 profit holds a gain of about $2.7 billion on splitting off the food safety business.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "2015 to 2025", "subtitle": "Billions of US dollars, 2015 to 2025", "x": yrs, "series": [
                {"name": "Net income", "data": values(net.loc[yrs] / 1e9, 2)},
                {"name": "Cash from operations", "data": values(cfo.loc[yrs] / 1e9, 2)},
            ], "format": "number"},
            {"type": "bar", "label": "Net income, 1985 to 2025", "subtitle": "Net income, billions of US dollars, 1985 to 2025", "x": long, "series": [
                {"name": "Net income", "data": values(net.loc[long] / 1e9, 2)},
            ], "format": "number"},
        ],
    }
    facts["net bn"] = (net.loc[long] / 1e9).round(2).to_dict()
    facts["cfo bn"] = (cfo.loc[yrs] / 1e9).round(2).to_dict()
    facts["fcf bn"] = (cf.loc["Free Cash Flow", yrs] / 1e9).round(2).to_dict()
    facts["dividends bn"] = (cf.loc["Dividends Paid", yrs] / 1e9).round(2).to_dict()
    facts["buybacks bn"] = (cf.loc["Common Stock Purchased", yrs] / 1e9).round(2).to_dict()
    facts["revenue bn"] = (inc.loc["Revenue", yrs] / 1e9).round(2).to_dict()
    facts["pretax bn"] = (inc.loc["Income Before Tax", yrs] / 1e9).round(2).to_dict()
    facts["loss years 1985-2025"] = [y for y in long if net[y] < 0]

    # 3. Other liabilities, which hold the settlement accruals, against shareholders' equity
    other = bs.loc["Other Current Liabilities", yrs] + bs.loc["Other Non Current Liabilities", yrs]
    equity = bs.loc["Total Equity", yrs]
    out["mmm-liab"] = {
        "type": "bar",
        "title": "Other liabilities and shareholders' equity of 3M",
        "subtitle": "Billions of US dollars at the end of each year, 2015 to 2025",
        "note": [
            "Other liabilities are the provider's other current and other non-current liabilities together. From 2023 they hold most of the accruals for the water and earplug settlements, next to pensions, taxes and other items, so the jump from 2022 to 2023 is the part that tells the story.",
            "Shareholders' equity is the book value of the company, including a small minority interest.",
        ],
        "source": SOURCE,
        "x": yrs,
        "series": [
            {"name": "Other liabilities", "data": values(other / 1e9, 2)},
            {"name": "Shareholders' equity", "data": values(equity / 1e9, 2)},
        ],
        "format": "number",
    }
    facts["other liabilities bn"] = (other / 1e9).round(2).to_dict()
    facts["equity bn"] = (equity / 1e9).round(2).to_dict()
    facts["debt bn"] = (bs.loc["Total Debt", yrs] / 1e9).round(2).to_dict()

    # 4. Then and Now: Hawaiian Electric after the Maui fires of 8 August 2023
    h = toolkit(["HE"], key, "2021-01-01", "2025-12-31", benchmark_ticker="^GSPC")
    hc = h.get_historical_data()["Close"][["HE", "Benchmark"]].astype(float)
    hc.index = hc.index.astype(str)
    hc = hc.loc["2023-08-07":"2025-12-31"]
    hr = (hc / hc.iloc[0] * 100).rename(columns={"HE": "Hawaiian Electric", "Benchmark": "S&P 500"})
    hi = statement(h.get_income_statement())
    hy = [str(y) for y in range(2021, 2026)]
    hnet = hi.loc["Net Income", hy]
    hrev = hi.loc["Revenue", hy]
    marks_h = [{"x": "2023-08-08", "label": "Maui fires"}, {"x": "2024-08-02", "label": "Settlement"}]
    out["mmm-then-now"] = {
        "type": "tabs",
        "title": "Hawaiian Electric after the Maui fires",
        "note": [
            "The share price lines are set to 100 at the close of 7 August 2023, the last trading day before the fires. Prices leave out dividends; the S&P 500 is a price index.",
            "Net income for shareholders as reported. The 2024 loss holds the charge for Hawaiian Electric's part of the wildfire settlement and the loss on the sale of most of its bank, American Savings Bank.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep",
        "tabs": [
            {"type": "line", "label": "Share price", "subtitle": "Closing prices, 7 August 2023 = 100, to 31 December 2025", "x": list(hr.index), "series": [
                {"name": n, "data": values(hr[n], 1)} for n in ["Hawaiian Electric", "S&P 500"]
            ], "format": "number", "markers": marks_h},
            {"type": "bar", "label": "Net income", "subtitle": "Net income, billions of US dollars, 2021 to 2025", "x": hy, "series": [
                {"name": "Net income", "data": values(hnet / 1e9, 3)},
            ], "format": "number"},
        ],
    }
    he = hc["HE"]
    facts["HE first"] = [he.index[0], round(float(he.iloc[0]), 2)]
    facts["HE low"] = [he.idxmin(), round(float(he.min()), 2), round(float((he.min() / he.iloc[0] - 1) * 100), 1)]
    facts["HE 2023-08-17"] = round(float(he.loc["2023-08-17"]), 2)
    facts["HE last"] = [he.index[-1], round(float(he.iloc[-1]), 2), round(float((he.iloc[-1] / he.iloc[0] - 1) * 100), 1)]
    facts["HE rebased last"] = hr.iloc[-1].round(1).to_dict()
    facts["HE net bn"] = (hnet / 1e9).round(3).to_dict()
    facts["HE revenue bn"] = (hrev / 1e9).round(3).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

"""The charts of /articles/johnson-johnson-talc.

Writes assets/data/article-charts/johnson-johnson-talc.json and nothing else. Prices and statements
come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/johnson-johnson-talc.py

Johnson & Johnson (JNJ) and the talc lawsuits: the share price against the Health Care Select
Sector SPDR fund (XLV) and the S&P 500 (^GSPC) from 2018, the other expense line that holds the
talc charges, and pre-tax profit against cash from operations. Kenvue (KVUE), J&J's former
consumer health business, in the autumn of 2025 is the Then and Now.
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

SLUG = "johnson-johnson-talc"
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

    # 1. The share price against health care shares and the S&P 500, 2 January 2018 = 100
    p = toolkit(["JNJ", "XLV"], key, "2018-01-01", "2025-12-31", benchmark_ticker="^GSPC")
    close = p.get_historical_data()["Close"][["JNJ", "XLV", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    names = {"JNJ": "Johnson & Johnson", "XLV": "Health care shares", "Benchmark": "S&P 500"}
    first = close.index[0]
    rebased = (close / close.loc[first] * 100).rename(columns=names)
    to23 = rebased.loc[:"2023-12-29"]
    order = ["Johnson & Johnson", "Health care shares", "S&P 500"]
    marks = [
        {"x": "2018-12-14", "label": "Reuters report"},
        {"x": "2021-10-14", "label": "LTL bankruptcy"},
        {"x": "2023-04-05", "label": "$8.9 billion offer"},
    ]
    marks_long = marks + [{"x": "2025-03-31", "label": "Plan rejected"}]
    out["jjt-price"] = {
        "type": "tabs",
        "title": "Share price of Johnson & Johnson against health care shares and the S&P 500",
        "subtitle": "Closing prices, 2 January 2018 = 100",
        "note": [
            "All three lines are set to 100 at the close of 2 January 2018. Prices leave out dividends; the S&P 500 is a price index.",
            "Health care shares are the Health Care Select Sector SPDR fund (XLV), which holds the health care companies of the S&P 500, Johnson & Johnson among them.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "2018 to 2023", "x": list(to23.index), "series": [
                {"name": n, "data": values(to23[n], 1)} for n in order
            ], "format": "number", "markers": marks},
            {"type": "line", "label": "2018 to 2025", "x": list(rebased.index), "series": [
                {"name": n, "data": values(rebased[n], 1)} for n in order
            ], "format": "number", "markers": marks_long},
        ],
    }
    jnj = close["JNJ"]
    ret = jnj.pct_change()
    facts["first date"] = first
    facts["JNJ worst days"] = {d: round(float(v) * 100, 2) for d, v in ret.sort_values().head(5).items()}
    facts["rebased 2023-12-29"] = rebased.loc["2023-12-29"].round(1).to_dict()
    facts["rebased last"] = rebased.iloc[-1].round(1).to_dict()
    facts["JNJ max"] = [jnj.idxmax(), round(float(jnj.max()), 2)]
    facts["JNJ max to 2024"] = [jnj.loc[:"2024-12-31"].idxmax(), round(float(jnj.loc[:"2024-12-31"].max()), 2)]
    facts["JNJ last"] = [jnj.index[-1], round(float(jnj.iloc[-1]), 2)]
    for d in ["2018-12-13", "2018-12-14", "2021-10-13", "2021-10-14", "2023-01-30", "2023-04-04", "2023-04-05",
              "2023-07-28", "2023-07-31", "2025-03-31", "2025-04-01"]:
        facts[f"JNJ close {d}"] = [round(float(jnj.loc[d]), 2), round(float(ret.loc[d]) * 100, 2)]
    facts["JNJ 2024-12-31"] = round(float(jnj.loc["2024-12-31"]), 2)
    facts["JNJ 2025 change %"] = round(float((jnj.iloc[-1] / jnj.loc["2024-12-31"] - 1) * 100), 1)

    # Longest history of daily falls, for "the largest since"
    lh = toolkit(["JNJ"], key, "1980-01-02", "2025-12-31")
    lc = lh.get_historical_data()["Close"]["JNJ"].astype(float)
    lc.index = lc.index.astype(str)
    lr = lc.pct_change()
    facts["JNJ price data from"] = lc.index[0]
    facts["JNJ worst days since 1980"] = {d: round(float(v) * 100, 2) for d, v in lr.sort_values().head(6).items()}

    # 2. The other expense line, which holds the talc charges, and pre-tax profit against cash from operations
    s = toolkit(["JNJ"], key, "2015-01-01", "2025-12-31")
    inc = statement(s.get_income_statement())
    cf = statement(s.get_cash_flow_statement())
    yrs = [str(y) for y in range(2015, 2026)]
    other = inc.loc["Total Other Income Expenses", yrs]
    pretax = inc.loc["Income Before Tax", yrs]
    cfo = cf.loc["Cash Flow from Operations", yrs]
    marks_y = [{"x": "2021", "label": "LTL bankruptcy"}, {"x": "2023", "label": "$8.9 billion offer"}, {"x": "2025", "label": "Plan rejected"}]
    out["jjt-charges"] = {
        "type": "bar",
        "title": "Other income and expense of Johnson & Johnson",
        "subtitle": "Billions of US dollars, 2015 to 2025",
        "note": [
            "Other income and expense is the provider's gap between operating profit and pre-tax profit: interest, gains and losses on investments, litigation and other items. A negative bar is a net expense. It does not equal the line Johnson & Johnson reports, and in 2018 and 2019 it held large items other than talc.",
            "The talc charges themselves, from the annual reports, were about $4.0 billion in 2020, $1.6 billion in 2021, $7.0 billion in 2023 and $5 billion in 2024. In 2025 the company released about $7 billion of its talc reserve, which turned the line positive.",
            "Figures from 2021 are restated without Kenvue, the consumer health business that left in 2023; 2015 to 2020 include it.",
        ],
        "source": SOURCE,
        "x": yrs,
        "series": [{"name": "Other income and expense", "data": values(other / 1e9, 2)}],
        "format": "number",
        "markers": marks_y,
    }
    out["jjt-cash"] = {
        "type": "bar",
        "title": "Pre-tax profit and cash from operations of Johnson & Johnson",
        "subtitle": "Billions of US dollars, 2015 to 2025",
        "note": [
            "Pre-tax profit includes the talc charges of 2020, 2021, 2023 and 2024 and the release of about $7 billion of the talc reserve in 2025. Without that release, 2025 pre-tax profit would have been about $25.6 billion.",
            "Cash from operations is the cash the business brought in before investment, for the whole company until Kenvue left in 2023. Profit from 2021 is restated without Kenvue; 2015 to 2020 include it.",
        ],
        "source": SOURCE,
        "x": yrs,
        "series": [
            {"name": "Pre-tax profit", "data": values(pretax / 1e9, 2)},
            {"name": "Cash from operations", "data": values(cfo / 1e9, 2)},
        ],
        "format": "number",
    }
    facts["other bn"] = (other / 1e9).round(2).to_dict()
    facts["pretax bn"] = (pretax / 1e9).round(2).to_dict()
    facts["operating income bn"] = (inc.loc["Operating Income", yrs] / 1e9).round(2).to_dict()
    facts["net income bn"] = (inc.loc["Net Income", yrs] / 1e9).round(2).to_dict()
    facts["net income continuing bn"] = (inc.loc["Net Income from Continuing Operations", yrs] / 1e9).round(2).to_dict()
    facts["revenue bn"] = (inc.loc["Revenue", yrs] / 1e9).round(2).to_dict()
    facts["cfo bn"] = (cfo / 1e9).round(2).to_dict()
    facts["dividends bn"] = (cf.loc["Dividends Paid", yrs] / 1e9).round(2).to_dict()

    # 3. Then and Now: Kenvue in the autumn of 2025
    k = toolkit(["KVUE"], key, "2023-05-04", "2025-12-31", benchmark_ticker="^GSPC")
    kc = k.get_historical_data()["Close"][["KVUE", "Benchmark"]].astype(float)
    kc.index = kc.index.astype(str)
    kc = kc.loc["2024-12-31":"2025-12-31"]
    kr = (kc / kc.iloc[0] * 100).rename(columns={"KVUE": "Kenvue", "Benchmark": "S&P 500"})
    marks_k = [
        {"x": "2025-09-22", "label": "Tylenol claim"},
        {"x": "2025-10-16", "label": "UK talc claim"},
        {"x": "2025-11-03", "label": "Kimberly-Clark bid"},
    ]
    out["jjt-then-now"] = {
        "type": "line",
        "title": "Share price of Kenvue against the S&P 500",
        "subtitle": "Closing prices, 31 December 2024 = 100, to 31 December 2025",
        "note": [
            "Both lines are set to 100 at the close of 31 December 2024. Prices leave out dividends; the S&P 500 is a price index.",
        ],
        "source": PRICES,
        "x": list(kr.index),
        "series": [{"name": n, "data": values(kr[n], 1)} for n in ["Kenvue", "S&P 500"]],
        "format": "number",
        "markers": marks_k,
    }
    kv = kc["KVUE"]
    kret = kv.pct_change()
    facts["KVUE first"] = [kv.index[0], round(float(kv.iloc[0]), 2)]
    facts["KVUE worst days 2025"] = {d: round(float(v) * 100, 2) for d, v in kret.sort_values().head(5).items()}
    facts["KVUE best days 2025"] = {d: round(float(v) * 100, 2) for d, v in kret.sort_values().tail(3).items()}
    facts["KVUE low"] = [kv.idxmin(), round(float(kv.min()), 2), round(float((kv.min() / kv.iloc[0] - 1) * 100), 1)]
    facts["KVUE 2025-09-04"] = round(float(kv.loc["2025-09-04"]), 2)
    facts["KVUE 2025-10-15"] = round(float(kv.loc["2025-10-15"]), 2)
    facts["KVUE last"] = [kv.index[-1], round(float(kv.iloc[-1]), 2), round(float((kv.iloc[-1] / kv.iloc[0] - 1) * 100), 1)]
    facts["KVUE rebased last"] = kr.iloc[-1].round(1).to_dict()
    ki = statement(k.get_income_statement())
    facts["KVUE net income bn"] = (ki.loc["Net Income"] / 1e9).round(2).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

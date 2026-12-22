"""The charts of /articles/microsoft-antitrust-ruling-2000.

Writes assets/data/article-charts/microsoft-antitrust-ruling-2000.json and nothing else. Prices
and statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/microsoft-antitrust-ruling-2000.py

Microsoft (MSFT) is set against the S&P 500 (^GSPC) and the Nasdaq Composite (^IXIC), both from
FinancialModelingPrep. The long price chart starts on 15 May 1998, the last close before the
government filed its case on 18 May 1998. Microsoft's fiscal year ends on 30 June. Alphabet
(GOOGL) is the Then and Now, set to 100 on 2 August 2024, the last close before the liability
ruling of 5 August 2024.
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

SLUG = "microsoft-antitrust-ruling-2000"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
PRICES = "Daily closing prices via FinancialModelingPrep"
FILINGS = "Microsoft annual reports via FinancialModelingPrep"


def values(series, digits: int = 2) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


def closes(tickers, key, start, end) -> pd.DataFrame:
    close = toolkit(tickers, key, start, end, benchmark_ticker="^GSPC").get_historical_data()["Close"].astype(float)
    close.index = close.index.astype(str)
    return close


def line(label, frame, names, markers, fmt="number") -> dict:
    return {"type": "line", "label": label, "x": list(frame.index), "series": [
        {"name": name, "data": values(frame[col])} for col, name in names.items()
    ], "format": fmt, "markers": markers}


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}
    names = {"MSFT": "Microsoft", "^IXIC": "Nasdaq Composite", "Benchmark": "S&P 500"}

    close = closes(["MSFT", "^IXIC"], key, "1998-05-01", "2002-12-31")
    daily = close.pct_change() * 100

    # 1. the trial: 15 May 1998 = 100 to 31 March 2000
    base = close.loc["1998-05-15"]
    trial = (close.loc["1998-05-15":"2000-03-31"] / base * 100)
    out["mat-trial"] = {
        "title": "Share price of Microsoft against the S&P 500 and the Nasdaq Composite",
        "subtitle": "Daily close, 15 May 1998 = 100, May 1998 to March 2000",
        "note": [
            "Everything is set to 100 on 15 May 1998, the last close before the government and 20 states filed their case on 18 May 1998. Prices are without dividends; Microsoft paid none in these years.",
            "The Nasdaq Composite holds every company listed on Nasdaq, Microsoft among them, and leaned heavily towards technology shares in these years.",
        ],
        "source": PRICES,
    } | line("", trial, names, [
        {"x": "1998-05-18", "label": "Case filed"},
        {"x": "1998-10-19", "label": "Trial opens"},
        {"x": "1999-11-05", "label": "Findings of fact"},
    ])
    del out["mat-trial"]["label"]
    facts["trial 1999-12-27 (=100 at 15 May 1998)"] = trial.loc["1999-12-27"].round(1).to_dict()
    facts["trial 1999-11-05"] = trial.loc["1999-11-05"].round(1).to_dict()
    facts["trial 2000-03-31"] = trial.loc["2000-03-31"].round(1).to_dict()
    facts["record close"] = close.loc[:"2000-12-31"].idxmax().to_dict()
    facts["daily 1998-05-18"] = daily.loc["1998-05-18"].round(2).to_dict()
    facts["daily 1999-11-08"] = daily.loc["1999-11-08"].round(2).to_dict()

    # 2. spring 2000: 31 March 2000 = 100
    spring = close.loc["2000-03-31":"2000-06-30"] / close.loc["2000-03-31"] * 100
    out["mat-spring"] = {
        "type": "line",
        "title": "Share price of Microsoft against the S&P 500 and the Nasdaq Composite",
        "subtitle": "Daily close, 31 March 2000 = 100, April to June 2000",
        "note": [
            "Set to 100 on Friday 31 March 2000. The talks to settle the case broke down over the weekend, and Judge Jackson released his conclusions of law on Monday 3 April after the market had closed, so the shares took in the ruling on 4 April.",
            "Microsoft released its results for the quarter to March after the close on Thursday 20 April. Markets were shut on Good Friday, and on Monday 24 April the shares took in both the results and reports that the government would ask for a break-up.",
        ],
        "source": PRICES,
        "x": list(spring.index),
        "series": [{"name": name, "data": values(spring[col])} for col, name in names.items()],
        "format": "number",
        "markers": [
            {"x": "2000-04-03", "label": "Talks fail, ruling"},
            {"x": "2000-04-24", "label": "Results, break-up plan"},
            {"x": "2000-06-07", "label": "Break-up order"},
        ],
    }
    for d in ["2000-04-03", "2000-04-04", "2000-04-24", "2000-06-07", "2000-06-08", "2000-06-20"]:
        facts[f"daily {d}"] = daily.loc[d].round(2).to_dict()
    for d in ["2000-04-14", "2000-04-24", "2000-06-07", "2000-06-30"]:
        facts[f"spring {d} (31 Mar = 100)"] = spring.loc[d].round(1).to_dict()
    facts["spring low"] = {c: [spring[c].idxmin(), round(float(spring[c].min()), 1)] for c in spring}

    # 3. after the break-up order (7 June 2000 = 100) and the whole case (15 May 1998 = 100)
    after = close.loc["2000-06-07":"2002-12-31"] / close.loc["2000-06-07"] * 100
    whole = close.loc["1998-05-15":"2002-12-31"] / base * 100
    later = [
        {"x": "2001-06-28", "label": "Appeal"},
        {"x": "2001-11-02", "label": "Settlement"},
        {"x": "2002-11-01", "label": "Settlement approved"},
    ]
    out["mat-case"] = {
        "type": "tabs",
        "title": "Share price of Microsoft against the S&P 500 and the Nasdaq Composite",
        "subtitle": "Daily close, set to 100 on the first day of each tab, to December 2002",
        "note": [
            "The first tab is set to 100 on 7 June 2000, the day of the break-up order, the second on 15 May 1998, the last close before the case was filed. Prices are without dividends; Microsoft paid its first dividend in 2003.",
            "The appeals court ruled on 28 June 2001. The Justice Department agreed a settlement with Microsoft on 2 November 2001, nine of the states joined it days later, and Judge Kollar-Kotelly approved it on 1 November 2002.",
        ],
        "source": PRICES,
        "tabs": [
            line("June 2000 to December 2002", after, names, later),
            line("May 1998 to December 2002", whole, names, [{"x": "1998-05-18", "label": "Case filed"}, {"x": "2000-04-03", "label": "Ruling"}] + later[:1]),
        ],
    }
    for d in ["2000-12-20", "2001-06-28", "2001-11-02", "2002-11-01", "2002-12-31"]:
        facts[f"after order {d}"] = after.loc[d].round(1).to_dict()
    low = close.loc["2000":"2001-06-27", "MSFT"].idxmin()
    facts["msft low 2000-2001"] = [low, round(float(whole.loc[low, "MSFT"]), 1)]
    for d in ["2000-12-29", "2001-06-28", "2001-11-02", "2002-12-31"]:
        facts[f"case {d}"] = whole.loc[d].round(1).to_dict()
    facts["low to appeal %"] = round(float(close.loc["2001-06-28", "MSFT"] / close.loc[low, "MSFT"] * 100 - 100), 1)
    for d in ["2001-06-28", "2001-06-29", "2001-09-06", "2001-11-05", "2002-11-04"]:
        facts[f"daily {d}"] = daily.loc[d].round(2).to_dict()

    # 4. the business, fiscal years to 30 June
    y = toolkit(["MSFT"], key, "1994-01-01", "2025-12-31")
    inc = y.get_income_statement()
    rev = inc.loc["Revenue"].astype(float) / 1e9
    op = inc.loc["Operating Income"].astype(float) / 1e9
    net = inc.loc["Net Income"].astype(float) / 1e9
    for s in (rev, op, net):
        s.index = s.index.astype(str)
    short = [str(i) for i in range(1995, 2003)]
    long = [str(i) for i in range(1995, 2026)]

    def bars(label, years):
        return {"type": "bar", "label": label, "x": years, "series": [
            {"name": "Revenue", "data": values(rev[years])},
            {"name": "Operating income", "data": values(op[years])},
            {"name": "Net income", "data": values(net[years])},
        ], "format": "billions", "markers": [{"x": "2000", "label": "Ruling"}]}

    out["mat-business"] = {
        "type": "tabs",
        "title": "Revenue, operating income and net income of Microsoft",
        "subtitle": "Billions of US dollars, per fiscal year to 30 June",
        "note": [
            "Microsoft's fiscal year ends on 30 June, so 2000 runs from July 1999 to June 2000 and holds the ruling of April 2000.",
            "Operating income is revenue minus the costs of running the business, before interest, tax and gains or losses on investments. Net income in fiscal 2001 is lower mainly because Microsoft wrote down the value of its stakes in other companies.",
            "From fiscal 2003 the figures count employee share awards as a cost, after Microsoft changed its accounting in 2003; the years before are as first reported, so the step from 2002 to 2003 is partly a change in accounting.",
        ],
        "source": FILINGS,
        "tabs": [bars("1995 to 2002", short), bars("1995 to 2025", long)],
    }
    facts["revenue bn"] = rev[long].round(2).to_dict()
    facts["operating income bn"] = op[long].round(2).to_dict()
    facts["net income bn"] = net[long].round(2).to_dict()
    facts["operating margin %"] = (op / rev * 100)[long].round(1).to_dict()

    # 5. price-to-earnings ratio, fiscal years to 30 June
    pe = y.ratios.get_price_to_earnings_ratio().astype(float)
    if isinstance(pe, pd.DataFrame):
        pe = pe.loc["MSFT"] if "MSFT" in pe.index else pe.iloc[0]
    pe.index = pe.index.astype(str)
    pe_years = [str(i) for i in range(1996, 2003)]
    out["mat-pe"] = {
        "type": "line",
        "title": "Price-to-earnings ratio of Microsoft",
        "subtitle": "Share price at the end of each fiscal year to 30 June over diluted earnings per share, 1996 to 2002",
        "note": [
            "The ratio uses the earnings per share of the fiscal year that has just ended and the share price on its last trading day.",
            "In fiscal 2001 Microsoft wrote down the value of its stakes in other companies, which lowered earnings for that year and lifted the ratio.",
        ],
        "source": FILINGS,
        "x": pe_years,
        "series": [{"name": "Price-to-earnings ratio", "data": values(pe[pe_years], 1)}],
        "format": "multiple",
        "markers": [{"x": "2000", "label": "Ruling"}],
    }
    facts["pe"] = pe[pe_years].round(1).to_dict()

    # 6. Then and Now: Alphabet, 2 August 2024 = 100 to 31 December 2025
    g = closes(["GOOGL"], key, "2024-07-01", "2025-12-31")
    gd = g.pct_change() * 100
    gr = g.loc["2024-08-02":] / g.loc["2024-08-02"] * 100
    out["mat-then-now"] = {
        "type": "line",
        "title": "Share price of Alphabet against the S&P 500",
        "subtitle": "Daily close, 2 August 2024 = 100, August 2024 to December 2025",
        "note": [
            "Set to 100 on 2 August 2024, the last close before Judge Mehta ruled on 5 August 2024 that Google had kept its search monopoly illegally. Alphabet's class A shares (GOOGL), without dividends.",
            "The remedies ruling came after the close on 2 September 2025; the shares reacted the next day.",
        ],
        "source": PRICES,
        "x": list(gr.index),
        "series": [
            {"name": "Alphabet", "data": values(gr["GOOGL"])},
            {"name": "S&P 500", "data": values(gr["Benchmark"])},
        ],
        "format": "number",
        "markers": [
            {"x": "2024-08-05", "label": "Liability ruling"},
            {"x": "2025-09-03", "label": "Remedies"},
        ],
    }
    for d in ["2024-08-05", "2025-09-03"]:
        facts[f"googl daily {d}"] = gd.loc[d].round(2).to_dict()
    for d in ["2025-09-02", "2025-09-03", "2025-12-31"]:
        facts[f"googl {d} (2 Aug 2024 = 100)"] = gr.loc[d].round(1).to_dict()
    facts["googl low before remedies"] = [gr.loc[:"2025-09-02", "GOOGL"].idxmin(), round(float(gr.loc[:"2025-09-02", "GOOGL"].min()), 1)]

    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

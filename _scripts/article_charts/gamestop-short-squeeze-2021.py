"""The charts of /articles/gamestop-short-squeeze-2021.

Writes assets/data/article-charts/gamestop-short-squeeze-2021.json and nothing else. Prices,
statements and short interest come through the Finance Toolkit and need a FinancialModelingPrep
key in the environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/gamestop-short-squeeze-2021.py

GameStop's (GME) financial year ends on the Saturday closest to 31 January: FinancialModelingPrep
labels the year to 30 January 2021 as 2020, and the quarter from November to January as the
fourth quarter of the year it starts in. Prices and volumes are adjusted for the four-for-one
split of July 2022; FINRA's short interest is not, so it is set against the shares in issue
before the split and the chart stops in 2021. AMC Entertainment (AMC) against the S&P 500 is
the Then and Now; its prices are adjusted for its one-for-ten reverse split of August 2023.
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

SLUG = "gamestop-short-squeeze-2021"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICES = "Daily prices via FinancialModelingPrep"
FINRA = "FINRA, consolidated short interest"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


def row(frame, name) -> pd.Series:
    s = frame.loc[name].astype(float)
    s.index = s.index.astype(str)
    return s


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last close of each week, dated on the day it was traded, to keep the long chart light."""
    dates = pd.to_datetime(frame.index)
    out = frame.groupby(dates.to_period("W-FRI")).tail(1)
    if frame.index[0] not in out.index:
        out = pd.concat([frame.iloc[[0]], out]).sort_index()
    return out


def snap(index, day):
    return next(d for d in index if d >= day)


def rebase(close: pd.DataFrame, day: str) -> pd.DataFrame:
    close = close.loc[day:].dropna()
    return close / close.iloc[0] * 100


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # yearly and quarterly accounts
    y = toolkit(["GME"], key, "2015-01-01", "2026-03-31")
    inc = y.get_income_statement()
    bs = y.get_balance_sheet_statement()
    cf = y.get_cash_flow_statement()
    revenue = row(inc, "Revenue") / 1e9
    net = row(inc, "Net Income") / 1e9
    operating = row(inc, "Operating Income") / 1e9
    interest = row(inc, "Interest Income") / 1e9
    cash = row(bs, "Cash and Short Term Investments") / 1e9
    debt = row(bs, "Total Debt") / 1e9
    equity = row(bs, "Total Equity") / 1e9
    stock_issued = row(cf, "Common Stock Issued") / 1e9
    shares = row(inc, "Weighted Average Shares") / 1e6
    years = [str(i) for i in range(2015, 2026)]
    early = [str(i) for i in range(2015, 2021)]

    q = toolkit(["GME"], key, "2019-01-01", "2026-03-31", quarterly=True)
    q_inc = q.get_income_statement()
    q_shares = row(q_inc, "Weighted Average Shares") / 1e6

    # 1. revenue and net income by financial year
    def business_tab(label, cols):
        return {"type": "bar", "label": label, "x": cols, "series": [
            {"name": "Revenue", "data": values(revenue[cols], 2)},
            {"name": "Net income", "data": values(net[cols], 2)},
        ], "format": "number"}

    out["gsq-business"] = {
        "type": "tabs",
        "title": "Revenue and net income of GameStop",
        "subtitle": "Billions of US dollars, financial years to the end of January, 2015 to 2020 and 2015 to 2025",
        "note": [
            "GameStop's financial year ends on the Saturday closest to 31 January, so 2020 runs from February 2020 to January 2021, the month of the squeeze.",
            "The losses of 2018 and 2019 include write-downs of goodwill and of the value of stores.",
        ],
        "source": SOURCE,
        "tabs": [business_tab("2015 to 2020", early), business_tab("2015 to 2025", years)],
    }
    facts["revenue bn"] = revenue.round(3).to_dict()
    facts["net income bn"] = net.round(3).to_dict()
    facts["operating income bn"] = operating.round(3).to_dict()
    facts["interest income bn"] = interest.round(3).to_dict()
    facts["shares m (split-adjusted)"] = shares.round(1).to_dict()
    facts["quarterly shares m"] = q_shares.round(1).to_dict()

    # 2. short interest as a share of the shares in issue, June 2020 to December 2021
    p = toolkit(["GME"], key, "2020-06-01", "2025-12-31", benchmark_ticker="^GSPC")
    si = p.get_short_interest()
    si.index = si.index.astype(str)
    si = si.loc["2020-06-01":"2021-12-31"]
    # the shares in issue before the split: the weighted average of the financial quarter the
    # settlement date falls in, divided by four (FINRA counts the shares as they were traded)
    quarter = [str((pd.Timestamp(d) - pd.DateOffset(months=1)).to_period("Q")) for d in si.index]
    in_issue = pd.Series([q_shares[label] / 4 for label in quarter], index=si.index)
    ratio = si["Short Interest"] / 1e6 / in_issue * 100
    out["gsq-short"] = {
        "type": "line",
        "title": "Short interest in GameStop",
        "subtitle": "% of the shares in issue, twice a month, June 2020 to December 2021",
        "note": [
            "Short interest is the number of shares sold short and not yet bought back. It is reported by brokers to FINRA for the middle and the end of each month. It is set against GameStop's average number of shares in issue in that financial quarter, before the four-for-one split of July 2022.",
            "A share lent out and sold short can be bought by someone who lends it out again, so the short interest can be larger than the number of shares in issue. Against the shares free to trade, which leaves out those held by insiders, it was higher still.",
        ],
        "source": FINRA,
        "x": list(si.index),
        "series": [{"name": "GameStop", "data": values(ratio, 1)}],
        "format": "number",
        "markers": [
            {"x": snap(si.index, "2021-01-15"), "label": "Squeeze"},
            {"x": snap(si.index, "2021-06-15"), "label": "Share sale"},
        ],
    }
    facts["short interest m"] = (si["Short Interest"] / 1e6).round(1).to_dict()
    facts["short interest % in issue"] = ratio.round(1).to_dict()
    facts["days to cover"] = si["Days to Cover"].round(2).to_dict()

    # 3. share price against the S&P 500 and the shares traded
    hist = p.get_historical_data()
    close = hist["Close"][["GME", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    volume = hist["Volume"]["GME"].astype(float)
    volume.index = volume.index.astype(str)
    rebased = rebase(close, "2020-12-31")
    window = rebased.loc[:"2021-02-26"]
    pre = close.loc["2020-12-15":"2020-12-30"] / close.loc["2020-12-31"] * 100
    window = pd.concat([pre, window])
    # turnover: shares traded as a share of the shares in issue (both adjusted for the split)
    traded = volume.loc["2020-12-15":"2021-02-26"]
    turnover = traded / 1e6 / q_shares["2020Q4"] * 100
    w = weekly(rebased)
    names = {"GME": "GameStop", "Benchmark": "S&P 500"}
    markers = [
        {"x": snap(window.index, "2021-01-11"), "label": "New board members"},
        {"x": snap(window.index, "2021-01-28"), "label": "Brokers limit buying"},
    ]
    out["gsq-price"] = {
        "type": "tabs",
        "title": "Share price of GameStop against the S&P 500",
        "subtitle": "Daily close, 31 December 2020 = 100, log scale, December 2020 to February 2021 and 2020 to 2025",
        "note": [
            f"GameStop closed 2020 at ${close.loc['2020-12-31', 'GME'] * 4:.2f} a share, which is set to 100, and 27 January 2021 at about ${close.loc['2021-01-27', 'GME'] * 4:.1f}. After the four-for-one split of July 2022 these prices read ${close.loc['2020-12-31', 'GME']:.2f} and ${close.loc['2021-01-27', 'GME']:.2f}. Prices are without dividends.",
            "Shares traded is the number of GameStop shares that changed hands on the day, as a percentage of the roughly 261 million shares in issue (after the split). The scale of the price tabs is logarithmic, and the long tab shows the last close of each week.",
        ],
        "source": PRICES,
        "tabs": [
            {"type": "line", "label": "Share price, December 2020 to February 2021", "log": True, "x": list(window.index), "series": [
                {"name": names[c], "data": values(window[c], 1)} for c in ["GME", "Benchmark"]
            ], "format": "number", "markers": markers},
            {"type": "bar", "label": "Shares traded, % of shares in issue", "x": list(turnover.index), "series": [
                {"name": "GameStop", "data": values(turnover, 1)},
            ], "format": "number", "markers": markers},
            {"type": "line", "label": "Share price, 2020 to 2025", "log": True, "x": list(w.index), "series": [
                {"name": names[c], "data": values(w[c], 1)} for c in ["GME", "Benchmark"]
            ], "format": "number", "markers": [
                {"x": snap(w.index, "2021-01-27"), "label": "Squeeze"},
                {"x": snap(w.index, "2024-05-13"), "label": "Second rally"},
            ]},
        ],
    }
    for day in ["2020-12-31", "2021-01-08", "2021-01-12", "2021-01-13", "2021-01-22", "2021-01-26", "2021-01-27", "2021-01-28", "2021-01-29", "2021-02-01", "2021-02-02", "2021-02-04", "2021-02-19", "2021-02-26", "2021-03-10", "2021-06-08", "2021-06-09", "2021-12-31", "2022-12-30", "2023-12-29", "2024-05-13", "2024-05-14", "2024-06-07", "2024-12-31", "2025-12-31"]:
        d = snap(close.index, day)
        facts[f"close {d}"] = close.loc[d].round(2).to_dict()
        facts[f"rebased {d}"] = rebased.loc[d].round(1).to_dict() if d in rebased.index else None
    daily = close["GME"].pct_change() * 100
    facts["best days %"] = daily.nlargest(5).round(1).to_dict()
    facts["worst days %"] = daily.nsmallest(5).round(1).to_dict()
    facts["turnover %"] = turnover.round(1).nlargest(8).to_dict()
    facts["volume m (split-adjusted)"] = (traded / 1e6).round(1).nlargest(5).to_dict()
    facts["gme max"] = [close["GME"].idxmax(), round(float(close["GME"].max()), 2)]

    # 4. cash and debt by financial year
    out["gsq-cash"] = {
        "type": "bar",
        "title": "Cash and debt of GameStop",
        "subtitle": "Billions of US dollars at the end of each financial year (end of January), 2015 to 2025",
        "note": [
            "Cash includes short-term investments. Debt is borrowing plus lease debt as FinancialModelingPrep reports it: the debt of 2025 is mostly convertible bonds GameStop sold that year.",
            "GameStop sold 3.5 million and 5 million new shares in April and June 2021 (before the split), and 45 million and 75 million in May and June 2024 (after it).",
        ],
        "source": SOURCE,
        "x": years,
        "series": [
            {"name": "Cash", "data": values(cash[years], 2)},
            {"name": "Debt", "data": values(debt[years], 2)},
        ],
        "format": "number",
        "markers": [
            {"x": "2021", "label": "Share sales"},
            {"x": "2024", "label": "Share sales"},
        ],
    }
    facts["cash bn"] = cash.round(3).to_dict()
    facts["debt bn"] = debt.round(3).to_dict()
    facts["equity bn"] = equity.round(3).to_dict()
    facts["common stock issued bn"] = stock_issued.round(3).to_dict()

    # 5. Then and Now: AMC Entertainment against the S&P 500, and its cash and debt
    a = toolkit(["AMC"], key, "2020-12-01", "2025-12-31", benchmark_ticker="^GSPC")
    ac = a.get_historical_data()["Close"][["AMC", "Benchmark"]].astype(float)
    ac.index = ac.index.astype(str)
    ar = rebase(ac, "2020-12-31")
    aw = weekly(ar)
    aq = toolkit(["AMC"], key, "2018-01-01", "2025-12-31")
    a_inc = aq.get_income_statement()
    a_bs = aq.get_balance_sheet_statement()
    a_cash = row(a_bs, "Cash and Short Term Investments") / 1e9
    a_debt = row(a_bs, "Total Debt") / 1e9
    a_net = row(a_inc, "Net Income") / 1e9
    a_shares = row(a_inc, "Weighted Average Shares") / 1e6
    a_q = [str(i) for i in range(2019, 2026)]
    out["gsq-then-now"] = {
        "type": "tabs",
        "title": "AMC Entertainment: share price, cash and debt",
        "subtitle": "Share price, 31 December 2020 = 100, log scale; cash and debt in billions of US dollars, 2019 to 2025",
        "note": [
            "AMC's prices are adjusted for its one-for-ten reverse split of August 2023 and show the last close of each week. They leave out the APE units AMC handed its shareholders in August 2022, one for each share, which were later turned into shares, so they overstate what a shareholder lost from then on.",
            "Cash and debt at the end of each year. Debt includes the leases of its cinemas as FinancialModelingPrep reports them, and cash includes short-term investments.",
        ],
        "source": "Daily prices and company filings via FinancialModelingPrep",
        "tabs": [
            {"type": "line", "label": "Share price, 2021 to 2025", "log": True, "x": list(aw.index), "series": [
                {"name": "AMC", "data": values(aw["AMC"], 1)},
                {"name": "S&P 500", "data": values(aw["Benchmark"], 1)},
            ], "format": "number", "markers": [
                {"x": snap(aw.index, "2021-06-02"), "label": "Share sales"},
                {"x": snap(aw.index, "2023-08-24"), "label": "Reverse split"},
            ]},
            {"type": "bar", "label": "Cash and debt, 2019 to 2025", "x": a_q, "series": [
                {"name": "Cash", "data": values(a_cash[a_q], 2)},
                {"name": "Debt", "data": values(a_debt[a_q], 2)},
            ], "format": "number"},
        ],
    }
    facts["amc max"] = [ac["AMC"].idxmax(), round(float(ac["AMC"].max()), 2)]
    for day in ["2020-12-31", "2021-01-27", "2021-06-02", "2021-12-31", "2022-12-30", "2023-12-29", "2025-12-31"]:
        d = snap(ac.index, day)
        facts[f"amc close {d}"] = ac.loc[d].round(2).to_dict()
        facts[f"amc rebased {d}"] = ar.loc[d].round(1).to_dict()
    facts["amc cash bn"] = a_cash.round(3).to_dict()
    facts["amc debt bn"] = a_debt.round(3).to_dict()
    facts["amc net income bn"] = a_net.round(3).to_dict()
    facts["amc shares m"] = a_shares.round(1).to_dict()
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

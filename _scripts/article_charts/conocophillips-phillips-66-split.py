"""The charts of /articles/conocophillips-phillips-66-split.

Writes assets/data/article-charts/conocophillips-phillips-66-split.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/conocophillips-phillips-66-split.py

ConocoPhillips (COP) spun off its refining, marketing, pipeline and chemicals business as Phillips 66
(PSX) after the close of 30 April 2012, one Phillips 66 share for every two ConocoPhillips shares.
Charts: the net margin of both halves from 2011, the share prices against the S&P 500 from the last
close before the separation, and ConocoPhillips' revenue and net income from 2012. Murphy Oil (MUR)
and its spin-off of Murphy USA (MUSA) on 30 August 2013 is the Then and Now.

FinancialModelingPrep shows ConocoPhillips' accounts from 2010 restated without the refining
business (revenue falls from $149 billion in 2009 to $56 billion in 2010), so nothing here uses
ConocoPhillips' figures before 2011, and its 2011 profit is the profit from continuing operations.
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

SLUG = "conocophillips-phillips-66-split"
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

    # Statements of both companies, 2011 to 2025
    toolkit = Toolkit(["COP", "PSX"], api_key=key, start_date="2010-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    income = toolkit.get_income_statement().astype(float)
    income.columns = [str(c) for c in income.columns]
    years = [str(y) for y in range(2011, 2026)]
    short = [str(y) for y in range(2011, 2017)]
    cop_rev = income.loc[("COP", "Revenue"), years]
    psx_rev = income.loc[("PSX", "Revenue"), years]
    # ConocoPhillips: profit from continuing operations, the business it kept (equal to net income from 2015)
    cop_net = income.loc[("COP", "Net Income from Continuing Operations"), years]
    psx_net = income.loc[("PSX", "Net Income"), years]
    cop_margin = cop_net / cop_rev
    psx_margin = psx_net / psx_rev

    # 1. Net margin of the two halves
    out["cop-margins"] = {
        "type": "tabs",
        "title": "Net margin of ConocoPhillips and Phillips 66",
        "subtitle": "Net income as a share of revenue, years to 31 December, ConocoPhillips from continuing operations",
        "note": [
            "ConocoPhillips' figures are its revenue and its profit from continuing operations, the business it kept. Its results from Phillips 66 up to the separation and from oil and gas fields it sold later are booked apart, as discontinued operations, and left out. From 2015 the profit from continuing operations equals net income. Phillips 66's figures for 2011 come from the accounts it published for its business before the separation.",
            "In 2011 the two had revenue of about $64 billion (ConocoPhillips) and $197 billion (Phillips 66), and profit of about $7.2 billion and $4.8 billion. The two figures don't add up to the old group's total, because the oil that one half sold to the other is counted in both.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "2011 to 2016", "x": short, "series": [
                {"name": "ConocoPhillips", "data": values(cop_margin.loc[short])},
                {"name": "Phillips 66", "data": values(psx_margin.loc[short])},
            ], "format": "percent", "markers": [{"x": "2012", "label": "Split"}]},
            {"type": "line", "label": "2011 to 2025", "x": years, "series": [
                {"name": "ConocoPhillips", "data": values(cop_margin)},
                {"name": "Phillips 66", "data": values(psx_margin)},
            ], "format": "percent", "markers": [{"x": "2012", "label": "Split"}]},
        ],
    }
    facts["revenue bn"] = {"COP": (cop_rev / 1e9).round(1).to_dict(), "PSX": (psx_rev / 1e9).round(1).to_dict()}
    facts["net income bn"] = {"COP": (cop_net / 1e9).round(2).to_dict(), "PSX": (psx_net / 1e9).round(2).to_dict()}
    facts["net margin %"] = {"COP": (cop_margin * 100).round(1).to_dict(), "PSX": (psx_margin * 100).round(1).to_dict()}
    tot_rev = cop_rev["2011"] + psx_rev["2011"]
    tot_net = cop_net["2011"] + psx_net["2011"]
    facts["2011 refining share of revenue %"] = round(float(psx_rev["2011"] / tot_rev * 100), 1)
    facts["2011 refining share of profit %"] = round(float(psx_net["2011"] / tot_net * 100), 1)
    facts["avg margin 2011-2014 %"] = {"COP": round(float(cop_margin.loc["2011":"2014"].mean() * 100), 1), "PSX": round(float(psx_margin.loc["2011":"2014"].mean() * 100), 1)}

    # 2. Share prices against the S&P 500, 30 April 2012 = 100
    prices = Toolkit(["COP", "PSX"], api_key=key, start_date="2011-01-03", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    close = prices.get_historical_data()["Close"][["COP", "PSX", "Benchmark"]].astype(float)
    close.index = close.index.astype(str)
    facts["announcement day % (14 July 2011)"] = (close.pct_change() * 100).loc["2011-07-14"].round(2).to_dict()
    close = close.loc["2012-04-30":].dropna()
    # one holding: two ConocoPhillips shares kept, with the Phillips 66 share they received
    close["Holding"] = close["COP"] + 0.5 * close["PSX"]
    close = close.rename(columns={"COP": "ConocoPhillips", "PSX": "Phillips 66", "Benchmark": "S&P 500"})
    rebased = close / close.iloc[0] * 100
    to_2016 = rebased.loc[:"2016-12-30"]
    full = weekly(rebased)
    out["cop-price"] = {
        "type": "tabs",
        "title": "Share prices of ConocoPhillips and Phillips 66 against the S&P 500",
        "subtitle": "Closing prices, 30 April 2012 = 100",
        "note": [
            "All lines are set to 100 at the close of 30 April 2012, the last trading day before the separation. Phillips 66 was already trading on a when-issued basis that day. ConocoPhillips' prices before the separation are adjusted by the data provider for the shares it handed out, so they show only the part that stayed with ConocoPhillips.",
            "The holding is two ConocoPhillips shares and the one Phillips 66 share they received, valued at the day's closes. Dividends are left out: both companies paid out a large part of their profit, so all lines understate what an owner earned. The longer tabs show the close of each week.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {"type": "line", "label": "2012 to 2016", "x": list(to_2016.index), "series": [
                {"name": n, "data": values(to_2016[n], 1)} for n in ["ConocoPhillips", "Phillips 66", "S&P 500"]
            ], "format": "number", "markers": [
                {"x": "2014-06-30", "label": "Oil starts to fall"},
                {"x": "2016-02-04", "label": "Dividend cut"},
            ]},
            {"type": "line", "label": "2012 to 2025", "x": list(full.index), "series": [
                {"name": n, "data": values(full[n], 1)} for n in ["ConocoPhillips", "Phillips 66", "S&P 500"]
            ], "format": "number"},
            {"type": "line", "label": "Holding, 2012 to 2025", "x": list(full.index), "series": [
                {"name": n, "data": values(full[n], 1)} for n in ["Holding", "S&P 500"]
            ], "format": "number"},
        ],
    }
    facts["rebased"] = {d: rebased.loc[d].round(1).to_dict() for d in ["2012-12-31", "2013-12-31", "2014-06-30", "2014-07-23", "2014-12-31", "2015-12-31", "2016-02-04", "2016-02-11", "2016-12-30", "2019-12-31", "2020-12-31", "2022-12-30", "2025-12-31"]}
    facts["close"] = {d: close.loc[d].round(2).to_dict() for d in ["2012-04-30", "2012-05-01", "2025-12-31"]}
    w = rebased.loc[:"2016-12-30"]
    facts["COP peak and low to 2016"] = [w["ConocoPhillips"].idxmax(), round(float(w["ConocoPhillips"].max()), 1), w["ConocoPhillips"].idxmin(), round(float(w["ConocoPhillips"].min()), 1)]
    facts["COP fall peak to low %"] = round(float((w["ConocoPhillips"].min() / w["ConocoPhillips"].max() - 1) * 100), 1)
    facts["PSX change 2014-06-30 to 2016-01-20 %"] = round(float((w.loc["2016-01-20", "Phillips 66"] / w.loc["2014-06-30", "Phillips 66"] - 1) * 100), 1)
    facts["COP net income incl. discontinued bn"] = (income.loc[("COP", "Net Income"), years] / 1e9).round(2).to_dict()
    facts["dividend cut day % (4 Feb 2016)"] = (close.pct_change() * 100).loc["2016-02-04"].round(2).to_dict()

    # 3. ConocoPhillips' revenue and net income after the split
    yrs = [str(y) for y in range(2012, 2026)]
    yshort = [str(y) for y in range(2012, 2017)]
    rev = cop_rev.loc[yrs] / 1e9
    net = cop_net.loc[yrs] / 1e9
    out["cop-income"] = {
        "type": "tabs",
        "title": "Revenue and net income of ConocoPhillips",
        "subtitle": "Billions of US dollars, years to 31 December, net income from continuing operations",
        "note": [
            "Net income is the profit from continuing operations. For 2012 it leaves out Phillips 66's results up to the separation, and for 2012 to 2014 about $1 billion a year from oil and gas fields ConocoPhillips sold, both booked as discontinued operations. From 2015 it equals net income. The later years include the companies ConocoPhillips bought, among them Concho Resources (2021) and Marathon Oil (2024).",
            "On 4 February 2016 ConocoPhillips cut its quarterly dividend to 25 cents a share from 74 cents.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "2012 to 2016", "x": yshort, "series": [
                {"name": "Revenue", "data": values(rev.loc[yshort], 1)},
                {"name": "Net income", "data": values(net.loc[yshort], 2)},
            ], "format": "number", "markers": [{"x": "2016", "label": "Dividend cut"}]},
            {"type": "bar", "label": "2012 to 2025", "x": yrs, "series": [
                {"name": "Revenue", "data": values(rev, 1)},
                {"name": "Net income", "data": values(net, 2)},
            ], "format": "number", "markers": [{"x": "2016", "label": "Dividend cut"}]},
        ],
    }

    cash = toolkit.get_cash_flow_statement().astype(float)
    cash.columns = [str(c) for c in cash.columns]
    facts["COP dividends paid bn"] = (cash.loc[("COP", "Dividends Paid"), yrs] / 1e9).round(2).to_dict()
    facts["COP operating cash flow bn"] = (cash.loc[("COP", "Operating Cash Flow"), yrs] / 1e9).round(2).to_dict()
    facts["COP capex bn"] = (cash.loc[("COP", "Capital Expenditure"), yrs] / 1e9).round(2).to_dict()

    economics = Economics(start_date="2010-01-01", end_date="2025-12-31")
    brent = economics.get_commodity_prices(commodity="Crude oil Brent")
    brent.index = brent.index.astype(str)
    b = brent.iloc[:, 0].astype(float)
    facts["brent monthly"] = b.loc[["2011-07", "2012-04", "2014-06", "2016-01", "2019-12", "2025-12"]].round(1).to_dict()
    facts["brent yearly avg"] = {str(y): round(float(b.loc[f"{y}-01":f"{y}-12"].mean()), 1) for y in range(2011, 2026)}

    # 4. Then and Now: Murphy Oil and Murphy USA, 29 August 2013 = 100, to 31 December 2019
    murphy = Toolkit(["MUR", "MUSA"], api_key=key, start_date="2013-08-01", end_date="2019-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    mc = murphy.get_historical_data()["Close"][["MUR", "MUSA", "Benchmark"]].astype(float)
    mc.index = mc.index.astype(str)
    mc = mc.loc["2013-08-29":].dropna()
    mc = mc.rename(columns={"MUR": "Murphy Oil", "MUSA": "Murphy USA", "Benchmark": "S&P 500"})
    mrb = mc / mc.iloc[0] * 100
    mweek = weekly(mrb)
    out["cop-then-now"] = {
        "type": "line",
        "title": "Share prices of Murphy Oil and Murphy USA against the S&P 500",
        "subtitle": "Closing prices of each week, 29 August 2013 = 100, to 31 December 2019",
        "note": [
            "All lines are set to 100 at the close of 29 August 2013, the last trading day before Murphy USA was spun off; it was trading on a when-issued basis that day. Murphy Oil's earlier prices are adjusted by the data provider for the shares it handed out. Dividends are left out.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "x": list(mweek.index),
        "series": [{"name": n, "data": values(mweek[n], 1)} for n in ["Murphy Oil", "Murphy USA", "S&P 500"]],
        "format": "number",
        "log": True,
        "markers": [{"x": "2014-06-27", "label": "Oil starts to fall"}],
    }
    facts["murphy rebased"] = {d: mrb.loc[d].round(1).to_dict() for d in ["2013-08-30", "2014-06-30", "2014-12-31", "2015-12-31", "2016-02-11", "2016-12-30", "2018-12-31", "2019-12-31"]}
    facts["MUR low"] = [mrb["Murphy Oil"].idxmin(), round(float(mrb["Murphy Oil"].min()), 1)]
    m = Toolkit(["MUR", "MUSA"], api_key=key, start_date="2012-01-01", end_date="2019-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    minc = m.get_income_statement().astype(float)
    minc.columns = [str(c) for c in minc.columns]
    my = [str(y) for y in range(2013, 2020)]
    facts["murphy net income bn"] = {t: (minc.loc[(t, "Net Income"), my] / 1e9).round(2).to_dict() for t in ["MUR", "MUSA"]}
    facts["murphy revenue bn"] = {t: (minc.loc[(t, "Revenue"), my] / 1e9).round(2).to_dict() for t in ["MUR", "MUSA"]}
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

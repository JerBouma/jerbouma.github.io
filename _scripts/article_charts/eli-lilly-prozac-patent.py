"""The charts of /articles/eli-lilly-prozac-patent.

Writes assets/data/article-charts/eli-lilly-prozac-patent.json and nothing else.
Prices and statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/eli-lilly-prozac-patent.py

Eli Lilly (LLY): Prozac approved in the United States on 29 December 1987, the appeals court ruling
on its patent on 9 August 2000, the first generic copies on 2 August 2001. Charts: the share price
against the S&P 500 from the end of 1987 to the day before the ruling, the share price around the
ruling (8 August 2000 = 100), revenue and net income. AstraZeneca (AZN.L) against the FTSE 100,
with its patent losses of 2012 to 2016, is the Then and Now.

FinancialModelingPrep's statements for Eli Lilly start in 1985 and have no sales by product before
2011, so the Prozac and Zyprexa sales in the text come from Lilly's annual reports.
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

SLUG = "eli-lilly-prozac-patent"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def prices(tickers, key, start, end, benchmark):
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    data = toolkit.get_historical_data()["Close"].astype(float)
    data.index = pd.to_datetime(data.index.astype(str))
    return data.sort_index()


def month_end(frame):
    out = frame.groupby(frame.index.to_period("M")).last()
    out.index = out.index.strftime("%Y-%m")
    return out


def income_statement(ticker, key, start):
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    income = toolkit.get_income_statement().astype(float)
    income.columns = [str(c) for c in income.columns]
    return income


def snap(frame, day):
    return frame.loc[frame.index[frame.index <= day][-1]]


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    close = prices(["LLY"], key, "1987-01-01", "2025-12-31", "^GSPC")
    close = close.rename(columns={"LLY": "Eli Lilly", "Benchmark": "S&P 500"})[["Eli Lilly", "S&P 500"]].dropna()
    lly = close["Eli Lilly"]

    # 1. Share price from the approval of Prozac to the day before the ruling
    run = close.loc["1987-12-29":"2000-08-08"]
    run_rebased = run / run.iloc[0] * 100
    facts["approval day"] = {"date": run.index[0].strftime("%Y-%m-%d"), **run.iloc[0].round(4).to_dict()}
    facts["day before ruling"] = {"date": run.index[-1].strftime("%Y-%m-%d"), **run.iloc[-1].round(4).to_dict()}
    facts["1987 to 2000 multiple"] = (run.iloc[-1] / run.iloc[0]).round(2).to_dict()
    rm = month_end(run_rebased)
    out["lpz-run"] = {
        "type": "line",
        "title": "Share price of Eli Lilly against the S&P 500",
        "subtitle": "Month-end closes, 29 December 1987 = 100, to 8 August 2000, log scale",
        "note": [
            "Both lines are set to 100 on 29 December 1987, the day Prozac was approved in the United States, and end on 8 August 2000, the day before the appeals court ruling. Prices are adjusted for share splits; dividends are left out.",
            "The axis is logarithmic, so equal distances are equal percentage changes.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "x": list(rm.index),
        "series": [{"name": n, "data": values(rm[n], 1)} for n in ["Eli Lilly", "S&P 500"]],
        "format": "number",
        "log": True,
        "markers": [{"x": "1988-01", "label": "Prozac launched"}],
    }

    # 2. The ruling: 8 August 2000 = 100, daily to the end of 2002, and month-end to 2025
    base = close.loc["2000-08-08"]
    around = close.loc["2000-01-03":"2002-12-31"] / base * 100
    full = month_end(close.loc["2000-01-01":] / base * 100)
    shares = income_statement("LLY", key, "1985-01-01").loc["Weighted Average Shares", "2000"]
    facts["ruling day"] = {
        "close before": round(float(lly.loc["2000-08-08"]), 2),
        "close after": round(float(lly.loc["2000-08-09"]), 2),
        "fall": round(float(lly.loc["2000-08-09"] / lly.loc["2000-08-08"] - 1), 4),
        "S&P 500 change": round(float(close["S&P 500"].loc["2000-08-09"] / close["S&P 500"].loc["2000-08-08"] - 1), 4),
        "value lost bn (weighted shares 2000)": round(float((lly.loc["2000-08-08"] - lly.loc["2000-08-09"]) * shares / 1e9), 1),
    }
    facts["2000 year end"] = round(float(snap(lly, "2000-12-31")), 2)
    facts["generic launch close 2001-08-02"] = round(float(lly.loc["2001-08-02"]), 2)
    low = lly.loc["2000-08-09":"2003-12-31"]
    facts["low to 2003"] = {"date": low.idxmin().strftime("%Y-%m-%d"), "close": round(float(low.min()), 2), "vs 8 Aug 2000": round(float(low.min() / lly.loc["2000-08-08"] - 1), 3)}
    facts["2002 year end vs 8 Aug 2000"] = (snap(close, "2002-12-31") / base * 100).round(1).to_dict()
    facts["2025 year end"] = {"close": round(float(lly.iloc[-1]), 2), **(close.iloc[-1] / base * 100).round(1).to_dict(), "date": close.index[-1].strftime("%Y-%m-%d")}
    first_above = lly.loc["2000-08-09":][lly.loc["2000-08-09":] > lly.loc["2000-08-08"]]
    facts["first close above 8 Aug 2000"] = first_above.index[0].strftime("%Y-%m-%d") if len(first_above) else None
    a = around.copy()
    a.index = a.index.strftime("%Y-%m-%d")
    out["lpz-ruling"] = {
        "type": "tabs",
        "title": "Share price of Eli Lilly against the S&P 500",
        "subtitle": "8 August 2000 = 100, the day before the appeals court ruling",
        "note": [
            "Both lines are set to 100 on 8 August 2000, the last close before the ruling. Prices are adjusted for share splits; dividends are left out.",
            "The first tab has daily closes from January 2000 to December 2002. The second has month-end closes from 2000 to 2025 on a logarithmic axis, where equal distances are equal percentage changes.",
        ],
        "source": "Daily prices via Yahoo Finance, data to 31 December 2025",
        "tabs": [
            {"type": "line", "label": "2000 to 2002", "x": list(a.index), "series": [
                {"name": n, "data": values(a[n], 1)} for n in ["Eli Lilly", "S&P 500"]
            ], "format": "number", "markers": [
                {"x": "2000-08-09", "label": "Court ruling"},
                {"x": "2001-08-02", "label": "First copies"},
            ]},
            {"type": "line", "label": "2000 to 2025", "x": list(full.index), "series": [
                {"name": n, "data": values(full[n], 1)} for n in ["Eli Lilly", "S&P 500"]
            ], "format": "number", "log": True, "markers": [
                {"x": "2000-08", "label": "Court ruling"},
            ]},
        ],
    }

    # 3. Revenue, 1995 to 2005 and 1985 to 2025
    income = income_statement("LLY", key, "1985-01-01")
    years = [str(y) for y in range(1985, 2026)]
    short = [str(y) for y in range(1995, 2006)]
    revenue = income.loc["Revenue", years] / 1e9
    facts["revenue bn"] = revenue.round(3).to_dict()
    facts["revenue 2001 vs 2000"] = round(float(revenue["2001"] / revenue["2000"] - 1), 3)
    facts["revenue 2002 vs 2001"] = round(float(revenue["2002"] / revenue["2001"] - 1), 3)
    facts["revenue 2025 vs 2000"] = round(float(revenue["2025"] / revenue["2000"]), 1)
    out["lpz-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Eli Lilly",
        "subtitle": "Billions of US dollars, calendar years",
        "note": [
            "Revenue as FinancialModelingPrep reports it. From 1994 the figures leave out the medical devices business, which Lilly split off as Guidant in September 1995 and reported as discontinued.",
            "FinancialModelingPrep's statements for Eli Lilly start in 1985 and have no sales by product for these years, so the Prozac and Zyprexa sales in the text come from Lilly's annual reports.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "1995 to 2005", "x": short, "series": [
                {"name": "Revenue", "data": values(revenue[short], 3)},
            ], "format": "number", "markers": [{"x": "2000", "label": "Court ruling"}, {"x": "2001", "label": "First copies"}]},
            {"type": "bar", "label": "1985 to 2025", "x": years, "series": [
                {"name": "Revenue", "data": values(revenue, 3)},
            ], "format": "number", "markers": [{"x": "1988", "label": "Prozac launched"}, {"x": "2001", "label": "First copies"}]},
        ],
    }

    # 4. Net income, 1995 to 2005
    net = income.loc["Net Income", short] / 1e9
    margin = income.loc["Net Income", years] / income.loc["Revenue", years]
    facts["net income bn"] = (income.loc["Net Income", years] / 1e9).round(3).to_dict()
    facts["net margin"] = margin.round(4).to_dict()
    facts["eps diluted"] = income.loc["EPS Diluted", short].round(2).to_dict()
    facts["net income 2002 vs 2000"] = round(float(net["2002"] / net["2000"] - 1), 3)
    facts["eps 2002 vs 2000"] = round(float(income.loc["EPS Diluted", "2002"] / income.loc["EPS Diluted", "2000"] - 1), 3)
    out["lpz-profit"] = {
        "type": "bar",
        "title": "Net income of Eli Lilly",
        "subtitle": "Billions of US dollars, calendar years, 1995 to 2005",
        "note": [
            "Net income as FinancialModelingPrep reports it. The high figure of 1995 includes the medical devices business and its split-off as Guidant in September 1995. The loss of 1997 comes from a write-down of about $2.4 billion on PCS Health Systems, a pharmacy benefit manager Lilly sold in January 1999.", "The low profit of 2004 includes a tax charge on profits brought back from abroad and a charge for buying Applied Molecular Evolution.",
        ],
        "source": SOURCE,
        "x": short,
        "series": [{"name": "Net income", "data": values(net, 3)}],
        "format": "number",
        "markers": [{"x": "2000", "label": "Court ruling"}, {"x": "2001", "label": "First copies"}],
    }

    # 5. Then and Now: AstraZeneca, revenue 2009 to 2018 and share price against the FTSE 100
    az = income_statement("AZN", key, "2008-01-01")
    az_years = [str(y) for y in range(2009, 2019)]
    az_rev = az.loc["Revenue", az_years] / 1e9
    facts["AZN revenue bn"] = az_rev.round(2).to_dict()
    facts["AZN revenue 2018 vs 2011"] = round(float(az_rev["2018"] / az_rev["2011"] - 1), 3)
    azp = prices(["AZN.L"], key, "2011-12-01", "2018-12-31", "^FTSE")
    azp = azp.rename(columns={"AZN.L": "AstraZeneca", "Benchmark": "FTSE 100"})[["AstraZeneca", "FTSE 100"]].dropna()
    azp = azp.loc["2011-12-30":]
    az_rebased = azp / azp.iloc[0] * 100
    facts["AZN.L first"] = {"date": azp.index[0].strftime("%Y-%m-%d"), **azp.iloc[0].round(1).to_dict()}
    facts["AZN.L 2018 end rebased"] = az_rebased.iloc[-1].round(1).to_dict()
    facts["AZN.L bid days"] = {d: azp.loc[d].round(1).to_dict() for d in ["2014-05-16", "2014-05-19"]}
    facts["AZN.L bid day fall"] = round(float(azp["AstraZeneca"].loc["2014-05-19"] / azp["AstraZeneca"].loc["2014-05-16"] - 1), 3)
    azm = month_end(az_rebased)
    out["lpz-azn"] = {
        "type": "tabs",
        "title": "Revenue and share price of AstraZeneca",
        "subtitle": "Revenue, 2009 to 2018; share price against the FTSE 100, 30 December 2011 = 100",
        "note": [
            "Revenue in billions of US dollars as FinancialModelingPrep reports it, calendar years.",
            "The share price is the London listing in pence, against the FTSE 100, both set to 100 on 30 December 2011, with month-end closes and without dividends. The pound fell against the dollar after June 2016, so measured in dollars the rise was smaller.",
        ],
        "source": "Company filings via FinancialModelingPrep; daily prices via Yahoo Finance, data to 31 December 2018",
        "tabs": [
            {"type": "bar", "label": "Revenue, 2009 to 2018", "x": az_years, "series": [
                {"name": "Revenue", "data": values(az_rev, 3)},
            ], "format": "number", "markers": [{"x": "2012", "label": "Seroquel copies"}, {"x": "2016", "label": "Crestor copies"}]},
            {"type": "line", "label": "Share price, 2011 to 2018", "x": list(azm.index), "series": [
                {"name": n, "data": values(azm[n], 1)} for n in ["AstraZeneca", "FTSE 100"]
            ], "format": "number", "markers": [{"x": "2014-05", "label": "Pfizer bid rejected"}]},
        ],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":"), ensure_ascii=False))
    print(json.dumps(facts, indent=1, default=str))

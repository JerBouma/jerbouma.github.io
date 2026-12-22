"""The charts of /articles/ibm-pc-sale-lenovo-2004.

Writes assets/data/article-charts/ibm-pc-sale-lenovo-2004.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/ibm-pc-sale-lenovo-2004.py

Daily prices come from Yahoo Finance through the Toolkit, yearly statements from
FinancialModelingPrep. Lenovo's fiscal year ends on 31 March; the Toolkit labels the year to
March 2006 as 2005, so the labels are moved one year on here ("year to March 2006").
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

SLUG = "ibm-pc-sale-lenovo-2004"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
SOURCE = "Company filings via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def prices(ticker, key, start, end, benchmark) -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance")
    history = toolkit.get_historical_data()
    frame = pd.concat({"close": history["Close"][ticker], "bench": history["Close"]["Benchmark"]}, axis=1).astype(float)
    frame.index = frame.index.astype(str)
    return frame.loc[start:end].dropna()


def statements(ticker, key, start, end=END) -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=end, convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    frame = pd.DataFrame({
        "revenue": income["Revenue"],
        "gross": income["Gross Profit"],
        "operating": income["Operating Income"],
        "net": income["Net Income"],
    })
    frame["gm"] = frame["gross"] / frame["revenue"]
    frame.index = frame.index.astype(str)
    return frame


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}
    ibm = statements("IBM", key, "1998-01-01")
    lenovo = statements("0992.HK", key, "2000-01-01")
    # the Toolkit labels Lenovo's year to 31 March 2006 as 2005: label it by the year it ends
    lenovo.index = [str(int(label) + 1) for label in lenovo.index]

    # 1. IBM revenue and net income, 1999 to 2008
    money = (ibm[["revenue", "net"]].loc["1999":"2008"] / 1e9)
    out["ipc-revenue"] = {
        "type": "tabs",
        "title": "Revenue and net income of IBM",
        "subtitle": "Billions of dollars per year, 1999 to 2008",
        "note": [
            "IBM's year ends on 31 December. The personal computer business was part of IBM until 30 April 2005, so 2005 still holds four months of it. IBM did not report the PC business on its own; its losses before tax from 2001 to mid-2004 came out in a filing for the sale.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "Revenue, 1999 to 2008", money, {"revenue": "Revenue"}, "number", 2, markers=[{"x": "2005", "label": "PCs sold"}]), "label": "Revenue"},
            {**chart("bar", "Net income, 1999 to 2008", money, {"net": "Net income"}, "number", 2, markers=[{"x": "2005", "label": "PCs sold"}]), "label": "Net income"},
        ],
    }
    facts["ibm revenue bn"] = money["revenue"].round(2).to_dict()
    facts["ibm net bn"] = money["net"].round(2).to_dict()

    # 2. Lenovo revenue and operating income, years to March 2002 to 2012, and to 2025
    len_money = lenovo[["revenue", "operating"]] / 1e9
    short = len_money.loc["2002":"2012"]
    long = len_money.loc["2002":"2025"]
    out["ipc-lenovo"] = {
        "type": "tabs",
        "title": "Revenue and operating income of Lenovo",
        "subtitle": "Billions of dollars per fiscal year to 31 March, years to March 2002 to 2025",
        "note": [
            "Lenovo's fiscal year ends on 31 March, so the bar marked 2006 is the year from April 2005 to March 2006, the first with the IBM PC business (from 1 May 2005). The years before 2006 are Lenovo's own business in China.",
            "Operating income is revenue minus the cost of the goods sold and the running costs, before interest and tax.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("bar", "Revenue, years to March 2002 to 2012", short, {"revenue": "Revenue"}, "number", 2, markers=[{"x": "2006", "label": "IBM PCs"}]), "label": "Revenue"},
            {**chart("bar", "Operating income, years to March 2002 to 2012", short, {"operating": "Operating income"}, "number", 3, markers=[{"x": "2006", "label": "IBM PCs"}]), "label": "Operating income"},
            {**chart("bar", "Revenue, years to March 2002 to 2025", long, {"revenue": "Revenue"}, "number", 2, markers=[{"x": "2006", "label": "IBM PCs"}]), "label": "Revenue to 2025"},
        ],
    }
    facts["lenovo revenue bn"] = len_money["revenue"].round(3).to_dict()
    facts["lenovo operating bn"] = len_money["operating"].round(3).to_dict()

    # 3. gross margin: IBM 1999 to 2008 and to 2025, and IBM against Lenovo
    gm_ibm = ibm[["gm"]]
    both = pd.DataFrame({
        "ibm": ibm["gm"].loc["2005":"2011"].values,
        "lenovo": lenovo["gm"].loc["2006":"2012"].values,
    }, index=[str(y) for y in range(2005, 2012)])
    events = [{"x": "2005", "label": "PCs sold"}, {"x": "2014", "label": "Servers sold"}, {"x": "2021", "label": "Kyndryl"}]
    out["ipc-margin"] = {
        "type": "tabs",
        "title": "Gross margin of IBM and Lenovo",
        "subtitle": "Gross profit as a share of revenue per year, IBM 1999 to 2025, Lenovo years to March 2006 to 2012",
        "note": [
            "Gross margin is revenue minus the direct cost of the goods and services sold, as a share of revenue: what is left to pay for research, sales, administration and profit.",
            "In the third tab Lenovo's fiscal year to March is set next to IBM's calendar year that ends three months earlier: Lenovo's year to March 2006 next to IBM's 2005. In 2014 IBM sold its x86 server business to Lenovo as well, and in November 2021 it split off Kyndryl, its business of running other companies' computer systems.",
        ],
        "source": SOURCE,
        "tabs": [
            {**chart("line", "IBM, 1999 to 2008", gm_ibm.loc["1999":"2008"], {"gm": "IBM"}, "percent", 4, markers=[events[0]]), "label": "1999 to 2008"},
            {**chart("line", "IBM, 1999 to 2025", gm_ibm.loc["1999":"2025"], {"gm": "IBM"}, "percent", 4, markers=events), "label": "1999 to 2025"},
            {**chart("line", "IBM and Lenovo, 2005 to 2011", both, {"ibm": "IBM", "lenovo": "Lenovo"}, "percent", 4), "label": "IBM and Lenovo"},
        ],
    }
    facts["ibm gm"] = (gm_ibm["gm"].loc["1999":"2025"] * 100).round(1).to_dict()
    facts["lenovo gm (year to March)"] = (lenovo["gm"].loc["2006":"2025"] * 100).round(1).to_dict()
    facts["ibm 2025 revenue bn"] = round(ibm.loc["2025", "revenue"] / 1e9, 2)

    # 4. IBM share price against the S&P 500 from 7 December 2004
    ibm_px = prices("IBM", key, "2004-12-07", "2010-12-31", "^GSPC")
    rebased = ibm_px / ibm_px.iloc[0] * 100
    len_px = prices("0992.HK", key, "2004-12-07", "2010-12-31", "^HSI")
    len_rebased = len_px / len_px.iloc[0] * 100
    out["ipc-price"] = {
        "type": "tabs",
        "title": "Share prices of IBM and Lenovo against their markets",
        "subtitle": "Daily closing price, 7 December 2004 = 100, to 31 December 2010",
        "note": [
            "The lines start at the close of 7 December 2004. The sale was announced that evening in New York, the morning of 8 December in Beijing. IBM is set against the S&P 500 and Lenovo, listed in Hong Kong, against the Hang Seng index. Prices are adjusted for splits and are without dividends.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {**chart("line", "IBM and the S&P 500", rebased, {"close": "IBM", "bench": "S&P 500"}, "number", 1, markers=[{"x": "2005-04-14", "label": "Profit warning"}, {"x": "2008-09-15", "label": "Lehman"}]), "label": "IBM"},
            {**chart("line", "Lenovo and the Hang Seng", len_rebased, {"close": "Lenovo", "bench": "Hang Seng"}, "number", 1, markers=[{"x": "2005-05-03", "label": "Deal closed"}]), "label": "Lenovo"},
        ],
    }
    for name, frame in (("ibm", rebased), ("lenovo", len_rebased)):
        for day in ["2004-12-08", "2004-12-31", "2005-04-13", "2005-04-15", "2005-04-29", "2005-12-30", "2007-12-31", "2008-12-31", "2010-12-31"]:
            facts[f"{name} price {day}"] = frame.loc[:day].iloc[-1].round(1).to_dict()

    # 5. Then and Now: Philips without its lighting business
    philips = statements("PHIA.AS", key, "2013-01-01")
    ph = philips[["revenue", "gm"]].loc["2014":"2019"].copy()
    ph["revenue"] = ph["revenue"] / 1e9
    ph_px = prices("PHIA.AS", key, "2016-05-26", "2019-12-31", "^AEX")
    ph_rebased = ph_px / ph_px.iloc[0] * 100
    out["ipc-philips"] = {
        "type": "tabs",
        "title": "Philips without its lighting business",
        "subtitle": "Revenue and gross margin per year, 2014 to 2019, and the share price from 26 May 2016 = 100",
        "note": [
            "Philips Lighting was listed on 27 May 2016 and renamed Signify in May 2018; Philips sold its last shares in September 2019. Revenue from 2017 is without lighting, which explains most of the drop from 2016; the years before are as first reported, with lighting.",
            "The share price lines start at the close of 26 May 2016, the day before the listing, against the AEX index of Amsterdam, without dividends.",
        ],
        "source": "Company filings via FinancialModelingPrep; daily prices via Yahoo Finance",
        "tabs": [
            {**chart("bar", "Revenue, billions of euros, 2014 to 2019", ph, {"revenue": "Revenue"}, "number", 2, markers=[{"x": "2016", "label": "Lighting listed"}]), "label": "Revenue"},
            {**chart("line", "Gross margin, 2014 to 2019", ph, {"gm": "Gross margin"}, "percent", 4, markers=[{"x": "2016", "label": "Lighting listed"}]), "label": "Gross margin"},
            {**chart("line", "Philips and the AEX, 26 May 2016 = 100", ph_rebased, {"close": "Philips", "bench": "AEX"}, "number", 1, markers=[{"x": "2019-09-19", "label": "Last shares sold"}]), "label": "Share price"},
        ],
    }
    facts["philips revenue bn"] = ph["revenue"].round(2).to_dict()
    facts["philips gm"] = (ph["gm"] * 100).round(1).to_dict()
    facts["philips price 2019-12-31"] = ph_rebased.iloc[-1].round(1).to_dict()
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

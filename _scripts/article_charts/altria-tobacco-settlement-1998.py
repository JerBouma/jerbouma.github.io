"""The charts of /articles/altria-tobacco-settlement-1998.

Writes assets/data/article-charts/altria-tobacco-settlement-1998.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/altria-tobacco-settlement-1998.py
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

SLUG = "altria-tobacco-settlement-1998"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
COMMON = {"convert_currency": False, "enforce_source": "FinancialModelingPrep"}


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


def history(ticker, benchmark, first, last, key) -> pd.DataFrame:
    """Daily close and dividends of one ticker, with the close of the index, in blocks of two years."""
    parts = []
    start = pd.Timestamp(first)
    while start <= pd.Timestamp(last):
        stop = min(start + pd.DateOffset(years=2) - pd.Timedelta(days=1), pd.Timestamp(last))
        toolkit = Toolkit([ticker], api_key=key, start_date=str(start.date()), end_date=str(stop.date()), benchmark_ticker=benchmark, **COMMON)
        data = toolkit.get_historical_data()
        parts.append(pd.DataFrame({
            "close": data["Close"][ticker],
            "dividend": data["Dividends"][ticker],
            "index": data["Close"]["Benchmark"],
        }))
        start = stop + pd.Timedelta(days=1)
    frame = pd.concat(parts).astype(float)
    frame.index = frame.index.astype(str)
    frame = frame[~frame.index.duplicated()]
    frame = frame.dropna(subset=["close"])
    counts = frame.groupby(frame.index.str[:4]).size()
    assert (counts.iloc[1:-1] > 240).all(), f"{ticker}: missing days {counts.to_dict()}"
    return frame


def total_return(frame) -> pd.Series:
    """Growth of one dollar with every dividend put back into the shares on the day it is paid."""
    daily = (frame["close"] + frame["dividend"].fillna(0)) / frame["close"].shift(1)
    return daily.fillna(1).cumprod()


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. the share price from the first national deal to the Florida verdict
    mo = history("MO", "^GSPC", "1996-01-01", "2007-03-31", key)
    price = mo.loc["1996-12-31":"2001-12-31", ["close", "index"]]
    price = price / price.iloc[0] * 100
    out["mos-price"] = {
        **chart("line", "Share price of Philip Morris", price, {"close": "Philip Morris", "index": "S&P 500"}, "number", 1),
        "subtitle": "Daily closing price, 31 December 1996 = 100, to 31 December 2001",
        "markers": [
            {"x": "1997-06-20", "label": "National deal"},
            {"x": "1998-11-23", "label": "Settlement"},
            {"x": "1999-09-22", "label": "US lawsuit"},
            {"x": "2000-07-14", "label": "Florida verdict"},
        ],
        "note": [
            "Philip Morris Companies took the name Altria Group in January 2003 and kept the ticker MO. Prices leave out dividends and are adjusted for share splits.",
            "The national deal of 20 June 1997 needed a law from Congress, which never came. The Master Settlement Agreement with 46 states was signed on 23 November 1998, after the four largest states had settled on their own.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
    }
    for day in ["1998-11-20", "1998-11-23", "1998-12-31", "2000-03-09", "2000-07-14", "2001-12-31"]:
        facts[f"price {day}"] = round(float(price.loc[:day].iloc[-1]["close"]), 1)
    facts["low"] = str(price["close"].loc["1998-11-23":].idxmin())
    facts["fall from settlement to low"] = round(float(price["close"].loc["1998-11-23":].min() / price.loc["1998-11-23", "close"] - 1), 3)
    facts["peak 1998"] = str(price["close"].loc["1998-01-01":"1998-12-31"].idxmax())

    # 2. total return with dividends, from the settlement to the last month before Kraft left
    tr_index = history("^SP500TR", "^GSPC", "1998-01-01", "2007-03-31", key)["close"]
    growth = pd.DataFrame({"MO": total_return(mo.loc["1998-01-01":"2007-03-30"]), "SPX": tr_index.loc["1998-01-01":"2007-03-30"]}).dropna()
    months = growth.groupby(growth.index.str[:7]).last()
    rebased = months.loc["1998-11":] / months.loc["1998-11"] * 100
    out["mos-return"] = {
        **chart("line", "Total return of Philip Morris and Altria", rebased, {"MO": "Philip Morris / Altria", "SPX": "S&P 500"}, "number", 1),
        "subtitle": "Last value of each month with dividends reinvested, November 1998 = 100, to March 2007",
        "markers": [{"x": "2000-02", "label": "Low"}, {"x": "2003-01", "label": "Named Altria"}],
        "note": [
            "Dividends are put back into the shares on the day they are paid, for Altria from the daily close and dividend per share, for the S&P 500 from its total return index. Taxes and costs are left out.",
            "The chart ends in March 2007, the last month before Altria handed its shares in Kraft Foods to its own shareholders. The price series is not adjusted for that or for the spin-off of Philip Morris International in March 2008, so a longer total return would be wrong.",
        ],
        "source": "Daily prices and dividends via FinancialModelingPrep; S&P Dow Jones Indices",
    }
    facts["tr 1998-11 to 2007-03"] = rebased.iloc[-1].round(1).to_dict()
    low = months.loc["2000-02"]
    facts["tr from Feb 2000 to 2007-03"] = (months.iloc[-1] / low * 100).round(1).to_dict()
    years = (pd.Timestamp("2007-03-30") - pd.Timestamp("1998-11-30")).days / 365.25
    facts["annual tr 1998-11 to 2007-03"] = ((months.iloc[-1] / months.loc["1998-11"]) ** (1 / years) - 1).round(4).to_dict()
    dividends = mo.loc["1998-01-01":"1998-12-31", "dividend"].sum(), mo.loc["2006-01-01":"2006-12-31", "dividend"].sum()
    facts["dividend per share 1998, 2006"] = [round(float(v), 2) for v in dividends]
    facts["yield at low"] = round(float(mo.loc["2000-01-01":"2000-12-31", "dividend"].sum() / mo.loc["2000-03-09", "close"]), 3)

    # 3. operating margin and revenue, 1985 to 2025
    toolkit = Toolkit(["MO"], api_key=key, start_date="1985-01-01", end_date=END, **COMMON)
    income = toolkit.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    table = pd.DataFrame({
        "margin": income["Operating Income"] / income["Revenue"],
        "revenue": income["Revenue"] / 1e9,
    })
    # up to 2005 the whole group, from 2006 the restated figures without Kraft and Philip Morris International
    group, altria = table.index <= "2005", table.index >= "2006"
    for column in ["margin", "revenue"]:
        table[f"{column} group"] = table[column].where(group)
        table[f"{column} altria"] = table[column].where(altria)
    names = lambda column: {f"{column} group": "Whole group", f"{column} altria": "Without Kraft and PMI"}
    marks = [{"x": "1998", "label": "Settlement"}]
    out["mos-margin"] = {
        "type": "tabs",
        "title": "Operating margin and revenue of Philip Morris and Altria",
        "subtitle": "Operating income as a share of revenue, and revenue in billions of dollars, 1985 to 2025",
        "note": [
            "Revenue is net of excise taxes. Up to 2005 the figures are those of the whole group, with Kraft, Miller Brewing (sold in 2002) and the tobacco business outside the US. From 2006 they come from later annual reports in which Kraft and Philip Morris International, spun off in 2007 and 2008, are left out. The two parts can't be compared with each other.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("line", "Operating margin", table, names("margin"), "percent", 4, markers=marks), "label": "Operating margin"},
            {**chart("bar", "Revenue", table, names("revenue"), "billions", 2, stack=True, markers=marks), "label": "Revenue"},
        ],
    }
    facts["margin"] = table["margin"].round(3).loc[["1997", "1998", "2005", "2006", "2008", "2015", "2022", "2024", "2025"]].to_dict()
    facts["revenue"] = table["revenue"].round(1).loc[["1998", "2005", "2006", "2008", "2025"]].to_dict()

    # 4. Then and Now: McKesson after the opioid settlement of 21 July 2021
    mck = history("MCK", "^GSPC", "2021-01-01", END, key)
    then = mck.loc["2021-07-20":, ["close", "index"]]
    then = then / then.iloc[0] * 100
    out["mos-then-now"] = {
        **chart("line", "Share price of McKesson", then, {"close": "McKesson", "index": "S&P 500"}, "number", 1),
        "subtitle": "Daily closing price, 20 July 2021 = 100, to 31 December 2025",
        "markers": [{"x": "2021-07-21", "label": "Settlement announced"}, {"x": "2022-02-25", "label": "Settlement final"}],
        "note": [
            "Prices leave out dividends. McKesson's fiscal year ends on 31 March.",
            "The settlement of 21 July 2021 was with McKesson, Cardinal Health, AmerisourceBergen (since renamed Cencora) and Johnson & Johnson. Enough states and local governments had signed on by 25 February 2022 for it to go ahead.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
    }
    facts["mck 2025-12-31"] = then.iloc[-1].round(1).to_dict()
    facts["mck 2022-02-25"] = then.loc["2022-02-25"].round(1).to_dict()
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")))
    print(json.dumps(facts, indent=1))

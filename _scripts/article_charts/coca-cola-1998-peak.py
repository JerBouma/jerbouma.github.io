"""The charts of /articles/coca-cola-1998-peak.

Writes assets/data/article-charts/coca-cola-1998-peak.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/coca-cola-1998-peak.py

Daily prices come from Yahoo Finance through the Toolkit: FinancialModelingPrep's KO history
repeats the same close for weeks at a time in the 1990s. Statements come from
FinancialModelingPrep. Coca-Cola's share counts before 1990 are inconsistent there (1989 sits far
below 1988 and 1990), so earnings per share start in 1990.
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

SLUG = "coca-cola-1998-peak"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"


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


def prices(ticker, key, start, benchmark) -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=END, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance")
    history = toolkit.get_historical_data()
    frame = pd.concat({"close": history["Close"][ticker], "adj": history["Adj Close"][ticker], "bench": history["Close"]["Benchmark"]}, axis=1).astype(float)
    frame.index = frame.index.astype(str)
    frame = frame.dropna().loc[:END]
    counts = frame.groupby(frame.index.str[:4]).size()
    assert (counts.iloc[1:-1] > 240).all(), f"missing days {counts[counts <= 240].to_dict()}"
    return frame


def statements(ticker, key, start) -> pd.DataFrame:
    toolkit = Toolkit([ticker], api_key=key, start_date=start, end_date=END, convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    return income


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Coca-Cola's share price against the S&P 500, 14 July 1998 = 100
    daily = prices("KO", key, "1990-01-02", "^GSPC")
    peak = daily.loc["1998-01-01":"1998-12-31", "close"].idxmax()
    rebased = daily[["close", "bench"]] / daily.loc[peak, ["close", "bench"]] * 100
    after = daily.loc[peak:]
    back = after.index[after["close"] > daily.loc[peak, "close"]][0]
    back_with_dividends = after.index[after["adj"] > daily.loc[peak, "adj"]][0]
    names = {"close": "Coca-Cola", "bench": "S&P 500"}
    marks = [{"x": peak, "label": "Peak"}, {"x": back, "label": "Back at the peak"}]
    out["kop-price"] = {
        "type": "tabs",
        "title": "Share price of Coca-Cola and the S&P 500",
        "subtitle": "Daily closing price, 14 July 1998 = 100, log scale",
        "note": [
            "Both lines are prices without dividends. With its dividends reinvested, a Coca-Cola share was back above its value of 14 July 1998 in March 2011, three and a half years before the price alone.",
            "Prices are adjusted for later share splits, the last a two-for-one split in 2012, so the levels are lower than the prices quoted at the time: the record close of 14 July 1998 was about $88 a share then.",
        ],
        "source": "Daily prices via Yahoo Finance",
        "tabs": [
            {**chart("line", "January 1990 to December 2014", rebased.loc[:"2014-12-31"], names, "number", 1, markers=marks, log=True), "label": "1990 to 2014"},
            {**chart("line", "January 1990 to December 2025", rebased, names, "number", 1, markers=marks, log=True), "label": "1990 to 2025"},
        ],
    }
    facts["peak"] = {"day": peak, "close": daily.loc[peak, "close"]}
    facts["back at peak"] = back
    facts["back with dividends"] = back_with_dividends
    first = daily.index[0]
    facts["1990 to peak x"] = (daily.loc[peak, ["close", "bench"]] / daily.loc[first, ["close", "bench"]]).round(2).to_dict()
    low = daily.loc[peak:"2005-12-31", "close"].idxmin()
    facts["low"] = {"day": low, "fall %": round((daily.loc[low, "close"] / daily.loc[peak, "close"] - 1) * 100, 1), "sp500 %": round((daily.loc[low, "bench"] / daily.loc[peak, "bench"] - 1) * 100, 1)}
    facts["end 2012 vs peak %"] = ((daily.loc[:"2012-12-31"].iloc[-1][["close", "bench"]] / daily.loc[peak, ["close", "bench"]] - 1) * 100).round(1).to_dict()
    facts["end 2025 vs peak x"] = (daily.iloc[-1][["close", "adj", "bench"]] / daily.loc[peak, ["close", "adj", "bench"]]).round(2).to_dict()

    # 2. revenue and net income, 1990 to 2005
    income = statements("KO", key, "1990-01-01")
    money = pd.DataFrame({"revenue": income["Revenue"], "net": income["Net Income"]}).loc["1990":"2005"] / 1e9
    out["kop-profit"] = {
        "type": "tabs",
        "title": "Net income and revenue of Coca-Cola",
        "subtitle": "Billions of dollars per year, 1990 to 2005",
        "note": [
            "Net income of 1999 and 2000 is after large one-off charges: write-downs of investments in bottlers and other assets, and the cost of cutting about a fifth of the staff in 2000.",
            "Net income of 2002 is after a one-off charge for a change in how goodwill and other intangibles are accounted for. Revenue fell in 2001 partly because of a change in how Coca-Cola reported payments to its bottlers and customers, which it began to subtract from revenue.",
        ],
        "source": "Company filings via FinancialModelingPrep",
        "tabs": [
            {**chart("bar", "Net income, 1990 to 2005", money, {"net": "Net income"}, "number", 2, markers=[{"x": "1998", "label": "Peak year"}]), "label": "Net income"},
            {**chart("bar", "Revenue, 1990 to 2005", money, {"revenue": "Revenue"}, "number", 2, markers=[{"x": "1998", "label": "Peak year"}]), "label": "Revenue"},
        ],
    }
    facts["revenue bn"] = money["revenue"].round(1).to_dict()
    facts["net income bn"] = money["net"].round(2).to_dict()

    # 3. earnings per share against the share price, both 1997 = 100
    full = statements("KO", key, "1990-01-01")
    eps = (full["Net Income"] / full["Weighted Average Shares Diluted"]).loc["1990":"2025"]
    year_end = daily["close"].groupby(daily.index.str[:4]).last().loc["1990":"2025"]
    both = pd.DataFrame({"eps": eps / eps["1997"] * 100, "price": year_end / year_end["1997"] * 100})
    eps_marks = [{"x": "1998", "label": "Peak year"}]
    out["kop-eps"] = {
        "type": "tabs",
        "title": "Earnings per share and share price of Coca-Cola",
        "subtitle": "Diluted earnings per share and year-end share price, 1997 = 100, log scale",
        "note": [
            "Earnings per share are net income divided by the average number of diluted shares. One-off items move single years: charges in 1999 and 2000, a gain on buying its North American bottler in 2010 and a charge for the US tax reform in 2017.",
            "The price-to-earnings ratios in the text are the share price divided by the diluted earnings per share of the last full year: about 53 at the peak of 14 July 1998, 18 at the end of 2012 and 23 at the end of 2025.",
        ],
        "source": "Company filings via FinancialModelingPrep; daily prices via Yahoo Finance",
        "tabs": [
            {**chart("line", "1990 to 2012", both.loc[:"2012"], {"eps": "Earnings per share", "price": "Share price"}, "number", 1, markers=eps_marks, log=True), "label": "1990 to 2012"},
            {**chart("line", "1990 to 2025", both, {"eps": "Earnings per share", "price": "Share price"}, "number", 1, markers=eps_marks, log=True), "label": "1990 to 2025"},
        ],
    }
    facts["eps"] = eps.round(3).to_dict()
    facts["eps 1997=100"] = both["eps"].round(0).to_dict()
    facts["price 1997=100"] = both["price"].round(0).to_dict()
    facts["pe peak"] = round(daily.loc[peak, "close"] / eps["1997"], 1)
    facts["pe end 1990"] = round(year_end["1990"] / eps["1990"], 1)
    facts["pe end 1997"] = round(year_end["1997"] / eps["1997"], 1)
    facts["pe end 2012"] = round(year_end["2012"] / eps["2012"], 1)
    facts["pe end 2025"] = round(year_end["2025"] / eps["2025"], 1)
    facts["market value peak bn"] = round(daily.loc[peak, "close"] * full.loc["1998", "Weighted Average Shares Diluted"] / 1e9, 0)
    facts["market value end 2025 bn"] = round(year_end["2025"] * full.loc["2025", "Weighted Average Shares Diluted"] / 1e9, 0)

    # 4. Then and Now: Novo Nordisk against the OMX Copenhagen 25, 25 June 2024 = 100
    novo = prices("NOVO-B.CO", key, "2023-01-02", "^OMXC25")
    novo_peak = novo["close"].idxmax()
    novo_rebased = (novo[["close", "bench"]] / novo.loc[novo_peak, ["close", "bench"]] * 100)
    novo_income = statements("NOVO-B.CO", key, "2019-01-01")
    novo_eps = pd.DataFrame({"eps": (novo_income["Net Income"] / novo_income["Weighted Average Shares Diluted"]).loc["2019":"2025"]})
    novo_marks = [{"x": novo_peak, "label": "Peak"}, {"x": "2024-12-20", "label": "CagriSema results"}, {"x": "2025-07-29", "label": "Outlook cut"}]
    out["kop-then-now"] = {
        "type": "tabs",
        "title": "Share price and earnings per share of Novo Nordisk",
        "subtitle": "Daily closing price of the B share and the OMX Copenhagen 25, 25 June 2024 = 100, January 2023 to December 2025; diluted earnings per share in Danish kroner, 2019 to 2025",
        "note": [
            "The price-to-earnings ratios in the text are the share price divided by the diluted earnings per share of the last full year: about 55 at the peak of 25 June 2024 and 14 at the end of 2025.",
        ],
        "source": "Company filings via FinancialModelingPrep; daily prices via Yahoo Finance",
        "tabs": [
            {**chart("line", "January 2023 to December 2025", novo_rebased, {"close": "Novo Nordisk", "bench": "OMX Copenhagen 25"}, "number", 1, markers=novo_marks), "label": "Share price"},
            {**chart("bar", "Earnings per share, 2019 to 2025", novo_eps, {"eps": "Earnings per share (DKK)"}, "number", 2), "label": "Earnings per share"},
        ],
    }
    facts["novo peak"] = {"day": novo_peak, "close": novo.loc[novo_peak, "close"]}
    facts["novo end vs peak %"] = ((novo.iloc[-1][["close", "bench"]] / novo.loc[novo_peak, ["close", "bench"]] - 1) * 100).round(1).to_dict()
    facts["novo end day"] = novo.index[-1]
    facts["novo eps"] = novo_eps["eps"].round(2).to_dict()
    facts["novo pe peak"] = round(novo.loc[novo_peak, "close"] / novo_eps.loc["2023", "eps"], 1)
    facts["novo pe end"] = round(novo["close"].iloc[-1] / novo_eps.loc["2025", "eps"], 1)
    for day in ["2024-12-19", "2024-12-20", "2025-07-28", "2025-07-29"]:
        facts[f"novo close {day}"] = novo.loc[day, "close"]
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))

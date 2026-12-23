"""The charts of /articles/mastercard-ipo-2006.

Writes assets/data/article-charts/mastercard-ipo-2006.json and nothing else. Prices and statements
come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/mastercard-ipo-2006.py

Mastercard (MA) and its listing of 25 May 2006 at $39 a share. Charts: the share price against the
S&P 500, revenue for 2002 to 2016 and to 2025, the operating margin reported and without the
litigation settlements and the 2006 gift of shares to the MasterCard Foundation. Adyen (ADYEN.AS),
listed on Euronext Amsterdam on 13 June 2018, is the Then and Now.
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

SLUG = "mastercard-ipo-2006"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICE_SOURCE = "Daily prices via Yahoo Finance"

# One-off charges in Mastercard's operating expenses, millions of US dollars, from its annual
# reports on Form 10-K and the listing prospectus: the line "Litigation settlements" (2003 to 2005:
# "U.S. merchant lawsuit and other legal settlements"; 2011: "Provision for litigation settlement")
# and, in 2006, $415 million of charitable contributions to the MasterCard Foundation, $395 million
# of it the shares given at the listing. 2003: the US merchants' case led by Wal-Mart; 2008: the
# American Express and Discover settlements; 2011: the interchange class action. 2014: none.
CHARGES = {"2003": 763, "2004": 22, "2005": 75, "2006": 25 + 415, "2007": 3, "2008": 2483, "2009": 7, "2010": 5, "2011": 770, "2012": 20, "2013": 95, "2015": 61, "2016": 117}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def closes(tickers, key, start, end, benchmark):
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=end, benchmark_ticker=benchmark, convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    close = toolkit.get_historical_data()["Close"].astype(float)
    close.index = pd.to_datetime(close.index.astype(str))
    return close


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Share price against the S&P 500, 25 May 2006 = 100
    close = closes(["MA"], key, "2006-05-01", "2025-12-31", "^GSPC")
    close = close.loc["2006-05-25":].rename(columns={"MA": "Mastercard", "Benchmark": "S&P 500"})
    names = ["Mastercard", "S&P 500"]
    daily = close.copy()
    daily.index = daily.index.strftime("%Y-%m-%d")
    moves = daily.pct_change() * 100
    ma = daily["Mastercard"]
    facts["first close MA (split-adjusted, x10 for actual)"] = round(float(ma.iloc[0]), 3)
    facts["first day vs $39 %"] = round(float(ma.iloc[0] * 10 / 39 * 100 - 100), 1)
    rebased = daily / daily.iloc[0] * 100
    facts["rebased"] = {d: rebased.loc[:d].iloc[-1].round(1).to_dict() for d in ["2006-12-29", "2007-12-31", "2008-06-02", "2008-12-31", "2009-03-09", "2012-12-31", "2016-12-30", "2025-12-31"]}
    facts["MA close actual $"] = {d: round(float(ma.loc[:d].iloc[-1] * (10 if d < "2014-01-22" else 1)), 2) for d in ["2006-12-29", "2007-12-31", "2016-12-30", "2025-12-31"]}
    facts["MA 2008 high"] = [ma.loc["2008-01-01":"2008-12-31"].idxmax(), round(float(rebased["Mastercard"].loc["2008-01-01":"2008-12-31"].max()), 1)]
    facts["MA 2008-2009 low"] = [ma.loc["2008-06-01":"2009-12-31"].idxmin(), round(float(rebased["Mastercard"].loc["2008-06-01":"2009-12-31"].min()), 1)]
    facts["MA fall from 2008 high to low %"] = round(float(ma.loc["2008-06-01":"2009-12-31"].min() / ma.loc["2008-01-01":"2008-12-31"].max() * 100 - 100), 1)
    facts["S&P fall 2007-10 to 2009-03 %"] = round(float(daily["S&P 500"].loc["2009-03-09"] / daily["S&P 500"].loc["2007-10-09"] * 100 - 100), 1)
    facts["day moves %"] = {d: moves.loc[d].round(1).to_dict() for d in ["2006-11-01", "2007-10-31", "2008-06-25", "2008-10-15", "2008-11-04", "2010-12-16"] if d in moves.index}
    yearly_ret = daily.groupby(daily.index.str[:4]).last()
    facts["year-end rebased"] = (yearly_ret / daily.iloc[0] * 100).round(0).to_dict()
    short = rebased.loc[:"2016-12-31"]
    monthly = close.groupby(close.index.to_period("M")).last()
    monthly.index = monthly.index.strftime("%Y-%m")
    mrebased = monthly / close.iloc[0] * 100
    out["mci-price"] = {
        "type": "tabs",
        "title": "Share price of Mastercard against the S&P 500",
        "subtitle": "Closing prices, 25 May 2006 = 100, log scale",
        "note": [
            f"Both lines are set to 100 on 25 May 2006, Mastercard's first day of trading, when it closed at ${ma.iloc[0] * 10:.2f} against an offering price of $39. The first tab shows daily closes to 30 December 2016, the second month-end closes to 31 December 2025. Dividends are left out.",
            "Mastercard's prices are adjusted for its ten-for-one share split of January 2014. The axis is logarithmic, so equal distances are equal percentage changes.",
        ],
        "source": PRICE_SOURCE,
        "tabs": [
            {"type": "line", "label": "2006 to 2016", "x": list(short.index), "series": [
                {"name": n, "data": values(short[n], 1)} for n in names
            ], "format": "number", "log": True, "markers": [{"x": "2008-09-15", "label": "Lehman"}]},
            {"type": "line", "label": "2006 to 2025", "x": list(mrebased.index), "series": [
                {"name": n, "data": values(mrebased[n], 1)} for n in names
            ], "format": "number", "log": True, "markers": [{"x": "2008-09", "label": "Lehman"}]},
        ],
    }
    facts["month-end rebased 2025-12"] = mrebased.loc["2025-12"].round(1).to_dict()

    # 2. Revenue, 2002 to 2016 and to 2025
    yearly = Toolkit(["MA"], api_key=key, start_date="2002-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    income = yearly.get_income_statement().astype(float)
    income.columns = [str(c) for c in income.columns]
    years = [str(y) for y in range(2002, 2026)]
    revenue = income.loc["Revenue", years] / 1e9
    operating = income.loc["Operating Income", years] / 1e9
    net = income.loc["Net Income", years] / 1e9
    shares = income.loc["Weighted Average Shares Diluted", years] / 1e6
    facts["revenue bn"] = revenue.round(2).to_dict()
    facts["revenue growth %"] = (revenue.pct_change() * 100).round(1).to_dict()
    facts["net income bn"] = net.round(2).to_dict()
    facts["diluted shares m (split-adjusted)"] = shares.round(0).to_dict()
    facts["revenue CAGR 2006-2016 %"] = round(float(((revenue["2016"] / revenue["2006"]) ** 0.1 - 1) * 100), 1)
    first = years[:15]
    out["mci-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Mastercard per year",
        "subtitle": "Net revenue, billions of US dollars",
        "note": [
            "Net revenue is what Mastercard earns from the fees banks pay it, after the rebates and incentives it pays to banks and merchants. The figures start in 2002, the year MasterCard International merged with Europay International, a few years before the listing.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "2002 to 2016", "x": first, "series": [{"name": "Revenue", "data": values(revenue[first], 2)}], "format": "number", "markers": [{"x": "2006", "label": "Listing"}, {"x": "2009", "label": "Recession"}]},
            {"type": "bar", "label": "2002 to 2025", "x": years, "series": [{"name": "Revenue", "data": values(revenue, 2)}], "format": "number", "markers": [{"x": "2006", "label": "Listing"}, {"x": "2020", "label": "Pandemic"}]},
        ],
    }

    # 3. Operating margin reported and without the one-off charges, 2002 to 2016 and to 2025
    margin = operating / revenue * 100
    without = pd.Series({y: (operating[y] * 1e3 + CHARGES.get(y, 0)) / (revenue[y] * 1e3) * 100 for y in first})
    facts["operating margin reported %"] = margin.round(1).to_dict()
    facts["operating margin without charges %"] = without.round(1).to_dict()
    out["mci-margin"] = {
        "type": "tabs",
        "title": "Operating margin of Mastercard per year",
        "subtitle": "Operating income as a percentage of revenue",
        "note": [
            "Without one-off charges adds back the litigation settlements in Mastercard's annual reports and, in 2006, the gift of shares and cash to the MasterCard Foundation at the listing ($415 million). The large ones are $763 million in 2003 for the US merchants' case led by Wal-Mart, $2.48 billion in 2008 for the settlements with American Express and Discover, and $770 million in 2011 for the merchants' interchange class action.",
            "The long tab is the margin as reported. In the later years Mastercard still booked litigation provisions, about $0.5 billion in 2025, which are left in.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "2002 to 2016", "x": first, "series": [
                {"name": "Reported", "data": values(margin[first] / 100, 4)},
                {"name": "Without one-off charges", "data": values(without / 100, 4)},
            ], "format": "percent", "markers": [{"x": "2006", "label": "Listing"}, {"x": "2008", "label": "Amex and Discover"}]},
            {"type": "line", "label": "2002 to 2025", "x": years, "series": [
                {"name": "Reported", "data": values(margin / 100, 4)},
            ], "format": "percent", "markers": [{"x": "2006", "label": "Listing"}, {"x": "2008", "label": "Amex and Discover"}]},
        ],
    }

    # 4. Then and Now: Adyen after its listing, 13 June 2018 = 100, against the AEX
    aclose = closes(["ADYEN.AS"], key, "2018-06-01", "2025-12-31", "^AEX")
    aclose = aclose.loc["2018-06-13":].rename(columns={"ADYEN.AS": "Adyen", "Benchmark": "AEX"})
    adaily = aclose.copy()
    adaily.index = adaily.index.strftime("%Y-%m-%d")
    amoves = adaily.pct_change() * 100
    areb = adaily / adaily.iloc[0] * 100
    facts["ADYEN first close EUR"] = round(float(adaily["Adyen"].iloc[0]), 2)
    facts["ADYEN first day vs EUR 240 %"] = round(float(adaily["Adyen"].iloc[0] / 240 * 100 - 100), 1)
    facts["ADYEN record"] = [adaily["Adyen"].idxmax(), round(float(adaily["Adyen"].max()), 1)]
    facts["ADYEN 2023-08-17 move %"] = round(float(amoves.loc["2023-08-17", "Adyen"]), 1)
    facts["ADYEN fall record to 2023-08-17 %"] = round(float(adaily.loc["2023-08-17", "Adyen"] / adaily["Adyen"].max() * 100 - 100), 1)
    facts["ADYEN 2025-12-31 EUR"] = round(float(adaily["Adyen"].iloc[-1]), 1)
    facts["ADYEN 2025-12-31 vs EUR 240 x"] = round(float(adaily["Adyen"].iloc[-1] / 240), 2)
    facts["ADYEN rebased"] = {d: areb.loc[:d].iloc[-1].round(1).to_dict() for d in ["2021-08-24", "2023-08-16", "2023-08-17", "2023-12-29", "2025-12-31"]}
    out["mci-then-now"] = {
        "type": "line",
        "title": "Share price of Adyen against the AEX",
        "subtitle": "Daily closes, 13 June 2018 = 100, to 31 December 2025",
        "note": [
            f"Both lines are set to 100 on 13 June 2018, Adyen's first day of trading on Euronext Amsterdam, when it closed at €{adaily['Adyen'].iloc[0]:.0f} against an offering price of €240. The AEX is the index of the largest companies listed in Amsterdam. Dividends are left out; Adyen paid none.",
        ],
        "source": PRICE_SOURCE,
        "x": list(areb.index),
        "series": [{"name": n, "data": values(areb[n], 1)} for n in ["Adyen", "AEX"]],
        "format": "number",
        "markers": [{"x": "2023-08-17", "label": "Half-year results"}],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

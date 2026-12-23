"""The charts of /articles/visa-ipo-2008.

Writes assets/data/article-charts/visa-ipo-2008.json and nothing else. Prices and statements come
through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/visa-ipo-2008.py

Visa (V) and its listing of 19 March 2008 at $44 a share, in the week of the Bear Stearns rescue.
Charts: the share price against the S&P 500 and the KBW Bank Index, revenue for fiscal 2008 to 2012
and to 2025, operating margin reported and without the litigation provisions. Mobileye (MBLY),
listed by Intel on 26 October 2022, is the Then and Now.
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

SLUG = "visa-ipo-2008"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICE_SOURCE = "Daily prices via Yahoo Finance"

# Litigation provisions in Visa's operating expenses, millions of US dollars, from its annual
# reports on Form 10-K (fiscal years to 30 September). Fiscal 2008: the Discover settlement and
# other cases; 2012: the interchange class action; 2016: the Visa Europe Framework Agreement loss;
# 2025: accruals for cases outside the retrospective responsibility plan.
PROVISIONS = {"2008": 1470, "2009": 2, "2010": -45, "2011": 7, "2012": 4100}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) + 0.0 for v in series]


def closes(tickers, key, start, end):
    toolkit = Toolkit(tickers, api_key=key, start_date=start, end_date=end, benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance", progress_bar=False)
    close = toolkit.get_historical_data()["Close"].astype(float)
    close.index = pd.to_datetime(close.index.astype(str))
    return close


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. Share price against the S&P 500 and the KBW Bank Index, 19 March 2008 = 100
    close = closes(["V", "^BKX"], key, "2008-03-01", "2025-12-31")
    close = close.loc["2008-03-19":].rename(columns={"V": "Visa", "Benchmark": "S&P 500", "^BKX": "KBW Bank Index"})
    names = ["Visa", "S&P 500", "KBW Bank Index"]
    daily = close.copy()
    daily.index = daily.index.strftime("%Y-%m-%d")
    moves = daily.pct_change() * 100
    facts["first close V (split-adjusted, x4 for actual)"] = round(float(daily.loc["2008-03-19", "Visa"]), 3)
    facts["first day vs $44 %"] = round(float(daily.loc["2008-03-19", "Visa"] * 4 / 44 * 100 - 100), 1)
    visa = daily["Visa"]
    facts["closes below $44 (11.00 adj)"] = list(visa[visa < 11].index)
    facts["V low 2008-2009"] = [visa.loc[:"2009-12-31"].idxmin(), round(float(visa.loc[:"2009-12-31"].min() * 4), 2)]
    facts["day moves %"] = {d: moves.loc[d].round(1).to_dict() for d in ["2008-09-15", "2008-10-15", "2010-05-14", "2010-12-16", "2011-06-29"]}
    rebased = daily / daily.loc["2008-03-19"] * 100
    facts["rebased"] = {d: rebased.loc[d].round(1).to_dict() for d in ["2008-09-12", "2008-12-31", "2009-03-09", "2009-12-31", "2010-12-31", "2012-12-31", "2025-12-31"]}
    facts["V close 2008-12-31 actual $"] = round(float(visa.loc["2008-12-31"] * 4), 2)
    facts["V close 2025-12-31 $"] = round(float(visa.loc["2025-12-31"]), 2)
    short = rebased.loc[:"2012-12-31"]
    monthly = close.groupby(close.index.to_period("M")).last()
    monthly.index = monthly.index.strftime("%Y-%m")
    mrebased = monthly / close.loc["2008-03-19"] * 100
    out["vip-price"] = {
        "type": "tabs",
        "title": "Share price of Visa against the S&P 500 and the KBW Bank Index",
        "subtitle": "Closing prices, 19 March 2008 = 100",
        "note": [
            "All lines are set to 100 on 19 March 2008, Visa's first day of trading, when it closed at $56.50 against an offering price of $44. The first tab shows daily closes to 31 December 2012, the second month-end closes to 31 December 2025. Dividends are left out.",
            "The KBW Bank Index follows 24 large US banks. Visa's prices are adjusted for its four-for-one share split of March 2015.",
        ],
        "source": PRICE_SOURCE,
        "tabs": [
            {"type": "line", "label": "2008 to 2012", "x": list(short.index), "series": [
                {"name": n, "data": values(short[n], 1)} for n in names
            ], "format": "number", "markers": [{"x": "2008-09-15", "label": "Lehman"}, {"x": "2010-12-16", "label": "Debit fee proposal"}, {"x": "2011-06-29", "label": "Final rule"}]},
            {"type": "line", "label": "2008 to 2025", "x": list(mrebased.index), "series": [
                {"name": n, "data": values(mrebased[n], 1)} for n in names
            ], "format": "number", "log": True, "markers": [{"x": "2008-09", "label": "Lehman"}]},
        ],
    }
    facts["month-end rebased 2025-12"] = mrebased.loc["2025-12"].round(1).to_dict()

    # 2. Revenue, fiscal years to 30 September, 2008 to 2012 and to 2025
    yearly = Toolkit(["V"], api_key=key, start_date="2007-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    income = yearly.get_income_statement().astype(float)
    income.columns = [str(c) for c in income.columns]
    years = [str(y) for y in range(2008, 2026)]
    revenue = income.loc["Revenue", years] / 1e9
    operating = income.loc["Operating Income", years] / 1e9
    net = income.loc["Net Income", years] / 1e9
    facts["revenue bn"] = revenue.round(2).to_dict()
    facts["revenue growth %"] = (revenue.pct_change() * 100).round(1).to_dict()
    facts["net income bn"] = net.round(2).to_dict()
    first = years[:5]
    out["vip-revenue"] = {
        "type": "tabs",
        "title": "Revenue of Visa per fiscal year",
        "subtitle": "Billions of US dollars, years to 30 September",
        "note": [
            "Revenue is Visa's net operating revenue, after the incentives it pays to banks and merchants. The years start in fiscal 2008, the first after Visa U.S.A., Visa International and Visa Canada were brought together in October 2007; earlier figures cover only part of the business.",
            "Visa Europe is included from 21 June 2016, when Visa bought it.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "2008 to 2012", "x": first, "series": [{"name": "Revenue", "data": values(revenue[first], 2)}], "format": "number", "markers": [{"x": "2009", "label": "Recession"}]},
            {"type": "bar", "label": "2008 to 2025", "x": years, "series": [{"name": "Revenue", "data": values(revenue, 2)}], "format": "number", "markers": [{"x": "2009", "label": "Recession"}, {"x": "2016", "label": "Visa Europe"}]},
        ],
    }

    # 3. Operating margin reported and without the litigation provisions, fiscal 2008 to 2012
    margin = operating / revenue * 100
    without = pd.Series({y: (operating[y] * 1e3 + PROVISIONS[y]) / (revenue[y] * 1e3) * 100 for y in first})
    facts["operating margin reported %"] = margin.round(1).to_dict()
    facts["operating margin without provisions %"] = without.round(1).to_dict()
    facts["2025 without the $2,533m provision %"] = round(float((operating["2025"] * 1e3 + 2533) / (revenue["2025"] * 1e3) * 100), 1)
    facts["2016 without the $1,877m Visa Europe loss %"] = round(float((operating["2016"] * 1e3 + 1877) / (revenue["2016"] * 1e3) * 100), 1)
    out["vip-margin"] = {
        "type": "tabs",
        "title": "Operating margin of Visa per fiscal year",
        "subtitle": "Operating income as a percentage of revenue, years to 30 September",
        "note": [
            "Without litigation provisions adds back the provisions in Visa's annual reports: $1.47 billion in fiscal 2008, mostly for the Discover settlement, and $4.1 billion in fiscal 2012 for the merchants' interchange class action. The amounts in 2009 to 2011 are small. These cases fall under the retrospective responsibility plan, which pays them from the escrow account funded by the listing, at the expense of the shares the former bank owners still held.",
            "The debit fee cap took effect on 1 October 2011, the first day of fiscal 2012. The long tab is the margin as reported. It also dips in fiscal 2016, when Visa booked a loss of $1.9 billion on buying Visa Europe, and in fiscal 2025, with a litigation provision of $2.5 billion for cases outside that plan.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "line", "label": "2008 to 2012", "x": first, "series": [
                {"name": "Reported", "data": values(margin[first] / 100, 4)},
                {"name": "Without litigation provisions", "data": values(without / 100, 4)},
            ], "format": "percent", "markers": [{"x": "2012", "label": "Merchants' case"}]},
            {"type": "line", "label": "2008 to 2025", "x": years, "series": [
                {"name": "Reported", "data": values(margin / 100, 4)},
            ], "format": "percent", "markers": [{"x": "2012", "label": "Merchants' case"}, {"x": "2016", "label": "Visa Europe"}]},
        ],
    }

    # 4. Then and Now: Mobileye after Intel listed it, 26 October 2022 = 100
    mclose = closes(["MBLY", "INTC"], key, "2022-10-01", "2025-12-31")
    mclose = mclose.loc["2022-10-26":].rename(columns={"MBLY": "Mobileye", "INTC": "Intel", "Benchmark": "S&P 500"})
    mdaily = mclose.copy()
    mdaily.index = mdaily.index.strftime("%Y-%m-%d")
    mmoves = mdaily.pct_change() * 100
    mreb = mdaily / mdaily.loc["2022-10-26"] * 100
    facts["MBLY first close"] = round(float(mdaily.loc["2022-10-26", "Mobileye"]), 2)
    facts["MBLY first day vs $21 %"] = round(float(mdaily.loc["2022-10-26", "Mobileye"] / 21 * 100 - 100), 1)
    facts["MBLY record"] = [mdaily["Mobileye"].idxmax(), round(float(mdaily["Mobileye"].max()), 2)]
    facts["MBLY 2024-01-04 move %"] = round(float(mmoves.loc["2024-01-04", "Mobileye"]), 1)
    facts["MBLY 2025-12-31 $"] = round(float(mdaily.loc["2025-12-31", "Mobileye"]), 2)
    facts["MBLY rebased"] = {d: mreb.loc[d].round(1).to_dict() for d in ["2023-02-15", "2024-01-03", "2024-01-04", "2025-12-31"]}
    myearly = Toolkit(["MBLY"], api_key=key, start_date="2020-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    mi = myearly.get_income_statement().astype(float)
    mi.columns = [str(c) for c in mi.columns]
    facts["MBLY revenue bn"] = (mi.loc["Revenue"] / 1e9).round(2).to_dict()
    facts["MBLY net income bn"] = (mi.loc["Net Income"] / 1e9).round(2).to_dict()
    out["vip-then-now"] = {
        "type": "line",
        "title": "Share price of Mobileye against the S&P 500 and Intel",
        "subtitle": "Daily closes, 26 October 2022 = 100, to 31 December 2025",
        "note": [
            "All lines are set to 100 on 26 October 2022, Mobileye's first day of trading, when it closed at $28.97 against an offering price of $21. Intel kept the class B shares and about 99% of the votes. Dividends are left out.",
        ],
        "source": PRICE_SOURCE,
        "x": list(mreb.index),
        "series": [{"name": n, "data": values(mreb[n], 1)} for n in ["Mobileye", "S&P 500", "Intel"]],
        "format": "number",
        "markers": [{"x": "2024-01-04", "label": "Customers' stock"}],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

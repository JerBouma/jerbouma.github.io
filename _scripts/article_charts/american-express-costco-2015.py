"""The charts of /articles/american-express-costco-2015.

Writes assets/data/article-charts/american-express-costco-2015.json and nothing else. Prices and
statements come through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/american-express-costco-2015.py

American Express (AXP) and the end of its Costco partnership in the United States (announced
12 February 2015, portfolio sold to Citi on 17 June 2016). Charts: the share price against the
S&P 500 and Costco, quarterly revenue and net income, yearly net income to 2025. Synchrony (SYF)
after Walmart moved its card to Capital One (26 July 2018) is the Then and Now.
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

SLUG = "american-express-costco-2015"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"
PRICE_SOURCE = "Daily prices via Yahoo Finance"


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

    # 1. Share price against the S&P 500 and Costco, monthly averages, January 2015 = 100
    close = closes(["AXP", "COST"], key, "2014-01-01", "2025-12-31")
    daily = close.copy()
    daily.index = daily.index.strftime("%Y-%m-%d")
    moves = daily.pct_change() * 100
    facts["day moves %"] = {d: moves.loc[d].round(2).to_dict() for d in ["2015-02-12", "2015-02-13", "2015-02-19", "2015-02-20", "2015-03-02", "2015-04-30", "2015-07-23", "2015-10-22", "2016-01-22", "2016-02-29", "2016-06-17", "2016-06-20"]}
    facts["close"] = {d: daily.loc[d].round(2).to_dict() for d in ["2015-02-11", "2015-02-12", "2015-02-13", "2016-02-11", "2016-06-17", "2017-12-29", "2025-12-31"]}
    axp = daily["AXP"]
    facts["AXP high 2014-2015"] = [axp.loc["2014":"2015"].idxmax(), round(float(axp.loc["2014":"2015"].max()), 2)]
    facts["AXP low 2015-2016"] = [axp.loc["2015-02-12":"2016-12-31"].idxmin(), round(float(axp.loc["2015-02-12":"2016-12-31"].min()), 2)]
    facts["AXP from 11 Feb 2015 to low %"] = round(float(axp.loc["2015-02-12":"2016-12-31"].min() / axp.loc["2015-02-11"] * 100 - 100), 1)
    facts["S&P from 11 Feb 2015 to 11 Feb 2016 %"] = round(float(daily.loc["2016-02-11", "Benchmark"] / daily.loc["2015-02-11", "Benchmark"] * 100 - 100), 1)
    back = axp.loc["2016-02-12":]
    facts["AXP first close above 11 Feb 2015"] = back[back > axp.loc["2015-02-11"]].index[0]

    monthly = close.resample("MS").mean()
    monthly.index = monthly.index.strftime("%Y-%m")
    monthly = monthly.rename(columns={"AXP": "American Express", "COST": "Costco", "Benchmark": "S&P 500"})
    rebased = monthly / monthly.loc["2015-01"] * 100
    names = ["American Express", "S&P 500", "Costco"]
    short = rebased.loc[:"2017-12"]
    markers = [{"x": "2015-02", "label": "Costco to leave"}, {"x": "2016-06", "label": "Cards move to Citi"}]
    out["axc-price"] = {
        "type": "tabs",
        "title": "Share price of American Express against the S&P 500 and Costco",
        "subtitle": "Monthly averages, January 2015 = 100",
        "note": [
            "The lines are the average of the daily closes in each month, set to 100 in January 2015, the last full month before American Express said the Costco agreements would end. Dividends are left out.",
        ],
        "source": PRICE_SOURCE,
        "tabs": [
            {"type": "line", "label": "2014 to 2017", "x": list(short.index), "series": [
                {"name": n, "data": values(short[n], 1)} for n in names
            ], "format": "number", "markers": markers},
            {"type": "line", "label": "2014 to 2025", "x": list(rebased.index), "series": [
                {"name": n, "data": values(rebased[n], 1)} for n in names
            ], "format": "number", "markers": markers + [{"x": "2020-03", "label": "Pandemic"}]},
        ],
    }
    facts["rebased monthly"] = {m: rebased.loc[m].round(1).to_dict() for m in ["2015-02", "2015-12", "2016-01", "2016-02", "2016-06", "2016-12", "2017-12", "2025-12"]}

    # 2. Quarterly revenue net of interest expense and net income, 2013 to 2016
    quarterly = Toolkit(["AXP"], api_key=key, start_date="2013-01-01", end_date="2016-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    qincome = quarterly.get_income_statement().astype(float)
    qincome.columns = [str(c) for c in qincome.columns]
    quarters = [c for c in qincome.columns if "2013Q1" <= c <= "2016Q4"]
    qrevenue = (qincome.loc["Revenue", quarters] - qincome.loc["Interest Expense", quarters]) / 1e9
    # the gains on selling the JetBlue (first quarter of 2016) and Costco (second quarter) card
    # loans are counted in revenue here; American Express booked them as lower expenses
    qrevenue["2016Q1"] -= 0.127
    qrevenue["2016Q2"] -= 1.091
    qnet = qincome.loc["Net Income", quarters] / 1e9
    out["axc-quarters"] = {
        "type": "bar",
        "title": "Revenue and net income of American Express per quarter",
        "subtitle": "Billions of US dollars, revenue net of interest expense, 2013 to 2016",
        "note": [
            "Revenue is total revenue less interest expense. The gains on selling the JetBlue card loans ($127 million, first quarter of 2016) and the Costco card loans ($1.091 billion, second quarter) are taken out, as American Express booked them as lower expenses. The last quarter of 2014 leaves out the $719 million gain on its stake in Concur, which American Express counted in revenue.",
            "Net income is the income attributable to common shareholders, after preferred dividends, and includes both gains: about $677 million after tax for Costco.",
        ],
        "source": SOURCE,
        "x": [q[:4] + " Q" + q[-1] for q in quarters],
        "series": [
            {"name": "Revenue", "data": values(qrevenue, 2)},
            {"name": "Net income", "data": values(qnet, 2)},
        ],
        "format": "number",
        "markers": [{"x": "2015 Q1", "label": "Costco to leave"}, {"x": "2016 Q2", "label": "Cards move to Citi"}],
    }
    facts["quarterly revenue net bn"] = qrevenue.round(2).to_dict()
    facts["quarterly net income bn"] = qnet.round(2).to_dict()
    for y in ["2014", "2015", "2016"]:
        facts[f"sum {y}"] = {"revenue": round(float(qrevenue[[q for q in quarters if q.startswith(y)]].sum()), 2), "net": round(float(qnet[[q for q in quarters if q.startswith(y)]].sum()), 2)}

    facts["H2 revenue"] = {"2015": round(float(qrevenue[["2015Q3", "2015Q4"]].sum()), 2), "2016": round(float(qrevenue[["2016Q3", "2016Q4"]].sum()), 2)}
    facts["H2 net"] = {"2015": round(float(qnet[["2015Q3", "2015Q4"]].sum()), 2), "2016": round(float(qnet[["2016Q3", "2016Q4"]].sum()), 2)}

    # 3. Yearly net income and diluted shares, 2010 to 2025
    yearly = Toolkit(["AXP"], api_key=key, start_date="2009-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep", progress_bar=False)
    income = yearly.get_income_statement().astype(float)
    income.columns = [str(c) for c in income.columns]
    years = [str(y) for y in range(2010, 2026)]
    net = income.loc["Net Income", years] / 1e9
    shares = income.loc["Weighted Average Shares Diluted", years] / 1e6
    revenue_net = (income.loc["Revenue", years] - income.loc["Interest Expense", years]) / 1e9
    out["axc-years"] = {
        "type": "bar",
        "title": "Net income of American Express per year",
        "subtitle": "Billions of US dollars, years to 31 December, 2010 to 2025",
        "note": [
            "Net income is the income attributable to common shareholders, after preferred dividends. Net income for 2016 includes the gain on the sale of the Costco and JetBlue card loans; net income for 2017 is lowered by the tax reform of December 2017, and net income for 2020 by the provisions for bad loans in the pandemic.",
        ],
        "source": SOURCE,
        "x": years,
        "series": [{"name": "Net income", "data": values(net, 2)}],
        "format": "number",
        "markers": [{"x": "2016", "label": "Costco leaves"}, {"x": "2020", "label": "Pandemic"}],
    }
    facts["net income bn"] = net.round(2).to_dict()
    facts["diluted shares m"] = shares.round(0).to_dict()
    facts["eps"] = (net * 1e3 / shares).round(2).to_dict()
    facts["revenue net bn (yearly, FMP)"] = revenue_net.round(2).to_dict()

    # 4. Then and Now: Synchrony after Walmart chose Capital One, 25 July 2018 = 100
    sclose = closes(["SYF", "COF"], key, "2018-06-01", "2019-12-31")
    sdaily = sclose.copy()
    sdaily.index = sdaily.index.strftime("%Y-%m-%d")
    smoves = sdaily.pct_change() * 100
    facts["SYF day moves %"] = {d: smoves.loc[d].round(2).to_dict() for d in ["2018-07-26", "2018-07-27", "2019-01-23"]}
    window = sdaily.loc["2018-07-25":"2019-12-31"].rename(columns={"SYF": "Synchrony", "COF": "Capital One", "Benchmark": "S&P 500"})
    srebased = window / window.loc["2018-07-25"] * 100
    facts["SYF rebased"] = {d: srebased.loc[d].round(1).to_dict() for d in ["2018-07-26", "2018-12-24", "2019-10-11", "2019-12-31"]}
    facts["SYF low"] = [srebased["Synchrony"].idxmin(), round(float(srebased["Synchrony"].min()), 1)]
    out["axc-then-now"] = {
        "type": "line",
        "title": "Share price of Synchrony against the S&P 500 and Capital One",
        "subtitle": "Daily closes, 25 July 2018 = 100, to 31 December 2019",
        "note": [
            "All lines are set to 100 on 25 July 2018, the day before Walmart said Capital One would take over its card programme. Synchrony's agreement with Walmart ran to 31 July 2019, and the sale of the Walmart card loans to Capital One was completed on 11 October 2019. Dividends are left out.",
        ],
        "source": PRICE_SOURCE,
        "x": list(srebased.index),
        "series": [{"name": n, "data": values(srebased[n], 1)} for n in ["Synchrony", "S&P 500", "Capital One"]],
        "format": "number",
        "markers": [{"x": "2018-07-26", "label": "Walmart"}, {"x": "2019-10-11", "label": "Loans sold"}],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))

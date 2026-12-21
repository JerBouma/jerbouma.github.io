"""The charts of /articles/southwest-fuel-hedging.

Writes assets/data/article-charts/southwest-fuel-hedging.json and nothing else. Statements come
through the Finance Toolkit and need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY); the oil price is the World Bank's monthly WTI price.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/southwest-fuel-hedging.py

Southwest Airlines (LUV) in US dollars, Cathay Pacific (0293.HK) in Hong Kong dollars, both as
FinancialModelingPrep reports them. Cathay Pacific is the Then and Now.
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

SLUG = "southwest-fuel-hedging"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Company filings via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def toolkit(tickers, key, start, end, **kwargs):
    return Toolkit(tickers, api_key=key, start_date=start, end_date=end, convert_currency=False, progress_bar=False, enforce_source="FinancialModelingPrep", **kwargs)


def row(frame, name):
    """One line of a single company's statement, with its periods as strings."""
    r = frame.loc[name].astype(float)
    r.index = r.index.astype(str)
    return r


def charts() -> tuple[dict, dict]:
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    out, facts = {}, {}

    # 1. WTI, monthly average, 2000 to 2009
    economics = Economics(start_date="1999-01-01", end_date="2025-12-31")
    wti = economics.get_commodity_prices(commodity="Crude oil WTI")["Crude oil WTI"].astype(float)
    wti.index = wti.index.astype(str)
    months = [m for m in wti.index if "2000-01" <= m <= "2009-12"]
    out["swh-oil"] = {
        "type": "line",
        "title": "Price of a barrel of WTI crude oil",
        "subtitle": "US dollars per barrel, monthly average, 2000 to 2009",
        "note": [
            "West Texas Intermediate, the US benchmark crude, as the monthly average of daily prices, so the highest daily prices of July 2008 were above the peak shown. Southwest stated the prices of its hedges in crude oil per barrel, which is why the chart shows crude and not jet fuel.",
        ],
        "source": "World Bank, Commodity Price Data (The Pink Sheet)",
        "x": months,
        "series": [{"name": "WTI", "data": values(wti.loc[months], 1)}],
        "format": "number",
        "area": True,
        "markers": [{"x": "2008-06", "label": "Peak"}, {"x": "2008-12", "label": "Low"}],
    }
    annual = wti.groupby(wti.index.str[:4]).mean()
    facts["wti yearly"] = annual.loc["1999":"2010"].round(1).to_dict()
    facts["wti peak month"] = [wti.loc["2000-01":"2010-12"].idxmax(), round(float(wti.loc["2000-01":"2010-12"].max()), 1)]
    facts["wti 2008-12"] = round(float(wti.loc["2008-12"]), 1)
    facts["wti 2025"] = round(float(annual.loc["2025"]), 1)
    facts["wti 2025-12"] = round(float(wti.loc["2025-12"]), 1)

    # 2. Southwest net income, yearly, 2000 to 2009 and 2000 to 2025
    y = toolkit(["LUV"], key, "2000-01-01", "2025-12-31")
    inc = y.get_income_statement()
    net = row(inc, "Net Income")
    revenue = row(inc, "Revenue")
    short = [str(i) for i in range(2000, 2010)]
    long = [str(i) for i in range(2000, 2026)]
    out["swh-net-income"] = {
        "type": "tabs",
        "title": "Net income of Southwest Airlines",
        "subtitle": "Billions of US dollars, calendar years, 2000 to 2009 and 2000 to 2025",
        "note": [
            "Net income as FinancialModelingPrep reports it. Southwest booked most of its hedge gains as a lower fuel and oil expense: $892 million in 2005, $634 million in 2006 and $686 million in 2007, before tax. Changes in the value of contracts for later years that did not count as hedges for accounting went to other gains and losses, below operating income.",
        ],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "2000 to 2009", "x": short, "series": [
                {"name": "Net income", "data": values(net.loc[short] / 1e9, 3)},
            ], "format": "number", "markers": [{"x": "2008", "label": "Oil peaks"}]},
            {"type": "bar", "label": "2000 to 2025", "x": long, "series": [
                {"name": "Net income", "data": values(net.loc[long] / 1e9, 3)},
            ], "format": "number", "markers": [{"x": "2008", "label": "Oil peaks"}]},
        ],
    }
    facts["net income bn"] = (net.loc[long] / 1e9).round(3).to_dict()
    facts["revenue bn"] = (revenue.loc[long] / 1e9).round(3).to_dict()
    facts["income before tax m"] = (row(inc, "Income Before Tax").loc["2004":"2009"] / 1e6).round(0).to_dict()
    facts["net margin %"] = (net.loc["2014":"2025"] / revenue.loc["2014":"2025"] * 100).round(1).to_dict()
    facts["net margin 2025 %"] = round(float(net.loc["2025"] / revenue.loc["2025"] * 100), 2)

    # 3. Southwest net income by quarter, 2006 to 2009
    q = toolkit(["LUV"], key, "2006-01-01", "2009-12-31", quarterly=True)
    qinc = q.get_income_statement()
    qnet = row(qinc, "Net Income")
    quarters = [p for p in qnet.index if "2006Q1" <= p <= "2009Q4"]
    out["swh-quarters"] = {
        "type": "bar",
        "title": "Net income of Southwest Airlines by quarter",
        "subtitle": "Millions of US dollars, 2006 to 2009",
        "note": [
            "Quarterly net income as FinancialModelingPrep reports it. In the third quarter of 2008 it includes a loss of $202 million on contracts for later periods, booked under other gains and losses. In the second half of 2008 Southwest also booked losses on hedges that no longer qualified for hedge accounting.",
        ],
        "source": SOURCE,
        "x": quarters,
        "series": [{"name": "Net income", "data": values(qnet.loc[quarters] / 1e6, 0)}],
        "format": "number",
        "markers": [{"x": "2008Q3", "label": "Oil falls"}],
    }
    facts["quarterly net income m"] = (qnet.loc[quarters] / 1e6).round(0).to_dict()

    # 4. Southwest cash from operations, yearly, 2003 to 2010
    cf = y.get_cash_flow_statement()
    ocf = row(cf, "Cash Flow from Operations")
    cf_years = [str(i) for i in range(2003, 2011)]
    out["swh-cash"] = {
        "type": "bar",
        "title": "Cash flow from operations of Southwest Airlines",
        "subtitle": "Billions of US dollars, calendar years, 2003 to 2010",
        "note": [
            "Cash flow from operations as FinancialModelingPrep reports it. Southwest booked the cash collateral it held from the banks on the other side of its hedges under accounts payable and accrued liabilities, so the deposits run through this line: an inflow of $1.5 billion in 2007 and, by Southwest's own figure, an outflow of $2.2 billion in 2008.",
        ],
        "source": SOURCE,
        "x": cf_years,
        "series": [{"name": "Cash flow from operations", "data": values(ocf.loc[cf_years] / 1e9, 3)}],
        "format": "number",
        "markers": [{"x": "2008", "label": "Collateral back"}],
    }
    facts["net debt issued bn"] = (row(cf, "Net Debt Issued").loc["2007":"2009"] / 1e9).round(3).to_dict()
    facts["cash from operations bn"] = (ocf.loc[cf_years] / 1e9).round(3).to_dict()

    # 5. Then and Now: Cathay Pacific net income, 2012 to 2019, Hong Kong dollars
    c = toolkit(["0293.HK"], key, "2012-01-01", "2019-12-31")
    cinc = c.get_income_statement()
    cnet = row(cinc, "Net Income")
    c_years = [str(i) for i in range(2012, 2020)]
    out["swh-then-now"] = {
        "type": "bar",
        "title": "Net income of Cathay Pacific",
        "subtitle": "Billions of Hong Kong dollars, calendar years, 2012 to 2019",
        "note": [
            "Net income attributable to shareholders as FinancialModelingPrep reports it, in Hong Kong dollars, which are pegged to the US dollar at about 7.8. Cathay Pacific's fuel hedging losses were HK$8.5 billion in 2015 and in 2016, according to its annual report for 2016.",
        ],
        "source": SOURCE,
        "x": c_years,
        "series": [{"name": "Net income", "data": values(cnet.loc[c_years] / 1e9, 3)}],
        "format": "number",
        "markers": [{"x": "2014", "label": "Oil falls"}],
    }
    facts["cathay net income bn"] = (cnet.loc[c_years] / 1e9).round(3).to_dict()
    facts["wti 2014-06, 2016-01"] = [round(float(wti.loc["2014-06"]), 1), round(float(wti.loc["2016-01"]), 1)]
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()

"""Builds the charts of articles whose numbers come from a script.

Writes its charts into assets/data/article-charts.json and leaves every other
chart in that file as it is. Newer articles keep their own script and data instead,
_scripts/article_charts/<slug>.py and assets/data/article-charts/<slug>.json, which the
build merges into article-charts.json (_plugins/article_chart_data.rb). Rerun it to
refresh them:

    pip install financetoolkit -U
    FINANCIAL_MODELING_PREP_KEY=... python _scripts/article_charts.py

Articles covered:

- /articles/screening-undervalued-stocks-finance-toolkit: the screen of 15
  large caps on fiscal 2025 ratios, recalculated on every run. The text of the
  article quotes these numbers, so check it after a refresh.
- /articles/equity-research-family-offices-fmp-mcp: the FMP MCP answers are a
  record of what the server returned on July 17, 2026 (estimates, price
  targets and 13F counts change over time, so they can't be fetched again);
  the Finance Toolkit dashboard is recalculated with prices up to that date.
- The history series (/articles/black-death-economic-effects,
  /articles/oil-price-crash-2014, /articles/china-wto-accession,
  /articles/tequila-crisis-1994, ...): one
  event from economic history per article, from the Finance Toolkit's
  historical datasets. These need no key and end at a fixed date, so a rerun
  gives the same charts. Run only these with `python _scripts/article_charts.py history`.
- /articles/binomial-trees: the article's option priced with 1 to 200 steps,
  against Black-Scholes. Pure calculation, no key or data needed.
"""

import json
import logging
import os
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

OUTPUT = Path(__file__).resolve().parent.parent / "assets" / "data" / "article-charts.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def years(frame: pd.DataFrame) -> list:
    return [str(c) for c in frame.columns]


# --- Screening for undervalued stocks -------------------------------------

SCREEN = ["AAPL", "MSFT", "INTC", "IBM", "JNJ", "PFE", "MRK", "KO", "WMT", "JPM", "BAC", "XOM", "CVX", "META", "GOOGL"]
YEAR = "2025"
# last day the fiscal 2025 data covers: Walmart's year ends in January 2026,
# the five candidates' years in December 2025
DATA_TO_ALL = "31 January 2026"
DATA_TO_CANDIDATES = "31 December 2025"
# label positions for points that sit on top of each other
POS_VALUATION = {"PFE": "bottom"}
POS_FINAL = {"XOM": "top", "CVX": "bottom"}


def point(name, x, y, positions):
    p = {"name": name, "x": x, "y": y}
    if name in positions:
        p["pos"] = positions[name]
    return p


def screen_charts() -> dict:
    screener = Toolkit(tickers=SCREEN, api_key=API_KEY, start_date="2022-01-01", progress_bar=False)
    pe = screener.ratios.get_price_to_earnings_ratio()
    ev_ebitda = screener.ratios.get_ev_to_ebitda_ratio()
    roe = screener.ratios.get_return_on_equity()
    # NOPAT over average debt plus equity
    roic = screener.ratios.get_return_on_invested_capital()
    gross = screener.ratios.get_gross_margin()

    snapshot = pd.DataFrame({"pe": pe[YEAR], "ev": ev_ebitda[YEAR], "roic": roic[YEAR]})
    # negative multiples mean nothing, so both have to be positive
    passing = snapshot[(snapshot["pe"] > 0) & (snapshot["pe"] < 20) & (snapshot["ev"] > 0) & (snapshot["ev"] < 18)].index
    candidates = list(snapshot.loc[passing].sort_values("roic", ascending=False).index)
    final = [t for t in candidates if snapshot.loc[t, "roic"] > 0.10]

    priced = snapshot[snapshot["pe"] > 0].sort_values("pe")
    source = "Company filings and share prices via FinancialModelingPrep"
    to_year = [c for c in roic.columns if str(c) <= YEAR]
    charts = {
        "screen-valuation": {
            "type": "scatter",
            "title": "P/E against EV/EBITDA",
            "subtitle": "14 large caps, fiscal 2025, in times; Intel left out (negative earnings); dashed lines at 20x and 18x",
            "source": f"{source}, data to {DATA_TO_ALL}",
            "note": ["Every multiple uses the share price at the close of each company's fiscal year end, over its fiscal 2025 figures. Those years end between June 2025 and January 2026, so the prices fall between those dates.", "Negative multiples are left out of the screen, which is why Intel, with negative earnings, is not on the chart."],
            "legend": "Orange: below 20x earnings and 18x EBITDA",
            "xname": "P/E",
            "yname": "EV/EBITDA",
            "xformat": "multiple",
            "yformat": "multiple",
            "highlight": [i for i, t in enumerate(priced.index) if t in passing],
            "lines": [{"axis": "x", "value": 20, "label": "P/E 20x"}, {"axis": "y", "value": 18, "label": "EV/EBITDA 18x"}],
            "points": [point(t, round(float(r.pe), 2), round(float(r.ev), 2), POS_VALUATION) for t, r in priced.iterrows()],
        },
        "screen-quality": {
            "type": "tabs",
            "title": "Return on equity, ROIC and gross margin of the five value candidates",
            "subtitle": "Percent; fiscal 2025, and ROIC for each fiscal year from 2022 to 2025",
            "source": f"{source}, data to {DATA_TO_CANDIDATES}",
            "note": ["ROIC is operating income taxed at the effective tax rate (NOPAT), over the average of total debt plus total equity, so it measures the return on all the capital a business uses, however it is financed.", "ROE is net income over average equity, which borrowing and buybacks can lift without the business earning more."],
            "tabs": [
                {
                    "label": "Fiscal 2025",
                    "type": "bar",
                    "title": "",
                    "x": candidates,
                    "series": [
                        {"name": "ROE", "data": values(roe.loc[candidates, YEAR])},
                        {"name": "ROIC", "data": values(roic.loc[candidates, YEAR])},
                        {"name": "Gross margin", "data": values(gross.loc[candidates, YEAR])},
                    ],
                    "format": "percent",
                },
                {
                    "label": "ROIC 2022 to 2025",
                    "type": "line",
                    "title": "",
                    "x": [str(c) for c in to_year],
                    "series": [{"name": t, "data": values(roic.loc[t, to_year])} for t in candidates],
                    "format": "percent",
                },
            ],
        },
        "screen-final": {
            "type": "scatter",
            "title": "ROIC against EV/EBITDA",
            "subtitle": "All 15 stocks, fiscal 2025; ROIC in percent, EV/EBITDA in times; dashed line at 10% ROIC",
            "source": f"{source}, data to {DATA_TO_ALL}",
            "legend": "Orange: passes the valuation filter and earns more than 10% on invested capital",
            "xname": "ROIC",
            "yname": "EV/EBITDA",
            "xformat": "percent",
            "yformat": "multiple",
            "highlight": [i for i, t in enumerate(snapshot.index) if t in final],
            "lines": [{"axis": "x", "value": 0.10, "label": "ROIC 10%"}],
            "points": [point(t, round(float(r.roic), 4), round(float(r.ev), 2), POS_FINAL) for t, r in snapshot.iterrows()],
        },
    }
    return charts


# --- Equity research for family offices: Axon on July 17, 2026 ------------

AS_OF = "2026-07-17"

# What the FMP MCP server returned on July 17, 2026, when AXON closed at $510.28.
FMP_KEY_METRICS = {  # fiscal year: ROE, ROIC, EV/EBITDA, revenue ($M), EBITDA ($M)
    "2021": (-0.057, -0.056, -85.9, 863.4, -117.1),
    "2022": (0.116, 0.031, 53.4, 1189.9, 227.6),
    "2023": (0.109, 0.060, 105.1, 1560.7, 183.4),
    "2024": (0.162, 0.017, 105.2, 2082.5, 437.0),
    "2025": (0.039, -0.011, 236.1, 2779.5, 196.4),
}
FMP_TARGETS = {"High target": 820.0, "Median target": 724.0, "Average target": 658.56, "Share price, July 17": 510.28, "Low target": 440.0}
FMP_DCF = {"Share price, July 17": 510.28, "Levered DCF value": 94.30}
FMP_13F = {  # quarter: holders, new positions, closed positions, share of float held
    "Q2 2025": (1250, 230, 88, 0.827),
    "Q3 2025": (1232, 134, 151, 0.815),
    "Q4 2025": (1195, 160, 193, 0.836),
    "Q1 2026": (1101, 132, 227, 0.833),
}


def axon_charts() -> dict:
    fy = list(FMP_KEY_METRICS)
    km = list(FMP_KEY_METRICS.values())
    quarters = list(FMP_13F)
    q = list(FMP_13F.values())
    charts = {
        "axon-fmp-metrics": {
            "type": "tabs",
            "title": "Axon: FMP key metrics, fiscal 2021 to 2025",
            "tabs": [
                {"label": "ROE and ROIC", "type": "line", "title": "Return on equity and ROIC", "x": fy,
                 "series": [{"name": "ROE", "data": [r[0] for r in km]}, {"name": "ROIC", "data": [r[1] for r in km]}], "format": "percent"},
                {"label": "EV/EBITDA", "type": "bar", "title": "EV/EBITDA (negative in 2021: EBITDA was a loss)", "x": fy,
                 "series": [{"name": "EV/EBITDA", "data": [r[2] for r in km]}], "format": "multiple"},
                {"label": "Revenue and EBITDA", "type": "bar", "title": "Revenue and EBITDA", "x": fy,
                 "series": [{"name": "Revenue", "data": [r[3] * 1e6 for r in km]}, {"name": "EBITDA", "data": [r[4] * 1e6 for r in km]}], "format": "usd"},
            ],
        },
        "axon-fmp-targets": {
            "type": "hbar",
            "title": "Axon: analyst price targets against the share price, July 17, 2026",
            "x": list(FMP_TARGETS),
            "series": [{"name": "Price", "data": list(FMP_TARGETS.values())}],
            "format": "price",
            "highlight": list(FMP_TARGETS).index("Share price, July 17"),
        },
        "axon-fmp-dcf": {
            "type": "hbar",
            "title": "Axon: levered DCF value against the share price, July 17, 2026",
            "x": list(FMP_DCF),
            "series": [{"name": "Per share", "data": list(FMP_DCF.values())}],
            "format": "price",
            "highlight": 0,
        },
        "axon-fmp-13f": {
            "type": "tabs",
            "title": "Axon: institutional ownership from 13F filings",
            "tabs": [
                {"label": "Opened and closed", "type": "bar", "title": "Positions opened and closed per quarter", "x": quarters,
                 "series": [{"name": "Opened", "data": [r[1] for r in q]}, {"name": "Closed", "data": [r[2] for r in q]}], "format": "amount"},
                {"label": "Holders", "type": "line", "title": "Number of institutional holders", "x": quarters,
                 "series": [{"name": "Holders", "data": [r[0] for r in q]}], "format": "amount"},
                {"label": "Share of float", "type": "line", "title": "Share of the float held by institutions", "x": quarters,
                 "series": [{"name": "Held", "data": [r[3] for r in q]}], "format": "percent"},
            ],
        },
    }

    # The Finance Toolkit MCP dashboard: the same calculations as its tools
    # (profitability, liquidity, solvency, valuation, performance), prices up to July 17
    axon = Toolkit(["AXON"], api_key=API_KEY, start_date="2021-01-04", end_date=AS_OF, progress_bar=False)
    ratios = axon.ratios

    def row(frame):
        return values(frame.loc["AXON"] if isinstance(frame, pd.DataFrame) else frame)

    gross = ratios.get_gross_margin()
    fy = years(gross)
    returns = axon.performance.get_returns(period="yearly")
    charts.update({
        "axon-ft-profit": {
            "type": "line",
            "title": "Gross and operating margin, ROE and ROIC, 2021 to 2025",
            "note": ["ROE here divides by the average equity of the year, and ROIC by the average equity plus debt. FMP's ROE uses equity at the end of the year and FMP calculates ROIC its own way, so its 2025 figures in the key metrics chart (3.9% and −1.1%) differ."],
            "x": fy,
            "series": [
                {"name": "Gross", "data": row(gross)},
                {"name": "Operating", "data": row(ratios.get_operating_margin())},
                {"name": "ROE", "data": row(ratios.get_return_on_equity())},
                {"name": "ROIC", "data": row(ratios.get_return_on_invested_capital())},
            ],
            "format": "percent",
        },
        "axon-ft-balance": {
            "type": "line",
            "title": "Liquidity and leverage, fiscal 2021 to 2025",
            "x": fy,
            "series": [
                {"name": "Current ratio", "data": row(ratios.get_current_ratio())},
                {"name": "Quick ratio", "data": row(ratios.get_quick_ratio())},
                {"name": "Debt to equity", "data": row(ratios.get_debt_to_equity_ratio())},
            ],
            "format": "ratio",
        },
        "axon-ft-valuation": {
            "type": "line",
            "title": "Valuation multiples, fiscal 2021 to 2025",
            "x": fy,
            "series": [
                {"name": "EV/sales", "data": row(ratios.get_ev_to_sales_ratio())},
                {"name": "Price-to-book", "data": row(ratios.get_price_to_book_ratio())},
            ],
            "format": "multiple",
        },
        "axon-ft-returns": {
            "type": "bar",
            "title": "Total return per year against the S&P 500 (SPY), 2026 up to July 17",
            "x": [str(y) for y in returns.index],
            "series": [{"name": "Axon", "data": values(returns["AXON"])}, {"name": "S&P 500", "data": values(returns["Benchmark"])}],
            "format": "percent",
        },
    })
    return charts


# --- History series: the Black Death and English wages ---------------------

BOE = {
    "population": "Population (England)",
    "wages": "Real consumption wages",
    "earnings": "Earnings per head",
    "prices": "Consumer price index",
    "gdp": "Real GDP of England at market prices",
    "exports": "Export volumes",
    "hours": "Average weekly hours worked",
    "coin": "Coin in circulation outside the Bank of England",
    "labour_share": "Labour share, whole economy excluding rents",
    "unemployment": "Unemployment rate",
}
BOE_SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"


def millennium() -> pd.DataFrame:
    """The Bank of England's millennium dataset, by year, with short column names."""
    economics = Economics(start_date="1086-01-01")
    data = economics.get_millennium_of_macroeconomic_data(series=list(BOE.values()))
    data = data[list(BOE.values())].rename(columns={v: k for k, v in BOE.items()})
    data.index = [int(str(year)) for year in data.index]
    return data


def index_to(series: pd.Series, start: int, end: int) -> pd.Series:
    """A series as an index, with its average over start..end set to 100."""
    return series / series.loc[start:end].mean() * 100


def line(title, frame, names, fmt, digits=1, area=False, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
        "title": title,
        "x": [str(year) for year in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def black_death_charts() -> dict:
    """The charts of /articles/black-death-economic-effects."""
    data = millennium()
    base = (1340, 1347)
    charts = {}

    span = data.loc[1300:1500]
    charts["bd-population"] = line(
        "Population of England", span[["population"]] / 1000, {"population": "Population"}, "ratio", 2, area=True,
        subtitle="England, 1300 to 1500, millions of people",
        note=[
            "Nobody counted the people of England in the fourteenth century. The series is an estimate for benchmark years, reconstructed from manor records, tax returns, prices and wages, with the years in between interpolated.",
            "That is why it falls by the same share, about 18.5%, in each year from 1349 to 1351: the data knows the level before and after the Black Death, not the path in between.",
            "Read the level of a single year loosely. The change over a decade is far more reliable, which is why the article mostly compares averages over several years.",
        ],
        source=BOE_SOURCE)

    wages = pd.DataFrame({"wages": index_to(data["wages"], *base)}).loc[1300:1550]
    charts["bd-wages"] = line(
        "Real consumption wage in England", wages, {"wages": "Real consumption wage"}, "number",
        subtitle="Nominal day wage divided by consumer prices, England, 1300 to 1550, average of 1340 to 1347 = 100",
        source=BOE_SOURCE)

    pay = data.loc[1330:1450]
    charts["bd-pay-prices"] = line(
        "Earnings per head and consumer prices in England",
        pd.DataFrame({"earnings": index_to(pay["earnings"], *base), "prices": index_to(pay["prices"], *base)}),
        {"earnings": "Earnings per head", "prices": "Consumer prices"}, "number",
        subtitle="Nominal weekly earnings and the consumer price index, England, 1330 to 1450, average of 1340 to 1347 = 100",
        source=BOE_SOURCE)

    hours = data.loc[1300:1650]
    per_hour = pay["earnings"] / pay["hours"] / pay["prices"]
    charts["bd-hours"] = {
        "type": "tabs",
        "title": "Hours worked and pay per hour in England",
        "subtitle": "England, weekly hours from 1300 to 1650, and real pay per hour against the real wage from 1330 to 1450 with the average of 1340 to 1347 = 100",
        "note": [
            "For this period the Bank of England builds weekly hours from the number of days a casual labourer had to work to earn what a worker on a yearly contract earned, at ten hours a day, and marks the series as highly tentative. Read the first tab for its direction more than its level.",
            "Real pay per hour is weekly earnings divided by weekly hours and by the consumer price index, indexed to the average of 1340 to 1347.",
            "Because hours fell while earnings rose, pay per hour rose faster than the real wage, which is measured per day.",
        ],
        "source": BOE_SOURCE,
        "tabs": [
            tab("Weekly hours", line("Average weekly hours worked", hours, {"hours": "Weekly hours"}, "number", area=True)),
            tab("Pay per hour", line(
                "Real pay per hour and real consumption wage",
                pd.DataFrame({"per_hour": index_to(per_hour, *base), "wages": index_to(pay["wages"], *base)}),
                {"per_hour": "Real pay per hour", "wages": "Real consumption wage"}, "number")),
        ],
    }

    output = pd.DataFrame({
        "gdp": index_to(pay["gdp"], *base),
        "gdp_per_head": index_to(pay["gdp"] / pay["population"], *base),
        "exports": index_to(pay["exports"], *base),
    })
    charts["bd-output"] = {
        "type": "tabs",
        "title": "Real GDP and exports of England",
        "subtitle": "Real GDP, real GDP per head and export volumes, England, 1330 to 1450, average of 1340 to 1347 = 100",
        "source": BOE_SOURCE,
        "tabs": [
            tab("Real GDP", line("Real GDP of England", output, {"gdp": "Real GDP"}, "number")),
            tab("Real GDP per head", line("Real GDP per head in England", output, {"gdp_per_head": "Real GDP per head"}, "number")),
            tab("Exports", line("English export volumes", output, {"exports": "Export volumes"}, "number")),
        ],
    }

    # coin in £ million and population in thousands, so this is £ per person
    coin = pd.DataFrame({"per_person": span["coin"] / span["population"] * 1000, "total": span["coin"]})
    charts["bd-coin"] = {
        "type": "tabs",
        "title": "Coin in circulation in England",
        "subtitle": "England, 1300 to 1500, pounds per person and millions of pounds, in pounds of the time",
        "source": BOE_SOURCE,
        "tabs": [
            tab("Per person", line("Coin in circulation per person (£)", coin, {"per_person": "Coin per person"}, "ratio", 2, area=True)),
            tab("Total", line("Coin in circulation (£ million)", coin, {"total": "Coin in circulation"}, "ratio", 2, area=True)),
        ],
    }

    long_run = pd.DataFrame({
        "population": index_to(data["population"], *base),
        "wages": index_to(data["wages"], *base),
    }).loc[1250:2016]
    names = {"population": "Population", "wages": "Real consumption wage"}
    charts["bd-long-run"] = {
        "type": "tabs",
        "title": "Population and real wages in England",
        "subtitle": "England, 1250 to 1700 and, in the second tab, to 2016 on a logarithmic scale, average of 1340 to 1347 = 100",
        "source": BOE_SOURCE,
        "tabs": [
            tab("1250 to 1700", line("Population and real wages in England, 1250 to 1700", long_run.loc[:1700], names, "number")),
            tab("1250 to 2016", line("Population and real wages in England, 1250 to 2016", long_run, names, "number", log=True)),
        ],
    }

    war = data.loc[1905:1925]
    charts["bd-then-now"] = {
        "type": "tabs",
        "title": "Labour share, unemployment and hours in the UK",
        "subtitle": "United Kingdom, 1905 to 1925, labour share of income and unemployment rate in percent, and average weekly hours",
        "source": BOE_SOURCE,
        "tabs": [
            tab("Labour share", line("Labour share of income", war, {"labour_share": "Labour share"}, "percent", 4)),
            tab("Unemployment", line("Unemployment rate", war, {"unemployment": "Unemployment rate"}, "percent", 4)),
            tab("Weekly hours", line("Average weekly hours worked", war, {"hours": "Weekly hours"}, "number")),
        ],
    }
    return charts


# --- History series: the 2014 to 2016 oil price crash -------------------------

WB_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet)"
BIS_FX_SOURCE = "Bank for International Settlements, US dollar exchange rates"


def crash(prices: pd.Series, peak: str, months: int = 48) -> pd.Series:
    """Prices from a peak month onwards, as a percentage of the price in that month."""
    after = prices.loc[peak:].iloc[: months + 1]
    return pd.Series((after / after.iloc[0] * 100).values, index=range(len(after)))


def oil_crash_charts() -> dict:
    """The charts of /articles/oil-price-crash-2014."""
    economics = Economics(start_date="1960-01-01")
    prices = economics.get_commodity_prices()
    prices.index = prices.index.astype(str)
    fx = Economics(start_date="2014-01-01", end_date="2021-12-31").get_exchange_rates(period="daily")
    fx.index = fx.index.astype(str)
    charts = {}

    oil = prices.loc["2010-01":"2017-12", ["Crude oil Brent", "Crude oil WTI"]]
    charts["oc-brent"] = line(
        "Brent and WTI crude oil prices", oil, {"Crude oil Brent": "Brent", "Crude oil WTI": "WTI"}, "price", 2,
        subtitle="Monthly average, US dollars per barrel, January 2010 to December 2017",
        source=WB_SOURCE)

    metals = ["Crude oil Brent", "Copper", "Aluminum"]
    names = {"Crude oil Brent": "Brent", "Copper": "Copper", "Aluminum": "Aluminium"}
    recent = prices.loc["2014-01":"2016-12", metals]
    earlier = prices.loc["2008-01":"2010-12", metals]
    charts["oc-commodities"] = {
        "type": "tabs",
        "title": "Oil, copper and aluminium prices",
        "subtitle": "Monthly average prices in US dollars, as an index with the month of the oil price peak = 100 (June 2014 and July 2008)",
        "note": [
            "Copper and aluminium are used here as a gauge of industrial demand: when the world economy weakens, they fall with oil. When oil falls on its own, the cause is more likely on the supply side of the oil market.",
            "All three are priced in dollars, so a stronger dollar pushes all of them down by a similar amount.",
        ],
        "source": WB_SOURCE,
        "tabs": [
            tab("2014 to 2016", line("Oil and metal prices, 2014 to 2016", recent / recent.loc["2014-06"] * 100, names, "number")),
            tab("2008 to 2010", line("Oil and metal prices, 2008 to 2010", earlier / earlier.loc["2008-07"] * 100, names, "number")),
        ],
    }

    spread = (prices["Crude oil Brent"] - prices["Crude oil WTI"]).loc["2005-01":"2017-12"].to_frame("spread")
    charts["oc-spread"] = line(
        "Brent minus WTI", spread, {"spread": "Brent minus WTI"}, "price", 2, area=True,
        subtitle="Monthly average, US dollars per barrel, January 2005 to December 2017",
        note=[
            "WTI is priced at Cushing, Oklahoma, inland, and Brent at sea in the North Sea. A positive spread means US crude sold at a discount to world prices.",
            "Until December 2015, US law allowed almost no exports of crude oil, so oil produced in the US had to be used in the US.",
        ],
        source=WB_SOURCE)

    currencies = {
        "Russia": "Rouble", "Kazakhstan": "Tenge", "Norway": "Krone",
        "Canada": "Canadian dollar", "Mexico": "Mexican peso", "Saudi Arabia": "Saudi riyal",
    }
    daily = fx.loc["2014-01-01":"2016-12-31", list(currencies)].dropna(how="all").ffill()
    daily = daily / daily.loc["2014-06-01":"2014-06-30"].mean() * 100
    charts["oc-currencies"] = {
        "type": "tabs",
        "title": "Currencies of oil exporters against the US dollar",
        "subtitle": "Units of each currency per US dollar, daily, 2014 to 2016, average of June 2014 = 100 (higher is a weaker currency)",
        "note": [
            "The dollar strengthened against most currencies in this period: it rose 25% against the euro, whose area imports oil, between June 2014 and January 2016. A currency against which the dollar rose by more than that fell for reasons of its own.",
            "Saudi Arabia pegs the riyal at 3.75 per dollar, so its line stays flat. Kazakhstan let the tenge float on 20 August 2015.",
        ],
        "source": BIS_FX_SOURCE,
        "tabs": [
            tab("Rouble, tenge, krone", line("Rouble, tenge and krone per US dollar", daily,
                                              {c: currencies[c] for c in ["Russia", "Kazakhstan", "Norway"]}, "number")),
            tab("Canada, Mexico, Saudi Arabia", line("Canadian dollar, Mexican peso and Saudi riyal per US dollar", daily,
                                                     {c: currencies[c] for c in ["Canada", "Mexico", "Saudi Arabia"]}, "number")),
        ],
    }

    brent = prices["Crude oil Brent"]
    crashes = pd.DataFrame({"1985": crash(brent, "1985-11"), "2008": crash(brent, "2008-07"), "2014": crash(brent, "2014-06")})
    crashes.index = [str(m) for m in crashes.index]
    charts["oc-crashes"] = line(
        "Brent after three price peaks", crashes,
        {"1985": "From November 1985", "2008": "From July 2008", "2014": "From June 2014"}, "number",
        subtitle="Monthly average Brent price as a percentage of its price in the peak month, 48 months after November 1985, July 2008 and June 2014",
        xname="Months after the peak",
        note=["Prices are in dollars of the time, not adjusted for US inflation over the four years. Each line is the monthly average Brent price divided by its price in the peak month.",
              "Months at half the peak price or less, out of the 48 shown: 11 after November 1985, 8 after July 2008 and 29 after June 2014."],
        source=WB_SOURCE)

    recent_fx = fx.loc["2019-01-01":"2021-12-31", ["Russia", "Norway"]].dropna(how="all").ffill()
    recent_fx = recent_fx / recent_fx.loc["2020-01-01":"2020-01-31"].mean() * 100
    charts["oc-then-now"] = {
        "type": "tabs",
        "title": "Oil and oil currencies, 2019 to 2021",
        "subtitle": "Brent and WTI, monthly average in US dollars per barrel, and the rouble and krone per US dollar, daily, average of January 2020 = 100, 2019 to 2021",
        "source": f"{WB_SOURCE}; {BIS_FX_SOURCE}",
        "tabs": [
            tab("Oil price", line("Brent and WTI crude oil prices", prices.loc["2019-01":"2021-12", ["Crude oil Brent", "Crude oil WTI"]],
                                  {"Crude oil Brent": "Brent", "Crude oil WTI": "WTI"}, "price", 2)),
            tab("Rouble and krone", line("Rouble and krone per US dollar", recent_fx, {"Russia": "Rouble", "Norway": "Krone"}, "number")),
        ],
    }
    return charts


# --- History series, part 3: China joins the WTO ------------------------------

GMDB_SOURCE = "Global Macro Database (M\u00fcller, Xu, Lehbib and Chen, 2025)"
WDI_RESERVES_SOURCE = "World Bank, World Development Indicators (total reserves including gold, from the IMF)"


def by_year(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    frame.index = [int(str(year)) for year in frame.index]
    return frame


def wto_charts() -> dict:
    """The charts of /articles/china-wto-accession."""
    economics = Economics(start_date="1990-01-01", end_date="2020-12-31")
    charts = {}

    ratio = by_year(economics.get_exports_to_gdp_ratio(countries=["China", "Germany", "United States"])).loc[1990:2020]
    charts["wto-exports-gdp"] = line(
        "Exports as a share of GDP", ratio,
        {"China": "China", "Germany": "Germany", "United States": "United States"}, "percent", 4,
        subtitle="Exports of goods and services as a percentage of GDP, yearly, 1990 to 2020",
        note=["Exports are measured as a share of the country's own GDP, so the ratio can fall while exports keep growing, when the rest of the economy grows faster. That is what happened in China after 2008."],
        source=GMDB_SOURCE)

    usd = by_year(economics.get_exports(usd=True)).loc[1990:2020]
    # Venezuela's dollar exports jump to over 5 trillion in 2017, a conversion error in its hyperinflation
    world = usd.drop(columns=["Venezuela"]).sum(axis=1, min_count=1)
    levels = usd[["China", "Germany", "United States"]] * 1e6
    share = (usd["China"] / world).to_frame("China")
    charts["wto-exports-usd"] = {
        "type": "tabs",
        "title": "Exports of China, Germany and the United States",
        "subtitle": "Exports of goods and services in current US dollars, and China's share of the exports of all countries, yearly, 1990 to 2020",
        "note": [
            "The world total adds up the dollar exports of every country in the database, about 215 to 220 a year. Venezuela is left out: its dollar exports jump to over $5 trillion in 2017, a conversion error during its hyperinflation.",
            "Values are in dollars of the time, not adjusted for inflation, so the growth in dollars is larger than the growth in volume.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("In US dollars", line("Exports in current US dollars", levels,
                                      {"China": "China", "Germany": "Germany", "United States": "United States"}, "usd", 0)),
            tab("Share of world exports", line("China's share of world exports", share, {"China": "China"}, "percent", 4, area=True)),
        ],
    }

    balance = by_year(economics.get_current_account_balance_to_gdp_ratio(countries=["China", "United States"])).loc[1990:2020]
    charts["wto-current-account"] = line(
        "Current account balance", balance, {"China": "China", "United States": "United States"}, "percent", 4,
        subtitle="Current account balance as a percentage of GDP, yearly, 1990 to 2020",
        note=["The current account is the trade balance in goods and services plus income and transfers from abroad. A surplus means a country earns more from the rest of the world than it spends there, and lends the difference abroad."],
        source=GMDB_SOURCE)

    reserves = by_year(Economics(start_date="1995-01-01", end_date="2020-12-31").get_foreign_exchange_reserves(countries=["China", "Japan"])).loc[1995:2020] * 1e6
    fx = Economics(start_date="1993-01-01", end_date="2015-12-31").get_exchange_rates(period="daily")
    fx.index = fx.index.astype(str)
    yuan = fx.loc["1993-01-01":"2015-12-31", ["China"]].dropna()
    charts["wto-reserves"] = {
        "type": "tabs",
        "title": "China's reserves and the yuan",
        "subtitle": "Total reserves including gold at the end of each year in current US dollars, 1995 to 2020, and yuan per US dollar, daily, 1993 to 2015",
        "note": [
            "Reserves are a stock at the end of each year in dollars, so they also change with exchange rates and the gold price, not only with purchases.",
            "A higher yuan line is a weaker yuan. On 1 January 1994 China unified its official and market exchange rates, which moved the official rate from 5.81 to 8.72 per dollar. The rate was then held close to 8.28 per dollar from 1998 until 21 July 2005.",
        ],
        "source": f"{WDI_RESERVES_SOURCE}; {BIS_FX_SOURCE}",
        "tabs": [
            tab("Reserves", line("Total reserves of China and Japan", reserves, {"China": "China", "Japan": "Japan"}, "usd", 0)),
            tab("Yuan per dollar", line("Yuan per US dollar", yuan, {"China": "Yuan per US dollar"}, "number", 4)),
        ],
    }

    vietnam = by_year(economics.get_exports_to_gdp_ratio(countries=["Vietnam", "China"])).loc[1995:2020]
    charts["wto-then-now"] = line(
        "Exports as a share of GDP, Vietnam and China", vietnam, {"Vietnam": "Vietnam", "China": "China"}, "percent", 4,
        subtitle="Exports of goods and services as a percentage of GDP, yearly, 1995 to 2020",
        note=["Vietnam joined the WTO on 11 January 2007. Its exports were already large compared with its economy, because much of what it exports is assembled from imported parts, which also makes its import ratio high."],
        source=GMDB_SOURCE)
    return charts


# --- History series, part 4: Mexico's Tequila crisis --------------------------

BIS_CPI_SOURCE = "Bank for International Settlements, consumer prices"
OECD_QNA_SOURCE = "OECD, Quarterly National Accounts"
OECD_LFS_SOURCE = "OECD, monthly unemployment rates"


def days_after(rates: pd.Series, start: str, days: int = 500) -> pd.Series:
    """A daily exchange rate from a start day onwards, by trading day, as an index with that day = 100."""
    after = rates.dropna().loc[start:].iloc[: days + 1]
    return pd.Series((after / after.iloc[0] * 100).values, index=range(len(after)))


def tequila_charts() -> dict:
    """The charts of /articles/tequila-crisis-1994."""
    economics = Economics(start_date="1988-01-01", end_date="2000-12-31")
    fx = Economics(start_date="1994-01-01", end_date="1999-12-31").get_exchange_rates(period="daily")
    fx.index = fx.index.astype(str)
    charts = {}

    peso = fx.loc["1994-01-01":"1996-12-31", ["Mexico"]].dropna()
    charts["tq-peso"] = line(
        "Mexican pesos per US dollar", peso, {"Mexico": "Pesos per US dollar"}, "number", 4,
        subtitle="Daily, 3 January 1994 to 31 December 1996 (higher is a weaker peso)",
        note=[
            "The loss in the peso's value is measured as the fall in the number of dollars one peso buys: from 3.4662 to 7.60 pesos per dollar is a loss of 54.4%. Measured the other way round, the dollar became 119.3% more expensive in pesos.",
            "Until 19 December 1994 the peso moved inside a band whose weak edge crept up by a small fixed amount each day, which is why the line rises slowly through 1994.",
        ],
        source=BIS_FX_SOURCE)

    balance = by_year(economics.get_current_account_balance_to_gdp_ratio(countries=["Mexico"])).loc[1988:2000]
    reer = by_year(economics.get_real_effective_exchange_rate(countries=["Mexico"])).loc[1988:2000]
    reer = reer / reer.loc[1990] * 100
    reserves = by_year(economics.get_foreign_exchange_reserves(countries=["Mexico"])).loc[1988:2000] * 1e6
    charts["tq-setup"] = {
        "type": "tabs",
        "title": "Mexico's current account, real exchange rate and reserves",
        "subtitle": "Current account balance as a percentage of GDP, real effective exchange rate (1990 = 100) and total reserves including gold at the end of each year in current US dollars, yearly, 1988 to 2000",
        "note": [
            "The current account deficit of 1994 is 5.4% of GDP in the Global Macro Database. The IMF's own estimate at the time was higher, at about 7% to 8% of GDP.",
            "The real effective exchange rate is the peso against the currencies of Mexico's trading partners, adjusted for the difference in inflation. A higher value means Mexican goods became more expensive compared with foreign goods.",
            "Reserves are measured once a year, on 31 December, so the 1994 value is the level after the devaluation.",
        ],
        "source": f"{GMDB_SOURCE}; {WDI_RESERVES_SOURCE}",
        "tabs": [
            tab("Current account", line("Current account balance of Mexico", balance, {"Mexico": "Mexico"}, "percent", 4, area=True)),
            tab("Real exchange rate", line("Real effective exchange rate of Mexico", reer, {"Mexico": "Mexico"}, "number", 1)),
            tab("Reserves", line("Total reserves of Mexico", reserves, {"Mexico": "Mexico"}, "usd", 0, area=True)),
        ],
    }

    inflation = economics.get_inflation_rate(countries=["Mexico"])
    inflation.index = inflation.index.astype(str)
    inflation = inflation.loc["1993-01":"1998-12"]
    charts["tq-inflation"] = line(
        "Inflation in Mexico", inflation, {"Mexico": "Mexico"}, "percent", 4, area=True,
        subtitle="Consumer prices, change on the same month a year earlier, monthly, January 1993 to December 1998",
        source=BIS_CPI_SOURCE)

    growth = economics.get_gross_domestic_product_growth(countries=["Mexico", "United States"])
    growth.index = growth.index.astype(str)
    level = (1 + growth.loc["1993Q1":"1997Q4"]).cumprod()
    level = level / level.loc["1994Q4"] * 100
    unemployment = economics.get_unemployment_rate(countries=["Mexico"])
    unemployment.index = unemployment.index.astype(str)
    unemployment = unemployment.loc["1993-01":"1998-12"]
    exports = by_year(economics.get_exports_to_gdp_ratio(countries=["Mexico"])).loc[1988:2000]
    charts["tq-gdp"] = {
        "type": "tabs",
        "title": "Mexico's output, unemployment and exports",
        "subtitle": "Real GDP (fourth quarter of 1994 = 100), quarterly, 1993 to 1997; unemployment rate, monthly, 1993 to 1998; exports of goods and services as a percentage of GDP, yearly, 1988 to 2000",
        "note": [
            "The level of real GDP is built from the quarterly growth rates, which are adjusted for inflation and seasonal patterns, and set to 100 in the fourth quarter of 1994.",
            "Mexico's unemployment rate counts people without any work who are looking for it. Many who lost a job in 1995 moved into informal work and are not counted, so the rate understates the loss of income.",
            "Exports are sold in dollars and GDP is measured in pesos, so part of the jump in exports as a share of GDP in 1995 comes from the devaluation itself: the same dollar of exports was worth more than twice as many pesos.",
        ],
        "source": f"{OECD_QNA_SOURCE}; {OECD_LFS_SOURCE}; {GMDB_SOURCE}",
        "tabs": [
            tab("Real GDP", line("Real GDP of Mexico and the United States", level, {"Mexico": "Mexico", "United States": "United States"}, "number", 1)),
            tab("Unemployment", line("Unemployment rate of Mexico", unemployment, {"Mexico": "Mexico"}, "percent", 4, area=True)),
            tab("Exports", line("Exports of Mexico as a share of GDP", exports, {"Mexico": "Mexico"}, "percent", 4, area=True)),
        ],
    }

    floats = pd.DataFrame({"peso": days_after(fx["Mexico"], "1994-12-19"), "baht": days_after(fx["Thailand"], "1997-07-01")})
    charts["tq-then-now"] = line(
        "The peso and the baht after their pegs broke", floats,
        {"peso": "Mexican peso", "baht": "Thai baht"}, "number", 1,
        subtitle="Units of each currency per US dollar, daily, 500 trading days from the last day before the peg broke (that day = 100, higher is a weaker currency)",
        xname="Trading days after the last day of the peg",
        note=["Both lines start on the last trading day before the change: 19 December 1994 for the peso, whose band was widened on 20 December and dropped on 22 December, and 1 July 1997 for the baht, which was floated on 2 July."],
        source=BIS_FX_SOURCE)
    return charts


# --- Binomial trees: how the tree price converges ----------------------------

def binomial_charts() -> dict:
    """The convergence chart of /articles/binomial-trees: the article's option priced
    with 1 to 200 steps, against Black-Scholes, and the early-exercise value of the put."""
    from financetoolkit.options.pricing import binomial_trees_model, black_scholes_model

    inputs = {"stock_price": 100, "strike_price": 90, "years": 1, "risk_free_rate": 0.02,
              "volatility": 0.25, "dividend_yield": 0.005}
    steps = list(range(1, 201))

    def price(n, **kwargs):
        return float(binomial_trees_model.get_option_payoffs(time_steps=n, **inputs, **kwargs).iloc[0, 0])

    call = [price(n) for n in steps]
    put = [price(n, put_option=True) for n in steps]
    american_put = [price(n, put_option=True, american_option=True) for n in steps]
    black_scholes = float(black_scholes_model.get_black_scholes(100, 90, 0.02, 0.25, 1, 0.005))

    x = [str(n) for n in steps]
    return {"binom-convergence": {
        "type": "tabs",
        "title": "Binomial tree price by number of steps",
        "subtitle": "$100 stock, $90 strike, one year, 2% rate, 0.5% dividend yield, 25% volatility; 1 to 200 steps",
        "source": "Calculated with the Finance Toolkit's binomial tree and Black-Scholes models",
        "tabs": [
            {"type": "line", "label": "European call", "title": "European call: binomial tree and Black-Scholes", "x": x,
             "xname": "Steps", "format": "price", "directLabels": False,
             "series": [{"name": "Binomial tree", "data": [round(v, 4) for v in call]},
                        {"name": "Black-Scholes", "data": [round(black_scholes, 4)] * len(steps), "reference": True}]},
            {"type": "line", "label": "Early exercise", "title": "Value of early exercise: American put minus European put", "x": x,
             "xname": "Steps", "format": "price",
             "series": [{"name": "Early-exercise value", "data": [round(a - e, 4) for a, e in zip(american_put, put)]}]},
        ],
    }}


HISTORY = [black_death_charts, oil_crash_charts, wto_charts, tequila_charts]
NO_KEY = HISTORY + [binomial_charts]


def main() -> None:
    payload = json.loads(OUTPUT.read_text())
    for build in HISTORY if sys.argv[1:] == ["history"] else NO_KEY:
        payload["charts"].update(build())
    if sys.argv[1:] != ["history"]:
        if not API_KEY:
            raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first, or run only the history series with 'history'.")
        payload["charts"].update(screen_charts())
        payload["charts"].update(axon_charts())
    OUTPUT.write_text(json.dumps(payload, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()

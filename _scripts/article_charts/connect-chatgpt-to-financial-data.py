"""The charts of /articles/connect-chatgpt-to-financial-data.

Writes assets/data/article-charts/connect-chatgpt-to-financial-data.json and nothing else. Each
chart is the answer of the Finance Toolkit MCP server to the question above it in the article:
the script calls the server's tools in-process, the way an assistant does, and plots what comes
back. The company questions need FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/connect-chatgpt-to-financial-data.py
"""

import asyncio
import json
import logging
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "connect-chatgpt-to-financial-data"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

DATA_TO = "data to 10 December 2026"
FILINGS = f"Company filings and daily prices via FinancialModelingPrep, {DATA_TO}"
PRICES = f"Daily prices via FinancialModelingPrep, {DATA_TO}"
YEARS = ["2020", "2021", "2022", "2023", "2024", "2025"]
FISCAL = "Fiscal years are shown as the calendar year they mostly fall in, so fiscal 2026 of a retailer that closes its books in January counts as 2025."


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


def by_ticker(table: dict, columns: list[str], digits: int = 4) -> dict:
    """A table with a row per ticker as {ticker: [values of the columns]}."""
    position = [table["columns"].index(column) for column in columns]
    return {row[0]: [None if row[i] is None else round(row[i], digits) for i in position] for row in table["rows"]}


def by_metric(table: dict, metric: str, columns: list[str], digits: int = 4) -> dict:
    """A table with a row per ticker and metric as {ticker: [values]} for one metric."""
    position = [table["columns"].index(column) for column in columns]
    return {row[0]: [round(row[i], digits) for i in position] for row in table["rows"] if row[1] == metric}


def lines(values: dict, names: dict) -> list:
    return [{"name": name, "data": values[ticker]} for ticker, name in names.items()]


def tab(label: str, kind: str, x: list, series: list, fmt: str) -> dict:
    return {"label": label, "type": kind, "title": "", "x": x, "format": fmt, "series": series}


async def valuation() -> dict:
    answer = await ask(
        "valuation",
        tickers="WMT,COST,TGT",
        indicator=["get_price_to_earnings_ratio", "get_ev_to_ebitda_ratio"],
        start_date="2020-01-01",
        limit=-6,
    )
    names = {"WMT": "Walmart", "COST": "Costco", "TGT": "Target"}
    return {
        "type": "tabs",
        "title": "Valuation multiples of Walmart, Costco and Target",
        "subtitle": "Price to earnings and enterprise value to EBITDA at each fiscal year end, 2020 to 2025",
        "source": FILINGS,
        "note": [FISCAL],
        "tabs": [
            tab("Price to earnings", "line", YEARS, lines(by_ticker(answer["get_price_to_earnings_ratio"], YEARS, 2), names), "multiple"),
            tab("EV to EBITDA", "line", YEARS, lines(by_ticker(answer["get_ev_to_ebitda_ratio"], YEARS, 2), names), "multiple"),
        ],
    }


async def cash_cycle() -> dict:
    indicators = {
        "Cash conversion cycle": "get_cash_conversion_cycle",
        "Days of inventory": "get_days_of_inventory_outstanding",
        "Days of payables": "get_days_of_accounts_payable_outstanding",
    }
    answer = await ask("efficiency", tickers="HD,LOW", indicator=list(indicators.values()), start_date="2019-01-01", limit=-6)
    metrics = []
    for name, indicator in indicators.items():
        values = by_ticker(answer[indicator], YEARS, 1)
        metrics.append({"name": name, "series": [{"name": "HD", "data": values["HD"]}, {"name": "LOW", "data": values["LOW"]}]})
    return {
        "type": "compare",
        "title": "Cash conversion cycle of Home Depot and Lowe's",
        "subtitle": "Days, fiscal years 2020 to 2025",
        "source": f"Company filings via FinancialModelingPrep, {DATA_TO}",
        "note": [
            "The cash conversion cycle is the days of inventory plus the days of receivables, minus the days of payables.",
            FISCAL,
        ],
        "x": YEARS,
        "format": "number",
        "names": {"HD": "Home Depot", "LOW": "Lowe's"},
        "metrics": metrics,
    }


async def airlines() -> dict:
    years = ["2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025"]
    answer = await ask(
        "solvency",
        tickers="DAL,UAL,AAL",
        indicator=["get_ebitda_interest_coverage_ratio", "get_debt_to_assets_ratio"],
        start_date="2018-01-01",
        limit=-8,
    )
    names = {"DAL": "Delta", "UAL": "United", "AAL": "American"}
    return {
        "type": "tabs",
        "title": "Debt burden of Delta, United and American Airlines",
        "subtitle": "EBITDA divided by interest expense, and total debt as a share of total assets, 2018 to 2025",
        "source": f"Company filings via FinancialModelingPrep, {DATA_TO}",
        "tabs": [
            tab("EBITDA interest coverage", "bar", years, lines(by_ticker(answer["get_ebitda_interest_coverage_ratio"], years, 2), names), "multiple"),
            tab("Debt to assets", "line", years, lines(by_ticker(answer["get_debt_to_assets_ratio"], years), names), "percent"),
        ],
    }


async def cost_of_capital() -> dict:
    answer = await ask(
        "cost_of_capital",
        tickers="XOM,CVX",
        indicator="get_weighted_average_cost_of_capital",
        start_date="2020-01-01",
        limit=-6,
    )
    names = {"XOM": "ExxonMobil", "CVX": "Chevron"}
    views = {"WACC": "Weighted Average Cost of Capital", "Cost of equity": "Cost of Equity", "Cost of debt": "Cost of Debt"}
    return {
        "type": "tabs",
        "title": "Cost of capital of ExxonMobil and Chevron",
        "subtitle": "Weighted average cost of capital and its two components, 2020 to 2025",
        "source": FILINGS,
        "note": [
            "The cost of equity is the risk-free rate plus beta times the market risk premium. The cost of debt is the interest expense divided by total debt, before tax. The weights are the market value of equity and total debt.",
        ],
        "tabs": [tab(label, "line", YEARS, lines(by_metric(answer, metric, YEARS), names), "percent") for label, metric in views.items()],
    }


async def dividends() -> dict:
    years = [str(year) for year in range(2016, 2026)]
    answer = await ask("valuation", tickers="JNJ,PG,MCD", indicator="get_dividend_yield", start_date="2015-01-01", limit=-11)
    names = {"JNJ": "J&J", "PG": "P&G", "MCD": "McDonald's"}
    return {
        "type": "line",
        "title": "Dividend yield of Johnson & Johnson, Procter & Gamble and McDonald's",
        "subtitle": "Dividends per share over the year, divided by the share price at the fiscal year end, 2016 to 2025",
        "source": f"Dividends and daily prices via FinancialModelingPrep, {DATA_TO}",
        "x": years,
        "format": "percent",
        "series": lines(by_ticker(answer, years), names),
    }


async def bollinger() -> dict:
    answer = await ask(
        "volatility",
        tickers="MSFT",
        indicator="get_bollinger_bands",
        start_date="2025-10-01",
        sample="weekly",
        limit=0,
    )
    columns = answer["columns"]
    rows = [row for row in answer["rows"] if row[columns.index("ticker")] == "MSFT" and row[0] >= "2026-01-01"]
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    x = [f"{months[int(row[0][5:7]) - 1]} {int(row[0][8:10])}" for row in rows]
    series = [
        {"name": name, "data": [round(row[columns.index(column)], 2) for row in rows]}
        for name, column in {"Close": "Close", "Upper band": "Upper Band", "Middle band": "Middle Band", "Lower band": "Lower Band"}.items()
    ]
    return {
        "type": "line",
        "title": "Microsoft with its Bollinger Bands",
        "subtitle": "Weekly close in US dollars with the 20-day moving average and bands of two standard deviations, 2026",
        "source": PRICES,
        "note": ["The bands are calculated on daily closes. The chart shows the last trading day of each week."],
        "x": x,
        "format": "price",
        "cloud": ["Lower band", "Upper band"],
        "series": series,
    }


async def factors() -> dict:
    answer = await ask(
        "performance",
        tickers="XOM,JPM,NFLX",
        indicator="get_fama_and_french_model",
        start_date="2021-01-01",
        end_date="2025-12-31",
        period="all",
    )
    columns = answer["columns"]
    slopes = {"Market": "Mkt-RF Slope", "Size": "SMB Slope", "Value": "HML Slope", "Profitability": "RMW Slope", "Investment": "CMA Slope"}
    names = {"XOM": "ExxonMobil", "JPM": "JPMorgan Chase", "NFLX": "Netflix"}
    rows = {row[columns.index("ticker")]: row for row in answer["rows"]}
    return {
        "type": "bar",
        "title": "Factor exposures of ExxonMobil, JPMorgan Chase and Netflix",
        "subtitle": "Slopes of the Fama and French five-factor model on daily excess returns, 2021 to 2025",
        "source": "Daily prices via FinancialModelingPrep and the Kenneth French Data Library, data to 31 December 2025",
        "note": [
            "One regression per company over the five years. The share of the daily excess return the five factors explain (R squared) is "
            + ", ".join(f"{rows[ticker][columns.index('R Squared')]:.2f} for {name}" for ticker, name in names.items())
            + ".",
        ],
        "x": list(slopes),
        "format": "ratio",
        "series": [{"name": name, "data": [round(rows[ticker][columns.index(column)], 2) for column in slopes.values()]} for ticker, name in names.items()],
    }


async def overlap() -> dict:
    tickers = ["SPY", "QQQ", "VTI", "SCHD"]
    answer = await ask("etf", tickers=",".join(tickers), indicator="get_overlap")
    rows = {row[0]: row[1:] for row in answer["rows"]}
    return {
        "type": "heatmap",
        "title": "Holdings overlap of four US equity ETFs",
        "subtitle": "Share of each pair's portfolios invested in the same holdings at the same weight",
        "source": "Fund holdings via FinancialModelingPrep, holdings as published on 10 December 2026",
        "note": ["For every pair, the overlap is the sum over the holdings they share of the smaller of the two weights. Two identical funds score 100%."],
        "x": tickers,
        "y": tickers,
        "format": "percent",
        "values": [[round(value, 4) for value in rows[ticker]] for ticker in tickers],
    }


async def government_debt() -> dict:
    countries = ["United States", "Japan", "Italy", "Germany"]
    answer = await ask(
        "government",
        countries=",".join(countries),
        indicator="get_government_debt_to_gdp_ratio",
        start_date="2000-01-01",
        end_date="2024-12-31",
        limit=0,
    )
    columns = answer["columns"]
    return {
        "type": "line",
        "title": "Government debt to GDP",
        "subtitle": "Government debt as a share of gross domestic product, 2000 to 2024",
        "source": "Global Macro Database",
        "x": [row[0] for row in answer["rows"]],
        "format": "percent",
        "series": [{"name": country, "data": [round(row[columns.index(country)], 4) for row in answer["rows"]]} for country in countries],
    }


async def house_prices() -> dict:
    countries = ["United States", "Germany", "Netherlands"]
    answer = await ask(
        "macroeconomics",
        countries=",".join(countries),
        indicator="get_house_prices",
        inflation_adjusted=True,
        start_date="2010-01-01",
        end_date="2026-06-30",
        limit=0,
    )
    columns = answer["columns"]
    return {
        "type": "line",
        "title": "Real house prices",
        "subtitle": "House price index after inflation, quarterly, first quarter of 2010 to second quarter of 2026, 2015 = 100",
        "source": "OECD, Analytical house price indicators, data to the second quarter of 2026",
        "note": ["The real index is the nominal house price index divided by each country's deflator of consumer spending, seasonally adjusted."],
        "x": [f"{row[0][:4]} Q{row[0][5]}" for row in answer["rows"]],
        "format": "number",
        "series": [{"name": country, "data": [round(row[columns.index(country)], 1) for row in answer["rows"]]} for country in countries],
    }


async def main() -> None:
    charts = {
        "gptft-valuation": await valuation(),
        "gptft-cash-cycle": await cash_cycle(),
        "gptft-airlines": await airlines(),
        "gptft-wacc": await cost_of_capital(),
        "gptft-dividends": await dividends(),
        "gptft-bollinger": await bollinger(),
        "gptft-factors": await factors(),
        "gptft-overlap": await overlap(),
        "gptft-debt": await government_debt(),
        "gptft-houses": await house_prices(),
    }
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n", encoding="utf-8")
    print(f"{len(charts)} charts written to {OUTPUT}")


asyncio.run(main())

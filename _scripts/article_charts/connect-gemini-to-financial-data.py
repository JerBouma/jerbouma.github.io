"""The charts of /articles/connect-gemini-to-financial-data.

Writes assets/data/article-charts/connect-gemini-to-financial-data.json and nothing else. Each
chart is the answer of the Finance Toolkit MCP server to the question above it in the article:
the script calls the server's tools in-process, the way an assistant does, and plots what comes
back. The company questions need FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/connect-gemini-to-financial-data.py
"""

import asyncio
import json
import logging
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "connect-gemini-to-financial-data"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

DATA_TO = "data to 10 December 2026"
FILINGS = f"Company filings and daily prices via FinancialModelingPrep, {DATA_TO}"
PRICES = f"Daily prices via FinancialModelingPrep, {DATA_TO}"
YEARS = ["2020", "2021", "2022", "2023", "2024", "2025"]
FISCAL = "Fiscal years are shown as the calendar year they mostly fall in, so fiscal 2026 of a company that closes its books in January counts as 2025."


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


def by_ticker(table: dict, columns: list[str], digits: int = 4) -> dict:
    """A table with a row per ticker as {ticker: [values of the columns]}."""
    position = [table["columns"].index(column) for column in columns]
    return {row[0]: [None if row[i] is None else round(row[i], digits) for i in position] for row in table["rows"]}


def by_date(table: dict, names: dict, digits: int = 4) -> list:
    """A table with a row per date and a column per name as chart series."""
    columns = table["columns"]
    return [{"name": name, "data": [round(row[columns.index(column)], digits) for row in table["rows"]]} for column, name in names.items()]


MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def month(date: str) -> str:
    return f"{MONTHS[int(date[5:7]) - 1]} {date[:4]}"


def lines(values: dict, names: dict) -> list:
    return [{"name": name, "data": values[ticker]} for ticker, name in names.items()]


def tab(label: str, kind: str, x: list, series: list, fmt: str) -> dict:
    return {"label": label, "type": kind, "title": "", "x": x, "format": fmt, "series": series}


async def banks() -> dict:
    answer = await ask(
        "profitability",
        tickers="JPM,BAC,WFC,C",
        indicator=["get_return_on_equity", "get_return_on_assets"],
        start_date="2020-01-01",
        limit=-6,
    )
    names = {"JPM": "JPMorgan Chase", "BAC": "Bank of America", "WFC": "Wells Fargo", "C": "Citigroup"}
    return {
        "type": "tabs",
        "title": "Returns of the four largest US banks",
        "subtitle": "Net income as a share of average equity and of average assets, 2020 to 2025",
        "source": f"Company filings via FinancialModelingPrep, {DATA_TO}",
        "tabs": [
            tab("Return on equity", "line", YEARS, lines(by_ticker(answer["get_return_on_equity"], YEARS), names), "percent"),
            tab("Return on assets", "line", YEARS, lines(by_ticker(answer["get_return_on_assets"], YEARS), names), "percent"),
        ],
    }


async def liquidity() -> dict:
    answer = await ask(
        "liquidity",
        tickers="NKE,LULU,UAA",
        indicator=["get_current_ratio", "get_quick_ratio"],
        start_date="2020-01-01",
        limit=-6,
    )
    names = {"NKE": "Nike", "LULU": "Lululemon", "UAA": "Under Armour"}
    return {
        "type": "tabs",
        "title": "Liquidity of Nike, Lululemon and Under Armour",
        "subtitle": "Current assets, and current assets without inventory, divided by current liabilities, fiscal years 2020 to 2025",
        "source": f"Company filings via FinancialModelingPrep, {DATA_TO}",
        "note": [FISCAL],
        "tabs": [
            tab("Current ratio", "line", YEARS, lines(by_ticker(answer["get_current_ratio"], YEARS, 2), names), "ratio"),
            tab("Quick ratio", "line", YEARS, lines(by_ticker(answer["get_quick_ratio"], YEARS, 2), names), "ratio"),
        ],
    }


async def revenue_growth() -> dict:
    answer = await ask(
        "market_data",
        tickers="NVDA,AMD,INTC",
        indicator="get_income_statement",
        growth=True,
        start_date="2020-01-01",
        show_columns="Revenue",
        limit=-6,
    )
    names = {"NVDA": "Nvidia", "AMD": "AMD", "INTC": "Intel"}
    return {
        "type": "bar",
        "title": "Revenue growth of Nvidia, AMD and Intel",
        "subtitle": "Change in revenue on the fiscal year before, 2020 to 2025",
        "source": f"Company filings via FinancialModelingPrep, {DATA_TO}",
        "note": [FISCAL],
        "x": YEARS,
        "format": "percent",
        "series": lines(by_ticker(answer, YEARS), names),
    }


async def cash_flow_yield() -> dict:
    answer = await ask("solvency", tickers="PFE,MRK,ABBV", indicator="get_free_cash_flow_yield", start_date="2020-01-01", limit=-6)
    names = {"PFE": "Pfizer", "MRK": "Merck", "ABBV": "AbbVie"}
    return {
        "type": "line",
        "title": "Free cash flow yield of Pfizer, Merck and AbbVie",
        "subtitle": "Free cash flow over the year, divided by the market capitalisation at the year end, 2020 to 2025",
        "source": FILINGS,
        "x": YEARS,
        "format": "percent",
        "series": lines(by_ticker(answer, YEARS), names),
    }


async def macd() -> dict:
    answer = await ask(
        "momentum",
        tickers="AAPL",
        indicator="get_moving_average_convergence_divergence",
        start_date="2025-09-01",
        sample="weekly",
        limit=0,
    )
    columns = answer["columns"]
    rows = [row for row in answer["rows"] if row[columns.index("ticker")] == "AAPL" and row[0] >= "2026-01-01"]
    x = [f"{MONTHS[int(row[0][5:7]) - 1]} {int(row[0][8:10])}" for row in rows]
    return {
        "type": "line",
        "title": "MACD of Apple",
        "subtitle": "12-day minus 26-day exponential average of the close in US dollars, with its 9-day signal line, weekly, 2026",
        "source": PRICES,
        "note": ["The lines are calculated on daily closes. The chart shows the last trading day of each week."],
        "x": x,
        "format": "price",
        "series": [
            {"name": name, "data": [round(row[columns.index(column)], 2) for row in rows]}
            for name, column in {"MACD line": "MACD Line", "Signal line": "Signal Line"}.items()
        ],
    }


async def correlations() -> dict:
    tickers = ["SPY", "TLT", "GLD", "USO"]
    answer = await ask(
        "performance",
        tickers=",".join(tickers),
        indicator="get_correlation_matrix",
        start_date="2021-01-01",
        end_date="2025-12-31",
        period="weekly",
    )
    columns = answer["columns"]
    rows = {row[0]: row for row in answer["rows"]}
    labels = {"SPY": "SPY (US shares)", "TLT": "TLT (Treasuries)", "GLD": "GLD (gold)", "USO": "USO (oil)"}
    return {
        "type": "heatmap",
        "title": "Correlation of US shares, Treasuries, gold and oil",
        "subtitle": "Correlation of the weekly returns of four ETFs, 2021 to 2025",
        "source": "Daily prices via FinancialModelingPrep, data to 31 December 2025",
        "note": ["SPY follows the S&P 500, TLT US Treasuries of 20 years and longer, GLD the gold price and USO the price of US crude oil."],
        "x": tickers,
        "y": [labels[ticker] for ticker in tickers],
        "digits": 2,
        "values": [[round(rows[a][columns.index(b)], 2) for b in tickers] for a in tickers],
    }


async def beta() -> dict:
    years = [str(year) for year in range(2019, 2026)]
    answer = await ask("performance", tickers="TSLA,PG,CAT", indicator="get_beta", start_date="2018-01-01", end_date="2025-12-31", limit=-7)
    assert [row[0] for row in answer["rows"]] == years
    return {
        "type": "line",
        "title": "Market beta of Tesla, Caterpillar and Procter & Gamble",
        "subtitle": "Slope of each share's daily returns on those of the S&P 500, per calendar year, 2019 to 2025",
        "source": "Daily prices via FinancialModelingPrep, data to 31 December 2025",
        "x": years,
        "format": "ratio",
        "series": by_date(answer, {"TSLA": "Tesla", "CAT": "Caterpillar", "PG": "Procter & Gamble"}, 2),
    }


async def yield_curve() -> dict:
    answer = await ask(
        "fixed_income",
        indicator="get_yield_curve_spread",
        country="United States",
        start_date="2018-01-01",
        period="monthly",
        limit=0,
    )
    return {
        "type": "line",
        "title": "Slope of the US Treasury yield curve",
        "subtitle": "10-year Treasury yield minus the 2-year and minus the 3-month yield, monthly, January 2018 to December 2026",
        "source": "US Department of the Treasury, daily par yield curve rates, data to 10 December 2026",
        "note": ["Each month shows its last trading day. Below zero the curve is inverted: the short maturity yields more than the 10-year."],
        "x": [month(row[0]) for row in answer["rows"]],
        "format": "percent",
        "series": by_date(answer, {"10Y-2Y": "10-year minus 2-year", "10Y-3M": "10-year minus 3-month"}),
    }


async def gdp_growth() -> dict:
    countries = ["United States", "Germany", "Japan", "United Kingdom"]
    answer = await ask(
        "macroeconomics",
        countries=",".join(countries),
        indicator="get_gross_domestic_product_growth",
        year_over_year=True,
        start_date="2023-01-01",
        end_date="2026-09-30",
        limit=0,
    )
    return {
        "type": "line",
        "title": "Real GDP growth",
        "subtitle": "Change in real gross domestic product on the same quarter a year earlier, first quarter of 2023 to third quarter of 2026",
        "source": "OECD Quarterly National Accounts, Eurostat and the Office for National Statistics, data to the third quarter of 2026",
        "note": ["The United States and Japan come from the OECD, Germany from Eurostat and the United Kingdom from the Office for National Statistics."],
        "x": [f"{row[0][:4]} Q{row[0][5]}" for row in answer["rows"]],
        "format": "percent",
        "series": by_date(answer, {country: country for country in countries}),
    }


async def consumer_confidence() -> dict:
    countries = ["United States", "Germany", "United Kingdom"]
    answer = await ask(
        "macroeconomics",
        countries=",".join(countries),
        indicator="get_consumer_confidence_index",
        start_date="2019-01-01",
        end_date="2026-11-30",
        limit=0,
    )
    return {
        "type": "line",
        "title": "Consumer confidence",
        "subtitle": "OECD consumer confidence index, monthly, January 2019 to November 2026, long-term average = 100",
        "source": "OECD, Composite leading indicators, data to November 2026",
        "note": ["The OECD brings each country's national survey to one scale, with 100 as the long-term average. Above 100 households are more confident than usual, below 100 less."],
        "x": [month(row[0]) for row in answer["rows"]],
        "format": "number",
        "series": by_date(answer, {country: country for country in countries}, 1),
    }


async def main() -> None:
    charts = {
        "gemft-banks": await banks(),
        "gemft-liquidity": await liquidity(),
        "gemft-growth": await revenue_growth(),
        "gemft-fcf-yield": await cash_flow_yield(),
        "gemft-macd": await macd(),
        "gemft-correlation": await correlations(),
        "gemft-beta": await beta(),
        "gemft-curve": await yield_curve(),
        "gemft-gdp": await gdp_growth(),
        "gemft-confidence": await consumer_confidence(),
    }
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n", encoding="utf-8")
    print(f"{len(charts)} charts written to {OUTPUT}")


asyncio.run(main())

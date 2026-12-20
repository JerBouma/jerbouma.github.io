"""The charts of /articles/calculate-beta-and-cost-of-equity.

Writes assets/data/article-charts/calculate-beta-and-cost-of-equity.json and nothing else.
Each chart is the output of the beta and cost of capital calls shown in the article, fetched
through the Finance Toolkit MCP server in-process (the same Toolkit methods the Python code in the
article calls). Needs FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/calculate-beta-and-cost-of-equity.py
"""

import asyncio
import json
import logging
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "calculate-beta-and-cost-of-equity"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PRICES = "Daily share prices and the S&P 500 (SPY) via FinancialModelingPrep, data to 31 December 2025"
FILINGS = ("Company filings and daily share prices via FinancialModelingPrep, 10-year Treasury yields, "
           "equity risk premium of Aswath Damodaran, data to 31 December 2025")
YEARS = [str(year) for year in range(2015, 2026)]
TICKERS = ("KO", "AMZN", "TSLA")
NAMES = {"KO": "Coca-Cola", "AMZN": "Amazon", "TSLA": "Tesla"}


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


def by_date(table: dict) -> dict:
    """{ticker: {date: value}} of a table with a Date column and a column per ticker."""
    columns = table["columns"]
    return {name: {row[0][:4]: row[i] for row in table["rows"]} for i, name in enumerate(columns) if i}


def r4(value):
    return None if value is None else round(value, 4)


async def yearly_beta() -> tuple[dict, dict]:
    """The beta of each calendar year, from that year's daily returns."""
    answer = by_date(await ask("performance", indicator="get_beta", tickers=",".join(TICKERS),
                               start_date="2015-01-01", end_date="2025-12-31"))
    data = {t: [r4(answer[t].get(y)) for y in YEARS] for t in TICKERS}
    chart = {
        "type": "line",
        "title": "Beta of Coca-Cola, Amazon and Tesla",
        "subtitle": "Beta against the S&P 500 from the daily returns of each calendar year, 2015 to 2025",
        "source": PRICES,
        "x": YEARS,
        "format": "ratio",
        "series": [{"name": NAMES[t], "data": data[t]} for t in TICKERS],
        "note": [
            "Beta is the covariance of the stock's daily returns with those of the S&P 500 (the SPY ETF), divided "
            "by the variance of the S&P 500's returns, within each calendar year (the ordinary least squares "
            "beta). A beta of 1 moves with the market, above 1 more than the market and below 1 less.",
        ],
    }
    return chart, data


async def windows(yearly: dict) -> tuple[dict, dict]:
    """The one-year daily beta against the five-year monthly beta, plain and Blume-adjusted."""
    common = {"tickers": ",".join(TICKERS), "start_date": "2010-01-01", "end_date": "2025-12-31",
              "period": "monthly", "rolling": 60, "sample": "yearly"}
    plain = by_date(await ask("performance", indicator="get_beta", **common))
    blume = by_date(await ask("performance", indicator="get_beta", method="blume", **common))
    five = {t: [r4(plain[t].get(y)) for y in YEARS] for t in TICKERS}
    five_blume = {t: [r4(blume[t].get(y)) for y in YEARS] for t in TICKERS}
    chart = {
        "type": "tabs",
        "title": "Beta from one year and from five years of returns",
        "subtitle": "Beta against the S&P 500 at the end of each year, 2015 to 2025",
        "source": PRICES,
        "tabs": [
            {"label": NAMES[t], "type": "line", "title": "", "x": YEARS, "format": "ratio",
             "series": [{"name": "One year, daily", "data": yearly[t]},
                        {"name": "Five years, monthly", "data": five[t]}]}
            for t in TICKERS
        ],
        "note": [
            "One year, daily: the beta of the daily returns within each calendar year. Five years, monthly: the "
            "beta of the 60 monthly returns up to December of each year.",
        ],
    }
    return chart, {"five": five, "blume": five_blume}


async def cost_of_equity() -> tuple[dict, dict]:
    """The cost of equity of the WACC calculation, with its default inputs."""
    answer = await ask("cost_of_capital", indicator="get_weighted_average_cost_of_capital",
                       tickers=",".join(TICKERS), start_date="2015-01-01", end_date="2025-12-31",
                       show_columns="Cost of Equity")
    position = [answer["columns"].index(y) for y in YEARS]
    values = {row[0]: [r4(row[i]) for i in position] for row in answer["rows"]}
    chart = {
        "type": "line",
        "title": "Cost of equity of Coca-Cola, Amazon and Tesla",
        "subtitle": "Risk-free rate plus beta times the equity risk premium, fiscal years 2015 to 2025",
        "source": FILINGS,
        "x": YEARS,
        "format": "percent",
        "series": [{"name": NAMES[t], "data": values[t]} for t in TICKERS],
        "note": [
            "The risk-free rate is the average 10-year US Treasury yield of each year, the beta is that "
            "year's beta from daily returns, and the equity risk premium is Aswath Damodaran's latest total "
            "equity risk premium for the United States, 4.46%, used for every year.",
        ],
    }
    return chart, values


async def steadier(default: dict, blume: dict) -> tuple[dict, dict, dict]:
    """The default cost of equity against one built by hand with the five-year Blume beta."""
    # The yearly average of the daily 10-year yield, the risk-free rate the WACC calculation uses,
    # one year per call so that no answer is cut
    daily = {}
    for year in YEARS:
        treasury = await ask("market_data", indicator="get_treasury_data", tickers="KO", risk_free_rate="10y",
                             start_date=f"{year}-01-01", end_date=f"{year}-12-31", show_columns="Adj Close", limit=0)
        daily[year] = [row[1] for row in treasury["rows"] if row[0][:4] == year]
    risk_free = {year: round(sum(values) / len(values), 4) for year, values in daily.items()}
    premium_table = await ask("market_data", indicator="get_market_risk_premium", tickers="KO", limit=0)
    columns = premium_table["columns"]
    premium = next(row[columns.index("Total Equity Risk Premium")] for row in premium_table["rows"]
                   if row[0] == "United States")
    rf = [risk_free.get(y) for y in YEARS]
    built = {t: [None if b is None or r is None else round(r + b * premium, 4) for r, b in zip(rf, blume[t])]
             for t in TICKERS}
    chart = {
        "type": "tabs",
        "title": "Cost of equity with a one-year and a five-year beta",
        "subtitle": "Risk-free rate plus beta times the equity risk premium of 4.46%, 2015 to 2025",
        "source": FILINGS,
        "tabs": [
            {"label": NAMES[t], "type": "line", "title": "", "x": YEARS, "format": "percent",
             "series": [{"name": "One-year beta", "data": default[t]},
                        {"name": "Five-year Blume beta", "data": built[t]},
                        {"name": "10-year Treasury, yearly average", "data": rf}]}
            for t in TICKERS
        ],
        "note": [
            "One-year beta: the cost of equity of the WACC calculation, with the beta of each fiscal year's "
            "daily returns. Five-year Blume beta: the average 10-year Treasury yield of each year plus the "
            "Blume-adjusted beta of the 60 monthly returns up to December, times the same premium.",
            "The Blume adjustment takes two thirds of the measured beta plus one third, which pulls it towards 1.",
        ],
    }
    r_squared = by_date(await ask("performance", indicator="get_r_squared", tickers=",".join(TICKERS),
                                  start_date="2015-01-01", end_date="2025-12-31"))
    check = {"risk_free": rf, "premium": premium, "built": built,
             "r_squared": {t: [r4(r_squared[t].get(y)) for y in YEARS] for t in TICKERS}}
    r2_chart = {
        "type": "line",
        "title": "Share of daily moves the market explains",
        "subtitle": "R-squared of each stock's daily returns on those of the S&P 500 per calendar year, 2015 to 2025",
        "source": PRICES,
        "x": YEARS,
        "format": "percent",
        "series": [{"name": NAMES[t], "data": check["r_squared"][t]} for t in TICKERS],
        "note": [
            "R-squared is the square of the correlation between the stock's daily returns and those of the S&P 500 "
            "(the SPY ETF) within each calendar year: the share of the variation in the stock's returns that the "
            "market's returns account for.",
        ],
    }
    return chart, check, r2_chart


async def main() -> None:
    yearly_chart, yearly = await yearly_beta()
    window_chart, window = await windows(yearly)
    coe_chart, coe = await cost_of_equity()
    steady_chart, steady, r2_chart = await steadier(coe, window["blume"])
    charts = {
        "betahow-yearly": yearly_chart,
        "betahow-window": window_chart,
        "betahow-r-squared": r2_chart,
        "betahow-cost-of-equity": coe_chart,
        "betahow-steadier": steady_chart,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(f"Wrote {len(charts)} charts to {OUTPUT}")
    print("Yearly beta:", json.dumps(yearly))
    print("Five-year beta:", json.dumps(window))
    print("Cost of equity:", json.dumps(coe))
    print("Steadier:", json.dumps(steady))


if __name__ == "__main__":
    asyncio.run(main())

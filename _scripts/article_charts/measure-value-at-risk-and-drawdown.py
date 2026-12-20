"""The charts of /articles/measure-value-at-risk-and-drawdown.

Writes assets/data/article-charts/measure-value-at-risk-and-drawdown.json and nothing else.
Each chart is the output of the risk calls shown in the article, fetched through the Finance
Toolkit MCP server in-process (the same Toolkit methods the Python code in the article calls).
Needs FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/measure-value-at-risk-and-drawdown.py
"""

import asyncio
import json
import logging
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "measure-value-at-risk-and-drawdown"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PRICES = "Daily prices of NVDA, JNJ, TLT and SPY via FinancialModelingPrep, data to 31 December 2025"
YEARS = [str(year) for year in range(2015, 2026)]
TICKERS = ("NVDA", "JNJ", "TLT")
COLUMNS = TICKERS + ("Benchmark",)
NAMES = {"NVDA": "Nvidia", "JNJ": "Johnson & Johnson", "TLT": "Long Treasuries",
         "Benchmark": "S&P 500"}
COMMON = {"tickers": ",".join(TICKERS), "start_date": "2015-01-01", "end_date": "2025-12-31"}


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


def by_year(table: dict) -> dict:
    """{ticker: [value per year]} of a table with a date column and a column per ticker."""
    columns = table["columns"]
    found = {name: {str(row[0])[:4]: row[i] for row in table["rows"]} for i, name in enumerate(columns) if i}
    return {t: [r4(found[t].get(y)) for y in YEARS] for t in COLUMNS}


def r4(value):
    return None if value is None else round(value, 4)


async def value_at_risk() -> tuple[dict, dict]:
    """The 95% Value at Risk of the daily returns within each calendar year."""
    data = by_year(await ask("risk", indicator="get_value_at_risk", period="yearly", within_period=True, **COMMON))
    chart = {
        "type": "line",
        "title": "Value at Risk of a day",
        "subtitle": "95% Value at Risk of the daily returns within each calendar year, 2015 to 2025",
        "source": PRICES,
        "x": YEARS,
        "format": "percent",
        "series": [{"name": NAMES[t], "data": data[t]} for t in COLUMNS],
        "note": [
            "Historical Value at Risk: the 5th percentile of the daily total returns within each calendar "
            "year, about the 13th worst of some 250 trading days. A day falls below it about once in 20 days.",
            "Long Treasuries is the iShares 20+ Year Treasury Bond ETF (TLT); the S&P 500 is the SPY ETF.",
        ],
    }
    return chart, data


async def shortfall(var: dict) -> tuple[dict, dict]:
    """The 95% Conditional Value at Risk next to the Value at Risk, per asset."""
    data = by_year(await ask("risk", indicator="get_conditional_value_at_risk", period="yearly",
                             within_period=True, **COMMON))
    chart = {
        "type": "tabs",
        "title": "Value at Risk and the average of the worst days",
        "subtitle": "95% Value at Risk and Conditional Value at Risk of the daily returns within each calendar year, 2015 to 2025",
        "source": PRICES,
        "tabs": [
            {"label": NAMES[t], "type": "line", "title": "", "x": YEARS, "format": "percent",
             "series": [{"name": "Value at Risk", "data": var[t]},
                        {"name": "Conditional Value at Risk", "data": data[t]}]}
            for t in COLUMNS
        ],
        "note": [
            "Conditional Value at Risk (also called Expected Shortfall): the average daily return of the days "
            "at or below the 95% Value at Risk within each calendar year, about the 13 worst days of the year.",
        ],
    }
    return chart, data


async def drawdowns() -> tuple[dict, dict]:
    """The decline from the running high since 2015, and the largest decline within each year."""
    path = await ask("market_data", indicator="get_historical_data", transform="drawdown",
                     show_columns="Adj Close", sample="weekly", limit=0, **COMMON)
    columns = path["columns"]
    weeks = [row[0] for row in path["rows"]]
    series = {name: [r4(row[i]) for row in path["rows"]] for i, name in enumerate(columns) if i}
    yearly = by_year(await ask("risk", indicator="get_maximum_drawdown", period="yearly",
                               within_period=True, **COMMON))
    whole = await ask("risk", indicator="get_maximum_drawdown", period="all", **COMMON)
    recovery = await ask("risk", indicator="get_maximum_drawdown_recovery_time", period="all", **COMMON)
    chart = {
        "type": "tabs",
        "title": "Fall from the previous high",
        "subtitle": "Decline of the total return from its previous high, 2015 to 2025",
        "source": PRICES,
        "tabs": [
            {"label": "From the high since 2015", "type": "line", "title": "", "x": weeks, "format": "percent",
             "series": [{"name": NAMES[t], "data": series[t]} for t in COLUMNS]},
            {"label": "Largest fall within each year", "type": "line", "title": "", "x": YEARS,
             "format": "percent", "series": [{"name": NAMES[t], "data": yearly[t]} for t in COLUMNS]},
        ],
        "note": [
            "From the high since 2015: the total return (dividends reinvested) against its highest level since "
            "2 January 2015, at the close of each week. Largest fall within each year: the maximum drawdown of "
            "each calendar year, with the high reset at the start of the year.",
        ],
    }
    check = {"whole": whole, "recovery": recovery, "last": {t: series[t][-1] for t in COLUMNS},
             "yearly": yearly}
    return chart, check


async def portfolio(var: dict) -> tuple[dict, dict]:
    """The Component Value at Risk of an equally weighted portfolio of the three."""
    weights = {t: 1 / 3 for t in TICKERS}
    answer = await ask("risk", indicator="get_component_value_at_risk", weights=weights, **COMMON)
    parts = {row[0]: row[1] for row in answer["rows"]}
    total = parts["Portfolio"]
    share = [round(parts[t] / total, 4) for t in TICKERS]
    chart = {
        "type": "bar",
        "title": "Share of the money and share of the risk",
        "subtitle": "Portfolio of a third in each, share of the 95% Value at Risk of its daily returns, 2015 to 2025",
        "source": PRICES,
        "x": [NAMES[t] for t in TICKERS],
        "format": "percent",
        "series": [{"name": "Share of the money", "data": [round(weights[t], 4) for t in TICKERS]},
                   {"name": "Share of the Value at Risk", "data": share}],
        "note": [
            "Component Value at Risk: each holding's weight times its beta to the portfolio times the "
            "portfolio's 95% Value at Risk, so that the parts add up to the whole. The weights are fixed at a "
            "third each, rebalanced every day.",
        ],
    }
    return chart, {"parts": parts, "share": share}


async def main() -> None:
    var_chart, var = await value_at_risk()
    cvar_chart, cvar = await shortfall(var)
    dd_chart, dd = await drawdowns()
    pf_chart, pf = await portfolio(var)
    i = YEARS.index("2022")
    trap = {
        "type": "tabs",
        "title": "A bad day and a bad year in 2022",
        "subtitle": "S&P 500 and long Treasuries in 2022",
        "source": PRICES,
        "tabs": [
            {"label": "Value at Risk of a day", "type": "bar", "title": "", "x": ["S&P 500", "Long Treasuries"],
             "format": "percent",
             "series": [{"name": "95% Value at Risk", "data": [var["Benchmark"][i], var["TLT"][i]]}]},
            {"label": "Largest fall within the year", "type": "bar", "title": "",
             "x": ["S&P 500", "Long Treasuries"], "format": "percent",
             "series": [{"name": "Maximum drawdown", "data": [dd["yearly"]["Benchmark"][i], dd["yearly"]["TLT"][i]]}]},
        ],
        "note": [
            "Value at Risk of a day: the 95% Value at Risk of the daily returns of 2022. Largest fall within the "
            "year: the maximum drawdown of 2022, from the highest close of the year to the lowest after it.",
        ],
    }
    charts = {
        "varhow-var": var_chart,
        "varhow-cvar": cvar_chart,
        "varhow-drawdown": dd_chart,
        "varhow-portfolio": pf_chart,
        "varhow-2022": trap,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(f"Wrote {len(charts)} charts to {OUTPUT}")
    print("VaR:", json.dumps(var))
    print("CVaR:", json.dumps(cvar))
    print("Drawdown:", json.dumps(dd))
    print("Portfolio:", json.dumps(pf))


if __name__ == "__main__":
    asyncio.run(main())

"""The charts of /articles/build-a-dcf-valuation-in-python.

Writes assets/data/article-charts/build-a-dcf-valuation-in-python.json and nothing else.
Each chart is the output of the model calls shown in the article, fetched through the Finance
Toolkit MCP server in-process (the same Toolkit methods the Python code in the article calls).
Needs FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/build-a-dcf-valuation-in-python.py
"""

import asyncio
import json
import logging
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "build-a-dcf-valuation-in-python"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = ("Financial statements and prices of MSFT, PEP and MCD via FinancialModelingPrep, "
          "valuation by the Finance Toolkit, data to 31 December 2025")
KO_SOURCE = ("Financial statements and prices of KO via FinancialModelingPrep, valuation by the "
             "Finance Toolkit, data to 31 December 2025")
TICKERS = ("MSFT", "PEP", "MCD")
NAMES = {"MSFT": "Microsoft", "PEP": "PepsiCo", "MCD": "McDonald's", "KO": "Coca-Cola"}
DATES = {"start_date": "2016-01-01", "end_date": "2025-12-31"}
COMMON = {"tickers": ",".join(TICKERS), **DATES}
ASSUMPTIONS = {"growth_rate": 0.05, "weighted_average_cost_of_capital": 0.08, "perpetual_growth_rate": 0.025}
YEARS = [str(year) for year in range(2016, 2026)]
RATES = [0.06, 0.07, 0.08, 0.09, 0.10]
TERMINAL = [0.015, 0.025, 0.035]
GROWTH = [0.0, 0.02, 0.04, 0.06, 0.08, 0.10]


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


def r(value, digits=2):
    return None if value is None else round(value, digits)


def valuation_rows(table: dict) -> dict:
    """{ticker: {metric: value}} of an intrinsic valuation answer (ticker, metric, value)."""
    found = {}
    for row in table["rows"]:
        found.setdefault(row[0], {})[row[1]] = row[2]
    return found


async def intrinsic(tickers: str, **assumptions) -> dict:
    answer = await ask("models", indicator="get_intrinsic_valuation", tickers=tickers, **DATES, **assumptions)
    return valuation_rows(answer)


async def share_prices(tickers: str) -> dict:
    """The close of the last trading day of 2025."""
    answer = await ask("market_data", indicator="get_historical_data", tickers=tickers, show_columns="Close",
                       limit=-1, **DATES)
    columns = answer["columns"]
    last = answer["rows"][-1]
    return {name: last[i] for i, name in enumerate(columns) if i}


async def value() -> tuple[dict, dict]:
    """Intrinsic value against the share price, and the split of the enterprise value."""
    found = await intrinsic(",".join(TICKERS), **ASSUMPTIONS)
    price = await share_prices(",".join(TICKERS))
    chart = {
        "type": "tabs",
        "title": "Value per share and where it comes from",
        "subtitle": "Five-year DCF at 5% growth, an 8% discount rate and 2.5% growth after year five",
        "source": SOURCE,
        "tabs": [
            {"label": "Value per share", "type": "bar", "title": "", "x": [NAMES[t] for t in TICKERS],
             "format": "price",
             "series": [{"name": "Intrinsic value", "data": [r(found[t]["Intrinsic Value"]) for t in TICKERS]},
                        {"name": "Share price, end of 2025", "data": [r(price[t]) for t in TICKERS]}]},
            {"label": "Where the value comes from", "type": "bar", "title": "", "x": [NAMES[t] for t in TICKERS],
             "format": "usd",
             "series": [{"name": "Cash flows of the five years",
                         "data": [r(found[t]["Present Value of Cash Flows"], 0) for t in TICKERS]},
                        {"name": "Terminal value", "data": [r(found[t]["Present Value of Terminal Value"], 0)
                                                            for t in TICKERS]}]},
        ],
        "note": [
            "The base is each company's Free Cash Flow to the Firm of its latest fiscal year (Microsoft to June "
            "2025, PepsiCo and McDonald's to December 2025), grown by 5% a year for five years. The terminal "
            "value grows the fifth year's cash flow by 2.5% a year forever. Both are discounted at 8%.",
            "Intrinsic value: the enterprise value plus cash and short-term investments, minus debt, minority "
            "interest and preferred stock, divided by the diluted shares. Both bars of the second tab are "
            "present values, in US dollars.",
        ],
    }
    return chart, {"valuation": found, "price": price}


async def sensitivity(price: float) -> tuple[dict, dict]:
    """PepsiCo's value per share for other discount rates, terminal growth rates and growth rates."""
    grid = {}
    for g in TERMINAL:
        grid[g] = []
        for rate in RATES:
            found = await intrinsic("PEP", growth_rate=0.05, weighted_average_cost_of_capital=rate,
                                    perpetual_growth_rate=g)
            grid[g].append(r(found["PEP"]["Intrinsic Value"]))
    by_growth = []
    for growth in GROWTH:
        found = await intrinsic("PEP", growth_rate=growth, weighted_average_cost_of_capital=0.08,
                                perpetual_growth_rate=0.025)
        by_growth.append(r(found["PEP"]["Intrinsic Value"]))
    chart = {
        "type": "tabs",
        "title": "PepsiCo's value per share under other assumptions",
        "subtitle": "Five-year DCF of PepsiCo, against the share price at the end of 2025",
        "source": SOURCE.replace("MSFT, PEP and MCD", "PEP"),
        "tabs": [
            {"label": "Discount rate", "type": "line", "title": "", "xname": "Discount rate",
             "x": [f"{rate:.0%}" for rate in RATES], "format": "price",
             "series": [{"name": f"{g:.1%} after year five", "data": grid[g]} for g in TERMINAL]
             + [{"name": "Share price", "data": [r(price)] * len(RATES)}]},
            {"label": "Growth in the first five years", "type": "line", "title": "", "xname": "Growth a year",
             "x": [f"{growth:.0%}" for growth in GROWTH], "format": "price",
             "series": [{"name": "Intrinsic value", "data": by_growth},
                        {"name": "Share price", "data": [r(price)] * len(GROWTH)}]},
        ],
        "note": [
            "Discount rate: 5% growth in the first five years and 1.5%, 2.5% or 3.5% growth after them. Growth "
            "in the first five years: an 8% discount rate and 2.5% growth after year five. Every point is one "
            "call of the intrinsic valuation; everything else stays the same.",
        ],
    }
    return chart, {"grid": grid, "by_growth": by_growth}


async def implied() -> tuple[dict, dict]:
    """The growth the share price implies, against the growth of the cash flow over 2016 to 2025."""
    answer = await ask("models", indicator="get_reverse_discounted_cash_flow", weighted_average_cost_of_capital=0.08,
                       perpetual_growth_rate=0.025, **COMMON)
    columns = answer["columns"]
    rows = {row[0]: dict(zip(columns, row)) for row in answer["rows"]}
    flows = await ask("models", indicator="get_free_cash_flow_to_firm", show_columns="Free Cash Flow to Firm",
                      **COMMON)
    history = {}
    for row in flows["rows"]:
        values = dict(zip(flows["columns"][1:], row[1:]))
        history[row[0]] = r((values["2025"] / values["2016"]) ** (1 / 9) - 1, 4)
    chart = {
        "type": "bar",
        "title": "Growth the share price implies",
        "subtitle": "Yearly cash flow growth over five years that makes the DCF value equal the price at the end of 2025",
        "source": SOURCE,
        "x": [NAMES[t] for t in TICKERS],
        "format": "percent",
        "series": [{"name": "Implied by the share price", "data": [r(rows[t]["Implied Growth Rate"], 4)
                                                                  for t in TICKERS]},
                   {"name": "Achieved, 2016 to 2025", "data": [history[t] for t in TICKERS]}],
        "note": [
            "Implied by the share price: the reverse DCF, which solves for the yearly growth of the Free Cash "
            "Flow to the Firm over five years at which the value per share equals the share price, with an 8% "
            "discount rate and 2.5% growth after year five.",
            "Achieved: the compound yearly growth of the Free Cash Flow to the Firm from fiscal 2016 to fiscal "
            "2025, from the Toolkit's free cash flow to firm.",
        ],
    }
    return chart, {"reverse": rows, "history": history}


async def coca_cola() -> tuple[dict, dict]:
    """Coca-Cola: the cash flow every year and the value it gives."""
    flows = await ask("models", indicator="get_free_cash_flow_to_firm", tickers="KO", **DATES)
    lines = {row[1]: dict(zip(flows["columns"][2:], row[2:])) for row in flows["rows"]}
    nopat = [r(lines["Net Operating Profit After Taxes"].get(y), 0) for y in YEARS]
    fcff = [r(lines["Free Cash Flow to Firm"].get(y), 0) for y in YEARS]
    history = await ask("models", indicator="get_intrinsic_valuation", tickers="KO", historical=True,
                        **DATES, **ASSUMPTIONS)
    values = dict(zip(history["columns"][1:], history["rows"][0][1:]))
    prices = await ask("market_data", indicator="get_historical_data", tickers="KO", show_columns="Close",
                       period="yearly", **DATES)
    close = {str(row[0])[:4]: row[1] for row in prices["rows"]}
    chart = {
        "type": "tabs",
        "title": "Coca-Cola's cash flow and the value it gives",
        "subtitle": "Coca-Cola, fiscal years 2016 to 2025",
        "source": KO_SOURCE,
        "tabs": [
            {"label": "Cash flow", "type": "bar", "title": "", "x": YEARS, "format": "usd",
             "series": [{"name": "Operating profit after tax", "data": nopat},
                        {"name": "Free Cash Flow to the Firm", "data": fcff}]},
            {"label": "Value per share", "type": "line", "title": "", "x": YEARS, "format": "price",
             "series": [{"name": "Intrinsic value", "data": [r(values.get(y)) for y in YEARS]},
                        {"name": "Share price", "data": [r(close.get(y)) for y in YEARS]}]},
        ],
        "note": [
            "Operating profit after tax is the NOPAT, the operating income after the effective tax rate. The Free "
            "Cash Flow to the Firm deducts capital spending net of depreciation and the increase in working "
            "capital from it. The low operating profit after tax of 2017 comes from the one-time tax charge of "
            "the US tax reform of December 2017, which raised the effective tax rate of that year.",
            "Value per share: the intrinsic valuation of every year from that year's cash flow, cash, debt and "
            "shares, at 5% growth, an 8% discount rate and 2.5% growth after year five, against the close of "
            "the last trading day of the year.",
        ],
    }
    return chart, {"nopat": nopat, "fcff": fcff, "values": values, "close": close}


async def main() -> None:
    value_chart, valued = await value()
    sens_chart, sens = await sensitivity(valued["price"]["PEP"])
    implied_chart, imp = await implied()
    ko_chart, ko = await coca_cola()
    charts = {
        "dcfhow-value": value_chart,
        "dcfhow-sensitivity": sens_chart,
        "dcfhow-implied": implied_chart,
        "dcfhow-coca-cola": ko_chart,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(f"Wrote {len(charts)} charts to {OUTPUT}")
    print("Valuation:", json.dumps(valued, indent=1))
    print("Sensitivity:", json.dumps(sens))
    print("Implied:", json.dumps(imp, indent=1))
    print("Coca-Cola:", json.dumps(ko))


if __name__ == "__main__":
    asyncio.run(main())

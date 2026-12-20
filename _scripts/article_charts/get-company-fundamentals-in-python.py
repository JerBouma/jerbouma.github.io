"""The charts of /articles/get-company-fundamentals-in-python.

Writes assets/data/article-charts/get-company-fundamentals-in-python.json and nothing else. Each
chart is the output of the statement call shown above it in the article, fetched through the
Finance Toolkit MCP server in-process (the same Toolkit methods the Python code in the article
calls). Needs FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/get-company-fundamentals-in-python.py
"""

import asyncio
import json
import logging
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "get-company-fundamentals-in-python"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

FILINGS = "Company filings via FinancialModelingPrep, fiscal years to 2025, retrieved 20 December 2026"
QUARTERS = "Company filings via FinancialModelingPrep, quarters to the fourth quarter of 2025, retrieved 20 December 2026"
YEARS = ["2021", "2022", "2023", "2024", "2025"]
RANGE = {"start_date": "2021-01-01", "end_date": "2025-12-31"}


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


def rows(table: dict, columns: list[str], key: int = 0, digits: int = 4) -> dict:
    """A table with a row per line item as {line item: [values of the columns]}."""
    position = [table["columns"].index(column) for column in columns]
    return {
        tuple(row[: key + 1]) if key else row[0]: [None if row[i] is None else round(row[i], digits) for i in position]
        for row in table["rows"]
    }


def tab(label: str, kind: str, x: list, series: list, fmt: str) -> dict:
    return {"label": label, "type": kind, "title": "", "x": x, "format": fmt, "series": series}


async def netflix() -> dict:
    """Income statement and its growth: Netflix."""
    lines = "Revenue,Operating Income,Net Income"
    levels = rows(await ask("market_data", tickers="NFLX", indicator="get_income_statement", show_columns=lines, **RANGE), YEARS, digits=0)
    growth = rows(
        await ask("market_data", tickers="NFLX", indicator="get_income_statement", show_columns=lines, growth=True, **RANGE),
        YEARS,
    )
    names = lines.split(",")
    return {
        "type": "tabs",
        "title": "Netflix's income statement",
        "subtitle": "Revenue, operating income and net income per fiscal year, 2021 to 2025",
        "source": FILINGS,
        "tabs": [
            tab("Amounts", "bar", YEARS, [{"name": name, "data": levels[name]} for name in names], "usd"),
            tab("Growth", "bar", YEARS[1:], [{"name": name, "data": growth[name][1:]} for name in names], "percent"),
        ],
        "note": [
            "The growth tab is the change on the year before, which the Toolkit returns with growth=True. "
            "The first year has no growth because the call starts in 2021."
        ],
    }


async def common_size() -> dict:
    """Common-size income statements: Costco against Visa."""
    answer = await ask(
        "market_data",
        tickers="COST,V",
        indicator="get_income_statement",
        show_columns="Gross Profit,Operating Income,Net Income",
        common_size=True,
        **RANGE,
    )
    values = rows(answer, YEARS, key=1)
    metrics = [("Gross Profit", "Gross margin"), ("Operating Income", "Operating margin"), ("Net Income", "Net margin")]
    return {
        "type": "compare",
        "title": "Costco and Visa as a share of revenue",
        "subtitle": "Gross profit, operating income and net income as a share of revenue, fiscal years 2021 to 2025",
        "source": FILINGS,
        "x": YEARS,
        "format": "percent",
        "names": {"COST": "Costco", "V": "Visa"},
        "metrics": [
            {"name": label, "series": [{"name": ticker, "data": values[(ticker, line)]} for ticker in ("COST", "V")]}
            for line, label in metrics
        ],
        "note": [
            "Costco's fiscal year ends around 1 September and Visa's on 30 September; both are shown as the calendar year they mostly fall in."
        ],
    }


async def boeing() -> dict:
    """Balance sheet: Boeing's debt, cash and equity."""
    lines = ["Total Debt", "Cash and Cash Equivalents", "Total Equity"]
    answer = await ask("market_data", tickers="BA", indicator="get_balance_sheet_statement", show_columns=",".join(lines), **RANGE)
    values = rows(answer, YEARS, digits=0)
    labels = {"Total Debt": "Total debt", "Cash and Cash Equivalents": "Cash", "Total Equity": "Total equity"}
    return {
        "type": "bar",
        "title": "Boeing's debt, cash and equity",
        "subtitle": "Balance sheet at each fiscal year end (31 December), 2021 to 2025",
        "source": FILINGS,
        "x": YEARS,
        "format": "usd",
        "series": [{"name": labels[line], "data": values[line]} for line in lines],
        "note": [
            "Total equity includes the small minority interest. Below zero, liabilities were larger than assets, so ratios with equity in them, such as return on equity or debt to equity, lose their meaning."
        ],
    }


async def amazon() -> dict:
    """Cash flow statement: Amazon's operating cash flow, capital expenditure and free cash flow."""
    lines = ["Operating Cash Flow", "Capital Expenditure", "Free Cash Flow", "Net Income"]
    answer = await ask("market_data", tickers="AMZN", indicator="get_cash_flow_statement", show_columns=",".join(lines), **RANGE)
    values = rows(answer, YEARS, digits=0)
    labels = {
        "Operating Cash Flow": "Operating cash flow",
        "Capital Expenditure": "Capital expenditure",
        "Free Cash Flow": "Free cash flow",
        "Net Income": "Net income",
    }
    return {
        "type": "tabs",
        "title": "Amazon's cash flow statement",
        "subtitle": "Per fiscal year (calendar year), 2021 to 2025",
        "source": FILINGS,
        "tabs": [
            tab("Cash flow", "bar", YEARS, [{"name": labels[line], "data": values[line]} for line in lines[:3]], "usd"),
            tab(
                "Free cash flow and net income",
                "line",
                YEARS,
                [{"name": labels[line], "data": values[line]} for line in ("Net Income", "Free Cash Flow")],
                "usd",
            ),
        ],
        "note": [
            "Capital expenditure is money going out, so the statement shows it as a negative number. "
            "Free cash flow is operating cash flow plus that negative number: the cash left after paying for buildings, servers and other equipment."
        ],
    }


async def quarterly() -> dict:
    """Quarterly statements and a trailing twelve-month sum: Netflix."""
    common = {"tickers": "NFLX", "indicator": "get_income_statement", "show_columns": "Revenue", "quarterly": True,
              "start_date": "2023-01-01", "end_date": "2025-12-31"}
    single = await ask("market_data", **common)
    trailing = await ask("market_data", trailing=4, **common)
    # With one ticker and one line item the answer has a row per quarter: [quarter, revenue].
    quarters = [row[0] for row in single["rows"]]
    per_quarter = [round(row[1]) for row in single["rows"]]
    last_four = {row[0]: round(row[1]) for row in trailing["rows"]}
    return {
        "type": "line",
        "title": "Netflix's revenue per quarter and over the last four quarters",
        "subtitle": "Revenue per quarter and the sum of the last four quarters, 2023 to 2025",
        "source": QUARTERS,
        "x": quarters,
        "format": "usd",
        "series": [
            {"name": "Trailing twelve months", "data": [last_four[quarter] for quarter in quarters]},
            {"name": "Per quarter", "data": per_quarter},
        ],
        "note": ["The trailing twelve months sum the quarter and the three before it, which the Toolkit returns with trailing=4."],
    }


async def main() -> None:
    charts = {
        "pyfund-netflix": await netflix(),
        "pyfund-common-size": await common_size(),
        "pyfund-boeing": await boeing(),
        "pyfund-amazon": await amazon(),
        "pyfund-quarterly": await quarterly(),
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(f"Wrote {len(charts)} charts to {OUTPUT}")


if __name__ == "__main__":
    asyncio.run(main())

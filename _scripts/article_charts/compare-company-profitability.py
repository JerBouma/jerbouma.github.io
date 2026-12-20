"""The charts of /articles/compare-company-profitability.

Writes assets/data/article-charts/compare-company-profitability.json and nothing else. Each chart is
the output of the ratio calls shown above it in the article, fetched through the Finance Toolkit
MCP server in-process (the same Toolkit methods the Python code in the article calls). Needs
FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/compare-company-profitability.py
"""

import asyncio
import json
import logging
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "compare-company-profitability"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

FILINGS = "Company filings via FinancialModelingPrep, fiscal years 2016 to 2025, retrieved 20 December 2026"
YEARS = [str(year) for year in range(2016, 2026)]
COLA = {"tickers": "KO,PEP", "start_date": "2016-01-01", "end_date": "2025-12-31"}
# Home Depot and Lowe's close their year at the start of February: fiscal 2025 ends in early 2026.
DIY = {"tickers": "HD,LOW", "start_date": "2016-01-01", "end_date": "2026-03-31"}
NAMES = {"KO": "Coca-Cola", "PEP": "PepsiCo", "HD": "Home Depot", "LOW": "Lowe's"}


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


def by_key(table: dict, keys: int = 1, digits: int = 4) -> dict:
    """{ticker: values} (keys=1) or {(ticker, metric): values} (keys=2) for the YEARS columns."""
    position = [table["columns"].index(year) for year in YEARS]
    return {
        (row[0] if keys == 1 else tuple(row[:keys])): [None if row[i] is None else round(row[i], digits) for i in position]
        for row in table["rows"]
    }


def pair(values: dict, tickers: tuple) -> list:
    return [{"name": ticker, "data": values[ticker]} for ticker in tickers]


def mean(values: list, skip: tuple = ()) -> float:
    kept = [value for year, value in zip(YEARS, values) if year not in skip]
    return round(sum(kept) / len(kept), 4)


async def margins() -> dict:
    """Gross, operating and net margin: Coca-Cola against PepsiCo."""
    answer = await ask("profitability", indicator=["get_gross_margin", "get_operating_margin", "get_net_profit_margin"], **COLA)
    metrics = [("get_gross_margin", "Gross margin"), ("get_operating_margin", "Operating margin"), ("get_net_profit_margin", "Net margin")]
    return {
        "type": "compare",
        "title": "Margins of Coca-Cola and PepsiCo",
        "subtitle": "Gross profit, operating income and net income as a share of revenue, fiscal years 2016 to 2025",
        "source": FILINGS,
        "x": YEARS,
        "format": "percent",
        "names": NAMES,
        "metrics": [{"name": label, "series": pair(by_key(answer[key]), ("KO", "PEP"))} for key, label in metrics],
        "note": [
            "Both companies close their year in late December. Coca-Cola's net margin in 2017 carries a one-time tax charge "
            "from the US tax reform of December 2017, and PepsiCo's in 2018 one-off tax benefits from reorganising its "
            "international operations. The operating margin is before tax and is not affected."
        ],
    }


async def returns() -> tuple[dict, dict]:
    """Return on invested capital and return on equity: Coca-Cola against PepsiCo."""
    answer = await ask("profitability", indicator=["get_return_on_invested_capital", "get_return_on_equity", "get_return_on_assets"], **COLA)
    roic = by_key(answer["get_return_on_invested_capital"])
    roe = by_key(answer["get_return_on_equity"])
    roa = by_key(answer["get_return_on_assets"])
    chart = {
        "type": "compare",
        "title": "Returns on capital of Coca-Cola and PepsiCo",
        "subtitle": "Return on invested capital, return on equity and return on assets, fiscal years 2016 to 2025",
        "source": FILINGS,
        "x": YEARS,
        "format": "percent",
        "names": NAMES,
        "metrics": [
            {"name": "Return on invested capital", "series": pair(roic, ("KO", "PEP"))},
            {"name": "Return on equity", "series": pair(roe, ("KO", "PEP"))},
            {"name": "Return on assets", "series": pair(roa, ("KO", "PEP"))},
        ],
        "note": [
            "Return on invested capital is operating income after tax at the effective tax rate, divided by the average of the "
            "opening and closing equity plus debt; cash is not deducted. Return on equity is net income over the average "
            "shareholders' equity, return on assets net income over average total assets. Coca-Cola's share of the profit "
            "of the bottling companies it holds stakes in is part of its net income but not of its operating income.",
            "Coca-Cola's 2017 and PepsiCo's 2018 carry one-off tax effects, which move both returns because both are after tax.",
        ],
    }
    # The sensitivity check in the article: ten-year averages with and without the two tax years.
    check = {
        ticker: {
            "roic_all": mean(roic[ticker]),
            "roic_without_2017_2018": mean(roic[ticker], ("2017", "2018")),
            "roe_all": mean(roe[ticker]),
            "roe_without_2017_2018": mean(roe[ticker], ("2017", "2018")),
        }
        for ticker in ("KO", "PEP")
    }
    return chart, check


async def dupont() -> dict:
    """The three-step DuPont analysis: Coca-Cola against PepsiCo."""
    answer = await ask("quality_models", indicator="get_dupont_analysis", **COLA)
    values = by_key(answer, keys=2)
    parts = [
        ("Net Profit Margin", "Net margin", "percent"),
        ("Asset Turnover", "Asset turnover", "ratio"),
        ("Equity Multiplier", "Equity multiplier", "ratio"),
        ("Return on Equity", "Return on equity", "percent"),
    ]
    return {
        "type": "tabs",
        "title": "Return on equity of Coca-Cola and PepsiCo in three parts",
        "subtitle": "Net margin × asset turnover × equity multiplier = return on equity, fiscal years 2016 to 2025",
        "source": FILINGS,
        "tabs": [
            {
                "label": label,
                "type": "line",
                "title": "",
                "x": YEARS,
                "format": fmt,
                "series": [{"name": NAMES[ticker], "data": values[(ticker, part)]} for ticker in ("KO", "PEP")],
            }
            for part, label, fmt in parts
        ],
        "note": [
            "Asset turnover is revenue over average total assets: the sales each dollar of assets brings in. The equity "
            "multiplier is average total assets over average equity: the higher it is, the more of the assets is paid for "
            "with debt and other liabilities. The three parts multiply into the return on equity of the last tab.",
        ],
    }


async def home_improvement() -> tuple[dict, dict]:
    """Home Depot against Lowe's: equity, return on invested capital, return on equity and return on assets."""
    answer = await ask("profitability", indicator=["get_return_on_invested_capital", "get_return_on_equity", "get_return_on_assets", "get_operating_margin"], **DIY)
    sheet = await ask("market_data", indicator="get_balance_sheet_statement", show_columns="Total Equity,Total Debt", **DIY)
    equity = by_key(sheet, keys=2, digits=0)
    roic = by_key(answer["get_return_on_invested_capital"])
    roa = by_key(answer["get_return_on_assets"])
    chart = {
        "type": "tabs",
        "title": "Home Depot and Lowe's: equity and returns",
        "subtitle": "Total equity at each fiscal year end, return on invested capital and return on assets, fiscal years 2016 to 2025",
        "source": FILINGS,
        "tabs": [
            {"label": "Total equity", "type": "bar", "title": "", "x": YEARS, "format": "usd",
             "series": [{"name": NAMES[t], "data": equity[(t, "Total Equity")]} for t in ("HD", "LOW")]},
            {"label": "Return on invested capital", "type": "line", "title": "", "x": YEARS, "format": "percent",
             "series": [{"name": NAMES[t], "data": roic[t]} for t in ("HD", "LOW")]},
            {"label": "Return on assets", "type": "line", "title": "", "x": YEARS, "format": "percent",
             "series": [{"name": NAMES[t], "data": roa[t]} for t in ("HD", "LOW")]},
        ],
        "note": [
            "Both companies close their year around the start of February, so fiscal 2025 ended in early 2026 and the "
            "call runs to 31 March 2026. The Toolkit shows each fiscal year as the calendar year it mostly falls in.",
            "Return on equity is left out: with equity close to zero or below it, the ratio swings between large positive "
            "and negative values that say nothing about the business. Return on assets is net income over average total assets.",
        ],
    }
    extra = {
        "roe": by_key(answer["get_return_on_equity"]),
        "operating_margin": by_key(answer["get_operating_margin"]),
        "total_debt": {t: equity[(t, "Total Debt")] for t in ("HD", "LOW")},
    }
    return chart, extra


async def main() -> None:
    returns_chart, check = await returns()
    diy_chart, diy_extra = await home_improvement()
    charts = {
        "cprof-margins": await margins(),
        "cprof-returns": returns_chart,
        "cprof-dupont": await dupont(),
        "cprof-home-improvement": diy_chart,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(f"Wrote {len(charts)} charts to {OUTPUT}")
    print("Sensitivity check:", json.dumps(check))
    print("Home Depot and Lowe's:", json.dumps(diy_extra))


if __name__ == "__main__":
    asyncio.run(main())

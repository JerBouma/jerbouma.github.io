"""The charts of /articles/track-a-dividend-portfolio.

Writes assets/data/article-charts/track-a-dividend-portfolio.json and nothing else.
Each chart is the output of the valuation calls shown in the article, fetched through the Finance
Toolkit MCP server in-process (the same toolkit.ratios methods the Python code in the article calls).
Needs FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/track-a-dividend-portfolio.py
"""

import asyncio
import json
import logging
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "track-a-dividend-portfolio"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

TICKERS = "KO,PEP,JNJ,VZ,MMM,INTC"
NAMES = {"KO": "Coca-Cola", "PEP": "PepsiCo", "JNJ": "Johnson & Johnson", "VZ": "Verizon", "MMM": "3M",
         "INTC": "Intel"}
RANGE = {"start_date": "2015-01-01", "end_date": "2025-12-31", "benchmark_ticker": "None", "limit": 0}
SOURCE = "Company filings and dividend history via FinancialModelingPrep, fiscal years, data to 31 December 2025"


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


async def ratio(indicator: str, tickers: str = TICKERS, **arguments) -> dict[str, dict[str, float]]:
    """A ratio per ticker and year: {ticker: {year: value}}."""
    answer = await ask("valuation", indicator=indicator, tickers=tickers, **{**RANGE, **arguments})
    years = answer["columns"][1:]
    return {row[0]: dict(zip(years, row[1:])) for row in answer["rows"]}


def r4(value):
    return None if value is None else round(value, 4) + 0.0


def line(title: str, label: str, data: dict, tickers: list[str], years: list[str], **extra) -> dict:
    return {
        "type": "line",
        "label": label,
        "title": title,
        "x": years,
        "format": "percent",
        "series": [{"name": NAMES[t], "data": [r4(data[t].get(y)) for y in years]} for t in tickers],
        **extra,
    }


async def main() -> None:
    charts, checks = {}, {}
    years = [str(y) for y in range(2015, 2026)]

    # 1. The yield of each holding, and of the six together with an equal amount in each
    dividend_yield = await ratio("get_dividend_yield")
    charts["divhow-yield"] = {
        "type": "tabs",
        "title": "Dividend yield of six US dividend payers",
        "subtitle": "Dividends paid over the fiscal year as a share of the year-end share price, 2015 to 2025",
        "source": SOURCE,
        "note": [
            "The dividends are those with an ex-dividend date in the fiscal year, adjusted for splits, and the price is "
            "the close on the last trading day of that year. All six companies have fiscal years that end in or close "
            "to December.",
            "Intel paid its last dividend in 2024, so its 2025 yield is zero. 3M spun off its health care business, "
            "Solventum, in April 2024, and cut its dividend at the same time.",
        ],
        "tabs": [
            line("Dividend yield, steady payers", "Coca-Cola, PepsiCo, J&J", dividend_yield, ["KO", "PEP", "JNJ"], years),
            line("Dividend yield, the highest yields", "Verizon, 3M, Intel", dividend_yield, ["VZ", "MMM", "INTC"], years,
                 markers=[{"x": "2023", "label": "Intel cut"}, {"x": "2024", "label": "3M cut"}]),
        ],
    }
    checks["yield"] = {t: {y: dividend_yield[t][y] for y in ("2022", "2023", "2024", "2025")} for t in dividend_yield}
    checks["equal-weighted yield"] = {y: round(sum(dividend_yield[t][y] for t in dividend_yield) / 6, 4)
                                      for y in years}

    # 2. Can they afford it: the payout of earnings and of free cash flow
    payout = await ratio("get_dividend_payout_ratio")
    cash_payout = await ratio("get_free_cash_flow_payout_ratio")
    tabs = []
    for ticker in ("KO", "PEP", "JNJ", "VZ"):
        tabs.append({
            "type": "line",
            "label": NAMES[ticker],
            "title": f"Dividends as a share of profit and of free cash flow, {NAMES[ticker]}",
            "x": years,
            "format": "percent",
            "series": [
                {"name": "Share of net income", "data": [r4(payout[ticker][y]) for y in years]},
                {"name": "Share of free cash flow", "data": [r4(cash_payout[ticker][y]) for y in years]},
            ],
            "markers": [{"x": "2017", "label": "Tax reform"}],
        })
    charts["divhow-payout"] = {
        "type": "tabs",
        "title": "Dividends as a share of profit and of free cash flow",
        "subtitle": "Dividends paid divided by net income and by free cash flow, fiscal years 2015 to 2025",
        "source": SOURCE,
        "note": [
            "Free cash flow is the cash flow from operations minus capital expenditure. Above 100% the company paid more "
            "in dividends than it earned or than the cash it had left after investing that year.",
            "The one-off tax charges of the US tax reform of December 2017 cut net income that year, which sends the "
            "payout of Coca-Cola and Johnson & Johnson far off the scale in 2017. Coca-Cola's cash flow in 2024 includes "
            "a 6.0 billion dollar deposit with the IRS over a tax dispute, and in 2025 a 6.1 billion dollar payment for "
            "its fairlife acquisition.",
        ],
        "tabs": tabs,
    }
    checks["payout"] = {t: payout[t] for t in payout}
    checks["cash payout"] = {t: cash_payout[t] for t in cash_payout}
    for t in ("KO", "PEP", "JNJ", "VZ"):
        values = [payout[t][y] for y in years]
        without = [payout[t][y] for y in years if y != "2017"]
        cash = [cash_payout[t][y] for y in years if cash_payout[t][y] is not None]
        checks[f"{t} median payout"] = {
            "all": round(sorted(values)[len(values) // 2], 4),
            "mean all": round(sum(values) / len(values), 4),
            "mean without 2017": round(sum(without) / len(without), 4),
            "cash mean": round(sum(cash) / len(cash), 4),
        }

    # 3. Is it growing: five-year dividend growth per year, and the streak
    growth = await ratio("get_dividend_growth", years=5, start_date="2010-01-01")
    growth_one = await ratio("get_dividend_growth", start_date="2014-01-01")
    order = ["PEP", "JNJ", "KO", "VZ", "MMM", "INTC"]
    charts["divhow-growth"] = {
        "type": "tabs",
        "title": "Growth of the dividend per share",
        "subtitle": "Change in the dividend per share paid over the fiscal year, 2015 to 2025",
        "source": SOURCE,
        "note": [
            "The five-year growth is the yearly growth rate compounded over the five years to 2025, from the dividends "
            "paid in 2020 to those paid in 2025. Intel paid nothing in 2025, so its five-year growth is a fall of 100%.",
            "3M's dividend fell in 2024 when it reset the dividend after spinning off Solventum, its health care business.",
        ],
        "tabs": [
            {
                "type": "bar",
                "label": "Five years to 2025",
                "title": "Growth of the dividend per share over five years",
                "x": [NAMES[t] for t in order],
                "format": "percent",
                "series": [{"name": "Growth per year, 2020 to 2025", "data": [r4(growth[t]["2025"]) for t in order]}],
            },
            line("Growth of the dividend per share, every year", "Every year", growth_one, ["PEP", "KO", "VZ"],
                 years[1:]),
        ],
    }
    checks["growth 5y"] = {t: growth[t]["2025"] for t in order}
    checks["growth 1y"] = growth_one
    streak = await ratio("get_dividend_growth", tickers="KO,PEP,JNJ,VZ", method="streak", start_date="1950-01-01",
                         limit=-1)
    checks["streak 2025"] = streak

    # 4. Did the numbers warn before the cut: Intel and 3M
    warn_years = [str(y) for y in range(2018, 2026)]
    events = await ask("valuation", indicator="get_dividend_events", method="omission", tickers="INTC,MMM",
                       start_date="2022-01-01", end_date="2025-12-31", benchmark_ticker="None", limit=0)
    checks["omissions"] = [row for row in events["rows"] if any(row[1:])]
    charts["divhow-warning"] = {
        "type": "tabs",
        "title": "Intel and 3M before their dividend cuts",
        "subtitle": "Dividends paid as a share of net income and of free cash flow, fiscal years 2018 to 2025",
        "source": SOURCE,
        "note": [
            "Intel cut its quarterly dividend by about two thirds in February 2023 and stopped paying it from the end of "
            "2024. 3M halved its dividend in 2024, after the spin-off of Solventum.",
            "A year with a loss gives a negative payout of net income, as for 3M in 2023 and Intel in 2024. A year with "
            "negative free cash flow gives no ratio at all, as for Intel from 2022.",
        ],
        "tabs": [
            {
                "type": "line",
                "label": "Share of net income",
                "title": "Dividends as a share of net income",
                "x": warn_years,
                "format": "percent",
                "series": [{"name": NAMES[t], "data": [r4(payout[t].get(y)) for y in warn_years]} for t in ("INTC", "MMM")],
                "markers": [{"x": "2023", "label": "Intel cut"}, {"x": "2024", "label": "3M cut"}],
            },
            {
                "type": "line",
                "label": "Share of free cash flow",
                "title": "Dividends as a share of free cash flow",
                "x": warn_years,
                "format": "percent",
                "series": [{"name": NAMES[t], "data": [r4(cash_payout[t].get(y)) for y in warn_years]}
                           for t in ("INTC", "MMM")],
                "markers": [{"x": "2023", "label": "Intel cut"}, {"x": "2024", "label": "3M cut"}],
            },
        ],
    }

    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(json.dumps(checks, indent=1, default=str))


if __name__ == "__main__":
    asyncio.run(main())

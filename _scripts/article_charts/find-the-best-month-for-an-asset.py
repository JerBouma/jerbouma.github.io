"""The charts of /articles/find-the-best-month-for-an-asset.

Writes assets/data/article-charts/find-the-best-month-for-an-asset.json and nothing else.
Each chart is the output of the momentum and market_data calls behind the article's examples, fetched through
the Finance Toolkit MCP server in-process (the same toolkit.technicals methods the Python code in the article
calls). Needs FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/find-the-best-month-for-an-asset.py
"""

import asyncio
import json
import logging
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "find-the-best-month-for-an-asset"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

TICKERS = ["SPY", "GLD", "TLT"]
NAMES = {"SPY": "S&P 500", "GLD": "Gold", "TLT": "Long Treasuries"}
RANGE = {"tickers": ",".join(TICKERS), "benchmark_ticker": "None", "limit": 0}
FULL = {"start_date": "2005-01-01", "end_date": "2025-12-31"}
SOURCE = "Prices of SPY, GLD and TLT adjusted for dividends via FinancialModelingPrep, data to 31 December 2025"
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]
SHORT = [m[:3] for m in MONTHS]
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
ETF_NOTE = ("SPY tracks the S&P 500, GLD holds gold bullion and TLT holds US Treasury bonds with more than 20 years "
            "to maturity. GLD started trading in November 2004, so every example starts in January 2005.")


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


def table(answer: dict) -> dict[tuple[str, str], dict[str, float]]:
    """A long table (label, ticker, statistics...) as {(label, ticker): {statistic: value}}."""
    columns = answer["columns"]
    return {(row[0], row[1]): dict(zip(columns[2:], row[2:])) for row in answer["rows"]}


async def seasonality(frequency: str = "month", **dates) -> dict:
    return table(await ask("momentum", indicator="get_seasonality", frequency=frequency, **RANGE, **(dates or FULL)))


def r5(value):
    return None if value is None else round(value, 5) + 0.0


async def main() -> None:
    charts, checks = {}, {}

    # The ordinary month: the average of every monthly return, from the monthly closes
    monthly = await ask("market_data", indicator="get_historical_data", period="monthly", show_columns="Return",
                        start_date="2004-12-01", end_date="2025-12-31", **{**RANGE})
    columns = monthly["columns"]
    returns = {t: {row[0]: row[columns.index(t)] for row in monthly["rows"] if row[columns.index(t)] is not None}
               for t in TICKERS}
    ordinary = {t: sum(v.values()) / len(v) for t, v in returns.items()}
    checks["ordinary month"] = {t: round(v, 5) for t, v in ordinary.items()}
    checks["month count"] = {t: len(v) for t, v in returns.items()}

    # 1. The average and the median return per calendar month
    months = await seasonality()
    tabs = []
    for t in TICKERS:
        tabs.append({
            "type": "bar",
            "label": NAMES[t],
            "title": f"Return per calendar month, {NAMES[t]}",
            "x": SHORT,
            "format": "percent",
            "series": [
                {"name": "Average", "data": [r5(months[(m, t)]["Average Return"]) for m in MONTHS]},
                {"name": "Median", "data": [r5(months[(m, t)]["Median Return"]) for m in MONTHS]},
            ],
        })
    charts["bestm-months"] = {
        "type": "tabs",
        "title": "Return per calendar month",
        "subtitle": "Average and median monthly return, total return, January 2005 to December 2025",
        "source": SOURCE,
        "note": [
            ETF_NOTE,
            "Each month has 21 returns, one per year, from the last close of the month before to the last close of "
            "the month. The median is the middle one of the 21, which a single very good or very bad year can't move.",
            f"For comparison, the average of all 252 months was {ordinary['SPY'] * 100:.1f}% for SPY, "
            f"{ordinary['GLD'] * 100:.1f}% for GLD and {ordinary['TLT'] * 100:.1f}% for TLT.",
        ],
        "tabs": tabs,
    }
    checks["months"] = {t: {m: months[(m, t)] for m in MONTHS} for t in TICKERS}

    # 2. How often the month was a gain, and gold's January year by year
    gold_january = {d[:4]: v for d, v in returns["GLD"].items() if d.endswith("-01")}
    charts["bestm-often"] = {
        "type": "tabs",
        "title": "How often a month was a gain",
        "subtitle": "Share of the 21 years from 2005 to 2025 in which the month had a positive return",
        "source": SOURCE,
        "note": [
            ETF_NOTE,
            "The hit rate is the share of the 21 years in which the month's return was above zero. Half of the years "
            "is what a coin toss would give.",
        ],
        "tabs": [
            {
                "type": "bar",
                "label": "Every month",
                "title": "Share of years in which the month was a gain",
                "x": SHORT,
                "format": "percent",
                "series": [{"name": NAMES[t], "data": [r5(months[(m, t)]["Hit Rate"]) for m in MONTHS]}
                           for t in TICKERS],
            },
            {
                "type": "bar",
                "label": "Gold, every January",
                "title": "Gold's return in every January",
                "x": list(gold_january),
                "format": "percent",
                "series": [{"name": "Gold (GLD), January", "data": [r5(v) for v in gold_january.values()]}],
            },
        ],
    }
    checks["gold january"] = gold_january
    checks["gold january losses"] = [y for y, v in gold_january.items() if v < 0]

    # 3. The day of the week
    days = table(await ask("momentum", indicator="get_calendar_effects", effect="day_of_week", **RANGE, **FULL))
    charts["bestm-weekdays"] = {
        "type": "bar",
        "title": "Average return per day of the week",
        "subtitle": "Average daily return, total return, January 2005 to December 2025",
        "source": SOURCE,
        "note": [
            ETF_NOTE,
            "A Monday's return runs from Friday's close to Monday's close, so it holds the weekend. Each weekday has "
            "between about 990 and 1,090 returns.",
            "The test of whether all five weekdays share one average gave p-values of "
            + ", ".join(f"{days[('Equal Means', t)]['p-Value']:.2f} for {t}" for t in TICKERS)
            + ", with Newey-West standard errors. Below 0.05 is the usual line for a real difference.",
        ],
        "x": WEEKDAYS,
        "format": "percent",
        "series": [{"name": NAMES[t], "data": [r5(days[(d, t)]["Average Return"]) for d in WEEKDAYS]}
                   for t in TICKERS],
    }
    checks["weekdays"] = {" ".join(k): v for k, v in days.items()}

    # 4. The turn of the month and the day before a holiday
    turn = table(await ask("momentum", indicator="get_calendar_effects", effect="turn_of_month", **RANGE, **FULL))
    holiday = table(await ask("momentum", indicator="get_calendar_effects", effect="pre_holiday", **RANGE, **FULL))
    names = [NAMES[t] for t in TICKERS]
    charts["bestm-turn"] = {
        "type": "tabs",
        "title": "The turn of the month and the day before a holiday",
        "subtitle": "Average daily return on the marked days and on all other days, January 2005 to December 2025",
        "source": SOURCE,
        "note": [
            ETF_NOTE,
            "The turn of the month is the last trading day of a month and the first three of the next. A pre-holiday "
            "day is the last trading day before a day on which the US market was closed on a weekday.",
            "The p-values of the difference between the marked days and the other days, with Newey-West standard "
            "errors: turn of the month "
            + ", ".join(f"{turn[('Difference', t)]['p-Value']:.2f} ({t})" for t in TICKERS)
            + "; before a holiday "
            + ", ".join(f"{holiday[('Difference', t)]['p-Value']:.2f} ({t})" for t in TICKERS)
            + ".",
        ],
        "tabs": [
            {
                "type": "bar",
                "label": "Turn of the month",
                "title": "The four days around the turn of the month",
                "x": names,
                "format": "percent",
                "series": [
                    {"name": "Turn of the month", "data": [r5(turn[("Turn of Month", t)]["Average Return"]) for t in TICKERS]},
                    {"name": "Other days", "data": [r5(turn[("Other Days", t)]["Average Return"]) for t in TICKERS]},
                ],
            },
            {
                "type": "bar",
                "label": "Before a holiday",
                "title": "The trading day before a holiday",
                "x": names,
                "format": "percent",
                "series": [
                    {"name": "Day before a holiday", "data": [r5(holiday[("Pre-Holiday", t)]["Average Return"]) for t in TICKERS]},
                    {"name": "Other days", "data": [r5(holiday[("Other Days", t)]["Average Return"]) for t in TICKERS]},
                ],
            },
        ],
    }
    checks["turn"] = {" ".join(k): v for k, v in turn.items()}
    checks["holiday"] = {" ".join(k): v for k, v in holiday.items()}

    # 5. Where it misleads: the same months in the two halves of the period
    first = await seasonality(start_date="2005-01-01", end_date="2015-12-31")
    second = await seasonality(start_date="2016-01-01", end_date="2025-12-31")
    tabs = []
    for t in TICKERS:
        tabs.append({
            "type": "bar",
            "label": NAMES[t],
            "title": f"Average return per calendar month in two periods, {NAMES[t]}",
            "x": SHORT,
            "format": "percent",
            "series": [
                {"name": "2005 to 2015", "data": [r5(first[(m, t)]["Average Return"]) for m in MONTHS]},
                {"name": "2016 to 2025", "data": [r5(second[(m, t)]["Average Return"]) for m in MONTHS]},
            ],
        })
    charts["bestm-halves"] = {
        "type": "tabs",
        "title": "The same months in two periods",
        "subtitle": "Average monthly return, total return, 2005 to 2015 and 2016 to 2025",
        "source": SOURCE,
        "note": [
            ETF_NOTE,
            "The first period has 11 returns per month and the second 10.",
        ],
        "tabs": tabs,
    }
    checks["best first"] = {t: max(MONTHS, key=lambda m: first[(m, t)]["Average Return"]) for t in TICKERS}
    checks["best second"] = {t: max(MONTHS, key=lambda m: second[(m, t)]["Average Return"]) for t in TICKERS}
    checks["strong cells"] = [(m, t, months[(m, t)]["t-Statistic"]) for m in MONTHS for t in TICKERS
                              if abs(months[(m, t)]["t-Statistic"]) >= 2]
    checks["tlt october"] = {d[:4]: v for d, v in returns["TLT"].items() if d.endswith("-10")}

    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(json.dumps(checks, indent=1, default=str))


if __name__ == "__main__":
    asyncio.run(main())

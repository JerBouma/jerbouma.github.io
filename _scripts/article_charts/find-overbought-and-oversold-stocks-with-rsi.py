"""The charts of /articles/find-overbought-and-oversold-stocks-with-rsi.

Writes assets/data/article-charts/find-overbought-and-oversold-stocks-with-rsi.json and nothing else.
Each chart is the output of the momentum calls shown in the article, fetched through the Finance
Toolkit MCP server in-process (the same Toolkit methods the Python code in the article calls).
Needs FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/find-overbought-and-oversold-stocks-with-rsi.py
"""

import asyncio
import json
import logging
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "find-overbought-and-oversold-stocks-with-rsi"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PRICES = "Daily prices of NVDA, KO and SPY via FinancialModelingPrep, data to 31 December 2025"
WIDE = "Daily prices of ten large US companies and SPY via FinancialModelingPrep, data to 31 December 2025"
TICKERS = ("NVDA", "KO", "SPY")
NAMES = {"NVDA": "Nvidia", "KO": "Coca-Cola", "SPY": "S&P 500", "AAPL": "Apple", "MSFT": "Microsoft",
         "AMZN": "Amazon", "JPM": "JPMorgan Chase", "JNJ": "Johnson & Johnson", "PG": "Procter & Gamble",
         "XOM": "Exxon Mobil", "WMT": "Walmart"}
WIDE_TICKERS = ("AAPL", "MSFT", "NVDA", "AMZN", "JPM", "JNJ", "KO", "PG", "XOM", "WMT", "SPY")
COMMON = {"tickers": ",".join(TICKERS), "benchmark_ticker": "None", "start_date": "2015-01-01",
          "end_date": "2025-12-31"}
ZONES = [{"from": 70, "to": 100, "label": "Overbought", "tone": "mid"},
         {"from": 0, "to": 30, "label": "Oversold", "tone": "mid"}]
SIGNALS = ["RSI Overbought", "RSI Oversold", "MACD Crossover", "Moving Average Crossover",
           "Upper Bollinger Band", "Lower Bollinger Band", "New High/Low"]
SIGNAL_NAMES = {"RSI Overbought": "RSI above 70", "RSI Oversold": "RSI below 30", "MACD Crossover": "MACD cross",
                "Moving Average Crossover": "50/200-day cross", "Upper Bollinger Band": "Upper Bollinger Band",
                "Lower Bollinger Band": "Lower Bollinger Band", "New High/Low": "52-week high or low"}


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


def r4(value):
    return None if value is None else round(value, 4)


def rows_by_ticker(table: dict) -> dict:
    """{ticker: {column: value}} of a summary table with a row per ticker."""
    return {row[0]: dict(zip(table["columns"], row)) for row in table["rows"]}


async def rsi_2025() -> tuple[dict, dict]:
    """The 14-day RSI on every trading day of 2025."""
    answer = await ask("momentum", indicator="get_relative_strength_index", limit=0, **COMMON)
    columns = answer["columns"]
    rows = [row for row in answer["rows"] if str(row[0]) >= "2025-01-01"]
    days = [str(row[0])[:10] for row in rows]
    series = {name: [None if row[i] is None else round(row[i], 1) for row in rows]
              for i, name in enumerate(columns) if i}
    chart = {
        "type": "tabs",
        "title": "Relative Strength Index",
        "subtitle": "14-day RSI of the daily closes, 2025",
        "source": PRICES,
        "tabs": [
            {"label": NAMES[t], "type": "line", "title": "", "x": days, "format": "number",
             "series": [{"name": "RSI", "data": series[t]}], "zones": ZONES,
             "markers": [{"x": "2025-04-02", "label": "Tariffs"}]}
            for t in TICKERS
        ],
        "note": [
            "Wilder's RSI: the average daily gain against the average daily loss over 14 trading days, smoothed "
            "as he proposed, on a scale of 0 to 100, on the closes adjusted for dividends and splits. Above 70 "
            "is read as overbought and below 30 as oversold.",
            "The S&P 500 is the SPY ETF.",
        ],
    }
    check = {t: {"above 70": sum(1 for v in series[t] if v is not None and v > 70),
                 "below 30": sum(1 for v in series[t] if v is not None and v < 30),
                 "min": min(v for v in series[t] if v is not None)} for t in TICKERS}
    return chart, check


async def history() -> tuple[dict, dict, dict]:
    """How often the RSI was in each zone from 2015 to 2025, and the returns after a crossing."""
    summary = rows_by_ticker(await ask("momentum", indicator="get_indicator_summary", below=30, above=70,
                                       forward_periods=[21], **COMMON))
    share_above = [r4(summary[t]["Periods Above"] / summary[t]["Observations"]) for t in TICKERS]
    share_below = [r4(summary[t]["Periods Below"] / summary[t]["Observations"]) for t in TICKERS]
    zones = {
        "type": "tabs",
        "title": "Time spent overbought and oversold",
        "subtitle": "Share of trading days with the 14-day RSI above 70 or below 30, 2015 to 2025",
        "source": PRICES,
        "tabs": [
            {"label": "Share of days", "type": "bar", "title": "", "x": [NAMES[t] for t in TICKERS],
             "format": "percent",
             "series": [{"name": "RSI above 70", "data": share_above},
                        {"name": "RSI below 30", "data": share_below}]},
            {"label": "End of 2025 against its history", "type": "bar", "title": "",
             "x": [NAMES[t] for t in TICKERS], "format": "percent",
             "series": [{"name": "Share of days with a lower RSI",
                         "data": [r4(summary[t]["Percentile"]) for t in TICKERS]}]},
        ],
        "note": [
            "Share of days: the trading days from January 2015 to December 2025 on which the RSI closed above 70 "
            "or below 30. End of 2025 against its history: the share of the days since January 2015 with an RSI "
            "at or below the one of 31 December 2025.",
        ],
    }
    after = {
        "type": "bar",
        "title": "Return in the month after a crossing",
        "subtitle": "Average return over the 21 trading days after the RSI crossed 70 or 30, against every day, 2015 to 2025",
        "source": PRICES,
        "x": [NAMES[t] for t in TICKERS],
        "format": "percent",
        "series": [
            {"name": "After crossing above 70",
             "data": [r4(summary[t]["Average 21-Period Return After Crossing Above"]) for t in TICKERS]},
            {"name": "After crossing below 30",
             "data": [r4(summary[t]["Average 21-Period Return After Crossing Below"]) for t in TICKERS]},
            {"name": "Any day", "data": [r4(summary[t]["Average 21-Period Return"]) for t in TICKERS]},
        ],
        "note": [
            "The return from the close of the day the RSI crossed the line to the close 21 trading days later, "
            "about a month, with dividends, averaged over all crossings. Any day: the same 21-day return "
            "averaged over every trading day, the stock's own drift.",
            "From 2015 to 2025 Nvidia crossed above 70 93 times and below 30 16 times, Coca-Cola 57 and 19 times, "
            "the S&P 500 73 and 24 times. Crossings close together have overlapping months.",
        ],
    }
    return zones, after, summary


async def signals() -> tuple[dict, dict]:
    """How often each of the common signals fired in 2025."""
    # signals of 2025 only, so that the answer is not cut; the Toolkit warms the indicators up on the year before
    answer = await ask("momentum", indicator="get_signals", signals_only=True, limit=0,
                       **{**COMMON, "start_date": "2025-01-01"})
    assert not answer.get("_notes"), answer.get("_notes")
    columns = answer["columns"]
    count = {t: {s: 0 for s in SIGNALS} for t in TICKERS}
    for row in answer["rows"]:
        if str(row[1]) < "2025-01-01":
            continue
        values = dict(zip(columns, row))
        for s in SIGNALS:
            # count each signal once: entering the zone, the upward cross or the new high or low
            v = values[s]
            if (s in ("RSI Oversold", "Lower Bollinger Band") and v == -1) or (s == "New High/Low" and v != 0) or \
                    (s not in ("RSI Oversold", "Lower Bollinger Band", "New High/Low") and v == 1):
                count[values["ticker"]][s] += 1
    chart = {
        "type": "bar",
        "title": "Signals in 2025",
        "subtitle": "Number of times each signal fired on the daily closes, 2025",
        "source": PRICES,
        "x": [SIGNAL_NAMES[s] for s in SIGNALS],
        "format": "number",
        "series": [{"name": NAMES[t], "data": [count[t][s] for s in SIGNALS]} for t in TICKERS],
        "note": [
            "RSI above 70 and below 30: the days the 14-day RSI entered the zone. MACD cross and 50/200-day cross: "
            "the days the MACD line rose above its signal line, or the 50-day average above the 200-day one. "
            "Bollinger Bands: the days the close broke above the upper band or below the lower one (20 days, two "
            "standard deviations). 52-week high or low: the days of a close above or below every close of the "
            "previous 252 trading days.",
        ],
    }
    return chart, count


async def eleven() -> tuple[dict, dict]:
    """The month after a crossing against the stock's own average month, for ten companies and the index."""
    summary = rows_by_ticker(await ask("momentum", indicator="get_indicator_summary", below=30, above=70,
                                       forward_periods=[21], tickers=",".join(WIDE_TICKERS),
                                       benchmark_ticker="None", start_date="2015-01-01", end_date="2025-12-31"))
    gap_above = {t: summary[t]["Average 21-Period Return After Crossing Above"] - summary[t]["Average 21-Period Return"]
                 for t in WIDE_TICKERS}
    gap_below = {t: summary[t]["Average 21-Period Return After Crossing Below"] - summary[t]["Average 21-Period Return"]
                 for t in WIDE_TICKERS}
    order = sorted(WIDE_TICKERS, key=lambda t: gap_above[t])
    chart = {
        "type": "tabs",
        "title": "The month after a crossing against an ordinary month",
        "subtitle": "Average 21-day return after the RSI crossed the line, minus the average 21-day return of every day, 2015 to 2025",
        "source": WIDE,
        "tabs": [
            {"label": "After crossing above 70", "type": "hbar", "title": "", "x": [NAMES[t] for t in order],
             "format": "percent", "series": [{"name": "Gap with an ordinary month", "data": [r4(gap_above[t]) for t in order]}]},
            {"label": "After crossing below 30", "type": "hbar", "title": "",
             "x": [NAMES[t] for t in sorted(WIDE_TICKERS, key=lambda t: gap_below[t])], "format": "percent",
             "series": [{"name": "Gap with an ordinary month",
                         "data": [r4(gap_below[t]) for t in sorted(WIDE_TICKERS, key=lambda t: gap_below[t])]}]},
        ],
        "note": [
            "A negative gap means the month after the crossing was weaker than the stock's average month. Each "
            "stock crossed above 70 between 46 and 93 times and below 30 between 13 and 36 times, and crossings "
            "close together share most of their month.",
            "The ten companies are large US companies from different sectors that were listed for the whole "
            "period, so they include no company that failed or was taken over.",
        ],
    }
    mean = lambda d, skip=(): sum(v for t, v in d.items() if t not in skip) / (len(d) - len(skip))
    check = {
        "gap_above": {t: r4(v) for t, v in gap_above.items()},
        "gap_below": {t: r4(v) for t, v in gap_below.items()},
        "mean_above": r4(mean(gap_above)), "mean_above_ex_nvda": r4(mean(gap_above, ("NVDA",))),
        "mean_below": r4(mean(gap_below)), "mean_below_ex_nvda": r4(mean(gap_below, ("NVDA",))),
        "weaker_above": sum(1 for v in gap_above.values() if v < 0),
        "weaker_below": sum(1 for v in gap_below.values() if v < 0),
        "positive_after_above": sum(1 for t in WIDE_TICKERS
                                    if summary[t]["Average 21-Period Return After Crossing Above"] > 0),
        "crossings": {t: (summary[t]["Crossings Above"], summary[t]["Crossings Below"]) for t in WIDE_TICKERS},
    }
    return chart, check


async def main() -> None:
    rsi_chart, rsi = await rsi_2025()
    zones_chart, after_chart, summary = await history()
    signal_chart, count = await signals()
    wide_chart, wide = await eleven()
    crossings = await ask("momentum", indicator="get_indicator_summary", below=30, above=70, forward_periods=[21],
                          show_crossings=True, limit=0, **COMMON)
    charts = {
        "rsihow-rsi": rsi_chart,
        "rsihow-zones": zones_chart,
        "rsihow-after": after_chart,
        "rsihow-signals": signal_chart,
        "rsihow-eleven": wide_chart,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(f"Wrote {len(charts)} charts to {OUTPUT}")
    print("RSI 2025:", json.dumps(rsi))
    print("Summary:", json.dumps(summary))
    print("Signals 2025:", json.dumps(count))
    print("Eleven:", json.dumps(wide))
    print("Crossings 2025:", json.dumps([r for r in crossings["rows"] if str(r[1]) >= "2025-01-01"]))


if __name__ == "__main__":
    asyncio.run(main())
